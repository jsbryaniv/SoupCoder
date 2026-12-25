# Soup Writer — Formatting

Back to the [overview](chap01_overview.md).

This chapter covers how a text is marked up: the Markdown it is written in, its line width, how names, commands and
code are set apart from prose, how links are written, and when to use emphasis. Formatting tells a skimming reader
what kind of thing each piece of text is, and it lets tools find, copy and follow what the text names.


## Markdown

### Write Markdown that reads well unrendered

Write in plain Markdown, the kind that reads as cleanly in a terminal, a diff or an editor as it does on a web page.
Many readers never see the rendered text: a reviewer reading a diff, a developer running `git log`, an agent reading
the raw file. Use headings, lists, code spans, fenced blocks, links, tables and bold, and nothing that needs rendering
to make sense, such as raw HTML, footnotes or images that carry text. This serves Skim, for every reader.

*Checked by: review*

### Wrap prose at 120 columns in files

Prose in a file in the repository is wrapped at 120 columns, the same limit
[Soup Coder](../soupcoder/chap02_general_code.md#keep-lines-under-120-characters) sets for code. A diff of a wrapped
file shows which sentence changed, and the raw file reads well in any editor. A link or code span that would cross the
limit moves whole to the next line; it is never split. Code blocks and tables are not wrapped.

Text typed into a web form, such as a pull request description, an issue or a chat message, is not wrapped. Those
forms keep every line break, so a wrapped paragraph shows up as a column of short lines. Commit message bodies are
the one exception to the 120-column wrap: they wrap at 72, as
[Chapter 6](chap06_commits_prs.md#wrap-commit-bodies-at-72-columns) sets.

*Checked by: review*

### Leave two blank lines before a `##` heading

A `##` heading has two blank lines above it, and every other heading, paragraph, list and block has one. In the raw
file, the larger gap shows where each section starts, as the rendered page shows it with spacing. This is the
spacing every chapter of this guide and of Soup Coder uses. This serves Skim.

*Checked by: review*


## Names and code

### Put every name a tool can find in a code span

Files, commands, functions and flags go in backticks, so a reader can copy them and a search finds them. Write the
name exactly as the tool knows it, with the same case and punctuation: `pyproject.toml`, `ruff check`,
`load_forecasts`, `--dry-run`. A name in plain prose looks like an ordinary word, and a reader cannot tell whether
"the forecast loader" is a function, a script or a description. This applies to every text, not only docs, where
[Soup Coder](../soupcoder/chap09_docs.md#write-code-names-in-backticks) already asks for it. This serves Act and
Trust: the reader can find the thing the text names, and check it exists.

*Avoid:*

```
Run ruff check before you push, and set the dry run flag when you call the forecast loader.
```

*Prefer:*

```
Run `ruff check` before you push, and pass `--dry-run` when you call `scripts/load_forecasts.py`.
```

*Checked by: review*

### Put anything the reader will run or paste in a fenced block

A command the reader will run, a snippet they will paste, and output they will compare against go in a fenced block
with a language tag, such as `bash`, `python` or `toml`. A fenced block copies cleanly, and the tag turns on syntax
highlighting. Write one command per line, with no `$` prompt in front, so the whole block can be pasted as it is.
When the block itself contains a fence, as a Markdown example often does, fence it with `~~~` instead. This serves Act.

*Avoid:*

~~~markdown
Install the dev extras with $ pip install -e ".[dev]" and then run the tests.
~~~

*Prefer:*

~~~markdown
Install the dev extras, then run the tests:

```bash
pip install -e ".[dev]"
pytest
```
~~~

*Checked by: review*


## Links

### Make the link text name where it goes

The words of a link say what the reader will find there: `[inventory](docs/inventory.md)`, never
`click [here](docs/inventory.md)`. A reader skimming a page reads the links, and "here" tells them nothing. An agent
deciding whether to follow a link has only its text to go on. A bare URL is fine when the URL is itself what the
reader needs, such as a server to point a browser at. This serves Skim and Act.

*Avoid:*

```markdown
The layout is described [here](docs/README.md), and the objects are listed [in this file](docs/inventory.md).
```

*Prefer:*

```markdown
See the [docs hub](docs/README.md) for the layout, and the [inventory](docs/inventory.md) for the objects.
```

*Checked by: review*

### Use relative links inside a repository

A link from one file in a repository to another is relative, such as `../docs/README.md`, never a full URL to the
hosting site. A relative link keeps working in a clone, a fork and an editor, and on every branch. Link to a heading
with its anchor, such as `chap01_overview.md#lead-with-the-point`, when the reader needs one part of a long file. A
link to another repository is a full URL pinned to a release, as projects pin
[Soup Coder](../soupcoder/chap13_agents.md), so the text it points to cannot change under it. This serves Trust.

*Checked by: review*


## Emphasis

### Bold only what a skimmer must not miss

Use bold for the few words a reader must see even when skimming, such as a warning or the term a list item defines.
A section with more than one or two bolded phrases has none that stand out, since the eye has nowhere to land. Never
bold a whole sentence, and never write in capitals for emphasis. When everything in a paragraph matters, the paragraph
needs rewriting, not bold. This serves Skim.

*Avoid:*

```markdown
**Important:** the migration **must** be run **before** the release, and **never** on the production database.
```

*Prefer:*

```markdown
Run the migration before the release, and **never on the production database**.
```

*Checked by: review*
