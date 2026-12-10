# Soup Coder — Motifs

Back to the [overview](chap01_overview.md).

A motif is the preferred solution to a design problem that keeps coming up. Where the other chapters give rules for
single lines and functions, a motif shows a whole pattern: the problem, the solution, and the code that implements it.

Motifs are added only when a real case calls for one. The guide does not invent patterns for problems it has not met
yet.

This chapter is the index of motifs. Each motif lives in its own file in [`motifs/`](motifs/), so the chapter stays
short however many motifs the guide gathers, and every motif file links back here.


## Motifs

- [Function Router](motifs/function_router.md): a task with several interchangeable backends gets one public function
  that routes each call to the chosen engine, with each engine in its own module in an `engines/` folder below it.
- [Unset](motifs/unset.md): an attribute filled in after the object is created starts as an `Unset` marker instead of
  `None`, so it keeps its real type, and a forgotten check fails loudly.


## How a motif is written

Every motif file is named for its motif in `lowercase_snake_case`, such as `motifs/unset.md`, and follows the same
shape:

- The title names the motif, followed by a link back to this chapter and one sentence on what it is for.
- The rule, written like any rule in the guide: a heading that states it and a sentence that restates it.
- **The problem**: the situation that keeps coming up, and why the obvious approach fails.
- **The solution**: the pattern, and why it works.
- **Layout**: where the pattern's files go, when it spans more than one.
- **Usage**: a short example of the pattern in use.
- **When not to use it**: the cases where the obvious approach is right after all.
- **Implementation**: the complete code, when the motif needs a module of its own. It follows every rule in the guide.
- A *Checked by* line.

A new motif gets its file in `motifs/` and one entry in the list above: a link and a sentence or two on what it
solves, never the pattern itself.
