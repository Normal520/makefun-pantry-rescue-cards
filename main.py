#!/usr/bin/env python3
"""Midnight Pantry Rescue Recipe Cards.

Writes one structured, pantry-only recipe card to entry.txt.
No network, no dependencies: just the standard library.
"""
import os
from pathlib import Path

# Sauce ratio to remember at 2 a.m.: 3 peanut : 2 soy : 1 vinegar : 1 chili.
CARD = """MIDNIGHT PANTRY RESCUE: CHILI-CRISP PEANUT NOODLES
Serves 1 | 12 min | 1 pot + 1 bowl, no fresh shopping

INGREDIENTS (sauce 3:2:1:1)
- 100g dry spaghetti/instant noodles
- 3 Tbsp (45g) peanut butter
- 2 Tbsp (30ml) soy sauce
- 1 Tbsp (15ml) black/rice vinegar
- 1 Tbsp (15ml) chili crisp/oil + extra
- 2 tsp (10g) sugar/honey
- 60-90ml hot noodle water
- 80g canned corn/frozen peas
- Optional: egg, sesame, scallion

METHOD
1. Boil 1L salted water; cook noodles 1 min shy of packet time, corn/peas in last 60 sec.
2. In eating bowl whisk peanut butter, soy, vinegar, chili, sugar to thick paste.
3. Whisk in 60ml noodle water 20 sec until glossy; add up to 30ml more if tight.
4. Drain (keep a mug of water), tip noodles into sauce, toss 45 sec till strands shine.
5. Rest 1 min, top with chili crisp/sesame, eat hot from bowl.

PRO TIP: Too thick? Add hot starchy noodle water, never cold - it loosens sauce without diluting flavour.
"""


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(CARD, encoding="utf-8")


if __name__ == "__main__":
    main()
