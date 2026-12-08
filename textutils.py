"""Small text helpers."""

import re


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in text."""
    return len(text.split())


def slugify(text: str) -> str:
    """Turn text into a lowercase, hyphen-separated URL slug."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
