#!/usr/bin/env python3
"""P6 final-review enrichment for Book 2 draft (idempotent, stdlib only).

Closes mechanics gaps on top of draft+p2..p5: loot offers (15/302),
shop loop (283), gates (52/69/95/160/299/307), surprise-rounds (60),
non-lethal contest (276), offer upgrades (40/262/274), Seal leniency
note (284), plus generic laumspur-after-meal (7) and healing-post
win-only (31, Healing+Laumspur). No book sentences embedded. Match
patterns avoid prose (code context + regex label capture).

Workflow:
    python tools/draft_book02.py --force
    python tools/enrich_p2.py
    python tools/enrich_p3.py
    python tools/enrich_p4.py
    python tools/enrich_p5.py
    python tools/p6_toolkit_patch.py
    python tools/enrich_p6.py
    <inklecate> build/full/book02_full.ink

Idempotent: knots already containing `// P6:` skip explicit ops;
generic passes skip knots containing respective offers.
Fails loudly (exit 1) if any expected pattern is missing.

Requires toolkit.ink P6 (combat_surprise/offer_laumspur_potion/
pickup offers) before inklecate.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import load_knot_tables, save_knot_table, read_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import COMBAT_VERBS_B2, STYLE_SHORT, explicit_table_pass, report_missing, sweep_healing_posts, sweep_meal_offers, todo_counts

HERE = Path(__file__).resolve().parent
BOOK02 = HERE.parent
FULL = BOOK02 / "build" / "full"
TOOLKIT = BOOK02.parent / "engine" / "toolkit.ink"  # Wave 3: shared engine
RULES = BOOK02 / "rules.ink"  # Wave 3: per-book rules (verifications span both)


MARKER = "// P6:"

PATCHES = {
    15: [("str",
          "-> sect244\n",
          "// P6: loot offers (gold+pack auto, weapons/meals/potion via offers)\n"
          "~ add_gold(12)\n"
          "{ has_backpack == 0:\n"
          "    ~ has_backpack = 1\n"
          "    **Took Backpack.**\n"
          "}\n"
          "-> offer_weapon(Broadsword) ->\n"
          "-> offer_weapon(Mace) ->\n"
          "-> offer_weapon(Quarterstaff) ->\n"
          "-> offer_meals(3) ->\n"
          "-> offer_healing_potion_pickup(1) ->\n"
          "-> sect244\n")],
    302: [("str",
           "-> sect244\n",
           "// P6: loot offers (gold+pack auto, weapons/meals/potion via offers)\n"
           "~ add_gold(12)\n"
           "{ has_backpack == 0:\n"
           "    ~ has_backpack = 1\n"
           "    **Took Backpack.**\n"
           "}\n"
           "-> offer_weapon(Mace) ->\n"
           "-> offer_weapon(Broadsword) ->\n"
           "-> offer_weapon(Quarterstaff) ->\n"
           "-> offer_meals(3) ->\n"
           "-> offer_healing_potion_pickup(1) ->\n"
           "-> sect244\n")],
    283: [("str",
           "-> sect245\n",
           "// P6: shop loop (4 weapons + meals 2GC + backpack 1GC; Rings/Blankets flavor-skip)\n"
           "- (shop283)\n"
           "**Pouch {gold}GC.**\n"
           "+ {gold >= 4 and not (weapons ? Sword)} [Sword 4GC] **Sword 4GC** -> buy283_sword\n"
           "+ {gold >= 2 and not (weapons ? Dagger)} [Dagger 2GC] **Dagger 2GC** -> buy283_dagger\n"
           "+ {gold >= 6 and not (weapons ? Broadsword)} [Broadsword 6GC] **Broadsword 6GC** -> buy283_broadsword\n"
           "+ {gold >= 5 and not (weapons ? Spear)} [Spear 5GC] **Spear 5GC** -> buy283_spear\n"
           "+ {gold >= 2 and has_backpack == 1 and pack_used() < 8} [Meal 2GC] **Meal 2GC** -> buy283_meal\n"
           "+ {gold >= 1 and has_backpack == 0} [Backpack 1GC] **Backpack 1GC** -> buy283_pack\n"
           "+ [Leave shop] **Leave shop** -> sect245\n"
           "- (buy283_sword)\n"
           "-> offer_buy_weapon(Sword, 4) ->\n"
           "-> shop283\n"
           "- (buy283_dagger)\n"
           "-> offer_buy_weapon(Dagger, 2) ->\n"
           "-> shop283\n"
           "- (buy283_broadsword)\n"
           "-> offer_buy_weapon(Broadsword, 6) ->\n"
           "-> shop283\n"
           "- (buy283_spear)\n"
           "-> offer_buy_weapon(Spear, 5) ->\n"
           "-> shop283\n"
           "- (buy283_meal)\n"
           "~ add_gold(-2)\n"
           "~ add_meals_partial(1)\n"
           "**Bought Meal for 2GC.**\n"
           "-> shop283\n"
           "- (buy283_pack)\n"
           "-> offer_buy_backpack(1) ->\n"
           "-> shop283\n")],
    52: [("regex",
          r"\+ [^\n]*?-> sect338\n\+ [^\n]*?-> sect234",
          "// P6: gated on MagicSpear have->338 else->234, no free choice\n"
          "{ special ? MagicSpear:\n"
          "    -> sect338\n"
          "- else:\n"
          "    -> sect234\n"
          "}")],
    69: [("str",
          "~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect311\n",
          "// P6: lose2 iff !Mindshield (shield blocks)\n"
          "{ not has_disc(Mindshield):\n"
          "    ~ lw_end = lw_end - 2\n"
          "    ~ check_death()\n"
          "    {lw_dead:\n"
          "        -> game_over\n"
          "    }\n"
          "}\n"
          "-> sect311\n")],
    160: [("regex",
           r"\+ ([^\n]*?-> sect255)",
           r"// P6: gate Weaponskill+weapon on ->255" "\n"
           r"+ {has_disc(Weaponskill) and LIST_COUNT(weapons) > 0} \1")],
    299: [("regex",
           r"\+ ([^\n]*?)-> sect118\n(\+ [^\n]*?-> sect102)",
           r"// P6: spear give-or-none + keep gate (erase on give)"
           r"\n+ {not (special ? MagicSpear)} \1-> sect118"
           r"\n+ {special ? MagicSpear} [Give Magic Spear] **Give Magic Spear** -> give299"
           r"\n\2"
           r"\n- (give299)"
           r"\n~ special -= MagicSpear"
           r"\n**Gave Magic Spear.**"
           r"\n-> sect118"),
          ("regex",
           r"\+ ([^\n]*?-> sect102)",
           r"+ {special ? MagicSpear} \1")],
    307: [("regex",
           r"\+ ([^\n]*?-> sect140)",
           r"// P6: Seal gate on ->140 (bribe/fight open)" "\n"
           r"+ {special ? Seal} \1")],
    60: [("str",
          '-> combat("Halvorc", 8, 11, 0, 0, 0) ->',
          "// P6: free-2 surprise via combat_surprise\n"
          '-> combat_surprise("Halvorc", 8, 11, 0, 0, 0, 2) ->')],
    276: [("str",
           "// P4: FP gold (+5 executes in 305)\n"
           '-> combat("Sailor", 18, 25, 0, 0, 0) ->\n'
           "~ end_section_healing(1)\n"
           "~ check_death()\n"
           "{lw_dead:\n"
           "    -> game_over\n"
           "}\n"
           "{\n"
           '- combat_result == "dead":\n'
           "    -> game_over\n"
           "}\n"
           "+ {has_disc(Mindblast)} [The Kai Discipline of Mindblast.] **The Kai Discipline of Mindblast.** -> sect14\n"
           "+ [Lose.] **Lose.** -> sect192\n"
           "+ [Win the contest.] **Win the contest.** -> sect305\n",
           "// P6: non-lethal contest + END restore + Mindblast pre-gate (win->305/lose->192)\n"
           "{has_disc(Mindblast):\n"
           "    -> sect14\n"
           "}\n"
           "~ temp save276 = lw_end\n"
           '-> combat("Sailor", 18, 25, 0, 0, 0) ->\n'
           "~ lw_end = save276\n"
           "~ lw_dead = 0\n"
           '{combat_result == "win":\n'
           "    -> sect305\n"
           "- else:\n"
           "    -> sect192\n"
           "}\n")],
    95: [("regex",
          r"\+ \{has_disc\(Healing\)\} ([^\n]*?-> sect239)",
          r"// P6: gate Healing OR potion OR laumspur (attack always open)" "\n"
          r"+ {has_disc(Healing) or healing_potion > 0 or laumspur_potion > 0 or laumspur > 0} \1")],
    262: [("str",
           "// P4: auto loot v1 (Meal/Potion fail-safe if no pack)\n"
           "~ add_gold(6)\n"
           "~ add_weapon(Sword)\n"
           "~ add_weapon(Mace)\n"
           "~ add_weapon(Quarterstaff)\n"
           "~ add_meals_partial(1)\n"
           "~ add_pack(OrangePotion)",
           "// P4: auto loot v1 (Meal/Potion fail-safe if no pack)\n"
           "// P6: gold auto + weapon/meal/potion offers (swap UI)\n"
           "~ add_gold(6)\n"
           "-> offer_weapon(Sword) ->\n"
           "-> offer_weapon(Mace) ->\n"
           "-> offer_weapon(Quarterstaff) ->\n"
           "-> offer_meals(1) ->\n"
           "-> offer_pack(OrangePotion) ->")],
    274: [("str",
           "// P4: auto +6\n~ add_gold(6)\n// P4: auto Sword+Mace\n~ add_weapon(Sword)\n~ add_weapon(Mace)",
           "// P4: auto +6\n~ add_gold(6)\n// P4: auto Sword+Mace\n"
           "// P6: gold auto + weapon offers (swap UI)\n"
           "-> offer_weapon(Sword) ->\n"
           "-> offer_weapon(Mace) ->")],
    40: [("str",
          "// P4: full restore + LaumspurPotion(+5)\n~ lw_end = lw_end_max\n~ add_laumspur_potion(1)",
          "// P4: full restore + LaumspurPotion(+5)\n"
          "// P6: restore + potion pickup offer (swap UI)\n"
          "~ lw_end = lw_end_max\n"
          "-> offer_laumspur_potion_pickup(1) ->")],
    284: [("str",
           "// P4: FP item (transient take explicit no-op; Seal shown)\n-> sect9",
           "// P4: FP item (transient take explicit no-op; Seal shown)\n"
           "// P6: Seal-assumed leniency (no-Seal path exists, single divert, no gate)\n"
           "-> sect9")],
}


def main():
    errors = []
    patched, skipped = [], []
    for fname in CHUNKS:
        p = FULL / fname
        if not p.exists():
            print(f"ERROR: missing {p} (run draft_book02.py first)", file=sys.stderr)
            return 1
    data = load_knot_tables(FULL, CHUNKS)
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    patched, skipped = explicit_table_pass(
        data, CHUNKS, PATCHES, MARKER, errors, style=STYLE_SHORT,
        no_marker_msg="sect{sid}: patched but no P6 marker",
        save=lambda fname, head, spans, knots: save_knot_table(FULL, fname, head, spans, knots))
    # Phase B: verifications (requires P6 toolkit)
    tk = (read_text(TOOLKIT) if TOOLKIT.exists() else "") + chr(10) + (read_text(RULES) if RULES.exists() else "")
    for need in ["combat_surprise(", "offer_laumspur_potion",
                 "offer_healing_potion_pickup", "offer_laumspur_potion_pickup"]:
        if need not in tk:
            errors.append(f"toolkit missing {need}; run p6_toolkit_patch.py first")
    # 60 must use combat_surprise
    for fname in CHUNKS:
        _, _, knots = data[fname]
        if 60 in knots and 'combat_surprise("Halvorc"' not in knots[60]:
            # only error if 60 was patched/skipped (i.e., expected)
            if 60 in patched or 60 in skipped:
                errors.append("sect60 combat_surprise call missing")
    # 276 must have save/restore + pre-gate, no game_over
    for fname in CHUNKS:
        _, _, knots = data[fname]
        if 276 in knots and (276 in patched or 276 in skipped):
            k = knots[276]
            if "save276" not in k or "-> sect14" not in k:
                errors.append("sect276 save/pre-gate missing")
            if "-> game_over" in k:
                errors.append("sect276 still has game_over (non-lethal must not)")
            if "~ end_section_healing(1)" in k:
                errors.append("sect276 still has healing(1) (restore handles)")
    # Phase C: generic laumspur-after-meal (shared sweep).
    gen_meal = []
    for fname in CHUNKS:
        head, spans, knots = data[fname]
        did = sweep_meal_offers(knots, spans)
        gen_meal.extend(did)
        if did:
            save_knot_table(FULL, fname, head, spans, knots)
            data[fname] = (head, spans, knots)
    # Phase D: generic healing-post win-only (shared sweep).
    gen_heal = []
    for fname in CHUNKS:
        head, spans, knots = data[fname]
        did = sweep_healing_posts(knots, spans, verbs=COMBAT_VERBS_B2,
                                  errors=errors)
        gen_heal.extend(did)
        if did:
            save_knot_table(FULL, fname, head, spans, knots)
            data[fname] = (head, spans, knots)
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p6: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p6: generic meal-after knots={sorted(gen_meal)}")
    print(f"p6: generic healing-post knots={sorted(gen_heal)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p6: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
