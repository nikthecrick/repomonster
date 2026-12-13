#!/usr/bin/env bash
# show-fold.sh N — print HINTS.md and only fold N's block from index.html.
# This is the only sanctioned way to see what you're plugging into.

set -euo pipefail

N="${1:-}"
if ! [[ "$N" =~ ^[1-4]$ ]]; then
  echo "usage: $(basename "$0") <1|2|3|4>" >&2
  echo "       prints HINTS.md and the given fold's block, nothing else." >&2
  exit 1
fi

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

if [ ! -f HINTS.md ] || [ ! -f index.html ]; then
  echo "error: run from the repomonster repo (HINTS.md and index.html must exist)" >&2
  exit 1
fi

printf '╔══════════════════════════════════════════════════════════════════╗\n'
printf '║  HINTS from the previous dev (your only context)                 ║\n'
printf '╚══════════════════════════════════════════════════════════════════╝\n\n'
cat HINTS.md
printf '\n\n'
printf '╔══════════════════════════════════════════════════════════════════╗\n'
printf '║  Your fold block in index.html — edit INSIDE the markers only    ║\n'
printf '╚══════════════════════════════════════════════════════════════════╝\n\n'
awk -v n="$N" '
  $0 ~ ("=== FOLD " n ":") { p=1 }
  p { print }
  $0 ~ ("=== END FOLD " n " ===") { p=0 }
' index.html
printf '\n'
printf '— reminder: do not open the rest of index.html, prior PRs, or the live game.\n'
