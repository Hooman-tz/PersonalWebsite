#!/usr/bin/env bash
# Build locally, then copy the static files to the old Linux box.
# Usage: SITE_URL=https://example.com HOST=user@old-box.local ./deploy/deploy.sh
set -euo pipefail

: "${HOST:?Set HOST, e.g. HOST=hooman@old-box.local}"
: "${SITE_URL:?Set SITE_URL, e.g. SITE_URL=https://example.com}"
REMOTE_DIR="${REMOTE_DIR:-/var/www/htz}"

npm ci
SITE_URL="$SITE_URL" npm run build

rsync -av --delete dist/ "$HOST:$REMOTE_DIR/"
echo "Deployed to $HOST:$REMOTE_DIR"
