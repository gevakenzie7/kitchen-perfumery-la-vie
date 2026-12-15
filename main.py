"""Kitchen Perfumery La Vie Est Belle inspired-by entry for make.fun.

Mechanism memo (ATM): the brief asks for a kitchen-scale,
inspired-by perfume formula, so the evidence/recipe format is
the specification — every public note of La Vie Est Belle
(blackcurrant and pear on top; iris, jasmine and orange blossom
in the heart; praline, vanilla, patchouli and tonka in the base)
appears with a weighable gram amount, and the grams sum exactly
to a 100.0g batch including the perfumer's alcohol carrier.
The method is followable in a kitchen in order (base, heart,
top, alcohol), with concrete times (swirl 1 minute, shake 30
seconds, macerate 14 days, rest 2 days) and a safety patch-test
close, which is the responsible sting a real perfumer ends on.

Variants considered:
1. Full 100g gram recipe with method and patch-test (chosen).
2. Drops-based recipe — rejected: drops are not weighable or
   reproducible, and the brief's kitchen format rewards grams.
3. Percentages only — rejected: no batch size, nothing to weigh.

Two-layer gate: layer 1 (format) — fits the 800-character cap,
grams sum to exactly 100.0g, all public notes present.
Layer 2 (mechanism) — one recipe executed deep rather than a
list of vague suggestions, causal quantities, concrete times,
safety close last.
"""

import os

ENTRY = (
    "Inspired-by La Vie Est Belle, 100g kitchen batch. "
    "Top: blackcurrant oil 1.2g, pear accord 1.8g. "
    "Heart: iris oil 2.4g, jasmine oil 2.0g, orange blossom oil 1.6g. "
    "Base: praline accord 4.0g, vanilla oil 3.0g, patchouli oil 1.5g, "
    "tonka bean oil 2.5g. "
    "Carrier: perfumer's alcohol 80.0g. Total 100.0g. "
    "Method: weigh base oils into a clean glass bottle, add heart then "
    "top oils, swirl 1 minute. Pour in alcohol slowly, cap, shake 30 "
    "seconds. Macerate 14 days in a dark cupboard, shaking once daily; "
    "rest 2 more days, then decant into a spray bottle, leaving any "
    "sediment behind. "
    "Safety: patch-test one spray on the inner elbow and wait 24 hours "
    "before wearing; stop if irritation appears."
)

GRAMS = [1.2, 1.8, 2.4, 2.0, 1.6, 4.0, 3.0, 1.5, 2.5, 80.0]


def main():
    assert 1 <= len(ENTRY) <= 800, "entry must fit the 800-character cap"
    assert abs(sum(GRAMS) - 100.0) < 1e-9, "grams must sum to 100.0g"
    assert ENTRY.endswith("appears."), "safety close stays last"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
