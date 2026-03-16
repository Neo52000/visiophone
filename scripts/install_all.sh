#!/usr/bin/env bash
set -euo pipefail
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$PROJECT_DIR"

sudo apt update && sudo apt upgrade -y
sudo apt install -y python3 python3-pip python3-venv nginx chromium-browser git curl unzip
pip3 install --break-system-packages -r app/requirements.txt

sudo mkdir -p /var/www/intercom
sudo cp -r ui/* /var/www/intercom/

sudo tee /etc/nginx/sites-available/intercom >/dev/null <<'EOF'
server {
  listen 8080 default_server;
  server_name _;
  root /var/www/intercom;
  index index.html;
  location / {
    try_files $uri $uri/ /index.html;
  }
}
EOF

sudo ln -sf /etc/nginx/sites-available/intercom /etc/nginx/sites-enabled/intercom
sudo rm -f /etc/nginx/sites-enabled/default
sudo systemctl enable nginx
sudo systemctl restart nginx

sudo cp systemd/intercom-api.service /etc/systemd/system/
sudo cp systemd/intercom-kiosk.service /etc/systemd/system/
sudo cp systemd/intercom-watchdog.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable intercom-api intercom-watchdog
sudo systemctl restart intercom-api intercom-watchdog
echo "UI locale : http://127.0.0.1:8080"
