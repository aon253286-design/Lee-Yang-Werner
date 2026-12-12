#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1
python generate.py
python calc.py
python verify.py
python audit.py
python sample.py > sample.csv
