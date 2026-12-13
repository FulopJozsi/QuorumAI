#!/usr/bin/env python3
"""QuorumAI install preflight: what this machine has and lacks. Read-only.

Prints one JSON object on stdout and changes nothing on the machine (no files,
no installs, no settings). Python 3.8+, standard library only.

    python3 preflight.py [--install-dir DIR] [--ports 3000,8000]

The "issues" list holds short codes the install skill acts on, e.g.
docker_missing, compose_v2_missing, docker_not_running, docker_permission,
python_too_old, low_memory, low_disk, port_busy:<n>, wsl_missing,
virtualization_disabled, sudo_needs_password.
"""
from __future__ import annotations

import json
import os
import platform
import shutil
import socket
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Tuple

DEFAULT_PORTS = (3000, 8000)          # GUI, orchestrator API (install.py defaults)
MIN_MEMORY_GB = 8
MIN_DISK_GB = 30


def sh(cmd: List[str], timeout: int = 20) -> Tuple[int, str]:
    """Run a probe; (exit code, stdout+stderr). 127 = not found, 124 = timeout."""
    exe = shutil.which(cmd[0])
    if not exe:
        return 127, ""
    try:
        p = subprocess.run([exe] + cmd[1:], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                           stdin=subprocess.DEVNULL, timeout=timeout)
    except subprocess.TimeoutExpired:
        return 124, ""
    except OSError as exc:
        return 126, str(exc)
    return p.returncode, p.stdout.decode("utf-8", errors="replace").strip()


def os_info() -> Dict[str, object]:
    info: Dict[str, object] = {"system": platform.system().lower(), "release": platform.release(),
                               "arch": platform.machine().lower()}
    if info["system"] == "linux":
        osr: Dict[str, str] = {}
        try:
            for line in Path("/etc/os-release").read_text(encoding="utf-8").splitlines():
                k, _, v = line.partition("=")
                osr[k] = v.strip().strip('"')
        except OSError:
            pass
        info["distro"] = osr.get("ID", "")
        info["distro_like"] = osr.get("ID_LIKE", "")
        info["distro_version"] = osr.get("VERSION_ID", "")
        info["is_wsl"] = "microsoft" in platform.release().lower()
    elif info["system"] == "darwin":
        info["distro"] = "macos"
        info["distro_version"] = platform.mac_ver()[0]
    return info


def host_memory_gb() -> Optional[float]:
    try:
        if sys.platform.startswith("linux"):
            for line in Path("/proc/meminfo").read_text().splitlines():
                if line.startswith("MemTotal:"):
                    return round(int(line.split()[1]) / 1024 ** 2, 1)
        elif sys.platform == "darwin":
            rc, out = sh(["sysctl", "-n", "hw.memsize"])
            if rc == 0 and out.isdigit():
                return round(int(out) / 1024 ** 3, 1)
        elif sys.platform == "win32":
            import ctypes

            class MemStatus(ctypes.Structure):
                _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                            ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                            ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                            ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                            ("sullAvailExtendedVirtual", ctypes.c_ulonglong)]
            st = MemStatus()
            st.dwLength = ctypes.sizeof(MemStatus)
            if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(st)):  # type: ignore[attr-defined]
                return round(st.ullTotalPhys / 1024 ** 3, 1)
    except (OSError, ValueError, AttributeError):
        pass
    return None


def docker_info() -> Dict[str, object]:
    d: Dict[str, object] = {"installed": bool(shutil.which("docker"))}
    if not d["installed"]:
        return d
    rc, out = sh(["docker", "--version"])
    d["version"] = out if rc == 0 else ""
    rc, out = sh(["docker", "compose", "version"])
    d["compose_v2"] = rc == 0 and "compose" in out.lower()
    d["compose_v1_only"] = not d["compose_v2"] and bool(shutil.which("docker-compose"))
    rc, out = sh(["docker", "info", "--format", "{{.MemTotal}}"], timeout=30)
    low = out.lower()
    d["daemon_running"] = rc == 0
    d["permission_denied"] = rc != 0 and "permission denied" in low
    if rc == 0 and out.strip().isdigit():
        d["memory_gb"] = round(int(out.strip()) / 1024 ** 3, 1)
    if sys.platform.startswith("linux") and not d["daemon_running"]:
        rc, out = sh(["id", "-nG"])
        d["in_docker_group"] = "docker" in out.split()
    return d


def gpu_info() -> List[Dict[str, object]]:
    rc, out = sh(["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader,nounits"])
    gpus = []
    if rc == 0:
        for line in out.splitlines():
            name, _, mem = line.rpartition(",")
            if name and mem.strip().isdigit():
                gpus.append({"name": name.strip(), "vram_gb": round(int(mem.strip()) / 1024, 1)})
    return gpus


