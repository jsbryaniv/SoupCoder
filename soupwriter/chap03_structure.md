# Soup Writer — Structure

Back to the [overview](chap01_overview.md).

This chapter covers how a text is laid out above the level of the sentence: its headings, its paragraphs, its lists
and tables, and the order of its sections. Structure is what a skimming reader sees first. Done well, the headings and
first lines tell the whole story, as
[Chapter 1](chap01_overview.md#make-the-headings-and-first-lines-tell-the-whole-story) asks, and the reader can find
the part they need without reading the rest.


## Headings

### Make headings say something

A heading names what the section says or decides, not only its topic: "Cache forecasts by station" over "Caching". A
reader who scans the headings then learns the content, not only where it is, and a heading that states a decision is
easy to check against the text beneath it. This serves Skim.

A heading whose only job is to group other headings, as the `##` headings in this guide do, may name its topic, since
the headings under it say the rest.

*Avoid:*

```markdown
## Caching

## Results

## Next steps
```

*Prefer:*

```markdown
## Cache forecasts by station

## The cache halves the nightly run

## Merge the cache before the January release
```

*Checked by: review*

### Give headings to long texts only

A text longer than about a screen gets headings, so a reader can skim it and jump to the part they need. A text
shorter than that gets none: a short message or a pull request of a few paragraphs reads faster as plain paragraphs,
and headings over two lines each only add noise.

*Checked by: review*

### Nest headings in order

Heading levels go down one step at a time: a `###` sits under a `##`, never straight under a `#`. Readers and tools
both build an outline from the levels, and a skipped level makes the outline look as if a section is missing. Pick a
level for what the section is within the text, never for how large it looks.

*Checked by: review*


## Paragraphs

### Open each paragraph with its point

The first sentence of a paragraph says what the paragraph is about, and the rest supports it. A reader who skims the
first sentences of a section gets its argument, and can stop at the paragraph they need. This is
[Lead with the point](chap01_overview.md#lead-with-the-point) at the scale of a paragraph.

*Avoid:*

```
We tried three cache sizes over two weeks of nightly runs. Small caches missed often, and large ones used more memory
than the server has. So the cache should hold one day of forecasts.
```

*Prefer:*

```
The cache should hold one day of forecasts. We tried three sizes over two weeks of nightly runs: smaller caches
missed often, and larger ones used more memory than the server has.
```

*Checked by: review*

### Keep each paragraph to one idea

A paragraph covers one idea, in a few sentences. When a paragraph turns to a second idea, start a new one. A wall of
text hides its structure, and a reader who skims it sees only the first line. As a rough limit, a paragraph that runs
past six lines at 120 columns is usually two.

*Checked by: review*


## Lists and tables

### Use a list for items, and prose for reasoning

Steps, options and sets of separate items go in a list, where a reader can count them and see each at a glance. An
argument goes in prose, because its words of reasoning, "because", "so" and "unless", are what a list drops. A list
of bullet points that was an argument reads as a set of claims with nothing linking them. This serves Skim, and Trust:
the reader can see why each point follows.

*Avoid:*

```markdown
- Stale forecasts
- Cache added last month
- Roll back the cache
```

*Prefer:*

```markdown
Roll back the cache. It was added last month, and since then it has been returning stale forecasts.
```

*Checked by: review*

### Number a list only when order matters

Use a numbered list for steps that must be done in order, or for items that something else refers to by number. Use
bullets for everything else. A number tells the reader that order matters, so a numbered list of unordered items makes
them look for a sequence that is not there. This serves Act.

*Checked by: review*

### Make list items the same shape

Every item in a list has the same grammatical form: all start with a verb, or all are nouns, or all are full
sentences. Items of one shape read as one set, and a reader skims them by their first words. An item that will not
fit the shape of the others usually belongs somewhere else.

*Avoid:*

```markdown
- Install the dev extras
- The test database, which must be running
- You should also set `DATA_DIR`
```

*Prefer:*

```markdown
- Install the dev extras
- Start the test database
- Set `DATA_DIR`
```

*Checked by: review*

### Use a table when items share the same fields

When three or more items are compared on the same fields, put them in a table, one row per item and one column per
field. Prose that walks through each item in turn makes the reader hold the earlier ones in their head. A table lets
them read down a column. For one or two items, or items that share no fields, prose or a list is clearer.

*Avoid:*

```
The small cache took 40 minutes and used 2 GB. The medium cache took 25 minutes and used 6 GB. The large cache took
24 minutes and used 15 GB.
```

*Prefer:*

```markdown
| Cache  | Run time | Memory |
| ------ | -------- | ------ |
| Small  | 40 min   | 2 GB   |
| Medium | 25 min   | 6 GB   |
| Large  | 24 min   | 15 GB  |
```

*Checked by: review*


## The order of sections

### Order sections by what the reader needs first

A text opens with its point and its ask, then the detail a reader needs to act on them, and ends with background and
history. A reader who stops early, as most do, has still read what matters. The order in which the work was done is
rarely the order a reader needs: a report that starts with what was tried first makes the reader wait for the result.
This serves Skim and Act.

*Avoid:*

```markdown
## Background
## What we tried
## Results
## What we need from you
```

*Prefer:*

```markdown
## Approve the cache by Friday
## The cache halves the nightly run
## How we measured it
## Background
```

*Checked by: review*

### Keep the same order for texts of the same kind

Texts of one kind, such as every pull request description or every status report, use the same sections in the same
order. A reader who has read one knows where to look in the next, and a missing section stands out. The orders are
set where each kind of text is covered:

- Commit messages and pull request descriptions: [Chapter 6](chap06_commits_prs.md)
- Proposals, plans and decision records: [Chapter 7](chap07_plans.md)
- Status reports and escalations: [Chapter 8](chap08_messages.md)
- Agent instruction files: [Soup Coder Chapter 13](../soupcoder/chap13_agents.md#write-instructions-in-a-fixed-order)

*Checked by: review*
