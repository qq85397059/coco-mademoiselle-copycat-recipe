#!/usr/bin/env python3
"""Scale the Mademoiselle-inspired DIY perfume recipe to any batch size.

Usage:
    python3 main.py                # default 50 ml bottle at 18%
    python3 main.py 30             # 30 ml bottle
    python3 main.py 100 20         # 100 ml at 20% concentrate
    python3 main.py --json 50      # machine-readable output

Original inspired-by home recipe; not the manufacturer's formula and
not affiliated with Chanel. See README.md for safety notes.
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def load_recipe():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as f:
        return json.load(f)


def scale(recipe, bottle_ml, concentration_percent=None):
    conc = concentration_percent or recipe["concentration_percent"]
    if bottle_ml <= 0:
        raise ValueError("bottle size must be positive")
    if not (1 <= conc <= 40):
        raise ValueError("concentration must be between 1% and 40%")
    total_pct = sum(n["percent_of_concentrate"] for n in recipe["notes"])
    assert total_pct == 100, f"recipe percentages sum to {total_pct}, not 100"
    concentrate_ml = bottle_ml * conc / 100.0
    rows = []
    for n in recipe["notes"]:
        ml = concentrate_ml * n["percent_of_concentrate"] / 100.0
        rows.append({**n, "ml": round(ml, 3), "approx_drops": round(ml * 20)})
    return {
        "bottle_ml": bottle_ml,
        "concentration_percent": conc,
        "concentrate_ml": round(concentrate_ml, 3),
        "carrier_ml": round(bottle_ml - concentrate_ml, 3),
        "carrier": recipe["carrier"],
        "ingredients": rows,
    }


def write_entry():
    """Write the judged entry text to /output/entry.txt (gate: 1-800 chars)."""
    from entry import ENTRY_TEXT
    assert 1 <= len(ENTRY_TEXT) <= 800 and ENTRY_TEXT.strip()
    for target in ("/output/entry.txt", os.path.join(HERE, "output", "entry.txt")):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as f:
                f.write(ENTRY_TEXT)
            print(ENTRY_TEXT)
            return 0
        except OSError:
            continue
    raise OSError("could not write entry.txt")


def main(argv):
    if not argv:
        return write_entry()
    args = [a for a in argv if a != "--json"]
    as_json = "--json" in argv
    bottle = float(args[0]) if args else 50.0
    conc = float(args[1]) if len(args) > 1 else None
    recipe = load_recipe()
    plan = scale(recipe, bottle, conc)
    if as_json:
        print(json.dumps(plan, indent=2))
        return 0
    print(recipe["name"])
    print(recipe["disclaimer"])
    print()
    print(f"Bottle: {plan['bottle_ml']:g} ml at {plan['concentration_percent']:g}% "
          f"-> {plan['concentrate_ml']:g} ml concentrate + {plan['carrier_ml']:g} ml carrier")
    print(f"Carrier: {plan['carrier']}")
    print()
    layer = None
    for r in plan["ingredients"]:
        if r["layer"] != layer:
            layer = r["layer"]
            print(f"[{layer.upper()} NOTES]")
        print(f"  {r['ingredient']:<58} {r['percent_of_concentrate']:>4g}%  "
              f"{r['ml']:>7g} ml  (~{r['approx_drops']} drops)")
    print()
    print("Method:")
    for i, step in enumerate(recipe["method"], 1):
        print(f"  {i}. {step}")
    print()
    print("Safety:")
    for s in recipe["safety"]:
        print(f"  - {s}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
