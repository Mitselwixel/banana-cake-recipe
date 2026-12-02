#!/usr/bin/env python3
"""Write the One-Pound Banana Cake recipe to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib-only and deterministic. Self-checks on every run: the output is
valid UTF-8, 1-1000 characters, not only whitespace, with no trailing
whitespace, and byte-identical to the recipe text below when read back.
Exits non-zero if any check fails.
"""

import os
import sys

RECIPE = """One-Pound Banana Cake

Heat the oven to 170°C (150°C fan / 325°F). Grease and line a large 900 g (2 lb) loaf tin.

Cream 1 lb (454 g) butter with 1 lb (454 g) sugar until pale, about 4 min. Beat in 1 lb (454 g) eggs (about 8) one at a time, then 1 lb (454 g) mashed very ripe bananas (about 4, peeled) and 2 tsp vanilla.

Fold in 1 lb (454 g) flour, 2 tsp baking powder, 1 tsp bicarbonate of soda and a pinch of salt, just until the flour disappears.

Bake 65-75 min until a skewer in the centre comes out clean. Cool 10 min in the tin. Buttery, moist crumb, golden crust, deep banana flavour.

Variations: add 100 g walnuts and dark chocolate chunks; or swap in brown sugar with cinnamon and nutmeg for a spiced loaf.

Tips: weigh bananas peeled - skins lie. Stop the moment the flour vanishes, or the crumb toughens. Tent with foil if the top browns first."""

OUTPUT_NAME = "entry.txt"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME)

    # Self-checks before writing.
    if not 1 <= len(RECIPE) <= 1000:
        print(
            f"error: recipe is {len(RECIPE)} characters, must be 1-1000",
            file=sys.stderr,
        )
        return 1
    if not RECIPE.strip():
        print("error: recipe is only whitespace", file=sys.stderr)
        return 1
    if RECIPE != RECIPE.rstrip():
        print("error: recipe has trailing whitespace", file=sys.stderr)
        return 1

    data = RECIPE.encode("utf-8")

    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)

    # Round-trip check: read it back and compare bytes and text.
    with open(path, "rb") as f:
        back = f.read()
    if back != data:
        print("error: round-trip bytes differ", file=sys.stderr)
        return 1
    if back.decode("utf-8") != RECIPE:
        print("error: decoded text differs", file=sys.stderr)
        return 1

    print(f"wrote {path} ({len(RECIPE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
