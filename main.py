"""Write the make.fun competition entry to ``entry.txt``.

The single line of entry text is written to the output directory, which is
``MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``. The directory is
created if missing, the file is UTF-8 encoded, and it deliberately has no
trailing newline.
"""

import os

ENTRY_FILENAME = "entry.txt"
DEFAULT_OUTPUT_DIR = "/output"
EXPECTED_CHARS = 176

ENTRY_TEXT = (
    "Restart required: we waited six hours, then chose five minutes before "
    "your deadline \u2014 40 tabs open, nothing saved \u2014 to install a new "
    "shade of blue. Timing is our love language."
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
