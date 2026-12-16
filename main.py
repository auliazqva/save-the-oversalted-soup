"""Save the Oversalted Soup - make.fun entry.

Gate (kit RULES): /output/entry.txt UTF-8, 1-780 characters.
Task brief: at most 120 words, numbered steps, amounts, times,
ordinary kitchen staples only, one closing line on why it works.
Judge order: real rescue > really works > easy under stress >
least waste > one-line why. Only 1 paid place, so the plan must
beat near-identical dilution plans on credibility and waste.

Workshop - 8 candidate plans scored /5
(effectiveness / feasibility / speed / clarity):
A. Raw potato halves simmered to "absorb salt", discard.
   1/4/3/4 - myth: potato takes up salty liquid only in
   proportion, barely dents a full pot; wastes food/time.
B. Sugar + vinegar to mask saltiness.  2/5/5/4 - masks, does
   not cut salinity; sweet-sour vegetable soup risks worse.
C. Add water only, simmer down.  3/5/3/4 - dilutes but soup
   turns thin/watery and reducing re-concentrates the salt.
D. Ladle out 1/3 broth, replace with boiling water, add
   unsalted bulk (peas/beans), taste, repeat smaller swap,
   finish acid+fat.  5/5/5/5 - true dilution, keeps body,
   built-in taste loop for "far too" salty. WINNER, refined.
E. Blend in unsalted cooked rice/pasta.  3/3/2/3 - needs
   cooked starch on hand; gummy, changes the soup entirely.
F. Cream/coconut milk stirred in.  2/4/5/4 - fat softens
   perception only; a full pot stays salty, may split.
G. Serve over unsalted rice/bread, call it stew.  2/4/5/3 -
   dodges the brief; soup itself still inedible, guests notice.
H. Bin half, rebuild with fresh veg.  4/2/1/3 - works but
   maximum waste and not doable well in 20 minutes.

Refinements over plain D, aimed at judge criteria 2-4:
- Kettle first: boiling water keeps the pot at a simmer, so
  the clock is honest (cold water would cost ~5 minutes).
- Saved broth is frozen as salty stock, not binned: the
  least-waste move, and honest about where the salt went.
- A second, smaller swap is conditional on tasting, so a
  merely-too-salty pot is not over-diluted and a far-too-
  salty one still gets fixed inside the 20 minutes.
- Acid/fat last, off heat, labelled as rebalancing only -
  no masking claim; the why-line says dilution did the work.
"""

import os

ENTRY = """1. Minutes 0-2: kettle on. Ladle 1 litre of broth from the 3-litre pot into a jug; freeze it later as salty stock, don't bin it.
2. Add 1 litre boiling water and a drained, rinsed 400g tin of beans, or 300g frozen peas. Simmer 6 minutes; never boil it down, that re-concentrates salt.
3. Minute 9, taste. Still harsh? Swap another 500ml broth for 500ml boiling water; simmer 3 minutes.
4. Off heat, stir in 1 tablespoon lemon juice or vinegar and 2 tablespoons olive oil or cream. Rest 2 minutes, taste, add herbs, not salt.
Why: only removing salty liquid and diluting truly lowers salt; acid and fat just rebalance flavour."""


def main() -> None:
    words = len(ENTRY.split())
    chars = len(ENTRY)
    assert 1 <= chars <= 780, chars          # sealed gate
    assert words <= 120, words               # task brief cap
    assert ENTRY.count("\n") == 4            # 4 steps + why line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"{words} words, {chars} chars (caps: 120 words, 780 chars)")
    print(ENTRY)


if __name__ == "__main__":
    main()
