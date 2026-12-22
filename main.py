import os

ENTRY = (
    "Rating: inconsistent — promoted the succulent to the sunny sill, demoted me behind the books, "
    "waters me mainly before guests arrive, then flags my growth targets as 'concerning.'"
)


def main():
    # One line, well under the 200-character gate.
    assert len(ENTRY) <= 200 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
