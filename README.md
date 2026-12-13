# repomonster

A fold-and-pass game, for a GitHub repo.

Four friends. One `index.html`. Each friend adds one slice of a tiny browser game
without reading what came before. At the end we unfold the paper, and we get
whatever we get.

Inspired by the childhood **exquisite corpse** / "head, neck, body, legs" paper
game, where you fold the sheet so the next person only sees two pencil marks and
has to guess the rest.

## The four folds

| Fold | You write        | What it owns                                 |
|------|------------------|----------------------------------------------|
| 1    | **Setting**      | Palette, atmosphere, backdrop                |
| 2    | **Character**    | The player sprite, movement, controls        |
| 3    | **Mechanic**     | Obstacles, collectibles, scoring, gameplay   |
| 4    | **Goal**         | Win/lose condition, ending screen            |

Each fold is a clearly-marked block inside [`index.html`](index.html). A tiny
framework at the top gives you a canvas, a game loop, keyboard input, and a
shared `state` object. Your fold registers itself with `registerFold({...})`.

## The rules

1. **Wait your turn.** The queue lives in the pinned issue *Round 1 queue*. You
   are up when the previous fold has been merged (or you are fold 1).
2. **Only read `HINTS.md`.** That is the two pencil marks. Do **not** open
   `index.html` or any other file. Trust yourself.
3. **Only edit your fold's block** in `index.html`, plus `HINTS.md`. CI will
   fail the PR if you touch anything else.
4. **You have 24 hours** from when the previous PR merged. The timer bot will
   nudge you at 20h and 24h. If you miss the window, pass to the next person.
5. **Write the next `HINTS.md`** — two or three short lines for the next dev.
   Enough to connect, not enough to spoil. No code, no proper nouns from your
   fold, no screenshots.
6. **Open the PR** with a title like `fold-2: character`. Merge it yourself
   once CI is green.
7. **No peeking at merged folds** until the final reveal after fold 4. On your
   honor.

## Working with an LLM agent

Using an LLM agent to help build your fold is **allowed and expected**. Whether
you prompt heavily or write it all by hand is your call.

If you point an agent (Claude Code, Codex, Cursor, etc.) at the clone, it
should read [`CLAUDE.md`](CLAUDE.md) first — that file contains the rules it
needs to honour (don't read other folds, don't peek at the live game, only
edit your block). The agent then uses `./scripts/show-fold.sh N` to see
*only* your fold and the current `HINTS.md`, never the whole `index.html`.

A clean kickoff prompt to your agent is one sentence:

> Read CLAUDE.md, then help me build my fold.

The agent will figure out which fold it is from `HINTS.md`'s heading and
walk you through the rest. You verify, you merge.

## Running it locally

Open `index.html` in a browser. That's it — no build, no server.

```bash
open index.html
```

When fold 4 merges, the game auto-deploys to GitHub Pages and the link gets
posted in the round's issue. Everyone sees the full monster for the first time
together.

## Starting a new round

1. Open a new issue titled `Round N queue`, label `round`, and paste the queue
   template (see [`.github/ISSUE_TEMPLATE/round.md`](.github/ISSUE_TEMPLATE/round.md)
   or the previous round's issue).
2. Reset `index.html` by removing the content inside each fold's block, keeping
   the markers.
3. Reset `HINTS.md` to the starter text.
4. The dev at the top of the queue goes first.
