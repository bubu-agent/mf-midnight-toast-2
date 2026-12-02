"""Midnight Toast entry for make.fun's "The Midnight Toast Recipe Contest".

Writes a single toast recipe to /output/entry.txt: Midnight
Toffee-Banana Toast. One thick slice of white bread plus exactly four
ordinary pantry ingredients (banana, butter, brown sugar, cinnamon).
The banana fries in the butter while the brown sugar bubbles into a
dark toffee sauce in the same pan, then everything is spooned hot over
crisp toast. About 5 minutes, one pan, steps a first-time cook can
follow. The entry text is 553 characters plus a trailing newline
(554 total), inside the gate's 1..600 characters. Standard library
only; fully deterministic.
"""

import os

RECIPE = (
    "Midnight Toffee-Banana Toast\n"
    "Take one thick slice of white bread, a small banana, a knob of butter, "
    "a spoonful of brown sugar and a pinch of cinnamon.\n"
    "1. Warm the butter in a small pan until it foams and turns nutty, "
    "about a minute.\n"
    "2. Slice the banana lengthways and fry a minute each side until golden "
    "at the edges.\n"
    "3. Shower over the sugar and cinnamon and swirl for half a minute while "
    "it bubbles into dark toffee.\n"
    "4. Toast the bread until the edges crisp, pile the hot banana and all "
    "the toffee on top, and eat it standing up before the sugar sets."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # The gate accepts 1..600 characters of UTF-8 text in /output/entry.txt.
    text = RECIPE + "\n"
    assert 1 <= len(text) <= 600, len(text)
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read back what the grader will read: the file must hold exactly the recipe.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt does not match the recipe"
    # Re-check the gate on the text read back, not just on the constant.
    assert 1 <= len(written) <= 600, len(written)
    assert written.strip(), "entry must not be only whitespace"
    assert written.startswith("Midnight Toffee-Banana Toast"), "recipe title lost"


if __name__ == "__main__":
    main()
