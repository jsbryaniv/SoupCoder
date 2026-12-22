# Soup Coder charter

Soup Coder is Shep's opinionated style guide for Python, written for humans and AI agents alike. This repository is the single source of truth for the guide: projects that follow it link here, pinned to a release.

## Current goal: the Soup Writer guide

The coding guide (`soupcoder/`, chapters 1–13 plus motifs) is fine for now and is not to be reworked. The work now is a companion **Soup Writer** guide in this same repository: a style guide for writing prose, such as docs, READMEs, PR descriptions, plans and agent messages. It follows the same spirit as the coding guide:

- Opinionated rules, each serving a stated goal (as the coding guide's rules serve Glance, Edit and Tooling).
- Written for humans and AI agents alike.
- The same structure and voice as `soupcoder/`: an overview chapter first, then short chapters, linked from the README.

Shep's planning doc for this project (a Claude doc) sets the details. Until its content is in `project/`, the Manager drafts the plan and asks Shep to confirm it before any chapter is written.

## Success

- A Soup Writer guide sits in the repository beside the coding guide, linked from the README, in the same format.
- Shep has approved its outline and then each chapter.
- The coding guide is unchanged, except for links to Soup Writer or fixes Shep asks for.

## Boundaries

- One card, one pull request. The Manager reviews and merges.
- **This repository is public.** Releases, tags and changes to the coding guide's rules happen only when Shep asks for them.
- Agents never spend money, sign up for services or accept terms.

## Milestones (Shep is pinged only at these, plus true blockers)

1. **Outline review:** the Manager's plan for Soup Writer: its goals, chapter list and one sample rule per chapter.
2. **Draft review:** the full first draft of the guide.
3. **Final:** the revised guide, merged and linked from the README.
