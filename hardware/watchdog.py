#!/usr/bin/env python3
import os, time
SERVICES = ["intercom-api.service", "intercom-kiosk.service", "nginx.service"]
while True:
    for svc in SERVICES:
        if os.system(f"systemctl is-active --quiet {svc}") != 0:
            os.system(f"systemctl restart {svc}")
    time.sleep(30)
