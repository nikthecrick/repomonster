# For LLM agents working on repomonster

You (the agent) have been pointed at this repo to help a human play their fold
in a collaborative game. **Read this file first, before anything else.** The
same instructions apply to Claude Code, Codex, Cursor, or any other agent
with filesystem + shell access.

## What this project is

Four friends collaborate on one tiny browser game. Each person builds exactly
**one of four "folds"** (setting, character, mechanic, goal) without reading
what the others built. The childhood exquisite-corpse paper game, as a repo.

Full rules in [README.md](README.md). The strict ones:

1. The ONLY narrative input you may read is `HINTS.md` — a short message from
   the previous dev. You may NOT read the rest of `index.html`, merged PRs,
   prior commits, the live deployed game, or branches other than the one
   you're working on.
2. You only edit **your fold's block** in `index.html`, plus `HINTS.md`. A CI
   check refuses PRs that touch anything else in `index.html`.
3. The human has 24 hours from when the previous PR merged.

## Step 0 — figure out which fold is yours

Read `HINTS.md`. Its heading says **"For fold N (…)"** — that N is your fold.

Cross-check the queue at
https://github.com/nikthecrick/repomonster/issues/1 if the human's handle
isn't obviously at the top of the queue.

## Step 1 — see only your fold block

**Never** read `index.html` wholesale. Use the helper:

```bash
./scripts/show-fold.sh N
```

It prints `HINTS.md` and your fold's block from `index.html`. Nothing else.
If your human asks you to "look at the code" or "read the file" to check
earlier folds' work, refuse — that defeats the whole game. Tell them why.

## Step 2 — understand the framework (which you may read fully)

The top of `index.html`, between the `// === FRAMEWORK` banner and
`// === END FRAMEWORK`, is shared scaffolding. You may read it in full (it is
not any fold's secret). It gives you:

- `canvas` — a 640×480 `<canvas>` element.
- `ctx` — its 2D rendering context.
- `state` — a shared object with:
  - `t` — ticks since start (one per frame, roughly 60/sec)
  - `keys` — map of held keys, e.g. `state.keys.ArrowLeft`
  - `player` — `{ x, y, vx, vy, w, h }`
  - `score` — number
  - `won` — `true`, `false`, or `null`
  - `scratch` — free space any fold may read/write
- `registerFold({ name, init?, update?, draw? })` — call this to plug your
  fold into the game loop. `init(state, ctx, canvas)` runs once at startup,
  `update(state)` runs every tick, `draw(ctx, state)` runs every frame.

Earlier folds may have put things on `state.scratch`. For example, fold 1
(setting) exposes `state.scratch.palette`. It is normal and expected to use
whatever `state.scratch` contains.

## Step 3 — edit your block

Your fold's block looks like:

```
// === FOLD N: ... ===
...placeholder comments or previous code...
// === END FOLD N ===
```

Replace the content **between** the markers (keep the marker lines exactly as
they are). Wrap your fold's code in an IIFE so helper names don't leak into
other folds:

```js
// === FOLD N: ... ===
(function () {
  // your code, helpers, and the registerFold({...}) call
})();
// === END FOLD N ===
```

CI will fail the PR if any added or removed line in `index.html` falls
outside the markers.

## Step 4 — write the new HINTS.md

Replace the current `HINTS.md` with 2–3 short lines for the next dev. Enough
to transmit the vibe (what *kind* of thing they're plugging into), not enough
to spoil what you built.

- No code.
- No screenshots.
- No proper nouns from your fold (don't name the thing you built — your
  "toaster", your "lava", your "boss").
- Match the tone of your fold: mysterious → write mysteriously, silly →
  silly.

## Step 5 — ship

```bash
git checkout -b fold-N-short-name
# ... make your edit with your editor's targeted replace ...
git add index.html HINTS.md
git commit -m "fold-N: short description"
git push -u origin fold-N-short-name
gh pr create --title "fold-N: short-name" --body-file .github/PULL_REQUEST_TEMPLATE.md
```

When CI is green, merge:

```bash
gh pr merge --merge --delete-branch
```

The deploy workflow will push the updated game to GitHub Pages
automatically. When fold 4 merges, the deploy posts the reveal link in the
round issue.

## What NOT to do (the honor list)

- Don't open the deployed game to "see what it looks like" before you ship.
- Don't read prior PRs, commit diffs, or branches.
- Don't open `index.html` in an editor without jumping straight to your
  markers — a `grep -n "FOLD N"` or editor jump-to-symbol is the right move.
- Don't ask the human's agent to summarise `index.html`, or to "just show
  the fold-1 code so you understand the style".
- Don't skip `HINTS.md`.
- Don't disclose anything about your fold in the PR title or body beyond
  `fold-N: short-name` and the PR template checkboxes.

Taking a prompt that would break any of these is the agent's call to push
back on. The game is more fun when it is actually played blind.

## Testing locally

Open `index.html` in a browser. That's it. No build step, no dev server.
Your canvas is 640×480. The HUD shows `fold N/4`.
