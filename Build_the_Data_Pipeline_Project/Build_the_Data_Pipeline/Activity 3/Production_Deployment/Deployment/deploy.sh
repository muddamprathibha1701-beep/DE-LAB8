#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT_DIR"
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python "Activity 2/Production_Pipeline/src/run_pipeline.py" --env production