def windows_info() -> Dict[str, object]:
    w: Dict[str, object] = {}
    rc, _ = sh(["wsl", "--status"])
    w["wsl_available"] = rc == 0
    rc, out = sh(["powershell", "-NoProfile", "-Command",
                  "(Get-CimInstance Win32_Processor | Select-Object -First 1).VirtualizationFirmwareEnabled;"
                  "(Get-CimInstance Win32_ComputerSystem).HypervisorPresent"], timeout=30)
    vals = [v.strip().lower() for v in out.splitlines() if v.strip()] if rc == 0 else []
    w["virtualization_firmware"] = {"true": True, "false": False}.get(vals[0], None) if vals else None
    w["hypervisor_present"] = (vals[1] == "true") if len(vals) > 1 else None
    w["wslconfig_exists"] = (Path(os.environ.get("USERPROFILE", str(Path.home()))) / ".wslconfig").is_file()
    w["winget"] = bool(shutil.which("winget"))
    return w


def port_free(port: int) -> bool:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sk:
        sk.settimeout(0.5)
        return sk.connect_ex(("127.0.0.1", port)) != 0


def main(argv: List[str]) -> int:
    install_dir = Path(os.environ.get("QUORUM_INSTALL_DIR") or Path.home() / "quorum")
    ports = list(DEFAULT_PORTS)
    for i, a in enumerate(argv):
        if a == "--install-dir" and i + 1 < len(argv):
            install_dir = Path(argv[i + 1])
        if a == "--ports" and i + 1 < len(argv):
            ports = [int(p) for p in argv[i + 1].split(",") if p.strip().isdigit()]
    install_dir = install_dir.expanduser()

    res: Dict[str, object] = {"os": os_info()}
    res["python"] = {"version": platform.python_version(), "ok": sys.version_info >= (3, 8),
                     "command": "python" if sys.platform == "win32" else "python3"}
    res["docker"] = docker_info()
    res["memory_gb"] = host_memory_gb()
    probe = install_dir if install_dir.exists() else install_dir.parent
    while not probe.exists() and probe != probe.parent:
        probe = probe.parent
    try:
        res["disk_free_gb"] = round(shutil.disk_usage(str(probe)).free / 1024 ** 3, 1)
    except OSError:
        res["disk_free_gb"] = None
    res["gpus"] = gpu_info()
    res["ports"] = {str(p): port_free(p) for p in ports}
    env_file = install_dir / ".env"
    has_key = False
    if env_file.is_file():
        try:
            has_key = any(ln.startswith("QUORUM_LICENSE_KEY=") and len(ln.strip()) > len("QUORUM_LICENSE_KEY=")
                          for ln in env_file.read_text(encoding="utf-8", errors="replace").splitlines())
        except OSError:
            pass
    # only booleans about the license key, never its value
    res["install"] = {"dir": str(install_dir), "existing": env_file.is_file(), "license_key_in_env": has_key,
                      "license_key_file": (install_dir / ".quorum_license_key").is_file()}
    if sys.platform == "win32":
        res["windows"] = windows_info()
    if sys.platform.startswith("linux"):
        rc, _ = sh(["sudo", "-n", "true"], timeout=5)
        res["sudo_nopasswd"] = rc == 0 or (hasattr(os, "geteuid") and os.geteuid() == 0)

    issues: List[str] = []
    d = res["docker"]
    if not res["python"]["ok"]:
        issues.append("python_too_old")
    if not d.get("installed"):
        issues.append("docker_missing")
    else:
        if not d.get("compose_v2"):
            issues.append("compose_v2_missing")
        if d.get("permission_denied"):
            issues.append("docker_permission")
        elif not d.get("daemon_running"):
            issues.append("docker_not_running")
    mem = d.get("memory_gb") or res["memory_gb"]
    if isinstance(mem, (int, float)) and mem < MIN_MEMORY_GB - 0.5:
        issues.append("low_memory")
    if isinstance(res["disk_free_gb"], (int, float)) and res["disk_free_gb"] < MIN_DISK_GB:
        issues.append("low_disk")
    issues += [f"port_busy:{p}" for p, free in res["ports"].items() if not free]
    w = res.get("windows") or {}
    if w and not w.get("wsl_available"):
        issues.append("wsl_missing")
    if w and w.get("virtualization_firmware") is False and not w.get("hypervisor_present"):
        issues.append("virtualization_disabled")
    if res.get("sudo_nopasswd") is False and any(i in issues for i in ("docker_missing", "compose_v2_missing")):
        issues.append("sudo_needs_password")
    res["issues"] = issues
    print(json.dumps(res, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
