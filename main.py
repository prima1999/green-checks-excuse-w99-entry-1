from pathlib import Path

LINES = [
    "All checks are green because I stubbed the database, ",
    "the network, the clock, and reality; production ",
    "only signed off on the first three.",
]


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("".join(LINES) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
