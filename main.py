"""The Cat's One-Line Resignation Letter (25 words, 200-char gate)."""
import os

ENTRY = (
    "I resign immediately: you moved my bowl six inches, audited my "
    "litter daily, and called my 6 a.m. briefing 'yowling.' "
    "Exit interview: under the sofa."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
