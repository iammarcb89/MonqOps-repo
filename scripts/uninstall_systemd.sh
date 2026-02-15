#!/usr/bin/env bash
set -euo pipefail

sudo systemctl stop webapp || true
sudo systemctl disable webapp || true
sudo rm -f /etc/systemd/system/webapp.service
sudo rm -f /etc/default/webapp
sudo systemctl daemon-reload
echo "Service removed. App files remain in /opt/webapp (remove manually if desired)."
