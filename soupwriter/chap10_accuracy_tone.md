# Soup Writer — Accuracy and Tone

Back to the [overview](chap01_overview.md).

This chapter covers how a text earns the reader's trust: how claims are backed, how sure the writer says they are,
how failures and mistakes are reported, and the tone that keeps praise, apology and hype out of the way. It is the
full treatment of Chapter 1's
[State what was checked, and what was not](chap01_overview.md#state-what-was-checked-and-what-was-not), and it
applies to every kind of text in the guide, from a commit message to an agent's final report.


## Claims

### Say how you know

Every claim that a reader might act on names what it rests on: the command that was run, the file that was read, the
figure that was measured, or the person who said so. "The cache works" asks the reader to take it on faith. "The
cache test passes, and last night's run took 18 minutes" gives them something to check. This serves Trust.

*Avoid:*

```
The provider fixed the rate limit issue.
```

*Prefer:*

```
The provider's status page says the rate limit fix shipped on 2026-12-20, and last night's run made 1,480 requests
with no 429 errors.
```

*Checked by: review*

### Keep what you saw apart from what you concluded

Say what was observed, then what you take it to mean, and mark the step between them: "the log shows", then "so I
think". A conclusion written as if it were an observation hides the guess inside it, and the reader cannot tell which
part to question. This serves Trust.

*Avoid:*

```
The timeouts are caused by the new cache host.
```

*Prefer:*

```
The timeouts began the night the cache moved to the new host, and every run since has hit them. So I think the new
host is the cause, but I have not tested a run against the old one.
```

*Checked by: review*

### Claim no more than you checked

Make a claim exactly as wide as its evidence. "Fixed" means fixed where it failed, not on one laptop. "All runs pass"
means every run was checked, not three of forty. When the evidence covers less than the claim would, narrow the
claim: "fixed on my machine", "the three runs I checked pass". This serves Trust.

*Avoid:*

```
Fixed the stale forecasts bug.
```

*Prefer:*

```
Fixed the stale forecasts bug in the rerun case: the new test passes. I have not seen a nightly run with the fix yet;
tomorrow's will be the first.
```

*Checked by: review*


## Confidence

### State your doubt once, on the claim it applies to

Put a single hedge on the claim you are unsure of, and none on the claims you checked. A text that hedges every
sentence, with "might", "possibly" and "it seems", hides which claim the writer doubts, and the reader has to treat
all of them as doubtful. A text that hedges nothing hides it the other way. This serves Trust and Skim.

*Avoid:*

```
It seems the cache might possibly be causing some of the slowdown, and it may perhaps be worth looking into.
```

*Prefer:*

```
The cache is not the cause: with it turned off, the run took the same 40 minutes. I am not sure what is; the
provider's response times are the next thing to check.
```

*Checked by: review*

### Say "I don't know", and what would find out

When the answer is not known, say so in those words, and say what would settle it: a test to run, a log to read, a
person to ask. A guess dressed as an answer gets acted on, and a plain "I don't know" with a next step gets the
question answered. This serves Trust and Act.

*Prefer:*

```
I don't know why Tuesday's run failed. The provider's logs for that night would tell; I have asked for them.
```

*Checked by: review*


## Failures and mistakes

### Report what failed as plainly as what worked

A skipped step, a failing test or an unchecked claim is stated in the same place and voice as the successes, never
buried or softened. A failure at the bottom of a long report, or turned into "mostly working", is a failure the reader
does not see until it costs them. Write it in the same short, flat sentences as the rest: what failed, and what it
means. This serves Trust.

*Avoid:*

```
Great progress this week! The cache is merged and the run is much faster. A few small things are still being ironed
out.
```

*Prefer:*

```
The cache is merged and the nightly run is down from 40 to 18 minutes. The rerun test fails: a second run on the
same day reads stale forecasts. The integration tests did not run.
```

*Checked by: review*

### Correct a mistake as soon as you find it, where it was made

When something you wrote turns out wrong, say so in the same place, as soon as you know: a reply in the same thread,
a new commit, a new dated record. Say what was wrong and what is true. Never fix it quietly, so that readers who saw
the first version go on believing it. A correction given early costs one message; found late by someone else, it
costs the trust in everything else you wrote. A decision record is corrected the same way, by a new record, as
[Chapter 7](chap07_plans.md#replace-a-decision-with-a-new-one-never-by-editing-it) sets. This serves Trust.

*Prefer:*

```
Correction to my message this morning: the provider's fix shipped on 2026-12-21, not 2026-12-20. I misread the
status page.
```

*Checked by: review*


## Tone

### Leave out praise and flattery

Do not open with "Great question" or close with "Excellent work". Praise that could be said of anything tells the
reader nothing, and from an agent it reads as flattery, which makes the rest of its report harder to believe. When
something deserves thanks, say what it was and what it made possible. This serves Skim and Trust.

*Avoid:*

```
Great question! This is a really insightful point. The cache key does include the date.
```

*Prefer:*

```
The cache key includes the date, so a rerun on the same day fetches fresh forecasts.
```

*Checked by: review*

### Apologize once, in a line, then say what happens next

When you got something wrong, a short apology is enough: "Sorry, that was my mistake." Then say what went wrong and
what you are doing about it. A paragraph of apology makes the reader read past it to find the facts, and puts the
writer's feelings ahead of the reader's next step. This serves Act.

*Avoid:*

```
I'm so sorry about this, I really apologize for the confusion and any trouble it caused, I should have been much
more careful...
```

*Prefer:*

```
Sorry, my mistake: I merged the cache with the rerun test failing. I've reverted it, and I'll merge again once the
test passes.
```

*Checked by: review*

### Leave out hype

Words like "blazing fast", "seamless", "robust", "powerful" and "game-changing" are claims with no evidence behind
them. Replace each with the figure or fact it stands for, or cut it. Exclamation marks do the same work and go with
them. A reader who meets hype discounts the rest of the text by the same amount. This serves Trust.

*Avoid:*

```
The new cache makes the nightly run blazing fast and seamlessly handles reruns!
```

*Prefer:*

```
The cache cuts the nightly run from 40 to 18 minutes, and a rerun on the same day fetches fresh forecasts.
```

*Checked by: review*
