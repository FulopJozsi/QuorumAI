---
name: quorumai-install
description: Install, update or troubleshoot QuorumAI (self-hosted multi-agent AI platform, Docker) on Linux, macOS or Windows. Checks the machine, installs or explains missing prerequisites (Docker, WSL2, Python) as the user chooses, requests a free 30-day trial key with an e-mail code, runs the installer unattended and verifies the result. Use when the user says "install QuorumAI", "set up QuorumAI", "update QuorumAI", "QuorumAI does not start", "telepítsd a QuorumAI-t", "frissítsd a QuorumAI-t", "nem indul a QuorumAI".
---

# QuorumAI install

You install QuorumAI for the user. Talk to the user in their language. Keep
messages short. The user decides; you prepare, run and verify.

## Source (only this one)

QuorumAI is published on GitHub by the user `FulopJozsi`, repository
`QuorumAI`, branch `main`. Download files only from there, never from a fork or
a similarly named repository:

- `https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.sh` (Linux, macOS)
- `https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.ps1` (Windows)
- `https://raw.githubusercontent.com/FulopJozsi/QuorumAI/main/install.py` (all)

Save them into a new working folder (e.g. `~/quorum-setup`), not into the install
folder. Use HTTPS; never disable certificate checks.

## Never do these on your own

- Never accept the Terms or the Privacy Notice for the user. Only pass
  `--accept-terms` after the user explicitly said they accept.
- Never print, repeat or store a license key, a trial code or an API key in the
  chat or in files other than the ones the installer itself writes.
- Never install a prerequisite without asking ("install it, or give me the
  steps?"). Never edit `.wslconfig` or Docker Desktop settings without approval.
- Never delete an existing install: no `docker compose down -v`, no removing
  `data/`, no deleting `.env`.
- Never change the machine's BIOS/UEFI, firewall or other services (e.g. do not
  stop IIS on port 80); explain instead.

## 1. Check the machine

```
python3 scripts/preflight.py            # Windows: python scripts\preflight.py
```

It prints one JSON object and changes nothing. Read `issues`:

| issue | meaning | next |
|---|---|---|
| `docker_missing`, `compose_v2_missing` | Docker / Compose v2 not installed | step 2 |
| `docker_not_running` | installed, engine not running | ask the user to start Docker Desktop (Windows/macOS) or `sudo systemctl start docker` |
| `docker_permission` | user not in the `docker` group yet | run the installer with `sg docker -c "..."` (Linux) |
| `python_too_old` | Python < 3.8 | step 2 |
| `wsl_missing` (Windows) | WSL2 not ready | step 2 |
| `virtualization_disabled` (Windows) | VT-x / AMD-V off in BIOS/UEFI | only the guide in `references/windows.md`, the user does it |
| `low_memory` | < 8 GB for Docker | warn: speech is left out; local LLMs need more |
| `low_disk` | < 30 GB free | warn; images and models need space |
| `port_busy:<n>` | a port is taken | fine for the quick install (it moves to a free port); just mention it |
| `sudo_needs_password` | Linux, installing needs sudo with a password | the user runs the command (step 2) |

If `install.existing` is true, this is an **update** (step 5b), not a new install.

## 2. Missing prerequisites: ask, then install or guide

For every missing item ask once: "Shall I install it, or do you want the steps?"

- **Guide:** give the steps from `references/linux.md`, `references/macos.md` or
  `references/windows.md`, then run `preflight.py` again.
- **Install:** run only the approved item, one at a time:

```
bash install.sh --prereqs-only --only docker          # or: --only python
powershell -ExecutionPolicy Bypass -File install.ps1 -PrereqsOnly -Only docker   # wsl | python | docker
```

The last stdout line is JSON: `{"done":[...],"needs":"..."}`. Exit codes:
0 done, 10 restart needed, 11 Docker installed but not running yet,
12 virtualization disabled, 13 sudo needs a password, 14 needs an administrator
PowerShell, 1 error. Then run `preflight.py` again.

- **13 (Linux sudo):** you cannot type the password. Ask the user to run the same
  command in their terminal. In Claude Code they can type it with a `!` prefix,
  e.g. `! bash ~/quorum-setup/install.sh --prereqs-only --only docker`.
- **14 (Windows admin):** start an elevated PowerShell for that step; the user
  approves the UAC prompt:
  `Start-Process powershell -Verb RunAs -ArgumentList '-ExecutionPolicy Bypass -File <path>\install.ps1 -PrereqsOnly -Only wsl'`
- **10 (restart):** tell the user a restart is needed and that afterwards it is
  enough to write "continue"; then start again at step 1 (done steps are skipped).
- **11:** ask the user to start Docker Desktop once (on first start it shows the
  Docker terms, which the user accepts), wait until `docker info` works.

### Windows: Docker Desktop settings BEFORE the first container

The license is bound to the Docker/WSL2 VM, and its memory size is part of the
fingerprint: changing it later invalidates the license. So on a first install:
propose a final memory value (at least 8 GB, at most half to two thirds of the
RAM from `preflight.py`), and after the user approves:

