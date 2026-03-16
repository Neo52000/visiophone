# Plan de mise en œuvre V7.2

## Phase 1 — Préparation
1. Installer Raspberry Pi OS 64-bit
2. Attribuer une IP fixe au Raspberry
3. Choisir le mode de liaison sonnette : PoE recommandé, WiFi secondaire

## Phase 2 — Mise en réseau de la sonnette
1. Alimenter la sonnette
2. La raccorder en RJ45 / PoE si possible
3. Lui attribuer une IP fixe sur le LAN
4. Vérifier qu’elle répond en HTTP local
5. Vérifier si elle expose un flux RTSP/ONVIF local

## Phase 3 — Installation Raspberry
1. Copier le projet dans `/home/pi/intercom-sip-v7.2-tuya-github`
2. Copier `config/site.env.example` vers `config/site.env`
3. Copier `config/settings.example.json` vers `config/settings.json`
4. Modifier les paramètres
5. Lancer `sudo bash scripts/install_all.sh`
6. Redémarrer

## Phase 4 — Configuration logicielle
1. Saisir l’IP de la sonnette dans l’UI
2. Renseigner RTSP/ONVIF si disponibles
3. Activer ou non cloud fallback
4. Tester diagnostic
5. Tester sonnerie manuelle
6. Tester ouverture

## Phase 5 — Validation terrain
1. Test réseau stable 24h
2. Test PoE / WiFi secours
3. Test sonnerie
4. Test historique
5. Test ouverture porte
6. Test redémarrage automatique
