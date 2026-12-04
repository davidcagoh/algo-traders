#!/bin/sh
set -eu

status="$(curl -fsS -u "${FT_API_USERNAME}:${FT_API_PASSWORD}" -m 10 http://freqtrade:8080/api/v1/ping 2>/dev/null || true)"

if printf '%s' "${status}" | grep -q pong; then
  if [ -n "${HEARTBEAT_URL:-}" ]; then
    curl -fsS -m 10 "${HEARTBEAT_URL}" >/dev/null || true
  fi
elif [ -n "${HEARTBEAT_URL:-}" ]; then
  curl -fsS -m 10 "${HEARTBEAT_URL}/fail" >/dev/null || true
fi
