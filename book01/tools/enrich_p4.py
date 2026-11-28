#!/usr/bin/env python3
"""P4 inventory enrichment for Book 1 draft (idempotent, stdlib only).

Applies hand-verified inventory mechanics on top of the auto-draft:
meal attrition, gold pickups/pay-gate, auto-take/strip/theft/exchange.
Choice UI for optional pickups deferred to P5; capacity fail is silent
miss in v1. This script contains only section numbers, stat numbers and
Ink code templates. No book sentences are embedded. Match patterns
avoid prose (TODO markers + Inkcode context + regex label capture).

Workflow (draft is regenerable, enrich passes are deterministic):
    python tools/draft_book01.py
    python tools/enrich_p2.py
    python tools/enrich_p3.py
    python tools/enrich_p4.py
    <inklecate> build/full/book01_full.ink

Idempotent: knots already containing a `// P4:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import assert_single_inbound_scan, explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK01 = HERE.parent
FULL = BOOK01 / "build" / "full"


MARKER = "// P4:"
# P7: single-inbound guard for deduct-at-entry (246 from 46, 262 from 12).



# Each op: ("str", old, new) exact-once, or ("regex", pattern, repl) once.
# New text carries a `// P4:` marker comment (mechanics note, no prose).
# Regex ops capture generated labels via group instead of embedding prose.
PATCHES = {
    9: [("str",
           "// P3: item gate pack ? VordakGem 236/292 verified",
           "// P3: item gate pack ? VordakGem 236/292 verified\n"
           "// P4: gate accepts VordakGem2 via has_vordak_gem()"),
        ("regex",
           r"\{pack \? VordakGem\}",
           r"{has_vordak_gem()}")],
    15: [("str",
           "// TODO(mech-item)",
           "// P4: auto Sword\n"
           "~ add_weapon(Sword)")],
    20: [("str",
           "// TODO(mech-item)",
           "// P4: auto Backpack+2 meals+Dagger\n"
           "~ has_backpack = 1\n"
           "~ add_meals_partial(2)\n"
           "~ add_weapon(Dagger)")],
    33: [("str",
           "// TODO(mech-gold)",
           "// P4: pickup +3 auto\n"
           "~ add_gold(3)")],
    37: [("str",
           "// TODO(mech-meal)",
           "// P4: must-eat w0 urban\n"
           "~ require_meal(0)\n"
           "~ check_death()\n"
           "{lw_dead:\n"
           "    -> game_over\n"
           "}")],
    45: [("str",
           "// TODO(mech-item)",
           "// P4: FP no state change")],
    46: [("str",
           "// TODO(mech-gold)",
           "// P4: fee-2 gate ->246 (deduct at 246)"),
          ("regex",
           r"\+ ([^\n]*?-> sect246)",
           r"+ {gold >= 2} \1")],
    62: [("str",
           "// TODO(mech-gold)",
           "// P4: pickup +28 auto\n"
           "~ add_gold(28)"),
          ("str",
           "// TODO(mech-item)",
           "// P4: auto Backpack+3 meals+Sword\n"
           "~ has_backpack = 1\n"
           "~ add_meals_partial(3)\n"
           "~ add_weapon(Sword)")],
    76: [("str",
           "// TODO(mech-item)\n~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect118",
           "~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n"
           "// P4: auto Vordak after wound\n"
           "~ add_vordak_gem()\n"
           "-> sect118")],
    83: [("str",
           "// TODO(mech-item)",
           "// P4: FP no state change (loss handled in 205)")],
    94: [("str",
           "// TODO(mech-gold)",
           "// P4: pickup +16 auto\n"
           "~ add_gold(16)")],
    98: [("str",
           "// TODO(mech-item)",
           "// P4: FP no state change")],
    113: [("str",
            "// TODO(mech-meal)\n// TODO(mech-item)",
            "// P4: laumspur 2 doses 1-slot\n"
            "~ temp _p4h = add_pack(Herbs)\n"
            "{ _p4h == 1:\n"
            "    ~ laumspur = 2\n"
            "}")],
    123: [("str",
            "// TODO(mech-item)",
            "// P4: no-op router, pickup in 304")],
    124: [("str",
            "// TODO(mech-gold)",
            "// P4: pickup +15 auto\n"
            "~ add_gold(15)"),
           ("str",
            "// TODO(mech-item)",
            "// P4: auto SilverKey\n"
            "~ add_pack(SilverKey)")],
    130: [("str",
            "// TODO(mech-meal)",
            "// P4: must-eat w1 forest\n"
            "~ require_meal(1)\n"
            "~ check_death()\n"
            "{lw_dead:\n"
            "    -> game_over\n"
            "}")],
    137: [("str",
            "// TODO(mech-item)",
            "// P4: auto Gem 20-in-1 single slot\n"
            "~ add_pack(Gem)")],
    144: [("str",
            "// TODO(mech-item)",
            "// P4: theft marker (loss below)"),
           # P7: label-agnostic regex preserving label (was hardcoded Fight).
           ("regex",
            r"~ check_death\(\)\n\{lw_dead:\n    -> game_over\n\}\n(\+ [^\n]*?-> sect63)",
            r"~ check_death()\n{lw_dead:\n    -> game_over\n}\n"
            r"// P4: theft 1-pack-else-1-weapon deterministic\n"
            r"{ LIST_COUNT(pack) > 0:\n"
            r"    ~ remove_one_pack_item()\n"
            r"- else:\n"
            r"    { LIST_COUNT(weapons) > 0:\n"
            r"        ~ remove_one_weapon()\n"
            r"    }\n"
            r"}\n"
            r"\1")],
    147: [("str",
            "// TODO(mech-meal)",
            "// P4: must-eat w1 path\n"
            "~ require_meal(1)\n"
            "~ check_death()\n"
            "{lw_dead:\n"
            "    -> game_over\n"
            "}")],
    148: [("str",
            "// TODO(mech-item)",
            "// P4: auto Warhammer\n"
            "~ add_weapon(Warhammer)")],
    161: [("str",
            "// TODO(mech-item)",
            "// P4: auto GoldenKey\n"
            "~ add_pack(GoldenKey)")],
    162: [("str",
            "// TODO(mech-gold)",
            "// P4: FP gold 0-delta no code"),
           ("str",
            "// TODO(mech-item)",
            "// P4: strip pack+meals+weapons+backpack+laumspur+healing (P8)\n"
            "~ pack = ()\n"
            "~ meals = 0\n"
            "~ weapons = ()\n"
            "~ has_backpack = 0\n"
            "~ laumspur = 0\n"
            "~ healing_potion = 0\n"
            "~ potion_active = 0")],
    164: [("str",
            "// TODO(mech-item)",
            "// P4: auto Potion Alether use deferred P5\n"
            "~ add_pack(Potion)")],
    170: [("str",
            "// TODO(mech-item)",
            "// P4: Torch+Tinderbox conjunct verified"),
           ("str",
            "{ not (pack ? Torch):\n    ~ lw_cs = lw_cs - 3",
            "{ not (pack ? Torch and pack ? Tinderbox):\n    ~ lw_cs = lw_cs - 3"),
           ("str",
            "{ not (pack ? Torch):\n    ~ lw_cs = lw_cs + 3",
            "{ not (pack ? Torch and pack ? Tinderbox):\n    ~ lw_cs = lw_cs + 3")],
    174: [("str",
            "// TODO(mech-item)",
            "// P4: strip pack+meals+weapons+backpack+laumspur+healing (P8)\n"
            "~ pack = ()\n"
            "~ meals = 0\n"
            "~ weapons = ()\n"
            "~ has_backpack = 0\n"
            "~ laumspur = 0\n"
            "~ healing_potion = 0\n"
            "~ potion_active = 0")],
    184: [("str",
            "// TODO(mech-meal)",
            "// P4: +4 partial then must-eat w1\n"
            "~ add_meals_partial(4)\n"
            "~ require_meal(1)\n"
            "~ check_death()\n"
            "{lw_dead:\n"
            "    -> game_over\n"
            "}"),
           ("str",
            "// TODO(mech-gold)",
            "// P4: pickup +40 auto\n"
            "~ add_gold(40)"),
           ("str",
            "// TODO(mech-item)",
            "// P4: auto Sword\n"
            "~ add_weapon(Sword)")],
    188: [("str",
            "    ~ pack = ()\n    ~ meals = 0\n    // TODO(mech-item)",
            "    ~ pack = ()\n"
            "    ~ meals = 0\n"
            "    ~ has_backpack = 0\n"
            "    ~ laumspur = 0\n"
            "    ~ healing_potion = 0\n"
            "    ~ potion_active = 0\n"
            "    // P4: pack-loss + no-backpack (P8 +healing/potion)")],
    193: [("str",
            "// TODO(mech-item)",
            "// P4: auto Scroll\n"
            "~ add_pack(Scroll)")],
    197: [("str",
            "// TODO(mech-gold)",
            "// P4: pickup +6 auto\n"
            "~ add_gold(6)")],
    199: [("str",
            "// TODO(mech-item)",
            "// P4: auto +1 meal partial\n"
            "~ add_meals_partial(1)")],
    205: [("str",
            "// TODO(mech-item)",
            "// P4: strip pack+meals+weapons+backpack+laumspur+healing (P8)\n"
            "~ pack = ()\n"
            "~ meals = 0\n"
            "~ weapons = ()\n"
            "~ has_backpack = 0\n"
            "~ laumspur = 0\n"
            "~ healing_potion = 0\n"
            "~ potion_active = 0")],
    212: [("str",
            "// TODO(mech-gold)\n// TODO(mech-item)",
            "// P4: FP gold 0-delta no code\n"
            "// P4: FP item no state change")],
    235: [("str",
            "// TODO(mech-meal)",
            "// P4: must-eat w1 mounted\n"
            "~ require_meal(1)\n"
            "~ check_death()\n"
            "{lw_dead:\n"
            "    -> game_over\n"
            "}")],
    236: [("str",
            "// TODO(mech-item)",
            "// P4: consume 1 Vordak + permanent -1 CS\n"
            "~ remove_one_vordak_gem()\n"
            "~ lw_cs = lw_cs - 1\n"
            "{ lw_cs < 0:\n"
            "    ~ lw_cs = 0\n"
            "}")],
    243: [("str",
            "// TODO(mech-item)",
            "// P4: auto Mace\n"
            "~ add_weapon(Mace)")],
    246: [("str",
            "=== sect246 ===\n# CHECKPOINT\n",
            "=== sect246 ===\n# CHECKPOINT\n"
            "// P4: deduct fee-2 from 46 single-inbound same-txn\n"
            "~ add_gold(-2)\n")],
    255: [("str",
            "// TODO(mech-item)",
            "// P4: auto Sword Prince Sword\n"
            "~ add_weapon(Sword)")],
    258: [("str",
            "// TODO(mech-item)",
            "// P4: strip pack+meals+weapons+backpack+laumspur+healing (P8)\n"
            "~ pack = ()\n"
            "~ meals = 0\n"
            "~ weapons = ()\n"
            "~ has_backpack = 0\n"
            "~ laumspur = 0\n"
            "~ healing_potion = 0\n"
            "~ potion_active = 0")],
    263: [("str",
            "// TODO(mech-gold)",
            "// P4: pickup +3 auto\n"
            "~ add_gold(3)")],
    269: [("str",
            "// TODO(mech-gold)",
            "// P4: pickup +10 auto\n"
            "~ add_gold(10)")],
    274: [("str",
            "// TODO(mech-item)",
            "// P4: lose all weapons\n"
            "~ weapons = ()")],
    277: [("str",
            "// TODO(mech-item)",
            "// P4: break 1 weapon deterministic\n"
            "~ remove_one_weapon()")],
    290: [("str",
            "// TODO(mech-item)",
            "// P4: auto Quarterstaff\n"
            "~ add_weapon(Quarterstaff)")],
    291: [("str",
            "// TODO(mech-gold)",
            "// P4: pickup +6 auto\n"
            "~ add_gold(6)"),
           ("str",
            "// TODO(mech-item)",
            "// P4: Dagger-or-Spear exclusive\n"
            "{ has_disc(Weaponskill) and ws_weapon == Spear:\n"
            "    ~ add_weapon(Spear)\n"
            "- else:\n"
            "    ~ add_weapon(Dagger)\n"
            "}")],
    294: [("str",
            "// TODO(mech-item)",
            "// P4: strip pack+meals+weapons+backpack+laumspur+healing (P8)\n"
            "~ pack = ()\n"
            "~ meals = 0\n"
            "~ weapons = ()\n"
            "~ has_backpack = 0\n"
            "~ laumspur = 0\n"
            "~ healing_potion = 0\n"
            "~ potion_active = 0")],
    297: [("str",
            "// TODO(mech-item)",
            "// P4: FP no state change")],
    300: [("str",
            "// TODO(mech-meal)",
            "// P4: must-eat w1 open-country\n"
            "~ require_meal(1)\n"
            "~ check_death()\n"
            "{lw_dead:\n"
            "    -> game_over\n"
            "}")],
    304: [("str",
            "// TODO(mech-item)\n~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect2",
            "~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n"
            "// P4: auto Vordak after wound\n"
            "~ add_vordak_gem()\n"
            "-> sect2")],
    305: [("str",
            "// TODO(mech-item)",
            "// P4: auto Spear\n"
            "~ add_weapon(Spear)")],
    307: [("str",
            "// TODO(mech-item)",
            "// P4: +1 meal + exchange-only Warhammer\n"
            "~ add_meals_partial(1)\n"
            "{ LIST_COUNT(weapons) >= 1 and not (weapons ? Warhammer):\n"
            "    ~ remove_one_weapon()\n"
            "    ~ add_weapon(Warhammer)\n"
            "}")],
    315: [("str",
            "// TODO(mech-gold)",
            "// P4: pickup +6 auto\n"
            "~ add_gold(6)")],
    319: [("str",
            "// TODO(mech-gold)",
            "// P4: pickup +20 auto\n"
            "~ add_gold(20)")],
    328: [("str",
            "// TODO(mech-item)",
            "// P4: no-op router, pickup in 76")],
    338: [("str",
            "// TODO(mech-item)",
            "// P4: FP no state change")],
    347: [("str",
            "// TODO(mech-item)",
            "// P4: auto Sword+Tinderbox+Torch\n"
            "~ add_weapon(Sword)\n"
            "~ add_pack(Tinderbox)\n"
            "~ add_pack(Torch)")],
    349: [("str",
            "// TODO(mech-gold)",
            "// P4: FP gold 0-delta no code"),
           ("str",
            "// TODO(mech-item)",
            "// P4: auto Pendant special\n"
            "~ add_special(Pendant)")],
    350: [("str",
            "// TODO(mech-gold)\n// TODO(mech-item)",
            "// P4: FP gold 0-delta no code\n"
            "// P4: FP item no state change")],
}


def main():
    errors = []
    patched, skipped = [], []
    # P7: fail-loud if deduct-at-entry targets gain extra inbound.
    assert_single_inbound_scan(FULL, CHUNKS, 246, 46, errors)
    assert_single_inbound_scan(FULL, CHUNKS, 262, 12, errors)
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P4 marker (bug)",
                              draft_hint="run draft_book01.py first")
    if res is None:
        return 1
    patched, skipped = res
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p4: patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p4: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
