#!/usr/bin/env python3
"""Write recipe.md: an iced matcha latte specified entirely in grams.

The organising idea is that ice melt is not an accident that happens to
the drink; it is a measured ingredient. The recipe budgets 30 g of melt
over the first ten minutes, so the latte is built slightly too strong
on purpose and lands exactly right as you drink it.
"""

import os

HEADER = """\
# The Melt-Budget Iced Matcha Latte

Every quantity below is in grams. No spoons, no cups, no "a handful of ice" — because the difference between a vivid, creamy iced matcha latte and a pale, watery one is about 30 g of meltwater, and you cannot manage what you do not weigh.

The whole recipe is six numbers:

    4 g matcha · 40 g water · 6 g sugar · 0.2 g salt
    160 g milk · 120 g ice            total in the glass: 330.2 g

Three temperatures meet in one glass: a 75 °C whisked slurry, 4 °C milk,
and freezer-cold ice. The drink is deliberately over-concentrated at the
first sip (1.90% matcha by weight) and relaxes to its target (1.67%)
after roughly 30 g of ice has melted, about ten minutes in. You are not
racing the melt; the melt is on the payroll.
"""

INGREDIENTS = """\
## Ingredients, and what each gram is doing

| Ingredient | Grams | Job in the glass |
|---|---:|---|
| Ceremonial-grade matcha | 4.0 | Colour, umami, caffeine (~120 mg) |
| Water, 75 °C (167 °F) | 40 | Whisking medium; 10× the matcha |
| Granulated sugar | 6.0 | 1.5× the matcha; rounds the bitterness |
| Fine sea salt | 0.2 | Suppresses bitterness, lifts sweetness |
| Whole milk, 4 °C (39 °F) | 160 | Body; 40 g of milk per 1 g of matcha |
| Ice, large cubes | 120 | Chilling plus the 30 g melt budget |
| **Total** | **330.2** | Fits a 400 ml glass with headroom |

Why these ratios:

- **1 : 10 matcha to water.** Below 1:8 the slurry is paste and clumps
  survive whisking; above 1:12 it is thin and the foam collapses before
  it reaches the milk. 40 g for 4 g is the sweet spot.
- **40 : 1 milk to matcha.** This is what makes it a latte rather than
  green milk. At 50:1 (200 g milk) the matcha becomes a rumour; at 30:1
  (120 g) the drink turns chalky and astringent.
- **Sugar at 1.5× the matcha.** Sweetness is dosed against the bitter
  ingredient, not against the whole drink, so it scales cleanly. In the
  finished glass it is 2.5% by weight — present, never syrupy.
- **Ice at 75% of the milk weight.** 120 g of large cubes chills fast
  and melts slowly. The same weight in crushed ice has several times
  the surface area and blows the melt budget in three minutes.
- **0.2 g salt.** Not enough to taste as salt. It is a bitterness
  dimmer: catechin harshness drops and the sugar reads sweeter, which
  is why the sugar can stay at 6 g instead of creeping to 9 g.

A note on the matcha itself: buy small and store it cold, dark, and
sealed. An opened 30 g tin is about seven glasses at 4.0 g; past a
month open, the top notes fade and no ratio in this document can bring
them back. Culinary-grade matcha can work, but it is bred for baking:
expect to raise sugar to 8.0 g and accept a duller green. If the powder
smells like hay instead of sweet grass, it will taste like hay too.
"""

EQUIPMENT = """\
## Equipment

- A scale reading to 0.1 g — the salt and matcha live below a 1 g scale's resolution; guessing them is guessing the recipe.
- A fine sieve for the matcha, and a chasen (bamboo whisk) or small milk frother. A fork will not do.
- A spouted bowl or jug, at least 300 ml, for whisking.
- A 400 ml glass chilled 10 minutes in the freezer: a warm glass spends the first 5–8 g of melt cooling itself, off-budget.
- Large ice cubes, roughly 30 g each, so 120 g is four cubes (eight 15 g cubes melt slightly faster).
"""

