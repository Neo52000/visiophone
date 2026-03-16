const API = 'http://127.0.0.1:8000/api';
const TOKEN = 'ChangeMe-ApiToken!';

function showTab(id){
  document.querySelectorAll('.tab').forEach(t=>t.classList.add('hidden'));
  document.getElementById(id).classList.remove('hidden');
}
async function getJson(url){ const r = await fetch(url); return r.json(); }
async function postJson(url, body={}){
  const r = await fetch(url, {method:'POST', headers:{'Content-Type':'application/json','X-API-Token':TOKEN}, body: JSON.stringify(body)});
  return r.json();
}
function fill(cfg){
  const d = cfg.doorbell || {}, n = cfg.network || {}, u = cfg.ui || {}, f = cfg.features || {};
  doorbellName.value = d.name || ''; doorbellIp.value = d.ip || ''; doorbellPort.value = d.port || 80;
  doorbellConnection.value = d.connection || 'poe'; rtspUrl.value = d.rtsp_url || ''; onvifUrl.value = d.onvif_url || '';
  unlockUrl.value = d.unlock_url || ''; localVideo.checked = !!d.local_video; localEvents.checked = !!d.local_events;
  cloudFallback.checked = !!d.cloud_fallback;
  preferredConnection.value = n.preferred_connection || 'poe'; wifiEnabled.checked = !!n.wifi_enabled;
  wifiSsid.value = n.fallback_wifi_ssid || ''; wifiPassword.value = n.fallback_wifi_password || ''; wifiCountry.value = n.country || 'FR';
  language.value = u.language || 'fr'; ringtone.value = u.ringtone || 'classic.wav'; ringVolume.value = u.ring_volume ?? 70;
  voiceVolume.value = u.voice_volume ?? 75; brightness.value = u.brightness ?? 80;
  mobileNotifications.checked = !!f.mobile_notifications; eventHistory.checked = !!f.event_history;
  snapshotOnRing.checked = !!f.snapshot_on_ring; nightMode.checked = !!f.night_mode;
}
function collect(){
  return {
    network: { preferred_connection: preferredConnection.value, wifi_enabled: wifiEnabled.checked, fallback_wifi_ssid: wifiSsid.value, fallback_wifi_password: wifiPassword.value, country: wifiCountry.value },
    doorbell: { name: doorbellName.value, brand: 'tuya-compatible', mode: 'ip', connection: doorbellConnection.value, ip: doorbellIp.value, port: parseInt(doorbellPort.value || '80', 10), rtsp_url: rtspUrl.value, onvif_url: onvifUrl.value, unlock_url: unlockUrl.value, local_video: localVideo.checked, local_events: localEvents.checked, cloud_fallback: cloudFallback.checked },
    ui: { language: language.value, theme: 'dark', ringtone: ringtone.value, ring_volume: parseInt(ringVolume.value, 10), voice_volume: parseInt(voiceVolume.value, 10), brightness: parseInt(brightness.value, 10) },
    features: { mobile_notifications: mobileNotifications.checked, event_history: eventHistory.checked, snapshot_on_ring: snapshotOnRing.checked, night_mode: nightMode.checked }
  };
}
async function refreshHealth(){
  const h = await getJson(`${API}/health`);
  status.textContent = h.state.status;
  lastRing.textContent = h.state.last_ring || '-';
  lastUnlock.textContent = h.state.last_unlock || '-';
  lastEvent.textContent = h.state.last_event ? JSON.stringify(h.state.last_event) : '-';
  videoBox.textContent = h.doorbell.local_video ? 'Vidéo locale disponible — configurer URL RTSP/ONVIF' : 'Aucun flux local confirmé — mode proxy/cloud possible';
}
async function loadConfig(){ fill(await getJson(`${API}/config`)); }
async function loadPlan(){
  const p = await getJson(`${API}/implementation/steps`);
  planList.innerHTML = '';
  p.items.forEach(step => { const li = document.createElement('li'); li.textContent = step; planList.appendChild(li); });
}
async function loadEvents(){ eventsOutput.textContent = JSON.stringify((await getJson(`${API}/events?limit=20`)).items, null, 2); }

unlockBtn.onclick = async ()=>{ await postJson(`${API}/unlock`, {reason:'ui'}); refreshHealth(); };
ringBtn.onclick = async ()=>{ await postJson(`${API}/ring`, {}); refreshHealth(); };
resetBtn.onclick = async ()=>{ await postJson(`${API}/reset`, {}); refreshHealth(); };
saveBtn.onclick = async ()=>{ await postJson(`${API}/config`, collect()); await refreshHealth(); alert('Configuration enregistrée'); };
reloadBtn.onclick = async ()=>{ await loadConfig(); await refreshHealth(); };
eventsBtn.onclick = async ()=>{ await loadEvents(); };
diagBtn.onclick = async ()=>{ diagOutput.textContent = JSON.stringify(await getJson(`${API}/diagnostics`), null, 2); };

setInterval(refreshHealth, 5000);
loadConfig(); loadPlan(); refreshHealth();
