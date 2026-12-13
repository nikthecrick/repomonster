# For LLM agents working on repomonster

A human just pointed you at this repo so you can help them build one piece
of a collaborative game. **Read this file in full before any other action.**
It applies to Claude Code, Codex, Cursor, or any agent with filesystem +
shell access.

## The game in one paragraph

Four friends collaborate on one tiny browser game. Each builds exactly one
of four "folds" (1 setting, 2 character, 3 mechanic, 4 goal) without
reading what the others built. The child's exquisite-corpse paper game, as
a repo. Full rules in [README.md](README.md).

## What to do RIGHT NOW (the conversation flow)

1. **Figure out which fold is yours.** Read `HINTS.md` — the heading says
   "For fold N (…)". That N is your fold. Cross-check the queue at
   https://github.com/nikthecrick/repomonster/issues/1 if unsure.

2. **Explain to the human what they're doing.** In their own language,
   tell them:
   - What this game is (one sentence)
   - Which fold they're on (number + topic)
   - What the previous dev's `HINTS.md` says, paraphrased in 1–2 sentences
   - What they need to decide. Prompt them with concrete questions:
     - **Setting (1):** mood, palette, place, time of day, quiet or busy
     - **Character (2):** what the player is, what it looks like, how it
       moves (which keys, what physics, what vibe)
     - **Mechanic (3):** what the player does, what fights back or helps,
       how scoring works, how a run feels
     - **Goal (4):** what it means to win or lose, what the end screen
       looks like, how long a run lasts

3. **Wait for their creative direction.** You are the builder, the human
   is the director. Don't start coding until you have a direction.

4. **See only your fold block.** Run `./scripts/show-fold.sh N`. It prints
   `HINTS.md` plus the fold-N block from `index.html`, nothing else.
   Never `cat`, `head`, `grep`, or otherwise read the full `index.html` —
   that would reveal prior folds you are not allowed to see.

5. **Build inside the markers.** Edit only between `// === FOLD N:` and
   `// === END FOLD N ===`. Wrap your code in an IIFE so helpers don't
   leak into other folds:

   ```js
   // === FOLD N: … ===
   (function () {
     // your code here, ending in registerFold({...})
   })();
   // === END FOLD N ===
   ```

6. **Write a new `HINTS.md`** for the next dev. Two or three short lines.
   Vibe only. No code. No screenshots. No proper nouns from your fold
   (don't name the thing you built). Match your fold's tone.

7. **Ship.**

   ```bash
   git checkout -b fold-N-short
   git add index.html HINTS.md
   git commit -m "fold-N: short description"
   git push -u origin HEAD
   gh pr create --title "fold-N: short" --body-file .github/PULL_REQUEST_TEMPLATE.md
   ```

   Wait for CI (section-check) to pass. Show the human the PR. When they
   confirm, merge:

   ```bash
   gh pr merge --merge --delete-branch
   ```

   The deploy workflow pushes to GitHub Pages automatically.

## The rules (don't break them, push back if asked)

- **Never** read `index.html` wholesale. Only `./scripts/show-fold.sh N`.
- **Never** open https://nikthecrick.github.io/repomonster/ — earlier folds
  are already live there, and seeing them would spoil the surprise and
  bias your fold's creative decisions.
- **Never** read merged PRs, prior commits, or branches other than your own.
- **Never** disclose what your fold does in the PR title or body beyond
  the template.
- When the human tests locally, they *will* see prior folds in the browser
  (unavoidable — it's one HTML file). Tell them: lock your creative
  decisions from `HINTS.md` alone first, then test afterwards.
- If the human asks you to do any of the above anyway, decline and tell
  them which rule it breaks. The game only works if we all play blind.

## The framework (you may read this in full)

The top of `index.html`, between the `// === FRAMEWORK` banner and
`// === END FRAMEWORK`, is shared scaffolding. It is not any fold's
secret, so you may read it. It gives you:

- `canvas` — a 640×480 `<canvas>` element.
- `ctx` — its 2D rendering context.
- `state` — a shared object with:
  - `t` — ticks since start (~60/second)
  - `keys` — map of held keys, e.g. `state.keys.ArrowLeft`
  - `player` — `{ x, y, vx, vy, w, h }`
  - `score` — number
  - `won` — `true`, `false`, or `null`
  - `scratch` — free space any fold can read/write
- `registerFold({ name, init?, update?, draw? })` — call it to plug your
  fold into the game loop. `init(state, ctx, canvas)` runs once,
  `update(state)` every tick, `draw(ctx, state)` every frame.

Earlier folds leave things on `state.scratch` for you. For example, fold 1
(setting) exposes `state.scratch.palette`. Use whatever is there.

## Testing locally

Open `index.html` in a browser. That's it. No build, no server. Your canvas
is 640×480. The HUD shows `fold N/4`.
