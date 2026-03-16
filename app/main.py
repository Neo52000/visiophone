from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
from pathlib import Path
import os, json, time

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / "config" / "site.env")

SETTINGS_FILE = BASE_DIR / "config" / "settings.json"
EVENT_LOG = BASE_DIR / "data" / "events.jsonl"
API_TOKEN = os.getenv("API_TOKEN", "ChangeMe-ApiToken!")

app = FastAPI(title=os.getenv("APP_NAME", "Intercom SIP V7.2 Tuya"))
STATE = {"status": "idle", "last_ring": None, "last_unlock": None, "last_event": None, "integration_mode": "pending"}

class UnlockRequest(BaseModel):
    reason: str = "ui"

def require_token(token):
    if token != API_TOKEN:
        raise HTTPException(status_code=401, detail="Invalid token")

def read_settings():
    if not SETTINGS_FILE.exists():
        return {}
    with open(SETTINGS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def write_settings(data):
    SETTINGS_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(SETTINGS_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def append_event(kind, payload=None):
    payload = payload or {}
    EVENT_LOG.parent.mkdir(parents=True, exist_ok=True)
    row = {"ts": int(time.time()), "kind": kind, "payload": payload}
    with open(EVENT_LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
    STATE["last_event"] = row

@app.get("/api/health")
def health():
    settings = read_settings()
    doorbell = settings.get("doorbell", {})
    mode = "cloud-fallback" if doorbell.get("cloud_fallback") else "local-preferred"
    STATE["integration_mode"] = mode
    return {
        "ok": True,
        "app": os.getenv("APP_NAME", "Intercom SIP V7.2 Tuya"),
        "version": os.getenv("APP_VERSION", "7.2.0"),
        "state": STATE,
        "doorbell": {
            "ip": doorbell.get("ip", ""),
            "connection": doorbell.get("connection", ""),
            "local_video": doorbell.get("local_video", False),
            "local_events": doorbell.get("local_events", False),
            "cloud_fallback": doorbell.get("cloud_fallback", False)
        }
    }

@app.get("/api/config")
def get_config():
    return read_settings()

@app.post("/api/config")
def set_config(cfg: dict, x_api_token: str | None = Header(default=None)):
    require_token(x_api_token)
    write_settings(cfg)
    append_event("config-updated")
    return {"ok": True}

@app.get("/api/events")
def get_events(limit: int = 50):
    if not EVENT_LOG.exists():
        return {"items": []}
    lines = EVENT_LOG.read_text(encoding="utf-8").strip().splitlines()
    items = [json.loads(x) for x in lines[-limit:] if x.strip()]
    return {"items": items}

@app.post("/api/ring")
def ring(x_api_token: str | None = Header(default=None)):
    require_token(x_api_token)
    STATE["status"] = "ringing"
    STATE["last_ring"] = int(time.time())
    append_event("ring")
    return {"ok": True, "state": STATE}

@app.post("/api/unlock")
def unlock(payload: UnlockRequest, x_api_token: str | None = Header(default=None)):
    require_token(x_api_token)
    STATE["status"] = "door-open"
    STATE["last_unlock"] = int(time.time())
    append_event("unlock", {"reason": payload.reason})
    return {"ok": True, "state": STATE}

@app.post("/api/reset")
def reset(x_api_token: str | None = Header(default=None)):
    require_token(x_api_token)
    STATE["status"] = "idle"
    append_event("reset")
    return {"ok": True}

@app.get("/api/diagnostics")
def diagnostics():
    settings = read_settings()
    doorbell = settings.get("doorbell", {})
    checks = {
        "ip_set": bool(doorbell.get("ip")),
        "rtsp_set": bool(doorbell.get("rtsp_url")),
        "onvif_set": bool(doorbell.get("onvif_url")),
        "unlock_url_set": bool(doorbell.get("unlock_url")),
        "local_video_enabled": bool(doorbell.get("local_video")),
        "local_events_enabled": bool(doorbell.get("local_events")),
        "cloud_fallback_enabled": bool(doorbell.get("cloud_fallback"))
    }
    return {"ok": True, "checks": checks}

@app.get("/api/implementation/steps")
def implementation_steps():
    return {"items": [
        "Fixer l'IP de la sonnette sur le LAN",
        "Tester l'accès HTTP local",
        "Tester si un flux RTSP/ONVIF local existe",
        "Configurer l'URL vidéo si disponible",
        "Configurer l'ouverture locale si disponible",
        "Activer PoE ou WiFi selon site",
        "Valider journal, sonnerie et ouverture"
    ]}
