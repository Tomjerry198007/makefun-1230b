"""The bus speaks: one excuse sentence, written to /output/entry.txt."""
import os

SENTENCE = (
    "I didn't skip your stop; I saw you waving like a flag, panicked, "
    "and decided you were cheering for the next bus instead."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
