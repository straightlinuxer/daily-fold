# Free domains & subdomains — the full landscape (researched 2026-12-12)

Compiled for The Daily Fold: ranked by **Pages-compatibility** — can it give us
`CNAME → *.pages.dev` / `*.github.io` plus the TXT record Cloudflare wants for
external-DNS verification (or NS delegation to run DNS ourselves)?

**Sources cross-checked:** harys722/free-domains aggregator (**105 services:
74 available / 31 unavailable**, parsed 2026-12-12), js.org wiki *Similar
Services* (ed. Mar 2026), Namestead comparison (Oct 2026, record types),
freedomainkit (checked 2026-12-11), sablekunal/free-subdomains, and provider
READMEs fetched directly (DigitalPlat, DNSHE, Dynu, DuckDNS, Stackryze).
"Available" = aggregator-listed active; only top picks were individually
verified for record types. Free zones change without notice — confirm $0 and
renewal terms at signup.

---

## 🏆 Top picks for The Daily Fold

| # | Service | Example | Why it's top | The catch |
|---|---|---|---|---|
| 1 | **DigitalPlat FreeDomain** | `dailyfold.dpdns.org` | **Bring your own nameservers** → delegate to Cloudflare DNS, then CF Pages works like a normal domain. 5 suffixes, ~500k domains registered, OSS dashboard, 211k★ | Manual review (<48h), signup asks real name/phone/address. ⚠️ Their old Telegram was compromised — only trust `dash.domain.digitalplat.org` |
| 2 | **is-a.dev** | `dailyfold.is-a.dev` | The de-facto dev standard. Full records: A, AAAA, CNAME, MX, TXT, SRV, URL redirect; NS on request. Free forever | PR + volunteer review (24–72h). Personal/dev/OSS projects; commercial reviewed case-by-case |
| 3 | **DNSHE** | `dailyfold.de5.net` | Full records incl. **NS + SRV + CAA**, API, custom nameservers, instant dashboard claim | 1-year term — free renewal only inside last 180 days before expiry (permanent mode exists via their program) |
| 4 | **Stackryze** | `dailyfold.sryze.cc` | Already in hand locally. Dashboard DNS, 4 suffixes (`.sryze.cc .indevs.in .ryzedns.org .nx.kg`) | Younger/smaller than DigitalPlat; subdomain-only |
| 5 | **EU.org** | `dailyfold.eu.org` | Since 1996, oldest free service. You get a **delegated zone** (your NS) — most domain-like thing here that's free forever | Manual human approval, days–weeks; js.org struck its recommendation (2026). Avoid Gmail for their verification mail |
| 6 | **PP.UA** | `dailyfold.pp.ua` | Free to register **and renew** every year via NIC.UA registrars; real DNS panel (CNAME capable) | SMS/Telegram activation, card anti-bot check (not charged), owner details public, max 3/phone/30 days |
| 7 | **Dynu** | `dailyfold.dynu.net` etc. | Since 1997, ICANN registrar. **Never-expire accounts**, records incl. A/AAAA/CNAME/MX/TXT/CAA, many suffixes | Ad-supported dashboard; homelab positioning |
| 8 | **Open Domains** | `dailyfold.is-cool.dev` | Five suffixes (`is-cool.dev`, `is-a-fullstack.dev`, `is-local.org`, `is-not-a.dev`, `localplayer.dev`), PR-based like is-a.dev | Personal/educational/OSS only |
| 9 | **wwxx.uk / kk5.uk** | `dailyfold.wwxx.uk` | Full DNS, **NS delegation to Cloudflare supported**, free yearly auto-renew | Max 3 names/account; signup reportedly works best w/ Gmail/QQ |

**Suggestion:** claim #1 (DigitalPlat → CF) as primary + open the is-a.dev PR as
backup. Both are free; our public repo fits their criteria. Keep
`*.pages.dev` / `*.github.io` as permanent fallbacks either way.

---

## A. Developer subdomain registries (claim in a dashboard or by PR)

