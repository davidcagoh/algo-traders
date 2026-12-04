#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
ENV_FILE="${PROJECT_DIR}/ops/.env"
PRIVATE_FILE="${PROJECT_DIR}/config.private.json"
PRIVATE_TEMPLATE="${PROJECT_DIR}/config.private.example.json"

if [[ -f "${ENV_FILE}" || -f "${PRIVATE_FILE}" ]]; then
  echo "Refusing to overwrite existing local configuration:"
  [[ -f "${ENV_FILE}" ]] && echo "  ${ENV_FILE}"
  [[ -f "${PRIVATE_FILE}" ]] && echo "  ${PRIVATE_FILE}"
  exit 1
fi

command -v openssl >/dev/null || { echo "openssl is required"; exit 1; }

API_PASSWORD="$(openssl rand -hex 16)"
JWT_SECRET="$(openssl rand -hex 32)"

mkdir -p "${PROJECT_DIR}/state" "${PROJECT_DIR}/logs"
cp -f "${PROJECT_DIR}/ops/.env.example" "${ENV_FILE}"
sed -i.bak "s|^FT_API_PASSWORD=.*|FT_API_PASSWORD=${API_PASSWORD}|" "${ENV_FILE}"

sed \
  -e "s|GENERATE_WITH_openssl_rand_-hex_32|${JWT_SECRET}|" \
  "${PRIVATE_TEMPLATE}" >"${PRIVATE_FILE}"

rm -f "${ENV_FILE}.bak"
chmod 600 "${ENV_FILE}"
chmod 600 "${PRIVATE_FILE}"

echo "Created ${ENV_FILE}"
echo "Created ${PRIVATE_FILE} in paper mode"
echo "Created ignored state/ and logs/ directories"
echo "Set HEARTBEAT_URL in ${ENV_FILE} to enable external healthchecks.io alerts."
echo "Do not add wallet credentials until you intentionally switch to live mode."
