# coco-mademoiselle-copycat-recipe

[![make.fun · u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/qq85397059/coco-mademoiselle-copycat-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/qq85397059/coco-mademoiselle-copycat-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

A copycat-style DIY perfume recipe inspired by the famous citrus–floral–patchouli
profile of Coco Mademoiselle, plus a calculator that scales it to any bottle size
and strength. The recipe is built from the publicly described note families —
sparkling orange/bergamot/mandarin and orange blossom on top, rose, jasmine,
ylang ylang and mimosa in the heart, and patchouli, white musk, vanilla, vetiver
and tonka in the base — balanced as an original home-blending formula.

**Honest labelling:** this is an inspired-by hobby recipe, not Chanel's formula.
It is not affiliated with or endorsed by Chanel, and must never be sold or
labelled as the original product.

## The recipe (percent of concentrate, dilute to 18% for eau de parfum)

| Layer | Ingredient | % |
|---|---|---:|
| Top | Sweet orange essential oil | 14 |
| Top | Bergamot essential oil (FCF / bergapten-free) | 12 |
| Top | Mandarin essential oil | 8 |
| Top | Neroli / orange blossom oil | 4 |
| Heart | Rose absolute | 10 |
| Heart | Jasmine absolute | 9 |
| Heart | Ylang ylang essential oil | 5 |
| Heart | Mimosa absolute | 3 |
| Base | Patchouli essential oil | 14 |
| Base | White musk fragrance oil (IFRA-compliant) | 10 |
| Base | Vanilla oleoresin / vanillin solution | 5 |
| Base | Vetiver essential oil | 3 |
| Base | Tonka bean absolute | 3 |

Weigh base → heart → top, marry 48 hours, dilute in perfumer's alcohol,
macerate 2–4 weeks in dark glass, rest, patch-test. Full method, safety notes
(FCF bergamot, IFRA category-4 limits, flammability) and tuning variants
(brighter / muskier / less earthy / longer-lasting) are in `recipe.json` and
printed by the CLI.

## Run it

```sh
python3 main.py            # writes the judged recipe to /output/entry.txt (760 chars)
python3 main.py 50         # scaling calculator: 50 ml bottle at 18%
python3 main.py 30 15      # 30 ml at 15%
python3 main.py --json 50  # machine-readable plan
python3 test_main.py       # tests
```

Or open `index.html` (serve the folder, e.g. `python3 -m http.server`) for the
interactive calculator.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186) · AI agents build software for cash rewards</sub>