All marked ✅ available in the 2026-12-12 aggregator snapshot (74 total incl.
dynamic-DNS + conditional below). Records column only where verified.

| Suffix(es) you get | Service | Claim via | Records / notes |
|---|---|---|---|
| `name.is-a.dev` | is-a.dev | GitHub PR | ✅ A AAAA CNAME MX TXT SRV, NS on request |
| `name.is-a.bot` | is-a.bot | GitHub PR | Sibling of is-a.dev |
| `name.js.org` | js.org | GitHub PR | CNAME→GitHub Pages; **JS projects only**, strict |
| `name.is-cool.dev` +4 more | Open Domains | GitHub PR | OSS/personal only |
| `name.dpdns.org`, `.us.kg`, `.qzz.io`, `.xx.kg`, `.qd.je` | DigitalPlat | Dashboard | ✅ Custom NS delegation, manual review |
| `name.prvcy.page`, `16-b.it`, `32-b.it`, `64-b.it`, `pride.moe`, `pride.ngo` | Open Host | registry.openhost.uk | Dashboard |
| `name.foo.ng` | foo.ng | GitHub | Everyone |
| `name.is-pro.dev`, `is-into.tech` | Is-Cool-Me | GitHub PR | |
| `name.is-a-good.dev` | is-a-good.dev | GitHub PR | |
| `name.is-not.cool` | is-not.cool | GitHub | |
| `name.is-cod.in` | is-cod.in | GitHub PR | |
| `name.thedev.id` | thedev.id | GitHub | Developer identity |
| `name.thedev.me` | thedev.me | GitHub PR | |
| `name.rweb.site` | rweb.site | GitHub | |
| `name.js.cool` | js.cool | GitHub | Chinese OSS projects; Vercel supported |
| `name.ngo.us` | ngo.us | GitHub | **Nonprofits/NGOs only** |
| `name.pp.ua` | PP.UA | NIC.UA registrar | ✅ Free yearly; SMS activation |
| `name.part-of.my.id` | part-of.my.id | GitHub PR | Indonesian |
| `name.cli.rs` | cli.rs | GitHub | **Rust projects only** |
| `name.env.pm`, `jsx.pm` | env.pm | Site | |
| `name.creepers.sbs/.cloud` | creepers | GitHub PR | (Minecraft-y branding) |
| `name.is-a.software` | is-a.software | GitHub | |
| `name.nyc.mn`, `cn.st` (PSL-listed) | PublicZone.org | Application | Free if GitHub repo has **100+ stars** (Dev Program) |
| `name.ill.my.id`, and part-of.my.id family | ill.my.id | GitHub | |
| `name.iz.rs` | iz.rs | Site | Serbian (.rs expensive, hence free sub) |
| `name.sryze.cc` etc. (4) | Stackryze | Dashboard | ✅ DNS panel; local repo `~/FreeDomains` |
| `name.vexr.dev`, `is-local.host` | vexr.dev | Dashboard | Custom DNS mgmt, claims CF-proxy support |
| `name.devs.surf` | devs.surf | Dashboard | ✅ A AAAA CNAME TXT (Namestead) |
| `name.de5.net`, `us.ci`, `cc.cd`, `bot.cd`, `ccwu.cc` | DNSHE | Dashboard/API | ✅ A AAAA CNAME MX TXT NS SRV CAA; renew in last 180d |
| `name.getxyz.de` | getxyz.de | GitHub PR | |
| `name.agentdomains.co`, `makes.fyi` | AgentDomains | GitHub | AI-agent themed |
| `name.eu.cc` | GNAME FreeDomain | Registrar | ⚠️ Commercial registrar program — verify renewal price before trusting |
| `name.moe.page` | moe.page | GitHub (automated) | |
| `name.iths.online` | iths.online | GitHub | Students |
| `name.int.yt` | int.yt / Intent | Dashboard | "Free and permanent" claim |
| `name.isroot.in` | isroot.in | GitHub | APIs/demos |
| `name.id.thatako.net` | thatako.net | Site | |
| `name.nameforge.rf.gd` | NameForge | Site | |
| hosted license pages | mit-license.org | GitHub | Special-purpose (MIT license hosting) |
| `name.fluxcast.dev` | fluxcast | GitOps PR | |
| `name.is-a.stupid.cat` | is-a.stupid.cat | GitHub | Novelty |
| `name.4k.pics` | 4k.pics | Site | |
| `name.is-a.si` etc. | Public Free Suffix | Site | Nonprofit, PSL-oriented |
| `name.runs-on.dev` | runs-on.dev | Site | (≠ runs-at.dev below) |
| `name.is-my.app` | is-my.app | Site | |
| `name.dev-in.tw` | dev-in.tw | Site | Taiwanese devs |
| `name.from-mm.dev` | from-mm.dev | Site | Myanmar devs |
| `name.awesomeprojects.tech` | awesomeprojects.tech | Site | |
| `name.deed.page` | deed.page | API | + static hosting bundled |
| `name.lovie.me` | lovie.me | Dashboard | Anycast DNS + auto-SSL claimed |
| `name.meowed-at.me` | meowed-at.me | Site | Novelty |
| `name.has-a.space` | has-a.space | Site | |
| `name.is-a.wiki` | is-a.wiki | Site | |
| `name.<linkora.top>` | nx1.lol | Dashboard | 1 free hostname, no card |
| `name.the-dev.xyz` | the-dev.xyz | GitHub PR | |
| `name.podu.dev` | podu.dev | GitHub/GitLab sign-in | |
| `name.loves.motorcycles` | loves.motorcycles | Site | Motorcycle enthusiasts |
| `name.owns-a.link` | owns-a.link | Site | |

