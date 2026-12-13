#!/usr/bin/env python3
"""P2 gates+bulk enrichment for Book 9 draft (idempotent, stdlib only).

Clears mech/nav/meal/riddle TODOs: Magnakai-10 declinable gates + rank
(Primate4/Tutelary5/Principalin6) + Spirit circle, item/gold takes with
Action Chart limits (2 weapons incl Bow, 8 backpack incl meals, 50GC
pouch + Lune side-pouch, Special pocket flags), meal/Hunt, Lune economy
(4L=1C, 10L-only fare, room, donation, shop), steals/halve/confiscation
stash, number-entry riddles (115->5, 204->50, 241 combo 6/320/326),
untodoed/nodigit heal/cost (16/47/75/93/88), splits 1/146/300/350.
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (regex for labels, Ink context + diverts + TODOs).

Requires book09/rules.ink P2 extensions (pack multi-slot + b9 VARs +
offers + stash + light/rank) before inklecate. Bare **bold**;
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
BOOK09 = HERE.parent
FULL = BOOK09 / "build" / "full"
CHUNKS = book_paths(BOOK09).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"

PATCHES = {
    1: [("str",
          "// TODO(mech-item)\n",
          "// P2: meal flavor (Banedon cabin), no txn (nav 126/274 kept)\n")],
    5: [("str",
          "// TODO(mech-item)\n",
          "// P2: Khmar prize stepper (any 2 of 5 Backpack, room-gated; tunnel-sweep: fall through to prize5 gather, NO tunnel call -- temp took5 declared here is invisible inside a tunnel frame, inkcpp_cl 'Could not find variable' on sect5 entry)\n"
          "~ temp took5 = 0\n"
          "- (prize5)\n"
          "**Khmar hoard. Pack: {pack_used()}/8. Taken: {took5}/2.**\n"
          "+ {took5 < 2 and b9_has_bowl == 0 and has_backpack == 1 and pack_used() < 8} [Take Silver Bowl.] **Take Silver Bowl.** ->\n"
          "    ~ b9_has_bowl = 1\n"
          "    ~ took5 = took5 + 1\n"
          "    **Took Silver Bowl (Backpack).**\n"
          "    -> prize5\n"
          "+ {took5 < 2 and b9_has_golddust == 0 and has_backpack == 1 and pack_used() < 8} [Take Vial of Gold Dust.] **Take Vial of Gold Dust.** ->\n"
          "    ~ b9_has_golddust = 1\n"
          "    ~ took5 = took5 + 1\n"
          "    **Took Vial of Gold Dust (Backpack).**\n"
          "    -> prize5\n"
          "+ {took5 < 2 and b9_has_altarcloth == 0 and has_backpack == 1 and pack_used() < 8} [Take Altar Cloth.] **Take Altar Cloth.** ->\n"
          "    ~ b9_has_altarcloth = 1\n"
          "    ~ took5 = took5 + 1\n"
          "    **Took Altar Cloth (Backpack).**\n"
          "    -> prize5\n"
          "+ {took5 < 2 and b9_has_scroll_honour == 0 and has_backpack == 1 and pack_used() < 8} [Take Scroll of Honour.] **Take Scroll of Honour.** ->\n"
          "    ~ b9_has_scroll_honour = 1\n"
          "    ~ took5 = took5 + 1\n"
          "    **Took Scroll of Honour (Backpack).**\n"
          "    -> prize5\n"
          "+ {took5 < 2 and b9_has_anklets == 0 and has_backpack == 1 and pack_used() < 8} [Take Jadin Anklets.] **Take Jadin Anklets.** ->\n"
          "    ~ b9_has_anklets = 1\n"
          "    ~ took5 = took5 + 1\n"
          "    **Took Jadin Anklets (Backpack).**\n"
          "    -> prize5\n"
          "+ [Done.] **Done.** -> prize5_done\n"
          "- (prize5_done)\n")],
    7: [("str",
          "// TODO(mech-item)\n",
          "// P2: erase Rope (descent)\n"
          "{ pack ? Rope:\n"
          "    ~ pack -= Rope\n"
          "    **Discarded Rope.**\n"
          "}\n")],
    11: [("str",
          "// TODO(mech-meal)\n// TODO(mech-item)\n",
          "// P2: 2 Meals or -3 each (Hunt forages) + Bow gate 171\n"
          "{ b9_has_disc(Huntmastery):\n"
          "    **Foraged. Meals: {meals}.**\n"
          "- else:\n"
          "    ~ temp m11 = meals\n"
          "    { m11 >= 2:\n"
          "        ~ meals = meals - 2\n"
          "        **Ate 2 Meals. Meals: {meals}.**\n"
          "    }\n"
          "    { m11 == 1:\n"
          "        ~ meals = 0\n"
          "        ~ lw_end = lw_end - 3\n"
          "        ~ check_death()\n"
          "        **Ate 1 Meal, missed 1: -3 END.**\n"
          "    }\n"
          "    { m11 == 0:\n"
          "        ~ lw_end = lw_end - 6\n"
          "        ~ check_death()\n"
          "        **No Meals: -6 END.**\n"
          "    }\n"
          "    {lw_dead:\n"
          "        -> game_over\n"
          "    }\n"
          "}\n"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect171\n)",
          r"+ {b9_bow_held() == 1} \1")],
    13: [("str",
          "// TODO(mech-item)\n-> sect181",
          "// P2: takes Dagger/3Meals/Rope/Flask/Torch/Tinderbox/Bow/3Arrows/Blanket/Spear\n"
          "-> b9_offer_weapon(Dagger) ->\n"
          "-> take_meals(3) ->\n"
          "-> offer_pack(Rope) ->\n"
          "-> offer_pack(Flask) ->\n"
          "-> offer_pack(Torch) ->\n"
          "-> offer_pack(Tinderbox) ->\n"
          "-> b9_offer_bow ->\n"
          "~ b9_arrows = b9_arrows + 3\n"
          "**Took 3 Arrows. Arrows: {b9_arrows}.**\n"
          "{ has_backpack == 1 and pack_used() < 8 and b9_has_blanket == 0:\n"
          "    ~ b9_has_blanket = 1\n"
          "    **Took Blanket (Backpack).**\n"
          "}\n"
          "-> b9_offer_weapon(Spear) ->\n"
          "-> sect181")],
    14: [("str",
          "// TODO(mech-item)\n",
          "// P2: Torch consumed if lit + Animal+Primate gate 345\n"
          "{ pack ? Torch:\n"
          "    ~ pack -= Torch\n"
          "    **Torch burnt out.**\n"
          "}\n"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect345\n)",
          r"+ {b9_has_disc(AnimalControl) and b9_is_primate() == 1} \1")],
    16: [("str",
          "-> sect326",
          "// P2: consume Fireseed + -2 END (jammed lock)\n"
          "{ b9_fireseeds > 0:\n"
          "    ~ b9_fireseeds = b9_fireseeds - 1\n"
          "    **Threw Fireseed. Left: {b9_fireseeds}.**\n"
          "}\n"
          "~ lw_end = lw_end - 2\n"
          "~ check_death()\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "**Strained: -2 END.**\n"
          "-> sect326")],
    18: [("regex",
          r"\+ \[[^\n]*?-> sect143\n",
          "// P2: Div gate 143 (search 265 / leave 123 open)\n"
          "+ {b9_has_disc(Divination)} [The Magnakai Discipline of Divination.] **The Magnakai Discipline of Divination.** -> sect143\n")],
    23: [("regex",
          r"\+ \[[^\n]*?-> sect337\n",
          "// P2: Path gate 337 (158/250/278 open)\n"
          "+ {b9_has_disc(Pathsmanship)} [The Magnakai Discipline of Pathsmanship.] **The Magnakai Discipline of Pathsmanship.** -> sect337\n")],
    24: [("str",
          "// TODO(mech-item)\n-> sect213",
          "// P2: lose 1 Weapon (dropped)\n"
          "~ temp _w24 = b9_remove_one_weapon()\n"
          "{ _w24 == 1:\n"
          "    **Dropped 1 Weapon. Weapons: {weapons}.**\n"
          "}\n"
          "{ _w24 == 0:\n"
          "    **No weapon to drop.**\n"
          "}\n"
          "-> sect213")],
    25: [("str",
          "// TODO(mech-item)\n",
          "// P2: consume 1 Sabito dose + Div gate 298\n"
          "{ b9_sabito_doses > 0:\n"
          "    ~ b9_sabito_doses = b9_sabito_doses - 1\n"
          "    **Used 1 Sabito dose. Left: {b9_sabito_doses}.**\n"
          "}\n"
          "{ b9_sabito_doses == 0:\n"
          "    **No Sabito dose to use.**\n"
          "}\n"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect298\n)",
          r"+ {b9_has_disc(Divination)} \1")],
    29: [("str",
          "// TODO(mech-item)\n",
          "// P2: Sabito 2 doses 1 slot if room\n"
          "{ has_backpack == 1 and pack_used() < 8 and b9_sabito_doses == 0:\n"
          "    ~ b9_sabito_doses = 2\n"
          "    **Took Sabito 2 doses (Backpack).**\n"
          "}\n"
          "{ b9_sabito_doses > 0:\n"
          "    **Have Sabito. Doses: {b9_sabito_doses}.**\n"
          "}\n"
          "{ has_backpack == 0 or pack_used() >= 8:\n"
          "    { b9_sabito_doses == 0:\n"
          "        **Left Sabito (pack full).**\n"
          "    }\n"
          "}\n")],
    33: [("str",
          "// TODO(mech-item)\n",
          "// P2: Torch consumed if lit + seen-token gates 161/283\n"
          "{ pack ? Torch:\n"
          "    ~ pack -= Torch\n"
          "    **Torch burnt out.**\n"
          "}\n"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect161\n)",
          r"+ {b9_seen_token == 1} \1"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect283\n)",
          r"+ {b9_seen_token == 0} \1")],
    40: [("regex",
          r"\+ \[[^\n]*?-> sect199\n",
          "// P2: Div+Primate gate 199 (103/111 open)\n"
          "+ {b9_has_disc(Divination) and b9_is_primate() == 1} [The Magnakai Discipline of Divination and have reached the rank of Primate or higher.] **The Magnakai Discipline of Divination and have reached the rank of Primate or higher.** -> sect199\n")],
    41: [("str",
          "// TODO(mech-item)\n",
          "// P2: rope-sabotage flavor, no txn (single 298 kept)\n")],
    43: [("str",
          "// TODO(mech-item)\n-> sect175",
          "// P2: note top 6 (combo flag)\n"
          "~ b9_knows_top = 1\n"
          "~ b9_seen_token = 1\n"
          "**Noted top number 6.**\n"
          "-> sect175")],
    46: [("str",
          "// TODO(mech-item)\n",
          "// P2: no loot (ambush fight, P1 combat kept)\n")],
    47: [("str",
          "-> sect185",
          "// P2: psychic -2 END (cell lock)\n"
          "~ lw_end = lw_end - 2\n"
          "~ check_death()\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "**Strained: -2 END.**\n"
          "-> sect185")],
    48: [("str",
          "// TODO(mech-item)\n",
          "// P2: bolt -5 P0 (single 128 kept, no txn)\n")],
    51: [("regex",
          r"\+ \[[^\n]*?-> sect118\n",
          "// P2: Nexus gate 118 (291 open)\n"
          "+ {b9_has_disc(Nexus)} [The Magnakai Discipline of Nexus.] **The Magnakai Discipline of Nexus.** -> sect118\n")],
    52: [("regex",
          r"\+ \[[^\n]*?-> sect96\n",
          "// P2: Path gate 96 (187/252/318 open)\n"
          "+ {b9_has_disc(Pathsmanship)} [The Magnakai Discipline of Pathsmanship.] **The Magnakai Discipline of Pathsmanship.** -> sect96\n")],
    53: [("str",
          "// TODO(mech-item)\n",
          "// P2: cradle-snap flavor, no txn (single 141 kept)\n")],
    54: [("str",
          "// TODO(mech-item)\n-> sect76",
          "// P2: restore confiscated all (court)\n"
          "~ b9_restore_all()\n"
          "**Possessions restored.**\n"
          "-> sect76")],
    56: [("regex",
          r"\+ \[[^\n]*?-> sect144\n",
          "// P2: Invis+Principalin gate 144 (349 open)\n"
          "+ {b9_has_disc(Invisibility) and b9_is_principalin() == 1} [The Magnakai Discipline of Invisibility and have reached the Kai rank of Principalin.] **The Magnakai Discipline of Invisibility and have reached the Kai rank of Principalin.** -> sect144\n")],
    58: [("str",
          "// TODO(mech-item)\n-> sect124",
          "// P2: warehouse takes Rope/Sword/Blanket/Mace/Bow/Flask/6Arrows/Quiver/Broadsword/Lantern/Dagger\n"
          "-> offer_pack(Rope) ->\n"
          "-> b9_offer_weapon(Sword) ->\n"
          "{ has_backpack == 1 and pack_used() < 8 and b9_has_blanket == 0:\n"
          "    ~ b9_has_blanket = 1\n"
          "    **Took Blanket (Backpack).**\n"
          "}\n"
          "-> b9_offer_weapon(Mace) ->\n"
          "-> b9_offer_bow ->\n"
          "-> offer_pack(Flask) ->\n"
          "~ b9_arrows = b9_arrows + 6\n"
          "**Took 6 Arrows. Arrows: {b9_arrows}.**\n"
          "{ b9_has_quiver == 0:\n"
          "    ~ b9_has_quiver = 1\n"
          "    **Took Quiver (Special).**\n"
          "}\n"
          "-> b9_offer_weapon(Broadsword) ->\n"
          "{ has_backpack == 1 and pack_used() < 8 and b9_has_lantern == 0:\n"
          "    ~ b9_has_lantern = 1\n"
          "    **Took Lantern (Backpack).**\n"
          "}\n"
          "-> b9_offer_weapon(Dagger) ->\n"
          "-> sect124")],
    63: [("str",
          "// TODO(mech-meal)\n// TODO(1-link-other)\nTo continue your journey to Tahou.\n-> sect145",
          "// P2: eat-or--3 ->145\n"
          "~ temp ate63 = require_meal(0)\n"
          "{ ate63 == 1:\n"
          "    **Sustained. Meals: {meals}.**\n"
          "}\n"
          "{ ate63 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "-> sect145")],
    67: [("str",
          "// TODO(nav-mech)\n",
          "// P2: Fireseed gate 16 + Ring gate 214 (277 open)\n"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect16\n)",
          r"+ {b9_fireseeds > 0} \1"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect214\n)",
          r"+ {b9_has_psychic_ring == 1} \1")],
    73: [("str",
          "// TODO(mech-item)\n",
          "// P2: drowning death, no txn (terminal kept)\n")],
    75: [("str",
          "-> sect269",
          "// P2: restore 3 (capped feast)\n"
          "~ lw_end = lw_end + 3\n"
          "{ lw_end > lw_end_max:\n"
          "    ~ lw_end = lw_end_max\n"
          "}\n"
          "**Restored 3 END. END {lw_end}/{lw_end_max}.**\n"
          "-> sect269")],
    76: [("str",
          "// TODO(mech-item)\n",
          "// P2: map consult, no txn (single 105 kept)\n")],
    78: [("regex",
          r"\+ \[[^\n]*?-> sect167\n",
          "// P2: Animal gate 167 (290 open)\n"
          "+ {b9_has_disc(AnimalControl)} [The Magnakai Discipline of Animal Control.] **The Magnakai Discipline of Animal Control.** -> sect167\n")],
    83: [("str",
          "// TODO(mech-item)\n",
          "// P2: sheathe flavor, no txn (single 256 kept)\n")],
    87: [("str",
          "// TODO(mech-item)\n-> sect11",
          "// P2: Psychic Ring take (Special pocket)\n"
          "~ b9_has_psychic_ring = 1\n"
          "**Took Psychic Ring (Special).**\n"
          "-> sect11")],
    88: [("str",
          "-> sect156",
          "// P2: restore to full (feast)\n"
          "~ lw_end = lw_end_max\n"
          "**Restored to {lw_end}/{lw_end_max}.**\n"
          "-> sect156")],
    89: [("str",
          "// TODO(1-link-other)\n",
          "// P2: fall -4 P0 (single 131 kept)\n")],
    91: [("str",
          "// TODO(mech-item)\n",
          "// P2: discard half Backpack (deterministic halve, coin abstracted)\n"
          "{ pack_used() > 1:\n"
          "    ~ temp _h91a = b9_remove_one_pack_item()\n"
          "}\n"
          "{ pack_used() > 1:\n"
          "    ~ temp _h91b = b9_remove_one_pack_item()\n"
          "}\n"
          "{ pack_used() > 2:\n"
          "    ~ temp _h91c = b9_remove_one_pack_item()\n"
          "}\n"
          "{ pack_used() > 2:\n"
          "    ~ temp _h91d = b9_remove_one_pack_item()\n"
          "}\n"
          "**Discarded half gear. Pack: {pack_used()}/8.**\n")],
    93: [("str",
          "-> sect326",
          "// P2: -2 END (jammed lock)\n"
          "~ lw_end = lw_end - 2\n"
          "~ check_death()\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "**Strained: -2 END.**\n"
          "-> sect326")],
    94: [("str",
          "// TODO(nav-mech)\n",
          "// P2: light gate 194 (Firesphere/Lantern/Torch+Tinderbox; 311 open)\n"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect194\n)",
          r"+ {b9_has_light() == 1} \1")],
    101: [("str",
          "// TODO(mech-item)\n",
          "// P2: mind-gem flavor (Psi-screen inbound, single 305 kept)\n")],
    105: [("str",
          "// TODO(mech-item)\n",
          "// P2: scroll/carriage flavor, no txn (single 300 kept)\n")],
    106: [("str",
          "+ [Seen and examined one of these hexagonal tokens at a previous stage in your quest.] **Seen and examined one of these hexagonal tokens at a previous stage in your quest.** -> sect161",
          "// P2: consume Fireseed + seen-token gates 161/283\n"
          "{ b9_fireseeds > 0:\n"
          "    ~ b9_fireseeds = b9_fireseeds - 1\n"
          "    **Threw Fireseed. Left: {b9_fireseeds}.**\n"
          "}\n"
          "+ {b9_seen_token == 1} [Seen and examined one of these hexagonal tokens at a previous stage in your quest.] **Seen and examined one of these hexagonal tokens at a previous stage in your quest.** -> sect161"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect283\n)",
          r"+ {b9_seen_token == 0} \1")],
    108: [("regex",
          r"\+ \[[^\n]*?-> sect272\n",
          "// P2: Div gate 272 (230/340 open)\n"
          "+ {b9_has_disc(Divination)} [The Magnakai Discipline of Divination.] **The Magnakai Discipline of Divination.** -> sect272\n")],
    111: [("regex",
          r"\+ \[[^\n]*?-> sect262\n",
          "// P2: Div+Primate gate 262 (45/63 open)\n"
          "+ {b9_has_disc(Divination) and b9_is_primate() == 1} [The Magnakai Discipline of Divination and have reached the rank of Primate or higher.] **The Magnakai Discipline of Divination and have reached the rank of Primate or higher.** -> sect262\n")],
    113: [("str",
          "// TODO(mech-item)\n-> sect242",
          "// P2: Receipt take (Special pocket, size-free)\n"
          "~ b9_has_receipt = 1\n"
          "**Took Receipt (Special).**\n"
          "-> sect242")],
    114: [("regex",
          r"\+ \[[^\n]*?-> sect298\n",
          "// P2: Div gate 298 (41 open)\n"
          "+ {b9_has_disc(Divination)} [The Magnakai Discipline of Divination.] **The Magnakai Discipline of Divination.** -> sect298\n")],
    115: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\nIf you cannot answer the riddle.\n-> sect204",
          "// P2: riddle dagger 5->5 else->204 (stake forfeit at 204)\n"
          "+ [Answer 5.] **Answer 5.** -> sect5\n"
          "+ [Answer 10.] **Answer 10.** -> wrong115\n"
          "+ [Answer 15.] **Answer 15.** -> wrong115\n"
          "+ [Answer 3.] **Answer 3.** -> wrong115\n"
          "+ [Cannot answer.] **Cannot answer.** -> sect204\n"
          "- (wrong115)\n"
          "**Wrong answer.**\n"
          "-> sect204")],
    122: [("regex",
          r"\+ \[[^\n]*?-> sect203\n",
          "// P2: PsiScreen gate 203 (191 open)\n"
          "+ {b9_has_disc(PsiScreen)} [The Magnakai Discipline of Psi-screen.] **The Magnakai Discipline of Psi-screen.** -> sect203\n")],
    124: [("str",
          "// TODO(mech-item)\n",
          "// P2: winch/cradle flavor, no txn (single 205 kept)\n")],
    127: [("str",
          "// TODO(mech-gold)\n",
          "// P2: gold FP (missing-silver lore, P1 combat kept)\n")],
    130: [("regex",
          r"\+ \[[^\n]*?-> sect237\n",
          "// P2: Mirror gate 237 (324/46 open)\n"
          "+ {b9_has_mirror == 1} [A Mirror.] **A Mirror.** -> sect237\n")],
    134: [("regex",
          r"\+ \[[^\n]*?-> sect202\n",
          "// P2: Nexus gate 202 + Psi gate 47 (227 open)\n"
          "+ {b9_has_disc(Nexus)} [The Magnakai Discipline of Nexus.] **The Magnakai Discipline of Nexus.** -> sect202\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect47\n",
          "+ {b9_has_disc(PsiSurge)} [The Magnakai Discipline of Psi-surge.] **The Magnakai Discipline of Psi-surge.** -> sect47\n")],
    144: [("regex",
          r"\+ \[[^\n]*?-> sect77\n",
          "// P2: Div gate 77 (313 open)\n"
          "+ {b9_has_disc(Divination)} [The Magnakai Discipline of Divination.] **The Magnakai Discipline of Divination.** -> sect77\n")],
    145: [("str",
          "// TODO(nav-mech)\n",
          "// P2: room 12L=3C gated+charge (132 Banedon-paid open)\n"),
         ("regex",
          r"\+ \[Do so\.\] \*\*Do so\.\*\* -> sect34\n",
          "+ {b9_lune >= 12 or gold >= 3} [Do so.] **Do so.** -> pay145\n"),
         ("str",
          "+ [Do not have sufficient Lune or Gold Crowns to pay for a room.] **Do not have sufficient Lune or Gold Crowns to pay for a room.** -> sect132",
          "+ [Do not have sufficient Lune or Gold Crowns to pay for a room.] **Do not have sufficient Lune or Gold Crowns to pay for a room.** -> sect132\n"
          "- (pay145)\n"
          "{ b9_lune >= 12:\n"
          "    ~ b9_lune = b9_lune - 12\n"
          "    **Paid 12 Lune room. Lune: {b9_lune}.**\n"
          "- else:\n"
          "    ~ gold = gold - 3\n"
          "    **Paid 3 Gold Crowns room. Gold: {gold}.**\n"
          "}\n"
          "-> sect34")],
    146: [("str",
          "// TODO(mech-meal)\n-> sect269",
          "// P2: restore 3 (capped feast)\n"
          "~ lw_end = lw_end + 3\n"
          "{ lw_end > lw_end_max:\n"
          "    ~ lw_end = lw_end_max\n"
          "}\n"
          "**Restored 3 END. END {lw_end}/{lw_end_max}.**\n"
          "-> sect269")],
    147: [("str",
          "// TODO(mech-item)\n",
          "// P2: token nav kept (examine 43 / leave 175, no txn)\n")],
    150: [("str",
          "// TODO(mech-item)\n-> sect2",
          "// P2: Lorestone take + restore-to-full\n"
          "~ b9_has_lorestone = 1\n"
          "**Took Lorestone of Tahou (Special).**\n"
          "~ lw_end = lw_end_max\n"
          "**Restored to {lw_end}/{lw_end_max}.**\n"
          "-> sect2")],
    152: [("str",
          "// TODO(mech-item)\n",
          "// P2: death ray, no txn (terminal kept)\n")],
    153: [("str",
          "// TODO(mech-item)\n",
          "// P2: ladder-depth flavor, no txn (single 231 kept)\n")],
    155: [("str",
          "// TODO(mech-item)\n",
          "// P2: loot Dagger/2Meals/28Lune/Blanket/BluePills + Curing gate 29\n"
          "-> b9_offer_weapon(Dagger) ->\n"
          "-> take_meals(2) ->\n"
          "~ b9_lune = b9_lune + 28\n"
          "**Took 28 Lune. Lune: {b9_lune}.**\n"
          "{ has_backpack == 1 and pack_used() < 8 and b9_has_blanket == 0:\n"
          "    ~ b9_has_blanket = 1\n"
          "    **Took Blanket (Backpack).**\n"
          "}\n"
          "{ has_backpack == 1 and pack_used() < 8 and b9_has_bluepills == 0:\n"
          "    ~ b9_has_bluepills = 1\n"
          "    **Took Vial of Blue Pills (Backpack).**\n"
          "}\n"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect29\n)",
          r"+ {b9_has_disc(Curing)} \1")],
    156: [("regex",
          r"\+ \[[^\n]*?-> sect69\n",
          "// P2: Hunt+Principalin gate 69 (240 open)\n"
          "+ {b9_has_disc(Huntmastery) and b9_is_principalin() == 1} [The Magnakai Discipline of Huntmastery and have reached the rank of Principalin.] **The Magnakai Discipline of Huntmastery and have reached the rank of Principalin.** -> sect69\n")],
    158: [("regex",
          r"\+ \[[^\n]*?-> sect201\n",
          "// P2: Div/Hunt gate 201 (273 open)\n"
          "+ {b9_has_disc(Divination) or b9_has_disc(Huntmastery)} [The Magnakai Discipline of Divination or Huntmastery.] **The Magnakai Discipline of Divination or Huntmastery.** -> sect201\n")],
    161: [("str",
          "// TODO(mech-item)\n-> sect130",
          "// P2: note bottom 320 (combo flag)\n"
          "~ b9_knows_bottom = 1\n"
          "**Noted lower number 320.**\n"
          "-> sect130")],
    163: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: donation 3C+=28 else 235 (theft at 235)\n"),
         ("regex",
          r"\+ \[[^\n]*?-> sect28\n",
          "+ {gold >= 3 or b9_lune >= 12} [Give them three Gold Crowns (twelve Lune) or more.] **Give them three Gold Crowns (twelve Lune) or more.** -> pay163\n"),
         ("str",
          "+ [Give them less than three Gold Crowns.] **Give them less than three Gold Crowns.** -> sect235",
          "+ [Give them less than three Gold Crowns.] **Give them less than three Gold Crowns.** -> sect235\n"
          "- (pay163)\n"
          "{ b9_lune >= 12:\n"
          "    ~ b9_lune = b9_lune - 12\n"
          "    **Gave 12 Lune. Lune: {b9_lune}.**\n"
          "- else:\n"
          "    ~ gold = gold - 3\n"
          "    **Gave 3 Gold Crowns. Gold: {gold}.**\n"
          "}\n"
          "-> sect28")],
    170: [("str",
          "// TODO(mech-item)\n-> sect134",
          "// P2: confiscated all (x marks, stash)\n"
          "~ b9_stash_all()\n"
          "**Confiscated gear (stash).**\n"
          "-> sect134")],
    171: [("str",
          "// TODO(nav-mech)\n",
          "// P2: light gate 33 + Fireseed gate 106 (224 dark open)\n"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect33\n)",
          r"+ {b9_has_light() == 1} \1"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect106\n)",
          r"+ {b9_fireseeds > 0} \1")],
    172: [("str",
          "// TODO(mech-item)\n-> sect63",
          "// P2: loot 6Meals/Dagger/Sword/Candlestick/Lantern/Whistle/Blanket/Goblet/Jacket/Torch/Decanter\n"
          "-> take_meals(6) ->\n"
          "-> b9_offer_weapon(Dagger) ->\n"
          "-> b9_offer_weapon(Sword) ->\n"
          "{ has_backpack == 1 and pack_used() < 8 and b9_has_candlestick == 0:\n"
          "    ~ b9_has_candlestick = 1\n"
          "    **Took Silver Candlestick (Backpack).**\n"
          "}\n"
          "{ has_backpack == 1 and pack_used() < 8 and b9_has_lantern == 0:\n"
          "    ~ b9_has_lantern = 1\n"
          "    **Took Lantern (Backpack).**\n"
          "}\n"
          "{ has_backpack == 1 and pack_used() < 8 and b9_has_whistle == 0:\n"
          "    ~ b9_has_whistle = 1\n"
          "    **Took Brass Whistle (Backpack).**\n"
          "}\n"
          "{ has_backpack == 1 and pack_used() < 8 and b9_has_blanket == 0:\n"
          "    ~ b9_has_blanket = 1\n"
          "    **Took Blanket (Backpack).**\n"
          "}\n"
          "{ has_backpack == 1 and pack_used() < 8 and b9_has_goblet == 0:\n"
          "    ~ b9_has_goblet = 1\n"
          "    **Took Silver Goblet (Backpack).**\n"
          "}\n"
          "{ has_backpack == 1 and pack_used() < 8 and b9_has_jacket == 0:\n"
          "    ~ b9_has_jacket = 1\n"
          "    **Took Silk Jacket (Backpack).**\n"
          "}\n"
          "-> offer_pack(Torch) ->\n"
          "{ has_backpack == 1 and pack_used() < 8 and b9_has_decanter == 0:\n"
          "    ~ b9_has_decanter = 1\n"
          "    **Took Crystal Decanter (Backpack).**\n"
          "}\n"
          "-> sect63")],
    173: [("str",
          "// TODO(nav-mech)\n",
          "// P2: Rope gate 7 (drop 261 / leap 38 open)\n"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect7\n)",
          r"+ {pack ? Rope} \1")],
    174: [("str",
          "// TODO(mech-item)\n-> sect134",
          "// P2: confiscated all (x marks, stash)\n"
          "~ b9_stash_all()\n"
          "**Confiscated gear (stash).**\n"
          "-> sect134")],
    175: [("str",
          "// TODO(mech-meal)\n",
          "// P2: eat-or--3 (Hunt forages) + Spirit gate 281\n"
          "{ b9_has_disc(Huntmastery):\n"
          "    **Foraged. Meals: {meals}.**\n"
          "- else:\n"
          "    ~ temp ate175 = require_meal(0)\n"
          "    { ate175 == 1:\n"
          "        **Sustained. Meals: {meals}.**\n"
          "    }\n"
          "    { ate175 == 0:\n"
          "        **No Meal: -3 END.**\n"
          "    }\n"
          "    {lw_dead:\n"
          "        -> game_over\n"
          "    }\n"
          "}\n"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect281\n)",
          r"+ {b9_has_spirit() == 1} \1")],
    177: [("str",
          "// TODO(mech-item)\n-> sect197",
          "// P2: restore nonweapon + rearm Sword/Axe/Bow/Quiver/6Arrows/Broadsword/Warhammer\n"
          "~ b9_restore_nonweapon()\n"
          "**Rediscovered Special+Backpack.**\n"
          "-> b9_offer_weapon(Sword) ->\n"
          "-> b9_offer_weapon(Axe) ->\n"
          "-> b9_offer_bow ->\n"
          "{ b9_has_quiver == 0:\n"
          "    ~ b9_has_quiver = 1\n"
          "    **Took Quiver (Special).**\n"
          "}\n"
          "~ b9_arrows = b9_arrows + 6\n"
          "**Took 6 Arrows. Arrows: {b9_arrows}.**\n"
          "-> b9_offer_weapon(Broadsword) ->\n"
          "-> b9_offer_weapon(Warhammer) ->\n"
          "-> sect197")],
    181: [("str",
          "// TODO(mech-item)\n",
          "// P2: ladder nav kept (gather 153 / descend 231, no txn)\n")],
    184: [("str",
          "// TODO(mech-item)\n-> sect241",
          "// P2: fired 2 Arrows (0-safe)\n"
          "~ temp f184a = b9_use_arrow()\n"
          "~ temp f184b = b9_use_arrow()\n"
          "**Fired 2 Arrows. Arrows: {b9_arrows}.**\n"
          "-> sect241")],
    186: [("str",
          "// TODO(mech-item)\n",
          "// P2: corpse looted-empty flavor, no txn (single 51 kept)\n")],
    187: [("regex",
          r"\+ \[[^\n]*?-> sect140\n",
          "// P2: Hunt+Principalin gate 140 (74 open)\n"
          "+ {b9_has_disc(Huntmastery) and b9_is_principalin() == 1} [The Magnakai Discipline of Huntmastery and have reached the rank of Principalin.] **The Magnakai Discipline of Huntmastery and have reached the rank of Principalin.** -> sect140\n")],
    188: [("str",
          "// TODO(mech-item)\n",
          "// P2: ring-boost flavor (P1 combat kept, ring inbound)\n")],
    190: [("str",
          "// TODO(mech-item)\n-> sect123",
          "// P2: takes Rope/Lantern/Blanket/Comb\n"
          "-> offer_pack(Rope) ->\n"
          "{ has_backpack == 1 and pack_used() < 8 and b9_has_lantern == 0:\n"
          "    ~ b9_has_lantern = 1\n"
          "    **Took Lantern (Backpack).**\n"
          "}\n"
          "{ has_backpack == 1 and pack_used() < 8 and b9_has_blanket == 0:\n"
          "    ~ b9_has_blanket = 1\n"
          "    **Took Blanket (Backpack).**\n"
          "}\n"
          "{ has_backpack == 1 and pack_used() < 8 and b9_has_comb == 0:\n"
          "    ~ b9_has_comb = 1\n"
          "    **Took Comb (Backpack).**\n"
          "}\n"
          "-> sect123")],
    194: [("str",
          "// TODO(mech-item)\n",
          "// P2: Torch consumed if lit (nav 217/334 kept)\n"
          "{ pack ? Torch:\n"
          "    ~ pack -= Torch\n"
          "    **Torch burnt out.**\n"
          "}\n")],
    195: [("str",
          "// TODO(mech-item)\n",
          "// P2: fall death, no txn (terminal kept)\n")],
    196: [("regex",
          r"\+ \[[^\n]*?-> sect42\n",
          "// P2: Invis gate 42 (109 open)\n"
          "+ {b9_has_disc(Invisibility)} [The Magnakai Discipline of Invisibility.] **The Magnakai Discipline of Invisibility.** -> sect42\n")],
    197: [("str",
          "// TODO(nav-mech)\n",
          "// P2: light gate 14 (327 dark open)\n"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect14\n)",
          r"+ {b9_has_light() == 1} \1")],
    200: [("str",
          "// TODO(mech-item)\n",
          "// P2: dais flavor, no txn (take at 150, single kept)\n")],
    201: [("str",
          "// TODO(mech-item)\n",
          "// P2: steal by roll201 (Special else Backpack, order simplified)\n"
          "~ temp stole201 = 0\n"
          "{ b9_has_psychic_ring == 1:\n"
          "    ~ b9_has_psychic_ring = 0\n"
          "    ~ stole201 = 1\n"
          "    **Stolen: Psychic Ring.**\n"
          "}\n"
          "{ stole201 == 0 and b9_fireseeds > 0:\n"
          "    ~ b9_fireseeds = 0\n"
          "    ~ stole201 = 1\n"
          "    **Stolen: Fireseeds.**\n"
          "}\n"
          "{ stole201 == 0 and b9_has_invitation == 1:\n"
          "    ~ b9_has_invitation = 0\n"
          "    ~ stole201 = 1\n"
          "    **Stolen: Invitation.**\n"
          "}\n"
          "{ stole201 == 0 and b9_has_receipt == 1:\n"
          "    ~ b9_has_receipt = 0\n"
          "    ~ stole201 = 1\n"
          "    **Stolen: Receipt.**\n"
          "}\n"
          "{ stole201 == 0 and b9_has_vashna == 1:\n"
          "    ~ b9_has_vashna = 0\n"
          "    ~ stole201 = 1\n"
          "    **Stolen: Dagger of Vashna.**\n"
          "}\n"
          "{ stole201 == 0 and special ? Firesphere:\n"
          "    ~ special -= Firesphere\n"
          "    ~ stole201 = 1\n"
          "    **Stolen: Firesphere.**\n"
          "}\n"
          "{ stole201 == 0 and LIST_COUNT(special) > 0:\n"
          "    ~ special -= Map\n"
          "    ~ stole201 = 1\n"
          "    **Stolen: Special Item.**\n"
          "}\n"
          "{ stole201 == 0:\n"
          "    ~ temp _p201 = b9_remove_one_pack_item()\n"
          "    **Stolen: Backpack Item.**\n"
          "}\n")],
    204: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\nIf you cannot answer the riddle.\n-> sect302",
          "// P2: forfeit stake (1 Special else 3 Backpack) + riddle ages 50->50 else->302\n"
          "{ b9_has_psychic_ring == 1 or b9_fireseeds > 0 or b9_has_invitation == 1 or b9_has_receipt == 1 or b9_has_vashna == 1 or LIST_COUNT(special) > 0:\n"
          "    { b9_has_psychic_ring == 1:\n"
          "        ~ b9_has_psychic_ring = 0\n"
          "    }\n"
          "    { b9_has_psychic_ring == 0 and b9_fireseeds > 0:\n"
          "        ~ b9_fireseeds = 0\n"
          "    }\n"
          "    { b9_has_psychic_ring == 0 and b9_fireseeds == 0 and b9_has_invitation == 1:\n"
          "        ~ b9_has_invitation = 0\n"
          "    }\n"
          "    { b9_has_psychic_ring == 0 and b9_fireseeds == 0 and b9_has_invitation == 0 and b9_has_receipt == 1:\n"
          "        ~ b9_has_receipt = 0\n"
          "    }\n"
          "    { b9_has_psychic_ring == 0 and b9_fireseeds == 0 and b9_has_invitation == 0 and b9_has_receipt == 0 and b9_has_vashna == 1:\n"
          "        ~ b9_has_vashna = 0\n"
          "    }\n"
          "    **Forfeited staked Special Item.**\n"
          "- else:\n"
          "    ~ temp _f204a = b9_remove_one_pack_item()\n"
          "    ~ temp _f204b = b9_remove_one_pack_item()\n"
          "    ~ temp _f204c = b9_remove_one_pack_item()\n"
          "    **Forfeited 3 staked Backpack Items.**\n"
          "}\n"
          "+ [Answer 50.] **Answer 50.** -> sect50\n"
          "+ [Answer 40.] **Answer 40.** -> wrong204\n"
          "+ [Answer 60.] **Answer 60.** -> wrong204\n"
          "+ [Answer 30.] **Answer 30.** -> wrong204\n"
          "+ [Cannot answer.] **Cannot answer.** -> sect302\n"
          "- (wrong204)\n"
          "**Wrong answer.**\n"
          "-> sect302")],
    205: [("str",
          "// TODO(mech-item)\n",
          "// P2: cradle-descent flavor, no txn (single 226 kept)\n")],
    206: [("str",
          "// TODO(nav-mech)\n",
          "// P2: Meal gate 271 consume (leave 123 open)\n"),
         ("regex",
          r"\+ \[Offer it to the old man\.\] \*\*Offer it to the old man\.\*\* -> sect271\n",
          "+ {meals > 0} [Offer it to the old man.] **Offer it to the old man.** -> meal206\n"),
         ("str",
          "+ [You leave the hut and continue.] **You leave the hut and continue.** -> sect123",
          "+ [You leave the hut and continue.] **You leave the hut and continue.** -> sect123\n"
          "- (meal206)\n"
          "~ meals = meals - 1\n"
          "**Gave 1 Meal. Meals: {meals}.**\n"
          "-> sect271")],
    207: [("regex",
          r"\+ \[[^\n]*?-> sect336\n",
          "// P2: Sword gate 336 (67 open)\n"
          "+ {has_sommerswerd() == 1} [The Sommerswerd.] **The Sommerswerd.** -> sect336\n")],
    208: [("str",
          "// TODO(mech-item)\n",
          "// P2: scroll/coach flavor, no txn (single 300 kept)\n")],
    209: [("str",
          "// TODO(mech-item)\n// TODO(1-link-other)\nTo continue your journey north.\n-> sect274",
          "// P2: Invitation take (Special pocket)\n"
          "~ b9_has_invitation = 1\n"
          "**Took Invitation (Special).**\n"
          "-> sect274")],
    210: [("str",
          "// TODO(mech-item)\n// TODO(nav-mech)\n",
          "// P2: Ring gate 188 + Vashna gate 79 (20 open; -5 P0 kept)\n"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect188\n)",
          r"+ {b9_has_psychic_ring == 1} \1"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect79\n)",
          r"+ {b9_has_vashna == 1} \1")],
    213: [("regex",
          r"\+ \[[^\n]*?-> sect160\n",
          "// P2: Path+Tutelary gate 160 (314 open)\n"
          "+ {b9_has_disc(Pathsmanship) and b9_is_tutelary() == 1} [The Magnakai Discipline of Pathsmanship and have reached the Kai rank of Tutelary.] **The Magnakai Discipline of Pathsmanship and have reached the Kai rank of Tutelary.** -> sect160\n")],
    214: [("str",
          "// TODO(mech-item)\n",
          "// P2: ring-boost flavor (P1 combat kept, ring inbound)\n")],
    218: [("str",
          "// TODO(mech-meal)\n-> sect97",
          "// P2: eat-or--3 (Hunt forages) ->97\n"
          "{ b9_has_disc(Huntmastery):\n"
          "    **Foraged. Meals: {meals}.**\n"
          "- else:\n"
          "    ~ temp ate218 = require_meal(0)\n"
          "    { ate218 == 1:\n"
          "        **Sustained. Meals: {meals}.**\n"
          "    }\n"
          "    { ate218 == 0:\n"
          "        **No Meal: -3 END.**\n"
          "    }\n"
          "    {lw_dead:\n"
          "        -> game_over\n"
          "    }\n"
          "}\n"
          "-> sect97")],
    219: [("str",
          "// TODO(mech-item)\n-> sect100",
          "// P2: Torch consumed if lit\n"
          "{ pack ? Torch:\n"
          "    ~ pack -= Torch\n"
          "    **Torch burnt out.**\n"
          "}\n"
          "-> sect100")],
    220: [("str",
          "// TODO(mech-item)\n",
          "// P2: no loot (fanatic fight, P1 combat kept)\n")],
    224: [("str",
          "// TODO(mech-item)\n",
          "// P2: Path/Div gate 133 (264 open)\n"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect133\n)",
          r"+ {b9_has_disc(Pathsmanship) or b9_has_disc(Divination)} \1")],
    226: [("regex",
          r"\+ \[[^\n]*?-> sect251\n",
          "// P2: Div gate 251 (53 open)\n"
          "+ {b9_has_disc(Divination)} [The Magnakai Discipline of Divination.] **The Magnakai Discipline of Divination.** -> sect251\n")],
    235: [("str",
          "// TODO(mech-item)\n-> sect52",
          "// P2: beggars steal 2 Backpack (3rd+4th abstracted)\n"
          "~ temp _s235a = b9_remove_one_pack_item()\n"
          "~ temp _s235b = b9_remove_one_pack_item()\n"
          "**Stolen: 2 Backpack Items. Pack: {pack_used()}/8.**\n"
          "-> sect52")],
    237: [("str",
          "// TODO(mech-item)\n",
          "// P2: Bow+2 gate 184 (116 open)\n"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect184\n)",
          r"+ {b9_bow_held() == 1 and b9_arrows >= 2} \1")],
    238: [("str",
          "// TODO(mech-item)\n",
          "// P2: no loot (corridor fight, P1 combat kept)\n")],
    239: [("str",
          "// TODO(mech-item)\n",
          "// P2: dagger-throw flavor (P1 RNT kept, Vashna inbound)\n")],
    241: [("str",
          "// TODO(1-link-other)\nIf you do not know the correct numbers to press for either the top button or the bottom three buttons.\n-> sect207",
          "// P2: combo 6+320=326 (gated partials 6/320, neither 207)\n"
          "+ {b9_knows_top == 1 and b9_knows_bottom == 1} [Enter the full combination.] **Enter the full combination.** -> sect326\n"
          "+ {b9_knows_top == 1 and b9_knows_bottom == 0} [Enter the top number only.] **Enter the top number only.** -> sect6\n"
          "+ {b9_knows_top == 0 and b9_knows_bottom == 1} [Enter the lower number only.] **Enter the lower number only.** -> sect320\n"
          "+ [Try without the numbers.] **Try without the numbers.** -> sect207")],
    243: [("str",
          "// TODO(mech-item)\n",
          "// P2: PsiScreen gate 101 (64 open)\n"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect101\n)",
          r"+ {b9_has_disc(PsiScreen)} \1")],
    246: [("regex",
          r"\+ \[[^\n]*?-> sect298\n",
          "// P2: Div gate 298 (41 open)\n"
          "+ {b9_has_disc(Divination)} [The Magnakai Discipline of Divination.] **The Magnakai Discipline of Divination.** -> sect298\n")],
    247: [("str",
          "// TODO(mech-meal)\n// TODO(1-link-other)\nTo continue.\n-> sect318",
          "// P2: eat-or--3 ->318\n"
          "~ temp ate247 = require_meal(0)\n"
          "{ ate247 == 1:\n"
          "    **Sustained. Meals: {meals}.**\n"
          "}\n"
          "{ ate247 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "-> sect318")],
    248: [("regex",
          r"\+ \[[^\n]*?-> sect84\n",
          "// P2: Psi+Principalin gate 84 (sword 3 / dagger 215 open)\n"
          "+ {b9_has_disc(PsiSurge) and b9_is_principalin() == 1} [The Magnakai Discipline of Psi-surge and have reached the rank of Principalin.] **The Magnakai Discipline of Psi-surge and have reached the rank of Principalin.** -> sect84\n")],
    251: [("str",
          "// TODO(mech-item)\n",
          "// P2: vision flavor (Div inbound, single 53 kept)\n")],
    252: [("str",
          "// TODO(mech-meal)\n-> sect318",
          "// P2: eat-or--3 ->318\n"
          "~ temp ate252 = require_meal(0)\n"
          "{ ate252 == 1:\n"
          "    **Sustained. Meals: {meals}.**\n"
          "}\n"
          "{ ate252 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}\n"
          "-> sect318")],
    253: [("str",
          "// TODO(mech-gold)\n",
          "// P2: fare 10L-only gated+charge (sneak 68 / leave 278 open)\n"),
         ("regex",
          r"\+ \[Do so\.\] \*\*Do so\.\*\* -> sect19\n",
          "+ {b9_lune >= 10} [Do so.] **Do so.** -> pay253\n"),
         ("str",
          "+ [Leave the barracks and walk back along Eastgate Lane.] **Leave the barracks and walk back along Eastgate Lane.** -> sect278",
          "+ [Leave the barracks and walk back along Eastgate Lane.] **Leave the barracks and walk back along Eastgate Lane.** -> sect278\n"
          "- (pay253)\n"
          "~ b9_lune = b9_lune - 10\n"
          "**Paid 10 Lune. Lune: {b9_lune}.**\n"
          "-> sect19")],
    258: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: gold FP (sheathed-gold lore) + Sword gate 48 (210 open)\n"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect48\n)",
          r"+ {has_sommerswerd() == 1} \1")],
    259: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n-> sect248",
          "// P2: gold FP (ring+purse to Sogh) + takes Sword/Dagger/Key\n"
          "-> b9_offer_weapon(Sword) ->\n"
          "-> b9_offer_weapon(Dagger) ->\n"
          "-> offer_pack(Key) ->\n"
          "-> sect248")],
    261: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n-> sect280",
          "// P2: drop 1 coin/Special/Backpack/Weapon (erase) ->280\n"
          "+ {gold > 0 or b9_lune > 0} [Drop a coin.] **Drop a coin.** -> dropcoin261\n"
          "+ {LIST_COUNT(special) > 0 or b9_has_invitation == 1 or b9_has_receipt == 1 or b9_has_psychic_ring == 1 or b9_fireseeds > 0 or b9_has_vashna == 1} [Drop a Special Item.] **Drop a Special Item.** -> dropspec261\n"
          "+ {pack_used() > 0} [Drop a Backpack Item.] **Drop a Backpack Item.** -> droppack261\n"
          "+ {b9_weapons_total() > 0} [Drop a Weapon.] **Drop a Weapon.** -> dropweap261\n"
          "- (dropcoin261)\n"
          "{ gold > 0:\n"
          "    ~ gold = gold - 1\n"
          "    **Dropped 1 Gold Crown. Gold: {gold}.**\n"
          "- else:\n"
          "    ~ b9_lune = b9_lune - 1\n"
          "    **Dropped 1 Lune. Lune: {b9_lune}.**\n"
          "}\n"
          "-> sect280\n"
          "- (dropspec261)\n"
          "~ temp dropped261 = 0\n"
          "{ b9_has_invitation == 1:\n"
          "    ~ b9_has_invitation = 0\n"
          "    ~ dropped261 = 1\n"
          "    **Dropped Invitation.**\n"
          "}\n"
          "{ dropped261 == 0 and b9_has_receipt == 1:\n"
          "    ~ b9_has_receipt = 0\n"
          "    ~ dropped261 = 1\n"
          "    **Dropped Receipt.**\n"
          "}\n"
          "{ dropped261 == 0 and b9_has_psychic_ring == 1:\n"
          "    ~ b9_has_psychic_ring = 0\n"
          "    ~ dropped261 = 1\n"
          "    **Dropped Psychic Ring.**\n"
          "}\n"
          "{ dropped261 == 0 and b9_fireseeds > 0:\n"
          "    ~ b9_fireseeds = b9_fireseeds - 1\n"
          "    ~ dropped261 = 1\n"
          "    **Dropped Fireseed. Left: {b9_fireseeds}.**\n"
          "}\n"
          "{ dropped261 == 0 and b9_has_vashna == 1:\n"
          "    ~ b9_has_vashna = 0\n"
          "    ~ dropped261 = 1\n"
          "    **Dropped Dagger of Vashna.**\n"
          "}\n"
          "{ dropped261 == 0 and special ? Firesphere:\n"
          "    ~ special -= Firesphere\n"
          "    ~ dropped261 = 1\n"
          "    **Dropped Firesphere.**\n"
          "}\n"
          "{ dropped261 == 0 and LIST_COUNT(special) > 0:\n"
          "    ~ special -= Map\n"
          "    ~ dropped261 = 1\n"
          "    **Dropped Special Item.**\n"
          "}\n"
          "-> sect280\n"
          "-> sect280\n"
          "- (droppack261)\n"
          "~ temp _d261 = b9_remove_one_pack_item()\n"
          "**Dropped Backpack Item. Pack: {pack_used()}/8.**\n"
          "-> sect280\n"
          "- (dropweap261)\n"
          "~ temp _w261 = b9_remove_one_weapon()\n"
          "**Dropped Weapon. Weapons: {weapons}.**\n"
          "-> sect280")],
    265: [("str",
          "// TODO(mech-item)\n",
          "// P2: takes Comb/Rope/Lantern/Blanket (nav 154/123 kept)\n"
          "{ has_backpack == 1 and pack_used() < 8 and b9_has_comb == 0:\n"
          "    ~ b9_has_comb = 1\n"
          "    **Took Comb (Backpack).**\n"
          "}\n"
          "-> offer_pack(Rope) ->\n"
          "{ has_backpack == 1 and pack_used() < 8 and b9_has_lantern == 0:\n"
          "    ~ b9_has_lantern = 1\n"
          "    **Took Lantern (Backpack).**\n"
          "}\n"
          "{ has_backpack == 1 and pack_used() < 8 and b9_has_blanket == 0:\n"
          "    ~ b9_has_blanket = 1\n"
          "    **Took Blanket (Backpack).**\n"
          "}\n")],
    269: [("str",
          "// TODO(mech-item)\n",
          "// P2: map consult, no txn (single 208 kept)\n")],
    273: [("str",
          "// TODO(mech-item)\n",
          "// P2: steal 2nd Special else 1st else Backpack (order simplified)\n"
          "~ temp stole273 = 0\n"
          "{ b9_has_receipt == 1:\n"
          "    ~ b9_has_receipt = 0\n"
          "    ~ stole273 = 1\n"
          "    **Stolen: Receipt.**\n"
          "}\n"
          "{ stole273 == 0 and b9_has_invitation == 1:\n"
          "    ~ b9_has_invitation = 0\n"
          "    ~ stole273 = 1\n"
          "    **Stolen: Invitation.**\n"
          "}\n"
          "{ stole273 == 0 and b9_has_psychic_ring == 1:\n"
          "    ~ b9_has_psychic_ring = 0\n"
          "    ~ stole273 = 1\n"
          "    **Stolen: Psychic Ring.**\n"
          "}\n"
          "{ stole273 == 0 and b9_fireseeds > 0:\n"
          "    ~ b9_fireseeds = 0\n"
          "    ~ stole273 = 1\n"
          "    **Stolen: Fireseeds.**\n"
          "}\n"
          "{ stole273 == 0 and b9_has_vashna == 1:\n"
          "    ~ b9_has_vashna = 0\n"
          "    ~ stole273 = 1\n"
          "    **Stolen: Dagger of Vashna.**\n"
          "}\n"
          "{ stole273 == 0:\n"
          "    ~ temp _p273 = b9_remove_one_pack_item()\n"
          "    **Stolen: Backpack Item.**\n"
          "}\n")],
    275: [("str",
          "// TODO(mech-item)\n",
          "// P2: equipment nav kept (examine 13 / portal 181, no txn)\n")],
    279: [("str",
          "// TODO(mech-item)\n",
          "// P2: arrest nav kept (obey 24 drops at 24 / resist 85, no txn here)\n")],
    282: [("str",
          "// TODO(nav-mech)\n",
          "// P2: light gate 219 (341 dark open)\n"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect219\n)",
          r"+ {b9_has_light() == 1} \1")],
    283: [("str",
          "// TODO(mech-item)\n",
          "// P2: note bottom 320 (combo flag; -4 P0 kept)\n"
          "~ b9_knows_bottom = 1\n"
          "~ b9_seen_token = 1\n"
          "**Noted lower number 320.**\n")],
    290: [("str",
          "// TODO(mech-item)\n",
          "// P2: arrest nav kept (obey 24 / resist 85, no txn here)\n")],
    291: [("str",
          "// TODO(1-link-other)\nIf you are still alive.\n~ lw_end = lw_end - 8\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect233",
          "// P2: Curing+Tutelary avoids -8 (else -8)\n"
          "{ b9_has_disc(Curing) and b9_is_tutelary() == 1:\n"
          "    **Resisted spores (Curing).**\n"
          "- else:\n"
          "    ~ lw_end = lw_end - 8\n"
          "    ~ check_death()\n"
          "    {lw_dead:\n"
          "        -> game_over\n"
          "    }\n"
          "}\n"
          "-> sect233")],
    297: [("str",
          "// TODO(1-link-other)\n",
          "// P2: tumble -1 P0 (single 131 kept)\n")],
    300: [("str",
          "// TODO(mech-item)\n",
          "// P2: vote flavor, no txn (P1 RNT kept)\n")],
    303: [("regex",
          r"\+ \[[^\n]*?-> sect35\n",
          "// P2: Hunt+Principalin gate 35 (168 open)\n"
          "+ {b9_has_disc(Huntmastery) and b9_is_principalin() == 1} [The Magnakai Discipline of Huntmastery and have reached the rank of Principalin.] **The Magnakai Discipline of Huntmastery and have reached the rank of Principalin.** -> sect35\n")],
    305: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: dragon-gold lore + ring-quest terms, no txn (single 275 kept)\n")],
    307: [("str",
          "// TODO(mech-item)\n",
          "// P2: Sword gate 27 (152 open)\n"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect27\n)",
          r"+ {has_sommerswerd() == 1} \1")],
    312: [("str",
          "// TODO(mech-item)\n-> sect134",
          "// P2: confiscated all (x marks, stash)\n"
          "~ b9_stash_all()\n"
          "**Confiscated gear (stash).**\n"
          "-> sect134")],
    313: [("str",
          "// TODO(nav-mech)\n",
          "// P2: light gate 33 + Fireseed gate 106 (224 dark open)\n"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect33\n)",
          r"+ {b9_has_light() == 1} \1"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect106\n)",
          r"+ {b9_fireseeds > 0} \1")],
    315: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n-> sect135",
          "// P2: hand over pouch (clear GC+Lune)\n"
          "~ gold = 0\n"
          "~ b9_lune = 0\n"
          "**Handed over pouch. Gold: {gold}. Lune: {b9_lune}.**\n"
          "-> sect135")],
    319: [("str",
          "// TODO(mech-item)\n~ lw_end = lw_end - 1",
          "// P2: bribe -2GC (0-floor) + -1 P0\n"
          "{ gold >= 2:\n"
          "    ~ gold = gold - 2\n"
          "- else:\n"
          "    ~ gold = 0\n"
          "}\n"
          "**Paid 2 Gold Crowns bribe. Gold: {gold}.**\n"
          "~ lw_end = lw_end - 1")],
    321: [("str",
          "// TODO(mech-item)\n-> sect242",
          "// P2: Receipt take (Special pocket, size-free)\n"
          "~ b9_has_receipt = 1\n"
          "**Took Receipt (Special).**\n"
          "-> sect242")],
    324: [("str",
          "// TODO(mech-item)\n",
          "// P2: Sword gate 295 (152 open)\n"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect295\n)",
          r"+ {has_sommerswerd() == 1} \1")],
    331: [("str",
          "// TODO(mech-gold)\n// TODO(mech-item)\n",
          "// P2: market stepper (1C=2Meals or Boza) + nav 163/52 kept\n"
          "-> shop331 ->\n"
          "- (shop331)\n"
          "**Market. Gold: {gold}. Pack: {pack_used()}/8.**\n"
          "+ {gold >= 1 and has_backpack == 1 and pack_used() + 2 <= 8} [Buy 2 Meals (1C).] **Buy 2 Meals (1C).** ->\n"
          "    ~ gold = gold - 1\n"
          "    -> take_meals(2) ->\n"
          "    **Bought 2 Meals. Gold: {gold}.**\n"
          "    -> shop331\n"
          "+ {gold >= 1 and has_backpack == 1 and pack_used() < 8 and b9_has_boza == 0} [Buy Flask of Boza (1C).] **Buy Flask of Boza (1C).** ->\n"
          "    ~ gold = gold - 1\n"
          "    ~ b9_has_boza = 1\n"
          "    **Bought Flask of Boza. Gold: {gold}.**\n"
          "    -> shop331\n"
          "+ [Leave market.] **Leave market.** -> shop331_done\n"
          "- (shop331_done)\n")],
    342: [("regex",
          r"\+ \[[^\n]*?-> sect159\n",
          "// P2: Nexus+Principalin gate 159 (59 open)\n"
          "+ {b9_has_disc(Nexus) and b9_is_principalin() == 1} [The Magnakai Discipline of Nexus and have reached the Kai rank of Principalin.] **The Magnakai Discipline of Nexus and have reached the Kai rank of Principalin.** -> sect159\n")],
    343: [("str",
          "// TODO(mech-item)\n",
          "// P2: arrest nav kept (obey 24 / resist 85, no txn here)\n")],
    344: [("str",
          "// TODO(mech-item)\n",
          "// P2: re-arrest flavor, no txn (single 162 kept)\n")],
    346: [("regex",
          r"\+ \[[^\n]*?-> sect298\n",
          "// P2: Div gate 298 (41 open)\n"
          "+ {b9_has_disc(Divination)} [The Magnakai Discipline of Divination.] **The Magnakai Discipline of Divination.** -> sect298\n")],
    349: [("str",
          "// TODO(nav-mech)\n",
          "// P2: light gate 33 + Fireseed gate 106 (224 dark open)\n"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect33\n)",
          r"+ {b9_has_light() == 1} \1"),
         ("regex",
          r"\+ (\[[^\n]*?-> sect106\n)",
          r"+ {b9_fireseeds > 0} \1")],
    350: [("str",
          "// TODO(mech-item)\n",
          "// P2: weaponlike restored (stash) + victory\n"
          "~ b9_restore_weaponlike()\n"
          "**Weapons restored.**\n")],
    12: [("regex",
          r"\+ \[[^\n]*?-> sect229\n",
          "// P2: Bow+Arrow gate 229 (57 let-escape open)\n"
          "+ {b9_bow_held() == 1 and b9_arrows >= 1} [Fire your Bow again.] **Fire your Bow again.** -> sect229\n")],
    15: [("regex",
          r"\+ \[[^\n]*?-> sect216\n",
          "// P2: Bow gate 216 (325/348 open)\n"
          "+ {b9_bow_held() == 1} [Use it.] **Use it.** -> sect216\n")],
    120: [("regex",
          r"\+ \[[^\n]*?-> sect12\n",
          "// P2: Bow gate 12 (285/63 open)\n"
          "+ {b9_bow_held() == 1} [Use it.] **Use it.** -> sect12\n")],
    133: [("regex",
          r"\+ \[[^\n]*?-> sect237\n",
          "// P2: Mirror gate 237 (324/46 open)\n"
          "+ {b9_has_mirror == 1} [A Mirror.] **A Mirror.** -> sect237\n")],
    179: [("regex",
          r"\+ \[[^\n]*?-> sect99\n",
          "// P2: Bow gate 99 (nav kept)\n"
          "+ {b9_bow_held() == 1} [Use it.] **Use it.** -> sect99\n")],
    222: [("regex",
          r"\+ \[[^\n]*?-> sect15\n",
          "// P2: Animal gate 15 (nav kept)\n"
          "+ {b9_has_disc(AnimalControl)} [Use it.] **Use it.** -> sect15\n")],
    289: [("regex",
          r"\+ \[[^\n]*?-> sect25\n",
          "// P2: Sabito gate 25 (329 open)\n"
          "+ {b9_sabito_doses > 0} [Some Sabito.] **Some Sabito.** -> sect25\n")],
}

def split_pass(errors):
    """Continue-split 1 (2+1+2, 5 paras) + 146 (4+4) + 300 (3+4) + 350 (3+3+3)."""
    targets = {1: (2, 3), 146: (4,), 300: (3,), 350: (3, 6)}
    patched, skipped = [], []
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
            if sid == 1 and not all(f"-> sect{t}" in new_knot for t in (126, 274)):
                errors.append("sect1 split broke diverts 126/274")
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


# Dec 11: shared-draft <ul> list paras (draft.py __list__) add new TODO
# categories at list sects (detect_flags over li text). Consume each with a
# neutral marker op: list prose is now printed by draft, txns unchanged
# (all pre-list coding kept; no new txn at these sects for these cats).
PATCHES.setdefault(5, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(155, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))

def main():
    errors = []
    patches = {k: v for k, v in PATCHES.items() if v}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 09 first")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    report_missing(patches, set(patched) | set(skipped), errors)
    print(f"p2: patched={sorted(patched)} skipped={sorted(skipped)}")
    sp, ss = split_pass(errors)
    print(f"p2-split: patched={sp} skipped={ss}")
    _tables = {}
    for _fname in CHUNKS:
        _text = read_text(FULL / _fname)
        _head, _spans = split_knots(_text)
        for _sid, _s, _e in _spans:
            _tables[_sid] = _text[_s:_e]
    for _sid, _need in ((115, "-> sect5"), (204, "-> sect50"),
                        (241, "-> sect326"), (241, "-> sect6"),
                        (241, "-> sect320"), (150, "lw_end = lw_end_max"),
                        (145, "pay145"), (253, "pay253"),
                        (331, "shop331"), (5, "prize5"),
                        (163, "pay163"), (261, "dropcoin261"),
                        (16, "b9_fireseeds"), (88, "lw_end_max")):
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
