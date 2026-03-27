"""Basic smoke tests for the soupcoder package."""

import importlib


def test_soupcoder_importable():
    """The soupcoder package should be importable."""
    mod = importlib.import_module("soupcoder")
    assert mod is not None


def test_test_file_has_bug():
    """scripts/test_file.py should contain the known NameError bug."""
    from pathlib import Path

    test_file = Path(__file__).resolve().parent.parent / "scripts" / "test_file.py"
    source = test_file.read_text()
    # The broken line uses `hello` without quotes.
    assert "print(hello)" in source, "Expected the buggy print(hello) line in test_file.py"
