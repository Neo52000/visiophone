# Intercom SIP V7.2 — Tuya IP Doorbell + Raspberry Pi Indoor Console

Projet **plug-and-play pour GitHub** d’une console intérieure Raspberry Pi compatible avec une
**sonnette extérieure Tuya 1080P WiFi / RJ45 vers PoE**.

## Objectif
- Raspberry Pi **à l’intérieur**
- sonnette IP65 **à l’extérieur**
- fonctionnement **local prioritaire**
- Internet **optionnel**
- architecture prête pour **GitHub**, **versioning**, **mises à jour futures** et **déploiement terrain**

## Ce que fait cette V7.2
- UI locale sur écran tactile ou navigateur
- API locale FastAPI
- journal des événements
- watchdog
- diagnostic d’intégration
- réglages :
  - IP de la sonnette
  - PoE / WiFi
  - RTSP / ONVIF
  - cloud fallback
  - langue
  - sonnerie
  - volume
  - WiFi secours
- scripts d’installation, de mise à jour, de release et de test

## Architecture
```text
[ Sonnette Tuya extérieure ]
  caméra / bouton / IR / audio
            │
     RJ45/PoE ou WiFi
            │
        Réseau local
            │
[ Raspberry Pi intérieur ]
  écran tactile / UI / API / logs / watchdog
```

## Déploiement rapide
```bash
cp config/site.env.example config/site.env
cp config/settings.example.json config/settings.json
nano config/site.env
nano config/settings.json
sudo bash scripts/install_all.sh
sudo reboot
```

## Accès
- UI locale : `http://IP_DU_RASPBERRY:8080`
- API locale : `http://IP_DU_RASPBERRY:8000/api/health`

## Important
La disponibilité réelle de **RTSP**, **ONVIF**, **événements locaux** ou **ouverture locale**
dépend du firmware exact de la sonnette Tuya choisie.

Le projet est conçu pour trois cas :
1. **local complet** si la sonnette expose des interfaces locales
2. **local partiel** si seule la vidéo locale est disponible
3. **cloud fallback** si rien n’est exposé localement

## Raspberry Pi compatibles
- Raspberry Pi 3 : compatible pour usage simple
- Raspberry Pi 4 : recommandé
- Raspberry Pi 5 : idéal

## Publication GitHub
Ce dépôt est déjà structuré pour GitHub :
- `.gitignore`
- `LICENSE`
- `CHANGELOG.md`
- `CONTRIBUTING.md`
- `SECURITY.md`
- `.github/workflows/ci.yml`

## Licence
MIT
