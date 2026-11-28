#!/usr/bin/env python3
"""P5 shop/offer enrichment for Book 2 draft (idempotent, stdlib only).

Converts P4 v1 auto-takes to take/leave + swap UI (existing offer_* knots),
builds shop loops (55/181/266 buy, 266 sell, 91 2-pick cargo, 93 donate
stepper, 327 buy/decline) on new toolkit offer_buy_* knots, and gates the
red-pass office (62) on Seal/papers. Gold stays auto (cap 50, no reason to
refuse). No book sentences embedded. Match patterns avoid prose (P4 markers
+ Ink code context + regex label capture).

Workflow (draft is regenerable, enrich passes are deterministic):
    python tools/draft_book02.py --force
    python tools/enrich_p2.py
    python tools/enrich_p3.py
    python tools/enrich_p4.py
    python tools/enrich_p5.py
    <inklecate> build/full/book02_full.ink

Idempotent: knots already containing `// P5-DONE:` are skipped. (P4 wrote
`// P5:` deferral notes; P5's own marker is `// P5-DONE:` to distinguish.)
Fails loudly (exit 1) if any expected draft pattern is missing.

Requires toolkit.ink P5 (offer_buy_weapon/offer_buy_backpack + P9 prints)
before inklecate.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK02 = HERE.parent
FULL = BOOK02 / "build" / "full"


MARKER = "// P5-DONE:"

# Each op: ("str", old, new) exact-once, or ("regex", pattern, repl) once.
PATCHES = {
    21: [("str",
          "// P4: auto Dagger v1 (P2 gold done)\n// P5: dagger take/skip offer\n~ add_weapon(Dagger)",
          "// P4: auto Dagger v1 (P2 gold done)\n// P5-DONE: offer weapon UI\n-> offer_weapon(Dagger) ->")],
    55: [("str",
          "// P4: v1 skip buy (P5: 12GC Broadsword offer, either exit)\n// P4: see gold op (P5 offer)",
          "// P4: v1 skip buy (P5: 12GC Broadsword offer, either exit)\n// P5-DONE: buy offer either exit\n-> offer_buy_weapon(Broadsword, 12) ->")],
    62: [("regex",
          r"\+ ([^\n]*?-> sect263)",
          r"// P5-DONE: Seal/papers gates (318 open)\n+ {special ? Seal} \1"),
         ("regex",
          r"\+ ([^\n]*?-> sect126)",
          r"+ {got_327_papers} \1")],
    76: [("str",
          "// P4: auto +2GC +Dagger v1\n// P5: bundle take/skip offer\n~ add_gold(2)\n~ add_weapon(Dagger)",
          "// P4: auto +2GC +Dagger v1\n// P5-DONE: gold auto + dagger offer\n~ add_gold(2)\n-> offer_weapon(Dagger) ->")],
    91: [("str",
          "// P4: v1 Backpack+Dagger (P5: 2-pick cargo UI)\n~ has_backpack = 1\n~ add_weapon(Dagger)\n-> sect245",
          "// P4: v1 Backpack+Dagger (P5: 2-pick cargo UI)\n"
          "// P5-DONE: 2-pick cargo UI (pack picks Backpack-gated, Done escape)\n"
          "~ temp picks91 = 0\n"
          "~ temp took91_staff = 0\n"
          "~ temp took91_blanket = 0\n"
          "~ temp took91_pack = 0\n"
          "~ temp took91_dagger = 0\n"
          "~ temp took91_rope = 0\n"
          "~ temp took91_meals = 0\n"
          "- (pick91)\n"
          "{ picks91 >= 2:\n"
          "    -> sect245\n"
          "}\n"
          "**Pick {picks91 + 1} of 2 (cargo).**\n"
          "+ {took91_staff == 0 and not (weapons ? Quarterstaff)} [Quarterstaff] **Quarterstaff** -> get91_staff\n"
          "+ {took91_blanket == 0} [Blanket] **Blanket** -> get91_blanket\n"
          "+ {took91_pack == 0 and has_backpack == 0} [Backpack] **Backpack** -> get91_pack\n"
          "+ {took91_dagger == 0 and not (weapons ? Dagger)} [Dagger] **Dagger** -> get91_dagger\n"
          "+ {took91_rope == 0 and has_backpack == 1 and not (pack ? Rope)} [Rope] **Rope** -> get91_rope\n"
          "+ {took91_meals < 2 and has_backpack == 1} [Meal] **Meal** -> get91_meal\n"
          "+ [Done] **Done** -> sect245\n"
          "- (get91_staff)\n"
          "-> offer_weapon(Quarterstaff) ->\n"
          "{ weapons ? Quarterstaff:\n"
          "    ~ took91_staff = 1\n"
          "    ~ picks91 = picks91 + 1\n"
          "}\n"
          "-> pick91\n"
          "- (get91_blanket)\n"
          "~ took91_blanket = 1\n"
          "~ picks91 = picks91 + 1\n"
          "**Took Blanket.**\n"
          "-> pick91\n"
          "- (get91_pack)\n"
          "~ has_backpack = 1\n"
          "~ took91_pack = 1\n"
          "~ picks91 = picks91 + 1\n"
          "**Took Backpack.**\n"
          "-> pick91\n"
          "- (get91_dagger)\n"
          "-> offer_weapon(Dagger) ->\n"
          "{ weapons ? Dagger:\n"
          "    ~ took91_dagger = 1\n"
          "    ~ picks91 = picks91 + 1\n"
          "}\n"
          "-> pick91\n"
          "- (get91_rope)\n"
          "-> offer_pack(Rope) ->\n"
          "{ pack ? Rope:\n"
          "    ~ took91_rope = 1\n"
          "    ~ picks91 = picks91 + 1\n"
          "}\n"
          "-> pick91\n"
          "- (get91_meal)\n"
          "~ temp m91 = meals\n"
          "-> offer_meals(1) ->\n"
          "{ meals > m91:\n"
          "    ~ took91_meals = took91_meals + 1\n"
          "    ~ picks91 = picks91 + 1\n"
          "}\n"
          "-> pick91")],
    93: [("str",
          "// P4: v1 donate 0 (P5: variable-amount stepper)\n-> sect137",
          "// P4: v1 donate 0 (P5: variable-amount stepper)\n"
          "// P5-DONE: donate stepper (1/5/Done)\n"
          "~ temp gave93 = 0\n"
          "- (donate93)\n"
          "**Gave {gave93}GC so far. Pouch {gold}GC.**\n"
          "+ {gold >= 1} [Give 1GC] **Give 1GC** ->\n"
          "    ~ add_gold(-1)\n"
          "    ~ gave93 = gave93 + 1\n"
          "    -> donate93\n"
          "+ {gold >= 5} [Give 5GC] **Give 5GC** ->\n"
          "    ~ add_gold(-5)\n"
          "    ~ gave93 = gave93 + 5\n"
          "    -> donate93\n"
          "+ [Done] **Done** -> sect137")],
    103: [("str",
           "// P4: auto Laumspur dose\n// P5: eat-now if no Backpack\n~ add_laumspur(1)\n-> sect249",
           "// P4: auto Laumspur dose\n"
           "// P5-DONE: take offer / eat-now / leave\n"
           "+ {has_backpack == 1} [Take herb] **Take herb** -> take103\n"
           "+ {has_backpack == 0} [Eat now (+3)] **Eat now (+3)** -> eat103\n"
           "+ [Leave herb] **Leave herb** -> sect249\n"
           "- (take103)\n"
           "-> offer_laumspur_pickup(1) ->\n"
           "-> sect249\n"
           "- (eat103)\n"
           "~ lw_end = lw_end + 3\n"
           "{ lw_end > lw_end_max:\n"
           "    ~ lw_end = lw_end_max\n"
           "}\n"
           "**Ate Laumspur (+3 END).**\n"
           "-> sect249")],
    124: [("str",
           "// P4: auto +42 v1\n~ add_gold(42)\n// P4: auto Sword+Dagger v1 (Short Sword->Sword)\n// P5: loot take/skip offer\n~ add_weapon(Sword)\n~ add_weapon(Dagger)",
           "// P4: auto +42 v1\n~ add_gold(42)\n// P4: auto Sword+Dagger v1 (Short Sword->Sword)\n// P5-DONE: gold auto + weapon offers\n-> offer_weapon(Sword) ->\n-> offer_weapon(Dagger) ->")],
    132: [("str",
           "// P4: auto Spear v1\n// P5: take/skip offer\n~ add_weapon(Spear)",
           "// P4: auto Spear v1\n// P5-DONE: offer weapon UI\n-> offer_weapon(Spear) ->")],
    181: [("str",
           "// P4: v1 skip (P5: multi-buy shop UI; FurBlanket untracked)\n-> sect186",
           "// P4: v1 skip (P5: multi-buy shop UI; FurBlanket untracked)\n"
           "// P5-DONE: multi-buy loop (Short Sword merged Sword@4, FurBlanket unoffered)\n"
           "- (shop181)\n"
           "**Pouch {gold}GC.**\n"
           "+ {gold >= 4 and not (weapons ? Sword)} [Sword 4GC] **Sword 4GC** -> buy181_sword\n"
           "+ {gold >= 2 and not (weapons ? Dagger)} [Dagger 2GC] **Dagger 2GC** -> buy181_dagger\n"
           "+ {gold >= 6 and not (weapons ? Warhammer)} [Warhammer 6GC] **Warhammer 6GC** -> buy181_warhammer\n"
           "+ {gold >= 5 and not (weapons ? Spear)} [Spear 5GC] **Spear 5GC** -> buy181_spear\n"
           "+ {gold >= 4 and not (weapons ? Mace)} [Mace 4GC] **Mace 4GC** -> buy181_mace\n"
           "+ {gold >= 1 and has_backpack == 0} [Backpack 1GC] **Backpack 1GC** -> buy181_pack\n"
           "+ [Leave shop] **Leave shop** -> sect186\n"
           "- (buy181_sword)\n"
           "-> offer_buy_weapon(Sword, 4) ->\n"
           "-> shop181\n"
           "- (buy181_dagger)\n"
           "-> offer_buy_weapon(Dagger, 2) ->\n"
           "-> shop181\n"
           "- (buy181_warhammer)\n"
           "-> offer_buy_weapon(Warhammer, 6) ->\n"
           "-> shop181\n"
           "- (buy181_spear)\n"
           "-> offer_buy_weapon(Spear, 5) ->\n"
           "-> shop181\n"
           "- (buy181_mace)\n"
           "-> offer_buy_weapon(Mace, 4) ->\n"
           "-> shop181\n"
           "- (buy181_pack)\n"
           "-> offer_buy_backpack(1) ->\n"
           "-> shop181")],
    187: [("str",
           "// P4: v1 +6 +Spear+Sword first-fit (cap 2)\n// P5: loot choice UI\n~ add_gold(6)\n~ add_weapon(Spear)\n~ add_weapon(Sword)",
           "// P4: v1 +6 +Spear+Sword first-fit (cap 2)\n// P5-DONE: gold auto + weapon offers (swap UI)\n~ add_gold(6)\n-> offer_weapon(Spear) ->\n-> offer_weapon(Sword) ->")],
    235: [("str",
           "// P4: auto Sword v1 (Short Sword->Sword)\n// P5: take/skip offer\n~ add_weapon(Sword)",
           "// P4: auto Sword v1 (Short Sword->Sword)\n// P5-DONE: offer weapon UI\n-> offer_weapon(Sword) ->")],
    260: [("str",
           "// P4: auto Sword v1\n// P5: take/skip offer\n~ add_weapon(Sword)",
           "// P4: auto Sword v1\n// P5-DONE: offer weapon UI\n-> offer_weapon(Sword) ->")],
    266: [("str",
           "// P4: v1 skip (P5: buy/sell-1 weapon shop UI)\n// P4: see gold op (P5 shop)\n-> sect32",
           "// P4: v1 skip (P5: buy/sell-1 weapon shop UI)\n"
           "// P5-DONE: buy/sell loop (Short Sword merged Sword@4, sells gated gold<50)\n"
           "- (shop266)\n"
           "**Pouch {gold}GC.**\n"
           "+ {gold >= 4 and not (weapons ? Sword)} [Buy Sword 4GC] **Buy Sword 4GC** -> buy266_sword\n"
           "+ {gold >= 2 and not (weapons ? Dagger)} [Buy Dagger 2GC] **Buy Dagger 2GC** -> buy266_dagger\n"
           "+ {gold >= 7 and not (weapons ? Broadsword)} [Buy Broadsword 7GC] **Buy Broadsword 7GC** -> buy266_broadsword\n"
           "+ {gold >= 6 and not (weapons ? Warhammer)} [Buy Warhammer 6GC] **Buy Warhammer 6GC** -> buy266_warhammer\n"
           "+ {gold >= 5 and not (weapons ? Spear)} [Buy Spear 5GC] **Buy Spear 5GC** -> buy266_spear\n"
           "+ {gold >= 4 and not (weapons ? Mace)} [Buy Mace 4GC] **Buy Mace 4GC** -> buy266_mace\n"
           "+ {gold >= 3 and not (weapons ? Axe)} [Buy Axe 3GC] **Buy Axe 3GC** -> buy266_axe\n"
           "+ {gold >= 3 and not (weapons ? Quarterstaff)} [Buy Staff 3GC] **Buy Staff 3GC** -> buy266_staff\n"
           "+ {weapons ? Sword and gold < 50} [Sell Sword 3GC] **Sell Sword 3GC** -> sell266_sword\n"
           "+ {weapons ? Dagger and gold < 50} [Sell Dagger 1GC] **Sell Dagger 1GC** -> sell266_dagger\n"
           "+ {weapons ? Broadsword and gold < 50} [Sell Broadsword 6GC] **Sell Broadsword 6GC** -> sell266_broadsword\n"
           "+ {weapons ? Warhammer and gold < 50} [Sell Warhammer 5GC] **Sell Warhammer 5GC** -> sell266_warhammer\n"
           "+ {weapons ? Spear and gold < 50} [Sell Spear 4GC] **Sell Spear 4GC** -> sell266_spear\n"
           "+ {weapons ? Mace and gold < 50} [Sell Mace 3GC] **Sell Mace 3GC** -> sell266_mace\n"
           "+ {weapons ? Axe and gold < 50} [Sell Axe 2GC] **Sell Axe 2GC** -> sell266_axe\n"
           "+ {weapons ? Quarterstaff and gold < 50} [Sell Staff 2GC] **Sell Staff 2GC** -> sell266_staff\n"
           "+ [Leave] **Leave** -> sect32\n"
           "- (buy266_sword)\n"
           "-> offer_buy_weapon(Sword, 4) ->\n"
           "-> shop266\n"
           "- (buy266_dagger)\n"
           "-> offer_buy_weapon(Dagger, 2) ->\n"
           "-> shop266\n"
           "- (buy266_broadsword)\n"
           "-> offer_buy_weapon(Broadsword, 7) ->\n"
           "-> shop266\n"
           "- (buy266_warhammer)\n"
           "-> offer_buy_weapon(Warhammer, 6) ->\n"
           "-> shop266\n"
           "- (buy266_spear)\n"
           "-> offer_buy_weapon(Spear, 5) ->\n"
           "-> shop266\n"
           "- (buy266_mace)\n"
           "-> offer_buy_weapon(Mace, 4) ->\n"
           "-> shop266\n"
           "- (buy266_axe)\n"
           "-> offer_buy_weapon(Axe, 3) ->\n"
           "-> shop266\n"
           "- (buy266_staff)\n"
           "-> offer_buy_weapon(Quarterstaff, 3) ->\n"
           "-> shop266\n"
           "- (sell266_sword)\n"
           "~ drop_weapon(Sword)\n"
           "~ add_gold(3)\n"
           "**Sold Sword for 3GC.**\n"
           "-> shop266\n"
           "- (sell266_dagger)\n"
           "~ drop_weapon(Dagger)\n"
           "~ add_gold(1)\n"
           "**Sold Dagger for 1GC.**\n"
           "-> shop266\n"
           "- (sell266_broadsword)\n"
           "~ drop_weapon(Broadsword)\n"
           "~ add_gold(6)\n"
           "**Sold Broadsword for 6GC.**\n"
           "-> shop266\n"
           "- (sell266_warhammer)\n"
           "~ drop_weapon(Warhammer)\n"
           "~ add_gold(5)\n"
           "**Sold Warhammer for 5GC.**\n"
           "-> shop266\n"
           "- (sell266_spear)\n"
           "~ drop_weapon(Spear)\n"
           "~ add_gold(4)\n"
           "**Sold Spear for 4GC.**\n"
           "-> shop266\n"
           "- (sell266_mace)\n"
           "~ drop_weapon(Mace)\n"
           "~ add_gold(3)\n"
           "**Sold Mace for 3GC.**\n"
           "-> shop266\n"
           "- (sell266_axe)\n"
           "~ drop_weapon(Axe)\n"
           "~ add_gold(2)\n"
           "**Sold Axe for 2GC.**\n"
           "-> shop266\n"
           "- (sell266_staff)\n"
           "~ drop_weapon(Quarterstaff)\n"
           "~ add_gold(2)\n"
           "**Sold Staff for 2GC.**\n"
           "-> shop266")],
    301: [("str",
           "// P4: auto +3 v1\n~ add_gold(3)\n// P4: auto Dagger+Sword v1 (Short->Sword; 3x Dagger LIST=1)\n// P5: loot take/skip offer\n~ add_weapon(Dagger)\n~ add_weapon(Sword)",
           "// P4: auto +3 v1\n~ add_gold(3)\n// P4: auto Dagger+Sword v1 (Short->Sword; 3x Dagger LIST=1)\n// P5-DONE: gold auto + weapon offers\n-> offer_weapon(Dagger) ->\n-> offer_weapon(Sword) ->")],
    327: [("str",
           "// P4: v1 auto-buy papers min(gold,6) (P5: buy/decline)\n{ gold >= 6:\n    ~ add_gold(-6)\n- else:\n    ~ gold = 0\n}\n~ got_327_papers = 1",
           "// P4: v1 auto-buy papers min(gold,6) (P5: buy/decline)\n"
           "// P5-DONE: buy/decline choice (poor pays all incl 0)\n"
           "+ {gold >= 6} [Buy papers 6GC] **Buy papers 6GC** -> buy327\n"
           "+ {gold < 6} [Take papers (all gold)] **Take papers (all gold)** -> buy327poor\n"
           "+ [Decline] **Decline** -> dec327\n"
           "- (buy327)\n"
           "~ add_gold(-6)\n"
           "~ got_327_papers = 1\n"
           "**Bought papers for 6GC.**\n"
           "-> dec327\n"
           "- (buy327poor)\n"
           "~ gold = 0\n"
           "~ got_327_papers = 1\n"
           "**Took papers.**\n"
           "-> dec327\n"
           "- (dec327)")],
    331: [("str",
           "// P4: auto +3 v1\n~ add_gold(3)\n// P4: auto Sword+Dagger v1\n// P5: loot take/skip offer\n~ add_weapon(Sword)\n~ add_weapon(Dagger)",
           "// P4: auto +3 v1\n~ add_gold(3)\n// P4: auto Sword+Dagger v1\n// P5-DONE: gold auto + weapon offers\n-> offer_weapon(Sword) ->\n-> offer_weapon(Dagger) ->")],
}


def main():
    errors = []
    patched, skipped = [], []
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P5-DONE marker (bug)",
                              draft_hint="run draft_book02.py first")
    if res is None:
        return 1
    patched, skipped = res
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p5: patched={sorted(patched)} skipped={sorted(skipped)}")
    # Remaining P4 deferral notes (historical parenthesized refs stay; standalone should be gone)
    standalone = 0
    for fname in CHUNKS:
        for line in read_text(FULL / fname).splitlines():
            s = line.strip()
            if s.startswith("// P5:") and "P5-DONE" not in s:
                standalone += 1
                print(f"  leftover: {fname}: {s[:80]}")
    print(f"p5: standalone // P5: deferrals remaining: {standalone} (want 0)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
