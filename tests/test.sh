#!/usr/bin/env bash
set -u
mkdir -p /logs/verifier
chown 0:0 /logs/verifier 2>/dev/null || true
chmod 0700 /logs/verifier
printf '0\n' > /logs/verifier/reward.txt
chmod 0600 /logs/verifier/reward.txt
if [ -f /app/dispatch/engine.py ]; then chown 0:0 /app/dispatch/engine.py 2>/dev/null || true; chmod 0555 /app/dispatch/engine.py; fi
set +e
PYTHONPATH=/tests python -m pytest -q /tests/test_hidden.py --ctrf /logs/verifier/ctrf.json
status=$?
set -e
if [ ! -f /logs/verifier/ctrf.json ]; then
cat > /logs/verifier/ctrf.json <<'JSON'
{"results":{"tool":{"name":"pytest"},"summary":{"tests":1,"passed":0,"failed":1,"skipped":0,"pending":0,"other":0,"start":0,"stop":0},"tests":[{"name":"verifier-startup","status":"failed","duration":0,"message":"pytest did not produce CTRF output"}]}}
JSON
fi
chmod 0600 /logs/verifier/ctrf.json 2>/dev/null || true
if [ "$status" -eq 0 ]; then printf '1\n' > /logs/verifier/reward.txt; chmod 0600 /logs/verifier/reward.txt; fi
exit 0
