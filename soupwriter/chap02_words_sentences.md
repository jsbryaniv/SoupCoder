# Soup Writer — Words and Sentences

Back to the [overview](chap01_overview.md).

This chapter covers the rules that apply to every sentence of every text: which words to use, which to cut, how to
handle jargon and abbreviations, and how a sentence is built. The later chapters on docs, pull requests, plans and
messages all rest on these rules, so they are not repeated there.


## Words

### Use the plain word

Where a short, common word says the same thing as a long or formal one, use the short one: "use" over "utilize",
"start" over "commence", "help" over "facilitate", "about" over "with regard to". A reader takes in a plain word at a
glance, and an agent reading it has one fewer word to guess at. Formal words make a text sound careful without making
it any clearer.

*Avoid:*

```
This change facilitates the utilization of cached forecasts prior to the commencement of the nightly run.
```

*Prefer:*

```
This change lets the nightly run use cached forecasts before it starts.
```

*Checked by: review*

### Cut words that carry nothing

Drop "very", "just", "simply", "basically", "in order to" and "it is important to note that". If a sentence reads the
same without a word, the word goes. Filler slows every reader down, and words like "simply" and "just" tell a reader
who is stuck that the step should have been easy, which helps no one. This serves Skim.

*Avoid:*

```
In order to run the tests, you just need to basically install the dev extras. It is important to note that this
step is very slow.
```

*Prefer:*

```
To run the tests, install the dev extras. This step takes about ten minutes.
```

*Checked by: review*

### Use numbers, names and dates instead of vague words

Write the figure, the name or the date where one exists: "3 of 40 runs failed" over "a few runs failed", "Friday" over
"soon", "the `forecast` module" over "some of the code". A vague word cannot be checked, and a reader who cannot check
a claim has to take it on faith. This serves Trust, and Act when the vague word was a deadline.

A day name such as "Friday" is fine in a message read the same week. Anything kept and read over weeks, such as a
plan, a roadmap or a decision record, uses the full date, `2027-01-08`, as
[Chapter 7](chap07_plans.md#date-every-status-and-decision) asks.

*Avoid:*

```
Some runs failed recently, so the fix should go in soon.
```

*Prefer:*

```
3 of the last 40 nightly runs failed, all on Tuesday. The fix needs to merge before Friday's run.
```

*Checked by: review*

### Call one thing by one name

Once a text names a thing, it keeps that name to the end. Switching between "the job", "the pipeline" and "the
nightly run" for one thing, to avoid repeating a word, leaves the reader wondering whether there are three things. An
agent cannot tell either, and may act on the wrong one. Repetition is clearer than variety. This serves Trust.

*Avoid:*

```
The importer failed overnight. Once the loader is fixed, rerun the ingest step.
```

*Prefer:*

```
The importer failed overnight. Once the importer is fixed, rerun it.
```

*Checked by: review*

### Use the reader's words, not the team's jargon

Write in the words the reader already knows. A term that is everyday speech inside a team, such as a codename, a
nickname for a server or a name from an old design, means nothing to a new contributor or to an agent in a fresh
session. When a technical term is the right word, keep it, and explain it the first time it appears if the reader may
not know it. This serves Skim and Act: a reader stuck on a word stops reading, or guesses.

*Avoid:*

```
Bluebird is red again, so hold merges until the Ferris box is back.
```

*Prefer:*

```
The nightly import job is failing, so hold merges until its server, `import-02`, is back up.
```

*Checked by: review*

### Spell out an abbreviation the first time it appears

The first use of an abbreviation gives the full form, with the short form after it in parentheses; later uses may use
the short form alone. Abbreviations every reader knows, such as "PR", "URL" or "API", need no spelling out. When an
abbreviation appears only once or twice, write the full form each time and skip the abbreviation.

*Avoid:*

```
The SLA for the DQ checks is 2 hours.
```

*Prefer:*

```
The service-level agreement (SLA) for the data-quality checks is 2 hours.
```

*Checked by: review*


## Sentences

### Keep sentences short

A sentence says one thing. When a sentence joins two ideas with "and", "which" or a semicolon, split it in two unless
the ideas only make sense together. Most sentences should be under 25 words, and a sentence over 40 is almost always
two. Short sentences are easier to skim, and a reader who loses the thread of a long one has to read it again.

*Avoid:*

```
The cache, which was added last month to speed up the nightly run and which most of the scripts now read from, has
started returning stale forecasts, and this is why the morning report showed yesterday's numbers.
```

*Prefer:*

```
The morning report showed yesterday's numbers because the cache is returning stale forecasts. The cache was added
last month to speed up the nightly run, and most scripts now read from it.
```

*Checked by: review*

### Write in the active voice, and name who acts

Make the one who acts the subject of the sentence: "Sam ran the migration" over "the migration was run". The passive
voice drops the actor, and the actor is often what the reader needs: who did it, who must do it next, or who to ask.
"The tests should be rerun" leaves every reader thinking someone else will. Use the passive only when the actor does
not matter. This serves Act and Trust.

*Avoid:*

```
The config was changed and the alerts were disabled. The settings should be restored before release.
```

*Prefer:*

```
I changed the config and disabled the alerts. I will restore both before Thursday's release.
```

*Checked by: review*

### Put the action in the verb

When a sentence's action is hidden in a noun, such as "perform a migration of", "make a decision on" or "carry out an
investigation into", turn the noun back into its verb: "migrate", "decide", "investigate". The sentence gets shorter,
and the reader sees at once what happens.

*Avoid:*

```
We will perform a review of the schema and make a decision on the migration.
```

*Prefer:*

```
We will review the schema and decide whether to migrate.
```

*Checked by: review*
