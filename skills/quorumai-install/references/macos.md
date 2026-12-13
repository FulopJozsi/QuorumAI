# macOS: prerequisites by hand

## Python 3

One of:
- Homebrew: `brew install python3`
- Xcode Command Line Tools: `xcode-select --install`
- python.org installer. With this one, run "Install Certificates.command" from
  the Python folder in Applications once, otherwise HTTPS requests (the trial
  key) fail with a certificate error.

## Docker Desktop

- Homebrew: `brew install --cask docker`, or the installer from docs.docker.com
  (Docker Desktop for Mac, Apple silicon or Intel).
- Start Docker Desktop once from Applications. Its first window shows Docker's
  terms: the user accepts them. Wait until `docker info` works.

## Before the first install: memory

The QuorumAI license is bound to the Docker Desktop virtual machine, and its
memory size is part of the fingerprint. Set the final value now:
Docker Desktop > Settings > Resources > Memory, at least 8 GB. Resizing it after
the install changes the fingerprint and the license has to be re-assigned by
support.

Also in Settings > General: "Start Docker Desktop when you sign in", otherwise
QuorumAI is not running after a restart.

Then run `scripts/preflight.py` again.
