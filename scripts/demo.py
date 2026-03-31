"""
demo.py — Minimal aider agent demo.

This script uses the aider Python API to automatically fix the bug in
scripts/test_file.py.  It is a minimal re-implementation of the
interactive workflow described at https://github.com/Aider-AI/aider.

Usage
-----
    # Set your OpenAI API key first (or use any model supported by aider):
    export OPENAI_API_KEY="sk-..."

    python scripts/demo.py

What it does
------------
1. Points aider at scripts/test_file.py.
2. Sends a one-shot message asking it to fix the NameError bug.
3. Aider edits the file in-place and prints the diff.
"""

import os
from pathlib import Path

from aider.coders import Coder
from aider.io import InputOutput
from aider.models import Model


def main() -> None:
    # Resolve the path to the broken script relative to this file.
    repo_root = Path(__file__).resolve().parent.parent
    test_file = repo_root / "scripts" / "test_file.py"

    print(f"Running aider on: {test_file}\n")

    # InputOutput(yes=True) automatically accepts all confirmations, which
    # mirrors the --yes flag and makes the agent fully non-interactive.
    io = InputOutput(yes=True)

    # Choose the model.  Falls back to gpt-4o when no AIDER_MODEL is set.
    model_name = os.environ.get("AIDER_MODEL", "gpt-4o")
    model = Model(model_name)

    # Create the coder pointed at our broken file.
    coder = Coder.create(
        main_model=model,
        fnames=[str(test_file)],
        io=io,
    )

    # Ask the agent to fix the bug in one shot.
    coder.run(
        "Fix the bug in this file.  "
        "The script is supposed to print the string 'hello', "
        "but it currently raises a NameError because `hello` is used as an "
        "undefined variable instead of a string literal.  "
        "Please correct the code so it prints 'hello' without errors."
    )

    print("\nDone!  Check scripts/test_file.py for the fix.")
    return


if __name__ == "__main__":
    main()
