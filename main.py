"""Monday Morning Punchlines — entry writer.

Writes one single-line joke about Monday mornings to /output/entry.txt.
The joke text is a fixed constant; the program is fully deterministic
(no randomness, no clock, no network, no file reads besides this file).
Every gate from RULES.txt is enforced by validate() before anything is
written: UTF-8, 1-200 characters, not whitespace-only, a single line,
and no control characters. A failed check exits non-zero and writes
nothing.
"""

import pathlib
import sys

FINAL_TEXT = (
    "Monday morning, my alarm asked for a raise. "
    "I gave it five more minutes and called it a promotion."
)

OUTPUT_PATH = pathlib.Path("/output/entry.txt")

MIN_CHARS = 1
MAX_CHARS = 200


def _is_single_line(text: str) -> bool:
    """True when the text holds no line break of any kind."""
    return "\n" not in text and "\r" not in text


def _is_not_blank(text: str) -> bool:
    """True when the text has at least one non-whitespace character."""
    return text.strip() != ""


def _is_utf8_encodable(text: str) -> bool:
    """True when the text encodes cleanly as UTF-8."""
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def _length_in_range(text: str) -> bool:
    """True when the character count sits inside the gate, 1-200."""
    return MIN_CHARS <= len(text) <= MAX_CHARS


def _no_control_chars(text: str) -> bool:
    """True when no C0/C1 control character hides in the text."""
    return all(not (ord(ch) < 0x20 or 0x7F <= ord(ch) < 0xA0)
               for ch in text)


CHECKS = {
    "is_not_blank": _is_not_blank,
    "is_single_line": _is_single_line,
    "is_utf8_encodable": _is_utf8_encodable,
    "length_in_range": _length_in_range,
    "no_control_chars": _no_control_chars,
}


def validate(text: str) -> bool:
    """Run every gate check in sorted name order; all must pass."""
    for check_name in sorted(CHECKS):
        if not CHECKS[check_name](text):
            print(f"gate failed: {check_name}", file=sys.stderr)
            return False
    return True


def write_entry(text: str, out: pathlib.Path) -> int:
    """Validate first, then write the exact text; 0 on success."""
    if not validate(text):
        return 1
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    return 0


def main() -> int:
    """Write the locked joke to /output/entry.txt."""
    return write_entry(FINAL_TEXT, OUTPUT_PATH)


if __name__ == "__main__":
    sys.exit(main())
