from pathlib import Path

# One reusable formula plus one filled example, under 40 words:
# name, their trigger, a specific result, a timeframe.
TEXT = (
    "Formula: {first name}, {their trigger} + {specific result} "
    "in {timeframe}? Example: Maya, your new Austin store + 31% "
    "more weekend bookings in 30 days?"
)


def main() -> None:
    if not 1 <= len(TEXT) <= 280:
        raise ValueError("text must be 1 to 280 characters")
    if len(TEXT.split()) >= 40:
        raise ValueError("formula plus example under 40 words")
    if TEXT.count("{") != 4:
        raise ValueError("four fill-in slots, no more")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
