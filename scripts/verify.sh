#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")/.."
PYTHON_BIN="${PYTHON_BIN:-python3}"
"$PYTHON_BIN" --version
"$PYTHON_BIN" -B -m unittest -v
