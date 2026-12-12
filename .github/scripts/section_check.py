#!/usr/bin/env python3
"""Fail a PR that edits index.html outside its declared fold.

Reads PR_TITLE, BASE_SHA, HEAD_SHA from the environment. The PR title must
contain `fold-N` (1..4). Any added or removed line in index.html must fall
strictly inside that fold's markers. HINTS.md changes are always allowed.
Changes to other files are allowed (README edits, PR template, etc.) but
flagged for the maintainer to notice.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys


def sh(*args: str) -> str:
    return subprocess.check_output(list(args), text=True)


def file_at(rev: str, path: str) -> list[str]:
    try:
        return sh("git", "show", f"{rev}:{path}").splitlines()
    except subprocess.CalledProcessError:
        return []


def fold_range(lines: list[str], n: str) -> tuple[int | None, int | None]:
    start = end = None
    for i, line in enumerate(lines, start=1):
        if f"=== FOLD {n}:" in line:
            start = i
        if f"=== END FOLD {n} ===" in line:
            end = i
    return start, end


def main() -> int:
    pr_title = os.environ["PR_TITLE"]
    base = os.environ["BASE_SHA"]
    head = os.environ["HEAD_SHA"]

    m = re.search(r"fold[- ]?([1-4])", pr_title, re.I)
    if not m:
        print("::error::PR title must contain 'fold-N' where N is 1..4")
        return 1
    fold = m.group(1)
    print(f"Declared fold: {fold}")

    # Changed files between base and head.
    name_status = sh("git", "diff", "--name-only", f"{base}..{head}").splitlines()
    name_status = [f for f in name_status if f.strip()]
    print(f"Files changed: {name_status or '(none)'}")

    if "index.html" not in name_status:
        print("No changes to index.html — nothing to enforce.")
        return 0

    head_lines = file_at(head, "index.html")
    base_lines = file_at(base, "index.html")
    h_start, h_end = fold_range(head_lines, fold)
    b_start, b_end = fold_range(base_lines, fold)
    if None in (h_start, h_end, b_start, b_end):
        print(f"::error::Could not find both === FOLD {fold}: === and === END FOLD {fold} === markers")
        return 1

    diff = sh("git", "diff", "--unified=0", f"{base}..{head}", "--", "index.html")

    bad: list[str] = []
    hunk_re = re.compile(r"^@@ -(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@")
    for line in diff.splitlines():
        hm = hunk_re.match(line)
        if not hm:
            continue
        b_at = int(hm.group(1))
        b_len = int(hm.group(2)) if hm.group(2) is not None else 1
        h_at = int(hm.group(3))
        h_len = int(hm.group(4)) if hm.group(4) is not None else 1

        for ln in range(b_at, b_at + b_len):
            if ln <= b_start or ln >= b_end:
                bad.append(f"removed line {ln} in index.html is outside fold {fold} (lines {b_start + 1}..{b_end - 1})")
        for ln in range(h_at, h_at + h_len):
            if ln <= h_start or ln >= h_end:
                bad.append(f"added line {ln} in index.html is outside fold {fold} (lines {h_start + 1}..{h_end - 1})")

    if bad:
        for b in bad:
            print(f"::error::{b}")
        return 1

    print(f"OK — all index.html changes stay inside fold {fold}.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
