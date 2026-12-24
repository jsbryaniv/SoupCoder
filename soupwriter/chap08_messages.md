# Soup Writer — Messages and Reports

Back to the [overview](chap01_overview.md).

This chapter covers the short texts sent to a person or an agent who is busy with something else: chat messages,
questions, status reports and escalations. Their reader often sees them first as a notification, a line or two long,
and decides from that whether to open them. So each one says what it needs from the reader at the start, and the
status report gets a fixed order of sections, as
[Chapter 3](chap03_structure.md#keep-the-same-order-for-texts-of-the-same-kind) promises.


## Messages

### Make every message stand on its own

A message names what it is about and links to it, so a reader who sees it out of its thread, in a notification or
days later, knows what it means. "It's failing again" means something to the writer and nothing to the reader who
has switched tasks since. An agent reading the message in a fresh session has no thread at all. This serves Skim and
Act.

*Avoid:*

```
it's failing again, same as before
```

*Prefer:*

```
The nightly import failed again last night, with the same timeout as on 2026-12-18: <link to the run>.
```

*Checked by: review*

### Send one whole message, not a trail of pieces

Write the whole message before sending it: the point, the ask and the context together. A "hi" followed by a wait,
or a thought split over five messages, sends five notifications and makes the reader wait for the end before they
can answer. When something changes after sending, edit the message or reply to it, and say what changed. This serves
Act.

*Avoid:*

```
hey
quick question
about the cache
```

*Prefer:*

```
Can the forecast cache be turned off for one run? I need a clean timing for the January report.
```

*Checked by: review*


## Questions

### Ask one question per message, answerable in one line

Background goes after the question, or on the linked page. A reader who sees the question first knows what they are
reading the background for, and can often answer without it. Two questions in one message get one answer, and the
other is lost. When there are several questions, send them as a numbered list the reader can answer by number, or as
separate messages. This serves Act.

*Avoid:*

```
I've been looking at the nightly run. It took 40 minutes last week and hit the rate limit twice. I tried a few cache
sizes and the one-day cache works best. Do you think we should merge it, and also should the key include the date?
```

*Prefer:*

```
Can I merge the forecast cache before the January release? The PR is <link>: it cuts the nightly run from 40 to 18
minutes, and the tests pass.
```

*Checked by: review*

### Offer the options and say which you would pick

When a question has a few possible answers, list them and say which you recommend, and why, in a line. The reader can
then answer with one word, and they see what the writer thinks before deciding. An open question such as "what should
we do?" hands the reader the whole problem. This serves Act.

*Avoid:*

```
What should the cache key be?
```

*Prefer:*

```
Should the cache key be (a) the station, or (b) the station and the date? I'd pick (b): with (a), a rerun on the same
day reads stale forecasts.
```

*Checked by: review*

### Say what you will do if there is no answer

A question that blocks work says by when it needs an answer and what the writer will do without one. The reader then
knows how urgent it is, and silence is no longer a decision no one made. This is
[Name who decides, and by when](chap07_plans.md#name-who-decides-and-by-when) for a single question. This serves Act.

*Prefer:*

```
Can I merge the forecast cache before Friday's release? If I hear nothing by Thursday noon, I'll hold it for the
next one.
```

*Checked by: review*


## Status reports

### Give every status report the same sections

A status report has these parts, in this order, leaving out any that would be empty:

1. **Status**: one line that stands alone, starting with "On track", "At risk" or "Blocked".
2. **Needed from you**: the decision or help the reader must give, and by when.
3. **Done**: what was finished since the last report, and what failed or was skipped, in the same list.
4. **Next**: what comes next, with dates.
5. **Risks**: what could make the next part slip.

A reader who reads only the first line knows whether to worry, and one who reads two knows what they must do, as
[Chapter 3](chap03_structure.md#order-sections-by-what-the-reader-needs-first) asks. A short report is these parts as
a few lines or plain paragraphs, with no headings, as [Chapter 3](chap03_structure.md#give-headings-to-long-texts-only)
asks. This serves Skim and Act.

*Avoid:*

```
This week I worked on the cache. I tried three sizes, and the tests mostly pass now. Still need to look at the date
issue. Also, could you approve the PR when you get a chance? Should be fine for January.
```

*Prefer:*

```
At risk: the forecast cache may miss the January release unless the PR is approved by 2027-01-08.

Needed from you: approve <link to the PR> by 2027-01-08.
Done: one-day cache merged behind a flag; nightly run down from 40 to 18 minutes. The rerun test still fails.
Next: fix the rerun test by 2027-01-06.
Risks: the rerun fix may need the cache key changed, which would reopen review.
```

*Checked by: review*

### Report what changed since the last report

A status report covers what moved since the last one, not everything the work has ever involved. A reader who has
seen last week's report needs the difference, and a report that repeats it all hides what is new. Link to the plan
for the full picture. This serves Skim.

*Checked by: review*

### Report what failed in the same place as what worked

A failed test, a missed date or a skipped step goes in the Done part of the report with everything else, in the same
plain words. It is never left for the reader to infer from what is missing, and never softened into "mostly". A
reader who later finds a failure that a report left out stops trusting the reports. This is
[Chapter 1](chap01_overview.md#state-what-was-checked-and-what-was-not) applied to reports. This serves Trust.

*Checked by: review*


## Escalations

### Escalate when a date is at risk, not when it is missed

Raise a problem as soon as it puts a date or a goal at risk. Warned early, the reader still has choices: more time,
less scope, or more help. Told after the date has passed, they have none. Saying "this might slip" early is cheaper
for everyone than saying "this slipped" late. This serves Trust and Act.

*Checked by: review*

### Escalate with the problem, its effect and the decision needed

An escalation says, in this order, what is wrong, what it affects, and what the reader must decide or do, by when. A
reader who is handed only the problem has to work out the effect and the options before they can act. This serves
Act.

*Avoid:*

```
The provider API is being flaky again.
```

*Prefer:*

```
Blocked: the forecast provider has rejected every request since 06:00 with a 403. Without forecasts, the morning report
cannot run. Can I switch the report to yesterday's cached forecasts until the provider replies? I need a yes by 08:00.
```

*Checked by: review*
