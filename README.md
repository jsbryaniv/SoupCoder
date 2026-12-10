# Soup Coder

*An opinionated style guide for Python, written for humans and AI agents alike.*

Soup Coder sets how a Python project is laid out, how its code is written, named and typed, and how it is documented.
Its rules favor heavy, explicit code: a comment over every block, keyword arguments at every call, and functions split
by responsibility, never into single-use helpers. The aim is a codebase that reads well at a glance, changes in few
places, and stays fully visible to linters, the type checker and the IDE.

This repository is the single source of truth for the guide. Projects that follow Soup Coder link here, pinned to a
release, rather than keeping a copy. Every change to a rule is tracked in the history, and each release is a fixed set
of rules that a project can adopt.


## The three goals

Every rule serves at least one of these.

- **Glance.** A human can scan the code and tell what it does and whether it looks right, without reading every line.
- **Edit.** A change touches few places, and the places it touches are obvious.
- **Tooling.** Linters, the type checker and the IDE can see the code well enough to catch bugs early and rename
  symbols safely.


## Contents

1. [Overview](soupcoder/chap01_overview.md): goals, principles and how the guide works
2. [General Code](soupcoder/chap02_general_code.md): layout, alignment, naming, comments and strings
3. [Project Structure](soupcoder/chap03_structure_project.md): the top-level layout of a repository
4. [File Structure](soupcoder/chap04_structure_files.md): the outline every file follows, including imports and
   templates
5. [Functions](soupcoder/chap05_functions.md): writing and designing functions
6. [Classes](soupcoder/chap06_classes.md): writing and designing classes and dataclasses
7. [Typing](soupcoder/chap07_typing.md): how types are written
8. [Errors](soupcoder/chap08_errors.md): raising and handling errors
9. [Docs](soupcoder/chap09_docs.md): writing the project documentation in `docs/`
10. [Motifs](soupcoder/chap10_motifs.md): preferred solutions to recurring design problems
11. [Library Code](soupcoder/chap11_library_code.md): keeping `src/` general and free of side effects
12. [Other Languages](soupcoder/chap12_other_languages.md): carrying these rules beyond Python
13. [Agent Files](soupcoder/chap13_agents.md): `AGENTS.md`, the journal, and task agents in `agents/`

New readers should start with the [overview](soupcoder/chap01_overview.md), which lays the foundation the other
chapters build on.


## License

[MIT](LICENSE)
