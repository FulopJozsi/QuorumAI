# Troubleshooting

Find the symptom in the installer output or in
`docker compose logs --tail 50 orchestrator` (run in the install folder).
Explain the cause to the user, and apply a fix only after they agree.
"Who" says whether you may do it (with approval) or only the user can.

| Symptom (log text) | Cause | Fix | Who |
|---|---|---|---|
| `License rejected by server: fingerprint_already_used_for_trial` | This machine already had a trial; a new trial key cannot be activated here. | The user buys a license on the portal (log in with the trial e-mail), puts the key into `.env` (`QUORUM_LICENSE_KEY=`), then update (step 5b). | user |
| `License rejected by server: trial_expired` / `invalid_license` | Trial over, or the key is wrong or revoked. | Check the key in `.env`; a new key from the portal; then update. | user |
| `License is bound to a different machine (hardware fingerprint mismatch)` | The fingerprint changed: new machine, or the Docker/WSL2 VM memory was resized after the install. | Put the memory back to the value used at install time, or ask support to migrate the license. | user |
| `License was revoked by the server` | Revoked on the server (refund, abuse, support action). | Contact support via the portal. | user |
| `No cached license and the license server is unreachable` | First start without internet, or a proxy/firewall blocks the license server. | Restore connectivity (proxy: `HTTPS_PROXY` in `.env`), restart the orchestrator. | user / you |
| `QUORUM_LICENSE_KEY` missing, the installer says "no license key" | Unattended run without a key. | Step 4 (trial or own key), then run the install again. | you |
| `permission denied while trying to connect to the Docker daemon socket` | The user is not in the `docker` group yet (Linux). | `sg docker -c "<command>"` now; log out and in later. | you |
| `Cannot connect to the Docker daemon` / `docker info` fails | Docker is not running. | Windows/macOS: start Docker Desktop. Linux: `sudo systemctl start docker`. | user |
| `docker: 'compose' is not a docker command` | Only Compose v1 is installed. | Install `docker-compose-plugin` (`references/linux.md`) or update Docker Desktop. | you, with approval |
| `port is already allocated` / `address already in use` | Another program uses the port. | Set another port in `.env` (`GUI_PORT=`, `ORCHESTRATOR_PORT=`), then `docker compose up -d`. Do not stop the other program. | you, with approval |
| Trial request: `"error":"network"`, `"detail":"tls_certificate"` | macOS python.org Python without root certificates. | Run "Install Certificates.command" from the Python folder in Applications. | user |
| Trial request: `"error":"network"` behind a company proxy | The proxy blocks `license.quorumai.eu`, or Cloudflare blocks the request (HTTP 403, error 1010). | Set `HTTPS_PROXY` for the command, or get the key on the portal by hand. | user |
| Ollama: `cudaMalloc failed: out of memory`, then the model is skipped for minutes (cooldown) | The agent uses the model's full context (e.g. 1M tokens), which does not fit in VRAM. | In the GUI set a context limit (e.g. 32768 tokens) on the agents using that model, or pick a smaller model. | you, with approval |
| Orchestrator restarts in a loop, no license text in the log | Often too little Docker memory on a small machine. | `docker stats`; more memory for Docker Desktop (first install only, see the license note) or fewer modules. | user |
| Microphone (mic module): no sound after the computer restarts | Old compose file from before the 2026-12-07 fix. | Update (step 5b). | you |
| Windows: QuorumAI is not running after a restart | Docker Desktop does not start at sign-in. | Docker Desktop > Settings > General > "Start Docker Desktop when you sign in". | user |
| Windows: `WSL 2 requires an update to its kernel component` | Old WSL kernel. | `wsl --update` in an administrator PowerShell. | you, with approval |
| Windows: Docker Desktop says virtualization is not enabled | VT-x / AMD-V off in the BIOS/UEFI. | `references/windows.md`, step 1. | user |
