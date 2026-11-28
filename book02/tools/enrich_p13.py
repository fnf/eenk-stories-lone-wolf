#!/usr/bin/env python3
"""P13 shop-266 stepper for Book 2 draft (idempotent, stdlib only).

Fixes inkcpp_cl exponential blowup: 18 choices in one looping gather
(shop266 flat Buy/Sell) compiles 619KB JSON -> 12MB .bin (19x). Root
cause is loopback fan-in, not tunnels or prose: minimal repro shows
8-choice loop 3KB, 12-choice 34KB, 18-choice 2.1MB (doubling per
choice past ~10). Paged Buy/Sell (7 max) still 6MB; 4-choice stepper
is 523KB (0.85x, book01/03 parity).

Rewrites sect266 shop UI only (no prose touched):
- Top: Buy / Sell / Leave (3).
- Buy stepper: Prev / Next / Buy (OR-gated current) / Back (4).
- Sell stepper: Prev / Next / Sell (OR-gated current) / Back (4).
- Buy dispatcher tunnels to offer_buy_weapon with P12 prices
  (Sword 4GC, Short->Sword 3GC, Dagger 2GC, Broadsword 7GC,
  Warhammer 6GC, Spear 5GC, Mace 4GC, Axe 3GC, Staff 3GC).
- Sell dispatcher does drop/add/print with P5 prices
  (Sword 3GC, Dagger 1GC, Broadsword 6GC, Warhammer 5GC,
  Spear 4GC, Mace 3GC, Axe 2GC, Staff 2GC), gated gold<50.
- 0 logic change: same items/prices/gates, only navigation.

No book sentences embedded. Match patterns use code context only
(knot header + P12 marker + shop labels scoped per-knot).

Workflow:
    python tools/enrich_p12.py
    python tools/enrich_p13.py
    python tools/fix_bold_cond.py
    <inklecate> build/full/book02_full.ink

Idempotent: skips knots with // P13-DONE:. Fails loudly (exit 1)
if expected pattern missing.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import load_chunks, save_chunks, get_knot_span, DEFAULT_CHUNKS as CHUNKS

HERE = Path(__file__).resolve().parent
BOOK02 = HERE.parent
FULL = BOOK02 / "build" / "full"


MARKER = "// P13-DONE:"

# Stepper UI replacement (no prose, labels/prices only).
# Note: indented **Sold lines are bare here; fix_bold_cond.py adds
# {""} prefix before inklecate (required pipeline step).
STEPPER_UI = """- (shop266)
**Pouch {gold}GC.**
+ [Buy] **Buy** -> buy266_step
+ [Sell] **Sell** -> sell266_step
+ [Leave] **Leave** -> sect32
- (buy266_step)
**Buy {buy_sel266 + 1}/9: {buy_sel266 == 0: Sword 4GC}{buy_sel266 == 1: Short Sword 3GC}{buy_sel266 == 2: Dagger 2GC}{buy_sel266 == 3: Broadsword 7GC}{buy_sel266 == 4: Warhammer 6GC}{buy_sel266 == 5: Spear 5GC}{buy_sel266 == 6: Mace 4GC}{buy_sel266 == 7: Axe 3GC}{buy_sel266 == 8: Staff 3GC}. Pouch {gold}GC. Weapons: {weapons}.**
+ [Prev] **Prev**
    ~ buy_sel266 = buy_sel266 - 1
    { buy_sel266 < 0:
        ~ buy_sel266 = 8
    }
    -> buy266_step
+ [Next] **Next**
    ~ buy_sel266 = buy_sel266 + 1
    { buy_sel266 > 8:
        ~ buy_sel266 = 0
    }
    -> buy266_step
+ {(buy_sel266 == 0 and gold >= 4 and not (weapons ? Sword)) or (buy_sel266 == 1 and gold >= 3 and not (weapons ? Sword)) or (buy_sel266 == 2 and gold >= 2 and not (weapons ? Dagger)) or (buy_sel266 == 3 and gold >= 7 and not (weapons ? Broadsword)) or (buy_sel266 == 4 and gold >= 6 and not (weapons ? Warhammer)) or (buy_sel266 == 5 and gold >= 5 and not (weapons ? Spear)) or (buy_sel266 == 6 and gold >= 4 and not (weapons ? Mace)) or (buy_sel266 == 7 and gold >= 3 and not (weapons ? Axe)) or (buy_sel266 == 8 and gold >= 3 and not (weapons ? Quarterstaff))} [Buy] **Buy** -> buy266_do
+ [Back] **Back** -> shop266
- (buy266_do)
{ buy_sel266 == 0:
    -> offer_buy_weapon(Sword, 4) ->
}
{ buy_sel266 == 1:
    -> offer_buy_weapon(Sword, 3) ->
}
{ buy_sel266 == 2:
    -> offer_buy_weapon(Dagger, 2) ->
}
{ buy_sel266 == 3:
    -> offer_buy_weapon(Broadsword, 7) ->
}
{ buy_sel266 == 4:
    -> offer_buy_weapon(Warhammer, 6) ->
}
{ buy_sel266 == 5:
    -> offer_buy_weapon(Spear, 5) ->
}
{ buy_sel266 == 6:
    -> offer_buy_weapon(Mace, 4) ->
}
{ buy_sel266 == 7:
    -> offer_buy_weapon(Axe, 3) ->
}
{ buy_sel266 == 8:
    -> offer_buy_weapon(Quarterstaff, 3) ->
}
-> buy266_step
- (sell266_step)
**Sell {sell_sel266 + 1}/8: {sell_sel266 == 0: Sword 3GC}{sell_sel266 == 1: Dagger 1GC}{sell_sel266 == 2: Broadsword 6GC}{sell_sel266 == 3: Warhammer 5GC}{sell_sel266 == 4: Spear 4GC}{sell_sel266 == 5: Mace 3GC}{sell_sel266 == 6: Axe 2GC}{sell_sel266 == 7: Staff 2GC}. Pouch {gold}GC. Weapons: {weapons}.**
+ [Prev] **Prev**
    ~ sell_sel266 = sell_sel266 - 1
    { sell_sel266 < 0:
        ~ sell_sel266 = 7
    }
    -> sell266_step
