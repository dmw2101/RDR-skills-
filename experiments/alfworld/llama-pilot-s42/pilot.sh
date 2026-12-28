#!/bin/bash
set -euo pipefail
p=$(cd "$(dirname "$0")" && pwd)
cd "$p/../../.."
source "$HOME/.typesafe.env"
export ALFWORLD_DATA="$p/../llama-144-180-jev-s42/data" PYTHONHASHSEED=42
export PYTHONPATH="$PWD/src:$p/../paired-s42/env/lib/python3.12/site-packages"
exec .venv/bin/python -u "$p/pilot.py" "$@"
