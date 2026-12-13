#!/usr/bin/env python3
"""P4 inventory enrichment for Book 2 draft (idempotent, stdlib only).

Applies hand-verified inventory mechanics on top of the auto-draft:
meal attrition, gold gains/pay-gates/stitches, auto-take v1, strips,
theft, quest handoffs (Seal/Sommerswerd/Ticket/Pass). Choice UI for
shops/optional pickups/variable amounts deferred to P5 (marked `// P5:`).
This script contains only section numbers, stat numbers and Ink code
templates. No book sentences are embedded. Match patterns avoid prose
(TODO markers + header anchors + regex label capture).

Workflow (draft is regenerable, enrich passes are deterministic):
    python tools/draft_book02.py --force
    python tools/enrich_p2.py
    python tools/enrich_p3.py
    python tools/enrich_p4.py
    <inklecate> build/full/book02_full.ink

Idempotent: knots already containing a `// P4:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.

Requires toolkit.ink P4 (+Seal start-kit, LaumspurPotion, OrangePotion,
got_327_papers) before inklecate.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, inbound_map_files, assert_single_inbound, assert_multi_inbound, read_text, write_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK02 = HERE.parent
FULL = BOOK02 / "build" / "full"


MARKER = "// P4:"


MEAL_GUARD = ("~ check_death()\n"
              "{lw_dead:\n"
              "    -> game_over\n"
              "}")

# Each op: ("str", old, new) exact-once, or ("regex", pattern, repl) once.
# New text carries a `// P4:` marker comment (mechanics note, no prose).
# Regex ops capture generated labels via group instead of embedding prose.
PATCHES = {
    # Round-2: untodoed gaps from mechanics sweep (no TODO emitted by draft).
    31: [("str",
           "=== sect31 ===\n~ end_section_healing(0)\n",
           "=== sect31 ===\n~ end_section_healing(0)\n"
           "// P4: physician +6 capped + footnote Backpack\n"
           "~ lw_end = lw_end + 6\n"
           "{ lw_end > lw_end_max:\n"
           "    ~ lw_end = lw_end_max\n"
           "}\n"
           "~ has_backpack = 1\n")],
    108: [("str",
           "=== sect108 ===\n~ end_section_healing(0)\n",
           "=== sect108 ===\n~ end_section_healing(0)\n"
           "// P4: accident -2 entry (draft missed)\n"
           "~ lw_end = lw_end - 2\n"
           "~ check_death()\n"
           "{lw_dead:\n"
           "    -> game_over\n"
           "}\n")],
    178: [("str",
           "=== sect178 ===\n~ end_section_healing(0)\n",
           "=== sect178 ===\n~ end_section_healing(0)\n"
           "// P4: pack-meal or -3 entry (single-in 314 no-hot-food)\n"
           "~ require_meal(0)\n"
           "~ check_death()\n"
           "{lw_dead:\n"
           "    -> game_over\n"
           "}\n")],
    233: [("regex",
           r"\+ ([^\n]*?)-> sect37\n\+ ([^\n]*?)-> sect148\n(\+ [^\n]*?-> sect292)",
           r"// P4: fares 3/1/0 via stitches (->292 free)"
           r"\n+ {gold >= 3} \1-> pay233a"
           r"\n+ {gold >= 1} \2-> pay233b"
           r"\n\3"
           r"\n- (pay233a)"
           r"\n~ add_gold(-3)"
           r"\n-> sect37"
           r"\n- (pay233b)"
           r"\n~ add_gold(-1)"
           r"\n-> sect148")],
    338: [("str",
           "=== sect338 ===\n~ end_section_healing(0)\n",
           "=== sect338 ===\n~ end_section_healing(0)\n"
           "// P4: crash -2 entry + erase-via-stitch (->269 keeps)\n"
           "~ lw_end = lw_end - 2\n"
           "~ check_death()\n"
           "{lw_dead:\n"
           "    -> game_over\n"
           "}\n"),
          ("regex",
           r"\+ ([^\n]*?)-> sect349",
           r"+ \1-> drop338"
           r"\n- (drop338)"
           r"\n~ special -= MagicSpear"
           r"\n-> sect349")],
    4: [("str",
         "// TODO(mech-gold)",
         "// P4: FP gold (3-way divert, no txn)")],
    10: [("str",
          "// TODO(mech-item)",
          "// P4: auto Ticket\n"
          "~ add_special(Ticket)")],
    12: [("str",
          "// TODO(mech-gold)",
          "// P4: FP gold (wager settles 58/329, draw 167)")],
    21: [("str",
          "// TODO(mech-item)",
          "// P4: auto Dagger v1 (P2 gold done)\n"
          "// P5: dagger take/skip offer\n"
          "~ add_weapon(Dagger)")],
    32: [("str",
          "// TODO(mech-meal)",
          "// P4: must-eat w0 urban\n"
          "~ require_meal(0)\n" + MEAL_GUARD)],
    37: [("str",
          "// TODO(mech-meal)",
          "// P4: must-eat w0 coach\n"
          "~ require_meal(0)\n" + MEAL_GUARD)],
    39: [("str",
          "// TODO(mech-gold)",
          "// P4: FP gold (room charged in 346)"),
         ("str",
          "// TODO(mech-item)",
          "// P4: FP item (Ticket gate P3 done)")],
    40: [("str",
          "// TODO(mech-item)",
          "// P4: full restore + LaumspurPotion(+5)\n"
          "~ lw_end = lw_end_max\n"
          "~ add_laumspur_potion(1)")],
    41: [("regex",
          r"\+ ([^\n]*?)-> sect194\n(\+ [^\n]*?-> sect251)",
          r"// P4: sleep +1 capped via stitch (194 multi-inbound)"
          r"\n+ \1-> sleep41"
          r"\n\2"
          r"\n- (sleep41)"
          r"\n~ lw_end = lw_end + 1"
          r"\n{ lw_end > lw_end_max:"
          r"\n    ~ lw_end = lw_end_max"
          r"\n}"
          r"\n-> sect194")],
    55: [("str",
          "// TODO(mech-gold)",
          "// P4: v1 skip buy (P5: 12GC Broadsword offer, either exit)"),
         ("str",
          "// TODO(mech-item)",
          "// P4: see gold op (P5 offer)")],
    58: [("str",
          "// TODO(mech-gold)",
          "// P4: wager loss -10 entry (single-in 12, floor 0)\n"
          "~ add_gold(-10)")],
    68: [("str",
          "// TODO(mech-gold)",
          "// P4: FP gold (bribe refused, no txn)")],
    72: [("str",
          "// TODO(mech-gold)",
          "// P4: ale -1 +heal1 entry (single-in 342), room via stitch\n"
          "~ add_gold(-1)\n"
          "~ lw_end = lw_end + 1\n"
          "{ lw_end > lw_end_max:\n"
          "    ~ lw_end = lw_end_max\n"
          "}"),
         ("regex",
          r"(\+ [^\n]*?-> sect226\n)\+ ([^\n]*?)-> sect56\n(\+ [^\n]*?-> sect276)",
          r"\1+ {gold >= 2} \2-> pay72"
          r"\n\3"
          r"\n- (pay72)"
          r"\n~ add_gold(-2)"
          r"\n-> sect56")],
    75: [("regex",
          r"// TODO\(mech-gold\)\n\+ ([^\n]*?-> sect142)",
          r"// P4: pass pay-gate 10 (deduct+Pass at 142 entry)"
          r"\n+ {gold >= 10} \1")],
    76: [("str",
          "// TODO(mech-gold)",
          "// P4: auto +2GC +Dagger v1\n"
          "// P5: bundle take/skip offer\n"
          "~ add_gold(2)\n"
          "~ add_weapon(Dagger)")],
    79: [("str",
          "// TODO(mech-item)",
          "// P4: auto Sommerswerd\n"
          "~ add_special(Sommerswerd)")],
    86: [("str",
          "// TODO(mech-gold)",
          "// P4: auto +3 +Mace\n"
          "~ add_gold(3)\n"
          "~ add_weapon(Mace)")],
    91: [("str",
          "// TODO(mech-item)",
          "// P4: v1 Backpack+Dagger (P5: 2-pick cargo UI)\n"
          "~ has_backpack = 1\n"
          "~ add_weapon(Dagger)")],
    93: [("str",
          "// TODO(mech-item)",
          "// P4: v1 donate 0 (P5: variable-amount stepper)")],
    103: [("str",
           "// TODO(mech-item)",
           "// P4: auto Laumspur dose\n"
           "// P5: eat-now if no Backpack\n"
           "~ add_laumspur(1)")],
    105: [("str",
           "// TODO(mech-item)",
           "// P4: FP item (rope scenery)")],
    114: [("str",
           "// TODO(mech-item)",
           "// P4: FP item (backpack pillow ref)")],
    117: [("str",
           "// TODO(mech-gold)",
           "// P4: fares 3/1/0 via stitches (->292 free)"),
          ("regex",
           r"\+ ([^\n]*?)-> sect37\n\+ ([^\n]*?)-> sect148\n(\+ [^\n]*?-> sect292)",
           r"+ {gold >= 3} \1-> pay117a"
           r"\n+ {gold >= 1} \2-> pay117b"
           r"\n\3"
           r"\n- (pay117a)"
           r"\n~ add_gold(-3)"
           r"\n-> sect37"
           r"\n- (pay117b)"
           r"\n~ add_gold(-1)"
           r"\n-> sect148")],
    119: [("str",
           "// TODO(mech-item)",
           "// P4: FP item (no txn)")],
    123: [("str",
           "=== sect123 ===\n~ end_section_healing(0)\n",
           "=== sect123 ===\n~ end_section_healing(0)\n"
           "// P4: auto Sommerswerd (draft missed acquire)\n"
           "~ add_special(Sommerswerd)\n")],
    124: [("str",
           "// TODO(mech-gold)",
           "// P4: auto +42 v1\n"
           "~ add_gold(42)"),
          ("str",
           "// TODO(mech-item)",
           "// P4: auto Sword+Dagger v1 (Short Sword->Sword)\n"
           "// P5: loot take/skip offer\n"
           "~ add_weapon(Sword)\n"
           "~ add_weapon(Dagger)")],
    126: [("str",
           "// TODO(mech-item)",
           "// P4: FP (dead-end, confiscation moot)")],
    127: [("str",
           "// TODO(mech-meal)",
           "// P4: must-eat w0 inn\n"
           "~ require_meal(0)\n" + MEAL_GUARD)],
    130: [("str",
           "// TODO(mech-gold)",
           "// P4: FP gold (NPC pays, no player txn)")],
    131: [("str",
           "// TODO(mech-gold)",
           "// P4: FP gold (demand flavor, no transfer)")],
    132: [("str",
           "// TODO(mech-item)",
           "// P4: auto Spear v1\n"
           "// P5: take/skip offer\n"
           "~ add_weapon(Spear)")],
    139: [("str",
           "// TODO(mech-meal)",
           "// P4: auto +2 meals (free eat-fill no-op)\n"
           "~ add_meals_partial(2)"),
          ("str",
           "// TODO(mech-item)",
           "// P4: FP item (meals in meal op)")],
    142: [("str",
           "// TODO(mech-item)",
           "// P4: -10 fee +White Pass entry (single-in 75)\n"
           "~ add_gold(-10)\n"
           "~ add_special(Pass)")],
    144: [("str",
           "// TODO(mech-gold)",
           "// P4: theft gold->0 +2 meals gift\n"
           "~ gold = 0\n"
           "~ add_meals_partial(2)"),
          ("str",
           "// TODO(mech-item)",
           "// P4: FP item (meals in gold op)")],
    148: [("str",
           "// TODO(mech-meal)",
           "// P4: must-eat w0 coach\n"
           "~ require_meal(0)\n" + MEAL_GUARD)],
    150: [("str",
           "// TODO(mech-meal)",
           "// P4: must-eat w1 forest (Hunting explicit)\n"
           "~ require_meal(1)\n" + MEAL_GUARD)],
    154: [("str",
           "// TODO(mech-meal)",
           "// P4: FP meal (no pack-meal; -2 END direct, draft missed)\n"
           "~ lw_end = lw_end - 2\n"
           "~ check_death()\n" + MEAL_GUARD.replace("~ check_death()\n", "")),
          ("str",
           "// TODO(mech-gold)",
           "// P4: FP gold (wager in 308 P2)")],
    161: [("str",
           "// TODO(mech-item)",
           "// P4: FP item (memorize only)")],
    165: [("str",
           "// TODO(mech-gold)",
           "// P4: +40 -Seal entry (single-in 289)\n"
           "~ add_gold(40)\n"
           "~ special -= Seal")],
    168: [("str",
           "// TODO(mech-gold)",
           "// P4: room 1 via stitch (->25 free)"),
          ("regex",
           r"\+ ([^\n]*?)-> sect314\n(\+ [^\n]*?-> sect25)",
           r"+ {gold >= 1} \1-> pay168"
           r"\n\2"
           r"\n- (pay168)"
           r"\n~ add_gold(-1)"
           r"\n-> sect314")],
    171: [("str",
           "=== sect171 ===\n~ end_section_healing(0)\n",
           "=== sect171 ===\n~ end_section_healing(0)\n"
           "// P4: -3 no-fruit entry (single-in 337)\n"
           "~ lw_end = lw_end - 3\n"
           "~ check_death()\n" + MEAL_GUARD.replace("~ check_death()\n", "") + "\n")],
    181: [("str",
           "// TODO(mech-item)",
           "// P4: v1 skip (P5: multi-buy shop UI; FurBlanket untracked)")],
    187: [("str",
           "// TODO(mech-item)",
           "// P4: v1 +6 +Spear+Sword first-fit (cap 2)\n"
           "// P5: loot choice UI\n"
           "~ add_gold(6)\n"
           "~ add_weapon(Spear)\n"
           "~ add_weapon(Sword)")],
    188: [("str",
           "// TODO(mech-item)",
           "// P4: FP item (gather flavor)")],
    194: [("str",
           "// TODO(mech-gold)",
           "// P4: total robbery strict (CE variant: Seal-only; see decisions)\n"
           "{ special ? Helmet:\n"
           "    ~ lw_end_max = lw_end_max - 2\n"
           "}\n"
           "{ special ? Chainmail:\n"
           "    ~ lw_end_max = lw_end_max - 4\n"
           "}\n"
           "{ lw_end > lw_end_max:\n"
           "    ~ lw_end = lw_end_max\n"
           "}\n"
           "~ gold = 0\n"
           "~ has_backpack = 0\n"
           "~ weapons = ()\n"
           "~ pack = ()\n"
           "~ meals = 0\n"
           "~ laumspur = 0\n"
           "~ healing_potion = 0\n"
           "~ laumspur_potion = 0\n"
           "~ special = ()"),
          ("str",
           "// TODO(mech-item)",
           "// P4: see gold op (full strip)")],
    196: [("str",
           "// TODO(mech-item)",
           "// P4: handoff -Seal (no-op if sold at 165)\n"
           "~ special -= Seal")],
    199: [("str",
           "=== sect199 ===\n~ end_section_healing(0)\n",
           "=== sect199 ===\n~ end_section_healing(0)\n"
           "// P4: -1 info fee entry (single-in 217)\n"
           "~ add_gold(-1)\n")],
    204: [("str",
           "// TODO(mech-item)",
           "// P4: FP item (router, no txn)")],
    217: [("str",
           "// TODO(mech-gold)",
           "// P4: info pay-gate 1 (deduct at 199 entry)"),
          ("regex",
           r"\+ ([^\n]*?-> sect199)",
           r"+ {gold >= 1} \1")],
    219: [("str",
           "// TODO(mech-item)",
           "// P4: FP item (Pendant use, -3 in draft)")],
    220: [("str",
           "// TODO(mech-gold)",
           "// P4: auto +23\n"
           "~ add_gold(23)"),
          ("str",
           "// TODO(mech-item)",
           "// P4: FP item (vial/scroll descriptive)")],
    223: [("str",
           "// TODO(mech-item)",
           "// P4: FP item (Seal shown, assumed held)")],
    226: [("regex",
           r"\+ ([^\n]*?)-> sect56\n(\+ [^\n]*?-> sect276)",
           r"// P4: room pay-gate 2 via stitch (56 multi-inbound)"
           r"\n+ {gold >= 2} \1-> pay226"
           r"\n\2"
           r"\n- (pay226)"
           r"\n~ add_gold(-2)"
           r"\n-> sect56")],
    228: [("str",
           "// TODO(mech-item)",
           "// P4: auto +2 meals (free fruit no-op)\n"
           "~ add_meals_partial(2)")],
    230: [("str",
           "// TODO(mech-gold)",
           "// P4: FP gold (variable donation in 93)")],
    231: [("str",
           "// TODO(mech-gold)",
           "// P4: auto +5\n"
           "~ add_gold(5)"),
          ("str",
           "// TODO(mech-item)",
           "// P4: auto Dagger + re-acquire Seal\n"
           "~ add_weapon(Dagger)\n"
           "~ add_special(Seal)")],
    235: [("str",
           "// TODO(mech-item)",
           "// P4: auto Sword v1 (Short Sword->Sword)\n"
           "// P5: take/skip offer\n"
           "~ add_weapon(Sword)")],
    238: [("str",
           "// TODO(mech-item)",
           "// P4: FP item (weapons retained, Cartwheel P2 done)\n")],
    249: [("str",
           "// TODO(mech-gold)",
           "// P4: FP gold (flavor, no txn)")],
    251: [("str",
           "// TODO(mech-gold)",
           "// P4: FP gold (strip executes in 194)")],
    260: [("str",
           "// TODO(mech-item)",
           "// P4: auto Sword v1\n"
           "// P5: take/skip offer\n"
           "~ add_weapon(Sword)")],
    262: [("str",
           "// TODO(mech-item)",
           "// P4: auto loot v1 (Meal/Potion fail-safe if no pack)\n"
           "~ add_gold(6)\n"
           "~ add_weapon(Sword)\n"
           "~ add_weapon(Mace)\n"
           "~ add_weapon(Quarterstaff)\n"
           "~ add_meals_partial(1)\n"
           "~ add_pack(OrangePotion)")],
    263: [("str",
           "// TODO(mech-item)",
           "// P4: auto Red Pass\n"
           "~ add_special(Pass)")],
    266: [("str",
           "// TODO(mech-gold)",
           "// P4: v1 skip (P5: buy/sell-1 weapon shop UI)"),
          ("str",
           "// TODO(mech-item)",
           "// P4: see gold op (P5 shop)")],
    274: [("str",
           "// TODO(mech-gold)",
           "// P4: auto +6\n"
           "~ add_gold(6)"),
          ("str",
           "// TODO(mech-item)",
           "// P4: auto Sword+Mace\n"
           "~ add_weapon(Sword)\n"
           "~ add_weapon(Mace)")],
    276: [("str",
           "// TODO(mech-gold)",
           "// P4: FP gold (+5 executes in 305)")],
    280: [("str",
           "=== sect280 ===\n~ end_section_healing(0)\n",
           "=== sect280 ===\n~ end_section_healing(0)\n"
           "// P4: -1 room entry (single-in 346)\n"
           "~ add_gold(-1)\n")],
    284: [("str",
           "// TODO(mech-meal)",
           "// P4: must-eat w0 coach\n"
           "~ require_meal(0)\n" + MEAL_GUARD),
          ("str",
           "// TODO(mech-item)",
           "// P4: FP item (transient take explicit no-op; Seal shown)")],
    287: [("str",
           "// TODO(mech-item)",
           "// P4: FP item (scroll observed+replaced)")],
    289: [("str",
           "// TODO(mech-gold)",
           "// P4: FP gold (40 executes in 165)"),
          ("str",
           "// TODO(mech-item)",
           "// P4: Seal gate on ->165 (footnote no-Seal->186)"),
          ("regex",
           r"\+ ([^\n]*?-> sect165)",
           r"+ {special ? Seal} \1")],
    292: [("str",
           "// TODO(mech-gold)",
           "// P4: FP (0-gold death leaf)")],
    300: [("str",
           "// TODO(mech-gold)",
           "// P4: FP gold (RNT router, no txn)")],
    301: [("str",
           "// TODO(mech-gold)",
           "// P4: auto +3 v1\n"
           "~ add_gold(3)"),
          ("str",
           "// TODO(mech-item)",
           "// P4: auto Dagger+Sword v1 (Short->Sword; 3x Dagger LIST=1)\n"
           "// P5: loot take/skip offer\n"
           "~ add_weapon(Dagger)\n"
           "~ add_weapon(Sword)")],
    305: [("str",
           "// TODO(mech-gold)",
           "// P4: auto +5 table scoop\n"
           "~ add_gold(5)")],
    313: [("str",
           "// TODO(mech-item)",
           "// P4: forced -MagicSpear (-4 END in draft)\n"
           "~ special -= MagicSpear")],
    320: [("str",
           "// TODO(mech-item)",
           "// P4: FP item (observe+drop, take none)")],
    321: [("str",
           "// TODO(mech-meal)",
           "// P4: possess-meal check (no consume), -2 if none\n"
           "{ meals == 0:\n"
           "    ~ lw_end = lw_end - 2\n"
           "    ~ check_death()\n"
           "    {lw_dead:\n"
           "        -> game_over\n"
           "    }\n"
           "}"),
          ("str",
           "// TODO(mech-item)",
           "// P4: FP item (meals check in meal op; wager in 12)")],
    327: [("str",
           "// TODO(mech-gold)",
           "// P4: v1 auto-buy papers min(gold,6) (P5: buy/decline)\n"
           "{ gold >= 6:\n"
           "    ~ add_gold(-6)\n"
           "- else:\n"
           "    ~ gold = 0\n"
           "}\n"
           "~ got_327_papers = 1")],
    329: [("str",
           "// TODO(mech-gold)",
           "// P4: auto +10 Samor win\n"
           "~ add_gold(10)")],
    331: [("str",
           "// TODO(mech-gold)",
           "// P4: auto +3 v1\n"
           "~ add_gold(3)"),
          ("str",
           "// TODO(mech-item)",
           "// P4: auto Sword+Dagger v1\n"
           "// P5: loot take/skip offer\n"
           "~ add_weapon(Sword)\n"
           "~ add_weapon(Dagger)")],
    337: [("str",
           "// TODO(mech-gold)",
           "// P4: FP gold (crowns kept, 0 delta)"),
          ("str",
           "// TODO(mech-item)",
           "// P4: storm strip keep gold/pack-flag/specials (->171 -3 entry)\n"
           "~ weapons = ()\n"
           "~ pack = ()\n"
           "~ meals = 0\n"
           "~ laumspur = 0\n"
           "~ healing_potion = 0\n"
           "~ laumspur_potion = 0")],
    339: [("str",
           "// TODO(mech-gold)",
           "// P4: toll 1 via stitch (->50 free)"),
          ("regex",
           r"\+ ([^\n]*?)-> sect249\n(\+ [^\n]*?-> sect50)",
           r"+ {gold >= 1} \1-> pay339"
           r"\n\2"
           r"\n- (pay339)"
           r"\n~ add_gold(-1)"
           r"\n-> sect249")],
    342: [("str",
           "// TODO(mech-gold)",
           "// P4: ale/room tolls (->226 free; ale deducts at 72 entry)"),
          ("regex",
           r"\+ ([^\n]*?-> sect72)",
           r"+ {gold >= 1} \1"),
          ("regex",
           r"\+ ([^\n]*?)-> sect56\n(\+ [^\n]*?-> sect226)",
           r"+ {gold >= 2} \1-> pay342"
           r"\n\2"
           r"\n- (pay342)"
           r"\n~ add_gold(-2)"
           r"\n-> sect56")],
    346: [("str",
           "// TODO(mech-meal)",
           "// P4: meal-resolve Hunting-off (own? eat : pay1 : starve-3)\n"
           "{ meals > 0:\n"
           "    ~ meals = meals - 1\n"
           "- else:\n"
           "    { gold >= 1:\n"
           "        ~ add_gold(-1)\n"
           "    - else:\n"
           "        ~ lw_end = lw_end - 3\n"
           "        ~ check_death()\n"
           "        {lw_dead:\n"
           "            -> game_over\n"
           "        }\n"
           "    }\n"
           "}"),
          ("str",
           "// TODO(mech-gold)",
           "// P4: room gate (deduct -1 at 280 entry)"),
          ("str",
           "// TODO(mech-item)",
           "// P4: FP item (ticket shown+returned)"),
          ("regex",
           r"\+ ([^\n]*?-> sect280)",
           r"+ {gold >= 1} \1")],
}


def main():
    errors = []
    patched, skipped = [], []
    # Fail-loud if deduct-at-entry targets gain extra inbound (losses
    # would wrongly charge arrivals from other paths).
    inbound = inbound_map_files(FULL, CHUNKS)
    for tgt, src in [(142, 75), (199, 217), (165, 289), (72, 342),
                     (280, 346), (171, 337), (58, 12), (178, 314)]:
        assert_single_inbound(inbound, tgt, src, errors)
    # Stitch targets must stay multi-inbound (justifies deduct-at-choice).
    for tgt in [56, 314, 249, 37, 148]:
        assert_multi_inbound(inbound, tgt, errors)
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M, no_marker_msg="sect{sid}: patched but no P4 marker (bug)",
                              draft_hint="run draft_book02.py first")
    if res is None:
        return 1
    patched, skipped = res
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p4: patched={len(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p4: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    p5 = set()
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _, spans = split_knots(text)
        for sid, s, e in spans:
            if "// P5:" in text[s:e] or "(P5:" in text[s:e]:
                p5.add(sid)
    print(f"p4: P5-deferred sections: {sorted(p5)}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
