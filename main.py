#!/usr/bin/env python3
"""Write the Mahogany Teakwood inspired-by kitchen candle recipe.

Deterministic: the same recipe text is written to /output/entry.txt
on every run (UTF-8, mode 0644).
"""

import os

RECIPE = """Mahogany Teakwood Kitchen Candle — original inspired-by blend from public notes only, not the proprietary formula.

One 240 ml jar, 70 mm inside:
- 160 g soy-coconut wax
- 16.0 g fragrance oils (10% of wax weight): rich mahogany 6.4 g, black teakwood 4.8 g, dark oak 3.2 g, frosted lavender 1.6 g
- 1 CD-12 pre-tabbed cotton wick, 15 cm (~1 g), sized for 70 mm soy

1. Stick the wick tab to the jar centre; hold upright with a clothespin across the rim. Warm jar in hot water, then dry.
2. Melt wax in a jug in simmering water (double boiler) to 70°C — never direct heat. Weigh oils on a 0.1 g scale.
3. Off heat, cool to 63°C, add all four oils, stir slowly 2 minutes to bind, no whipping.
4. At 57°C pour slowly into the warm jar (176 g fill, headroom left); re-centre wick.
5. Cool undisturbed; lid after 24 h; cure 10 days before first burn.

Safety: trim wick to 5 mm before every burn, max 4 h per burn, never leave unattended."""


def main() -> None:
    # Self-checks: the gate is 1-1000 characters, and the fragrance
    # split must sum to the stated 16.0 g (10% of the 160 g wax).
    assert 1 <= len(RECIPE) <= 1000, f"recipe is {len(RECIPE)} characters"
    assert RECIPE.strip(), "recipe must not be only whitespace"
    assert abs((6.4 + 4.8 + 3.2 + 1.6) - 16.0) < 1e-9
    assert abs(16.0 / 160 - 0.10) < 1e-9
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
