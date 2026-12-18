from pathlib import Path

# One reusable formula plus one filled example, under 40 words:
# competitor proof, a named pain, a result, a playbook offer.
TEXT = (
    "Formula: {name}, {competitor} cut {pain} {result} in "
    "{days} — want the playbook? Example: Maya, BrightDental "
    "cut no-shows 31% in 30 days — want the playbook?"
)


def main() -> None:
    if not 1 <= len(TEXT) <= 280:
        raise ValueError("text must be 1 to 280 characters")
    if len(TEXT.split()) >= 40:
        raise ValueError("formula plus example under 40 words")
    if TEXT.count("{") != 5:
        raise ValueError("five fill-in slots, no more")
    if TEXT.count("playbook") != 2:
        raise ValueError("formula and example share the offer")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
