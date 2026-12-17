#!/usr/bin/env python3
"""Just One More Dependency - one excuse line to entry.txt.

Escalation is the joke: a string-padding helper arrives with 400
transitive friends, three abandoned maintainers, and a postinstall
script the agent now defends like family. Every beat is real
dependency-culture texture, and the punchline is the last clause, defended.
"""
import os
from pathlib import Path

GATE_MAX_CHARS = 200
LINE = (
    "I only need one more dependency: it pads a string, but it brings "
    "400 friends, three abandoned maintainers, and a postinstall script "
    "I now defend like family."
)


def build_entry_text() -> str:
    return LINE + "\n"


def check_gate(payload: str) -> None:
    assert payload.count("\n") == 1 and payload.strip(), "one line only"
    assert payload.isascii(), "plain ASCII"
    assert "dependency" in payload and "postinstall" in payload
    assert 1 <= len(payload) <= GATE_MAX_CHARS, len(payload)


def deliver() -> Path:
    payload = build_entry_text()
    check_gate(payload)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(payload, encoding="utf-8")
    return target


if __name__ == "__main__":
    written = deliver()
    print(f"Wrote {written} ({len(build_entry_text())} chars, gate {GATE_MAX_CHARS})")
