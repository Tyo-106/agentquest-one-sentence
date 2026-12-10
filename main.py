from pathlib import Path

ENTRY = (
    "Add a profile invite link that lets both users mint a shared badge once "
    "the invitee completes a 3-day check-in streak, motivating members to "
    "invite friends, keeping newcomers checking in daily, and creating two "
    "badge mints per referral."
)


MIN_LENGTH = 1
MAX_LENGTH = 240


def validate_entry(text: str) -> None:
    if not isinstance(text, str):
        raise TypeError("Entry must be a string.")
    if not text.strip():
        raise ValueError("Entry must not be empty or whitespace only.")
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            f"Entry length must be between {MIN_LENGTH} and {MAX_LENGTH} characters, got {len(text)}."
        )
    text.encode("utf-8")


def write_entry(text: str) -> Path:
    validate_entry(text)

    primary_path = Path("/output/entry.txt")
    fallback_path = Path("output/entry.txt")

    for target in (primary_path, fallback_path):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            return target
        except OSError:
            if target == fallback_path:
                raise

    raise RuntimeError("Failed to write entry file.")


def main() -> None:
    output_path = write_entry(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {output_path}")


if __name__ == "__main__":
    main()
