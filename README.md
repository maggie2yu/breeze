# breeze

Weekly grocery picks — the Tuesday-night routine as runnable code.

## What it does

`weekly_grocery.py` reads `grocery-list.md` and randomly picks 3 items from
Veggie 1, 2 from Veggie 2, and 1 from Fruits, then prints one line:

    本周买菜：冬瓜、蘑菇、玉米、芹菜、油菜、韩国梨。

## Usage

    python3 weekly_grocery.py
    python3 weekly_grocery.py --exclude 菠菜,黄瓜,莴苣,韭菜,丝瓜,柿子   # skip last week's picks
    python3 weekly_grocery.py --seed 42                                # reproducible draw

An item never appears twice in one pick, even though 菠菜 is listed under
both veggie groups.
