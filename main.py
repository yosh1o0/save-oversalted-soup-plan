import os
from pathlib import Path

ENTRY = """1. Ladle out one-third of the broth (about 1 litre from a 3-litre pot) into a jar; freeze it labelled "salty" for a future soup base. Nothing is wasted.
2. Top the pot back up with 1 litre of plain water. Add 2 potatoes and 2 carrots, diced small (1 cm), plus a chopped onion if you have one. No salt.
3. Simmer 12 minutes, until the potato is tender. Taste.
4. Still sharp? Stir in 100 ml cream or plain yogurt and 1 teaspoon lemon juice or vinegar, plus a pinch of sugar. Simmer 2 more minutes; do not boil after the yogurt.
5. Serve over unsalted rice or with plain bread, fresh herbs on top.

Why it works: dilution is the only real fix; the new vegetables and dairy give the remaining salt more food to season.
"""


def main() -> None:
    out_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
