# Linux: prerequisites by hand

QuorumAI needs Docker Engine with the Compose v2 plugin, and Python 3.8+ for the
installer. Supported directly: Ubuntu, Debian, Raspberry Pi OS, Fedora, RHEL,
CentOS, AlmaLinux, Rocky (and distributions based on them).

## Python 3

- Debian / Ubuntu: `sudo apt-get update && sudo apt-get install -y python3`
- Fedora: `sudo dnf install -y python3`
- RHEL family: `sudo yum install -y python3`

## Docker Engine + Compose v2 (official Docker repository)

Follow Docker's own guide for the distribution: docs.docker.com, Install Docker
Engine (Ubuntu, Debian, Raspberry Pi OS, Fedora, RHEL, CentOS). Install the
packages `docker-ce docker-ce-cli containerd.io docker-buildx-plugin
docker-compose-plugin`. The distribution's own `docker.io` / `docker-compose`
(v1) packages are not enough: `docker compose version` must work.

Then:

```
sudo systemctl enable --now docker
sudo usermod -aG docker "$USER"
```

The new group is active after logging out and in. Until then run commands with
`sg docker -c "<command>"`.

## Check

```
docker --version
docker compose version
docker info >/dev/null && echo "engine OK"
python3 --version
```

Then run `scripts/preflight.py` again.
