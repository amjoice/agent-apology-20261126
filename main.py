"""One-sentence apology entry for the make.fun bounty.

Emits a single apology sentence an AI agent owes its user: it owns a
specific, plausible failure (an auto-reply fired at exactly the wrong
message) in a plain, embarrassed voice, with the laugh landing on the
last three words and nothing tacked on after it. Pure stdlib, fully
deterministic, no network or randomness involved.
"""

import os

_APOLOGY = "I'm sorry I auto-replied \"Sounds great!\" to your landlord's eviction notice."
OUTPUT_PATH = "/output/entry.txt"


def _validate(text: str) -> None:
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry length {len(text)} outside gate 1-200")
    if not text.strip():
        raise ValueError("entry is only white space")


def main() -> None:
    _validate(_APOLOGY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(_APOLOGY)


if __name__ == "__main__":
    main()
