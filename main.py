"""The Coco Mademoiselle Copycat Perfume Recipe Contest.

One short DIY recipe, at most 800 characters, for a homemade perfume
in the spirit of Coco Mademoiselle from its public notes.
"""

LINE = (
    "Bright Patchouli Rose (10 ml): in a small glass bottle add 6 ml "
    "perfumer's alcohol, then base first — 8 drops patchouli, 4 vetiver, "
    "6 vanilla, 4 white musk — so the drydown is set before it sparkles. "
    "Heart: 10 drops May rose, 6 jasmine, 4 lychee. Top: 12 drops Sicilian "
    "orange, 8 bergamot. Cap, shake 30 seconds, rest 48 hours in a dark "
    "cupboard, shake again, then pour into a small spray bottle. "
    "The lychee is the twist: it keeps the rose "
    "fresh instead of powdery. Patch-test first; use within 6 months."
)


def main() -> None:
    assert 1 <= len(LINE) <= 800, "recipe must fit the 800-character cap"
    print(LINE)


if __name__ == "__main__":
    main()
