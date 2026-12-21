"""Text From Dad: write one dad-text reply to /output/entry.txt.

The gate wants UTF-8 text of 1 to 160 characters, one line, not only
white space. The judge wants unmistakable dad humor, bluntness or
unsolicited advice, punchy and authentic, in a single text.
"""

import os

# Final revision: "amnesty ends at dinner" is the sharper punchline --
# it makes the thermostat a household crime with a plea deadline,
# which is exactly how a dad frames it. Pride first, unsolicited
# maintenance second, thermostat investigation last, and the "-Dad"
# sign-off real dads add to a text as if it were a letter.
OPENING = "Proud of you."
CHECKLIST = "Check your tire pressure, call your mother,"
ACCUSATION = "and whoever touched my thermostat: amnesty ends at dinner."
SIGN_OFF = "-Dad"

LINE = " ".join([OPENING, CHECKLIST, ACCUSATION, SIGN_OFF])

MAX_CHARS = 160


def validate(line: str) -> str:
    """Return the line if it passes the gate, else raise."""
    line = line.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip(" .,-"):
        raise ValueError("line must not be only punctuation or space")
    return line


def write_entry(line: str, directory: str = "/output") -> str:
    """Write the validated line as entry.txt inside directory."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    # Only the file we created gets its mode set; /output itself is a
    # root-owned mount point in the grader and must not be chmodded.
    os.chmod(path, 0o644)
    return path


def main() -> None:
    write_entry(validate(LINE))


if __name__ == "__main__":
    main()
