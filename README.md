# HTZ: personal site

Static site (Astro) for Hooman Tavakolizadeh: pitch, work, publications, about, writing, contact.
The build is plain HTML, CSS and a few SVGs, so any web server can host it.

## Edit the content

- `src/config/site.ts`: name, tagline, email (leave blank to hide), and all external links.
- `src/pages/index.astro`: the home pitch and featured work.
- `src/pages/work.astro`: projects and publications. Paper titles marked TODO are paraphrased; replace them with the exact titles from the DOI pages.
- `src/pages/about.astro`: bio and timeline.
- `src/content/writing/*.md`: blog posts. Front matter: `title`, `summary`, `date`, `draft`.
- `public/logo.svg`: the mark.

## Run locally

Requires Node 18.20+ or 20+.

```bash
npm install
npm run dev        # http://localhost:4321
```

## Build

```bash
SITE_URL=https://your-domain.example npm run build
```

Output goes to `dist/`. Copy that folder to any web server.

## Host it on an old Linux machine

These steps assume Debian or Ubuntu, nginx, and a domain you control.

1. Install nginx on the old box:

   ```bash
   sudo apt update && sudo apt install -y nginx rsync
   sudo mkdir -p /var/www/htz && sudo chown "$USER":"$USER" /var/www/htz
   ```

2. Copy `deploy/nginx-site.conf` to `/etc/nginx/sites-available/htz`, change `server_name` to your domain, then:

   ```bash
   sudo ln -s /etc/nginx/sites-available/htz /etc/nginx/sites-enabled/
   sudo rm -f /etc/nginx/sites-enabled/default
   sudo nginx -t && sudo systemctl reload nginx
   ```

3. Build on your laptop and push the files to the box:

   ```bash
   HOST=hooman@old-box.local SITE_URL=https://your-domain.example ./deploy/deploy.sh
   ```

   `deploy.sh` runs `npm ci` and the build, then `rsync`s `dist/` to `/var/www/htz`.

4. HTTPS and public access:
   - Point your domain's A record at your home IP.
   - Forward ports 80 and 443 on your router to the old box.
   - Easiest HTTPS: swap nginx for Caddy and use `deploy/Caddyfile`. Caddy obtains and renews certificates automatically. Install it from the official Caddy docs for your distro.
   - A home connection with a changing IP needs dynamic DNS, or a tunnel such as Cloudflare Tunnel, which avoids opening ports.

The site is static, so the old box only serves files. It does not need Node running on it.

## Notes

- No web fonts, analytics or third-party scripts are loaded. Add analytics only if you decide you want them.
- The contact page has no form. Set `email` in `site.ts` to show a mailto link, or add a form service later.
