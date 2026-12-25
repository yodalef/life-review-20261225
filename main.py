import os

ENTRY = (
    "Two stars: in 2026 my houseplants thrived on neglect while I, "
    "the one watering them, needed three alarms, two coffees and a nap "
    "to answer a single email marked 'quick question.'"
)
LIMIT = 200


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()
