#!/usr/bin/env bash
# Daily Fold publisher: validate the edition, then commit + push (Pages redeploys itself).
set -euo pipefail
cd "$(dirname "$0")/.."

python3 - <<'PY'
import json, pathlib, sys
posts = json.loads(pathlib.Path("data/posts.json").read_text())
errors = []
for p in posts:
    if not pathlib.Path(p["file"]).exists():
        errors.append(f"{p['slug']}: missing file {p['file']}")
    if len(p.get("sources", [])) < 2:
        errors.append(f"{p['slug']}: needs >= 2 sources (editor rule)")
    if not p.get("title") or not p.get("dek"):
        errors.append(f"{p['slug']}: missing title/dek")
    if p["category"] not in ("World", "AI", "Tech", "Science"):
        errors.append(f"{p['slug']}: bad category {p['category']!r}")
if errors:
    print("EDITOR CHECK FAILED:"); [print(" -", e) for e in errors]; sys.exit(1)
posts.sort(key=lambda p: p["publishedAt"], reverse=True)
pathlib.Path("data/posts.json").write_text(json.dumps(posts, indent=2, ensure_ascii=False) + "\n")
print(f"Editor check passed: {len(posts)} stories, all source-linked.")
PY

if git diff --quiet && git diff --cached --quiet && [ -z "$(git status --porcelain)" ]; then
  echo "Nothing new to publish."; exit 0
fi
git add -A
git commit -m "Fold edition: $(date -u +%F_%H:%M) UTC ($(python3 -c "import json;print(len(json.load(open('data/posts.json'))))") stories)"
git push
echo "Published. GitHub Pages / Cloudflare Pages will redeploy from this push."
