# evergreendocs.dev site

The public site at https://evergreendocs.dev is built from this repository and deployed as a
Cloudflare Worker with static assets (worker name: `evergreen-legal`).

- Markdown sources: this folder (`docs.md`, `support.md`, `privacy.md`, `terms.md`, `dpa.md`, `security.md`).
- Site source: `site-src/` (landing page, styles, scripts, images, and `build_site.py`).
- Build: `python3 site-src/build_site.py` → outputs static files (by default to `~/.evergreen-site-build/_site`).
- Deploy: from `~/.evergreen-site-build`, run `npx wrangler deploy` (uses `wrangler.jsonc`,
  worker `evergreen-legal`, assets directory `_site`).
- Custom domains `evergreendocs.dev` and `www.evergreendocs.dev` are attached to the worker.
- Email for support@evergreendocs.dev is separate: inbound via Cloudflare Email Routing →
  Gmail; outbound via Gmail "Send mail as" using Resend SMTP.