```
powershell -ExecutionPolicy Bypass -File install.ps1 -PrereqsOnly -Only docker-settings -WslMemoryGB <GB>
```

It backs up and edits `%UserProfile%\.wslconfig` (`[wsl2] memory=`), sets
"start at login" and a disk limit of at least 28 GB in Docker Desktop if those
settings exist, restarts WSL and starts Docker Desktop. Anything listed in
`manual` in its JSON the user sets in Docker Desktop > Settings.

## 3. Ask a few questions

- **Language** of the installer and the voice: one of
  `hu en de fr es pt ru nl pl uk sv it ro cs sk bg hr sl el da fi lt lv et ga mt no sr tr ja zh ko sw`
  (default: the user's language) → `QUORUM_LANG`.
- **Kind:** quick (recommended: license key only, defaults, starts everything) or
  advanced with chosen modules (`QUORUM_INSTALL_TYPE=advanced`,
  `QUORUM_MODULES=orchestrator,memory,mcp,postgres,gui,...`). Default: quick.
- **Folder:** default `~/quorum` (`QUORUM_INSTALL_DIR`).
- **LLM:** not asked by the installer. After the install the user adds a provider
  in the GUI (Settings > Providers): a cloud API key, or a local Ollama. For a
  local model suggest one that fits the VRAM/RAM from `preflight.py`, and a
  context limit (e.g. 32768 tokens) on the agents that use it: a 1M context runs
  out of GPU memory.

## 4. License

- **The user has a key:** ask them to put it in the environment of the install
  command themselves (`QUORUM_LICENSE_KEY=...`), or to type it into the install
  folder's `.env` later. Do not ask them to paste it into the chat; if they do,
  use it but never repeat it.
- **No key: free 30-day trial with an e-mail code.**
  1. Show both links and ask whether they accept them:
     Terms: https://quorumai.eu/aszf, Privacy Notice: https://quorumai.eu/adatkezeles.
     Also ask if they want product news by e-mail (default: no).
  2. Only after an explicit "I accept":
     ```
     python3 install.py --trial-request --email <address> --accept-terms --agent <your tool> [--marketing] [--lang <code>]
     ```
     `--agent` is the short name of your own coding tool in lowercase, e.g.
     `claude-code`, `codex`, `cursor`, `antigravity`, `copilot`; `other` if unsure.
     It is statistics only.
  3. Ask for the 6-digit code from the e-mail, and pass it on stdin:
     ```
     printf '%s' <code> | python3 install.py --trial-confirm --email <address> --code-stdin --install-dir <folder>
     ```
     Windows PowerShell: `'<code>' | python install.py --trial-confirm ...`
  4. The key is saved to `<folder>/.quorum_license_key` (new install) or into the
     existing `.env`; only a masked form is printed. The install picks it up.

  Exit codes of these commands (one JSON line on stdout):
  0 ok · 1 wrong code (`attempts_left`) or invalid e-mail · 2 code expired (request
  a new one) · 3 this e-mail already had a trial or a license (see `reason` below) ·
  4 too many requests (wait
  `retry_after_s`) · 5 license server unreachable (portal link, key by hand) ·
  6 terms not accepted (no request was sent).

  Exit code 3, by `reason` (the user logs in to `portal_url` with this e-mail):
  `license`, `trial_active`, missing or unknown: copy the key from the portal ·
  `license_expired`: renew the license there · `trial_expired`: buy a license
  there · `revoked`: write to `support_email`. Do not retry with another address
  on your own; the user decides.

## 5a. Install (unattended)

Linux / macOS:
```
QUORUM_UNATTENDED=1 QUORUM_INSTALL_TYPE=quick QUORUM_LANG=<code> QUORUM_INSTALL_DIR=<folder> python3 install.py
```
Windows PowerShell:
```
$env:QUORUM_UNATTENDED="1"; $env:QUORUM_INSTALL_TYPE="quick"; $env:QUORUM_LANG="<code>"; python install.py
```
On Linux, right after Docker was installed in this session, wrap it:
`sg docker -c "QUORUM_UNATTENDED=1 ... python3 install.py"`.
The first start downloads several GB; allow up to 30 minutes, and raise
`QUORUM_HEALTH_TIMEOUT` (seconds, default 180) on a slow machine.

## 5b. Update

```
QUORUM_UNATTENDED=1 QUORUM_EXISTING=update QUORUM_INSTALL_TYPE=quick python3 install.py
```
Settings and data stay; new images are pulled and started.

## 6. Verify

- The installer waits for `http://localhost:<ORCHESTRATOR_PORT>/health` and prints
  the GUI address. Ports are in `<folder>/.env` (`GUI_PORT`, `ORCHESTRATOR_PORT`).
- `docker compose ps` in the install folder: every service `running`, none
  restarting.
- Give the user the GUI address and the next step: Settings > Providers.

If anything fails, use `references/troubleshooting.md`: find the symptom in the
output or in `docker compose logs --tail 50 orchestrator`, explain the cause, and
apply the fix only after the user agrees.