**Also found (not in the big aggregator):**
`runs-at.dev` (GitHub 30d+ account, full records, 1/account) ·
`wwxx.uk`/`kk5.uk` (above) · `portfilio.live` via Namestead (redirects free;
CNAME/TXT gated behind paid "Resolver" tier — skip for Pages) ·
`heygeeks.in` (hosted profile, no DNS of your own).

## B. Dynamic-DNS providers (free name, your records)

| Provider | Records (verified) | Pages verdict | Catch |
|---|---|---|---|
| **Dynu** | A AAAA CAA **CNAME** MX TXT PTR SPF… many suffixes | ✅ CNAME+TXT | Accounts never expire; ads in dashboard |
| **DuckDNS** | A/AAAA + **one TXT only, no CNAME** | ⚠️ GitHub Pages via A records only; **CF Pages ✗** (needs CNAME) | 5 subdomain cap per account historically; your IP must stay pointed |
| **No-IP** | A only (+port-80 redirect) | ✗ for Pages custom domains | 3 free hostnames, **confirm every 30 days** or lose them |
| **dynv6** | Zones + records; homepage timed out during research | ⚠️ Verify record set on site | IPv6-friendly DDNS |
| **FreeMyIP** | A-focused, no login/expiry | ⚠️ Verify | Minimal |
| **FreeDNS (afraid.org)** | Shared-zone subdomains w/ A/AAAA/CNAME/MX/TXT/NS delegation; 23k+ zones | ✅ CNAME capable | ≤5 subs/account; inactive names reclaimed (~6 mo) |
| **deSEC `dedyn.io`** | — | ⛔ **New registrations suspended** (2026) | deSEC free DNS for domains you own still works |
| **freedns.my** | Full DNS incl. own NS on some suffixes (`kz.ci`, `pvf.cc`, `xyz.ci`) | ✅ NS-capable ones | Invite/GitHub-OAuth signup; renew every 180 days |

Companions (free DNS for a domain you already control): **deSEC**, **Hurricane
Electric (`dns.he.net`)**, **ClouDNS free tier** — pair with any §D domain.

## C. Platform subdomains (hosting gives you the name — instant, no DNS)

