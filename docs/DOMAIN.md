# Hosting + free domain — how the pieces fit

**Short answer: yes.** Both GitHub Pages and Cloudflare Pages accept a custom
domain (including a free subdomain) as long as you control its DNS records.
You claim a free name, add one CNAME record pointing at the host, verify, done.

## The setup (all $0)

```
Reader ──► dailyfold.sryze.cc        (free Stackryze subdomain, your DNS)
                │  CNAME + TXT records you paste into the Stackryze dashboard
                ▼
         Cloudflare Pages ──► daily-fold.pages.dev     (primary host)
         GitHub Pages     ──► straightlinuxer.github.io/daily-fold  (mirror)
```

Either host works alone. Running both mirrors costs nothing and the site uses
relative paths, so it behaves identically on `*.pages.dev`, `*.github.io/…`,
and your free domain.

## Step 1 — Claim the free domain (the only manual, account step)

1. Go to the Stackryze dashboard: <https://domain.stackryze.com> and sign up.
2. Claim a name under one of their zones, e.g. `dailyfold.sryze.cc`,
   `dailyfold.indevs.in`, `dailyfold.ryzedns.org` or `dailyfold.nx.kg`.
3. Open that name's DNS panel — you'll add records there in step 3.

(Alternatives if Stackryze is full: `is-a.dev` — open a PR adding
`domains/dailyfold.json` to the is-a-dev/register repo; approval takes a few
days but is very durable for public projects. Avoid DuckDNS here: it only
offers A records, and Pages custom domains need CNAME.)

## Step 2 — Publish the site (pick one host; both is fine)

**Cloudflare Pages (recommended):** dash → *Workers & Pages → Create → Pages →
Connect to Git* → select this repo. Build settings: framework preset **None**,
build command **empty**, output directory **`.`**. Every push to `main`
deploys to `<project>.pages.dev` automatically.

**GitHub Pages:** this repo already has `.github/workflows/pages.yml`.
Repo *Settings → Pages → Source: GitHub Actions* once, and every push deploys
to `straightlinuxer.github.io/daily-fold/`.

## Step 3 — Point the free domain at the host

**→ Cloudflare Pages:** in your Pages project, *Custom domains → Set up a custom
domain* → enter `dailyfold.sryze.cc`. Cloudflare shows two records to add
(where your domain is *not* on Cloudflare DNS, it asks for a CNAME plus a TXT
verification record):

| Type | Host | Value |
|---|---|---|
| CNAME | `dailyfold` | `<your-project>.pages.dev` |
| TXT | `_cf-custom-hostname.dailyfold` | *(value shown by Cloudflare)* |

Paste them into the Stackryze DNS panel for `dailyfold.sryze.cc`, wait for
Cloudflare to report the domain **Active**, then tick *Always use HTTPS*.

**→ GitHub Pages:** repo *Settings → Pages → Custom domain* → enter the name
(this writes the `CNAME` file for you). At Stackryze add:

| Type | Host | Value |
|---|---|---|
| CNAME | `dailyfold` | `straightlinuxer.github.io` |

Wait for the green "domain verified" state, then enable *Enforce HTTPS*.

> Don't commit a live `CNAME` file (see `CNAME.example`) until the DNS record
> exists — GitHub flags an unverified custom domain as a configuration error.

## Caveats worth knowing

- **Subdomain only on external DNS.** Cloudflare Pages can't put an *apex*
  (root) domain on a third-party DNS zone — free subdomains are subdomains
  anyway, so this costs you nothing. If you later buy a real domain (~$2–10/yr),
  move its DNS to Cloudflare (free) and the apex works with one click.
- **Free zones can reclaim names.** Keep the `*.pages.dev` / `*.github.io`
  URLs canonical in your profiles; treat the free domain as a pretty alias.
  is-a.dev is the more durable free option for an open-source repo.
- **One domain, one host.** DNS can only point at one target — choose CF or GH
  as primary; the other stays a live mirror anyone can reach directly.

## The newsroom loop (steady state)

```
systemd timer (4×/day) ─► scripts/newsroom-run.sh
                            ├─ scripts/scout.py      (RSS + HN sweep, dedupe)
                            ├─ opencode agent        (NEWSROOM.md: verify, write, edit)
                            └─ scripts/publish.sh    (validate → commit → push)
GitHub Pages + Cloudflare Pages redeploy on every push. Total cost: $0.
```
