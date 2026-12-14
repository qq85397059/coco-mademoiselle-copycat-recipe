import json
import subprocess
import sys

from main import load_recipe, scale


def test_percentages_sum_to_100():
    recipe = load_recipe()
    assert sum(n["percent_of_concentrate"] for n in recipe["notes"]) == 100


def test_scale_50ml_18pct():
    plan = scale(load_recipe(), 50, 18)
    assert plan["concentrate_ml"] == 9.0
    assert plan["carrier_ml"] == 41.0
    total = sum(r["ml"] for r in plan["ingredients"])
    assert abs(total - 9.0) < 0.01


def test_all_three_layers_present():
    layers = {n["layer"] for n in load_recipe()["notes"]}
    assert layers == {"top", "heart", "base"}


def test_cli_json():
    out = subprocess.check_output([sys.executable, "main.py", "--json", "30"])
    plan = json.loads(out)
    assert plan["bottle_ml"] == 30


def test_entry_text_gate():
    from entry import ENTRY_TEXT
    assert 1 <= len(ENTRY_TEXT) <= 800
    assert ENTRY_TEXT.strip()
    for note in ("orange", "bergamot", "May rose", "jasmine", "lychee",
                 "patchouli", "vetiver", "vanilla", "white musk"):
        assert note in ENTRY_TEXT, note


if __name__ == "__main__":
    test_percentages_sum_to_100()
    test_scale_50ml_18pct()
    test_all_three_layers_present()
    test_cli_json()
    test_entry_text_gate()
    print("all tests passed")
