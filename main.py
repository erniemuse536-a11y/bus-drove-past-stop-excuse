#!/usr/bin/env python3
"""Write the one-sentence excuse from the bus to entry.txt."""

import os
from pathlib import Path

SENTENCE = (
    "I saw you waving, I swear, but the woman in seat four was mid-story "
    "and the plot twist was due right at your stop, and braking would "
    "have spoiled it for the whole bus."
)


def validate_sentence(sentence: str) -> None:
    """Assert the entry is exactly one clean sentence within the limit."""
    assert 1 <= len(sentence) <= 200, "sentence must be 1-200 characters"
    assert "\n" not in sentence, "sentence must not contain a newline"
    assert sentence == sentence.strip(), "sentence must not have outer spaces"
    assert "  " not in sentence, "sentence must not contain double spaces"
    assert sentence.count(".") == 1, "sentence must contain exactly one period"
    assert sentence.endswith("."), "sentence must end with a period"


def main() -> None:
    validate_sentence(SENTENCE)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
