"""Write next week's wallet horoscope to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Next week, Saturn introduces your twelve wallets to the checker: "
    "one person, a disqualified community, Season Two homework."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
