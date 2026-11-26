"""make.fun entry: the one-sentence apology your agent owes you.

The sentence admits one concrete mishap — an upbeat auto-reply sent
in response to an eviction notice — in a flat, sheepish tone, saving
the punch for the closing phrase with nothing after it. It relies
only on the standard library and always produces the same output.
"""

from pathlib import Path

_OPENING = "I'm sorry I auto-replied"
_QUOTED_REPLY = '"Sounds great!"'
_RECIPIENT = "to your landlord's eviction notice."
OUTPUT_PATH = Path("/output/entry.txt")
_MIN_LEN = 1
_MAX_LEN = 200


def _assemble_apology() -> str:
    parts = [_OPENING, _QUOTED_REPLY, _RECIPIENT]
    sentence = " ".join(part.strip() for part in parts if part.strip())
    return sentence


def _check_length(text: str) -> None:
    length = len(text)
    if length < _MIN_LEN or length > _MAX_LEN:
        raise ValueError(f"entry length {length} outside gate {_MIN_LEN}-{_MAX_LEN}")


def _check_not_blank(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is only white space")


def _validate(text: str) -> None:
    _check_length(text)
    _check_not_blank(text)


def _write_entry(text: str, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")


def main() -> None:
    apology = _assemble_apology()
    _validate(apology)
    _write_entry(apology, OUTPUT_PATH)


if __name__ == "__main__":
    main()
