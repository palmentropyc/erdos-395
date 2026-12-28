#!/bin/sh
# Runs the two checks. Usage: sh run_all.sh [python]   or   PYTHON=... sh run_all.sh   (needs numpy)
cd "$(dirname "$0")" || exit 1
PY=${1:-${PYTHON:-python3}}
mkdir -p logs
"$PY" -c 'import numpy' || { echo "numpy is needed"; exit 1; }
for f in check1 check2; do
  "$PY" -c "
import subprocess, sys
try:
    r = subprocess.run([sys.executable, 'code/$f.py'], stdout=open('logs/$f.log', 'w'), stderr=subprocess.STDOUT, timeout=600)
except subprocess.TimeoutExpired:
    sys.exit('time limit')
sys.exit(r.returncode)"
  code=$?
  cat "logs/$f.log"
  if [ $code -ne 0 ] || ! grep -q "^$f: all tests passed\$" "logs/$f.log"; then echo "FAILED $f"; exit 1; fi
done
echo "ALL OK"
