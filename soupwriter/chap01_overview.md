# Soup Writer — Overview

Back to the [overview](chap01_overview.md).

Soup Writer is a style guide for prose written by humans and AI agents alike: docs, READMEs, commit messages, pull
request descriptions, plans, reports and the messages people and agents send each other. It is the companion to
[Soup Coder](../soupcoder/chap01_overview.md), the coding guide in this repository, and works the same way: short
chapters of opinionated rules, each serving a stated goal. This chapter sets out the goals, the principles every later
chapter builds on, how the guide is organized, and how its rules are written and checked.


## The three goals

Every rule in this guide serves at least one of three goals, as Soup Coder's rules serve Glance, Edit and Tooling.

- **Skim.** A reader gets the point from the headings and the first line of each section, without reading every word.
- **Act.** A reader knows what is asked of them, what to do next, and when it is done.
- **Trust.** Every statement is true, specific and checkable; what was not done or not checked is said as plainly as
  what was.

When a rule seems arbitrary, it should be possible to say which of these goals it serves. A rule that serves none of
them does not belong in the guide.

The goals usually agree. When they do not, Trust wins: a report that leaves out a failure is quicker to skim and easier
to act on, and it is wrong. Between Skim and Act there is no fixed ranking; settle it case by case.


## How this guide is organized

The guide is split into chapters, each covering one kind of writing or one part of it:

1. [Overview](chap01_overview.md): goals, principles and how the guide works
2. [Words and Sentences](chap02_words_sentences.md): plain words, short sentences, active voice and filler
3. [Structure](chap03_structure.md): headings, paragraphs, lists and tables
4. [Formatting](chap04_formatting.md): Markdown conventions, code spans, links, emphasis and line width
5. [Docs and READMEs](chap05_docs.md): the prose of project documentation
6. [Commits and Pull Requests](chap06_commits_prs.md): commit messages, PR titles and descriptions, review comments
7. [Plans and Proposals](chap07_plans.md): plans, roadmaps, proposals and decision records
8. [Messages and Reports](chap08_messages.md): chat messages, status reports, questions and escalations
9. [Writing for Agents](chap09_agents.md): prompts, task cards and agent instructions
10. [Accuracy and Tone](chap10_accuracy_tone.md): claims, hedging, praise, apology and confidence

Where the two guides meet, Soup Coder decides what a file contains and Soup Writer decides how its prose reads. What
goes in `docs/` is set by [Soup Coder Chapter 9](../soupcoder/chap09_docs.md), and what goes in agent files by
[Soup Coder Chapter 13](../soupcoder/chap13_agents.md).


## Principles

These rules apply to every kind of writing. The later chapters apply them to one kind at a time.

### Lead with the point

The first sentence of a document, section or message says its conclusion or its ask. Background comes after, for the
readers who need it. Many readers stop after one sentence, and they should still leave with what matters. This serves
Skim, and Act when the point is an ask.

*Avoid:*

```
I started with the nightly job logs, and after comparing a few runs it looks like the timeouts began around when the
cache moved to the new host, so I think we should probably consider rolling that back.
```

*Prefer:*

```
Roll back the cache move: it is causing the nightly job timeouts. They began the night the cache moved to the new
host, and every run since has timed out.
```

*Checked by: review*

### Make the headings and first lines tell the whole story

A reader who reads only the headings and the first sentence of each section knows what the text says. The detail
underneath is for the reader who needs it, and can be skipped without losing the thread. This is the prose form of
Soup Coder's comment over every block: the outline carries the story, and the body backs it up.

*Checked by: review*

### Say what the reader must do

When a text asks something of its reader, it says what they must do, by when, and what counts as done. An ask that is
implied, or buried in a paragraph of status, is not acted on.

*Avoid:*

```
The staging database is nearly full, which might become a problem at some point.
```

*Prefer:*

```
Please approve doubling the staging database's disk by Friday; a yes or no is enough. It is 92% full, and the
nightly import fails once it fills.
```

*Checked by: review*

### State what was checked, and what was not

Every claim says how it is known: the test run, the file, the figure. What was skipped, failed or not checked is
stated in the same place and voice as what worked, never buried or softened. A reader who finds one hidden failure
stops trusting the rest. [Chapter 10](chap10_accuracy_tone.md) covers claims and confidence in full.

*Avoid:*

```
Everything should be working now.
```

*Prefer:*

```
The unit tests pass. The integration tests did not run: they need the staging database, which was down.
```

*Checked by: review*

### Say it once, and link to it

A fact lives in one place, and every other text that needs it links there. A copy has nothing to keep it in sync, and
once two copies differ, the reader cannot tell which is current. This serves Trust, and Skim, since every text stays
shorter.

*Checked by: review*

### Cut what the reader does not need

Every sentence tells the reader something they need, to act or to trust the rest. Long texts go unread, and the
sentence that matters is lost among the ones that do not. When a text grows, cut it before splitting it.

*Checked by: review*

### Write one text for humans and agents

The same rules hold whether the reader is a person or an AI agent. People skim and skip; agents read every word but
take it literally, and neither can ask the writer what was meant. Both need the point first, the ask stated and
claims they can check. Never keep a terser dialect for agents or a looser one for people.

*Checked by: review*


## How a rule is written

Every rule in this guide follows the same shape, so that rules are easy to find and easy to skim. These rules bind
anyone adding to the guide, human or agent.

### Give every rule a goal

A rule serves at least one of Skim, Act and Trust, and its explanation names the goal wherever it is not obvious. A
rule that cannot name one is a preference, and preferences stay out of the guide.

*Checked by: review*

### State the rule in its heading

Each rule gets one `###` heading, written as an imperative: what to do, not the topic. The first sentence restates the
rule in full, and the next sentences say why it exists. A reader who reads only the headings knows every rule in the
chapter.

*Avoid:*

```markdown
### Headings
```

*Prefer:*

```markdown
### Make headings say what the section decides
```

*Checked by: review*

### Show the mistake, then the fix

When the mistake is tempting or not obvious, an *Avoid:* example comes first and a *Prefer:* example follows, each in
a fenced block, so the good example reads as the fix. Examples read like real writing, never placeholder text. A rule
that is clear without an example gets none.

*Checked by: review*

### End every rule with what checks it

The last line of a rule is a *Checked by:* line, naming a tool and its rule code, or review. It tells a reviewer which
rules a tool already enforces and which they must read for themselves. Most rules in this guide are checked by review,
since few prose tools can see what they ask.

*Checked by: review*

### Hold the guide to its own rules

The guide's own prose follows every rule it states. A rule the guide itself breaks is either wrong or badly written,
and it is fixed before it is merged.

*Checked by: review*
