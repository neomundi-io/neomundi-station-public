#!/bin/bash
set -euo pipefail
export TZ=UTC
cd /home/ubuntu/station-audit01
case "$1" in shadow-01|molecular-01) slug=$1;; *) exit 2;; esac
day=$(date +%F)
[[ "$day" < 2026-12-27 || "$day" > 2027-01-09 ]] && exit 0
exec 8>"$slug.lock"
flock -n 8 || exit 6
[[ ! -e "$slug.pause" ]] || exit 9
sha256sum --quiet -c freeze.sha256
dst=/home/ubuntu/station/vitrine/$slug/resultats.json
rc=0
python3 -IB campagnes/audit01.py "$slug" . run "$slug.json" || rc=$?
if [[ -f "$slug.json" ]]; then
  tmp=$(mktemp "$dst.XXXXXX")
  install -m 644 "$slug.json" "$tmp"
  mv -f "$tmp" "$dst"
fi
exit "$rc"
