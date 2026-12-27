#!/bin/bash
set -euo pipefail
export TZ=UTC
cd /home/ubuntu/station-molecular02
day=$(date +%F)
[[ "$day" < 2026-12-27 || "$day" > 2027-01-09 ]] && exit 0
exec 8>run.lock
flock -n 8 || exit 6
test ! -e PAUSE
sha256sum --quiet -c freeze.sha256
sudo -n systemd-run --quiet --collect --wait --pipe --uid=ubuntu --gid=ubuntu --working-directory="$PWD" \
  -p PrivateNetwork=yes -p PrivateTmp=yes -p NoNewPrivileges=yes -p MemoryMax=3G -p CPUQuota=100% -p Nice=12 \
  --setenv=OMP_NUM_THREADS=1 --setenv=MKL_NUM_THREADS=1 --setenv=OPENBLAS_NUM_THREADS=1 \
  "$PWD/venv/bin/python" -IB "$PWD/audit.py"
python3 -IB publish.py
