from pathlib import Path
import json

class DoorbellConnector:
    def __init__(self, settings_path: str):
        self.settings_path = Path(settings_path)

    def load(self):
        if not self.settings_path.exists():
            return {}
        return json.loads(self.settings_path.read_text(encoding="utf-8"))

    def detect_mode(self):
        cfg = self.load()
        doorbell = cfg.get("doorbell", {})
        if doorbell.get("local_video") or doorbell.get("local_events"):
            return "local-preferred"
        if doorbell.get("cloud_fallback"):
            return "cloud-fallback"
        return "manual-proxy"
