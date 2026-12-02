#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake — Variant B: Beginner-proof.

Deterministic: writes the recipe text to /output/entry.txt.
"""
import os
import shutil

RECIPE = """ONE-POUND BANANA CAKE
Moist, golden, and impossible to get wrong.

1. Heat oven to 350°F/175°C. Grease a 9x5-in loaf pan.
2. Cream 1 lb/454 g butter + 1 lb/454 g sugar 4 min until pale and fluffy.
3. Beat in 1 lb/454 g eggs (8-9) one at a time.
4. Mash 1 lb/454 g very ripe bananas (3-4, black-spotted) + 1 tsp vanilla.
5. Fold in 1 lb/454 g flour, 1 tsp baking powder, pinch salt, alternating with bananas; stop when just combined.
6. Bake 60-70 min until a skewer comes out clean, top deep golden, cake springs back.
7. Cool 10 min in the pan, then on a rack.

Eat it warm: tender buttery crumb, caramel-banana aroma, deep banana flavour in every bite.

Variations: (1) walnut crunch - fold in 1 cup chopped walnuts; (2) chocolate swirl - marble in 1/2 cup melted chocolate.

Tips: (1) Use black-spotted bananas - sweeter, moister crumb. (2) Don't overmix - stir just until no flour shows, for an even rise. (3) Bake the full time - underbaked centres taste raw, not caramelised banana."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    try:
        shutil.copy("/output/entry.txt", os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"))
    except Exception:
        pass

if __name__ == "__main__":
    main()
