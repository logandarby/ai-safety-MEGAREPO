"""Sum reading time from the `###` entry headings in READING_LIST.md.

Usage: python tools/tally.py

Every `###` heading is an entry and must start with a code:
    ### M-30m Title      mainstream, 30 minutes
    ### O-1.5h Title     off-base, 1.5 hours
    ### M-? Title        mainstream, time unknown
Letters are case-insensitive and spaces inside the code are ignored
(`### m - 1.5 H Title` is fine). Headings inside ``` code fences are skipped.

The title must start with a Markdown link, `[Title](url)`. If there is no
link to give, end the title with `(no link)` instead:
    ### M-30m [Title](https://example.com)
    ### O-2h Title (no link)

Prints the totals for valid entries. Any malformed heading is reported with
its line number, and the script then exits with status 1.
"""

import re
import sys
from pathlib import Path

READING_LIST = Path(__file__).resolve().parent.parent / "READING_LIST.md"
GOAL_HOURS = 100
TAG_NAMES = {"M": "mainstream", "O": "off-base", "A": "academic"}
EXAMPLE = "expected e.g. 'M-30m', 'O-1.5h' or 'M-?'"

HEADING = re.compile(r"^###(?!#)(.*)$")
TAG_AND_DASH = re.compile(r"^(\S)\s*-\s*(.*)$")
NUMBER = re.compile(r"^(\d+(?:\.\d*)?|\.\d+)\s*(.*)$")
UNIT = re.compile(r"^([hm])(?=\s|$)\s*(.*)$", re.IGNORECASE)
LINK = re.compile(r"^\[[^\]]+\]\(\s*\S+?\s*\)")
NO_LINK = re.compile(r"\(\s*no\s+link\s*\)\s*$", re.IGNORECASE)


def check_link(title):
    """Raise ValueError unless the title starts with a link or opts out."""
    if LINK.match(title) or NO_LINK.search(title):
        return
    if title.startswith("["):
        raise ValueError("title starts with '[' but isn't a complete link; "
                         "expected '[Title](url)' with a non-empty title and url")
    raise ValueError("title isn't a link; use '[Title](url)', "
                     "or end the title with '(no link)' if there is none")


def parse_heading(text):
    """Parse the text after '###'. Returns (tag, minutes or None, title).

    Raises ValueError with a description of the first problem found.
    """
    rest = text.strip()
    if not rest:
        raise ValueError(f"empty heading; {EXAMPLE} followed by a title")

    match = TAG_AND_DASH.match(rest)
    if not match:
        raise ValueError(f"heading doesn't start with a code; {EXAMPLE}")
    tag, rest = match.group(1).upper(), match.group(2)
    if tag not in TAG_NAMES:
        raise ValueError(f"unknown tag '{match.group(1)}'; use M (mainstream) or O (off-base)")

    if rest.startswith("?"):
        minutes, title = None, rest[1:].strip()
    else:
        match = NUMBER.match(rest)
        if not match:
            found = rest.split()[0] if rest else "nothing"
            raise ValueError(f"expected a number or '?' after '{tag}-', found '{found}'")
        amount, rest = float(match.group(1)), match.group(2)
        match = UNIT.match(rest)
        if not match:
            found = rest.split()[0] if rest else "nothing"
            raise ValueError(f"expected unit 'h' or 'm' after the number, found '{found}'")
        unit, title = match.group(1).lower(), match.group(2).strip()
        minutes = amount * 60 if unit == "h" else amount

    if not title:
        raise ValueError("missing title after the code")
    check_link(title)
    return tag, minutes, title


def main():
    minutes_by_tag = {tag: 0.0 for tag in TAG_NAMES}
    entries_by_tag = {tag: 0 for tag in TAG_NAMES}
    untimed = []
    errors = []
    in_fence = False

    for line_number, line in enumerate(READING_LIST.read_text().splitlines(), start=1):
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        match = HEADING.match(line)
        if in_fence or not match:
            continue
        try:
            tag, minutes, title = parse_heading(match.group(1))
        except ValueError as error:
            errors.append((line_number, line, str(error)))
            continue
        entries_by_tag[tag] += 1
        if minutes is None:
            untimed.append(title)
        else:
            minutes_by_tag[tag] += minutes

    total = sum(minutes_by_tag.values())
    print(f"Entries: {sum(entries_by_tag.values())}")
    print(f"Total:   {total / 60:.1f} h of {GOAL_HOURS} h goal ({total / 60 / GOAL_HOURS:.0%})")
    for tag, name in TAG_NAMES.items():
        share = minutes_by_tag[tag] / total if total else 0
        print(f"  {name:>10}: {minutes_by_tag[tag] / 60:5.1f} h ({share:3.0%}), "
              f"{entries_by_tag[tag]} entries")
    if untimed:
        print(f"Without a time ({len(untimed)}):")
        for title in untimed:
            print(f"  - {title}")

    if errors:
        print(f"\n{len(errors)} malformed heading(s) in {READING_LIST.name}, not counted above:",
              file=sys.stderr)
        for line_number, line, message in errors:
            print(f"  line {line_number}: {message}\n    {line}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
