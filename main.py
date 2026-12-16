import os
from pathlib import Path

ENTRY = """1. Ladle out one-third of the broth (1 litre from a 3-litre pot) into a jar; freeze labelled "salty" as a future soup base.
2. Top up with 1 litre plain water. Add 2 potatoes and 2 carrots diced small (1 cm) and a chopped onion. No salt.
3. Simmer 12 minutes, until potato is tender. Taste.
4. Still sharp? Stir in 100 ml cream or plain yogurt, 1 teaspoon lemon juice or vinegar, and a pinch of sugar. Simmer 2 minutes; never boil yogurt.
5. Serve over unsalted rice or with plain bread and fresh herbs.

Why it works: dilution is the only real fix; extra vegetables and dairy give the remaining salt more food to season.
"""


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
