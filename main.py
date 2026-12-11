#!/usr/bin/env python3
"""Write the funniest excuse for being late, in one line.

The entry is a single line, the excuse itself, written to ``entry.txt``
under ``MAKEFUN_OUTPUT_DIR``. It is deterministic: every run emits the
same text, byte for byte, so the submitted entry never drifts between
runs.

The joke
--------
The excuse hands the blame to a gadget that already bosses its owner
around: a smartwatch. It counted the walk to the meeting as a workout,
and workouts come with a mandatory cooldown — so the watch, not the
wearer, decided when arrival was allowed. The lateness is therefore
not laziness or bad planning; it is obedience to a fitness device that
takes its own rules far too seriously.

That inversion is the whole punchline. A watch is supposed to help you
be on time. Here it actively held its owner back, in the name of
health, and the owner is reporting the delay as if it were a medical
instruction rather than a choice.

Entry contract
--------------
The submitted text must stay exactly one line, between 1 and 200
characters, with no trailing newline. :func:`validate_excuse` enforces
that contract before anything is written, so a future edit to the
excuse line cannot silently change what gets submitted.
"""

import os

# The excuse itself. Do not edit this line without re-checking the
# entry contract: it is the submitted text, verbatim.
EXCUSE = (
    "My smartwatch counted the walk here as a workout, then made me "
    "cool down for ten minutes before I was allowed to arrive."
)

# Bounds from the entry contract (see the module docstring).
MIN_EXCUSE_LENGTH = 1
MAX_EXCUSE_LENGTH = 200

OUTPUT_FILENAME = "entry.txt"
OUTPUT_MODE = 0o644


def validate_excuse(text: str) -> None:
    """Check that *text* satisfies the entry contract.

    Raises
    ------
    TypeError
        If *text* is not a string.
    ValueError
        If *text* is empty, longer than 200 characters, or contains a
        newline (the entry must be exactly one line).
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string, got %s" % type(text).__name__)
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline)")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if not MIN_EXCUSE_LENGTH <= len(text) <= MAX_EXCUSE_LENGTH:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_EXCUSE_LENGTH, MAX_EXCUSE_LENGTH, len(text))
        )


def resolve_output_dir() -> str:
    """Return the directory the entry is written to.

    ``MAKEFUN_OUTPUT_DIR`` is honoured when set; otherwise the entry
    goes to ``/output``, the conventional location for this harness.
    """
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(output_dir: str) -> str:
    """Validate the excuse and write it to ``entry.txt`` in *output_dir*.

    Returns the path of the file that was written. The file holds the
    excuse exactly as written — no trailing newline — and is given
    mode 0644 so it is readable by whoever judges the entry.
    """
    validate_excuse(EXCUSE)
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, OUTPUT_FILENAME)
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    os.chmod(entry_path, OUTPUT_MODE)
    return entry_path


def main() -> None:
    """Entry point: write the excuse to the output directory."""
    write_entry(resolve_output_dir())


if __name__ == "__main__":
    main()
