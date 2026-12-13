# Windows: prerequisites by hand

Windows 10 22H2 or Windows 11, 64-bit. Docker Desktop runs on WSL2 (Home
editions too). Steps in order; each needs the previous one.

## 1. Hardware virtualization (BIOS/UEFI)

Check: Task Manager > Performance > CPU > "Virtualization: Enabled".
If disabled:
1. Restart and enter the BIOS/UEFI (during boot: Del / F2 / F10 / Esc, the key is
   shown at the vendor logo).
2. Intel: "Intel Virtualization Technology" / "VT-x"; AMD: "SVM Mode" / "AMD-V"
   (often under Advanced / CPU Configuration).
3. Set it to Enabled, save (usually F10), restart.

Only the user can do this. Nothing else works until it is on.

## 2. WSL2 (administrator PowerShell)

```
wsl --install
```
Restart afterwards. If WSL is installed but old: `wsl --update`.
If `wsl --install` fails, enable the features by hand and restart:
```
dism /online /enable-feature /featurename:Microsoft-Windows-Subsystem-Linux /all /norestart
dism /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart
```

## 3. Python

`winget install -e --id Python.Python.3.12`, or the python.org installer with
"Add Python to PATH" ticked. Open a new terminal afterwards (PATH).

## 4. Docker Desktop

`winget install -e --id Docker.DockerDesktop`, or the installer from
docs.docker.com (Docker Desktop for Windows). Start it once; the user accepts
Docker's terms in its window. Wait until `docker info` works.

## 5. Docker Desktop settings BEFORE the first QuorumAI start

The license is bound to the WSL2 VM, and its memory size is part of the
fingerprint: changing it later invalidates the license (support has to
re-assign it). Set the final values now:

- Memory: `%UserProfile%\.wslconfig`
  ```
  [wsl2]
  memory=8GB
  ```
  at least 8 GB, at most half to two thirds of the RAM. Then `wsl --shutdown`
  and restart Docker Desktop.
- Docker Desktop > Settings > Resources > Disk usage limit: at least 28 GB.
- Docker Desktop > Settings > General: "Start Docker Desktop when you sign in"
  on, otherwise QuorumAI is not running after a restart.

## A port is taken

The defaults are 3000 (GUI) and 8000 (API). If another program (IIS, a dev
server) holds one, do not stop it for QuorumAI: the quick install moves to the
next free port by itself and prints the address at the end (also `GUI_PORT` and
`ORCHESTRATOR_PORT` in the install folder's `.env`).

Then run `scripts\preflight.py` again.
