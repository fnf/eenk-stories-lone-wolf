#!/usr/bin/env python3
"""P2 gates+bulk enrichment for Book 16 draft (idempotent, stdlib only).

Clears all 120 TODO instances (mech-item69/mech-meal9/mech-gold13/
1-link-other28/nav-mech1) + no-TODO extras (Sun Lord gate sects
30/111/153/205/283/349, Deathstaff takes sects57/157/225, mech sect117)
+ readability split sect105 (1 cut). Item census from B16 equipmnt/list
sects (capitalised/labelled items are Backpack unless told Special):
takes at sects24/45/70/84/188/199/247/289, weapon/bow offers +
Quiver/Arrows cap6, Deathstaff Special takes, lose-one/lose-n losses
(sects4/18/38/92/108/210/272), weapon erases sects82/131/308, basic
meals (GH-exempt; P3 upgrades variants incl 2-meal sect112), gold
gains/payments/sets sects33/38/62/64/169/226/287/290/332, riddle
diverts sects164->6 / 189->10 / 235->110 (fn4/fn5/fn11 correct-answer
sects + fn13/fn14/fn15 incorrect-leg structure). No new roll_rnt knots
and no new combat calls (P1 locks 36/37/37 held). Bow-strict firing
gates are P9; meal variants/heals are P3; wizards are WIZ; Somm Plane
+4 CS (sect60 fn8) ruled deferred-no-hook at P10 (final, held R1/R2/R3; no code). Section numbers, stat numbers and Ink code
templates only. Match patterns avoid prose (Ink code context + divert
targets + TODOs).

Requires book16/rules.ink P2 extensions (multi-slot pack_used, item
toggles, b16_offer_weapon/bow, b16_require_meal, b16_pay_gold,
b16_lose_one_pack_item, b16_lose_n_pack_items, b16_lose_one_weapon)
before inklecate. Bare **bold**; fix_bold_cond guards later.

Idempotent: knots with // P2: skipped (explicit); split skips on
// P2: split long. Fails loudly (exit 1) if pattern missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths, read_text, write_text, split_knots
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK16 = HERE.parent
FULL = BOOK16 / "build" / "full"
CHUNKS = book_paths(BOOK16).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"

KS_SL = "b16_has_gm(KaiSurge) == 1 and b16_is_sun_lord() == 1"
GH_SL = "b16_has_gm(GrandHuntmastery) == 1 and b16_is_sun_lord() == 1"
AM_G = "b16_has_gm(AnimalMastery) == 1 and b16_is_guardian() == 1"

T_ITEM = "// TODO(mech-item)\n"
T_GOLD = "// TODO(mech-gold)\n"
T_MEAL = "// TODO(mech-meal)\n"
T_LINK = "// TODO(1-link-other)\n"
T_NAV = "// TODO(nav-mech)\n"


def _meal_code(sid, tag=""):
    t = "ate%d%s" % (sid, tag)
    return ("~ temp %s = b16_require_meal()\n" % t
            + "{ %s == 2:\n" % t
            + "    {\"\"}**Hunted a meal (Grand Huntmastery).**\n"
            + "}\n"
            + "{ %s == 1:\n" % t
            + "    {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ %s == 0:\n" % t
            + "    {\"\"}**Starved. Lost {b16_last_starve} END. (END: {lw_end})**\n"
            + "}\n"
            + "{lw_dead:\n"
            + "    -> game_over\n"
            + "}\n")


def _tl_pack(var, label):
    cond = "has_backpack == 1 and pack_used() < pack_cap and " + var + " == 0"
    return ("+ { " + cond + " } [Take " + label + ".] **Take " + label + ".**\n"
            + "    ~ " + var + " = 1\n"
            + "    **Took " + label + " (Backpack).**\n"
            + "+ [Leave the " + label + ".] **Leave the " + label + ".**\n"
            + "    **Left the " + label + ".**\n"
            + "-\n")


def _tl_special(var, label):
    return ("+ { " + var + " == 0 } [Take " + label + ".] **Take " + label + ".**\n"
            + "    ~ " + var + " = 1\n"
            + "    **Took " + label + " (Special).**\n"
            + "+ [Leave the " + label + ".] **Leave the " + label + ".**\n"
            + "    **Left the " + label + ".**\n"
            + "-\n")


def _offers(weapons):
    return "".join("-> b16_offer_weapon(%s) ->\n" % w for w in weapons)


def _bow_offer():
    return "-> b16_offer_bow ->\n"


def _quiver_take():
    return ("+ { b16_has_quiver == 0 } [Take Quiver.] **Take Quiver.**\n"
            + "    ~ b16_has_quiver = 1\n"
            + "    **Took Quiver (Special).**\n"
            + "+ [Leave the Quiver.] **Leave the Quiver.**\n"
            + "    **Left the Quiver.**\n"
            + "-\n")


def _arrows_take(sid, n):
    if n >= 6:
        sp = ("    ~ temp sp%d = 6 - b16_arrows\n" % sid
              + "    { sp%d < 0:\n" % sid
              + "        ~ sp%d = 0\n" % sid
              + "    }\n"
              + "    { sp%d > 6:\n" % sid
              + "        ~ sp%d = 6\n" % sid
              + "    }\n")
    else:
        sp = ("    ~ temp sp%d = %d\n" % (sid, n)
              + "    { b16_arrows + sp%d > 6:\n" % sid
              + "        ~ sp%d = 6 - b16_arrows\n" % sid
              + "    }\n"
              + "    { sp%d < 0:\n" % sid
              + "        ~ sp%d = 0\n" % sid
              + "    }\n")
    extra = ("    { b16_has_quiver == 0:\n"
             "        {\"\"}**Took Quiver (Special).**\n"
             "    }\n"
             "    ~ b16_has_quiver = 1\n")
    alab = ("Arrows (to 6)" if n >= 6 else "up to %d Arrows" % n)
    return ("+ { b16_arrows < 6 } [Take " + alab + ".] **Take " + alab + ".**\n"
            + sp
            + "    ~ b16_arrows = b16_arrows + sp%d\n" % sid
            + extra
            + "    **Took {sp%d} Arrows. Arrows: {b16_arrows}.**\n" % sid
            + "+ [Leave the Arrows.] **Leave the Arrows.**\n"
            + "    **Left the Arrows.**\n"
            + "-\n")


def _meal_partial_take(sid, n):
    return ("+ { has_backpack == 1 and pack_used() < pack_cap } [Take up to %d Meals.] **Take up to %d Meals.**\n" % (n, n)
            + "    ~ temp got%d = add_meals_partial(%d)\n" % (sid, n)
            + "    { got%d > 0:\n" % sid
            + "        **Took {got%d} Meals. Meals: {meals}.**\n" % sid
            + "    }\n"
            + "    { got%d == 0:\n" % sid
            + "        **No room for Meals. Pack full or no Backpack.**\n"
            + "    }\n"
            + "+ [Leave the Meals.] **Leave the Meals.**\n"
            + "    **Left the Meals.**\n"
            + "-\n")


def _meal_forced(sid, n):
    return ("~ temp got%d = add_meals_partial(%d)\n" % (sid, n)
            + "{ got%d > 0:\n" % sid
            + "    {\"\"}**Took {got%d} Meals. Meals: {meals}.**\n" % sid
            + "}\n"
            + "{ got%d == 0:\n" % sid
            + "    {\"\"}**No room for Meals. Pack full or no Backpack.**\n"
            + "}\n")


def _gold_gain(sid, n):
    return ("~ temp gb%d = gold\n" % sid
            + "~ add_gold(%d)\n" % n
            + "{ gold - gb%d > 0:\n" % sid
            + "    {\"\"}**Took {gold - gb%d} Gold Crowns. Gold: {gold}.**\n" % sid
            + "}\n"
            + "{ gold - gb%d == 0:\n" % sid
            + "    {\"\"}**Pouch full. No Gold Crowns taken. Gold: {gold}.**\n"
            + "}\n")


# R5/tunnel-sweep (book16) CRASH FIX: take/leave branches formerly ended
# ->-> (tunnel return) in normal-divert sect knots (no tunnel frame) --
# inkcpp_cl pop_frame crash (B21 R2 / B29 R5 class). Branches now fall
# through the "-" gather to the continuation below (next list takes /
# final divert; no stitch to skip in sects188/247).
def _gold_take(sid, n):
    return ("+ [Take %d Gold Crowns.] **Take %d Gold Crowns.** ->\n" % (n, n)
            + "    ~ temp gb%d = gold\n" % sid
            + "    ~ add_gold(%d)\n" % n
            + "    { gold - gb%d > 0:\n" % sid
            + "        {\"\"}**Took {gold - gb%d} Gold Crowns. Gold: {gold}.**\n" % sid
            + "    }\n"
            + "    { gold - gb%d == 0:\n" % sid
            + "        {\"\"}**Pouch full. No Gold Crowns taken. Gold: {gold}.**\n"
            + "    }\n"
            + "+ [Leave the %d Gold Crowns.] **Leave the %d Gold Crowns.** ->\n" % (n, n)
            + "-\n")


def _pay_print(sid, expr, suffix=""):
    return ("~ temp paid%d = b16_pay_gold(%s)\n" % (sid, expr)
            + "{\"\"}**Paid {paid%d} Gold Crowns%s. Gold: {gold}.**\n" % (sid, suffix))


def _gate(target, cond):
    return ("regex",
            r"\+ (\[[^\n]*?-> sect" + str(target) + r"\n)",
            r"+ {" + cond + r"} \1")


def _hdr(sid, comment):
    return ("str", "=== sect%d ===\n" % sid,
            "=== sect%d ===\n// P2: %s\n" % (sid, comment))


def _riddle(target, fallback):
    return ("str", "-> sect%d\n" % fallback,
            "+ [Answer %d.] **Answer %d.** -> sect%d\n" % (target, target, target)
            + "+ [Incorrect or cannot answer.] **Incorrect or cannot answer.** -> sect%d\n" % fallback)


def _restore(n):
    return ("~ lw_end = lw_end + %d\n" % n
            + "{ lw_end > lw_end_max:\n"
            + "    ~ lw_end = lw_end_max\n"
            + "}\n"
            + "{lw_dead:\n"
            + "    -> game_over\n"
            + "}\n"
            + "{lw_dead == 0:\n"
            + "    {\"\"}**Restored %d ENDURANCE. (END: {lw_end})**\n" % n
            + "}\n")


def _restore_full():
    return ("~ lw_end = lw_end_max\n"
            + "{lw_dead:\n"
            + "    -> game_over\n"
            + "}\n"
            + "{lw_dead == 0:\n"
            + "    {\"\"}**Restored ENDURANCE to original level. (END: {lw_end})**\n"
            + "}\n")


def _loss(n):
    return ("~ lw_end = lw_end - %d\n" % n
            + "~ check_death()\n"
            + "{lw_dead:\n"
            + "    -> game_over\n"
            + "}\n"
            + "{lw_dead == 0:\n"
            + "    {\"\"}**Lost %d ENDURANCE. (END: {lw_end})**\n" % n
            + "}\n")


def _lose_n(n):
    return "-> b16_lose_n_pack_items(%d) ->\n" % n


def _forced_special(var, label):
    return ("{ " + var + " == 0:\n"
            + "    ~ " + var + " = 1\n"
            + "    {\"\"}**Recorded " + label + " (Special).**\n"
            + "}\n")


def _deathstaff_take():
    return ("~ b16_has_deathstaff = 1\n"
            + "{ b16_has_helshezag == 1:\n"
            + "    ~ b16_has_helshezag = 0\n"
            + "    {\"\"}**Helshezag destroyed by the Deathstaff.**\n"
            + "}\n"
            + "{\"\"}**Took Deathstaff (Special).**\n")


def _pay_or_all_item(sid, amount_expr, amount_label):
    # gold >= amount: pay amount; else pay all gold + lose 1 Backpack item.
    return ("{ gold >= %s:\n" % amount_expr
            + "    ~ temp pa%d = b16_pay_gold(%s)\n" % (sid, amount_expr)
            + "    {\"\"}**Paid {pa%d} Gold Crowns. Gold: {gold}.**\n" % sid
            + "- else:\n"
            + "    ~ temp pb%d = b16_pay_gold(gold)\n" % sid
            + "    { pb%d > 0:\n" % sid
            + "        {\"\"}**Paid {pb%d} Gold Crowns (all you had, %s). Gold: {gold}.**\n" % (sid, amount_label)
            + "    }\n"
            + "    { pb%d == 0:\n" % sid
            + "        {\"\"}**No Gold Crowns to pay. Gold: {gold}.**\n"
            + "    }\n"
            + "    ~ temp lt%d = b16_lose_one_pack_item()\n" % sid
            + "    { lt%d == 1:\n" % sid
            + "        {\"\"}**Lost {b16_lost_item} (Backpack).**\n"
            + "    }\n"
            + "    { lt%d == 0:\n" % sid
            + "        {\"\"}**No Backpack items to lose.**\n"
            + "    }\n"
            + "}\n")


def _fur_buy(tag, var, label, price):
    return ("    + [%s (%d Gold Crowns).] **%s (%d Gold Crowns).** ->\n" % (label, price, label, price)
            + "        { gold >= %d and has_backpack == 1 and pack_used() < pack_cap and %s == 0:\n" % (price, var)
            + "            ~ %s = 1\n" % var
            + "            ~ temp paid226%s = b16_pay_gold(%d)\n" % (tag, price)
            + "            {\"\"}**Paid {paid226%s} Gold Crowns. Gold: {gold}.**\n" % tag
            + "            {\"\"}**Took %s (Backpack).**\n" % label
            + "            -> sect174\n"
            + "        - else:\n"
            + "            {\"\"}**Cannot buy %s.**\n" % label
            + "            -> sect77\n"
            + "        }\n")


def _draft_loss_block(n):
    return ("~ lw_end = lw_end - %d\n" % n + "~ check_death()\n"
            + "{lw_dead:\n" + "    -> game_over\n" + "}\n")


PATCHES = {
    1: [("str", T_ITEM,
         "// P2: R1 Scroll recorded as Special coded (forced take, no space; single ->105 kept)\n"
         + _forced_special("b16_has_scroll", "Scroll"))],
    4: [("str", T_ITEM,
         "// P2: erase 3 Backpack items + -2 END coded (deterministic lose order; single ->157 kept)\n"
         + _lose_n(3) + _loss(2))],
    6: [("str", T_ITEM,
         "// P2: FP no txn beyond riddle answer (correct-answer sect fn4; Deathstaff-thrust flavour, held via takes sects57/92/157/225; single ->246 kept)\n")],
    18: [("str", T_ITEM,
          "// P2: erase second Backpack item coded as deterministic lose-one (exact list position inexpressible with unordered toggles; single ->300 kept)\n"
          + _lose_n(1))],
    21: [("str", T_GOLD,
          "// P2: R1 refill fee coded (1 GC: gold>=1 pay 1 loud; else fn6 all-gold + lose 1 Backpack item, else cost disregarded loud; Kai-alchemy/money/Backpack-item legs to sects294/169/108 kept open)\n"
          + "{ gold >= 1:\n"
          + "    ~ temp paid21 = b16_pay_gold(1)\n"
          + "    {\"\"}**Paid {paid21} Gold Crowns (refill). Gold: {gold}.**\n"
          + "- else:\n"
          + "    ~ temp lt21 = b16_lose_one_pack_item()\n"
          + "    { lt21 == 1:\n"
          + "        {\"\"}**Lost {b16_lost_item} (Backpack) for the refill.**\n"
          + "    }\n"
          + "    { lt21 == 0:\n"
          + "        {\"\"}**No Gold Crowns or Backpack items for the refill; cost disregarded.**\n"
          + "    }\n"
          + "}\n")],
    24: [("str", T_ITEM,
          "// P2: hut list takes Broadsword/Axe/Sword(Short Sword)/Quiver/4Arrows/Bow/Dagger(3)/Quarterstaff (single ->218 kept)\n"
          + _offers(["Broadsword", "Axe", "Sword"])
          + _quiver_take()
          + _arrows_take(24, 4)
          + _bow_offer()
          + _offers(["Dagger", "Quarterstaff"]))],
    26: [("str", T_LINK,
          "// P2: -5 kept as coded (Deathstaff-use cost on the sect345 win-using route; single ->278 kept)\n")],
    28: [("str", T_LINK,
          "// P2: -8 kept as coded (single ->239 kept)\n")],
    29: [("str", T_ITEM,
          "// P2: possession gates Sommerswerd->135 / Deathstaff->213 coded below (Bow leg left open, bow-strict firing is P9; do-none leg kept open)\n"),
         _gate(135, "has_sommerswerd() == 1"),
         _gate(213, "b16_has_deathstaff == 1")],
    30: [_hdr(30, "KaiSurge+SunLord gate 229 (142 open, declinable)"),
         _gate(229, KS_SL)],
    33: [("str", T_GOLD + T_ITEM,
          "// P2: +6 Gold Crowns taken coded + food for 1 Meal taken (forced gains, actual prints; single ->16 kept)\n"
          + _gold_gain(33, 6) + _meal_forced(33, 1))],
    38: [("str", T_GOLD + T_ITEM,
          "// P2: pick also = Gold Crowns stolen + Backpack items missing coded below after the P1 END loss (single ->341 kept)\n"),
         ("str", "{\"\"}**Lost {pick38} END. (END: {lw_end})**\n-> sect341\n",
          "{\"\"}**Lost {pick38} END. (END: {lw_end})**\n"
          + "~ temp paid38 = b16_pay_gold(pick38)\n"
          + "{ paid38 > 0:\n"
          + "    {\"\"}**Lost {paid38} Gold Crowns. Gold: {gold}.**\n"
          + "}\n"
          + "{ paid38 == 0:\n"
          + "    {\"\"}**No Gold Crowns to lose. Gold: {gold}.**\n"
          + "}\n"
          + "-> b16_lose_n_pack_items(pick38) ->\n"
          + "-> sect341\n")],
    41: [("str", T_ITEM,
          "// P2: FP no txn (procession/torch flavour; single ->250 kept)\n")],
    43: [("str", T_ITEM,
          "// P2: FP no txn (terminal game_over flavour kept)\n")],
    44: [("str", T_GOLD + T_ITEM,
          "// P2: FP no txn (gold-vein treasure flavour; -4 kept as coded on the ->327 leg)\n")],
    45: [("str", T_ITEM,
          "// P2: Platinum Amulet recorded as Special coded (forced take, max-Special discard not modelled; single ->297 kept)\n"
          + _forced_special("b16_has_platinum_amulet", "Platinum Amulet"))],
    46: [("str", T_LINK,
          "// P2: restore END to original level coded basic full restore (P3 actual-delta upgrade; single ->29 kept)\n"
          + _restore_full())],
    57: [_hdr(57, "Deathstaff take coded below (Special; Helshezag destroyed if held fn7; single ->270 kept)"),
         ("str", "~ end_section_healing(0)\n",
          "~ end_section_healing(0)\n" + _deathstaff_take())],
    58: [("str", T_LINK,
          "// P2: +5 END restore coded basic (single ->85 kept)\n" + _restore(5))],
    60: [("str", T_GOLD,
          "// P2: FP no gold txn in sect (keyword flavour only); GrandHuntmastery+SunLord gate 158 coded below (52 open, declinable; Somm Plane +4 CS fn8 ruled deferred-no-hook at P10, final held R1/R2/R3, no code)\n"),
         _gate(158, GH_SL)],
    61: [("str", T_ITEM,
          "// P2: FP no txn (carcass-observe choices 17/88 kept open)\n")],
    62: [("str", T_GOLD + T_ITEM,
          "// P2: 1 Gold Crown horse fee coded (10 GC information payment deducted at sect287 on this route; R1: Paid print only when paid>0 else loud no-gold line, no source fallback; single ->21 kept)\n"
          + "~ temp paid62 = b16_pay_gold(1)\n"
          + "{ paid62 > 0:\n"
          + "    {\"\"}**Paid {paid62} Gold Crowns (horse fee). Gold: {gold}.**\n"
          + "}\n"
          + "{ paid62 == 0:\n"
          + "    {\"\"}**No Gold Crowns for the horse fee; fee disregarded.**\n"
          + "}\n")],
    63: [("str", T_ITEM,
          "// P2: FP no txn (steal-Deathstaff narrative only; take coded at the grab sects225/94-route and sects57/92/157; single ->50 kept)\n")],
    64: [("str", T_GOLD + T_ITEM,
          "// P2: pick = Gold Crowns paid coded below (insufficient: all gold + 1 Backpack item per sect text; single ->8 kept)\n"),
         ("str", "{\"\"}**You pick {pick64}.**\n-> sect8\n",
          "{\"\"}**You pick {pick64}.**\n" + _pay_or_all_item(64, "pick64", "pick")
          + "-> sect8\n")],
    70: [("str", T_ITEM,
          "// P2: Runic Disc picked up + recorded as Special coded (forced take; single ->341 kept)\n"
          + _forced_special("b16_has_runic_disc", "Runic Disc"))],
    71: [("str", T_LINK,
          "// P2: -12 kept as coded (single ->200 kept)\n")],
    72: [("str", T_ITEM,
          "// P2: FP no txn (Deathstaff-grip flavour; single ->164 kept)\n")],
    75: [("str", T_GOLD,
          "// P2: FP no txn (interrogation flavour, no gold amount; single ->247 kept)\n")],
    76: [("str", T_ITEM,
          "// P2: FP no txn (robe disguise flavour; single ->93 kept)\n")],
    82: [("str", T_ITEM,
          "// P2: erase all hand weapons coded (Bow flag excluded, not a LIST hand weapon; single ->124 kept; R3 zero-count print guarded)\n"
          + "~ temp nw82 = LIST_COUNT(weapons)\n"
          + "~ weapons = ()\n"
          + "{ nw82 > 0:\n"
          + "    {\"\"}**Erased {nw82} hand weapons. Weapons: {weapons}.**\n"
          + "}\n"
          + "{ nw82 == 0:\n"
          + "    {\"\"}**No hand weapons to erase. Weapons: {weapons}.**\n"
          + "}\n")],
    84: [("str", T_ITEM,
          "// P2: Black Amulet recorded as Special coded (forced take before the square exits; choices 16/332/161/287 kept open)\n"
          + _forced_special("b16_has_black_amulet", "Black Amulet"))],
    89: [("str", T_LINK,
          "// P2: +3 END restore coded basic (single ->279 kept)\n" + _restore(3))],
    91: [("str", T_MEAL + T_LINK,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b16_require_meal; P3 upgrades variants) + -3 rest loss kept as coded (single ->285 kept)\n"
          + _meal_code(91))],
    92: [("str", T_ITEM,
          "// P2: erase 2 Backpack items (bolt-hit Backpack) + Deathstaff take coded (Helshezag destroyed if held fn9; single ->270 kept)\n"
          + _lose_n(2) + _deathstaff_take())],
    93: [("str", T_ITEM,
          "// P2: GrandPathsmanship gate 243 coded below (184 open, declinable; Scion-kai footnote alternative to 243 needs completed-books state, deferred WIZ/P10)\n"),
         _gate(243, "b16_has_gm(GrandPathsmanship) == 1")],
    94: [("str", T_LINK,
          "// P2: Deathstaff held + Helshezag erased coded here (sect34 grab route, fn7 incident) + -5 kept as coded below (single ->318 kept)\n"
          + _deathstaff_take())],
    101: [("str", T_LINK,
           "// P2: -8 kept as coded (single ->195 kept)\n")],
    105: [("str", T_ITEM,
           "// P2: FP no txn (prior-visit Aarnak choices 315/202 kept open as self-declaration, B15 sect25 precedent; readability split below)\n")],
    106: [("str", T_NAV,
           "// P2: Bow possession gate 254 coded below (152 open, declinable; bow-strict firing is P9)\n"),
          _gate(254, "b16_has_bow == 1")],
    108: [("str", T_ITEM + T_LINK,
           "// P2: lose top Backpack item coded as deterministic lose-one (exact list-top inexpressible with unordered toggles; single ->323 kept)\n"
           + _lose_n(1))],
    110: [("str", T_ITEM,
           "// P2: FP no txn beyond riddle answer (correct-answer sect fn11; Deathstaff-thrust flavour, held via takes; single ->246 kept)\n")],
    111: [_hdr(111, "KaiSurge+SunLord gate 229 (142 open, declinable)"),
          _gate(229, KS_SL)],
    112: [("str", T_MEAL + T_LINK,
           "// P2: 2-Meal structure coded as two basic require_meal calls (GH-exempt; 1 Meal held -> one starve -3; 0 Meals -> -6; P3 upgrades variants; single ->61 kept)\n"
           + _meal_code(112, "a") + _meal_code(112, "b"))],
    115: [("str", T_ITEM,
           "// P2: FP no txn (directions flavour; single ->332 kept)\n")],
    117: [_hdr(117, "+3 END restore + surplus 2 Meals coded below (single ->8 kept)"),
          ("str", "~ end_section_healing(0)\n",
           "~ end_section_healing(0)\n"
           + "// P2: +3 END restore coded basic + surplus 2 Meals taken (forced gain, actual print; P3 actual-delta upgrade)\n"
           + _restore(3) + _meal_forced(117, 2))],
    122: [("str", T_ITEM,
           "// P2: deduct 1 Meal given as food coded (possession-conditional; single ->277 kept)\n"
           + "~ temp mb122 = meals\n"
           + "{ meals > 0:\n"
           + "    ~ meals = meals - 1\n"
           + "    {\"\"}**Gave 1 Meal. Meals: {meals}.**\n"
           + "}\n"
           + "{ mb122 == 0:\n"
           + "    {\"\"}**No Meal to give.**\n"
           + "}\n")],
    124: [("str", T_ITEM,
           "// P2: FP no txn (prayer flavour; single ->150 kept)\n")],
    131: [("str", T_ITEM,
           "// P2: weapon disintegrated coded below (deterministic lose-one-weapon; pick END loss kept as coded P1; single ->80 kept)\n"),
          ("str", "{\"\"}**You pick {pick131}.**\n",
           "{\"\"}**You pick {pick131}.**\n-> b16_lose_one_weapon ->\n")],
    134: [("str", T_ITEM,
           "// P2: FP no txn (terminal game_over flavour kept)\n")],
    137: [("str", T_ITEM,
           "// P2: FP no txn (search routing choice 289/143 kept open; list takes coded at sect289)\n")],
    138: [("str", T_LINK,
           "// P2: -3 kept as coded (Deathstaff-use cost; single ->46 kept)\n")],
    143: [("str", T_ITEM,
           "// P2: RunicDisc+1 / Sommerswerd-3 / rank-above-Guardian+1-per-level mods coded below into the P1 roll (silent partition <=4->322 else->192 kept)\n"),
          ("str", "{ b16_has_gm(Assimilance) == 1:\n    ~ roll = roll + 2\n}\n",
           "{ b16_has_gm(Assimilance) == 1:\n    ~ roll = roll + 2\n}\n"
           + "{ b16_has_runic_disc == 1:\n    ~ roll = roll + 1\n}\n"
           + "{ has_sommerswerd() == 1:\n    ~ roll = roll - 3\n}\n"
           + "~ temp gc143 = b16_gm_count()\n"
           + "{ gc143 > 5:\n    ~ roll = roll + gc143 - 5\n}\n")],
    150: [("str", T_ITEM,
           "// P2: RunicDisc+1 / Sommerswerd-but-not-Korlinium-3 / rank-above-Guardian+1-per-level mods coded below into the P1 roll (silent partition <=4->322 else->192 kept)\n"),
          ("str", "{ b16_has_gm(Assimilance) == 1:\n    ~ roll = roll + 2\n}\n",
           "{ b16_has_gm(Assimilance) == 1:\n    ~ roll = roll + 2\n}\n"
           + "{ b16_has_runic_disc == 1:\n    ~ roll = roll + 1\n}\n"
           + "{ has_sommerswerd() == 1 and b16_has_korlinium == 0:\n    ~ roll = roll - 3\n}\n"
           + "~ temp gc150 = b16_gm_count()\n"
           + "{ gc150 > 5:\n    ~ roll = roll + gc150 - 5\n}\n")],
    153: [_hdr(153, "Telegnosis+SunLord gate 193 (Kai-alchemy leg 127 + sink leg 232 kept open declinable; P10 formalizes plain legs)"),
          _gate(193, "b16_has_gm(Telegnosis) == 1 and b16_is_sun_lord() == 1")],
    155: [("str", T_MEAL,
           "// P2: +3 END restore coded basic + surplus 2 Meals taken coded (forced gain, actual print; P3 actual-delta upgrade; single ->338 kept)\n"
           + _restore(3) + _meal_forced(155, 2))],
    157: [_hdr(157, "Deathstaff take coded below (Special; Helshezag destroyed if held fn12; single ->270 kept)"),
          ("str", "~ end_section_healing(0)\n",
           "~ end_section_healing(0)\n" + _deathstaff_take())],
    159: [("str", T_MEAL + T_ITEM,
           "// P2: meal structure GrandHuntmastery-exempt basic coded below after the coded -3 rest loss (b16_require_meal; P3 upgrades variants)\n"),
          ("str", _draft_loss_block(3),
           _draft_loss_block(3) + _meal_code(159))],
    160: [("str", T_ITEM,
           "// P2: FP no txn (terminal game_over flavour kept)\n")],
    164: [("str", T_ITEM + T_LINK,
           "// P2: FP no txn beyond the grid (symbols flavour) + numbered divert coded below: Answer 6 correct (fn4/fn13), Incorrect-or-cannot ->235 kept\n"),
          _riddle(6, 235)],
    169: [("str", T_GOLD + T_ITEM + T_LINK,
           "// P2: pay 5 Gold Crowns coded (insufficient: all gold + 1 Backpack item per sect text; single ->323 kept)\n"
           + _pay_or_all_item(169, "5", "five"))],
    176: [("str", T_LINK,
           "// P2: -2 kept as coded (single ->200 kept)\n")],
    179: [("str", T_ITEM,
           "// P2: Sommerswerd possession gate 58 coded below (97 open, declinable); -3 wound kept as coded\n"),
          _gate(58, "has_sommerswerd() == 1")],
    180: [("str", T_ITEM,
           "// P2: FP no txn (bow-dismissed flavour; combat coded P1, win->317 kept; bow-strict is P9)\n")],
    183: [("str", T_LINK,
           "// P2: erase 1 Arrow coded (clamped at 0; single ->325 kept)\n"
           + "~ temp ab183 = b16_arrows\n"
           + "{ ab183 > 0:\n"
           + "    ~ b16_arrows = b16_arrows - 1\n"
           + "    {\"\"}**Erased 1 Arrow. Arrows: {b16_arrows}.**\n"
           + "}\n"
           + "{ ab183 == 0:\n"
           + "    {\"\"}**No Arrows to erase.**\n"
           + "}\n")],
    188: [("str", T_ITEM,
           "// P2: battlefield list takes 6Arrows/Comb/Broadsword/Dagger/Pipe/Sword/Spyglass/3Meals/Blanket/20GC (single ->223 kept)\n"
           + _arrows_take(188, 6)
           + _tl_pack("b16_has_comb", "Comb")
           + _offers(["Broadsword", "Dagger"])
           + _tl_pack("b16_has_pipe", "Pipe")
           + _offers(["Sword"])
           + _tl_pack("b16_has_spyglass", "Spyglass")
           + _meal_partial_take(188, 3)
           + _tl_pack("b16_has_blanket", "Blanket")
           + _gold_take(188, 20))],
    189: [("str", T_LINK,
           "// P2: numbered divert coded below: Answer 10 correct (fn5/fn14), Incorrect-or-cannot ->216 kept\n"),
          _riddle(10, 216)],
    199: [("str", T_ITEM,
           "// P2: Black Token recorded as Special coded (forced take; single ->156 kept)\n"
           + _forced_special("b16_has_black_token", "Black Token"))],
    203: [("str", T_LINK,
           "// P2: -3 kept as coded (single ->339 kept)\n")],
    205: [_hdr(205, "KaiSurge+SunLord gate 229 (142 open, declinable)"),
          _gate(229, KS_SL)],
    207: [("str", T_MEAL + T_LINK,
           "// P2: meal structure GrandHuntmastery-exempt basic + +3 END invigorated restore coded basic (b16_require_meal; P3 upgrades variants/actual-delta; single ->285 kept)\n"
           + _meal_code(207) + _restore(3))],
    210: [("str", T_ITEM,
           "// P2: erase second Backpack item coded as deterministic lose-one (exact list position inexpressible with unordered toggles; single ->300 kept)\n"
           + _lose_n(1))],
    218: [("str", T_ITEM,
           "// P2: Black Token possession gate 349 coded below (121 open, declinable)\n"),
          _gate(349, "b16_has_black_token == 1")],
    222: [("str", T_MEAL + T_LINK,
           "// P2: meal structure GrandHuntmastery-exempt basic (b16_require_meal; P3 upgrades variants; single ->61 kept)\n"
           + _meal_code(222))],
    224: [("str", T_ITEM,
           "// P2: Sommerswerd possession gate 166 coded below (204 open, declinable)\n"),
          _gate(166, "has_sommerswerd() == 1")],
    226: [("str", T_GOLD,
          "// P2: shop purchase leg coded below as priced sub-choices (R1: full slate coded Mitts5/Wolfskin12/Wildcat12/Bearskin16/WhiteWolf18/Kalkoth20/Corvayl35 as Backpack toggles + Information5; gold/pack gates inside sub-choices, cannot-buy ->77; ->174 kept, not-buy leg 77 kept open)\n"),
          ("str", "+ [Purchase any, deduct the appropriate amount of Gold Crowns.] **Purchase any, deduct the appropriate amount of Gold Crowns.** -> sect174\n",
           "+ [Purchase any, deduct the appropriate amount of Gold Crowns.] **Purchase any, deduct the appropriate amount of Gold Crowns.** ->\n"
           + _fur_buy("a", "b16_has_mitts", "Coney-skin Mitts", 5)
           + _fur_buy("b", "b16_has_wolfskin_cloak", "Wolfskin Cloaks", 12)
           + _fur_buy("c", "b16_has_wildcat_pelt", "Wildcat Pelts", 12)
           + _fur_buy("d", "b16_has_bearskin_cloak", "Bearskin Cloaks", 16)
           + _fur_buy("f", "b16_has_white_wolf_pelt", "White Wolf Pelts", 18)
           + _fur_buy("g", "b16_has_kalkoth_hide", "Kalkoth Hides", 20)
           + _fur_buy("h", "b16_has_corvayl_cloak", "Black Corvayl Cloaks", 35)
           + "    + [Information (5 Gold Crowns).] **Information (5 Gold Crowns).** ->\n"
           + "        { gold >= 5:\n"
           + "            ~ temp paid226e = b16_pay_gold(5)\n"
           + "            {\"\"}**Paid {paid226e} Gold Crowns. Gold: {gold}.**\n"
           + "            -> sect174\n"
           + "        - else:\n"
           + "            {\"\"}**Cannot buy Information.**\n"
           + "            -> sect77\n"
           + "        }\n")],
    225: [_hdr(225, "Deathstaff take coded below (Special; wrench take on the sect34 non-Helshezag route; single ->270 kept)"),
          ("str", "~ end_section_healing(0)\n",
           "~ end_section_healing(0)\n" + _deathstaff_take())],
    235: [("str", T_ITEM + T_LINK,
           "// P2: FP no txn beyond the second grid (symbols flavour) + numbered divert coded below: Answer 110 correct (fn11/fn15), Incorrect-or-cannot ->141 kept\n"),
          _riddle(110, 141)],
    247: [("str", T_ITEM,
           "// P2: satchel list takes 80GC(clamped to pouch cap)/3Meals/Quiver+3Arrows/Wine/Spyglass/Ruby Ring (single ->223 kept)\n"
           + _gold_take(247, 80)
           + _meal_partial_take(247, 3)
           + _quiver_take()
           + _arrows_take(247, 3)
           + _tl_pack("b16_has_wine", "Bottle of Wine")
           + _tl_pack("b16_has_spyglass", "Spyglass")
           + _tl_pack("b16_has_ruby_ring", "Ruby Ring"))],
    248: [("str", T_MEAL + T_LINK,
           "// P2: meal structure GrandHuntmastery-exempt basic (b16_require_meal; P3 upgrades variants; single ->61 kept)\n"
           + _meal_code(248))],
    250: [("str", T_ITEM,
           "// P2: FP no txn (prior-visit Kaag/Mogaruith choices 224/295 kept open as self-declaration)\n")],
    254: [("str", T_ITEM,
           "// P2: FP no txn (Platinum-Amulet/bow narrative flavour; combat coded P1, win->90 kept)\n")],
    261: [("str", T_ITEM,
           "// P2: FP no txn (Deathstaff-grab plan flavour; RNT run sect171 coded P1, take coded at grab sect225)\n")],
    265: [("str", T_ITEM,
           "// P2: Kai-screen gate 78 coded below (331 open, declinable)\n"),
          _gate(78, "b16_has_gm(KaiScreen) == 1")],
    266: [("str", T_LINK,
           "// P2: -4 kept as coded (single ->200 kept)\n")],
    272: [("str", T_ITEM,
           "// P2: erase second Backpack item coded as deterministic lose-one (exact list position inexpressible with unordered toggles; single ->300 kept)\n"
           + _lose_n(1))],
    273: [("str", T_LINK,
           "// P2: erase Dagger of Vashna coded (Special toggle cleared if held; single ->132 kept)\n"
           + "{ b16_has_vashna == 1:\n"
           + "    ~ b16_has_vashna = 0\n"
           + "    {\"\"}**Erased Dagger of Vashna (Special).**\n"
           + "}\n")],
    283: [_hdr(283, "KaiSurge+SunLord gate 229 (142 open, declinable)"),
          _gate(229, KS_SL)],
    285: [("str", T_ITEM,
           "// P2: FP no txn (river parity flavour; RNT coded P1, branches 87/172 kept)\n")],
    286: [("str", T_ITEM,
           "// P2: FP no txn (Deathstaff exposition flavour; single ->63 kept)\n")],
    287: [("str", T_GOLD,
           "// P2: pay-10 leg coded below (R1: gold>=10 inside-tunnel gate, cannot-pay ->185 refuse route; Refuse leg 185 kept open)\n"),
          ("str", "+ [Erase 10 Gold Crowns from your Action Chart.] **Erase 10 Gold Crowns from your Action Chart.** -> sect62\n",
           "+ [Erase 10 Gold Crowns from your Action Chart.] **Erase 10 Gold Crowns from your Action Chart.** ->\n"
           + "    { gold >= 10:\n"
           + "        ~ temp paid287 = b16_pay_gold(10)\n"
           + "        {\"\"}**Paid {paid287} Gold Crowns. Gold: {gold}.**\n"
           + "        -> sect62\n"
           + "    - else:\n"
           + "        {\"\"}**Cannot pay 10 Gold Crowns.**\n"
           + "        -> sect185\n"
           + "    }\n")],
    289: [("str", T_ITEM + T_LINK,
           "// P2: hut list takes 3Meals/Quiver/4Arrows/Bow/Dagger(3)/Tinderbox/Rope/Wine (single ->143 kept)\n"
           + _meal_partial_take(289, 3)
           + _quiver_take()
           + _arrows_take(289, 4)
           + _bow_offer()
           + _offers(["Dagger"])
           + _tl_pack("b16_has_tinderbox", "Tinderbox")
           + _tl_pack("b16_has_rope", "Rope")
           + _tl_pack("b16_has_wine", "Bottle of Wine"))],
    290: [("str", T_GOLD + T_ITEM,
           "// P2: gold-left-by-pick-range coded below (P1 pick kept; ranges set pouch to 2/3/5; single ->147 kept)\n"),
          ("str", "{\"\"}**You pick {pick290}.**\n-> sect147\n",
           "{\"\"}**You pick {pick290}.**\n"
           + "~ temp paid290 = b16_pay_gold(gold)\n"
           + "{ pick290 <= 3:\n    ~ add_gold(2)\n}\n"
           + "{ pick290 >= 4 and pick290 <= 7:\n    ~ add_gold(3)\n}\n"
           + "{ pick290 >= 8:\n    ~ add_gold(5)\n}\n"
           + "{\"\"}**Gold Crowns left: {gold}.**\n"
           + "-> sect147\n")],
    293: [("str", T_ITEM,
           "// P2: +3 END restore coded basic + optional up-to-2 Meals gather coded as Take/Leave choice (R1: source permissive If-you-wish/may-take, was forced; P3 actual-delta upgrade; single ->18 kept)\n"
           + _restore(3) + _meal_partial_take(293, 2))],
    294: [("str", T_ITEM,
           "// P2: FP no txn (Black Amulet shown flavour; take coded at sect84; single ->215 kept)\n")],
    295: [("str", T_ITEM,
           "// P2: Sommerswerd possession gate 166 coded below (204 open, declinable)\n"),
          _gate(166, "has_sommerswerd() == 1")],
    297: [("str", T_MEAL,
           "// P2: meal structure GrandHuntmastery-exempt basic coded below before the gate legs (b16_require_meal; P3 upgrades variants) + AnimalMastery+Guardian gate 194 coded below (23 open, declinable)\n"
           + _meal_code(297)),
          _gate(194, AM_G)],
    299: [("str", T_LINK,
           "// P2: -9 kept as coded (single ->200 kept)\n")],
    308: [("str", T_ITEM,
          "// P2: weapon disintegrated coded (R1 wielded-class proxy: plain Bow destroyed, else Quarterstaff destroyed, else wielded weapon survives loud; Silver Bow retained per p10-silver ruling; single ->80 kept)\n"
          + "~ temp destroyed308 = 0\n"
          + "{ b16_has_bow == 1:\n"
          + "    ~ b16_has_bow = 0\n"
          + "    ~ destroyed308 = 1\n"
          + "    {\"\"}**Bow destroyed.**\n"
          + "}\n"
          + "{ destroyed308 == 0 and weapons ? Quarterstaff:\n"
          + "    ~ weapons -= Quarterstaff\n"
          + "    ~ destroyed308 = 1\n"
          + "    {\"\"}**Quarterstaff destroyed. Weapons: {weapons}.**\n"
          + "}\n"
          + "{ destroyed308 == 0:\n"
          + "    {\"\"}**Your wielded weapon survives the blast.**\n"
          + "}\n")],
    316: [("str", T_ITEM,
           "// P2: glowing Token erased coded below (Black Token consumed) + Kai-screen+2 RNT mod coded into the P1 roll (Assim+3 kept; silent partition <=6->245 else->41 kept)\n"
           + "{ b16_has_black_token == 1:\n"
           + "    ~ b16_has_black_token = 0\n"
           + "    {\"\"}**Erased Black Token (Special).**\n"
           + "}\n"),
          ("str", "{ b16_has_gm(Assimilance) == 1:\n    ~ roll = roll + 3\n}\n",
           "{ b16_has_gm(Assimilance) == 1:\n    ~ roll = roll + 3\n}\n"
           + "{ b16_has_gm(KaiScreen) == 1:\n    ~ roll = roll + 2\n}\n")],
    322: [("str", T_ITEM,
           "// P2: FP no txn (terminal game_over flavour kept)\n")],
    323: [("str", T_ITEM,
           "// P2: FP no txn (Black Amulet shown flavour; take coded at sect84; single ->215 kept)\n")],
    327: [("str", T_ITEM,
           "// P2: FP no txn (weapon-drawn flavour; single ->173 kept)\n")],
    330: [("str", T_ITEM,
           "// P2: FP no txn beyond P1 arrow-spend coding (pick>=arrows erase-all->268 else deduct->167 kept; bow-strict entry/firing gates are P9)\n")],
    332: [("str", T_GOLD + T_ITEM,
           "// P2: 1 Gold Crown horse fee coded (fn16 fallback coded: no gold -> give 1 Backpack item; single ->21 kept)\n"
           + "~ temp paid332 = b16_pay_gold(1)\n"
           + "{ paid332 > 0:\n"
           + "    {\"\"}**Paid {paid332} Gold Crowns. Gold: {gold}.**\n"
           + "}\n"
           + "{ paid332 == 0:\n"
           + "    {\"\"}**No Gold Crowns for the fee.**\n"
           + "}\n"
           + "{ paid332 == 0:\n"
           + "    ~ temp lt332 = b16_lose_one_pack_item()\n"
           + "    { lt332 == 1:\n"
           + "        {\"\"}**Lost {b16_lost_item} (Backpack).**\n"
           + "    }\n"
           + "    { lt332 == 0:\n"
           + "        {\"\"}**No Backpack items to lose.**\n"
           + "    }\n"
           + "}\n")],
    334: [("str", T_ITEM,
           "// P2: FP no txn (Automatons flavour; combat coded P1, evade->153/win->240 kept)\n")],
    335: [("str", T_LINK,
           "// P2: restore END to original level coded basic full restore (P3 actual-delta upgrade; single ->64 kept)\n"
           + _restore_full())],
    345: [("str", T_ITEM,
           "// P2: FP no txn beyond the P1 Deathstaff election (possession via takes sects57/92/157/225 + grab-route sect94 coded at P2; weapon-class / GWM Quarterstaff-Spear fn17 alternative coded at R1 via delta345 (enrich_p1))\n")],
    347: [("str", T_MEAL + T_LINK,
           "// P2: meal structure GrandHuntmastery-exempt basic (b16_require_meal; P3 upgrades variants; single ->296 kept)\n"
           + _meal_code(347))],
    349: [_hdr(349, "GrandHuntmastery+SunLord gate 237 (Kai-alchemy leg 86 + fallback 186 kept open declinable; P10 formalizes plain legs)"),
          _gate(237, GH_SL)],
    350: [("str", T_ITEM,
           "// P2: Deathstaff erased coded (terminal; ->END kept)\n"
           + "{ b16_has_deathstaff == 1:\n"
           + "    ~ b16_has_deathstaff = 0\n"
           + "    {\"\"}**Erased Deathstaff (Special).**\n"
           + "}\n")],
}

# R1: survivor Lost prints for draft-coded fixed losses (B14/B15 pattern;
# amounts censused vs source; all death-guarded in draft code).
def _survivor_print(n):
    return ("{lw_dead == 0:\n"
            + "    {\"\"}**Lost %d ENDURANCE. (END: {lw_end})**\n" % n + "}\n")


SILENT_LOSS_R1 = {19: 3, 26: 5, 28: 8, 44: 4, 68: 2, 71: 12, 73: 5, 91: 3,
                  94: 5, 101: 8, 104: 2, 109: 2, 125: 3, 138: 3, 151: 2,
                  159: 3, 170: 2, 172: 2, 176: 2, 179: 3, 203: 3, 213: 7,
                  264: 6, 266: 4, 270: 5, 271: 10, 299: 9, 310: 2}
for _sid, _n in SILENT_LOSS_R1.items():
    PATCHES.setdefault(_sid, []).append(
        ("str", _draft_loss_block(_n),
         "// P2: R1 survivor Lost print (draft-coded -%d loss)\n" % _n
         + _draft_loss_block(_n) + _survivor_print(_n)))

# R1: honest/named choice labels (conditions/diverts unchanged, legs stay
# open per series open-fallback policy): bare [Do not.] x9 named from the
# positive sibling, rank-only truncated fallbacks x11 expanded to the full
# disjunction naming the discipline, sect106 bow fallback expanded to its
# three possession terms, anaphoric possession fallbacks x28 named, and
# honest-form fallbacks x8 with anaphoric this-skill/Discipline named.
_LABEL_R1 = {
    5: ("Do not.", "Do not fire your Bow.", 136),
    56: ("Do not.", "Do not fire your Bow.", 274),
    88: ("Do not.", "Do not fire an Arrow into the bushes.", 320),
    137: ("Do not.", "Do not search it for useful items.", 143),
    165: ("Do not.", "Do not fire your Bow.", 136),
    192: ("Do not.", "Do not enter the weapons hut.", 218),
    253: ("Do not.", "Do not fire your Bow.", 136),
    259: ("Do not.", "Do not fire your Bow.", 197),
    271: ("Do not.", "Do not use Deliverance.", 39),
    3: ("Yet to attain this level of Kai Mastery.", "Do not possess Grand Nexus or have yet to attain this level of Kai Mastery.", 106),
    30: ("Yet to attain this level of Kai rank.", "Do not possess Kai-surge or have yet to attain this level of Kai rank.", 142),
    60: ("Yet to attain this level of Kai rank.", "Do not possess Grand Huntmastery or have yet to attain this level of Kai rank.", 52),
    83: ("Yet to attain this level of Kai Mastery.", "Do not possess Assimilance or Kai-screen or have yet to attain Guardian rank.", 144),
    87: ("Yet to attain this level of Grand Mastery.", "Do not possess Animal Mastery or have yet to attain this level of Grand Mastery.", 180),
    111: ("Of if you have yet to attain this level of Kai rank.", "Do not possess Kai-surge or have yet to attain this level of Kai rank.", 142),
    205: ("Yet to attain this level of Kai rank.", "Do not possess Kai-surge or have yet to attain this level of Kai rank.", 142),
    276: ("Yet to attain this level of Kai Mastery.", "Do not possess Grand Nexus or have yet to attain this level of Kai Mastery.", 106),
    283: ("Yet to attain this level of Kai rank.", "Do not possess Kai-surge or have yet to attain this level of Kai rank.", 142),
    297: ("Yet to achieve this level of Kai Mastery.", "Do not possess Animal Mastery or have yet to achieve this level of Kai Mastery.", 23),
    326: ("Yet to attain this level of Kai rank.", "Do not possess Kai-screen or have yet to attain this level of Kai rank.", 30),
    106: ("Do not possess this Weapon or do not wish to use it.", "Do not possess a Bow, a Quiver and an Arrow or choose not to fire.", 152),
    8: ("Do not possess this Discipline.", "Do not possess Animal Mastery or choose not to use it.", 2),
    16: ("Do not possess this skill.", "Do not possess Kai-screen or choose not to use it.", 290),
    34: ("Do not possess this Special Item.", "Do not possess Helshezag or choose not to use it.", 225),
    50: ("Do not possess this Special Item.", "Do not possess the Dagger of Vashna or choose not to use it.", 179),
    79: ("Do not possess this Grand Master Discipline.", "Do not possess Kai-alchemy or choose not to use it.", 282),
    93: ("Do not possess this Discipline.", "Do not possess Grand Pathsmanship or choose not to use it.", 184),
    144: ("Do not possess this Special Item.", "Do not possess the Sommerswerd or choose not to use it.", 284),
    163: ("Do not possess this Special Item.", "Do not possess the Sommerswerd or choose not to use it.", 149),
    172: ("Do not possess this Discipline.", "Do not possess Grand Pathsmanship or choose not to use it.", 260),
    173: ("Do not possess this Discipline.", "Do not possess Telegnosis or choose not to use it.", 286),
    178: ("Do not possess this Special Item.", "Do not possess the Black Amulet or choose not to use it.", 45),
    179: ("Do not possess this Special Item.", "Do not possess the Sommerswerd or choose not to use it.", 97),
    182: ("Do not possess this Grand Master Discipline.", "Do not possess Kai-alchemy or choose not to use it.", 69),
    193: ("Do not possess this Grand Master Discipline.", "Do not possess Kai-alchemy or choose not to use it.", 282),
    204: ("Do not possess either of these Special Items.", "Do not possess the Dagger of Vashna or Helshezag or choose not to use either.", 343),
    218: ("Do not possess this Special Item.", "Do not possess the Black Token or choose not to use it.", 121),
    219: ("Do not possess this Special Item.", "Do not possess the Runic Disc or choose not to use it.", 196),
    224: ("Do not possess this Special Item.", "Do not possess the Sommerswerd or choose not to use it.", 204),
    230: ("Do not possess this Discipline.", "Do not possess Grand Pathsmanship or choose not to use it.", 168),
    240: ("Do not possess this Grand Master Discipline.", "Do not possess Kai-alchemy or choose not to use it.", 282),
    242: ("Do not possess mastery of this Discipline.", "Do not possess Kai-screen or choose not to use it.", 101),
    245: ("Do not possess this Grand Master Discipline.", "Do not possess Kai-screen or choose not to use it.", 74),
    249: ("Do not possess this Discipline.", "Do not possess Grand Pathsmanship or choose not to use it.", 260),
    260: ("Do not possess this Special Item.", "Do not possess the Sommerswerd or choose not to use it.", 236),
    265: ("Do not possess this Grand Master Discipline.", "Do not possess Kai-screen or choose not to use it.", 331),
    295: ("Do not possess this Special Item.", "Do not possess the Sommerswerd or choose not to use it.", 204),
    317: ("Do not possess this Discipline.", "Do not possess Grand Pathsmanship or choose not to use it.", 260),
    339: ("Do not possess this Discipline.", "Do not possess Animal Mastery or choose not to use it.", 2),
    17: ("Do not possess this skill or choose not to use it.", "Do not possess Telegnosis or choose not to use it.", 280),
    146: ("Do not possess this skill or choose not to use it.", "Do not possess Telegnosis or choose not to use it.", 280),
    227: ("Do not possess this skill or choose not to use it.", "Do not possess Telegnosis or choose not to use it.", 280),
    128: ("Do not possess this skill or have yet to reach this rank.", "Do not possess Animal Mastery or have yet to reach this rank.", 151),
    133: ("Do not possess this Discipline or have yet to reach this level of Kai Mastery.", "Do not possess Telegnosis or have yet to reach this level of Kai Mastery.", 49),
    309: ("Do not possess this Discipline or have yet to attain this level of Kai rank.", "Do not possess Grand Huntmastery or have yet to attain this level of Kai rank.", 99),
    319: ("Do not possess this skill or have yet to attain this level of Kai Grand Mastership.", "Do not possess Grand Huntmastery or have yet to reach Grand Mastership.", 73),
    320: ("Do not possess this skill or have yet to reach this level of Kai Mastery.", "Do not possess Grand Nexus or have yet to reach this level of Kai Mastery.", 146),
}
for _sid, (_old, _new, _tgt) in _LABEL_R1.items():
    PATCHES.setdefault(_sid, []).append(
        ("str", "+ [%s] **%s** -> sect%d\n" % (_old, _old, _tgt),
         "// P2: R1 honest/named fallback label (condition/divert unchanged; leg stays open)\n"
         + "+ [%s] **%s** -> sect%d\n" % (_new, _new, _tgt)))
# R1: sect349 generic gated label named (condition/divert unchanged).
PATCHES.setdefault(349, []).append(
    ("str", "+ {b16_has_gm(GrandHuntmastery) == 1 and b16_is_sun_lord() == 1} [Use your Discipline.] **Use your Discipline.** -> sect237\n",
     "// P2: R1 named label (was generic Use your Discipline; condition/divert unchanged)\n"
     + "+ {b16_has_gm(GrandHuntmastery) == 1 and b16_is_sun_lord() == 1} [Use Grand Huntmastery.] **Use Grand Huntmastery.** -> sect237\n"))
# R2: next-tier honest/named labels (R1 leftovers; conditions/diverts
# unchanged, legs stay open per series open-fallback policy): sect83
# truncated two-gate complement closed with the elective disjunct, bare
# [Otherwise.] sect153 named by its consequence, Neither/None pronoun
# fallbacks sects200/314/338/349 spelled out to their named positives,
# amount/pronoun offers sect21 (5 GC to sect169) + sect47 (Meal to 122).
_LABEL_R2 = {
    83: ("Do not possess Assimilance or Kai-screen or have yet to attain Guardian rank.",
         "Do not possess Assimilance or Kai-screen as a Guardian, or choose not to use either.", 144),
    153: ("Otherwise.", "Let yourself sink and face the Crypt Spawn.", 232),
    200: ("None of these or choose not to use them.",
          "Do not have a Bow ready, Kai-alchemy or Magi-magic, or choose not to use any of them.", 140),
    314: ("Neither of these Disciplines or do not wish to use them.",
          "Do not possess Kai-alchemy or Magi-magic or choose not to use either.", 37),
    338: ("Neither or choose not to use them.",
          "Do not possess Animal Mastery or have a Bow ready, or choose not to use either.", 257),
    349: ("Neither of the above or choose not to use them.",
          "Neither Kai-alchemy nor Grand Huntmastery at Sun Lord, or choose not to use either.", 186),
    21: ("Offer him some money.", "Offer him 5 Gold Crowns.", 169),
    47: ("Offer it to them.", "Offer them a Meal.", 122),
}
for _sid, (_old, _new, _tgt) in _LABEL_R2.items():
    PATCHES.setdefault(_sid, []).append(
        ("str", "+ [%s] **%s** -> sect%d\n" % (_old, _old, _tgt),
         "// P2: R2 honest/named fallback label (condition/divert unchanged; leg stays open)\n"
         + "+ [%s] **%s** -> sect%d\n" % (_new, _new, _tgt)))
# R3: rank-gated complements closed with the elective disjunct (R1 forms
# were false for possessors at/above the tier rank who decline, cf. R2
# sect83), sect29 none-of-the-above named, sect252 them-pronoun fallback
# spelled out, sect65 anaphoric this-weapon named (conditions/diverts
# unchanged, legs stay open).
_LABEL_R3 = {
    3: ("Do not possess Grand Nexus or have yet to attain this level of Kai Mastery.",
        "Do not possess Grand Nexus as a Sun Knight, or choose not to use it.", 106),
    30: ("Do not possess Kai-surge or have yet to attain this level of Kai rank.",
         "Do not possess Kai-surge as a Sun Lord, or choose not to use it.", 142),
    60: ("Do not possess Grand Huntmastery or have yet to attain this level of Kai rank.",
         "Do not possess Grand Huntmastery as a Sun Lord, or choose not to use it.", 52),
    87: ("Do not possess Animal Mastery or have yet to attain this level of Grand Mastery.",
         "Do not possess Animal Mastery as a Sun Knight, or choose not to use it.", 180),
    111: ("Do not possess Kai-surge or have yet to attain this level of Kai rank.",
          "Do not possess Kai-surge as a Sun Lord, or choose not to use it.", 142),
    205: ("Do not possess Kai-surge or have yet to attain this level of Kai rank.",
          "Do not possess Kai-surge as a Sun Lord, or choose not to use it.", 142),
    276: ("Do not possess Grand Nexus or have yet to attain this level of Kai Mastery.",
          "Do not possess Grand Nexus as a Sun Knight, or choose not to use it.", 106),
    283: ("Do not possess Kai-surge or have yet to attain this level of Kai rank.",
          "Do not possess Kai-surge as a Sun Lord, or choose not to use it.", 142),
    297: ("Do not possess Animal Mastery or have yet to achieve this level of Kai Mastery.",
          "Do not possess Animal Mastery as a Guardian, or choose not to use it.", 23),
    326: ("Do not possess Kai-screen or have yet to attain this level of Kai rank.",
          "Do not possess Kai-screen as a Guardian, or choose not to use it.", 30),
    128: ("Do not possess Animal Mastery or have yet to reach this rank.",
           "Do not possess Animal Mastery as a Guardian, or choose not to use it.", 151),
    133: ("Do not possess Telegnosis or have yet to reach this level of Kai Mastery.",
           "Do not possess Telegnosis as a Sun Knight, or choose not to use it.", 49),
    309: ("Do not possess Grand Huntmastery or have yet to attain this level of Kai rank.",
           "Do not possess Grand Huntmastery as a Guardian, or choose not to use it.", 99),
    319: ("Do not possess Grand Huntmastery or have yet to reach Grand Mastership.",
           "Do not possess Grand Huntmastery as a Guardian, or choose not to use it.", 73),
    320: ("Do not possess Grand Nexus or have yet to reach this level of Kai Mastery.",
           "Do not possess Grand Nexus as a Sun Knight, or choose not to use it.", 146),
    344: ("Do not possess Kai-screen or have yet to attain this Kai rank.",
           "Do not possess Kai-screen as a Guardian, or choose not to use it.", 19),
    29: ("Do none of the above.", "Make no attack on Cadak.", 252),
    252: ("Choose not to use them.",
           "Do not possess Kai-alchemy or Kai-surge or choose not to use either.", 54),
    65: ("Decide not to use this weapon.", "Decide not to use the Deathstaff.", 83),
}
for _sid, (_old, _new, _tgt) in _LABEL_R3.items():
    PATCHES.setdefault(_sid, []).append(
        ("str", "+ [%s] **%s** -> sect%d\n" % (_old, _old, _tgt),
         "// P2: R3 honest/named fallback label (condition/divert unchanged; leg stays open)\n"
         + "+ [%s] **%s** -> sect%d\n" % (_new, _new, _tgt)))

def split_pass(errors):
    """Split sect105 into pages (cut block per sid)."""
    targets = {105: (2,)}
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
            knots[sid] = "".join(lines)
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
PATCHES.setdefault(188, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(247, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(329, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(329, []).append(("str", "// TODO(mech-item)\n", "// P2: source list printed by shared draft Dec 11 (mech-item marker from list items; no new txn)\n"))

def main():
    errors = []
    patches = {k: v for k, v in PATCHES.items() if v}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 16 first (then enrich_p1)")
    if res is None:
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
    for _sid, _need in ((91, "b16_require_meal()"), (112, "b16_require_meal()"),
                        (159, "b16_require_meal()"), (207, "b16_require_meal()"),
                        (222, "b16_require_meal()"), (248, "b16_require_meal()"),
                        (297, "b16_require_meal()"), (347, "b16_require_meal()"),
                        (164, "-> sect6"), (189, "-> sect10"), (235, "-> sect110"),
                        (30, "b16_is_sun_lord()"), (60, "b16_is_sun_lord()"),
                        (111, "b16_is_sun_lord()"), (153, "b16_is_sun_lord()"),
                        (205, "b16_is_sun_lord()"), (283, "b16_is_sun_lord()"),
                        (349, "b16_is_sun_lord()"), (297, "b16_is_guardian()"),
                        (93, "b16_has_gm(GrandPathsmanship)"),
                        (218, "b16_has_black_token == 1"),
                        (179, "has_sommerswerd() == 1"),
                        (29, "b16_has_deathstaff == 1"),
                        (57, "b16_has_deathstaff = 1"), (92, "b16_has_deathstaff = 1"),
                        (157, "b16_has_deathstaff = 1"), (225, "b16_has_deathstaff = 1"),
                        (350, "b16_has_deathstaff = 0"),
                        (70, "b16_has_runic_disc = 1"),
                        (45, "b16_has_platinum_amulet = 1"),
                        (84, "b16_has_black_amulet = 1"),
                        (199, "b16_has_black_token = 1"),
                        (33, "add_gold(6)"), (38, "b16_lose_n_pack_items(pick38)"),
                        (64, "b16_pay_gold(pick64)"), (169, "b16_pay_gold(5)"),
                        (226, "b16_pay_gold(16)"), (287, "b16_pay_gold(10)"),
                        (290, "~ add_gold(2)"), (332, "b16_pay_gold(1)"),
                        (4, "b16_lose_n_pack_items(3)"), (131, "b16_lose_one_weapon"),
                        (308, "Bow destroyed."), (82, "~ weapons = ()"),
                        (24, "b16_offer_weapon(Broadsword)"),
                        (247, "add_gold(80)"), (188, "add_gold(20)"),
                        (143, "b16_has_runic_disc == 1"),
                        (150, "b16_has_korlinium == 0"),
                        (316, "b16_has_gm(KaiScreen) == 1"),
                        (117, "add_meals_partial(2)"), (155, "add_meals_partial(2)"),
                        (105, "split long"), (1, "b16_has_scroll = 1"),
                        (21, "paid21"), (287, "gold >= 10"),
                        (226, "b16_has_corvayl_cloak = 1"), (226, "b16_has_white_wolf_pelt = 1"),
                        (293, "[Take up to 2 Meals.]"), (62, "No Gold Crowns for the horse fee; fee disregarded.")): 
        if _need not in _tables.get(_sid, ""):
            errors.append(f"sect{_sid} P2 gate missing ({_need})")
    # P9 maintenance: sect106 bow gate upgraded at P9 to the full
    # bow_held+quiver+arrow form; accept either the P2 plain-bow
    # form (fresh pipeline, pre-P9) or the P9 form (standalone rerun).
    if "b16_has_bow == 1" not in _tables.get(106, "") and "b16_bow_held() == 1" not in _tables.get(106, ""):
        errors.append("sect106 P2/P9 bow gate missing (b16_has_bow == 1 or b16_bow_held() == 1)")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p2: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if sum(counts.values()) != 0:
        errors.append(f"P2 TODO remaining {sum(counts.values())} (want 0)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