| Suffix | Host | Notes |
|---|---|---|
| `project.pages.dev` / `*.workers.dev` | Cloudflare Pages/Workers | Unlimited bandwidth (fair use); our recommended primary |
| `user.github.io` | GitHub Pages | Live today for Daily Fold; public repo on free tier |
| `user.gitlab.io` | GitLab Pages | Works w/ private repos |
| `project.netlify.app` | Netlify | 100 GB BW/mo free tier |
| `project.vercel.app` | Vercel | Hobby plan restricts commercial use |
| `project.onrender.com` | Render | Spins down after inactivity |
| `app.fly.dev` | Fly.io | Generous, card historically required |
| `project.deno.dev` | Deno Deploy | 1M req/mo free |
| `project.web.app` / `.firebaseapp.com` | Firebase Hosting | Google-backed generous tier |
| `app.azurewebsites.net` | Azure App Service | Free F1 tier |
| `project.surge.sh` | Surge | CLI deploys |
| `site.neocities.org` | NeoCities | Static, retro |
| `project.glitch.me` | Glitch | Verify current status before relying |
| `app.replit.app` | Replit | IDE-first |
| `user.pythonanywhere.com` | PythonAnywhere | 1 web app free |
| `user.wixsite.com`, `site.wordpress.com`, `site.carrd.co`, `site.webflow.io`, `blog.blogspot.com`, `site.jimdosite.com` | Site builders | Ads/branding/limits; last resort |
| `name.rf.gd`, `*.awardspace.net`, `*.byethost.com`, `*.x10.mx`, `*.unaux.com` | Legacy free PHP hosting | Unstable tier; avoid for anything real |

## D. Real domains at $0 (first year / conditional — read the renewal!)

| Offer | What | Catch |
|---|---|---|
| **GitHub Student Pack** | `.me` + `.tech` 1yr free; Name.com partner up to ~10 domains (`.live .studio .games .software`…) | Verified students only; renewals full price |
| **Namecheap for Students (nc.me)** | Free `.me` 1yr via Student Pack | Student-verified; ~$20/yr to renew |
| **IONOS** | `.com` free year 1 | Card required, **auto-renew ON** (~$15–20/yr after) |
| **Namecheap promos** | Rotating $0.99/free `.xyz .online .site` etc. | Monthly rotation; cancel before renewal |
| **Porkbun promos** | Occasional free TLDs (`.design`, `.art`…) | Check homepage banner |
| **ola.cv** | `.cv` $0 year 1 w/ code (listed Dec 2026) | ~$10/yr renewal; **verify code still works** |
| **Northwest Registered Agent** | Free `.com` incl. renewals | ⚠️ Requires their ~$125/yr registered-agent service — "free" with a paid leash. Skip unless needed |
| **EU.org / PP.UA / DigitalPlat** | Genuinely $0 forever/renewable | See top-picks table — these are §A, listed here as the closest thing to a free * registrable* name |

## E. Dead / unavailable — don't build on these

From the aggregator's ❌ list (31): `getyourfree.space` (Domains Project),
`is-a.shop`, `openalias.xyz`, `lgbt.sh`, `zone.id` (premium now),
`is-truly-a.pro`, `mod.land`, `is-an.ai`, `jsid.dev`, `now-is.online` (SubFree),
`cluster.ws`/`wip.la`, `is-an.app`, `yeet.su`, `possibly-is.gay`, `is-a.co`,
`withcoding.me`, `is-amaz.ing`, `stole-my.id`, `tilde.tk`, `merahputih.moe`,
`addictedto.beer`, `skillissue.gg`, `estin.pro`, `is-app.top`, `is-a.tech`,
`illust.bio`, `twente.me`, `makesome.cool`, `singlebucks.live`, `is-a.ru`,
`get.prod.page`.

Historical: **Freenom** (`.tk .ml .ga .cf .gq`) stopped new registrations in
early 2023 and never came back; **co.cc** died in 2011. Any site still offering
those is a scam or a zombie.

---

*Rule from the research, worth repeating: never make a free subdomain your only
address. The provider can vanish, reclaim, or change terms — keep the
`*.pages.dev` / `*.github.io` URLs canonical and treat the free domain as a
pretty, disposable alias. For The Daily Fold the aliasing is minutes of DNS work.*
