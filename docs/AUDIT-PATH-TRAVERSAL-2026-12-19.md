# Audit path traversal du 19/12/2026

Périmètre : CWE-22, CWE-23, CWE-36. Dépôt visiophone, branche de base `main`.
Méthode : lecture du code Python, JavaScript et des scripts shell, règle Semgrep maison, fixtures.

## Pile

Python (FastAPI) dans `app/` et `hardware/`, interface navigateur dans `ui/`, scripts shell dans `scripts/`. Pas de TypeScript, pas de Storage distant.

## Cartographie

| Entrée | Source du chemin | Contrôle | Verdict |
| --- | --- | --- | --- |
| Routes POST de `app/main.py` (sonnette, ouverture) | Jeton et corps JSON | Aucun chemin construit depuis la requête. Jeton vérifié | Sûr |
| `POST /api/config` | Corps JSON écrit dans le fichier de réglages | Chemin `SETTINGS_FILE` fixe. Le corps est le contenu, pas le nom | Sûr |
| Journal d'événements (`limit`) | Paramètre entier | Entier, chemin `EVENT_LOG` fixe | Sûr |
| `app/services/doorbell_connector.py` | `settings_path` passé au constructeur | Fourni par `app/main.py`, constante | Sûr |
| `hardware/watchdog.py` | Liste fixe de services | `os.system` avec constantes | Sûr |
| `ui/app.js` | Appels `fetch` vers l'API | URL fixes, aucune lecture de fichier | Sans objet |
| `scripts/release.sh` | `$1` devient la version dans le nom du zip | Argument d'opérateur, exécution locale. Un `../` dans la version écrirait hors de `release/` | Non exposé à un tiers |
| `scripts/test_ring.sh`, `test_unlock.sh` | `$1` est le jeton | Utilisé dans un en-tête HTTP, pas dans un chemin | Non exposé à un tiers |
| `scripts/install_all.sh`, `update_all.sh`, `test_api.sh` | Chemins fixes | Aucune entrée | Sûr |

## Vulnérabilités confirmées

0. Aucune entrée externe n'atteint un chemin de fichier.

## Correctifs

Aucun correctif de code.

## Garde-fou ajouté

- `.semgrep/path-traversal.yml` : règle taint Python `request-input-to-filesystem-path` (sources FastAPI, Flask et `UploadFile.filename`, puits fichiers, assainisseurs `basename`, `Path.name`, UUID, `is_relative_to`, liste blanche).
- `.semgrep/tests/path-traversal.py` : cas `ruleid` et `ok`.
- Job CI `semgrep` dans `.github/workflows/ci.yml` : `p/secrets --error`, `semgrep --test`, scan maison `--error` sur `app/` et `hardware/`.
- `ruff.toml` : `extend-exclude = [".semgrep"]`, car les fixtures contiennent des motifs vulnérables voulus.
- Les scripts shell ne sont pas couverts par Semgrep. Revue manuelle uniquement.

## Tests réellement exécutés

- `semgrep --test --metrics=off --config .semgrep/path-traversal.yml .semgrep/tests/path-traversal.py` : tous les tests passent.
- `semgrep scan --metrics=off --config=.semgrep/path-traversal.yml --error app/ hardware/` : 0 finding, code de sortie 0.
- `ruff check .` : 5 erreurs, toutes antérieures et hors `.semgrep` (le job CI ruff est en `|| true`).
- Pas de suite pytest dans ce dépôt.
- `p/secrets` : non exécuté en local, `semgrep.dev` est bloqué par le proxy de l'environnement. Il tournera en CI.

## Risques résiduels

- `release.sh` accepte une version quelconque. À durcir si le script est un jour lancé par un automate avec une valeur externe.
- Le jeton d'API et la configuration relèvent d'un autre audit.
- La règle ne prouve pas l'absence de faille. Elle signale les flux directs connus.
