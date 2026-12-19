import os

ENTRY = (
    "Sorry, the printer started printing my resignation, "
    "so I stayed to negotiate better terms with it."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 150
    assert len(ENTRY.split()) <= 20
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
