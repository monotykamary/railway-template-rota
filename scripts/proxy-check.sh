#!/bin/sh
set -eu
: "${ROTA_PROXY_USER:?}" "${ROTA_PROXY_PASSWORD:?}"
fixture="${ROTA_FIXTURE_ADDR:-fixture:8080}"
log="/tmp/rota-negative-$.log"
trap 'rm -f "$log"' EXIT HUP INT TERM
if no_proxy= NO_PROXY= http_proxy=http://127.0.0.1:8000 wget -S -O /dev/null "http://$fixture/synthetic-check" 2>"$log"; then
  echo 'Unauthenticated incoming proxy request unexpectedly succeeded' >&2; exit 1
fi
grep -q '407' "$log"
body=$(no_proxy= NO_PROXY= http_proxy="http://${ROTA_PROXY_USER}:${ROTA_PROXY_PASSWORD}@127.0.0.1:8000" wget -qO- "http://$fixture/synthetic-check")
[ "$body" = 'railway-fixture' ]
printf '{"ok":true,"phase":"%s","authenticated_owned_fixture_proxy_traffic":true,"unauthenticated_407":true}\n' "$SMOKE_PHASE"