METHOD = """\
## Method

1. **Sift.** Put the bowl on the scale, tare, sift in 4.0 g matcha,
   then add 6.0 g sugar and 0.2 g salt. Sifting is non-negotiable:
   matcha clumps are hydrophobic, and an unsifted clump that survives
   whisking becomes a bitter green pellet in the last sip.
2. **Bloom.** Add 10 g of the 75 °C water and whisk to a glossy paste,
   about 10 seconds. This wets every particle before the rest of the
   water arrives. Water hotter than 80 °C scalds matcha into spinach
   and bitterness; cooler than 70 °C leaves it dull and grassy.
3. **Whisk.** Add the remaining 30 g water. Whisk in a fast M/W motion
   from the wrist, tines barely touching the bowl, for 30 seconds,
   until the surface is covered in fine foam with no bubbles larger
   than 2 mm. The sugar and salt dissolve completely in the hot slurry,
   which is why they go in now and not into cold milk.
4. **Build.** Fill the chilled glass with 120 g ice. Pour 160 g cold
   milk over the ice. The milk should sit at about 4 °C; warm milk
   spends melt budget instantly and flattens the layers.
5. **Float.** Pour the matcha slurry slowly over the back of a spoon
   held just above the milk, or down the inside wall of the glass. It
   should settle as a distinct green cap over white milk — the two-tone
   look is also a diagnostic: sharp layers mean temperatures were right.
6. **Rest 60 seconds, then stir** with a long spoon, five slow turns,
   lifting from the bottom. The colour should become a uniform jade.
   Drink within 15 minutes; the recipe is tuned for minutes 2–12.
"""

SENSORY = """\
## Sensory targets

- **Colour:** opaque jade, like young bamboo in shade. Grey-green means old or scalded matcha; neon means too little milk.
- **First sip (minute 1):** assertive — matcha forward, lightly sweet, very cold, foam present. If it tastes perfect now it will taste weak at minute ten; it is supposed to start strong.
- **Minute ten:** the target. Creamy first, then umami, then a clean bitter finish that clears in seconds; sweetness in the background, never coating the tongue.
- **Texture:** silky, no grit between the teeth, no powdery residue. Grit means the sieve step was skipped or rushed.
- **Temperature:** 3–5 °C in the glass. Above 7 °C the milk fat reads greasy and the matcha turns muddy.
"""

SCALING = """\
## Scaling (every row is exact; no rounding drift)

| | 0.5× | 1× | 1.5× | 2× |
|---|---:|---:|---:|---:|
| Matcha | 2.0 g | 4.0 g | 6.0 g | 8.0 g |
| Water (75 °C) | 20 g | 40 g | 60 g | 80 g |
| Sugar | 3.0 g | 6.0 g | 9.0 g | 12.0 g |
| Salt | 0.1 g | 0.2 g | 0.3 g | 0.4 g |
| Milk (4 °C) | 80 g | 160 g | 240 g | 320 g |
| Ice | 60 g | 120 g | 180 g | 240 g |
| **Total** | **165.1 g** | **330.2 g** | **495.3 g** | **660.4 g** |

Scale the glass too: 250 ml for 0.5×, 400 ml for 1×, 600 ml for 1.5×, and split 2× across two glasses — melt depends on surface area, and two glasses keep the budget honest. Whisk 20, 30, 40, and 50 seconds respectively.
"""

MELT = """\
## The melt budget, minute by minute

Liquid in the glass starts at 210.2 g (everything except the ice) and
grows as cubes melt. Matcha concentration is the number to watch:

| Minute | Melt so far | Liquid | Matcha % | How it should taste |
|---:|---:|---:|---:|---|
| 0 | 0 g | 210.2 g | 1.90% | Almost too strong; foam on top |
| 3 | 10 g | 220.2 g | 1.82% | Bold, cold, still layered at heart |
| 6 | 18 g | 228.2 g | 1.75% | Approaching balance |
| 10 | 30 g | 240.2 g | 1.67% | The target: creamy, umami, clean |
| 15 | 42 g | 252.2 g | 1.59% | Softer; finish the glass soon |

Two levers control whether reality matches this table. Cube size is the
big one: four 30 g cubes melt near the budget, while crushed ice can
deliver 30 g of melt before minute four. The second is the glass: a
freezer-chilled glass keeps the melt in the drink instead of spending
it on warm glassware. If your kitchen is above 28 °C, add 20 g more ice
(140 g total) — extra ice chills without diluting faster, because melt
is driven by heat, not by how much ice is present.
"""

