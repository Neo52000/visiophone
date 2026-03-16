#!/usr/bin/env bash
set -euo pipefail
PROJECT_NAME="intercom-sip-v7.2-tuya-github"
VERSION="${1:-7.2.0}"
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
RELEASE_DIR="${ROOT_DIR}/release"
mkdir -p "${RELEASE_DIR}"
ARCHIVE="${RELEASE_DIR}/${PROJECT_NAME}-${VERSION}.zip"
rm -f "${ARCHIVE}"
cd "${ROOT_DIR}"
zip -r "${ARCHIVE}" . -x ".git/*" "release/*" "__pycache__/*" "*.pyc" "*.log" "config/site.env" "config/settings.json"
sha256sum "${ARCHIVE}" > "${ARCHIVE}.sha256"
echo "Release créée : ${ARCHIVE}"
