"""Kitchen candle entry: write the inspired-by Mahogany Teakwood recipe.

The recipe is an original blend built only from the public notes
(rich mahogany, black teakwood, dark oak, frosted lavender), sized
for one 240 ml jar at a 8.9% fragrance load. Standard library only.
"""
import os

ENTRY = """Mahogany Teakwood, inspired-by — my original blend from the public notes only, not the proprietary formula. One 240ml, 70mm-wide jar (196g fill).
You need: 180g soy wax; 16g fragrance oils (8.9% load; woods lead, lavender just frosts the top): 6g rich mahogany, 5g black teakwood, 3g dark oak, 2g frosted lavender; ECO-10 cotton wick, glue dot, thermometer, pouring jug, scales.
1. Glue the wick dead-centre in the warm, dry jar and hold it upright with a wick bar.
2. Melt the wax in the jug in a pan of simmering water to 75°C — a double boiler, never direct heat.
3. Take off the heat; at 65°C add all 16g oils and stir slowly for 2 minutes so they bind into the wax.
4. At 55–60°C pour slowly into the jar to just below the rim; tap the sides gently to release air bubbles; after 10 minutes, top up any sinkhole with leftover wax.
5. Cool undisturbed 24 hours, trim the wick to 5mm, then cure 10 days before the first burn for full throw.
Safety: never leave the lit candle unattended."""


def main():
    # The grader reads /output/entry.txt; MAKEFUN_OUTPUT_DIR lets the
    # same program run in a local sandbox for the self-test.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert len(ENTRY) <= 1000, "recipe must stay under the 1000-char gate"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
