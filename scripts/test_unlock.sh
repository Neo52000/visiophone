#!/usr/bin/env bash
TOKEN="${1:-ChangeMe-ApiToken!}"
curl -s -X POST http://127.0.0.1:8000/api/unlock -H "Content-Type: application/json" -H "X-API-Token: ${TOKEN}" -d '{"reason":"manual-test"}'
