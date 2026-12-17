#!/usr/bin/env bash
# Run ON the old Linux box (Debian/Ubuntu), once, as root or with sudo.
# Installs nginx, creates the web root, and enables the site for your domain.
#   sudo DOMAIN=example.com DEPLOY_USER=hooman ./setup-server.sh
set -euo pipefail

: "${DOMAIN:?Set DOMAIN, e.g. DOMAIN=example.com}"
: "${DEPLOY_USER:?Set DEPLOY_USER, the Linux user that will rsync files in}"
WEB_ROOT="${WEB_ROOT:-/var/www/htz}"
HERE="$(cd "$(dirname "$0")" && pwd)"

if [[ $EUID -ne 0 ]]; then echo "Run with sudo or as root." >&2; exit 1; fi

apt-get update
apt-get install -y nginx rsync

mkdir -p "$WEB_ROOT"
chown -R "$DEPLOY_USER":"$DEPLOY_USER" "$WEB_ROOT"

# Fill in the domain and write the site config.
sed -e "s/^    server_name .*/    server_name $DOMAIN;/" -e "s#/var/www/htz#$WEB_ROOT#g" "$HERE/nginx-site.conf" > /etc/nginx/sites-available/htz
ln -sf /etc/nginx/sites-available/htz /etc/nginx/sites-enabled/htz
# Keep the stock default site, it may be the other project. Set REMOVE_DEFAULT=1 on a box that only serves this site.
if [[ "${REMOVE_DEFAULT:-0}" == "1" ]]; then rm -f /etc/nginx/sites-enabled/default; fi

nginx -t
systemctl enable --now nginx
systemctl reload nginx

# Open web ports if the firewall is active.
if command -v ufw >/dev/null && ufw status | grep -q "Status: active"; then
  ufw allow 'Nginx Full'
fi

echo "nginx is serving $WEB_ROOT for $DOMAIN."
echo "Next: from your laptop, run deploy/deploy.sh with HOST=$DEPLOY_USER@<this-box>."
