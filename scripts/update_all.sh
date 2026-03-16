#!/usr/bin/env bash
set -euo pipefail
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$PROJECT_DIR"
if [ -d .git ]; then git pull --ff-only || true; fi
pip3 install --break-system-packages -r app/requirements.txt
sudo cp systemd/intercom-api.service /etc/systemd/system/
sudo cp systemd/intercom-kiosk.service /etc/systemd/system/
sudo cp systemd/intercom-watchdog.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl restart nginx intercom-api intercom-watchdog || true
echo "Update terminée"
