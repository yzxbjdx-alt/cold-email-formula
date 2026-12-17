"""make.fun entry: Cold Email Formula.

Writes the entry text to /output/entry.txt and prints it.
"""

ENTRY = """SUBJECTS (pick 1): [FirstName], quick idea for [Company] / [Trigger] → one fix / 17 min to cut [Pain]?
OPENER: Hi [FirstName] — saw [Trigger: launch/hire/post, dated]. Teams at that stage usually hit [Pain] within [timeframe]; [SimilarCompany] fixed it in [X days].
PITCH: [Product] does [one outcome] without [usual cost]. No rip-and-replace: it plugs into [ToolTheyUse] and pays back if it saves [N] hrs/week.
CTA: Worth a 17-minute look Tue 10:20 or Thu 14:40? Reply 1 or 2 — I'll send the invite, no deck.
— [Name], [Role]
FOLLOW-UP (day 4): [FirstName], floating this up: if [Pain] isn't live, reply 'later' and I'll close the loop. If it is, 17 min, your pick of the two times above.
RULE: If you can't fill [Trigger] with something you actually saw, don't send. No trigger, no email.
EXAMPLE: 'Saw you opened the Austin warehouse Mar 3; similar ops teams drown in returns by week 6 — we cut that queue 31% in 19 days.'"""


REQUIRED_MARKERS = ("SUBJECTS", "OPENER", "PITCH", "CTA", "FOLLOW-UP", "RULE", "EXAMPLE")
MAX_CHARS = 1000


def validate_entry(text: str) -> None:
    """Fail loudly if the formula loses a required part or runs long."""
    missing = [m for m in REQUIRED_MARKERS if m not in text]
    if missing:
        raise ValueError(f"entry missing sections: {', '.join(missing)}")
    if "[Trigger]" not in text:
        raise ValueError("entry must keep the [Trigger] placeholder")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over {MAX_CHARS}")


def main() -> None:
    validate_entry(ENTRY)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
