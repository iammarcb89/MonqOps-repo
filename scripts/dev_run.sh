#!/usr/bin/env bash
set -euo pipefail
export HOST="${HOST:-0.0.0.0}"
export PORT="${PORT:-8080}"
echo "Starting dev server on ${HOST}:${PORT} (Ctrl+C to stop)"
exec python3 app.py --host "${HOST}" --port "${PORT}"
