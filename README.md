# Linux systemd WebApp (Python HTTP service)

![CI](https://github.com/YOUR_GH_USERNAME/MonqOps-repo/actions/workflows/ci.yml/badge.svg)

A production‑style lab showing how to deploy a Python HTTP service as a **systemd-managed** unit on Ubuntu:

- Health endpoints: `/healthz`, `/readyz`
- Journald logging and restart policy
- Hardened service user and least-privilege file access
- Multiple verification paths (`systemctl`, `journalctl`, `ss`, `lsof`, `curl`)

## Architecture (Mermaid)

```mermaid
flowchart LR
    Dev[Dev Terminal] -->|git push| Repo[(GitHub Repo)]
    Repo --> CI[CI Workflow]
    CI -->|checks| Repo
    Ops[Ops / Server] -->|systemd start| Service[Python HTTP Service]
    Service -->|binds| Port[Port 8080]
    Client[curl/browser] -->|HTTP GET| Port
    Service -->|logs| Journald[(journald)]
```

## Quick Start (Dev mode)

```bash
python3 -V
git clone https://github.com/YOUR_GH_USERNAME/MonqOps-repo.git
cd MonqOps-repo
./scripts/dev_run.sh
# In another terminal:
curl -i http://localhost:8080/healthz
```

## Install as a systemd service (Ubuntu/Debian)

```bash
# 1) Create a non-root service user and directories
sudo useradd --system --no-create-home --shell /usr/sbin/nologin webapp || true
sudo mkdir -p /opt/webapp
sudo chown -R webapp:webapp /opt/webapp

# 2) Deploy code
if command -v rsync >/dev/null 2>&1; then
  sudo rsync -a --delete . /opt/webapp/
else
  echo "rsync not found; using cp -a fallback"
  sudo rm -rf /opt/webapp/*
  sudo cp -a . /opt/webapp/
fi
sudo chown -R webapp:webapp /opt/webapp
sudo chmod +x /opt/webapp/app.py

# 3) Install unit + environment file
sudo install -m 0644 systemd/webapp.service /etc/systemd/system/webapp.service
sudo install -m 0644 systemd/webapp.env     /etc/default/webapp

# 4) Reload, enable, start
sudo systemctl daemon-reload
sudo systemctl enable webapp
sudo systemctl start webapp

# 5) Verify
systemctl status webapp --no-pager
journalctl -u webapp -n 50 --no-pager
curl -i http://localhost:8080/healthz
```

## Verify the server is running (even if you forgot which terminal started it)

**systemd status / logs**

```bash
systemctl is-active webapp && echo "service active" || echo "service not active"
systemctl status webapp --no-pager
journalctl -u webapp -f
```

**Check what’s listening on 8080**

```bash
ss -ltnp | grep ':8080' || echo "port 8080 free"
sudo lsof -iTCP:8080 -sTCP:LISTEN -nP
```

**HTTP health checks**

```bash
curl -i http://localhost:8080/healthz
curl -I http://localhost:8080/
```

## Stop / Disable

```bash
sudo systemctl stop webapp
sudo systemctl disable webapp
```

## Why systemd vs nohup?

- Managed lifecycle (restart, boot start), journald logs, service hardening, and clear status/health checks.
- You can still use socket-level tools (`ss`, `lsof`) for diagnostics.
