# Soup Writer — Plans and Proposals

Back to the [overview](chap01_overview.md).

This chapter covers the texts that look ahead: proposals that ask for a decision, plans and roadmaps that set out the
work, and decision records that keep what was decided. It sets the sections each one has, in order, as
[Chapter 3](chap03_structure.md#keep-the-same-order-for-texts-of-the-same-kind) promises. Each order puts what the
reader must decide or do first, as
[Chapter 3](chap03_structure.md#order-sections-by-what-the-reader-needs-first) asks, and the background last.


## Proposals

### Put the decision asked for in the first line

A proposal that needs a yes or no says so before it argues for it, and names the alternative turned down. A reader
who knows what they are deciding reads the argument as evidence for or against it. A reader who does not know reads
the argument as background, and reaches the question only at the end, if they get there. Naming the alternative shows
the choice was weighed, and lets the reader disagree with the right thing. This serves Act and Trust.

*Avoid:*

```markdown
# Forecast caching

The nightly run has been getting slower. Over the last month it went from 25 to 40 minutes, and it hit the provider's
rate limit twice. We looked at a few options...
```

*Prefer:*

```markdown
# Cache forecasts by station, not by report

Decision asked: approve a per-station forecast cache, instead of buying the provider's higher rate limit. The cache
cuts the nightly run from 40 to 18 minutes and costs nothing; the higher limit costs $200 a month and leaves the run
at 40 minutes.
```

*Checked by: review*

### Give every proposal the same sections

A proposal has these parts, in this order, leaving out any that would be empty:

1. **The decision asked for**: what, who decides, and by when.
2. **The recommendation**, and why.
3. **The alternatives turned down**, and why each lost.
4. **The cost and the risks**: money, time, what could go wrong, and what would undo it.
5. **What happens on a yes**: the first steps, and who takes them.
6. **Background**, for the reader who needs it.

A reader who stops after the first two parts knows what is asked and what the writer thinks. A reader who wants to
push back finds the alternatives and risks in the same place in every proposal. This serves Skim and Act.

*Checked by: review*

### Name who decides, and by when

A proposal names the person or group who makes the call and the date it is needed by, and says what happens if no
answer comes. A proposal addressed to "the team" with no date is read by everyone and decided by no one. This serves
Act.

*Avoid:*

```
Thoughts welcome on whether we should cache forecasts.
```

*Prefer:*

```
The project lead decides by 2027-01-08, so the cache can ship with the January release. With no answer by then, the
release goes out without it.
```

*Checked by: review*

### State the costs and risks as plainly as the benefits

A proposal says what its recommendation costs and what could go wrong with it, in the same detail as what it gains.
A proposal that reads as a sales pitch makes a careful reader look for what was left out, and distrust the rest. Say
what would show the choice was wrong, and how it would be undone. This serves Trust.

*Avoid:*

```
The cache makes the nightly run faster and has no downsides.
```

*Prefer:*

```
The cache can serve a forecast up to a day old if the provider revises it. If that shows up in the morning report,
setting `CACHE_FORECASTS=0` turns the cache off without a release.
```

*Checked by: review*


## Plans and roadmaps

### Give every plan the same sections

A plan has these parts, in this order, leaving out any that would be empty:

1. **The goal**: what the work is for, in a sentence or two.
2. **Done when**: what will be true when the work is finished.
3. **The steps**, numbered, each one a piece of work someone can pick up and finish.
4. **Out of scope**: what the plan does not cover.
5. **Open questions and risks**, each with who will answer it.

A reader who opens a plan to decide whether to join, fund or wait on it learns that from the first two parts. The
steps come after, for the people doing the work. This serves Skim and Act.

*Checked by: review*

### Say what done looks like

A plan states its finish line as something a reader can check: a file merged, a figure reached, a test passing. "Done
when" is a fact about the world, never a feeling such as "the cache is solid". Without a finish line, work stops when
people get tired of it, and no one can say whether the plan succeeded. This serves Act and Trust.

*Avoid:*

```
Done when: caching is in good shape.
```

*Prefer:*

```
Done when: the nightly run finishes in under 20 minutes on five nights in a row, with the cache on.
```

*Checked by: review*

### Say what the plan does not cover

A plan lists the work it leaves out, especially work a reader might expect it to include. A boundary written down
stops the plan from growing a step at a time, and tells a reader where to take the work it leaves out. This serves
Act.

*Checked by: review*

### Date every status and decision

A plan or roadmap that lives over weeks gives every status change and decision its date, written in full as
`2026-12-24`. Words like "recently", "next week" or "last Tuesday" lose their meaning as soon as the text is read on
a different day, and a plan is read on many. A dated line also shows the reader how old it is. This serves Trust.

*Avoid:*

```markdown
- Cache design approved last week. Step 2 starts soon.
```

*Prefer:*

```markdown
- 2026-12-23: Cache design approved. Step 2, the station key, starts 2027-01-04.
```

*Checked by: review*


## Decision records

### Record each decision with its date, its reason and the alternative turned down

A decision record, such as a line in a roadmap or an entry in the [journal](../soupcoder/chap13_agents.md#the-journal),
has four parts, in this order: the date, what was decided, why, and the alternative turned down. The reason is what a
later reader needs most, since they want to know whether the decision still holds. A decision recorded without it
gets reargued every time someone new finds it. This serves Trust.

*Avoid:*

```markdown
- Commit bodies wrap at 72.
```

*Prefer:*

```markdown
- 2026-12-24: Commit message bodies wrap at 72 columns, not 120, because `git log` indents them and most git tools
  assume 72.
```

*Checked by: review*

### Replace a decision with a new one, never by editing it

A decision that changes gets a new, dated record that says what it replaces and why, and the old record stays as it
was. Editing the old record erases what was known when it was made, and a reader can no longer tell why work done
under it looks the way it does. This is the rule
[Soup Coder](../soupcoder/chap13_agents.md#never-edit-old-journal-entries) sets for the journal, applied to every
decision record. This serves Trust.

*Checked by: review*
