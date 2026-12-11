#!/usr/bin/env python3
"""P2 gates+bulk enrichment for Book 7 draft (idempotent, stdlib only).

Clears all 90 TODOs (mech-item51/mech-gold14/nav-mech12/1-link-other5/
evade-deferred6/mech-meal1/trailing1): Magnakai-10 declinable gates,
Lorestone/Doomstone flow, light-gates, weapon strip/restore, Fireseeds/
Lantern/Sabito/Adgana/Laumspur+8/Amulet/Power-key/Mace+5, gold/item/nav/
meal/losses, evade-deferred Bow gates, puzzles 100/306, sect1 split,
250 nodigit fix, 335 footnote guard (doc-only). Section numbers, stat
numbers and Ink code templates only. Match patterns avoid prose (regex
for generated labels, Ink code context + divert targets + TODO comments).

Requires book07/rules.ink P2 extensions (pack multi-slot + b7_weapons_
total/light/stash/restore/helmet/waistcoat + b7_offer_* + P2 VARs) before
inklecate. Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards
it later in the pipeline.

Idempotent: knots already containing a `// P2:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). CHUNKS book-driven from book.json.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths, read_text, write_text, split_knots
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK07 = HERE.parent
FULL = BOOK07 / "build" / "full"
CHUNKS = book_paths(BOOK07).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"

# Each op: ("str", old, new) exact-once, or ("regex", pattern, repl) once.
# New text carries a `// P2:` marker comment (mechanics note, no prose).
PATCHES = {
    1: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: gold FP (purse lore, P4 kit) + Power-key grant (Special pocket)\n"
          "~ b7_has_power_key = 1\n"
          "**Took Power-key (Special).**\n")],
    5: [("str",
          "// TODO(mech-meal)\n-> sect293",
          "// P2: eat-or--3 (Hunt N/A indoors; Alether/heal suite P3)\n"
          "~ temp ate5 = require_meal(0)\n"
          "{ ate5 == 1:\n"
          "    **Sustained. Meals: {meals}.**\n"
          "}\n"
          "{ ate5 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "-> sect293")],
    7: [("str",
          "// TODO(mech-item)\n-> sect301",
          "// P2: Quiver arrows lost (nest fall)\n"
          "~ b7_arrows = 0\n"
          "**Arrows lost. Arrows: {b7_arrows}.**\n"
          "-> sect301")],
    10: [("str",
          "// TODO(mech-item)\n-> sect170",
          "// P2: consume 1 Fireseed\n"
          "~ b7_fireseeds = b7_fireseeds - 1\n"
          "{ b7_fireseeds < 0:\n"
          "    ~ b7_fireseeds = 0\n"
          "}\n"
          "**Threw Fireseed. Left: {b7_fireseeds}.**\n"
          "-> sect170")],
    11: [("regex",
          r"\+ \[[^\n]*?-> sect306\n",
          "// P2: Path gate 306 (dial puzzle; forced cascade, 329 fallback open)\n"
          "+ {b7_has_disc(Pathsmanship)} [The Magnakai Discipline of Pathsmanship.] **The Magnakai Discipline of Pathsmanship.** -> sect306\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect167\n",
          "// P2: Div gate 167 (forced cascade)\n"
          "+ {b7_has_disc(Divination)} [The Magnakai Discipline of Divination.] **The Magnakai Discipline of Divination.** -> sect167\n")],
    12: [("str",
          "// TODO(mech-gold)\n",
          "// P2: gold FP (ransom lore, no txn)\n")],
    13: [("regex",
          r"\+ \[[^\n]*?-> sect180\n",
          "// P2: Animal/Psi gate 180 (306-answer target stays reachable via 285 fallback)\n"
          "+ {b7_has_disc(AnimalControl) or b7_has_disc(PsiSurge)} [The Magnakai Discipline of Animal Control or Psi-surge.] **The Magnakai Discipline of Animal Control or Psi-surge.** -> sect180\n")],
    15: [("str",
          "// TODO(mech-item)\n-> sect90",
          "// P2: restore stashed arms + Laumspur8 jar + Amulet offers\n"
          "~ temp restored15 = b7_restore_weapons()\n"
          "{ restored15 == 1:\n"
          "    **Recovered confiscated arms. Weapons: {weapons}.**\n"
          "}\n"
          "-> b7_offer_laumspur8 ->\n"
          "-> b7_offer_amulet ->\n"
          "-> sect90")],
    16: [("regex",
          r"\+ \[[^\n]*?-> sect61\n",
          "// P2: light-gate 61 incl Firesphere (draft label omits; forced, declinable-open)\n"
          "+ {b7_has_light() == 1} [A Lantern, or a Torch and Tinderbox (Firesphere also serves).] **A Lantern, or a Torch and Tinderbox (Firesphere also serves).** -> sect61\n"),
         ("str",
          "// TODO(nav-mech)\n",
          "")],
    20: [("str",
          "// TODO(mech-gold)\n",
          "// P2: gold FP (cell key, no txn)\n")],
    24: [("str",
          "// TODO(mech-gold)\n",
          "// P2: gold FP (throne lore; Lorestone taken at 42/138 legs)\n")],
    27: [("str",
          "**Oudakon: COMBAT SKILL 20 ENDURANCE 29**\n// P1: -3 R1-3 unless Hunt (Psi-screen->38 win->5)",
          "**Oudakon: COMBAT SKILL 20 ENDURANCE 29**\n"
          "// P2: Psi-screen pre-combat gate (declinable; P1 post-combat choice removed below)\n"
          "+ { b7_has_disc(PsiScreen) } [Use Psi-screen.] **Use Psi-screen.** -> sect38\n"
          "// P1: -3 R1-3 unless Hunt (Psi-screen->38 win->5)"),
         ("str",
          "~ temp delta27 = -3\n{ b7_has_disc(Huntmastery):\n    ~ delta27 = 0\n}",
          "~ temp delta27 = -3\n"
          "{ b7_has_disc(Huntmastery):\n"
          "    ~ delta27 = 0\n"
          "}\n"
          "// P2: Jewelled Mace +5 (B5 fn import, possession-gated)\n"
          "{ b7_has_jewelled_mace == 1:\n"
          "    ~ delta27 = delta27 + 5\n"
          "}"),
         ("str",
          "+ [The Magnakai Discipline of Psi-screen.] **The Magnakai Discipline of Psi-screen.** -> sect38\n+ [Win the combat.] **Win the combat.** -> sect5",
          "// P2: post-combat Psi choice removed (pre-combat gate above)\n-> sect5")],
    31: [("str",
          "// TODO(mech-item)\n",
          "// P2: Skeleton Key + Parchment grants (Special pocket) + Bow gate 266\n"
          "~ b7_has_skeleton_key = 1\n"
          "~ b7_has_parchment = 1\n"
          "**Took Skeleton Key + Parchment (Special).**\n"),
         ("regex",
          r"\+ \[Use it\.\] \*\*Use it\.\*\* -> sect266\n",
          "+ {b7_bow_held() == 1} [Use it.] **Use it.** -> sect266\n")],
    32: [("str",
          "// TODO(mech-item)\n-> sect172",
          "// P2: weapon torn from hand (auto-drop, choice simplified)\n"
          "~ temp _w32 = remove_one_weapon()\n"
          "{ _w32 == 1:\n"
          "    **Weapon lost. Weapons: {weapons}.**\n"
          "}\n"
          "{ _w32 == 0:\n"
          "    **No weapon to lose (bare hands).**\n"
          "}\n"
          "-> sect172")],
    34: [("regex",
          r"\+ \[[^\n]*?-> sect86\n",
          "// P2: Invis gate 86 (100-answer target stays reachable via 233 fallback)\n"
          "+ {b7_has_disc(Invisibility)} [The Magnakai Discipline of Invisibility.] **The Magnakai Discipline of Invisibility.** -> sect86\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect130\n",
          "// P2: Animal+Primate gate 130\n"
          "+ {b7_has_disc(AnimalControl) and b7_is_primate() == 1} [The Magnakai Discipline of Animal Control and have reached the Kai rank of Primate.] **The Magnakai Discipline of Animal Control and have reached the Kai rank of Primate.** -> sect130\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect347\n",
          "// P2: Whistle gate 347\n"
          "+ {b7_has_whistle == 1} [A Silver Whistle.] **A Silver Whistle.** -> sect347\n")],
    40: [("str",
          "// TODO(mech-item)\n",
          "// P2: no loot (alarm fight; win_branch P1)\n")],
    42: [("str",
          "// TODO(mech-item)\n",
          "// P2: Sommerswerd gate 174 (forced; -3 P0)\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect174\n",
          "+ {has_sommerswerd() == 1} [The Sommerswerd.] **The Sommerswerd.** -> sect174\n")],
    43: [("str",
          "// TODO(mech-item)\n-> sect323",
          "// P2: Blue Pills identify to Sabito (same Backpack slot; fresh grant if room)\n"
          "{ b7_has_bluepills == 1:\n"
          "    ~ b7_has_bluepills = 0\n"
          "    ~ b7_has_sabito = 1\n"
          "    **Identified: Sabito (Backpack).**\n"
          "}\n"
          "{ b7_has_bluepills == 0 and b7_has_sabito == 0 and has_backpack == 1 and pack_used() < 8:\n"
          "    ~ b7_has_sabito = 1\n"
          "    **Took Sabito (Backpack).**\n"
          "}\n"
          "{ b7_has_bluepills == 0 and b7_has_sabito == 0 and (has_backpack == 0 or pack_used() >= 8):\n"
          "    **No room for Sabito (pack full).**\n"
          "}\n"
          "-> sect323")],
    46: [("regex",
          r"\+ \[[^\n]*?-> sect2\n",
          "// P2: Invis/Path/Div gate 2 (declinable; draft label omits Invis, relabelled)\n"
          "+ {b7_has_disc(Invisibility) or b7_has_disc(Pathsmanship) or b7_has_disc(Divination)} [Use Magnakai sense (Invisibility, Pathsmanship, or Divination).] **Use Magnakai sense (Invisibility, Pathsmanship, or Divination).** -> sect2\n"),
         ("str",
          "// TODO(mech-item)\n",
          "")],
    53: [("regex",
          r"\+ \[[^\n]*?-> sect157\n",
          "// P2: Fireseed gate 157 (pillars 103 attack 136 open)\n"
          "+ {b7_fireseeds > 0} [Throw it at the plinth.] **Throw it at the plinth.** -> sect157\n")],
    55: [("str",
          "// TODO(mech-gold)\n",
          "// P2: gold FP (hall lore, no txn; RNT P1)\n")],
    56: [("str",
          "+ [Identify the herbs.] **Identify the herbs.** -> sect129",
          "// P2: loot Bow/Quiver+4/Meals4/Wine/Axe/Spear + Curing gate 129 (herbs identified at 129)\n"
          "-> b7_offer_bow ->\n"
          "+ { b7_has_quiver == 0 } [Take Quiver +4.] **Take Quiver +4.** ->\n"
          "    ~ b7_has_quiver = 1\n"
          "    ~ b7_arrows = b7_arrows + 4\n"
          "    **Took Quiver +4 Arrows. Arrows: {b7_arrows}.**\n"
          "    -> s56after\n"
          "+ { b7_has_quiver == 1 } [Take 4 Arrows.] **Take 4 Arrows.** ->\n"
          "    ~ b7_arrows = b7_arrows + 4\n"
          "    **Took 4 Arrows. Arrows: {b7_arrows}.**\n"
          "    -> s56after\n"
          "+ [Leave Quiver.] **Leave Quiver.** -> s56after\n"
          "- (s56after)\n"
          "-> offer_meals(4) ->\n"
          "-> b7_offer_wine ->\n"
          "-> b7_offer_weapon(Axe) ->\n"
          "-> b7_offer_weapon(Spear) ->\n"
          "+ {b7_has_disc(Curing)} [Identify the herbs.] **Identify the herbs.** -> sect129")],
    57: [("str",
          "// TODO(mech-item)\n",
          "// P2: sense text, no txn (3-way nav kept)\n")],
    68: [("regex",
          r"\+ \[[^\n]*?-> sect124\n",
          "// P2: Nexus gate 124 (declinable)\n"
          "+ {b7_has_disc(Nexus)} [The Magnakai Discipline of Nexus.] **The Magnakai Discipline of Nexus.** -> sect124\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect182\n",
          "// P2: Rope gate 182 (declinable wish)\n"
          "+ {pack ? Rope} [Try to lasso the sword (Rope).] **Try to lasso the sword (Rope).** -> sect182\n"),
         ("str",
          "// TODO(nav-mech)\n",
          "")],
    73: [("str",
          "// TODO(mech-item)\n-> sect11",
          "// P2: Diamond take + note 123\n"
          "-> take_special(Diamond) ->\n"
          "~ b7_knows_123 = 1\n"
          "**Noted 123.**\n"
          "-> sect11")],
    75: [("str",
          "// TODO(mech-item)\n",
          "// P2: no loot (graze flavor; win_branch P1)\n")],
    79: [("regex",
          r"\+ \[[^\n]*?-> sect328\n",
          "// P2: Bow gate 328 (held; arrows 0-safe at RNT) + evade leg 241 open\n"
          "+ {b7_bow_held() == 1} [Try to kill all three with your Bow.] **Try to kill all three with your Bow.** -> sect328\n"),
         ("str",
          "// TODO(evade-deferred)\n",
          "")],
    80: [("str",
          "// TODO(mech-item)\n-> sect55",
          "// P2: loot Spear/Sword/Axe/Dagger/Mace + 6GC (Short Sword -> Sword)\n"
          "-> b7_offer_weapon(Spear) ->\n"
          "-> b7_offer_weapon(Sword) ->\n"
          "-> b7_offer_weapon(Axe) ->\n"
          "-> b7_offer_weapon(Dagger) ->\n"
          "-> b7_offer_weapon(Mace) ->\n"
          "-> take_gold(6) ->\n"
          "-> sect55")],
    87: [("str",
          "// TODO(mech-item)\n",
          "// P2: Backpack-grab flavor, no txn (nav 268/299 kept)\n")],
    88: [("regex",
          r"\+ \[[^\n]*?-> sect72\n",
          "// P2: Nexus gate 72 (declinable; -2 P0; evade leg 320 open)\n"
          "+ {b7_has_disc(Nexus)} [The Magnakai Discipline of Nexus.] **The Magnakai Discipline of Nexus.** -> sect72\n"),
         ("str",
          "// TODO(evade-deferred)\n",
          "")],
    93: [("str",
          "// TODO(mech-item)\n",
          "// P2: no loot (strands fight; immune-4 P1)\n")],
    95: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: 3-way nav kept (evade leg 87 open, no gates)\n")],
    96: [("str",
          "// TODO(mech-item)\n",
          "// P2: sheathed flavor (take at 224; nav 48/176 kept)\n")],
    97: [("regex",
          r"\+ \[[^\n]*?-> sect10\n",
          "// P2: Fireseed gate 10 (audit P1; neither 331 fallback open)\n"
          "+ {b7_fireseeds > 0} [Any Fireseeds.] **Any Fireseeds.** -> sect10\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect317\n",
          "// P2: Sword gate 317\n"
          "+ {has_sommerswerd() == 1} [The Sommerswerd.] **The Sommerswerd.** -> sect317\n")],
    100: [("str",
          "// TODO(1-link-other)\nIf you cannot answer the Zakhan’s riddle.\n-> sect270",
          "// P2: riddle S3/D4 -> 34 (fn5); wrong answers retry in-knot, give-up -> 270 (no softlock)\n"
          "+ [Answer 34.] **Answer 34.** -> sect34\n"
          "+ [Answer 33.] **Answer 33.** -> wrong100\n"
          "+ [Answer 43.] **Answer 43.** -> wrong100\n"
          "+ [Answer 44.] **Answer 44.** -> wrong100\n"
          "+ [Cannot answer.] **Cannot answer.** -> sect270\n"
          "- (wrong100)\n"
          "**Wrong answer. Think again.**\n"
          "-> sect100")],
    103: [("str",
          "// TODO(1-link-other)\nIf you are still alive.\n~ lw_end = lw_end - 8",
          "// P2: Nexus -6 else -8 (was flat -8)\n"
          "If you are still alive.\n"
          "~ temp dmg103 = 8\n"
          "{ b7_has_disc(Nexus):\n"
          "    ~ dmg103 = 6\n"
          "}\n"
          "~ lw_end = lw_end - dmg103")],
    105: [("str",
          "// TODO(mech-item)\n",
          "// P2: intel only (Doomstone-must-destroy-first + jetty cache; no txn)\n")],
    107: [("regex",
          r"\+ \[[^\n]*?-> sect26\n",
          "// P2: sword gate 26 (Sword or Sword-Special)\n"
          "+ {weapons ? Sword or has_sommerswerd() == 1} [Try to cut your way out of the bubble.] **Try to cut your way out of the bubble.** -> sect26\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect51\n",
          "// P2: burn gate 51 (Torch+Tinderbox or Lantern)\n"
          "+ {(pack ? Torch and pack ? Tinderbox) or b7_has_lantern == 1} [Try to burn your way free.] **Try to burn your way free.** -> sect51\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect145\n",
          "// P2: Firesphere gate 145 (none 292 open; -6 P0)\n"
          "+ {special ? Firesphere} [A Kalte Firesphere.] **A Kalte Firesphere.** -> sect145\n"),
         ("str",
          "// TODO(nav-mech)\n",
          "")],
    111: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: gold FP (kept purse, no txn) + Div/Psi gate 68 (sword at 224)\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect68\n",
          "+ {b7_has_disc(Divination) or b7_has_disc(PsiScreen)} [The Magnakai Discipline of Divination or Psi-screen.] **The Magnakai Discipline of Divination or Psi-screen.** -> sect68\n")],
    122: [("str",
          "// TODO(mech-item)\n-> sect350",
          "// P2: Backpack + all contents torn away\n"
          "~ pack = ()\n"
          "~ meals = 0\n"
          "~ has_backpack = 0\n"
          "~ b7_has_lantern = 0\n"
          "~ b7_has_wine = 0\n"
          "~ b7_has_water = 0\n"
          "~ b7_has_sabito = 0\n"
          "~ b7_has_bluepills = 0\n"
          "~ b7_has_blanket = 0\n"
          "~ b7_has_robe = 0\n"
          "~ b7_has_towel = 0\n"
          "~ b7_laumspur8 = 0\n"
          "~ laumspur = 0\n"
          "~ healing_potion = 0\n"
          "~ laumspur_potion = 0\n"
          "**Backpack lost with all contents.**\n"
          "-> sect350")],
    129: [("str",
          "// TODO(mech-item)\n",
          "// P2: Adgana VAR accounting P1-kept (pocket dose, no Backpack slot)\n")],
    131: [("str",
          "// TODO(mech-item)\n-> sect27",
          "// P2: lose 1 Weapon (choice simplified) + 1 Backpack item (2nd-item simplified)\n"
          "~ temp _w131 = remove_one_weapon()\n"
          "{ _w131 == 1:\n"
          "    **Weapon lost. Weapons: {weapons}.**\n"
          "}\n"
          "~ temp _p131 = remove_one_pack_item()\n"
          "{ _p131 == 1:\n"
          "    **Backpack item lost. Pack: {pack}.**\n"
          "}\n"
          "-> sect27")],
    137: [("str",
          "+ [Attack the snake.] **Attack the snake.** -> sect219",
          "// P2: Quiver arrows lost in fall (fn7)\n"
          "~ b7_arrows = 0\n"
          "**Arrows lost. Arrows: {b7_arrows}.**\n"
          "+ [Attack the snake.] **Attack the snake.** -> sect219")],
    138: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: gold FP (throne lore) + Lorestone take + Doomstone destroyed (both legs)\n"
          "~ b7_has_lorestone = 1\n"
          "~ b7_doomstone_destroyed = 1\n"
          "**Took Lorestone of Herdos (Special). Doomstone destroyed.**\n")],
    143: [("regex",
          r"\+ \[[^\n]*?-> sect10\n",
          "// P2: Fireseed gate 10 (neither 331 fallback open)\n"
          "+ {b7_fireseeds > 0} [Any Fireseeds.] **Any Fireseeds.** -> sect10\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect317\n",
          "// P2: Sword gate 317\n"
          "+ {has_sommerswerd() == 1} [The Sommerswerd.] **The Sommerswerd.** -> sect317\n")],
    145: [("regex",
          r"\+ \[[^\n]*?-> sect39\n",
          "// P2: Psi/Div gate 39 (forced 2-way; Firesphere use, not consumed)\n"
          "+ {b7_has_disc(PsiScreen) or b7_has_disc(Divination)} [The Magnakai Discipline of Psi-screen or Divination.] **The Magnakai Discipline of Psi-screen or Divination.** -> sect39\n"),
         ("str",
          "// TODO(mech-item)\n",
          "")],
    148: [("str",
          "// TODO(mech-item)\n",
          "// P2: nest loot Mace/Sword/Dagger + Waistcoat/Helmet +2 + Blanket/Wine/Laumspur4 (Helmet excl Silver Helm; RNT P1)\n"
          "-> b7_offer_weapon(Mace) ->\n"
          "-> b7_offer_weapon(Sword) ->\n"
          "-> b7_offer_weapon(Dagger) ->\n"
          "-> b7_offer_waistcoat ->\n"
          "-> b7_offer_helmet ->\n"
          "-> b7_offer_blanket ->\n"
          "-> b7_offer_wine ->\n"
          "-> offer_laumspur_potion_pickup(1) ->\n")],
    149: [("str",
          "// TODO(mech-item)\n",
          "// P2: Lorestone take + Doomstone destroyed (both legs)\n"
          "~ b7_has_lorestone = 1\n"
          "~ b7_doomstone_destroyed = 1\n"
          "**Took Lorestone of Herdos (Special). Doomstone destroyed.**\n")],
    150: [("regex",
          r"\+ \[[^\n]*?-> sect255\n",
          "// P2: Nexus gate 255 (declinable wish)\n"
          "+ {b7_has_disc(Nexus)} [Use it.] **Use it.** -> sect255\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect310\n",
          "// P2: Rope gate 310 (neither 211 open)\n"
          "+ {pack ? Rope} [A Rope.] **A Rope.** -> sect310\n"),
         ("str",
          "// TODO(nav-mech)\n",
          "")],
    154: [("regex",
          r"\+ \[[^\n]*?-> sect310\n",
          "// P2: Rope gate 310 (forced; -3 P0)\n"
          "+ {pack ? Rope} [A Rope.] **A Rope.** -> sect310\n"),
         ("str",
          "// TODO(nav-mech)\n",
          "")],
    157: [("str",
          "+ [Stand back and wait for the flames to die down.] **Stand back and wait for the flames to die down.** -> sect128",
          "// P2: consume 1 Fireseed (plinth throw)\n"
          "~ b7_fireseeds = b7_fireseeds - 1\n"
          "{ b7_fireseeds < 0:\n"
          "    ~ b7_fireseeds = 0\n"
          "}\n"
          "**Threw Fireseed. Left: {b7_fireseeds}.**\n"
          "+ [Stand back and wait for the flames to die down.] **Stand back and wait for the flames to die down.** -> sect128")],
    158: [("str",
          "// TODO(mech-item)\n",
          "// P2: lose all Meals + 2 Backpack items (choice simplified)\n"
          "~ meals = 0\n"
          "~ temp _p158a = remove_one_pack_item()\n"
          "~ temp _p158b = remove_one_pack_item()\n"
          "**Meals ruined; 2 Backpack items lost. Meals: {meals}. Pack: {pack}.**\n")],
    165: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: gold FP (throne lore) + Sommerswerd gate 335 (forced)\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect335\n",
          "+ {has_sommerswerd() == 1} [The Sommerswerd.] **The Sommerswerd.** -> sect335\n")],
    168: [("regex",
          r"\+ \[[^\n]*?-> sect32\n",
          "// P2: Sword/Spear gate 32 (forced)\n"
          "+ {weapons ? Sword or weapons ? Spear or has_sommerswerd() == 1} [A Sword or a Spear.] **A Sword or a Spear.** -> sect32\n"),
         ("str",
          "// TODO(nav-mech)\n",
          "")],
    178: [("str",
          "**Hactaraton Brood: COMBAT SKILL 15 ENDURANCE 28**\n// P1: venom x2 unless Curing (Use-it->191 P2, win->346)",
          "**Hactaraton Brood: COMBAT SKILL 15 ENDURANCE 28**\n"
          "// P2: Fireseed pre-combat gate (declinable; consume at 191)\n"
          "+ { b7_fireseeds > 0 } [Use a Fireseed.] **Use a Fireseed.** -> sect191\n"
          "// P1: venom x2 unless Curing (Use-it->191 P2, win->346)"),
         ("str",
          "+ [Use it.] **Use it.** -> sect191\n+ [Win the combat.] **Win the combat.** -> sect346",
          "// P2: post-combat Fireseed choice removed (pre-combat gate above)\n-> sect346")],
    181: [("regex",
          r"\+ \[[^\n]*?-> sect206\n",
          "// P2: Bow gate 206 (declinable wish)\n"
          "+ {b7_bow_held() == 1} [Fire at the guards before they react to your presence.] **Fire at the guards before they react to your presence.** -> sect206\n"),
         ("str",
          "// TODO(mech-item)\n",
          "")],
    182: [("str",
          "// TODO(mech-item)\n",
          "// P2: rope-hauled Sword take (Rope kept)\n-> b7_offer_weapon(Sword) ->\n")],
    183: [("str",
          "// TODO(mech-item)\n",
          "// P2: note 123 (nav 127/277 kept)\n~ b7_knows_123 = 1\n**Noted 123.**\n")],
    186: [("str",
          "// TODO(mech-item)\n",
          "// P2: Spear offer + Silver Whistle grant (Special)\n"
          "-> b7_offer_weapon(Spear) ->\n"
          "~ b7_has_whistle = 1\n"
          "**Took Silver Whistle (Special).**\n")],
    190: [("str",
          "// TODO(mech-item)\n-> sect41",
          "// P2: psychic cost -2\n"
          "~ lw_end = lw_end - 2\n"
          "~ check_death()\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "-> sect41")],
    191: [("str",
          "More noises echo from the chamber. This time it is the chinking of armour and weapons.\n-> sect346",
          "More noises echo from the chamber. This time it is the chinking of armour and weapons.\n"
          "// P2: consume 1 Fireseed (brood scatter)\n"
          "~ b7_fireseeds = b7_fireseeds - 1\n"
          "{ b7_fireseeds < 0:\n"
          "    ~ b7_fireseeds = 0\n"
          "}\n"
          "**Threw Fireseed. Left: {b7_fireseeds}.**\n"
          "-> sect346")],
    196: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: missed Arrow lost (0-safe) + nav 342/16 kept (pre-branch evade)\n"
          "~ temp fired196 = b7_use_arrow()\n"
          "{ fired196 == 1:\n"
          "    **Arrow lost. Arrows: {b7_arrows}.**\n"
          "}\n")],
    197: [("str",
          "// TODO(mech-item)\n",
          "// P2: Bow gate 266 (declinable; draft label kept)\n"),
         ("regex",
          r"\+ \[Use it\.\] \*\*Use it\.\*\* -> sect266\n",
          "+ {b7_bow_held() == 1} [Use it.] **Use it.** -> sect266\n")],
    199: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: +6GC + Rope + Red Robe offers (weapons unusable)\n"
          "-> take_gold(6) ->\n"
          "-> offer_pack(Rope) ->\n"
          "-> b7_offer_robe ->\n")],
    203: [("str",
          "// TODO(mech-item)\n",
          "// P2: rope-serpent nav kept (325 dive / 76 defend; no txn)\n")],
    208: [("regex",
          r"\+ \[[^\n]*?-> sect310\n",
          "// P2: Rope gate 310\n"
          "+ {pack ? Rope} [A Rope.] **A Rope.** -> sect310\n"),
         ("str",
          "// TODO(nav-mech)\n",
          "")],
    220: [("str",
          "// TODO(mech-gold)\n",
          "// P2: gold FP (statue lore) + Axe/Dagger offers\n"
          "-> b7_offer_weapon(Axe) ->\n"
          "-> b7_offer_weapon(Dagger) ->\n")],
    224: [("str",
          "+ [Pick up the sword.] **Pick up the sword.** -> sect96",
          "// P2: vault Sword take (pickup route 96; tunnels decline)\n"
          "-> b7_offer_weapon(Sword) ->\n"
          "+ [Pick up the sword.] **Pick up the sword.** -> sect96")],
    226: [("regex",
          r"\+ \[[^\n]*?-> sect157\n",
          "// P2: Fireseed gate 157 (attack 116 skirt 302 open)\n"
          "+ {b7_fireseeds > 0} [Throw it at the plinth.] **Throw it at the plinth.** -> sect157\n")],
    227: [("str",
          "// TODO(mech-item)\n",
          "// P2: loot Meal1/Rope/Blanket/Dagger/BluePills/Water/Power-key + Curing gate 43\n"
          "-> offer_meals(1) ->\n"
          "-> offer_pack(Rope) ->\n"
          "-> b7_offer_blanket ->\n"
          "-> b7_offer_weapon(Dagger) ->\n"
          "-> b7_offer_bluepills ->\n"
          "-> b7_offer_water ->\n"
          "-> b7_offer_power_key ->\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect43\n",
          "+ {b7_has_disc(Curing)} [Identify the nature of the Blue Pills.] **Identify the nature of the Blue Pills.** -> sect43\n")],
    232: [("regex",
          r"\+ \[[^\n]*?-> sect152\n",
          "// P2: entry Arrow spent (hit) + re-fire gate 152 needs Arrow (evade 241 open)\n"
          "~ temp fired232 = b7_use_arrow()\n"
          "{ fired232 == 1:\n"
          "    **Arrow spent. Arrows: {b7_arrows}.**\n"
          "}\n"
          "+ {b7_bow_held() == 1 and b7_arrows > 0} [Draw another Arrow and fire again.] **Draw another Arrow and fire again.** -> sect152\n"),
         ("str",
          "// TODO(evade-deferred)\n",
          "")],
    237: [("str",
          "// TODO(mech-item)\n",
          "// P2: death (Backpack-jam flavor; game_over kept)\n")],
    238: [("str",
          "// TODO(mech-item)\n-> sect55",
          "// P2: loot Axe/Sword/Dagger + 2GC (Short Sword -> Sword)\n"
          "-> b7_offer_weapon(Axe) ->\n"
          "-> b7_offer_weapon(Sword) ->\n"
          "-> b7_offer_weapon(Dagger) ->\n"
          "-> take_gold(2) ->\n"
          "-> sect55")],
    250: [("str",
          "+ [The Magnakai Discipline of Pathsmanship or Divination.] **The Magnakai Discipline of Pathsmanship or Divination.** -> sect338",
          "// P2: Lorestone restore-to-full + Path/Div gate 338 (nodigit fix)\n"
          "~ b7_has_lorestone = 1\n"
          "~ lw_end = lw_end_max\n"
          "**Restored to {lw_end}/{lw_end_max}.**\n"
          "+ {b7_has_disc(Pathsmanship) or b7_has_disc(Divination)} [The Magnakai Discipline of Pathsmanship or Divination.] **The Magnakai Discipline of Pathsmanship or Divination.** -> sect338")],
    253: [("str",
          "// TODO(mech-item)\n// P1: ev-any verified (ev->277 win->141)",
          "// P2: bow-shot graze consumes 1 Arrow (0-safe) + P1 ev-any kept\n"
          "~ temp fired253 = b7_use_arrow()\n"
          "{ fired253 == 1:\n"
          "    **Fired 1 Arrow. Arrows: {b7_arrows}.**\n"
          "}\n"
          "// P1: ev-any verified (ev->277 win->141)")],
    258: [("regex",
          r"\+ \[[^\n]*?-> sect289\n",
          "// P2: light-gate 289 incl Firesphere (draft label omits; dark 277 / retreat 30 open)\n"
          "+ {b7_has_light() == 1} [A Lantern, or a Torch and Tinderbox (Firesphere also serves).] **A Lantern, or a Torch and Tinderbox (Firesphere also serves).** -> sect289\n"),
         ("str",
          "// TODO(nav-mech)\n",
          "")],
    261: [("regex",
          r"\+ \[[^\n]*?-> sect18\n",
          "// P2: Wine/Water gate 18 (forced)\n"
          "+ {b7_has_wine == 1 or b7_has_water == 1} [A Flask of Wine or a Bottle of Water.] **A Flask of Wine or a Bottle of Water.** -> sect18\n"),
         ("str",
          "// TODO(nav-mech)\n",
          "")],
    262: [("str",
          "// TODO(mech-item)\n",
          "// P2: Short Sword offer + Shield take/leave (Special +2; Short -> Sword)\n"
          "-> b7_offer_weapon(Sword) ->\n"
          "+ {special ? Shield == 0} [Take Shield.] **Take Shield.** ->\n"
          "    ~ add_special(Shield)\n"
          "    **Took Shield (Special +2).**\n"
          "    -> s262after\n"
          "+ [Leave Shield.] **Leave Shield.** -> s262after\n"
          "- (s262after)\n")],
    264: [("str",
          "// TODO(mech-item)\n-> sect286",
          "// P2: strip all weapons + weapon-like Specials to stash (restore at 15)\n"
          "~ temp seized264 = b7_stash_weapons()\n"
          "{ seized264 == 1:\n"
          "    **Stripped of arms. Weapons: {weapons}.**\n"
          "}\n"
          "-> sect286")],
    266: [("str",
          "// TODO(mech-item)\n",
          "// P2: no loot (snap-shot RNT P1; arrow attempt inside)\n")],
    267: [("str",
          "// TODO(mech-gold)\n-> sect200",
          "// P2: gold FP (throne lore) + Lorestone take + restore-to-full\n"
          "~ b7_has_lorestone = 1\n"
          "~ lw_end = lw_end_max\n"
          "**Took Lorestone of Herdos (Special). Restored to {lw_end}/{lw_end_max}.**\n"
          "-> sect200")],
    270: [("regex",
          r"\+ \[[^\n]*?-> sect207\n",
          "// P2: Skeleton Key gate 207 (forced)\n"
          "+ {b7_has_skeleton_key == 1} [A Skeleton Key.] **A Skeleton Key.** -> sect207\n"),
         ("str",
          "// TODO(nav-mech)\n",
          "")],
    271: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n-> sect173",
          "// P2: gold FP (chain lore) + Gold Key offer\n-> b7_offer_gold_key ->\n-> sect173")],
    274: [("regex",
          r"\+ \[[^\n]*?-> sect333\n",
          "// P2: Gold Key gate 333 (forced)\n"
          "+ {b7_has_gold_key == 1} [A Gold Key.] **A Gold Key.** -> sect333\n"),
         ("str",
          "// TODO(nav-mech)\n",
          "")],
    282: [("str",
          "// TODO(mech-gold)\n",
          "// P2: gold FP (door lore; 3-way nav kept)\n")],
    284: [("str",
          "// TODO(1-link-other)\nIf you are still alive.\n~ lw_end = lw_end - 8",
          "// P2: Nexus -6 else -8 (was flat -8)\n"
          "If you are still alive.\n"
          "~ temp dmg284 = 8\n"
          "{ b7_has_disc(Nexus):\n"
          "    ~ dmg284 = 6\n"
          "}\n"
          "~ lw_end = lw_end - dmg284")],
    286: [("str",
          "// TODO(mech-item)\n",
          "// P2: escort flavor, no txn (maze entry)\n")],
    297: [("regex",
          r"\+ \[[^\n]*?-> sect157\n",
          "// P2: Fireseed gate 157 (attack 116 pillars 103 open; -2 P0)\n"
          "+ {b7_fireseeds > 0} [Throw it at the plinth.] **Throw it at the plinth.** -> sect157\n")],
    301: [("str",
          "// P1: ev-after-4 + venom x2 unless Curing (ev->91 win->21)",
          "// P2: Quiver arrows lost in fall (fn11)\n"
          "~ b7_arrows = 0\n"
          "**Arrows lost. Arrows: {b7_arrows}.**\n"
          "// P1: ev-after-4 + venom x2 unless Curing (ev->91 win->21)")],
    305: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n-> sect256",
          "// P2: gold FP (tapestry lore) + Diamond take\n-> take_special(Diamond) ->\n-> sect256")],
    306: [("str",
          "// TODO(trailing)\n// TODO(1-link-other)\nAnd study the design.\n-> sect11",
          "// P2: dial 13 -> 13 (fn3); wrong dials trap-retry in-knot, study -> 11 (no softlock)\n"
          "+ [Dial 13, pull lever.] **Dial 13, pull lever.** -> sect13\n"
          "+ [Dial 3, pull lever.] **Dial 3, pull lever.** -> wrong306\n"
          "+ [Dial 9, pull lever.] **Dial 9, pull lever.** -> wrong306\n"
          "+ [Dial 33, pull lever.] **Dial 33, pull lever.** -> wrong306\n"
          "+ [Study the design again.] **Study the design again.** -> sect11\n"
          "- (wrong306)\n"
          "**Wrong number. The portcullis holds.**\n"
          "-> sect306")],
    310: [("str",
          "// TODO(mech-item)\n",
          "// P2: Rope kept (loop crossing; nav 27 kept)\n")],
    314: [("str",
          "// TODO(mech-item)\n// P1: ev-any verified (ev->277 win->141)",
          "// P2: bow-shot hit consumes 1 Arrow (0-safe) + P1 ev-any kept\n"
          "~ temp fired314 = b7_use_arrow()\n"
          "{ fired314 == 1:\n"
          "    **Fired 1 Arrow. Arrows: {b7_arrows}.**\n"
          "}\n"
          "// P1: ev-any verified (ev->277 win->141)")],
    325: [("str",
          "// TODO(1-link-other)\n",
          "// P2: air-drain P1-kept (win->158)\n")],
    333: [("str",
          "// TODO(mech-item)\n",
          "// P2: Gold Key consumed + note 123 + Spear/Quarterstaff offers + Path gate 139\n"
          "~ b7_has_gold_key = 0\n"
          "**Gold Key vanished.**\n"
          "~ b7_knows_123 = 1\n"
          "**Noted 123.**\n"
          "-> b7_offer_weapon(Spear) ->\n"
          "-> b7_offer_weapon(Quarterstaff) ->\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect139\n",
          "+ {b7_has_disc(Pathsmanship)} [The Magnakai Discipline of Pathsmanship.] **The Magnakai Discipline of Pathsmanship.** -> sect139\n")],
    335: [("str",
          "// TODO(mech-item)\n~ lw_end = lw_end - 1",
          "// P2: strip to stash (Sword to Zahda, power intact fn13; restore at 15)\n"
          "~ temp seized335 = b7_stash_weapons()\n"
          "{ seized335 == 1:\n"
          "    **Stripped of arms. Weapons: {weapons}.**\n"
          "}\n"
          "~ lw_end = lw_end - 1")],
    340: [("str",
          "// TODO(mech-item)\n",
          "// P2: intel only (Doomstone-must-destroy-first + jetty cache; no txn)\n")],
    345: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: fight/evade nav kept (249/241; no gates)\n")],
    348: [("regex",
          r"\+ \[[^\n]*?-> sect49\n",
          "// P2: light-gate 49 incl Firesphere (forced, declinable-open)\n"
          "+ {b7_has_light() == 1} [A Lantern, or a Torch and Tinderbox (Firesphere also serves).] **A Lantern, or a Torch and Tinderbox (Firesphere also serves).** -> sect49\n"),
         ("str",
          "// TODO(nav-mech)\n",
          "")],
}


def split_pass(errors):
    """Continue-split sect1 (after 2nd + 5th + 8th prose, 11 paras 2+3+3+3)."""
    targets = {1: (2, 5, 8)}
    patched, skipped = [], []

    def is_code(stripped):
        if not stripped:
            return True
        return stripped.startswith(("~", "{", "}", "-", "+", "#", "/", "->", "==="))

    for fname in CHUNKS:
        pth = FULL / fname
        text = read_text(pth)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, cuts in targets.items():
            if sid not in knots:
                continue
            knot = knots[sid]
            if SPLIT_MARKER in knot:
                skipped.append(sid)
                continue
            lines = knot.splitlines(keepends=True)
            heal_idx = None
            for i, ln in enumerate(lines):
                if ln.strip() == "~ end_section_healing(0)":
                    heal_idx = i
                    break
            if heal_idx is None:
                errors.append(f"sect{sid} missing healing anchor for split")
                continue
            prose_idxs = []
            for i in range(heal_idx + 1, len(lines)):
                if not is_code(lines[i].strip()):
                    prose_idxs.append(i)
            if len(prose_idxs) < max(cuts):
                errors.append(f"sect{sid} missing prose for split (want {max(cuts)})")
                continue
            for n, cut in enumerate(sorted(cuts, reverse=True)):
                cont = f"cont{sid}{n}"
                insert = (f"{SPLIT_MARKER} (Continue paging, 0 sect diverts)\n"
                          f"+ [Continue.] **Continue.**<br> -> {cont}\n"
                          f"- ({cont})\n")
                lines.insert(prose_idxs[cut - 1] + 1, insert)
            new_knot = "".join(lines)
            if sid == 1 and not all(f"-> sect{t}" in new_knot for t in (135, 288)):
                errors.append("sect1 split broke diverts 135/288")
                continue
            knots[sid] = new_knot
            patched.append(sid)
            dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(pth, "".join(out))
    return patched, skipped


# Dec 11: shared-draft <ul> list paras (draft.py __list__) add new TODO
# categories at list sects (detect_flags over li text). Consume each with a
# neutral marker op: list prose is now printed by draft, txns unchanged
# (all pre-list coding kept; no new txn at these sects for these cats).
PATCHES.setdefault(56, []).append(("str", "// TODO(mech-item)\n", "// P2: source list printed by shared draft Dec 11 (mech-item marker from list items; no new txn)\n"))
PATCHES.setdefault(80, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(238, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))

def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 07 first")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    report_missing(PATCHES, set(patched) | set(skipped), errors)
    print(f"p2: patched={len(patched)} skipped={sorted(skipped)}")
    sp, ss = split_pass(errors)
    print(f"p2-split: patched={sp} skipped={ss}")
    # P2: gate verify (fragile-regex guard; key gates must persist).
    _tables = {}
    for _fname in CHUNKS:
        _text = read_text(FULL / _fname)
        _head, _spans = split_knots(_text)
        for _sid, _s, _e in _spans:
            _tables[_sid] = _text[_s:_e]
    for _sid, _need in ((100, "-> sect34"), (306, "-> sect13"),
                        (16, "b7_has_light"), (258, "b7_has_light"),
                        (348, "b7_has_light"), (250, "lw_end = lw_end_max"),
                        (264, "b7_stash_weapons"), (335, "b7_stash_weapons"),
                        (15, "b7_restore_weapons"), (46, "b7_has_disc(Invisibility)")):
        if _need not in _tables.get(_sid, ""):
            errors.append(f"sect{_sid} P2 gate missing ({_need})")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p2: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
