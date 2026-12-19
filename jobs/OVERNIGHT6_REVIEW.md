# Overnight run 6 – review

The queue is [OVERNIGHT6.md](OVERNIGHT6.md). The work is on branch `overnight6` in the worktree
`../Geography_Game-overnight6` and isn't pushed.

## Summary

(written in item Z)

## Sensitive timelines: user check before release

## Decisions to check

## Waiting for data

## Problems

## Per item

### S0 Setup (2026-12-19)

- C: had 125 GB free (the rule is 8 GB).
- Worktree `../Geography_Game-overnight6` on branch `overnight6`, made from main 610c6125.
- `tools/downloads` in the worktree is a **directory junction** to the main folder's `tools/downloads` (git-ignored),
  so builders find the shared downloads. **Before removing this worktree, delete the junction first with
  `rmdir tools\downloads`** (that removes only the link), so nothing follows it into the main folder's downloads.
