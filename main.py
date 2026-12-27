"""Write the one-line pancake recipe to /output/entry.txt.

Metric amounts keep every quantity exact within the 200-character gate;
the stiff-whipped white, folded in after the rest, is the height trick.
The LINE constant below is the submitted recipe and must stay one line.
"""

import os

LINE = (
    "Mix 120g flour, 15g sugar, 10g baking powder, 2g soda, 3g salt, 180ml "
    "buttermilk, 1 yolk, 30g brown butter; rest 10 min, fold in stiff white, "
    "fry medium-low till bubbles pop, edges matte; flip once."
)


def main() -> None:
    # Gate self-check: one line, 1-200 characters, not only whitespace.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200 and LINE.strip(), (
        "LINE must be a single non-empty line of at most 200 characters"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
