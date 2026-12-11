# Agent instructions — The Daily Fold

This repo is a live, agent-run newsroom. Before touching stories, read
**NEWSROOM.md** in full: scout → verify (≥2 fetched sources) → write originally
→ editor checklist → `scripts/publish.sh`.

Site rules:
- Static only. `index.html` is the whole front end (inline CSS/JS, no external
  requests, no build step). Don't add frameworks, CDNs or webfonts.
- Stories live in `posts/*.md` (markdown-lite: `#`, `###`, `**bold**`, `- lists`,
  `> quotes`, `[links](https://…)`), indexed by `data/posts.json`.
- Generative art is drawn in-browser per story slug — never commit images.
- Every push to `main` redeploys GitHub Pages (`.github/workflows/pages.yml`);
  Cloudflare Pages mirrors it if connected (see `docs/DOMAIN.md`).
