"""Debugging utilities."""

from typing import Any


def debug(*args: Any) -> None:
    """Print debug information."""
    print("\033[93m[DEBUG]\033[0m", *args)
