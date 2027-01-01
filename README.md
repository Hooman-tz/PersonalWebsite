# hugh re·spect: personal site

Brand: **hugh re·spect** is "Hugh **re**works **spect**roscopy" (said aloud: "huge respect"). The wordmark is `src/components/Wordmark.astro`.

Static site (Astro) for Hugh (Hooman) Tavakolizadeh: pitch, work, publications, about, writing, contact.
The build is plain HTML, CSS and a few SVGs, so any web server can host it.

## Edit the content

- `src/config/site.ts`: name, tagline, target roles, emails and links. `src/config/cv.ts`: CV content and my papers.
- `src/config/projects.ts`: featured projects (Spectra Insight, serds.ca, PulpBrain).
- `src/pages/index.astro`: the home pitch. `work.astro`: projects, methods, publications. `cv.astro`: printable CV. `about.astro`: bio and timeline.
- `src/components/RamanStage.astro` and `src/scripts/raman.ts`: the landing microscope, its topics and sample spectra. `LensStage.astro` and `lens.ts`: the results lens. `SerdsStage.astro` is off the page for now; its first comment says how to restore it.
- `src/content/writing/*.md`: blog posts. Front matter: `title`, `summary`, `date`, `project` (optional; lists the post under Projects), `draft`. Drafts show in `npm run dev` only.
  - `series` (optional) is the part number in the "Raman explained" series. Those posts are listed in reading order and get previous and next links. `updated` (optional) shows a rewrite date.
  - References are Markdown footnotes (`[^key]` in the text, `[^key]: ...` at the end). They render as a numbered "References" list in order of first citation, in ACS format. Every DOI in the series was checked against Crossref in January 2027; check new ones the same way before adding them.
  - Series figures live in `public/images/writing/` and are drawn by `figures/make_figures.py` (numpy and matplotlib). Most are calculated or schematic; the measured ones (spectra of several samples and a map of a rock) use data the Grant Lab already publishes on serds.ca (copies and sources in `figures/data/`). The script prints the numbers the articles quote, so rerun it and update the text together. `figures/make_animations.py` draws the two animated figures in part 2.
  - Equations and symbols are written as `$...$` and typeset with KaTeX at build time.
- `src/components/Mark.astro` and `public/logo-hughrespect-mark.svg`: the mark (detector grid + SERDS difference signal). `public/logo-hughrespect.svg`: the stacked lockup.
- `public/og.png` (1200×630 share card) and `public/apple-touch-icon.png` were rendered from HTML with headless Chrome; re-render them if the name, roles or landing change.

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

## Hosting (current)

Live at https://hughrespect.com, served from the VPS at 77.216.220.103.

- DNS is on Cloudflare (domain registered at Hostinger): `@` A record to the VPS, `www` CNAME to the apex, both DNS only.
- The shared `ramanhub-caddy-1` Docker container owns ports 80/443 and gets the TLS certificates. Its config is `/root/Caddyfile.server` on the VPS; the `hughrespect.com` block serves `/var/www/htz` (mounted at `/srv/htz`) and redirects `www` to the apex. nginx on the VPS is installed but disabled.
- To change Caddy: edit the file in place, then `docker exec ramanhub-caddy-1 caddy validate --config /etc/caddy/Caddyfile` and `caddy reload`. It's shared with other sites, so leave their blocks alone.

Deploy from the laptop:

```bash
HOST=root@77.216.220.103 SITE_URL=https://hughrespect.com ./deploy/deploy.sh
```

`deploy.sh` runs `npm ci` and the build, then `rsync`s `dist/` to `/var/www/htz`. The site is static, so nothing else runs on the server for it. `deploy/nginx-site.conf`, `deploy/Caddyfile` and `deploy/setup-server.sh` are from the earlier old-Linux-box plan and are kept only for reference.

## Notes

- No web fonts, analytics or third-party scripts are loaded. Add analytics only if you decide you want them.
- The contact page has no form. Set `email` in `site.ts` to show a mailto link, or add a form service later.

## Images

- `public/images/` holds graphics taken from the Grant Lab site (serds.ca) and the old Wix site, both yours or the lab's, with credit in the captions.
- Publisher figures (graphical abstracts, journal figures) are deliberately not used. Their reuse terms differ from the lab's own figures, so link to the paper instead.
- The portrait had its EXIF metadata removed before being added.
- After changing the CV, remake `public/Hugh-Tavakolizadeh-CV.pdf` by printing `/cv/` from Chrome.
- Fonts (Anybody and Instrument Sans) come from npm and are bundled into the build.
- Project pictures are `public/images/spectra-insight.webp` and `serds-ca.webp`: replace them when those sites change.
