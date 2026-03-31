
# Code Style Guide — Project Structure

## Overall project layout

Every project should be structured like a Python package.

Even if the project is not immediately published, it should be organized as though it could become a real pip package later.  
This keeps the codebase modular, reusable, and easy to install, test, and extend.

A standard project should contain the following top-level files and directories:

- README.md
- pyproject.toml
- src/
- scripts/
- .venv/
- .env
- .env-example
- .gitignore

Not every project will need additional directories, but this is the default foundation.

## README.md

README.md should contain the high-level project information.

It should usually include:
- What the project does
- Why it exists
- Basic installation instructions
- Basic usage instructions

The README is the main entry point for a human reader.  
A new contributor should be able to open the repository and quickly understand what the project is for and how to get started.

## pyproject.toml

pyproject.toml is the central configuration file for the project.

It should contain:
- Project metadata
- Dependencies
- Optional dependency groups
- Build system configuration
- Tool configuration for linters, formatters, type checkers, and related tooling

Project configuration should be centralized in pyproject.toml whenever possible rather than being split across many separate config files.

## src/

src/ contains the actual library code.

All reusable code should live under src/, structured as if it were a true package intended for installation and reuse.  
Code in src/ should be modular, importable, and independent of any one-off execution context.

Do not place reusable business logic directly in top-level scripts.  
If logic is worth keeping, testing, or reusing, it belongs in src/.

## scripts/

scripts/ contains single-use or entry-point scripts.

These are the scripts that are actually run directly for tasks such as:
- Data processing
- Batch jobs
- Maintenance tasks
- Manual utilities
- Development helpers

Scripts should remain thin whenever possible.  
They should primarily:
- Parse configuration or arguments
- Call reusable functions from src/
- Coordinate execution

Do not place core logic in scripts/ unless it is truly one-off and not worth reusing.

## .venv/

.venv/ is the project-local virtual environment.

Each project should maintain its own isolated virtual environment.  
This keeps dependencies scoped to the project and avoids cross-project contamination.

The virtual environment should not be committed to version control.

## .env

.env stores environment-specific variables.

This file is used for local secrets, machine-specific settings, tokens, API keys, and similar configuration that should not be committed.

The .env file should not be committed to version control.

## .env-example

.env-example is required.

It should define every environment variable the project expects, using placeholder or empty values as appropriate.  
This file acts as documentation for required configuration.

A contributor should be able to copy .env-example to .env and know exactly which fields must be filled in.

## .gitignore

.gitignore should be copied from the standard GitHub Python template.

Custom additions may be added at the bottom under a dedicated section:

# ------------------------------------
# --- Custom Ignores
# ------------------------------------

Do not scatter project-specific ignore rules throughout the file.  
Keep custom rules grouped in one place.

## Structure inside src/

The src/ directory should be organized as a clear hierarchy of submodules.

Modules should be arranged to preserve one-directional imports and avoid circular dependencies.  
Lower-level modules should not depend on higher-level modules.

Code should be grouped by responsibility.  
Each submodule should have a clear conceptual role.

## utils modules

utils should contain general-purpose helper functions.

These functions should be:
- Broadly reusable
- Independent of project-specific workflows
- Reasonable to imagine existing outside the current module or package

If a helper is tightly coupled to a specific domain, workflow, or module, it should not go in utils.  
Place it in the module where it naturally belongs.

utils is for genuinely general functionality, not for miscellaneous leftovers.

## Module hierarchy

Submodules should be ordered so imports flow in one direction.

In general:
- General-purpose modules sit lower in the hierarchy
- Domain-specific modules depend on more general modules
- High-level orchestration modules sit near the top

Avoid circular imports entirely.  
If two modules need each other, the boundary is probably wrong and the structure should be reconsidered.

## Summary

Projects should be structured as installable Python packages by default.

- README.md explains the project
- pyproject.toml centralizes metadata and tooling
- src/ contains reusable code
- scripts/ contains runnable one-off scripts
- .env-example documents required environment variables
- .gitignore should follow the GitHub template with custom ignores grouped at the bottom

Inside src/, code should be organized into a clear module hierarchy with reusable utilities separated from domain-specific logic and imports flowing in one direction.
