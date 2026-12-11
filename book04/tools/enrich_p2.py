#!/usr/bin/env python3
"""P2 gate+inventory enrichment for Book 4 draft (idempotent, stdlib only).

87 knots: 77 TODO knots (96 TODOs -> 0) + 10 non-TODO (45/74/95/109/117/133/157/159/200/246).
Gates/bulk: Pick/Shovel/Torch/Badge + meals/gold/items + Holy/Dagger/poison/keys/medallion/scroll/sword.
Section numbers, stat numbers and Ink code templates only. Match patterns avoid
prose (regex for generated labels, Ink code context + divert targets + TODO comments).

Requires book04/rules.ink P2 extensions (torch count, tools, badge, gorn/dval/vashna,
offer_special, pack_used multi-slot) before inklecate. Emitted Ink uses bare **bold**;
tools/fix_bold_cond.py guards it later in the pipeline (12/137/350 use guarded form
directly, safe).

Idempotent: knots already containing a `// P2:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK04 = HERE.parent
FULL = BOOK04 / "build" / "full"

MARKER = "// P2:"

PATCHES = {
    1: [("str",
          "// TODO(mech-gold)",
          "// P2: FP gold (flavor only, no txn)")],
    2: [("str",
          "// TODO(mech-item)",
          "// P2: Backpack+12GC+4 weapons+2 Meals (map narrative, no txn)\n"
          "{ has_backpack == 0:\n"
          "    ~ has_backpack = 1\n"
          "}\n"
          "-> take_gold(12) ->\n"
          "-> offer_weapon(Sword) ->\n"
          "-> offer_weapon(Mace) ->\n"
          "-> offer_weapon(Dagger) ->\n"
          "-> offer_weapon(Warhammer) ->\n"
          "-> offer_meals(2) ->")],
    8: [("str",
          "// TODO(mech-item)",
          "// P2: FP mooring-ring scenery + tunnel/boat route choice, no txn")],
    10: [("regex",
           r"// TODO\(mech-item\)\n// TODO\(1-link-other\)\n([^\n]*\n)-> sect59\n",
           "// P2: Medallion take (Special optional) ->59\n"
           "\\1"
           "-> offer_special(Medallion) ->\n"
           "-> sect59\n")],
    12: [("regex",
           r"// TODO\(1-link-other\)\n([^\n]*\n)-> sect140\n",
           "// P2: outfitter pick (Backpack grant if missing + 3 Meals/Rope/Laumspur1/Sword/Spear) ->140\n"
           "{ has_backpack == 0:\n"
           "    ~ has_backpack = 1\n"
           "    {\"\"}**D'Val outfits you with a Backpack.**\n"
           "}\n"
           "\\1"
           "-> offer_meals(3) ->\n"
           "-> offer_pack(Rope) ->\n"
           "-> offer_laumspur_potion_pickup(1) ->\n"
           "-> offer_weapon(Sword) ->\n"
           "-> offer_weapon(Spear) ->\n"
           "-> sect140\n")],
    19: [("str",
          "// TODO(mech-meal)\n-> sect233",
          "// P2: must-eat w0 Wildlands camp (Hunting disabled)\n"
          "~ require_meal(0)\n"
          "~ check_death()\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "-> sect233")],
    22: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)",
          "// P2: drop one pack item or meal else weapon (lit Torch not in pack)\n"
          "~ temp dropped22 = remove_one_backpack_item_or_meal()\n"
          "**Dropped one item. Pack: {pack}. Meals: {meals}. Weapons: {weapons}.**")],
    23: [("regex",
           r"// TODO\(nav-mech\)\n\+ \[([^\n]*?-> sect282\n)\+ \[([^\n]*?-> sect105\n)",
           "// P2: Brass Key (pack Key) ->282 else ->105 (mandatory exclusive)\n"
           "+ {pack ? Key} [\\1"
           "+ {pack ? Key == 0} [\\2")],
    29: [("regex",
           r"// TODO\(mech-item\)\n// TODO\(nav-mech\)\n\+ \[([^\n]*?)\*\* -> sect168\n\+ \[([^\n]*?)\*\* -> sect246\n\+ \[([^\n]*?)\*\* -> sect183\n",
           "// P2: no-erase (torch fail, keep spares) + Firesphere gated\n"
           "+ {has_firesphere() == 1} [\\1** -> sect168\n"
           "+ [\\2** -> sect246\n"
           "+ [\\3** -> sect183\n")],
    32: [("str",
          "// TODO(mech-item)",
          "// P2: FP explicit no-loss after water fight, linear, no txn")],
    37: [("str",
          "// TODO(mech-gold)",
          "// P2: FP gold (flavor only, no txn)")],
    39: [("str",
          "// TODO(mech-item)",
          "// P2: FP borrowed-bow kill, no ammo tracking, linear, no txn")],
    40: [("str",
          "// TODO(mech-item)",
          "// P2: torch FP (gallery stairs lamp, no inv)")],
    44: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n{has_disc(Healing):",
          "// P2: loot 12GC + 2 Meals, Healing divert kept (gold+item resolved)\n"
          "-> take_gold(12) ->\n"
          "-> offer_meals(2) ->\n"
          "{has_disc(Healing):")],
    45: [("str",
          "-> sect307\n",
          "// P2: auto-flee verified (no END loss, ->307)\n-> sect307\n")],
    54: [("str",
          "// TODO(mech-item)",
          "// P2: torch FP (ore glitter assumes lit in-hand, no count)")],
    57: [("regex",
           r"// TODO\(nav-mech\)\n\+ \[([^\n]*?-> sect327\n)\+ \[([^\n]*?-> sect289\n)",
           "// P2: DVal Sword flag ->327 else ->289 (mandatory exclusive)\n"
           "+ {b4_has_dval_sword == 1} [\\1"
           "+ {b4_has_dval_sword == 0} [\\2")],
    69: [("str",
          "// TODO(mech-item)",
          "// P2: FP bridge-rope scenery, pull/ignore routes only, no take")],
    70: [("regex",
           r"// TODO\(nav-mech\)\n\+ \[([^\n]*?-> sect305\n)\+ \{has_disc\(Camouflage\)\} \[([^\n]*?-> sect49\n)\+ \[([^\n]*?-> sect159\n)",
           "// P2: Medallion ->305 else Camo+Guardian ->49 else ->159 (exclusive priority)\n"
           "+ {special ? Medallion} [\\1"
           "+ {special ? Medallion == 0 and has_disc(Camouflage) and rank_guardian_plus() == 1} [\\2"
           "+ {special ? Medallion == 0 and (has_disc(Camouflage) == 0 or rank_guardian_plus() == 0)} [\\3")],
    73: [("regex",
           r"// TODO\(nav-mech\)\n\+ \[([^\n]*?-> sect283\n)\+ \[([^\n]*?-> sect325\n)",
           "// P2: Holy Flask (pack Flask) ->283 else ->325 (mandatory exclusive)\n"
           "+ {pack ? Flask} [\\1"
           "+ {pack ? Flask == 0} [\\2")],
    74: [("str",
          "~ end_section_healing(0)",
          "~ end_section_healing(0)\n"
          "// P2: sleep restore +1 END capped (morning, before travel)\n"
          "~ lw_end = lw_end + 1\n"
          "{ lw_end > lw_end_max:\n"
          "    ~ lw_end = lw_end_max\n"
          "}")],
    78: [("str",
          "// TODO(mech-meal)\n// TODO(mech-item)\n-> sect233",
          "// P2: Flask Backpack offer + must-eat w0 Wildlands camp (Hunting disabled)\n"
          "-> offer_pack(Flask) ->\n"
          "~ require_meal(0)\n"
          "~ check_death()\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "-> sect233")],
    79: [("str",
          "// TODO(mech-item)\n-> sect117",
          "// P2: crate 5+box, lit free, spares 1 slot each (stepper, Tinderbox first)\n"
          "-> offer_pack(Tinderbox) ->\n"
          "-> offer_b4_torches(5) ->\n"
          "-> sect117")],
    84: [("str",
          "// TODO(mech-item)\n-> sect273",
          "// P2: Scroll via offer_pack (DEVIATION: source Special->engine Pack; mandatory->offer, engine-untouched)\n"
          "-> offer_pack(Scroll) ->\n"
          "-> sect273")],
    91: [("str",
          "// TODO(mech-item)",
          "// P2: wall-torches group lit in-hand, no backpack take")],
    94: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)",
          "// P2: backpack loss clears B4 torches/tools\n"
          "~ b4_lose_backpack()\n"
          "**Lost Backpack and contents. Weapons: {weapons}. Gold: {gold}.**")],
    95: [("regex",
           r"\+ \[([^\n]*?)\*\* -> sect259\n\+ \[([^\n]*?)\*\* -> sect195\n",
           "// P2: Badge gate (chargen true, worn sleeve)\n"
           "+ [\\1** -> sect259\n"
           "+ {has_badge() == 1} [\\2** -> sect195\n")],
    102: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n{has_disc(Healing):",
          "// P2: loot 12GC + 2 Meals, Healing divert kept (gold+item resolved)\n"
          "-> take_gold(12) ->\n"
          "-> offer_meals(2) ->\n"
          "{has_disc(Healing):")],
    109: [("str",
          "~ end_section_healing(0)",
          "~ end_section_healing(0)\n"
          "// P2: +3GC+Dagger/Sword (trapdoor choices kept)\n"
          "-> take_gold(3) ->\n"
          "-> offer_weapon(Dagger) ->\n"
          "-> offer_weapon(Sword) ->")],
    117: [("str",
          "// P1: Torch+Tinderbox OR Firesphere->22 else RNT+3 SS/Track <=6->99 else->256 (boring silent)\n"
          "{ pack ? Torch and pack ? Tinderbox:\n"
          "    -> sect22\n"
          "}\n"
          "{ special ? Firesphere:\n"
          "    -> sect22\n"
          "}",
          "// P1: Torch+Tinderbox OR Firesphere->22 else RNT+3 SS/Track <=6->99 else->256 (boring silent)\n"
          "// P2: count-aware has_torch_tinder_or_fire (mirror-safe)\n"
          "{ has_torch_tinder_or_fire() == 1:\n"
          "    -> sect22\n"
          "}")],
    118: [("regex",
           r"// TODO\(mech-item\)\n// TODO\(nav-mech\)\n\+ \[([^\n]*?-> sect308\n)\+ \[([^\n]*?-> sect170\n)\+ \[([^\n]*?-> sect228\n)",
           "// P2: FP Whip (no gate/combat) + Iron Key (SilverKey) gates ->308 only; stairs free\n"
           "+ {pack ? SilverKey} [\\1"
           "+ [\\2"
           "+ [\\3")],
    119: [("str",
          "// TODO(mech-item)",
          "// P2: FP enemy-dagger lore, combat/rescue routes only, no player txn")],
    123: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)",
          "// P2: crate 6+box, lit free, spares 1 slot each (stepper, Tinderbox first)\n"
          "-> offer_pack(Tinderbox) ->\n"
          "-> offer_b4_torches(6) ->")],
    125: [("str",
          "// TODO(mech-item)\n-> combat(\"Tunnel Guard Leader\", 20, 30, 0, 0, 0) ->",
          "// P2: FP pre-combat (rope/portcullis trigger resolved; 3 sequential fights, no txn)\n"
          "-> combat(\"Tunnel Guard Leader\", 20, 30, 0, 0, 0) ->")],
    126: [("str",
          "// TODO(mech-meal)",
          "// P2: must-eat w1 roadside camp pre-RNT (Hunting valid)\n"
          "~ require_meal(1)\n"
          "~ check_death()\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}")],
    129: [("str",
          "// TODO(mech-meal)\n// TODO(1-link-other)",
          "// P2: must-eat w0 Mines (Hunting disabled explicit, 1-link cleared)\n"
          "~ require_meal(0)\n"
          "~ check_death()\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}")],
    133: [("str",
          "~ temp start_end = lw_end\n-> combat(\"Bandit Patrol\", 18, 35, 1, 0, 0) ->",
          "// P2: flawless-or-17 verified (start_end compare; evade->307/17 win->265/17)\n"
          "~ temp start_end = lw_end\n-> combat(\"Bandit Patrol\", 18, 35, 1, 0, 0) ->")],
    137: [("str",
          "// TODO(mech-item)\n-> sect12",
          "// P2: NPC Laumspur dressing +6 END capped, no Herbs grant/consume\n"
          "~ lw_end = lw_end + 6\n"
          "{ lw_end > lw_end_max:\n"
          "    ~ lw_end = lw_end_max\n"
          "}\n"
          "{\"\"}**Tended +6 END (now {lw_end}/{lw_end_max}).**\n"
          "-> sect12")],
    139: [("str",
          "// TODO(mech-meal)",
          "// P2: must-eat w1 valley pre-choices (Hunting valid, post-120)\n"
          "~ require_meal(1)\n"
          "~ check_death()\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}")],
    141: [("str",
          "// TODO(mech-meal)\n-> sect253",
          "// P2: must-eat w0 Wildlands night ride (Hunting disabled)\n"
          "~ require_meal(0)\n"
          "~ check_death()\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "-> sect253")],
    152: [("str",
          "// TODO(mech-item)",
          "// P2: +6GC+Sword+2 Meals+Brass Key (Key)\n"
          "-> take_gold(6) ->\n"
          "-> offer_weapon(Sword) ->\n"
          "-> offer_meals(2) ->\n"
          "-> offer_pack(Key) ->")],
    157: [("str",
          "-> sect309",
          "// P2: sleep restore +1 END capped\n"
          "~ lw_end = lw_end + 1\n"
          "{ lw_end > lw_end_max:\n"
          "    ~ lw_end = lw_end_max\n"
          "}\n"
          "-> sect309")],
    159: [("str",
          "-> sect204",
          "// P2: insects -2 END\n"
          "~ lw_end = lw_end - 2\n"
          "~ check_death()\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "-> sect204")],
    158: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)",
          "// P2: backpack loss clears B4 torches/tools\n"
          "~ b4_lose_backpack()\n"
          "**Lost Backpack and contents. Weapons: {weapons}. Gold: {gold}.**")],
    167: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)",
          "// P2: gain Backpack +1 Meal + Shovel 2-slot (service-tunnel climb)\n"
          "~ b4_gain_backpack()\n"
          "-> take_meals(1) ->\n"
          "-> offer_b4_shovel ->")],
    168: [("regex",
           r"// TODO\(mech-item\)\n\+ \[([^\n]*?-> sect34\n)\+ \[([^\n]*?-> sect85\n)",
           "// P2: Sommerswerd ->34 else ->85 (Firesphere persists, light FP)\n"
           "+ {has_sommerswerd() == 1} [\\1"
           "+ {has_sommerswerd() == 0} [\\2")],
    185: [("str",
          "// TODO(mech-meal)\n-> sect40",
          "// P2: must-eat w0 Mines (Hunting disabled explicit)\n"
          "~ require_meal(0)\n"
          "~ check_death()\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "-> sect40")],
    187: [("str",
          "// TODO(mech-item)\n-> sect164",
          "// P2: discard lit in-hand (unrecorded, no decrement)\n-> sect164")],
    188: [("str",
          "// TODO(mech-meal)\n-> sect233",
          "// P2: must-eat w0 Wildlands camp (Hunting disabled)\n"
          "~ require_meal(0)\n"
          "~ check_death()\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "-> sect233")],
    195: [("str",
          "// TODO(mech-gold)",
          "// P2: FP gold (free billet, no spend)")],
    199: [("str",
          "// TODO(mech-item)",
          "// P2: FP guard+rope scenery, sprint/attack routes only, no take")],
    200: [("regex",
           r"\+ \{has_disc\(Hunting\)\} \[([^\n]*?-> sect45\n)",
           "// P2: Hunting OR Gorn flag ->45 (fight/flee free)\n"
           "+ {has_disc(Hunting) or b4_visited_gorn_cove == 1} [\\1")],
    204: [("str",
          "// TODO(mech-meal)\n-> sect142",
          "// P2: must-eat w1 forest stream (Hunting valid, post-120)\n"
          "~ require_meal(1)\n"
          "~ check_death()\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "-> sect142")],
    213: [("str",
          "// TODO(mech-item)\n-> sect180",
          "// P2: Tinderbox+Torch1+Shovel/Pick 2-slot+Axe (Hourglass FP)\n"
          "-> offer_pack(Tinderbox) ->\n"
          "-> offer_b4_torches(1) ->\n"
          "-> offer_b4_shovel ->\n"
          "-> offer_b4_pick ->\n"
          "-> offer_weapon(Axe) ->\n"
          "-> sect180")],
    214: [("str",
          "// TODO(mech-item)",
          "// P2: torch FP (ore-sparkle assumes lit, no gate)")],
    218: [("str",
          "// TODO(mech-item)",
          "// P2: FP borrowed-bow kill then discard, linear, no txn")],
    222: [("str",
          "// TODO(mech-item)",
          "// P2: DVal Sword take (sets flag, upgrade if held)\n"
          "~ temp had_sword222 = 0\n"
          "{ weapons ? Sword:\n"
          "    ~ had_sword222 = 1\n"
          "}\n"
          "-> offer_weapon(Sword) ->\n"
          "{ had_sword222 == 1:\n"
          "    ~ b4_has_dval_sword = 1\n"
          "}\n"
          "{ had_sword222 == 0 and weapons ? Sword:\n"
          "    ~ b4_has_dval_sword = 1\n"
          "}")],
    223: [("str",
          "// TODO(mech-item)",
          "// P2: FP roof fight/evade choice (P1 evade-deferred kept), no item")],
    230: [("str",
          "// TODO(mech-item)",
          "// P2: +9GC+Sword/Dagger+2 Meals\n"
          "-> take_gold(9) ->\n"
          "-> offer_weapon(Sword) ->\n"
          "-> offer_weapon(Dagger) ->\n"
          "-> offer_meals(2) ->")],
    231: [("str",
          "// TODO(mech-item)",
          "// P2: +3GC+Sword+1 Meal\n"
          "-> take_gold(3) ->\n"
          "-> offer_weapon(Sword) ->\n"
          "-> offer_meals(1) ->")],
    246: [("regex",
           r"\+ \[([^\n]*?-> sect34\n)\+ \[([^\n]*?-> sect85\n)",
           "// P2: Sommerswerd ->34 else ->85 (mandatory exclusive; -8 kept)\n"
           "+ {has_sommerswerd() == 1} [\\1"
           "+ {has_sommerswerd() == 0} [\\2")],
    247: [("str",
          "// TODO(mech-meal)",
          "// P2: must-eat w1 roadside camp pre-RNT (Hunting valid)\n"
          "~ require_meal(1)\n"
          "~ check_death()\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}")],
    258: [("regex",
           r"// TODO\(nav-mech\)\n\+ \[([^\n]*?-> sect305\n)\+ \{has_disc\(Camouflage\)\} \[([^\n]*?-> sect49\n)\+ \[([^\n]*?-> sect159\n)",
           "// P2: Medallion ->305 else Camo+Guardian ->49 else ->159 (exclusive priority)\n"
           "+ {special ? Medallion} [\\1"
           "+ {special ? Medallion == 0 and has_disc(Camouflage) and rank_guardian_plus() == 1} [\\2"
           "+ {special ? Medallion == 0 and (has_disc(Camouflage) == 0 or rank_guardian_plus() == 0)} [\\3")],
    261: [("str",
          "// TODO(mech-item)",
          "// P2: +8GC+1 Meal (portcullis rope scenery, no item)\n"
          "-> take_gold(8) ->\n"
          "-> offer_meals(1) ->")],
    268: [("str",
          "// TODO(mech-item)",
          "// P2: +4GC+Spear/Broadsword+2 Meals+Iron/Brass Keys+Laumspur1\n"
          "-> take_gold(4) ->\n"
          "-> offer_weapon(Spear) ->\n"
          "-> offer_weapon(Broadsword) ->\n"
          "-> offer_meals(2) ->\n"
          "-> offer_pack(SilverKey) ->\n"
          "-> offer_pack(Key) ->\n"
          "-> offer_laumspur_potion_pickup(1) ->")],
    269: [("str",
          "// TODO(mech-meal)\n// TODO(mech-item)\n// TODO(1-link-other)",
          "// P2: Shovel 2-slot + must-eat w0 Mines (Hunting disabled explicit)\n"
          "-> offer_b4_shovel ->\n"
          "~ require_meal(0)\n"
          "~ check_death()\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}")],
    270: [("regex",
           r"// TODO\(nav-mech\)\n\+ \[([^\n]*?)\*\* -> sect29\n\+ \[([^\n]*?)\*\* -> sect168\n\+ \[([^\n]*?)\*\* -> sect246\n\+ \[([^\n]*?)\*\* -> sect183\n",
           "// P2: Torch+Tinderbox->29 gated, Firesphere->168 gated, dark gated neither, leave always\n"
           "+ {has_torch_tinder() == 1} [\\1** -> sect29\n"
           "+ {has_firesphere() == 1} [\\2** -> sect168\n"
           "+ {has_torch_tinder() == 0 and has_firesphere() == 0} [\\3** -> sect246\n"
           "+ [\\4** -> sect183\n")],
    271: [("str",
          "// TODO(mech-item)",
          "// P2: FP pick=RNT verb + rope scenery; RNT/Hunting+2 draft kept, no tool")],
    272: [("str", "// TODO(mech-gold)", "// P2: FP gold (intact, no loss/gain)"),
          ("str", "// TODO(mech-item)", "// P2: weapon loss below (after END, choice UI)"),
          ("str", "// TODO(1-link-other)", "// P2: weapon choice below"),
          ("str",
           "{lw_dead:\n    -> game_over\n}\n-> sect79",
           "{lw_dead:\n    -> game_over\n}\n"
           "// P2: lose 1 Weapon (choice if 2, END already -5; Sword clears DVal flag)\n"
           "{ LIST_COUNT(weapons) <= 1:\n"
           "    ~ remove_one_weapon()\n"
           "    { b4_has_dval_sword == 1 and not (weapons ? Sword):\n"
           "        ~ b4_has_dval_sword = 0\n"
           "    }\n"
           "    -> lost272\n"
           "}\n"
           "**Lose one Weapon. Weapons: {weapons}.**\n"
           "+ { weapons ? Axe } [Lose Axe] **Lose Axe** ->\n"
           "    ~ drop_weapon(Axe)\n"
           "    -> lost272\n"
           "+ { weapons ? Sword } [Lose Sword] **Lose Sword** ->\n"
           "    ~ drop_weapon(Sword)\n"
           "    ~ b4_has_dval_sword = 0\n"
           "    -> lost272\n"
           "+ { weapons ? Dagger } [Lose Dagger] **Lose Dagger** ->\n"
           "    ~ drop_weapon(Dagger)\n"
           "    -> lost272\n"
           "+ { weapons ? Mace } [Lose Mace] **Lose Mace** ->\n"
           "    ~ drop_weapon(Mace)\n"
           "    -> lost272\n"
           "+ { weapons ? Quarterstaff } [Lose Quarterstaff] **Lose Quarterstaff** ->\n"
           "    ~ drop_weapon(Quarterstaff)\n"
           "    -> lost272\n"
           "+ { weapons ? Spear } [Lose Spear] **Lose Spear** ->\n"
           "    ~ drop_weapon(Spear)\n"
           "    -> lost272\n"
           "+ { weapons ? Warhammer } [Lose Warhammer] **Lose Warhammer** ->\n"
           "    ~ drop_weapon(Warhammer)\n"
           "    -> lost272\n"
           "+ { weapons ? Broadsword } [Lose Broadsword] **Lose Broadsword** ->\n"
           "    ~ drop_weapon(Broadsword)\n"
           "    -> lost272\n"
           "+ { weapons ? BoneSword } [Lose BoneSword] **Lose BoneSword** ->\n"
           "    ~ drop_weapon(BoneSword)\n"
           "    -> lost272\n"
           "- (lost272)\n"
           "**Weapons now: {weapons}.**\n"
           "-> sect79")],
    274: [("regex",
           r"// TODO\(nav-mech\)\n\+ \[([^\n]*?-> sect283\n)\+ \[([^\n]*?-> sect325\n)",
           "// P2: Holy Flask (pack Flask) ->283 else ->325 (mandatory exclusive)\n"
           "+ {pack ? Flask} [\\1"
           "+ {pack ? Flask == 0} [\\2")],
    279: [("regex",
           r"// TODO\(mech-item\)\n\+ \[([^\n]*?-> sect327\n)\+ \[([^\n]*?-> sect289\n)",
           "// P2: DVal Sword flag ->327 else ->289 (no take/loss, FP item)\n"
           "+ {b4_has_dval_sword == 1} [\\1"
           "+ {b4_has_dval_sword == 0} [\\2")],
    280: [("str",
          "// TODO(mech-item)",
          "// P2: +3GC+Sword+1 Meal\n"
          "-> take_gold(3) ->\n"
          "-> offer_weapon(Sword) ->\n"
          "-> offer_meals(1) ->")],
    281: [("str",
          "// TODO(mech-item)\n-> sect185",
          "// P2: relight flavor (no Tinderbox check per text)\n-> sect185")],
    283: [("str",
          "// TODO(mech-item)\n~ lw_end = lw_end - 3",
          "// P2: Holy throw consumes Flask, -3 END, Barraka destroyed ->350\n"
          "~ pack -= Flask\n"
          "~ lw_end = lw_end - 3")],
    288: [("str",
          "// TODO(mech-item)",
          "// P2: wall-torches group lit in-hand, no backpack take")],
    302: [("regex",
           r"// TODO\(mech-gold\)\n// TODO\(mech-item\)\n// TODO\(1-link-other\)\n([^\n]*\n)-> sect131\n",
           "// P2: chest (2x Laumspur + Alether + Holy; gold plates refused, no gold) ->131\n"
           "\\1"
           "-> offer_laumspur_potion_pickup(2) ->\n"
           "-> offer_pack(AletherPotion) ->\n"
           "-> offer_pack(Flask) ->\n"
           "-> sect131\n")],
    305: [("str",
          "// TODO(mech-item)\n-> sect204\n",
          "// P2: medallion kept, no loss (FP marker cleared) ->204\n-> sect204\n")],
    315: [("str",
          "// TODO(mech-item)",
          "// P2: torch FP (props gallery assumes lit, no gate)")],
    318: [("regex",
           r"// TODO\(nav-mech\)\n\+ \[([^\n]*?-> sect279\n)\+ \[([^\n]*?-> sect57\n)",
           "// P2: Scroll (pack Scroll) ->279 else ->57 (mandatory exclusive)\n"
           "+ {pack ? Scroll} [\\1"
           "+ {pack ? Scroll == 0} [\\2")],
    322: [("str",
          "// TODO(mech-item)",
          "// P2: heal +2 capped + Pick/Shovel 2-slot each (hut tools, relight flavor)\n"
          "~ lw_end = lw_end + 2\n"
          "{ lw_end > lw_end_max:\n"
          "    ~ lw_end = lw_end_max\n"
          "}\n"
          "-> offer_b4_pick ->\n"
          "-> offer_b4_shovel ->")],
    323: [("str",
          "// TODO(mech-item)",
          "// P2: FP borrowed-bow + empty quiver + discard, linear, no txn")],
    324: [("str",
          "// TODO(mech-meal)",
          "// P2: must-eat w0 tavern pre-choices (indoors, Hunting n/a)\n"
          "~ require_meal(0)\n"
          "~ check_death()\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}")],
    327: [("str",
          "// TODO(mech-item)\n-> sect289\n",
          "// P2: return DVal Sword (erase + clear flag) ->289\n"
          "~ b4_has_dval_sword = 0\n"
          "~ drop_weapon(Sword)\n"
          "**Returned Sword. Weapons: {weapons}.**\n"
          "-> sect289\n")],
    336: [("str",
          "// TODO(mech-item)",
          "// P2: FP borrowed-bow glance then discard, linear, no txn")],
    339: [("str",
          "// TODO(mech-meal)\n-> sect233",
          "// P2: must-eat w0 Wildlands camp (Hunting disabled)\n"
          "~ require_meal(0)\n"
          "~ check_death()\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "-> sect233")],
    342: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)",
          "// P2: backpack loss clears B4 torches/tools\n"
          "~ b4_lose_backpack()\n"
          "**Lost Backpack and contents. Weapons: {weapons}. Gold: {gold}.**")],
    350: [("str",
          "// TODO(mech-item)\n",
          "// P2: Vashna Dagger take (rules flag, win; torch FP NPC cavalry)\n"
          "~ b4_has_vashna_dagger = 1\n"
          "{\"\"}**Took Vashna Dagger (Special).**\n")],
}


# Dec 11: shared-draft <ul> list paras (draft.py __list__) add new TODO
# categories at list sects (detect_flags over li text). Consume each with a
# neutral marker op: list prose is now printed by draft, txns unchanged
# (all pre-list coding kept; no new txn at these sects for these cats).
PATCHES.setdefault(2, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(12, []).append(("str", "// TODO(mech-item)\n", "// P2: source list printed by shared draft Dec 11 (mech-item marker from list items; no new txn)\n"))
PATCHES.setdefault(109, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(152, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(230, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(231, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(261, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(268, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(280, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))

def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 04 first")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    report_missing(PATCHES, set(patched) | set(skipped), errors)
    print(f"p2: patched={len(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p2: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    p3 = set()
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _, spans = split_knots(text)
        for sid, s, e in spans:
            if "// P3:" in text[s:e] or "(P3:" in text[s:e]:
                p3.add(sid)
    print(f"p2: P3-deferred: {sorted(p3)}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
