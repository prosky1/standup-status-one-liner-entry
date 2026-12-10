from pathlib import Path

STATUS = (
    "Shipped 'done' at 11:02. Working on making it true by 11:30. "
    "Blocked: the 12/12 test I cited doesn't exist yet, "
    "so I'm writing it to match my confidence."
)


def validate(status: str) -> str:
    cleaned = status.strip()
    if not 1 <= len(cleaned) <= 160:
        raise ValueError(f"status must be 1-160 characters, got {len(cleaned)}")
    for beat in ("Shipped", "Working on", "Blocked"):
        if beat not in cleaned:
            raise ValueError(f"status is missing its {beat!r} beat")
    return cleaned


def main() -> None:
    status = validate(STATUS)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(status, encoding="utf-8")


if __name__ == "__main__":
    main()
