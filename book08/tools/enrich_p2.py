#!/usr/bin/env python3
"""P2 gates+bulk enrichment for Book 8 draft (idempotent, stdlib only).

Clears all mech/nav/meal/riddle TODOs: Magnakai-10 declinable gates,
Pass/Lodestone/Ring/SilverBow/Quiver/Fireseeds/Lantern/SilverBox/Sacks/
Tincture/Oede/Alether/Rendalim/Flask/Vial/Scroll/TharroMap takes, Lune
economy (20L=5C,40L=10C,120L=30C,80L=20C,15L=4C, fares 40L=10C, bowyery
stepper), meal/item bulk, evade-deferred Bow/Pass gates, puzzles
112/126/141/338 number-entry, sect1/350 splits, 71/201/274 untodoed.
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (regex for labels, Ink context + diverts + TODOs).

Requires book08/rules.ink P2 extensions (pack multi-slot + b8_weapons_
total/remove + offers + P2 VARs) before inklecate. Bare **bold**;
fix_bold_cond guards later.

Idempotent: knots with `// P2:` skipped (explicit); splits skip on
`// P2: split long`. Fails loudly (exit 1) if pattern missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths, read_text, write_text, split_knots
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK08 = HERE.parent
FULL = BOOK08 / "build" / "full"
CHUNKS = book_paths(BOOK08).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"

PATCHES = {
    1: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: gold FP (no txn, Adamas aid) + Pass grant (Special tunic)\n"
          "~ b8_has_pass = 1\n"
          "**Took Pass (Special).**\n")],
    7: [("str",
          "// TODO(mech-item)\n-> sect181",
          "// P2: Silver Box take if room else leave (single->181)\n"
          "~ temp took7 = 0\n"
          "{ has_backpack == 1 and pack_used() < 8 and b8_has_silver_box == 0:\n"
          "    ~ b8_has_silver_box = 1\n"
          "    ~ took7 = 1\n"
          "}\n"
          "{ took7 == 1:\n"
          "    **Took Silver Box (Backpack).**\n"
          "}\n"
          "{ took7 == 0:\n"
          "    **Left Silver Box (pack full or no Backpack).**\n"
          "}\n"
          "-> sect181")],
    11: [],  # placeholder, excluded from 89 count (P10 comment)
    16: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n-> sect141",
          "// P2: +5GC (20 Lune prize, 4L=1C)\n"
          "-> take_gold(5) ->\n"
          "-> sect141")],
    20: [("str",
          "// TODO(mech-gold)\n",
          "// P2: gold FP (80L/20C paid at 244, no txn here)\n")],
    22: [("str",
          "// TODO(mech-item)\n",
          "// P2: map consult, no txn + Path gate 327\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect327\n",
          "+ {b8_has_disc(Pathsmanship)} [The Magnakai Discipline of Pathsmanship.] **The Magnakai Discipline of Pathsmanship.** -> sect327\n")],
    24: [("str",
          "// TODO(mech-item)\n",
          "// P2: map consult, no txn (nav 311/276 kept)\n")],
    25: [("str",
          "// TODO(mech-item)\n",
          "// P2: cubes nav kept (50 throw / 169 help, no txn)\n")],
    26: [("str",
          "// TODO(mech-item)\n",
          "// P2: tavern talk, no txn (nav 262/318 kept)\n")],
    42: [("str",
          "// TODO(mech-item)\n-> sect89",
          "// P2: Tadia takes (Broadsword/Quarterstaff + Laumspur/Alether/Rendalim/Tincture if room)\n"
          "-> b8_offer_weapon(Broadsword) ->\n"
          "-> b8_offer_weapon(Quarterstaff) ->\n"
          "-> offer_laumspur_potion_pickup(1) ->\n"
          "{ has_backpack == 1 and pack_used() < 8 and b8_has_alether == 0:\n"
          "    ~ b8_has_alether = 1\n"
          "    **Took Potion of Alether (Backpack, +2 CS one combat).**\n"
          "}\n"
          "{ has_backpack == 1 and pack_used() < 8 and b8_has_rendalim == 0:\n"
          "    ~ b8_has_rendalim = 1\n"
          "    **Took Rendalim's Elixir (Backpack, +6 END).**\n"
          "}\n"
          "{ has_backpack == 1 and pack_used() < 8 and b8_has_tincture == 0:\n"
          "    ~ b8_has_tincture = 1\n"
          "    **Took Tincture of Oxydine (Backpack, +2 END, cures korovax).**\n"
          "}\n"
          "-> sect89")],
    46: [("str",
          "// TODO(mech-item)\n",
          "// P2: Paido blanket flavor, no txn (single 80 kept)\n")],
    53: [("str",
          "// TODO(mech-item)\n",
          "// P2: flask nav kept (228 sniff / 98 leave, no txn)\n")],
    56: [("str",
          "// TODO(mech-item)\n",
          "// P2: mound nav kept (301 fruit / 2 pool / 177 wait, starguider Paido)\n")],
    59: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n-> sect338",
          "// P2: +10GC (40 Lune prize, 4L=1C)\n"
          "-> take_gold(10) ->\n"
          "-> sect338")],
    64: [("str",
          "// TODO(mech-item)\n",
          "// P2: take 1 Silver Sack if room (nav 152/120 kept)\n"
          "{ has_backpack == 1 and pack_used() < 8:\n"
          "    ~ b8_silver_sacks = b8_silver_sacks + 1\n"
          "    **Took Sack of Silver (Backpack). Sacks: {b8_silver_sacks}.**\n"
          "}\n"
          "{ has_backpack == 0 or pack_used() >= 8:\n"
          "    **Left Silver (pack full).**\n"
          "}\n")],
    66: [("str",
          "// TODO(mech-gold)\n",
          "// P2: gold FP (Paido coin toss, -2 P0; no txn)\n")],
    71: [("str",
          "+ [Continue along the causeway.] **Continue along the causeway.** -> sect216",
          "// P2: -5 CS whole adventure (future -3 out of scope, noted)\n"
          "~ lw_cs = lw_cs - 5\n"
          "~ b8_cs_penalty71 = 5\n"
          "**Blast scars: -5 COMBAT SKILL (this adventure).**\n"
          "+ [Continue along the causeway.] **Continue along the causeway.** -> sect216")],
    74: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: no gear usable (psychic, P1) + single 254 kept\n")],
    78: [("str",
          "// TODO(mech-meal)\n",
          "// P2: stew free 336 / pack Meal 217 (gated+consume) / -3 174 (stitch)\n"),
         ("regex",
          r"\+ \[Eat a Meal from your Backpack instead\.\] \*\*Eat a Meal from your Backpack instead\.\*\* -> sect217\n",
          "+ {meals > 0} [Eat a Meal from your Backpack instead.] **Eat a Meal from your Backpack instead.** -> eat78\n"),
         ("regex",
          r"\+ \[Deduct 3 ENDURANCE points\.\] \*\*Deduct 3 ENDURANCE points\.\*\* -> sect174\n",
          "+ [Deduct 3 ENDURANCE points.] **Deduct 3 ENDURANCE points.** -> starve78\n"
          "- (eat78)\n"
          "~ meals = meals - 1\n"
          "**Ate 1 Meal. Meals: {meals}.**\n"
          "-> sect217\n"
          "- (starve78)\n"
          "~ lw_end = lw_end - 3\n"
          "~ check_death()\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "**No Meal: -3 END.**\n"
          "-> sect174\n")],
    79: [("str",
          "// TODO(mech-item)\n",
          "// P2: Div gate 319 + Psi+Primate gate 25 (neither 243 open)\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect319\n",
          "+ {b8_has_disc(Divination)} [The Magnakai Discipline of Divination.] **The Magnakai Discipline of Divination.** -> sect319\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect25\n",
          "+ {b8_has_disc(PsiSurge) and b8_is_primate() == 1} [The Magnakai Discipline of Psi-surge and have reached the Kai rank of Primate.] **The Magnakai Discipline of Psi-surge and have reached the Kai rank of Primate.** -> sect25\n")],
    80: [("str",
          "// TODO(mech-item)\n",
          "// P2: Div+Tutelary gate 179 (examine 312 / leave 255 open)\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect179\n",
          "+ {b8_has_disc(Divination) and b8_is_tutelary() == 1} [The Magnakai Discipline of Divination and have reached the rank of Tutelary.] **The Magnakai Discipline of Divination and have reached the rank of Tutelary.** -> sect179\n")],
    81: [("str",
          "// TODO(1-link-other)\n",
          "// P2: consume 1 Fireseed (blast, -12 P0; single 71 kept)\n"
          "~ b8_fireseeds = b8_fireseeds - 1\n"
          "{ b8_fireseeds < 0:\n"
          "    ~ b8_fireseeds = 0\n"
          "}\n"
          "**Threw Fireseed. Left: {b8_fireseeds}.**\n")],
    87: [("str",
          "// TODO(mech-item)\n",
          "// P2: Silver Bow destroyed (delete Special; nav 273/124 kept)\n"
          "~ b8_has_silver_bow = 0\n"
          "~ b8_has_bow = 0\n"
          "**Silver Bow destroyed.**\n")],
    88: [("str",
          "// TODO(mech-item)\n",
          "// P2: no loot (mounted fight; temp P1)\n")],
    89: [("regex",
          r"\+ \[[^\n]*?-> sect266\n",
          "// P2: fare 40L=10C gated+charge (walk 348 open)\n"
          "+ {gold >= 10} [Pay the captain the 40 Lune (or 10 Gold Crowns).] **Pay the captain the 40 Lune (or 10 Gold Crowns).** -> pay89\n"),
         ("str",
          "+ [Cannot afford the fare.] **Cannot afford the fare.** -> sect348",
          "+ [Cannot afford the fare.] **Cannot afford the fare.** -> sect348\n"
          "- (pay89)\n"
          "~ gold = gold - 10\n"
          "**Paid 10 Gold Crowns fare. Gold: {gold}.**\n"
          "-> sect266")],
    90: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: 2-way nav kept (engage 205 / evade 309, no gates)\n")],
    91: [("str",
          "// TODO(mech-gold)\n",
          "// P2: gold FP (Paido coin) + Div gate 11 (heads 274 / tails 66 open)\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect11\n",
          "+ {b8_has_disc(Divination)} [The Magnakai Discipline of Divination.] **The Magnakai Discipline of Divination.** -> sect11\n")],
    100: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: Lorestone take + restore-to-full (single 239)\n"
          "~ b8_has_lorestone = 1\n"
          "**Took Lorestone of Ohrido (Special).**\n"
          "~ lw_end = lw_end_max\n"
          "**Restored to {lw_end}/{lw_end_max}.**\n")],
    102: [("str",
          "// TODO(mech-item)\n",
          "// P2: rope/vine descent flavor, starguider Paido (RNT P1)\n")],
    105: [("str",
          "// TODO(mech-meal)\n-> sect56",
          "// P2: eat-or--3 (Hunt P3) ->56\n"
          "~ temp ate105 = require_meal(0)\n"
          "{ ate105 == 1:\n"
          "    **Sustained. Meals: {meals}.**\n"
          "}\n"
          "{ ate105 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "-> sect56")],
    109: [("str",
          "// TODO(mech-item)\n",
          "// P2: map consult, no txn (nav 188/61/318 kept)\n")],
    112: [("str",
          "// TODO(1-link-other)\nIf you cannot answer the riddle.\n-> sect269",
          "// P2: riddle brick 3 ->3 (fn3); wrong retry, give-up ->269\n"
          "+ [Answer 3.] **Answer 3.** -> sect3\n"
          "+ [Answer 2.] **Answer 2.** -> wrong112\n"
          "+ [Answer 4.] **Answer 4.** -> wrong112\n"
          "+ [Answer 5.] **Answer 5.** -> wrong112\n"
          "+ [Cannot answer.] **Cannot answer.** -> sect269\n"
          "- (wrong112)\n"
          "**Wrong answer. Think again.**\n"
          "-> sect112")],
    124: [("str",
          "// TODO(mech-item)\n",
          "// P2: medallion left (footsteps, no txn; single 273)\n")],
    125: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: Bow gate 90 (held; engage 205 / evade 309 open)\n"),
         ("regex",
          r"\+ \[Use it\.\] \*\*Use it\.\*\* -> sect90\n",
          "+ {b8_bow_held() == 1} [Use it.] **Use it.** -> sect90\n")],
    126: [("str",
          "// TODO(mech-gold)\n// TODO(1-link-other)\nIf you cannot answer the riddle.\n-> sect141",
          "// P2: gold FP (prize at 16) + riddle geese 16 ->16 (fn5); wrong retry, give-up ->141\n"
          "+ [Answer 16.] **Answer 16.** -> sect16\n"
          "+ [Answer 12.] **Answer 12.** -> wrong126\n"
          "+ [Answer 24.] **Answer 24.** -> wrong126\n"
          "+ [Answer 32.] **Answer 32.** -> wrong126\n"
          "+ [Cannot answer.] **Cannot answer.** -> sect141\n"
          "- (wrong126)\n"
          "**Wrong answer. Think again.**\n"
          "-> sect126")],
    127: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: Bow gate 209 (held; meet 88 / evade 185 open)\n"),
         ("regex",
          r"\+ \[Use it\.\] \*\*Use it\.\*\* -> sect209\n",
          "+ {b8_bow_held() == 1} [Use it.] **Use it.** -> sect209\n")],
    129: [("str",
          "// TODO(mech-meal)\n-> sect220",
          "// P2: eat-or--3 (Hunt P3) ->220\n"
          "~ temp ate129 = require_meal(0)\n"
          "{ ate129 == 1:\n"
          "    **Sustained. Meals: {meals}.**\n"
          "}\n"
          "{ ate129 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "-> sect220")],
    131: [("str",
          "// TODO(1-link-other)\n",
          "// P2: Paido sword sense, no txn (single 47 kept)\n")],
    135: [("regex",
          r"\+ \[Show him your Pass\.\] \*\*Show him your Pass\.\*\* -> sect68\n",
          "// P2: Pass gate 68 (lost 92 open)\n"
          "+ {b8_has_pass == 1} [Show him your Pass.] **Show him your Pass.** -> sect68\n")],
    139: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: Grey Ring take (Special) + sell declinable-open default keep (single 204)\n"
          "~ b8_has_grey_ring = 1\n"
          "**Took Grey Crystal Ring (Special).**\n")],
    141: [("str",
          "// TODO(1-link-other)\nIf you cannot answer the riddle.\n-> sect338",
          "// P2: riddle lilies 59 ->59 (fn6); wrong retry, give-up ->338\n"
          "+ [Answer 59.] **Answer 59.** -> sect59\n"
          "+ [Answer 30.] **Answer 30.** -> wrong141\n"
          "+ [Answer 31.] **Answer 31.** -> wrong141\n"
          "+ [Answer 60.] **Answer 60.** -> wrong141\n"
          "+ [Cannot answer.] **Cannot answer.** -> sect338\n"
          "- (wrong141)\n"
          "**Wrong answer. Think again.**\n"
          "-> sect141")],
    143: [("str",
          "// TODO(evade-deferred)\n",
          "// P2: Pass gate 18 (ask 286 / evade 204 open)\n"),
         ("regex",
          r"\+ \[Show it to the guard\.\] \*\*Show it to the guard\.\*\* -> sect18\n",
          "+ {b8_has_pass == 1} [Show it to the guard.] **Show it to the guard.** -> sect18\n")],
    144: [("str",
          "// TODO(1-link-other)\n",
          "// P2: follow Paido, no txn (single 136 kept)\n")],
    145: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: -4GC meal (15 Lune, 4C covers; food consumed)\n"
          "~ gold = gold - 4\n"
          "{ gold < 0:\n"
          "    ~ gold = 0\n"
          "}\n"
          "**Paid 4 Gold Crowns meal. Gold: {gold}.**\n")],
    146: [("str",
          "// TODO(nav-mech)\n",
          "// P2: Curing slows poison flavor (-5 P0; single 113 kept)\n")],
    147: [("str",
          "// TODO(mech-item)\n",
          "// P2: map shop talk, no txn (nav 44/204 kept)\n")],
    150: [("str",
          "// TODO(mech-meal)\n// TODO(1-link-other)\n",
          "// P2: eat-or--3 (Hunt P3; single 220 kept)\n"
          "~ temp ate150 = require_meal(0)\n"
          "{ ate150 == 1:\n"
          "    **Sustained. Meals: {meals}.**\n"
          "}\n"
          "{ ate150 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n")],
    152: [("str",
          "// TODO(mech-meal)\n-> sect24",
          "// P2: eat-or--3 (Hunt P3) ->24\n"
          "~ temp ate152 = require_meal(0)\n"
          "{ ate152 == 1:\n"
          "    **Sustained. Meals: {meals}.**\n"
          "}\n"
          "{ ate152 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "-> sect24")],
    156: [("str",
          "// TODO(mech-item)\n-> sect318",
          "// P2: korovax cure if held (consume) + -6 (single 318; 2-day window abstracted)\n"
          "{ b8_has_tincture == 1:\n"
          "    ~ b8_has_tincture = 0\n"
          "    **Used Tincture of Oxydine (korovax cured).**\n"
          "}\n"
          "{ b8_has_tincture == 0 and b8_has_oede == 1:\n"
          "    ~ b8_has_oede = 0\n"
          "    **Used Oede herb (korovax cured).**\n"
          "}\n"
          "{ b8_has_tincture == 0 and b8_has_oede == 0:\n"
          "    **Wound infected (korovax; find cure soon).**\n"
          "}\n"
          "~ lw_end = lw_end - 6\n"
          "~ check_death()\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "-> sect318")],
    166: [("str",
          "// TODO(mech-item)\n",
          "// P2: bounty lore 10000L, no txn (nav 65/224 kept)\n")],
    168: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: bowyery stepper (Arrow1/2L round1C, Bow8C, Quiver3C, Guards2C, Wood5C, Leather3C, String1C; 4L=1C) + SilverBow gate 304\n"
          "-> shop168 ->\n"
          "- (shop168)\n"
          "**Bowyery. Gold: {gold}. Arrows: {b8_arrows}. Quiver: {b8_has_quiver}. Pack: {pack_used()}/8.**\n"
          "+ {gold >= 1 and b8_arrows < 12} [Buy 1 Arrow (1C).] **Buy 1 Arrow (1C).** ->\n"
          "    ~ gold = gold - 1\n"
          "    ~ b8_arrows = b8_arrows + 1\n"
          "    **Bought Arrow. Arrows: {b8_arrows}. Gold: {gold}.**\n"
          "    -> shop168\n"
          "+ {gold >= 8 and b8_weapons_total() < 2} [Buy Bow (8C).] **Buy Bow (8C).** ->\n"
          "    ~ gold = gold - 8\n"
          "    ~ b8_has_bow = 1\n"
          "    **Bought Bow. Gold: {gold}.**\n"
          "    -> shop168\n"
          "+ {gold >= 3 and b8_has_quiver == 0} [Buy Quiver (3C).] **Buy Quiver (3C).** ->\n"
          "    ~ gold = gold - 3\n"
          "    ~ b8_has_quiver = 1\n"
          "    **Bought Quiver. Gold: {gold}.**\n"
          "    -> shop168\n"
          "+ {gold >= 2 and b8_has_guards == 0 and has_backpack == 1 and pack_used() < 8} [Buy Guards (2C).] **Buy Guards (2C).** ->\n"
          "    ~ gold = gold - 2\n"
          "    ~ b8_has_guards = 1\n"
          "    **Bought Guards. Gold: {gold}.**\n"
          "    -> shop168\n"
          "+ {gold >= 5 and b8_has_bowcase_wood == 0 and has_backpack == 1 and pack_used() < 8} [Buy Wood Case (5C).] **Buy Wood Case (5C).** ->\n"
          "    ~ gold = gold - 5\n"
          "    ~ b8_has_bowcase_wood = 1\n"
          "    **Bought Wood Case. Gold: {gold}.**\n"
          "    -> shop168\n"
          "+ {gold >= 3 and b8_has_bowcase_leather == 0 and has_backpack == 1 and pack_used() < 8} [Buy Leather Case (3C).] **Buy Leather Case (3C).** ->\n"
          "    ~ gold = gold - 3\n"
          "    ~ b8_has_bowcase_leather = 1\n"
          "    **Bought Leather Case. Gold: {gold}.**\n"
          "    -> shop168\n"
          "+ {gold >= 1 and b8_has_bowstring == 0 and has_backpack == 1 and pack_used() < 8} [Buy Bowstring (1C).] **Buy Bowstring (1C).** ->\n"
          "    ~ gold = gold - 1\n"
          "    ~ b8_has_bowstring = 1\n"
          "    **Bought Bowstring. Gold: {gold}.**\n"
          "    -> shop168\n"
          "+ [Leave shop.] **Leave shop.** -> shop168_done\n"
          "- (shop168_done)\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect304\n",
          "+ {b8_has_silver_bow == 1} [The Silver Bow of Duadon.] **The Silver Bow of Duadon.** -> sect304\n")],
    169: [("str",
          "// TODO(mech-item)\n",
          "// P2: weapon auto-recover on win (P1 unarmed models drop)\n")],
    170: [("str",
          "// TODO(mech-meal)\n// TODO(1-link-other)\n",
          "// P2: eat-or--3 (Hunt P3; single 280 kept)\n"
          "~ temp ate170 = require_meal(0)\n"
          "{ ate170 == 1:\n"
          "    **Sustained. Meals: {meals}.**\n"
          "}\n"
          "{ ate170 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n")],
    175: [("str",
          "// TODO(mech-meal)\n-> sect56",
          "// P2: eat-or--3 (Hunt P3) ->56\n"
          "~ temp ate175 = require_meal(0)\n"
          "{ ate175 == 1:\n"
          "    **Sustained. Meals: {meals}.**\n"
          "}\n"
          "{ ate175 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "-> sect56")],
    178: [("str",
          "// TODO(mech-item)\n",
          "// P2: potion+heal flavor, Paido saved (no txn; single 285)\n")],
    187: [("str",
          "// TODO(mech-item)\n-> sect177",
          "// P2: lose 1 Weapon crushed (choice simplified)\n"
          "~ temp _w187 = b8_remove_one_weapon()\n"
          "{ _w187 == 1:\n"
          "    **Weapon crushed. Weapons: {weapons}.**\n"
          "}\n"
          "{ _w187 == 0:\n"
          "    **No weapon to lose (bare hands).**\n"
          "}\n"
          "-> sect177")],
    191: [("str",
          "// TODO(mech-item)\n",
          "// P2: Vial take (Special) + Path/Div gate 114 (door 340 / stairs 157 open)\n"
          "~ b8_has_vial = 1\n"
          "**Took Vial of Clear Liquid (Special).**\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect114\n",
          "+ {b8_has_disc(Pathsmanship) or b8_has_disc(Divination)} [The Magnakai Discipline of Pathsmanship or Divination.] **The Magnakai Discipline of Pathsmanship or Divination.** -> sect114\n")],
    201: [("str",
          "-> sect259",
          "// P2: loot Sword/Bow/3Arrows/2Meals (lever flavor)\n"
          "-> b8_offer_weapon(Sword) ->\n"
          "-> b8_offer_bow ->\n"
          "~ b8_arrows = b8_arrows + 3\n"
          "**Took 3 Arrows. Arrows: {b8_arrows}.**\n"
          "-> offer_meals(2) ->\n"
          "-> sect259")],
    202: [("str",
          "// TODO(mech-item)\n-> sect55",
          "// P2: Lodestone take (Special pouch)\n"
          "~ b8_has_lodestone = 1\n"
          "**Took Lodestone (Special).**\n"
          "-> sect55")],
    204: [("str",
          "// TODO(nav-mech)\n",
          "// P2: Path gate 327 (map 22 / temple 78 / tower 14 open)\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect327\n",
          "+ {b8_has_disc(Pathsmanship)} [The Magnakai Discipline of Pathsmanship.] **The Magnakai Discipline of Pathsmanship.** -> sect327\n")],
    220: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: temple splendor, no txn (single 100 kept)\n")],
    225: [("str",
          "// TODO(mech-item)\n-> sect265",
          "// P2: lose 1 Fireseed (bounce)\n"
          "~ b8_fireseeds = b8_fireseeds - 1\n"
          "{ b8_fireseeds < 0:\n"
          "    ~ b8_fireseeds = 0\n"
          "}\n"
          "**Lost Fireseed. Left: {b8_fireseeds}.**\n"
          "-> sect265")],
    226: [("str",
          "// TODO(mech-meal)\n",
          "// P2: pre-3 + eat-or--3 (Hunt P3; nav 85/120/152 kept)\n"
          "~ lw_end = lw_end - 3\n"
          "~ check_death()\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "**Storm chill: -3 END.**\n"
          "~ temp ate226 = require_meal(0)\n"
          "{ ate226 == 1:\n"
          "    **Sustained. Meals: {meals}.**\n"
          "}\n"
          "{ ate226 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n")],
    228: [("str",
          "// TODO(mech-item)\n-> sect98",
          "// P2: Larnuma flask take (Backpack, 2x+3) if room else leave\n"
          "{ has_backpack == 1 and pack_used() < 8 and b8_has_flask == 0:\n"
          "    ~ b8_has_flask = 1\n"
          "    ~ b8_flask_draughts = 2\n"
          "    **Took Flask of Larnuma (Backpack, 2 draughts).**\n"
          "}\n"
          "{ has_backpack == 0 or pack_used() >= 8:\n"
          "    **Left Flask (pack full).**\n"
          "}\n"
          "-> sect98")],
    230: [("str",
          "// TODO(1-link-other)\n",
          "// P2: psychic -8 P0 (single 60 kept)\n")],
    232: [("str",
          "// TODO(mech-item)\n",
          "// P2: Paido food scattered flavor, player Meals kept (nav 294/49)\n")],
    239: [("str",
          "// TODO(mech-item)\n",
          "// P2: Levitron board flavor, no txn (single 189)\n")],
    242: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: Ring swap Lodestone/Helm/Mace if held else leave (single 204)\n"
          "{ b8_has_lodestone == 1:\n"
          "    ~ b8_has_lodestone = 0\n"
          "    ~ b8_has_grey_ring = 1\n"
          "    **Swapped Lodestone for Grey Crystal Ring.**\n"
          "}\n"
          "{ b8_has_lodestone == 0 and special ? SilverHelm:\n"
          "    ~ special -= SilverHelm\n"
          "    ~ b8_has_grey_ring = 1\n"
          "    **Swapped Silver Helm for Grey Crystal Ring.**\n"
          "}\n"
          "{ b8_has_lodestone == 0 and special ? SilverHelm == 0 and b8_has_jewelled_mace == 1:\n"
          "    ~ b8_has_jewelled_mace = 0\n"
          "    ~ b8_has_grey_ring = 1\n"
          "    **Swapped Jewelled Mace for Grey Crystal Ring.**\n"
          "}\n")],
    244: [("regex",
          r"\+ \[Do so\.\] \*\*Do so\.\*\* -> sect20\n",
          "// P2: fortune 80L=20C gated+charge (barge 37 / leave 89 open)\n"
          "+ {gold >= 20} [Do so.] **Do so.** -> pay244\n"),
         ("str",
          "+ [Leave the Ferry House.] **Leave the Ferry House.** -> sect89",
          "+ [Leave the Ferry House.] **Leave the Ferry House.** -> sect89\n"
          "- (pay244)\n"
          "~ gold = gold - 20\n"
          "**Paid 20 Gold Crowns fortune. Gold: {gold}.**\n"
          "-> sect20")],
    258: [("str",
          "// TODO(mech-item)\n// TODO(nav-mech)\n",
          "// P2: weapon disintegrated (choice simplified; -8 P0; nav 27/75 kept)\n"
          "~ temp _w258 = b8_remove_one_weapon()\n"
          "{ _w258 == 1:\n"
          "    **Weapon disintegrated. Weapons: {weapons}.**\n"
          "}\n"
          "{ _w258 == 0:\n"
          "    **No weapon to lose (bare hands).**\n"
          "}\n")],
    260: [("str",
          "// TODO(nav-mech)\n",
          "// P2: Meal gate 34 (consume) + Psi gate 250 (fight 5 open)\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect34\n",
          "+ {meals > 0} [A Meal in your Backpack.] **A Meal in your Backpack.** -> meal260\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect250\n",
          "+ {b8_has_disc(PsiSurge)} [The Magnakai Discipline of Psi-surge.] **The Magnakai Discipline of Psi-surge.** -> sect250\n"),
         ("str",
          "+ [Stand and fight the creature.] **Stand and fight the creature.** -> sect5",
          "+ [Stand and fight the creature.] **Stand and fight the creature.** -> sect5\n"
          "- (meal260)\n"
          "~ meals = meals - 1\n"
          "**Fed Meal to spider. Meals: {meals}.**\n"
          "-> sect34")],
    262: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: gold FP (Tadia price lore, no txn; single 318)\n")],
    267: [("str",
          "// TODO(mech-item)\n",
          "// P2: net abduction flavor, no txn (single 350)\n")],
    269: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: lose B8 Special if held else Backpack (Map/Pass/toolkit kept) (single 135)\n"
          "{ b8_has_grey_ring == 1:\n"
          "    ~ b8_has_grey_ring = 0\n"
          "    **Lost Grey Crystal Ring.**\n"
          "}\n"
          "{ b8_has_grey_ring == 0 and b8_has_silver_bow == 1:\n"
          "    ~ b8_has_silver_bow = 0\n"
          "    ~ b8_has_bow = 0\n"
          "    **Lost Silver Bow.**\n"
          "}\n"
          "{ b8_has_grey_ring == 0 and b8_has_silver_bow == 0 and b8_has_vial == 1:\n"
          "    ~ b8_has_vial = 0\n"
          "    **Lost Vial.**\n"
          "}\n"
          "{ b8_has_grey_ring == 0 and b8_has_silver_bow == 0 and b8_has_vial == 0 and b8_has_scroll == 1:\n"
          "    ~ b8_has_scroll = 0\n"
          "    **Lost Scroll.**\n"
          "}\n"
          "{ b8_has_grey_ring == 0 and b8_has_silver_bow == 0 and b8_has_vial == 0 and b8_has_scroll == 0 and b8_has_tharro_map == 1:\n"
          "    ~ b8_has_tharro_map = 0\n"
          "    **Lost Map of Tharro.**\n"
          "}\n"
          "{ b8_has_grey_ring == 0 and b8_has_silver_bow == 0 and b8_has_vial == 0 and b8_has_scroll == 0 and b8_has_tharro_map == 0 and b8_has_lodestone == 1:\n"
          "    ~ b8_has_lodestone = 0\n"
          "    **Lost Lodestone.**\n"
          "}\n"
          "{ b8_has_grey_ring == 0 and b8_has_silver_bow == 0 and b8_has_vial == 0 and b8_has_scroll == 0 and b8_has_tharro_map == 0 and b8_has_lodestone == 0:\n"
          "    ~ temp _p269 = b8_remove_one_pack_item()\n"
          "    **Lost Backpack Item (Map/Pass kept).**\n"
          "}\n")],
    271: [("str",
          "// TODO(mech-item)\n",
          "// P2: barge board flavor, fares paid Adamas (nav 53/151 kept)\n")],
    274: [("str",
          "-> sect138",
          "// P2: restore 3 (capped)\n"
          "~ lw_end = lw_end + 3\n"
          "{ lw_end > lw_end_max:\n"
          "    ~ lw_end = lw_end_max\n"
          "}\n"
          "**Rested: +3 END. END {lw_end}/{lw_end_max}.**\n"
          "-> sect138")],
    278: [("str",
          "// TODO(mech-item)\n// TODO(evade-deferred)\n",
          "// P2: web flavor, no loot + 2-way nav kept (fight 5 / evade 260)\n")],
    290: [("str",
          "// TODO(nav-mech)\n",
          "// P2: Dagger gate 97 (none 132 open)\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect97\n",
          "+ {weapons ? Dagger} [A dagger.] **A dagger.** -> sect97\n")],
    294: [("str",
          "// TODO(mech-item)\n-> sect318",
          "// P2: give 1 Meal to Paido if held (single 318)\n"
          "{ meals > 0:\n"
          "    ~ meals = meals - 1\n"
          "    **Gave 1 Meal to Paido. Meals: {meals}.**\n"
          "}\n"
          "{ meals == 0:\n"
          "    **No Meal to give (Hunt sustains you).**\n"
          "}\n"
          "-> sect318")],
    299: [("regex",
          r"\+ \[[^\n]*?-> sect266\n",
          "// P2: fare 40L=10C gated+charge (walk 348 open)\n"
          "+ {gold >= 10} [Pay the captain 40 Lune (or 10 Gold Crowns).] **Pay the captain 40 Lune (or 10 Gold Crowns).** -> pay299\n"),
         ("str",
          "+ [Cannot afford the fare.] **Cannot afford the fare.** -> sect348",
          "+ [Cannot afford the fare.] **Cannot afford the fare.** -> sect348\n"
          "- (pay299)\n"
          "~ gold = gold - 10\n"
          "**Paid 10 Gold Crowns fare. Gold: {gold}.**\n"
          "-> sect266")],
    306: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: Tharro Map + 1 Meal + Axe takes (single 318)\n"
          "~ b8_has_tharro_map = 1\n"
          "**Took Map of Tharro (Special).**\n"
          "-> take_meals(1) ->\n"
          "-> b8_offer_weapon(Axe) ->\n")],
    312: [("str",
          "// TODO(mech-item)\n-> sect255",
          "// P2: Scroll take (Special pocket)\n"
          "~ b8_has_scroll = 1\n"
          "**Took Scroll (Special).**\n"
          "-> sect255")],
    316: [("str",
          "// TODO(mech-item)\n",
          "// P2: Ring 120L=30C gated pay (swap 242 / leave 204 open)\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect139\n",
          "+ {gold >= 30} [Pay the merchant 120 Lune (or 30 Gold Crowns).] **Pay the merchant 120 Lune (or 30 Gold Crowns).** -> pay316\n"),
         ("str",
          "+ [Leave the shop and continue along the street.] **Leave the shop and continue along the street.** -> sect204",
          "+ [Leave the shop and continue along the street.] **Leave the shop and continue along the street.** -> sect204\n"
          "- (pay316)\n"
          "~ gold = gold - 30\n"
          "**Paid 30 Gold Crowns Ring. Gold: {gold}.**\n"
          "-> sect139")],
    317: [("str",
          "// TODO(mech-item)\n",
          "// P2: Rendalim/Oede gate 331 (none 295 open)\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect331\n",
          "+ {b8_has_rendalim == 1 or b8_has_oede == 1} [Rendalim's Elixir, or Oede herb.] **Rendalim's Elixir, or Oede herb.** -> sect331\n")],
    321: [("str",
          "// TODO(mech-item)\n",
          "// P2: take 1 Silver Sack if room (nav 152/120 kept)\n"
          "{ has_backpack == 1 and pack_used() < 8:\n"
          "    ~ b8_silver_sacks = b8_silver_sacks + 1\n"
          "    **Took Sack of Silver (Backpack). Sacks: {b8_silver_sacks}.**\n"
          "}\n"
          "{ has_backpack == 0 or pack_used() >= 8:\n"
          "    **Left Silver (pack full).**\n"
          "}\n")],
    329: [("str",
          "// TODO(mech-gold)\n",
          "// P2: gold FP (expected by Tadia, no charge; single 42)\n")],
    331: [("str",
          "// TODO(mech-item)\n-> sect103",
          "// P2: consume Rendalim/Oede (heal Paido; single 103)\n"
          "{ b8_has_rendalim == 1:\n"
          "    ~ b8_has_rendalim = 0\n"
          "    **Used Rendalim's Elixir.**\n"
          "}\n"
          "{ b8_has_rendalim == 0 and b8_has_oede == 1:\n"
          "    ~ b8_has_oede = 0\n"
          "    **Used Oede herb.**\n"
          "}\n"
          "-> sect103")],
    337: [("str",
          "// TODO(mech-item)\n",
          "// P2: shrapnel -3 P0 (nav 50/200 kept, no txn)\n")],
    338: [("str",
          "// TODO(1-link-other)\nIf you cannot answer the riddle.\n-> sect133",
          "// P2: riddle eggs 7 ->7 (fn4); wrong retry, give-up ->133\n"
          "+ [Answer 7.] **Answer 7.** -> sect7\n"
          "+ [Answer 6.] **Answer 6.** -> wrong338\n"
          "+ [Answer 8.] **Answer 8.** -> wrong338\n"
          "+ [Answer 15.] **Answer 15.** -> wrong338\n"
          "+ [Cannot answer.] **Cannot answer.** -> sect133\n"
          "- (wrong338)\n"
          "**Wrong answer. Think again.**\n"
          "-> sect338")],
    349: [("str",
          "// TODO(mech-item)\n",
          "// P2: bottle+potion flavor, Paido saved (no txn; single 10)\n")],
}


def split_pass(errors):
    """Continue-split sect1 (2+2+2+3, 9 paras) + sect350 (3+3+2, 8 paras)."""
    targets = {1: (2, 4, 6), 350: (3, 6)}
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
            if sid == 1 and not all(f"-> sect{t}" in new_knot for t in (271, 109)):
                errors.append("sect1 split broke diverts 271/109")
                continue
            if sid == 350 and "-> END" not in new_knot:
                errors.append("sect350 split broke END")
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


def main():
    errors = []
    # Drop empty PATCHES (11 placeholder, no TODO)
    patches = {k: v for k, v in PATCHES.items() if v}
    # P13: skip superseded knots (later pass rewrote + dropped P2 marker; C-M1)
    _sup = set()
    for _fname in CHUNKS:
        _text = read_text(FULL / _fname)
        _head, _spans = split_knots(_text)
        for _sid, _s, _e in _spans:
            if _sid in patches and MARKER not in _text[_s:_e] and any(
                    m in _text[_s:_e] for m in ("// P9:", "// P10:", "// P11:", "// P12:", "// P13:")):
                _sup.add(_sid)
    patches = {k: v for k, v in patches.items() if k not in _sup}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 08 first")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    skipped = sorted(set(skipped) | _sup)
    report_missing(patches, set(patched) | set(skipped), errors)
    print(f"p2: patched={sorted(patched)} skipped={skipped} superseded={sorted(_sup)}")
    sp, ss = split_pass(errors)
    print(f"p2-split: patched={sp} skipped={ss}")
    _tables = {}
    for _fname in CHUNKS:
        _text = read_text(FULL / _fname)
        _head, _spans = split_knots(_text)
        for _sid, _s, _e in _spans:
            _tables[_sid] = _text[_s:_e]
    for _sid, _need in ((112, "-> sect3"), (126, "-> sect16"),
                        (141, "-> sect59"), (338, "-> sect7"),
                        (100, "lw_end = lw_end_max"),
                        (16, "take_gold(5)"), (59, "take_gold(10)"),
                        (316, "gold >= 30"), (168, "shop168"),
                        (71, "lw_cs = lw_cs - 5"), (201, "offer_meals(2)"),
                        (274, "lw_end = lw_end + 3")):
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
