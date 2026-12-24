# Soup Writer — Commits and Pull Requests

Back to the [overview](chap01_overview.md).

This chapter covers the text that travels with a change: commit messages, pull request titles and descriptions, and
review comments. It sets the sections each one has, in order, as
[Chapter 3](chap03_structure.md#keep-the-same-order-for-texts-of-the-same-kind) promises, and the one exception to the
120-column wrap that [Chapter 4](chap04_formatting.md#wrap-prose-at-120-columns-in-files) sets.


## Commit messages

### Write the subject as a command, under about 50 characters

The first line of a commit message says what the commit does, as a command: "Add station cache", "Fix stale forecasts
in the morning report". It starts with a capital, ends with no full stop, and stays under about 50 characters, so it
fits in `git log --oneline` and in the lists that hosting sites show. A reader scanning the history reads only
subjects, so each one names the change, never the work done to make it: "Fix tests" or "Address review" tells them
nothing. This serves Skim.

*Avoid:*

```
updated some files for the cache stuff + fixed tests.
```

*Prefer:*

```
Cache forecasts by station
```

*Checked by: review*

### Give the body the reason, then what the diff cannot show

When the subject is not enough, a blank line follows it and then the body, in this order:

1. Why the change was made: the problem, the request or the decision behind it.
2. What the diff cannot show: an effect elsewhere, an approach tried and dropped, a step not done or not checked.
3. Trailers, such as `Co-Authored-By:`, last, each on its own line.

The diff already shows what changed line by line, so the body never repeats it. A commit whose subject says it all has
no body. This serves Trust: a reader running `git blame` years later learns why, which nothing else records.

*Checked by: review*

### Wrap commit bodies at 72 columns

A commit message body is wrapped at 72 columns, and its subject stays under about 50 characters. `git log` indents the
body by four spaces, and many tools that show commits, from terminals to email patches, assume git's 72-column
convention. This is the one exception to the 120-column wrap that
[Chapter 4](chap04_formatting.md#wrap-prose-at-120-columns-in-files) sets for prose in files.

*Avoid:*

```
Cache forecasts by station

The nightly run fetched every station's forecast again for each report, which took 40 minutes last week.
```

*Prefer:*

```
Cache forecasts by station

The nightly run fetched every station's forecast again for each
report, which took 40 minutes and hit the provider's rate limit twice
last week. Forecasts are now fetched once per station and reused.

The cache is not cleared between runs yet; a stale entry lasts until
the next day's fetch overwrites it.
```

*Checked by: review*


## Pull requests

### Title a pull request like a commit subject

A pull request title says what the change does, as a command, in the same form as a commit subject: "Cache forecasts
by station". It is what a reviewer sees in their list of open requests and what the merge commit records, so it names
the change, never the branch, the ticket number alone or "WIP". This serves Skim.

*Checked by: review*

### Open a PR description with what changed and why

A pull request description opens with what changed and why, then how it was tested, then what the reviewer must
decide. Never a file-by-file list of the diff: the reviewer has the diff, and a list of files tells them what they can
already see, not what they need to know. A description has these parts, in this order, leaving out any that would be
empty:

1. **What changed and why**, in a sentence or two.
2. **How it was tested**: what was run and what it showed, and what was not tested.
3. **What the reviewer must decide**: the open questions, the risky part to look at, or "nothing beyond the usual
   review".
4. **Follow-ups**: work left for later, out of this change's scope.

A short description is these parts as plain paragraphs, with no headings, as
[Chapter 3](chap03_structure.md#give-headings-to-long-texts-only) asks. This order puts the point first and the ask
right after, as [Chapter 3](chap03_structure.md#order-sections-by-what-the-reader-needs-first) asks. This serves Skim
and Act.

*Avoid:*

```markdown
## Changes

- `src/forecast/cache.py`: added `StationCache`
- `src/forecast/fetch.py`: call the cache
- `tests/test_fetch.py`: updated
```

*Prefer:*

```markdown
Caches forecasts by station, so the nightly run fetches each station once instead of once per report. The run took
40 minutes and hit the provider's rate limit twice last week.

`pytest` passes. I ran the nightly job against last Tuesday's data: it took 18 minutes and made 212 requests instead
of 1,480. I did not test a run where the provider is down.

Please check the cache key in `StationCache`: it uses the station ID and the date, so two runs on one day share
entries. Is that what we want for the rerun case?
```

*Checked by: review*

### Say what was run, and what was not

The testing part of a description names what was run and what it showed: the command, the count, the figure. "Tested
locally" and "should work" tell the reviewer nothing they can check. What was not tested is said in the same place,
as plainly, as [Chapter 1](chap01_overview.md#state-what-was-checked-and-what-was-not) asks. This serves Trust.

*Avoid:*

```
Tested locally, everything looks good.
```

*Prefer:*

```
`pytest` passes (214 tests). The integration tests did not run: they need the staging database, which was down.
```

*Checked by: review*

### Keep the description true as the change grows

When later pushes change what the pull request does, the description is updated to match before review, so it
describes the change as it is, not as it started. A reviewer reads the description first and the diff second; a
description that is out of date sends them looking for something that is no longer there. This serves Trust.

*Checked by: review*


## Review comments

### Say whether a comment blocks the merge

Every review comment says whether it must be fixed before merging. Start it with "Blocking:" when it must, and with
"Optional:" when the author may take it or leave it. A comment with no label leaves the author to guess, and they
either fix every nit or skip something that mattered. This serves Act.

*Avoid:*

```
Hmm, not sure about this name.
```

*Prefer:*

```
Optional: `fetch_all` reads as if it fetches every station, but it takes a list. `fetch_stations` would say so.
```

*Checked by: review*

### Say what to change, and why

A comment that finds a problem says what to do about it and why, not only that something is wrong. "This is wrong"
leaves the author to work out both. When the reviewer does not know the fix, they say so and ask, rather than hint.
This serves Act.

*Avoid:*

```
This won't work.
```

*Prefer:*

```
Blocking: the cache key ignores the forecast date, so tomorrow's run reads today's forecasts. Add the date to the key.
```

*Checked by: review*

### Answer every comment with what was done

The author replies to each comment with what they did: "Fixed in `3f2a9c1`", or why they did not. A comment answered
only by a new push leaves the reviewer to diff the diff to find out. This serves Trust and Act.

*Checked by: review*
