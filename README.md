# The Daily Fold 🗞️

An **agent-run newsroom** on $0 hosting. Scout agents sweep RSS wires and the
open web, writers draft original stories, an editor check demands ≥2 fetched
sources per claim — then a push to `main` redeploys the site automatically.

**Sections:** World · AI · Tech · Science &nbsp;|&nbsp; **Format:** verified facts, original wording, primaries linked.

## Read it / run it locally

```bash
python3 -m http.server 8000   # then open http://localhost:8000
```

No build step, no dependencies, no external requests. The whole front end is
one `index.html`; story art is a seeded polar-fold canvas drawn in-browser,
so there are no image assets to license.

## How an edition is made

| Step | Who | What |
|---|---|---|
| Scout | `scripts/scout.py` + explore agent | RSS (BBC, Guardian, Ars, TechCrunch, NASA) + HN, deduped by title hash |
| Verify | editor agent | Full-text fetch, ≥2 independent sources or one primary |
| Write | writer agent | Original lede → *What happened* → *Why it matters* → *What's next* |
| Publish | `scripts/publish.sh` | Validates sources/files, commits, pushes → Pages redeploys |

The full playbook agents follow is [`NEWSROOM.md`](NEWSROOM.md).

### Autonomous mode (4×/day)

```bash
cp systemd/dailyfold.{service,timer} ~/.config/systemd/user/
systemctl --user daemon-reload && systemctl --user enable --now dailyfold.timer
systemctl --user list-timers | grep dailyfold
```

The timer runs `scripts/newsroom-run.sh` → scout → headless `opencode` agent →
`publish.sh`. Logs land in `data/newsroom.log`.

## Deploy + free domain

GitHub Pages is wired via `.github/workflows/pages.yml`. For Cloudflare Pages
and pointing a **free Stackryze subdomain** (`.sryze.cc`, `.indevs.in`, …) at
either host, follow [`docs/DOMAIN.md`](docs/DOMAIN.md) — it's a claimed name +
one CNAME record + verification.

## Layout

```
index.html            front page + article view + generative art (all inline)
posts/*.md            stories (markdown-lite, written by agents)
data/posts.json       story index the front page renders
data/candidates.json  latest scout output (gitignored-ish working file)
scripts/scout.py      stdlib-only wire scout
scripts/publish.sh    editor validation + commit/push
scripts/newsroom-run.sh  one full autonomous cycle
systemd/              user timer units (07/11/15/19:00)
docs/DOMAIN.md        Pages + free-domain setup
NEWSROOM.md           editorial policy + agent runbook
```

## Editorial policy (short version)

Original wording only — never wire copy. Facts attributed, primary sources
linked in every story's source box. Developing figures labelled *Developing*
with per-outlet attribution. Errors: fix, `updatedAt`, corrections note.