+ [Next] **Next**
    ~ sell_sel266 = sell_sel266 + 1
    { sell_sel266 > 7:
        ~ sell_sel266 = 0
    }
    -> sell266_step
+ {(sell_sel266 == 0 and weapons ? Sword and gold < 50) or (sell_sel266 == 1 and weapons ? Dagger and gold < 50) or (sell_sel266 == 2 and weapons ? Broadsword and gold < 50) or (sell_sel266 == 3 and weapons ? Warhammer and gold < 50) or (sell_sel266 == 4 and weapons ? Spear and gold < 50) or (sell_sel266 == 5 and weapons ? Mace and gold < 50) or (sell_sel266 == 6 and weapons ? Axe and gold < 50) or (sell_sel266 == 7 and weapons ? Quarterstaff and gold < 50)} [Sell] **Sell** -> sell266_do
+ [Back] **Back** -> shop266
- (sell266_do)
{ sell_sel266 == 0:
    ~ drop_weapon(Sword)
    ~ add_gold(3)
    **Sold Sword for 3GC.**
}
{ sell_sel266 == 1:
    ~ drop_weapon(Dagger)
    ~ add_gold(1)
    **Sold Dagger for 1GC.**
}
{ sell_sel266 == 2:
    ~ drop_weapon(Broadsword)
    ~ add_gold(6)
    **Sold Broadsword for 6GC.**
}
{ sell_sel266 == 3:
    ~ drop_weapon(Warhammer)
    ~ add_gold(5)
    **Sold Warhammer for 5GC.**
}
{ sell_sel266 == 4:
    ~ drop_weapon(Spear)
    ~ add_gold(4)
    **Sold Spear for 4GC.**
}
{ sell_sel266 == 5:
    ~ drop_weapon(Mace)
    ~ add_gold(3)
    **Sold Mace for 3GC.**
}
{ sell_sel266 == 6:
    ~ drop_weapon(Axe)
    ~ add_gold(2)
    **Sold Axe for 2GC.**
}
{ sell_sel266 == 7:
    ~ drop_weapon(Quarterstaff)
    ~ add_gold(2)
    **Sold Staff for 2GC.**
}
-> sell266_step
"""


def main():
    data = load_chunks(FULL, CHUNKS)
    errors = []
    patched = []

    fn, s, e = get_knot_span(data, CHUNKS, 266)
    if fn is None:
        print("ERROR: sect266 missing", file=sys.stderr)
        return 1
    knot = data[fn][s:e]
    if MARKER in knot:
        print("sect266 P13 stepper present, skip")
        return 0
    # Require P12 flat shop as input (Short Sword buy present, 18-choice loop).
    if "// P12-DONE: Short Sword 3GC buy" not in knot:
        errors.append("sect266 missing P12 marker (run enrich_p12 first)")
    if "- (shop266)" not in knot or "-> offer_buy_weapon(Sword, 3) ->" not in knot:
        errors.append("sect266 missing P12 flat-shop pattern")
    if errors:
        for er in errors:
            print(f"ERROR: {er}", file=sys.stderr)
        return 1
    # Insert temp decls after healing line (knot temps, before gathers).
    heal_line = "~ end_section_healing(0)\n"
    if heal_line not in knot:
        print("ERROR: sect266 missing healing line", file=sys.stderr)
        return 1
    if "buy_sel266" in knot or "sell_sel266" in knot:
        print("ERROR: sect266 already has stepper temps (partial P13?)", file=sys.stderr)
        return 1
    knot = knot.replace(
        heal_line,
        heal_line + "~ temp buy_sel266 = 0\n~ temp sell_sel266 = 0\n",
        1,
    )
    # Replace shop UI from "- (shop266)" to end of knot (prose preserved above).
    shop_idx = knot.find("- (shop266)")
    if shop_idx < 0:
        print("ERROR: sect266 missing shop266 gather", file=sys.stderr)
        return 1
    head = knot[:shop_idx]
    # Ensure P13 marker after P12 marker in head.
    if MARKER not in head:
        head = head.replace(
            "// P12-DONE: Short Sword 3GC buy (gives Sword; sell Sword 3GC unchanged)",
            "// P12-DONE: Short Sword 3GC buy (gives Sword; sell Sword 3GC unchanged)\n"
            + MARKER
            + " stepper Buy/Sell (inkcpp 18-choice loop blowup fix; 0 logic change)",
            1,
        )
    new_knot = head + STEPPER_UI
    data[fn] = data[fn][:s] + new_knot + data[fn][e:]
    patched.append(266)

    save_chunks(FULL, data)
    print(f"P13 done: patched={patched}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
