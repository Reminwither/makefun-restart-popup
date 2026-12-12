"""Write this make.fun entry — a brutally honest restart-popup line — to disk.

The single line is written to ``entry.txt`` in ``MAKEFUN_OUTPUT_DIR`` when set,
otherwise ``/output``. The directory is created if missing, the file is UTF-8
encoded, and it deliberately ends with no trailing newline. Entries are capped
at 199 characters; ``EXPECTED_CHARS`` guards the exact length of this one.
"""

import os

ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
# make.fun allows at most 199 characters; this entry is deliberately tighter.
EXPECTED_CHARS = 134

ENTRY_TEXT = (
    "Restart required in 10 minutes. Yes, mid-presentation. The update changes "
    "one icon's shade of blue, and 'Remind me later' has retired."
)


def output_dir() -> str:
    """Return the target directory, honoring ``MAKEFUN_OUTPUT_DIR``."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def write_entry(directory: str) -> str:
    """Write the entry text into ``directory`` and return the file path."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, ENTRY_FILENAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    return path


def main() -> None:
    assert len(ENTRY_TEXT) == EXPECTED_CHARS, (
        f"entry text must be {EXPECTED_CHARS} characters, "
        f"got {len(ENTRY_TEXT)}"
    )
    path = write_entry(output_dir())
    print(f"wrote {path} ({len(ENTRY_TEXT)} chars)")


if __name__ == "__main__":
    main()
