#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$PWD/src${PYTHONPATH:+:$PYTHONPATH}"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
mkdir -p output .cache Diagnostics
case "${1:-help}" in
  check)
    python3 scripts/verify.py
    node scripts/test_control14.cjs output/Control
    ;;
  samples) shift;python3 scripts/samples.py "$@" ;;
  curves)
    python3 scripts/measure14.py
    python3 scripts/eye14.py
    python3 scripts/audit_frost.py
    ;;
  controls)
    python3 scripts/control14.py
    node scripts/test_control14.cjs output/Control ;;
  covers) python3 scripts/sleeves.py ;;
  looks) python3 src/stock.py ;;
  pins) python3 src/signals.py ;;
  master)
    for out in output/Cryogenic_sync.mp4 output/film.mp4; do
      if test -e "$out"; then echo "Move $out before rebuilding."; exit 1;fi
    done
    python3 src/score.py
    python3 src/signals.py
    python3 src/segments.py
    python3 scripts/assemble.py
    python3 scripts/colour.py
    python3 scripts/encodes.py
    python3 scripts/colour.py
    python3 scripts/verify.py
    python3 scripts/flow14.py
    ;;
  *) echo 'bash release.sh check | samples [135 207 532] | curves | controls | covers | looks | pins | master';;
esac
