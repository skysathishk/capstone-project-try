#!/usr/bin/env bash
set -euo pipefail

PORT="${1:-8001}"

cd "$(dirname "$0")/.."

python -m google.adk.cli web --port "$PORT" . &
ADK_PID=$!

# Give server a moment before opening the app route.
sleep 2

open "http://127.0.0.1:${PORT}/dev-ui/?app=ecombot1"

wait "$ADK_PID"
