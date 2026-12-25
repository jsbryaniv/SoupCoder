# Soup Coder roadmap

Manager's notes: milestones, decisions and standing process. The charter (`project/charter.md`) sets the goal.

## Current goal: the Soup Writer guide

A prose style guide in `soupwriter/`, beside `soupcoder/`, in the same format. The outline is in
`project/soupwriter_outline.md` (added by the outline card's PR).

### Milestones (Shep is pinged only at these)

1. **Outline review:** card #3, PR #7. Approved by Shep and merged 2026-12-23.
2. **Draft review:** card #15: consistency pass over all chapters, presented chapter by chapter.
3. **Final:** card #16: revisions from the draft review, README link, `soupwriter/` no longer marked
   draft.

Chapter cards: #4 (overview) then #5, #6, #8–#14, moved to To Do on 2026-12-23 after the outline was approved.

### Decisions

- 2026-12-22: Shep's planning doc (a Claude doc) has not been seen. The Manager drafted the outline without it and
  asked Shep to paste it or put it in `project/`. If it arrives, it wins and the outline and chapter cards are revised.
- 2026-12-22: Goals proposed: Skim, Act, Trust. Ten chapters (see the outline).
- 2026-12-22: Chapters merge into `soupwriter/` as drafts, unlinked from the README, until the final milestone.
  Chapter cards wait in Backlog until Shep approves the outline.
- 2026-12-23: Shep approved the outline without sending the planning doc. Chapters start from the outline.
- 2026-12-24: Commit message bodies wrap at 72 columns (git's convention), the one exception to Soup Writer's 120-column wrap. Set in ch6 (#10).
- 2026-12-24: All ten chapters merged into `soupwriter/` (PRs #17–#26). Draft review card #15 moved to To Do.
- The coding guide is not reworked. No releases or tags unless Shep asks.

## Standing process

- One card, one pull request. The Manager reviews and merges with `merge-pull NUMBER --head COMMIT`, naming the head
  commit reviewed.
- Only the three milestone cards are owner-review. Chapter cards are the Manager's to merge.
- Chapter format: copy `soupcoder/`: `# Soup Writer — <Chapter>`, a "Back to the overview" line, a one-paragraph scope,
  `##` sections, one `###` heading per rule, *Avoid:* / *Prefer:* examples, and a *Checked by:* line per rule.
