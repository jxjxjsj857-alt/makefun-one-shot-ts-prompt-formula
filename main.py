"""make.fun entry — One-Shot TypeScript Prompt Formula.

Writes one reusable prompt formula (1-1000 characters) to /output/entry.txt:
the text a developer pastes to an AI coding agent to ship a clean, zero-bug
TypeScript app in a single pass.

Stdlib only, no network, deterministic. Set the OUTPUT_PATH environment
variable to override the output location (used for local testing).
"""

import os
from pathlib import Path

FORMULA = (
    "You are a senior TypeScript engineer. Build [APP] on [STACK] in [DIR]. "
    "Design types first: model the domain in types before writing any logic; "
    "keep modules small, one responsibility each. Rules, all non-negotiable: "
    "strict mode on; no any, no as casts, no @ts-ignore, no non-null "
    "assertions; every function fully typed; every error handled explicitly "
    "(typed Result or try/catch with a typed error, never a swallowed catch); "
    "no dead code, no TODOs. Deliver: source, unit tests for every public "
    "function (happy path, edge case, error case), and `npm run build && npm "
    "run lint && npm test` all green. Verify before calling it shipped: run "
    "the full gate from a clean checkout, fix every failure, then show the "
    "passing output and the test list as proof. Never claim done on partial "
    "output. If a requirement is unclear, pick the safest typed default and "
    "note it. Variants: --strict for greenfield, --compat to allow one "
    "documented legacy exception."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def validate(text: str) -> None:
    """Gate: 1-1000 chars, not only whitespace, no newlines, no stray spaces."""
    assert 1 <= len(text) <= 1000, f"formula is {len(text)} chars"
    assert text.strip(), "formula must not be only whitespace"
    assert "\n" not in text, "formula must be a single block of text"
    assert text == text.strip(), "formula must not start or end with whitespace"


def main() -> None:
    validate(FORMULA)
    path = Path(OUTPUT_PATH)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(FORMULA, encoding="utf-8")


if __name__ == "__main__":
    main()
