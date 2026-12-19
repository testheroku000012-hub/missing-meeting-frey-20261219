import os

ENTRY = (
    "Sorry, the printer started printing my resignation, "
    "so I stayed to negotiate better terms with it."
)


def main() -> None:
    # Sponsor form: one English sentence, at most 20 words;
    # kit gate: /output/entry.txt must be 1-150 characters.
    assert 1 <= len(ENTRY) <= 150
    assert len(ENTRY.split()) <= 20
    assert ENTRY.endswith(".") and ENTRY.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
