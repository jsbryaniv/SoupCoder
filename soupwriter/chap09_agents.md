# Soup Writer — Writing for Agents

Back to the [overview](chap01_overview.md).

This chapter covers the prose written for AI agents to act on: prompts, task cards and the instructions inside agent
files. An agent reads every word, takes it literally, and cannot ask the writer what was meant, so a gap in the text
becomes a guess in the work. Where agent files live and the sections they have, `AGENTS.md` and `agents/` included,
are set by [Soup Coder Chapter 13](../soupcoder/chap13_agents.md) and not repeated here. The rules below are for the
words inside them, and for any prompt or task written to an agent.


## The task

### Give an agent the goal and the finish line, not only the steps

State what the work is for and what done looks like, so the agent can judge cases the steps did not foresee. Steps
alone work until the first surprise: a file that is not where the steps expect, a test that was already failing. An
agent that knows the goal can find another way to it, and one that knows the finish line knows when to stop. In an
instruction file, the goal is the "Your job is" line and the finish line is the Output section, in the order
[Soup Coder](../soupcoder/chap13_agents.md#write-instructions-in-a-fixed-order) sets. This serves Act.

*Avoid:*

```markdown
1. Open `src/forecast/cache.py`.
2. Add the date to the cache key.
3. Run the tests.
```

*Prefer:*

```markdown
Goal: stop the morning report from showing yesterday's forecasts after a rerun.

Done when: a rerun on the same day fetches fresh forecasts, the new test for that case passes, and the rest of the
suite still passes.

1. Add the date to the cache key in `src/forecast/cache.py`.
2. Add a test that runs the nightly job twice on one day and checks the second run fetches.
3. Run `pytest`.
```

*Checked by: review*

### Give the reason for every constraint

A rule given with its reason can be applied to a case the writer did not think of. "Never edit files outside `docs/`"
leaves the agent unsure about a typo it finds in a docstring. "Never edit files outside `docs/`: other agents are
changing the code in parallel" tells it what to do. A reason of a few words is enough. This serves Act.

*Avoid:*

```
Do not run the integration tests.
```

*Prefer:*

```
Do not run the integration tests: they start a local database and take ten minutes. `pytest -m "not integration"`
is enough.
```

*Checked by: review*

### Say what is out of scope

List what the agent must leave alone, especially work it might take on because it looks related: a nearby bug, a
file that could be tidied, a dependency that could be upgraded. An agent that does more than it was asked makes the
change harder to review and may break what someone else is working on. Say what to do instead, such as noting it in
the report. This serves Act and Trust.

*Checked by: review*

### Say what to do when the instructions run out

Tell the agent what to do when it meets a case the instructions do not cover: stop and ask, or choose and say what it
chose. Without this, an agent guesses, and the guess looks the same in its report as a step it was told to take. Name
the cases that must always stop the work, such as anything that deletes data, spends money or changes something
shared. This serves Act and Trust.

*Prefer:*

```
If a step needs a decision these instructions do not cover, pick the option that is easiest to undo, carry on, and
list the choice in your report. Stop and ask before deleting anything or changing `main`.
```

*Checked by: review*


## Context

### Point to what the agent can find, and give it what it cannot

Give the agent the facts it has no way to find itself, such as a decision made in a meeting, a deadline or why the
work matters, and point by path or link to everything it can read on its own. Pasting a file into a prompt makes a
second copy that goes stale, and costs context the agent needs for the work. This is
[Say it once, and link to it](chap01_overview.md#say-it-once-and-link-to-it) for agents. This serves Skim and Trust.

*Avoid:*

```
Here is the whole of docs/inventory.md for reference: ...
```

*Prefer:*

```
The inventory is `docs/inventory.md`; read the `StationCache` entry before you start. The cache must ship with the
January release on 2027-01-12, which is why the rerun case matters now.
```

*Checked by: review*

### Say which source wins when two disagree

When an agent is given more than one source, such as a task card, a plan and a style guide, say which one wins where
they differ. Sources drift apart, and an agent that finds two answers picks one with no way to know it chose wrong.
One line settles it: "The outline wins over this card where they differ." This serves Trust.

*Checked by: review*


## Wording

### Make every requirement checkable

Write each requirement so the agent, and a reviewer after it, can tell whether it was met: a number, a file, a
command that passes. "Keep it short" and "make it clean" mean something different to every reader, and an agent will
pick a meaning and report success. This serves Trust and Act.

*Avoid:*

```
Keep the instructions short and well organized.
```

*Prefer:*

```
Keep `instructions.md` under 200 lines, in the order Soup Coder Chapter 13 sets.
```

*Checked by: review*

### Say what to do, not only what to avoid

Pair every "never" with what to do instead. An agent told only what not to do still has to guess what is wanted, and
a ban with no alternative is the one most often worked around. "Never use `print`" leaves the agent stuck; "Log with
`logger.info`, never `print`" does not. This serves Act.

*Checked by: review*

### Write instructions in a calm voice, without capitals or stacked warnings

State each instruction plainly, once. Capitals, "CRITICAL", "IMPORTANT" and "you MUST" make an agent weigh that one
rule above the rest, and when every rule has them, none stands out. A rule that matters more goes higher in the
list, and gets its reason. This is [Chapter 4](chap04_formatting.md#bold-only-what-a-skimmer-must-not-miss)'s rule on
bold, applied to agents. This serves Act.

*Avoid:*

```
IMPORTANT!!! You MUST NEVER push to main. This is CRITICAL.
```

*Prefer:*

```
Never push to `main`: every change goes through a pull request so a person reviews it first.
```

*Checked by: review*


## The report back

### Ask for the report you need, including what was not done

Say what the agent's final report must contain, and in what shape: what it did, what it did not do or could not
check, and any choice it made on its own. The report is all the reader sees of the work. An agent asked only for
"a summary" tends to report successes and leave out the rest. Ask for what was skipped or failed in so many words, as
[Chapter 10](chap10_accuracy_tone.md#report-what-failed-as-plainly-as-what-worked) asks of every report, and use the
status report order of [Chapter 8](chap08_messages.md#give-every-status-report-the-same-sections) when the work is
long. This serves Trust.

*Prefer:*

```
End with a report of at most ten lines: what you changed, what you checked and how, what you did not do or could not
check, and every choice you made that these instructions did not cover.
```

*Checked by: review*
