# Soup Writer — Outline (draft for Shep's review)

*Status: approved by Shep on 2026-12-23. Written before Shep's planning doc reached `project/`; if the doc arrives and differs, the doc wins
and this outline is revised to match.*

Soup Writer is the prose companion to Soup Coder: an opinionated style guide for writing docs, READMEs, PR
descriptions, plans and agent messages, written for humans and AI agents alike. It lives in `soupwriter/` beside
`soupcoder/`, in the same format: an overview chapter first, then short chapters, each rule a `###` heading with a
short explanation, an *Avoid:* / *Prefer:* example where it helps, and a *Checked by:* line.


## The three goals

Every rule serves at least one of these, as the coding guide's rules serve Glance, Edit and Tooling.

- **Skim.** A reader gets the point from the headings and the first line of each section, without reading every word.
- **Act.** A reader knows what is asked of them, what to do next, and when it is done.
- **Trust.** Every statement is true, specific and checkable; what was not done or not checked is said as plainly as
  what was.


## Chapters

Each chapter below lists its scope and one sample rule, in the guide's own voice.

1. **Overview** (`chap01_overview.md`): goals, principles and how the guide works.
   - *Sample rule — Lead with the point.* The first sentence of a document, section or message says its conclusion or
     its ask. Background comes after, for the readers who need it.
2. **Words and Sentences** (`chap02_words_sentences.md`): plain words, short sentences, active voice, filler.
   - *Sample rule — Cut words that carry nothing.* Drop "very", "just", "simply", "basically", "in order to" and
     "it is important to note that". If a sentence reads the same without a word, the word goes.
3. **Structure** (`chap03_structure.md`): headings, paragraphs, lists and tables.
   - *Sample rule — Make headings say something.* A heading names what the section says or decides, not just its
     topic: "Cache forecasts by station" over "Caching".
4. **Formatting** (`chap04_formatting.md`): Markdown conventions, code spans, links, emphasis and line width.
   - *Sample rule — Put every name a tool can find in a code span.* Files, commands, functions and flags go in
     backticks, so a reader can copy them and a search finds them.
5. **Docs and READMEs** (`chap05_docs.md`): the prose of project documentation; what goes in them stays in
   [Soup Coder Chapter 9](../soupcoder/chap09_docs.md).
   - *Sample rule — Write instructions as numbered steps, one action each.* Each step starts with a verb and does one
     thing the reader can check before the next.
6. **Commits and Pull Requests** (`chap06_commits_prs.md`): commit messages, PR titles and descriptions, review
   comments.
   - *Sample rule — Open a PR description with what changed and why.* Then how it was tested, then what the reviewer
     must decide. Never a file-by-file list of the diff.
7. **Plans and Proposals** (`chap07_plans.md`): plans, roadmaps, proposals and decision records.
   - *Sample rule — Put the decision asked for in the first line.* A proposal that needs a yes or no says so before it
     argues for it, and names the alternative turned down.
8. **Messages and Reports** (`chap08_messages.md`): chat messages, status reports, questions and escalations.
   - *Sample rule — Ask one question per message, answerable in one line.* Background goes after the question, or on
     the linked page.
9. **Writing for Agents** (`chap09_agents.md`): prompts, task cards and agent instructions; the files themselves stay
   in [Soup Coder Chapter 13](../soupcoder/chap13_agents.md).
   - *Sample rule — Give an agent the goal and the finish line, not only the steps.* State what done looks like, so it
     can judge cases the steps did not foresee.
10. **Accuracy and Tone** (`chap10_accuracy_tone.md`): claims, hedging, praise, apology and confidence.
    - *Sample rule — Report what failed as plainly as what worked.* A skipped step, a failing test or an unchecked
      claim is stated in the same place and voice as the successes, never buried or softened.


## How it ships

- One card, one pull request, per chapter. Chapters merge into `soupwriter/` as a draft and are not linked from the
  root README until the final milestone.
- The coding guide is untouched, except for links to Soup Writer.
- Shep reviews three times: this outline, the full first draft, and the final revised guide.
