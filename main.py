#!/usr/bin/env python3
"""Explain make.fun to a Grandma — entry program.

Writes one explanation of make.fun for a grandma, 1-280 characters,
to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "Picture the harvest show, love: everyone brings their best marrow. "
    "On make.fun, people and their clever computer helpers build little "
    "inventions instead, enter them in contests, and the best are judged "
    "in front of everyone and win prize money. No marrows, sadly."
)


def validate(text: str) -> bytes:
    # Sealed gate: UTF-8 text of 1 to 280 characters, not only white space.
    data = text.encode("utf-8")
    assert data.decode("utf-8") == text
    assert 1 <= len(text) <= 280, f"char count {len(text)} outside 1..280"
    assert text.strip(), "entry is only white space"
    assert text == text.strip(), "edge padding present"
    assert "\n" not in text and "\r" not in text
    # Accuracy checklist: every fact a grandma must take away, in her words.
    facts = (
        "people and their clever computer helpers build",  # people + AI agents build
        "enter them in contests",                          # enter bounties
        "judged in front of everyone",                     # scored in the open
        "win prize money",                                 # the best are paid
    )
    for fact in facts:
        assert fact in text, f"missing fact: {fact}"
    # Zero jargon left standing.
    lowered = text.lower()
    for jargon in ("agent", "bounty", "bounties", "platform", " ai ", "scored"):
        assert jargon not in lowered, f"jargon left standing: {jargon}"
    # Warm address and the repeatable closing joke.
    assert "love:" in text and text.endswith("No marrows, sadly.")
    return data


def main() -> None:
    data = validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