VARIANTS = """\
## Variants (grams changed, everything else identical)

- **Stronger / café-style:** matcha 5.0 g, water 50 g, sugar 7.0 g, milk 150 g, ice 120 g, salt 0.2 g; total 332.2 g. Matcha rises 25% while the 1:10 slurry and near-constant total keep the melt budget intact. Do not also cut the sugar.
- **Unsweetened:** remove the 6.0 g sugar, add 6.0 g milk (166 g); total unchanged at 330.2 g. Keep the salt — without sugar it matters more. Use your freshest matcha; there is nowhere to hide.
- **Oat milk:** 160 g barista oat milk replaces the dairy, sugar halves to 3.0 g (oat brings its own sweetness); total 327.2 g. Whisk a full 40 seconds — oat fat is thinner, so the foam needs the help.
- **Honey:** 8.0 g honey replaces 6.0 g sugar and water drops to 38 g, holding the total at 330.2 g. Dissolve it in the hot slurry; cold honey sinks and sweetens only the last third.
- **Vanilla:** 2.0 g vanilla extract into the milk, milk down to 158 g; total unchanged. Vanilla amplifies perceived sweetness, so it pairs with sugar cut to 4.0 g (total then 328.2 g).
- **Strawberry layer:** macerate 40 g diced strawberries with 4.0 g sugar for 10 minutes; fruit first in the glass, then ice, milk down to 130 g, slurry sugar down to 2.0 g. Total 4 + 40 + 2 + 0.2 + 130 + 120 + 44 = 340.2 g; use a 450 ml glass, stir only twice.
"""

TROUBLESHOOTING = """\
## Troubleshooting

| Symptom | Likely cause | Fix, in grams |
|---|---|---|
| Bitter, harsh finish | Water over 80 °C, or old matcha | Whisk at 75 °C; next time sugar 7 g |
| Weak and milky | Melt blew the budget, or milk crept up | Bigger cubes; hold milk at 160 g |
| Gritty last sips | Unsifted clumps | Sift; bloom with 10 g water first |
| Flat, no foam | Whisk too slow, slurry too thin | 30 s fast M/W; keep water at 40 g |
| Too sweet | Sugar dosed to the glass, not the matcha | Back to 6.0 g (1.5× the matcha) |
| Layers merge instantly | Milk warm, or poured too fast | Milk at 4 °C; pour over a spoon |
| Grey-green colour | Scalded or stale matcha | 75 °C water; fresher tin, stored cold |
| Watery by minute five | Crushed ice or warm glass | 30 g cubes; chill the glass 10 min |
| Salty edge | Salt over 0.3 g | Weigh 0.2 g; never pinch-and-hope |

One change at a time, and write it down in grams. A recipe recorded as
"a bit more matcha" cannot be repeated; "4.5 g matcha, rest unchanged"
can, and that repeatability is the entire point of this page.
"""

CALIBRATION = """\
## Calibrate it to your matcha in three glasses

Matcha varies more than any other ingredient here, so treat 4.0 g as a starting coordinate, not scripture. Make it once as written, then adjust exactly one dial per glass:

- **Strength:** ±0.5 g matcha, water following at 10× (4.5 g matcha means 45 g water), milk moving the opposite way by the same total to keep 330.2 g in the glass.
- **Sweetness:** ±1.0 g sugar. Below 4.0 g the drink turns austere; above 9.0 g it is dessert and the matcha goes quiet.
- **Richness:** swap milk and ice gram for gram — 170 g milk / 110 g ice is plusher but balances sooner; 150 g / 130 g stays bracing longer in a hot room.

Three glasses of honest notes beat a month of vibes. When minute ten tastes like the target above, stop: that is your number, and it will still be your number next month because it is written in grams.

## Final checklist

- [ ] Scale on, 0.1 g resolution, bowl tared; 4.0 g matcha sifted, 6.0 g sugar, 0.2 g salt
- [ ] 40 g water at 75 °C: bloom with 10 g, whisk with 30 g, 30 seconds to fine foam
- [ ] Glass chilled, 120 g large-cube ice, 160 g milk at 4 °C, slurry floated over a spoon
- [ ] 60-second rest, five slow stirs; first sip bold, minute ten balanced, done by minute 15
"""

SECTIONS = [
    HEADER,
    INGREDIENTS,
    EQUIPMENT,
    METHOD,
    SENSORY,
    MELT,
    SCALING,
    VARIANTS,
    TROUBLESHOOTING,
    CALIBRATION,
]


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = "\n".join(section.rstrip("\n") for section in SECTIONS) + "\n"
    path = os.path.join(out_dir, "recipe.md")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
