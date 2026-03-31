
# Code Style Guide — File Structure

Every file in the repository follows the same three-part outline:

1. Overview comment
2. Imports
3. Logic
4. Test or main entry point.

This consistency keeps every module instantly familiar, keeps imports tidy, and guarantees that each file remains testable on its own.

## Overview comment

Every file should begin with a brief comment describing its purpose and contents.
- This should be a high-level summary, not a line-by-line explanation.
- It should explain the overall intent and structure of the file, not just what it does.
- The goal is to give a reader an immediate understanding of the file's role and how it fits into the larger project when scanning the codebase.

## Imports

Imports are always grouped and labeled in this exact order:

```python
# Annotation imports
from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from typing import Any, Dict, List
    # Additional type-only imports ...

# Regular imports
import os
import numpy as np
import matplotlib as pyplot
from pandas import DataFrame

# Local imports
from myproject.core import models
from myproject.services.runner import Runner
```

Detailed rules:
- Include the header comments exactly as written to make sections scannable.
- Annotation imports contain anything used exclusively for type checking or forward references. Prefer guarding heavyweight imports behind `if TYPE_CHECKING` so they do not execute at runtime.
- Regular imports are for standard library or third-party packages.
- Local imports bring symbols from within the current project/package.
- Inside each section, list strict `import module` statements first, followed by `from module import name` statements.
- Within each subsection (e.g., all strict imports), sort shortest to longest so the visual flow is stable and diffs stay tight.
- Leave a blank line between sections, never inside sections unless separating the `if TYPE_CHECKING` block from the header comment.

## Logic

All executable logic belongs inside functions or classes.

- Avoid executing code at import time. Wrap any necessary setup logic in a function or class.
- Keep the top level reserved for constant definitions, configuration, dataclass declarations, or other immutable metadata.
- Avoid free-floating statements (database calls, print statements, etc.) at import time. If absolutely necessary, wrap them in a helper function and call it from the `__main__` guard.
- Prefer small, composable functions over monolithic blocks so they can be imported and tested independently.

Within the logic section, prefer the following order when applicable:
- Constants and configuration
- Data structures (e.g. dataclasses)
- Helper functions
- Core functions
- Public API functions

## Tests or Main Entry Point

Every module ends with either a standardized test shim or a `main` entry point (scripts may combine them).

### Test template

```python
# ------------------------------------
# --- Test
# ------------------------------------
def test_file() -> None:
    """Module-level smoke test."""
    # ... test logic here ...
    # Done
    print(f"All tests passed for {__file__}")
    return
if __name__ == "__main__":
    test_file()
```

### Main script variant

When the file represents an executable script, expose a `main()` function and call it from the guard. You may still include a lightweight test helper if it makes sense, but the guard must stay at the bottom.

```python
# ------------------------------------
# --- Main
# ------------------------------------
def main() -> None:
    """Entrypoint for this script."""
    # ... main logic here ...
    return
if __name__ == "__main__":
    main()
```

## Summary

Every file should follow the same three-part structure: imports, logic, and test or main entry point.
- Imports are grouped into annotation, regular, and local sections with specific ordering rules.
- Logic is encapsulated in functions or classes, with no free-floating statements at the top level.
- Each file ends with a standardized test shim or a `main` entry point, never both, and the guard is always at the bottom.
This structure ensures that every file is immediately familiar, keeps imports organized, and guarantees that all code is testable on its own.
