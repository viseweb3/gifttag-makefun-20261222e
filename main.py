"""Gift-tag entry: one sentence that turns a lost ring into a family legend."""

from pathlib import Path
import os

# A tag tied to a present should explain the gift; this one indicts a turkey.
TAG_TEXT = (
    "To Dad, from the attic: your wedding ring, found in the turkey "
    "you swore you checked in 1998. Dinner's at six."
)
CHARACTER_CAP = 120


def main() -> None:
    """Validate the tag, then drop it where the harness expects it.

    The length check runs first so a too-long tag fails loudly here
    instead of being scored as an invalid entry later.
    """
    if not 1 <= len(TAG_TEXT) <= CHARACTER_CAP:
        raise ValueError(f"tag is {len(TAG_TEXT)} chars, cap is {CHARACTER_CAP}")
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the tag is exactly one line, nothing after it.
    (destination / "entry.txt").write_text(TAG_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
