#!/usr/bin/env bash
set -euo pipefail

sudo useradd --system --no-create-home --shell /usr/sbin/nologin webapp || true
sudo mkdir -p /opt/webapp

if command -v rsync >/dev/null 2>&1; then
  sudo rsync -a --delete . /opt/webapp/
else
  echo "rsync not found; using cp -a fallback"
  sudo rm -rf /opt/webapp/*
  sudo cp -a . /opt/webapp/
fi

sudo chown -R webapp:webapp /opt/webapp
sudo chmod +x /opt/webapp/app.py

sudo install -m 0644 systemd/webapp.service /etc/systemd/system/webapp.service
sudo install -m 0644 systemd/webapp.env     /etc/default/webapp

sudo systemctl daemon-reload
sudo systemctl enable webapp
sudo systemctl restart webapp

echo "Status:"
systemctl status webapp --no-pager || true
