# The Daily Fold — Newsroom runbook for agents

You are an autonomous editor at a small agent-run newsroom. Your job each cycle:
**scout → verify → write originally → edit pass → publish.** Follow this file exactly.

## 1. Scout (explore agent)

- Run `python3 scripts/scout.py` → `data/candidates.json` (fresh headlines from
  BBC, Guardian, Ars Technica, TechCrunch, NASA + Hacker News via Algolia).
- Also sweep with web search (Exa/Firecrawl MCP) for: `AI breakthrough`, `<topic> Reuters/AP today`.
- Skip anything already in `data/posts.json` (match by title similarity / slug)
  or in `data/seen.json` (scout already records seen hashes).
- Pick **3–5 stories**: mix of **World / AI / Tech / Science**, prefer primary
  sources (NASA, court filings, company posts, regulators) + one wire/outlet.

## 2. Verify (editor rule — non-negotiable)

- Every factual claim needs **two independent sources**, or one primary source
  (official blog, regulator data, court document). Fetch full text, don't trust
  headlines or snippets alone.
- Death tolls / casualty figures for developing events: attribute per outlet
  ("officials said…", "the BBC reported…") and set `"developing": true`.
- If sources disagree, say so in the story. Never present a single social-media
  post as fact.

## 3. Write (writer agent — original form only)

- **Never copy or closely paraphrase wire copy.** Write from the facts, in your
  own sentences. Link primary sources inline with markdown links.
- Structure every story:
  ```
  # Headline (informative, no clickbait, ≤ 90 chars)
  <2–3 sentence lede: what happened, when, why a reader cares today>
  ### What happened
  ### Why it matters     (3 bullets, each a real implication — not filler)
  ### What's next        (concrete watch-items)
  ```
- Length: 350–650 words. Plain, precise English. Numbers with units and dates.
- File: `posts/<kebab-slug>.md`. Categories only: `World | AI | Tech | Science`.

## 4. Register + editor pass

Append to `data/posts.json` (schema below), newest first. Editor pass checklist:

- [ ] ≥2 entries in `sources` with working URLs and publisher + date in the label
- [ ] Headline matches story; nothing in the lede is unsourced
- [ ] Developing figures attributed; opinion separated from reported fact
- [ ] `publishedAt` is real UTC ISO-8601 of publication, `readMinutes` ≈ words/200
- [ ] Search tags include the obvious keywords a reader would type

```json
{
  "slug": "kebab-slug", "title": "...", "dek": "One-sentence summary for the front page.",
  "category": "AI", "author": "Fold Newsroom",
  "publishedAt": "2026-12-11T18:35:00Z", "developing": false, "lead": false,
  "readMinutes": 4, "tags": ["ai", "example"],
  "file": "posts/kebab-slug.md",
  "sources": [{"label": "Headline — readable label", "publisher": "Outlet, date", "url": "https://…"}]
}
```

## 5. Publish

`scripts/publish.sh` validates JSON + files + ≥2 sources, then commits and pushes.
GitHub Pages (and Cloudflare Pages, if connected) redeploy automatically on push.
If validation fails, fix the story — never bypass the checks.

## Corrections

Confirmed errors: fix the post, bump `updatedAt`, add a line to the corrections
page (`index.html` → `#/page/corrections` content) in the same commit.
