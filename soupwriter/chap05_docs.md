# Soup Writer — Docs and READMEs

Back to the [overview](chap01_overview.md).

This chapter covers the prose of project documentation: the root `README.md` and everything in `docs/`. It sets how a
doc opens, how instructions are written, how examples are chosen and how reference text reads. What goes in each doc,
and how `docs/` is laid out, is set by [Soup Coder Chapter 9](../soupcoder/chap09_docs.md) and not repeated here.


## Openings

### Open with what the thing does for the reader

The first sentence of a README or doc says what the project or feature does, in the words of the person who will use
it. A reader deciding whether this is the page they need should know after one sentence. Never open with "Welcome
to", "This document describes" or the project's history: each spends the most-read sentence on nothing. This is
[Lead with the point](chap01_overview.md#lead-with-the-point) for docs.

*Avoid:*

```markdown
# Checkout

Welcome to the checkout docs! This document describes the checkout module, which was added in version 2 as part of
the move away from the old order system.
```

*Prefer:*

```markdown
# Checkout

Turns a customer's cart into a placed order. Use it once the catalog is loaded and the customer has picked items.
```

*Checked by: review*

### List what the reader needs before the first step

Anything the reader must have before they start, such as a tool, an account, a running service or a file, is listed
above the first step, not discovered halfway through. A reader who finds out at step 4 that they needed a database
has to undo steps 1 to 3. This serves Act.

*Checked by: review*


## Instructions

### Write instructions as numbered steps, one action each, starting with a verb

Each step starts with a verb and does one thing the reader can check before the next. A paragraph of instructions
hides how many steps there are and makes the reader hunt for their place after each one. Numbers let a reader keep
their place, and let someone reporting a problem say which step failed. This serves Act.

*Avoid:*

```markdown
To get set up you'll want to clone the repo and install it with the dev extras, then you should copy `.env-example`
to `.env` and fill in your database URL before running the tests.
```

*Prefer:*

```markdown
1. Clone the repository.
2. Install the package with its dev extras: `pip install -e ".[dev]"`.
3. Copy `.env-example` to `.env`.
4. Set `DATABASE_URL` in `.env` to your local database.
5. Run the tests: `pytest`.
```

*Checked by: review*

### Say what the reader should see after a step that can fail

When a step can go wrong, the doc says what success looks like: the output, the file that appears, the page that
loads. Without it, a reader who got a quiet failure carries on to the next step and finds out three steps later,
far from the cause. This serves Act and Trust.

*Avoid:*

```markdown
3. Start the database: `docker compose up -d db`.
4. Load the sample catalog: `python -m scripts.seed_catalog --dir-data data/sample`.
```

*Prefer:*

```markdown
3. Start the database: `docker compose up -d db`. `docker compose ps` should list `db` as `running`.
4. Load the sample catalog: `python -m scripts.seed_catalog --dir-data data/sample`. It prints `Loaded 120 products`.
```

*Checked by: review*

### Write to the reader as "you"

Instructions speak to the reader directly, in the imperative or as "you": "Set `DATABASE_URL`", "you need a
database". Never "the user should", which reads as if it were about someone else, and never "we", which leaves the
reader unsure whether the step is theirs to do. This serves Act.

*Checked by: review*


## Examples

### Use real examples, taken from a real run

An example uses names, values and output that could come from the project itself: a real function, a plausible
customer ID, the output the command printed when it was last run. Never `foo`, `bar` or `my_thing`, which tell the
reader nothing about what a real call looks like. Copy commands and output from a run rather than typing them from
memory, so the example is known to work. Usage examples stay short and link to the test, as
[Soup Coder](../soupcoder/chap09_docs.md#show-usage-with-a-short-example-and-a-link-to-the-test) asks. This serves
Trust.

*Avoid:*

```python
foo = Cart(customer_id="xxx", currency=Currency.USD)
foo.add_item(product=bar, quantity=1)
```

*Prefer:*

```python
cart = Cart(customer_id="cus_1042", currency=Currency.USD)
cart.add_item(product=coffee_beans, quantity=2)
```

*Checked by: review*


## Reference text

### Write docs about what is true now

Docs describe the project as it is, in the present tense. Words that date a sentence, such as "new", "now supports",
"recently changed" or "will soon", go stale on their own, and the reader cannot tell when they were true. How the
project got here belongs in the commit history and the [journal](../soupcoder/chap13_agents.md#the-journal), not in the docs.
This serves Trust.

*Avoid:*

```markdown
Checkout now supports gift cards. The old `pay_by_card` function was recently replaced by `place_order`.
```

*Prefer:*

```markdown
Checkout accepts card and gift card payments through `place_order`.
```

*Checked by: review*

### Start every description with what the thing is or does

A description in reference text, such as an inventory entry or an argument's line, starts with what the thing is or
does: "Total price of the cart, in its currency", "Adds an item to the cart". Never start with "This function" or
"This argument is", which the reader already knows. Descriptions of one kind share one form, so a reader skimming a
list of arguments reads each by its first words. The parts each entry has are set by
[Soup Coder](../soupcoder/chap09_docs.md#write-every-inventory-entry-the-same-way). This serves Skim.

*Avoid:*

```markdown
- `quantity: int`

  This argument is used to say how many of the product should be added.
```

*Prefer:*

```markdown
- `quantity: int`

  Number of units to add. Must be at least 1.
```

*Checked by: review*
