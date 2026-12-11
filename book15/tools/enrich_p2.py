#!/usr/bin/env python3
"""P2 gates+bulk enrichment for Book 15 draft (idempotent, stdlib only).

Clears all 97 TODO instances (mech-item/mech-meal/mech-gold/1-link-other/
nav-mech) + no-TODO extras (Guardian/Sun-Knight gates, footnote losses,
sect238 weapon-class mod, sects145/188 mech debt) + readability splits
sects25/140. Item census from B15 equipmnt rule (capitalised/labelled
items are Backpack unless told Special) + sect lists: takes at
sects10/12/23/33/46/96/213/247/299/306/311/344, weapon/bow offers +
Quiver/Arrows cap6, Kika side-pouch sects247/299, lose-one/sacrifice
losses sects203 (+156 wipe), basic meals (GH-exempt; P3 upgrades
variants), riddle diverts sects89->40 / 221->5. No new roll_rnt knots
and no new combat calls (P1 locks 34/35 held). Bow-strict firing gates
are P9; meal variants/heals are P3; wizards are WIZ.
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + divert targets + TODOs).

Requires book15/rules.ink P2 extensions (multi-slot pack_used, item
toggles, b15_offer_weapon/bow, b15_require_meal, b15_lose_one_*,
b15_weapon_class_mod, b15_is_sun_knight) before inklecate. Bare
**bold**; fix_bold_cond guards later.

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
BOOK15 = HERE.parent
FULL = BOOK15 / "build" / "full"
CHUNKS = book_paths(BOOK15).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"

AM_G = "b15_has_gm(AnimalMastery) == 1 and b15_is_guardian() == 1"
AS_G = "b15_has_gm(Assimilance) == 1 and b15_is_guardian() == 1"
GP_SK = "b15_has_gm(GrandPathsmanship) == 1 and b15_is_sun_knight() == 1"
KA_SK = "b15_has_gm(KaiAlchemy) == 1 and b15_is_sun_knight() == 1"
KS_G = "b15_has_gm(KaiSurge) == 1 and b15_is_guardian() == 1"
GH = "b15_has_gm(GrandHuntmastery) == 1"


def _meal_code(sid):
    return ("~ temp ate%d = b15_require_meal()\n" % sid
            + "{ ate%d == 2:\n" % sid
            + "    {\"\"}**Hunted a meal (Grand Huntmastery).**\n"
            + "}\n"
            + "{ ate%d == 1:\n" % sid
            + "    {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ ate%d == 0:\n" % sid
            + "    {\"\"}**Starved. Lost {b15_last_starve} END. (END: {lw_end})**\n"
            + "}\n"
            + "{lw_dead:\n"
            + "    -> game_over\n"
            + "}\n")


def _tl_pack(var, label):
    cond = "has_backpack == 1 and pack_used() < pack_cap and " + var + " == 0"
    return ("+ { " + cond + " } [Take " + label + ".] **Take " + label + ".**\n"
            + "    ~ " + var + " = 1\n"
            + "    **Took " + label + " (Backpack).**\n"
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _tl_special(var, label):
    return ("+ { " + var + " == 0 } [Take " + label + ".] **Take " + label + ".**\n"
            + "    ~ " + var + " = 1\n"
            + "    **Took " + label + " (Special).**\n"
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _rope_take():
    return ("+ { has_backpack == 1 and pack_used() < pack_cap and b15_has_rope == 0 } [Take Rope.] **Take Rope.**\n"
            + "    ~ b15_has_rope = 1\n"
            + "    **Took Rope (Backpack).**\n"
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _laumspur_take(sid, n):
    return ("+ { has_backpack == 1 and (laumspur > 0 or pack_used() < pack_cap) } [Take Laumspur.] **Take Laumspur.**\n"
            + "    ~ temp got%d = add_laumspur(%d)\n" % (sid, n)
            + "    {\"\"}**Took {got%d} doses of Laumspur. Laumspur: {laumspur}.**\n" % sid
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _meal_partial_take(sid, n):
    return ("+ { has_backpack == 1 and pack_used() < pack_cap } [Take Meals.] **Take Meals.**\n"
            + "    ~ temp got%d = add_meals_partial(%d)\n" % (sid, n)
            + "    { got%d > 0:\n" % sid
            + "        **Took {got%d} Meals. Meals: {meals}.**\n" % sid
            + "    }\n"
            + "    { got%d == 0:\n" % sid
            + "        **No room for Meals. Pack full or no Backpack.**\n"
            + "    }\n"
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _gate(target, cond):
    return ("regex",
            r"\+ (\[[^\n]*?-> sect" + str(target) + r"\n)",
            r"+ {" + cond + r"} \1")


def _hdr(sid, comment):
    return ("str", "=== sect%d ===\n" % sid,
            "=== sect%d ===\n// P2: %s\n" % (sid, comment))


def _offers(weapons):
    return "".join("-> b15_offer_weapon(%s) ->\n" % w for w in weapons)


def _bow_offer():
    return "-> b15_offer_bow ->\n"


def _quiver_take():
    return ("+ { b15_has_quiver == 0 } [Take Quiver.] **Take Quiver.**\n"
            + "    ~ b15_has_quiver = 1\n"
            + "    **Took Quiver (Special).**\n"
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _arrows_take(sid, n):
    if n >= 6:
        sp = ("    ~ temp sp%d = 6 - b15_arrows\n" % sid
              + "    { sp%d < 0:\n" % sid
              + "        ~ sp%d = 0\n" % sid
              + "    }\n"
              + "    { sp%d > 6:\n" % sid
              + "        ~ sp%d = 6\n" % sid
              + "    }\n")
    else:
        sp = ("    ~ temp sp%d = %d\n" % (sid, n)
              + "    { b15_arrows + sp%d > 6:\n" % sid
              + "        ~ sp%d = 6 - b15_arrows\n" % sid
              + "    }\n"
              + "    { sp%d < 0:\n" % sid
              + "        ~ sp%d = 0\n" % sid
              + "    }\n")
    cond = "{ b15_arrows < 6 }"
    extra = ("    { b15_has_quiver == 0:\n"
             "        {\"\"}**Took Quiver (Special).**\n"
             "    }\n"
             "    ~ b15_has_quiver = 1\n")
    return ("+ " + cond + " [Take Arrows.] **Take Arrows.**\n"
            + sp
            + "    ~ b15_arrows = b15_arrows + sp%d\n" % sid
            + extra
            + "    **Took {sp%d} Arrows. Arrows: {b15_arrows}.**\n" % sid
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _kika_take():
    return ("+ [Take Kika.] **Take Kika.**\n"
            + "    ~ b15_kika = b15_kika + 40\n"
            + "    **Took 40 Kika. Kika: {b15_kika}.**\n"
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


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


def _loss(n):
    return ("~ lw_end = lw_end - %d\n" % n
            + "~ check_death()\n"
            + "{lw_dead:\n"
            + "    -> game_over\n"
            + "}\n"
            + "{lw_dead == 0:\n"
            + "    {\"\"}**Lost %d ENDURANCE. (END: {lw_end})**\n" % n
            + "}\n")


def _riddle(target, fallback):
    return ("str", "-> sect%d\n" % fallback,
            "+ [Answer %d.] **Answer %d.** -> sect%d\n" % (target, target, target)
            + "+ [Incorrect or cannot answer.] **Incorrect or cannot answer.** -> sect%d\n" % fallback)


def _sacrifice203():
    return ("~ temp lost203a = b15_lose_one_pack_item()\n"
            + "{ lost203a == 1:\n"
            + "    {\"\"}**Lost {b15_lost_item} (Backpack).**\n"
            + "}\n"
            + "{ lost203a == 0:\n"
            + "    {\"\"}**No Backpack items to lose.**\n"
            + "}\n"
            + "~ temp lost203b = b15_lose_one_pack_item()\n"
            + "{ lost203b == 1:\n"
            + "    {\"\"}**Lost {b15_lost_item} (Backpack).**\n"
            + "}\n"
            + "{ lost203b == 0:\n"
            + "    {\"\"}**No Backpack items to lose.**\n"
            + "}\n"
            + "+ { b15_has_bow == 1 } [Sacrifice Bow.] **Sacrifice Bow.**\n"
            + "    ~ b15_has_bow = 0\n"
            + "    **Lost Bow (sacrificed).**\n"
            + "+ { b15_has_any_special() == 1 } [Sacrifice a Special Item.] **Sacrifice a Special Item.**\n"
            + "    ~ temp lost203s = b15_lose_one_special_item()\n"
            + "    { lost203s == 1:\n"
            + "        {\"\"}**Lost {b15_lost_item} (Special).**\n"
            + "    }\n"
            + "+ { b15_has_any_special() == 0 and b15_has_bow == 0 } [Continue with nothing to sacrifice.] **Continue with nothing to sacrifice.**\n"
            + "    ~ temp lost203t = b15_lose_one_special_item()\n"
            + "    **Nothing to sacrifice.**\n"
            + "-\n")


def _wipe156():
    return ("~ temp mealsbefore156 = meals\n"
            + "~ temp laumbefore156 = laumspur\n"
            + "~ temp hadalether156 = b15_has_alether\n"
            + "~ temp endbefore156 = lw_end\n"
            + "{ lw_end > 15:\n"
            + "    ~ lw_end = 15\n"
            + "}\n"
            + "~ meals = 0\n"
            + "~ laumspur = 0\n"
            + "{ pack ? Herbs:\n"
            + "    ~ pack -= Herbs\n"
            + "}\n"
            + "~ b15_has_alether = 0\n"
            + "{ endbefore156 > 15:\n"
            + "    {\"\"}**END reduced to 15 (END: {lw_end}).**\n"
            + "}\n"
            + "{ mealsbefore156 > 0:\n"
            + "    {\"\"}**Lost {mealsbefore156} Meals.**\n"
            + "}\n"
            + "{ laumbefore156 > 0:\n"
            + "    {\"\"}**Lost {laumbefore156} Laumspur doses.**\n"
            + "}\n"
            + "{ hadalether156 == 1:\n"
            + "    {\"\"}**Lost Potion of Alether.**\n"
            + "}\n")


def _meal68():
    return ("~ temp mealsbefore68 = meals\n"
            + "{ meals > 0:\n"
            + "    ~ meals = meals - 1\n"
            + "    {\"\"}**Ate 1 Meal (shared). Meals: {meals}.**\n"
            + "}\n"
            + "{ mealsbefore68 == 0:\n"
            + "    {\"\"}**No Meal to share.**\n"
            + "}\n")


PATCHES = {
    3: [("str", "// TODO(1-link-other)\n",
         "// P2: -3 END loss coded (healing-transfer cost; single ->157 kept)\n" + _loss(3))],
    5: [("str", "// TODO(mech-gold)\n",
         "// P2: FP no txn (gold helm/emerald trap flavour, not keepable; single ->280 kept)\n")],
    10: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: cabin list takes Signet/Bow/3Arrows/Sword/Laumspurx2/Hourglass/BrassKey/Dagger (single ->277 kept)\n"
          + _tl_pack("b15_has_signet_ring", "Signet Ring")
          + _bow_offer()
          + _arrows_take(10, 3)
          + _offers(["Sword"])
          + _laumspur_take(10, 2)
          + _tl_pack("b15_has_hourglass", "Hourglass")
          + _tl_pack("b15_has_brass_key", "Brass Key")
          + _offers(["Dagger"]))],
    11: [_hdr(11, "GrandPathsmanship+SunKnight gate 240 (281 open, declinable)"),
         _gate(240, GP_SK)],
    12: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: search list takes Mealx1/Dagger/Sword/Bow/4Arrows (single ->221 kept)\n"
          + _meal_partial_take(12, 1)
          + _offers(["Dagger", "Sword"])
          + _bow_offer()
          + _arrows_take(12, 4))],
    16: [("str", "// TODO(mech-item)\n",
          "// P2: FP no txn (wine/enemy flavour; choices 266/124 kept open)\n")],
    17: [("str", "// TODO(mech-item)\n",
          "// P2: FP no txn (Halt Missile success flavour at gate dest; choices 314/231 kept open)\n")],
    18: [_hdr(18, "KaiAlchemy+SunKnight gate 256 (6 open, declinable)"),
         _gate(256, KA_SK)],
    22: [_hdr(22, "KaiAlchemy gate 332 / KaiSurge+Guardian gate 312 (289 open, declinable; independent gates, no priority enforced)"),
         ("str", "+ [Use it.] **Use it.** -> sect332\n", "+ [Use Kai-alchemy.] **Use Kai-alchemy.** -> sect332\n"),
         _gate(332, "b15_has_gm(KaiAlchemy) == 1"),
         _gate(312, KS_G)],
    23: [("str", "// TODO(mech-item)\n",
          "// P2: armoury list takes Quiver/6Arrows/Dagger/Sword/Spear (choices 2/296 kept open)\n"
          + _quiver_take()
          + _arrows_take(23, 6)
          + _offers(["Dagger", "Sword", "Spear"]))],
    25: [("str", "// TODO(mech-item)\n",
          "// P2: FP routing only (prior-book Cetza participation self-declared by draft choices 315/123, fn6; no VAR; readability split below)\n")],
    29: [("str", "// TODO(mech-item)\n",
          "// P2: FP no txn beyond draft-coded -6 END loss (arrow wound; choices 314/231 kept open)\n")],
    33: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: +3 END (Floroa eaten) coded basic + Floroa dose take BP (single ->333 kept; later dose use is P3)\n"
          + _restore(3)
          + _tl_pack("b15_dose_floroa", "Floroa"))],
    36: [("str", "// TODO(mech-item)\n",
          "// P2: FP no txn (door choice flavour; choices 220/182 kept open)\n")],
    37: [("str", "// TODO(nav-mech)\n",
          "// P2: Rope possession gate 211 (346 open, declinable)\n"),
         _gate(211, "b15_has_rope == 1")],
    38: [("str", "// TODO(mech-meal)\n// TODO(1-link-other)\n",
          "// P2: meal structure Grand Huntmastery-exempt basic (b15_require_meal; P3 upgrades variants; single ->322 kept)\n"
          + _meal_code(38))],
    46: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: backpack list takes Bow/2Arrows/Mealx2/Alether/Wine/Bowstring (single ->103 kept; Alether drink is P3)\n"
          + _bow_offer()
          + _arrows_take(46, 2)
          + _meal_partial_take(46, 2)
          + _tl_pack("b15_has_alether", "Potion of Alether")
          + _tl_pack("b15_has_wine", "Bottle of Wine")
          + _tl_pack("b15_has_bowstring", "Bowstring"))],
    53: [("str", "// TODO(mech-item)\n",
          "// P2: FP no txn in-sect (search choice to loot sect213; choices 213/277 kept open)\n")],
    56: [("str", "// TODO(mech-gold)\n",
          "// P2: FP no txn (coin-toss prop, no chart adjustment in any branch; silent RNT coded P1 below)\n")],
    68: [("str", "// TODO(mech-item)\n",
          "// P2: deduct 1 Meal shared with companion (possession gated at sect187; single ->14 kept)\n" + _meal68())],
    72: [("str", "// TODO(mech-meal)\n// TODO(1-link-other)\n",
          "// P2: meal structure Grand Huntmastery-exempt basic (b15_require_meal; P3 upgrades variants; single ->322 kept; sect unreachable by design, see decisions.log)\n"
          + _meal_code(72))],
    73: [("str", "// TODO(mech-item)\n",
          "// P2: FP no txn (barrier choice flavour; choices 314/231 kept open)\n")],
    77: [("str", "// TODO(mech-item)\n",
          "// P2: FP no txn (barrier choice flavour; choices 314/231 kept open)\n")],
    84: [("str", "// TODO(mech-item)\n",
          "// P2: FP no txn (rope narrative only, no take; silent RNT coded P1 below)\n")],
    89: [("str", "// TODO(1-link-other)\n",
          "// P2: numbered-entry lock answers 40 correct (fn9/fn7) / 30 incorrect-or-cannot kept\n"),
         _riddle(40, 30)],
    90: [("str", "// TODO(mech-item)\n",
          "// P2: FP no txn (Shugkona entry choice flavour; choices 317/142 kept open)\n")],
    92: [("str", "// TODO(1-link-other)\n",
          "// P2: kept as coded (single ->325 kept, no amount in sect)\n")],
    96: [("str", "// TODO(mech-item)\n",
          "// P2: list takes Lantern/Rope/Dagger/Mealx2/Hourglass (single ->260 kept)\n"
          + _tl_pack("b15_has_lantern", "Lantern")
          + _rope_take()
          + _offers(["Dagger"])
          + _meal_partial_take(96, 2)
          + _tl_pack("b15_has_hourglass", "Hourglass"))],
    107: [_hdr(107, "AnimalMastery+Guardian gate 129 (88 open, declinable)"),
          _gate(129, AM_G)],
    109: [("str", "// TODO(nav-mech)\n",
           "// P2: Green Key possession gate 304 (89 open, declinable; Green Key is carry-over only, 0 take sects)\n"),
          _gate(304, "b15_has_green_key == 1")],
    110: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (rope-like tentacle flavour; single ->313 kept)\n")],
    117: [("str", "// TODO(mech-gold)\n",
           "// P2: FP no txn (coin return flavour, no chart txn; single ->163 kept)\n")],
    118: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn at P2 (bow-shot flavour; bow-strict firing gate is P9; choices 270/85 kept open)\n")],
    124: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (cabin search choice to loot sect344; choices 344/277 kept open)\n")],
    132: [("str", "// TODO(1-link-other)\n",
           "// P2: -4 kept as coded (single ->325 kept)\n")],
    133: [("str", "// TODO(1-link-other)\n",
           "// P2: -3 kept as coded (single ->31 kept)\n")],
    135: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (companion rope flavour, no take; single ->327 kept)\n")],
    140: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (travel-time/map flavour, no take; single ->257 kept; readability split below)\n")],
    144: [("str", "// TODO(mech-meal)\n// TODO(1-link-other)\n",
           "// P2: meal structure Grand Huntmastery-exempt basic (b15_require_meal; P3 upgrades variants; single ->322 kept)\n"
           + _meal_code(144))],
    145: [_hdr(145, "explicit -3 END coded (powers cost; single ->106 kept)"),
          ("str", "-> sect106\n", _loss(3) + "-> sect106\n")],
    147: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn beyond P1 pick-loss (bow choice legs 241/113 kept open; bow-strict gate is P9)\n")],
    148: [("str", "// TODO(mech-meal)\n// TODO(1-link-other)\n",
           "// P2: meal structure Grand Huntmastery-exempt basic (b15_require_meal; P3 upgrades variants; single ->322 kept)\n"
           + _meal_code(148))],
    154: [("str", "// TODO(1-link-other)\n",
           "// P2: 1-link kept (combat coded P1 below, win->272)\n")],
    156: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
           "// P2: END capped at 15 + erase all Meals/Laumspur/Alether (single ->239 kept)\n" + _wipe156())],
    158: [_hdr(158, "KaiAlchemy+SunKnight gate 17 / KaiAlchemy-only gate 86 (345 open, declinable)"),
          _gate(17, KA_SK),
          _gate(86, "b15_has_gm(KaiAlchemy) == 1 and b15_is_sun_knight() == 0")],
    159: [_hdr(159, "Assimilance+Guardian gate 19 (93 open, declinable)"),
          _gate(19, AS_G)],
    160: [("str", "// TODO(mech-item)\n",
           "// P2: -3 END wound loss coded before RNT (GH+3 coded P1 below)\n" + _loss(3))],
    162: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (steps/tunnel choice flavour; choices 33/274 kept open)\n")],
    169: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (Signet Ring implicit possession flavour; gate coded sect204; single ->221 kept)\n")],
    173: [_hdr(173, "AnimalMastery+Guardian gate 227 (131 open, declinable) +3 END coded below"),
          _gate(227, AM_G),
          ("str", "+ {b15_has_gm(AnimalMastery) == 1 and b15_is_guardian() == 1} [",
           "// P2: +3 END (scraps eaten) coded basic (cap at max; P3 revisits)\n" + _restore(3) + "+ {b15_has_gm(AnimalMastery) == 1 and b15_is_guardian() == 1} [")],
    175: [_hdr(175, "GrandPathsmanship+SunKnight gate 240 (281 open, declinable)"),
          _gate(240, GP_SK)],
    185: [("str", "// TODO(mech-meal)\n// TODO(1-link-other)\n",
           "// P2: meal structure Grand Huntmastery-exempt basic (b15_require_meal; P3 upgrades variants; single ->322 kept)\n"
           + _meal_code(185))],
    186: [("str", "// TODO(1-link-other)\n",
           "// P2: -2 kept as coded (single ->325 kept)\n")],
    187: [_hdr(187, "Meal possession gate 68 (282 open, declinable)"),
          _gate(68, "meals > 0")],
    188: [("str", "// P1: verified plain <=4->73 else->293 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
           "// P2: +3 END (scraps eaten) coded basic before RNT (cap at max; P3 revisits)\n" + _restore(3) + "// P1: verified plain <=4->73 else->293 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()")],
    189: [("str", "// TODO(mech-meal)\n// TODO(mech-item)\n",
           "// P2: meal structure Grand Huntmastery-exempt basic (b15_require_meal; P3 upgrades variants; single ->90 kept)\n"
           + _meal_code(189))],
    190: [_hdr(190, "footnote -1 END Kai-surge cost coded (upstream gate sect279; single ->284 kept)"),
          ("str", "-> sect284\n", _loss(1) + "-> sect284\n")],
    192: [_hdr(192, "GrandPathsmanship+SunKnight gate 55 insect repel (37 open, declinable)"),
          _gate(55, GP_SK)],
    193: [("str", "// TODO(mech-item)\n",
           "// P2: Rope+1 now coded below (Rope take sect96; GH+2/Guardian+1 coded P1)\n"),
          ("str", "{ b15_is_guardian() == 1:\n    ~ roll = roll + 1\n}\n",
           "{ b15_is_guardian() == 1:\n    ~ roll = roll + 1\n}\n{ b15_has_rope == 1:\n    ~ roll = roll + 1\n}\n")],
    203: [("str", "// TODO(mech-item)\n",
           "// P2: acid damage lose 2 Backpack items (deterministic order; list positions 1st/4th inexpressible with toggles) + sacrifice 1 Special Item or Bow by choice (single ->11 kept)\n"
           + _sacrifice203())],
    204: [("str", "// TODO(nav-mech)\n",
           "// P2: Signet Ring possession gate 169 (57 open, declinable)\n"),
          _gate(169, "b15_has_signet_ring == 1")],
    211: [("str", "// TODO(mech-item)\n",
           "// P2: -3 END loss coded (rescue exertion; Rope retained, no erase stated; single ->157 kept)\n" + _loss(3))],
    212: [("str", "// TODO(nav-mech)\n",
           "// P2: Green Key possession gate 304 (89 open, declinable; carry-over only)\n"),
          _gate(304, "b15_has_green_key == 1")],
    213: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
           "// P2: cabin list takes Dagger/Sword/Laumspurx2/Hourglass/Signet/Bow/3Arrows/BrassKey (single ->277 kept)\n"
           + _offers(["Dagger", "Sword"])
           + _laumspur_take(213, 2)
           + _tl_pack("b15_has_hourglass", "Hourglass")
          + _tl_pack("b15_has_signet_ring", "Signet Ring")
          + _bow_offer()
          + _arrows_take(213, 3)
          + _tl_pack("b15_has_brass_key", "Brass Key"))],
    216: [("str", "// TODO(mech-meal)\n// TODO(1-link-other)\n",
           "// P2: meal structure Grand Huntmastery-exempt basic (b15_require_meal; P3 upgrades variants; single ->103 kept)\n"
           + _meal_code(216))],
    221: [("str", "// TODO(1-link-other)\n",
           "// P2: numbered-entry lock answers 5 correct (fn12/fn5) / 70 incorrect-or-cannot kept\n"),
          _riddle(5, 70)],
    225: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (captivity link flavour; single ->149 kept)\n")],
    236: [("str", "// TODO(1-link-other)\n",
           "// P2: +3 END (food/ale given) coded basic, no Meal tick (single ->23 kept; P3 revisits)\n" + _restore(3))],
    238: [("str", "// P1: weapon-class mod deferred (no weapon-in-hand state at P1; P2/P9) <=4->139 else->3 (boring silent)\n~ temp roll = roll_rnt()\n",
           "// P2: weapon-class cumulative mod coded (precedence proxy in b15_weapon_class_mod) <=4->139 else->3 (boring silent)\n// P1: weapon-class mod deferred (no weapon-in-hand state at P1; P2/P9) <=4->139 else->3 (boring silent) [superseded at P2, marker retained for p1 idempotence]\n~ temp roll = roll_rnt()\n~ roll = roll + b15_weapon_class_mod()\n")],
    243: [("str", "// TODO(1-link-other)\n",
           "// P2: -5 END loss coded (rescue exertion; single ->157 kept)\n" + _loss(5))],
    246: [("str", "// TODO(1-link-other)\n",
           "// P2: -3 kept as coded (single ->276 kept)\n")],
    247: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
           "// P2: loot list takes Dagger/Sword/Bottle/Bow/2Arrows/String/Kika40 + Silver Rod Special separate (single ->347 kept)\n"
           + _offers(["Dagger", "Sword"])
           + _tl_pack("b15_has_bottle", "Bottle (empty)")
          + _bow_offer()
          + _arrows_take(247, 2)
          + _tl_pack("b15_has_string", "Ball of String")
          + _kika_take()
          + _tl_special("b15_has_silver_rod", "Silver Rod"))],
    251: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (barrier choice flavour; choices 314/231 kept open)\n")],
    257: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (link to sect25 flavour; single ->25 kept)\n")],
    266: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (cabin search choice to loot sect10; choices 10/277 kept open)\n")],
    269: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn beyond draft-coded -6 END loss (arrow hit; choices 314/231 kept open)\n")],
    277: [("str", "// TODO(mech-meal)\n// TODO(mech-item)\n// TODO(1-link-other)\n",
           "// P2: meal structure Grand Huntmastery-exempt basic (b15_require_meal; P3 upgrades variants; single ->90 kept)\n"
           + _meal_code(277))],
    278: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn at P2 (bow-shot flavour in prose; arrow spend/bow-strict is P9; choices 314/231 kept open)\n")],
    279: [_hdr(279, "KaiSurge+Guardian gate 190 (44 open, declinable; fn10 -1 END at 190)"),
          _gate(190, KS_G)],
    287: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (blocked-arrow flavour; choices 314/231 kept open)\n")],
    290: [_hdr(290, "KaiAlchemy gate 207 optional election (101 open, declinable, fn13)"),
          _gate(207, "b15_has_gm(KaiAlchemy) == 1")],
    291: [_hdr(291, "KaiAlchemy+SunKnight gate 167 Halt Missile (-4 END at 167; 334 open, declinable)"),
          _gate(167, KA_SK)],
    299: [("str", "// TODO(mech-item)\n",
           "// P2: loot list takes Bow/2Arrows/String/Dagger/Sword/Bottle/Kika40 + Silver Rod Special separate (single ->18 kept)\n"
           + _bow_offer()
           + _arrows_take(299, 2)
           + _tl_pack("b15_has_string", "Ball of String")
           + _offers(["Dagger", "Sword"])
           + _tl_pack("b15_has_bottle", "Bottle (empty)")
           + _kika_take()
           + _tl_special("b15_has_silver_rod", "Silver Rod"))],
    303: [("str", "// TODO(mech-meal)\n// TODO(1-link-other)\n",
           "// P2: meal structure Grand Huntmastery-exempt basic (b15_require_meal; P3 upgrades variants; single ->322 kept)\n"
           + _meal_code(303))],
    304: [("str", "// TODO(mech-item)\n",
           "// P2: Grand Huntmastery gate 196 (126 open, declinable); Green Key retained (no erase stated)\n"),
          _gate(196, GH)],
    306: [("str", "// TODO(mech-item)\n",
           "// P2: Boar Whip take BP optional (single ->178 kept)\n"
           + _tl_pack("b15_has_boar_whip", "Boar Whip"))],
    311: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
           "// P2: search list takes Mealx1/Dagger/Sword/Bow/4Arrows (single ->221 kept)\n"
           + _meal_partial_take(311, 1)
           + _offers(["Dagger", "Sword"])
           + _bow_offer()
           + _arrows_take(311, 4))],
    312: [_hdr(312, "footnote -1 END Kai-surge cost coded (upstream gate sect22; single ->31 kept)"),
          ("str", "-> sect31\n", _loss(1) + "-> sect31\n")],
    313: [("str", "// TODO(1-link-other)\n",
           "// P2: -5 END loss coded (rescue exertion; single ->157 kept)\n" + _loss(5))],
    320: [_hdr(320, "AnimalMastery+Guardian gate 227 (131 open, declinable)"),
          _gate(227, AM_G)],
    323: [("str", "// TODO(mech-gold)\n// TODO(mech-item)\n",
           "// P2: FP gold treasure scenery no txn + Jadin Amulet take Special worn (missile-avoidance +1 helper in rules, wired R3 at picks sects81/86/93/115/345; single ->150 kept)\n"
           + _tl_special("b15_has_jadin_amulet", "Jadin Amulet"))],
    325: [("str", "// TODO(mech-gold)\n",
           "// P2: FP no txn (gold helm/emerald trap flavour, not keepable; single ->280 kept)\n")],
    329: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (cabin entry choice flavour; choices 295/16 kept open)\n")],
    333: [_hdr(333, "GrandPathsmanship+SunKnight gate 240 (281 open, declinable)"),
          _gate(240, GP_SK)],
    344: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
           "// P2: cabin list takes Laumspurx2/Hourglass/Signet/Bow/3Arrows/Sword/BrassKey/Dagger (single ->277 kept)\n"
           + _laumspur_take(344, 2)
           + _tl_pack("b15_has_hourglass", "Hourglass")
           + _tl_pack("b15_has_signet_ring", "Signet Ring")
           + _bow_offer()
           + _arrows_take(344, 3)
           + _offers(["Sword"])
           + _tl_pack("b15_has_brass_key", "Brass Key")
           + _offers(["Dagger"]))],
    347: [_hdr(347, "KaiAlchemy+SunKnight gate 256 (285 open, declinable)"),
          _gate(256, KA_SK)],
    349: [("str", "// TODO(mech-meal)\n// TODO(1-link-other)\n",
           "// P2: meal structure Grand Huntmastery-exempt basic (b15_require_meal; P3 upgrades variants; single ->322 kept)\n"
           + _meal_code(349))],
}


def _draft_loss_block(n):
    return ("~ lw_end = lw_end - %d\n" % n + "~ check_death()\n"
            + "{lw_dead:\n" + "    -> game_over\n" + "}\n")


def _survivor_print(n):
    return ("{lw_dead == 0:\n"
            + "    {\"\"}**Lost %d ENDURANCE. (END: {lw_end})**\n" % n + "}\n")


# R1: survivor Lost prints for draft-coded fixed losses (B14 R1 pattern;
# amounts censused vs source, all death-guarded in draft code).
SILENT_LOSS_R1 = {13: 4, 29: 6, 49: 2, 58: 1, 132: 4, 133: 3, 153: 3,
                  167: 4, 176: 5, 186: 2, 194: 4, 199: 1, 209: 8, 226: 3,
                  229: 5, 237: 3, 246: 3, 269: 6, 337: 2}
for _sid, _n in SILENT_LOSS_R1.items():
    PATCHES.setdefault(_sid, []).append(
        ("str", _draft_loss_block(_n),
         "// P2: R1 survivor Lost print (draft-coded -%d loss)\n" % _n
         + _draft_loss_block(_n) + _survivor_print(_n)))
# R1: sect134 loss is conditional on NOT holding Kai-screen (GM discipline).
PATCHES[134] = [("str", _draft_loss_block(5),
                 "// P2: R1 -5 loss only unless Kai-screen held (conditional; survivor print when applied)\n"
                 + "{ b15_has_gm(KaiScreen) == 0:\n"
                 + "    ~ lw_end = lw_end - 5\n"
                 + "    ~ check_death()\n"
                 + "    {lw_dead:\n"
                 + "        -> game_over\n"
                 + "    }\n"
                 + "    {lw_dead == 0:\n"
                 + "        {\"\"}**Lost 5 ENDURANCE. (END: {lw_end})**\n"
                 + "    }\n"
                 + "}\n")]



# R2: sect292 Oede/Sabito possession gate (carry-over dose only; neither
# substance is gained anywhere in B15) + sect212 dose consume on entry.
PATCHES.setdefault(292, []).append(
    ("str", "+ [Some Oede or some Sabito.] **Some Oede or some Sabito.** -> sect212\n",
     "// P2: R2 Oede/Sabito possession gate (Vet carry-over dose only; Neither sibling kept open)\n"
     + "+ {b15_has_oede_sabito == 1} [Some Oede or some Sabito.] **Some Oede or some Sabito.** -> sect212\n"))
PATCHES.setdefault(212, []).append(
    ("str", "~ end_section_healing(0)\n",
     "~ end_section_healing(0)\n"
     + "// P2: R2 Oede/Sabito dose consumed on entry (guarded; sole inbound is the gated sect292 leg)\n"
     + "{ b15_has_oede_sabito == 1:\n"
     + "    ~ b15_has_oede_sabito = 0\n"
     + "    {\"\"}**Used 1 dose of Oede/Sabito. Oede/Sabito: {b15_has_oede_sabito}.**\n"
     + "}\n"))

# R3: honest negation labels (conditions/diverts unchanged, legs stay open
# per series open-fallback policy): 10 conjunction-negation legs truncated
# to rank-only expanded to the full source disjunction naming the
# discipline (sects107/159/173/175/192/279/291/320/333/347; source form
# "do not possess this Discipline, or have yet to reach..."), sect22's
# truncated "Kai Grand." restored to "Kai Grand Mastership.", and 7 bare
# anaphoric "[Do not.]" legs named from their positive sibling clause
# (sects37 Rope/39 ask/94+139 Magi-magic/109+212 Green Key/187 Meal).
_LABEL_R3 = {
    107: ("Yet to reach this level of Kai rank.", "Do not possess Animal Mastery or have yet to reach this level of Kai rank.", 88),
    159: ("Yet to achieve this rank.", "Do not possess Assimilance or have yet to achieve this rank.", 93),
    173: ("Yet to reach this level of Kai Mastery.", "Do not possess Animal Mastery or have yet to reach this level of Kai Mastery.", 131),
    175: ("Yet to reach this level of Kai rank.", "Do not possess Grand Pathsmanship or have yet to reach this level of Kai rank.", 281),
    192: ("Yet to reach this level of Kai Mastery.", "Do not possess Grand Pathsmanship or have yet to reach this level of Kai Mastery.", 37),
    279: ("Yet to reach this level of Kai rank.", "Do not possess Kai-surge or have yet to reach this level of Kai rank.", 44),
    291: ("Yet to reach this rank.", "Do not possess Kai-alchemy or have yet to reach this rank.", 334),
    320: ("Yet to reach this level of Kai Mastery.", "Do not possess Animal Mastery or have yet to reach this level of Kai Mastery.", 131),
    333: ("Yet to reach this level of Kai rank.", "Do not possess Grand Pathsmanship or have yet to reach this level of Kai rank.", 281),
    347: ("Yet to reach this level of Kai Mastery.", "Do not possess Kai-alchemy or have yet to reach this level of Kai Mastery.", 285),
    22: ("Neither of these skills or have yet to reach the required level of Kai Grand.", "Neither of these skills or yet to reach the required level of Kai Grand Mastership.", 289),
    37: ("Do not.", "Do not possess a Rope.", 346),
    39: ("Do not.", "Do not ask.", 236),
    94: ("Do not.", "Do not possess Magi-magic.", 326),
    109: ("Do not.", "Do not possess a Green Key.", 89),
    139: ("Do not.", "Do not possess Magi-magic.", 326),
    187: ("Do not.", "Do not possess a Meal.", 282),
    212: ("Do not.", "Do not possess a Green Key.", 89),
}
for _sid, (_old, _new, _tgt) in _LABEL_R3.items():
    PATCHES.setdefault(_sid, []).append(
        ("str", "+ [%s] **%s** -> sect%d\n" % (_old, _old, _tgt),
         "// P2: R3 honest negation label expanded (condition/divert unchanged; leg stays open)\n"
         + "+ [%s] **%s** -> sect%d\n" % (_new, _new, _tgt)))

def split_pass(errors):
    """Split sects25/140 into pages (cut block per sid)."""
    targets = {25: (2, 4), 140: (2, 4)}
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
PATCHES.setdefault(247, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(299, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))

def main():
    errors = []
    patches = {k: v for k, v in PATCHES.items() if v}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 15 first (then enrich_p1)")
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
    for _sid, _need in ((38, "b15_require_meal()"), (72, "b15_require_meal()"),
                        (144, "b15_require_meal()"), (349, "b15_require_meal()"),
                        (89, "-> sect40"), (221, "-> sect5"),
                        (37, "b15_has_rope"), (193, "b15_has_rope"),
                        (238, "b15_weapon_class_mod"),
                        (247, "b15_kika"), (299, "b15_kika"),
                        (247, "b15_has_silver_rod"), (323, "b15_has_jadin_amulet"),
                        (11, "b15_is_sun_knight"), (158, "b15_is_sun_knight"),
                        (107, "b15_is_guardian"), (190, "lw_end - 1"),
                        (312, "lw_end - 1"), (145, "lw_end - 3"),
                        (173, "lw_end + 3"), (188, "lw_end + 3"),
                        (203, "b15_lose_one_special_item"),
                        (156, "b15_has_alether = 0"),
                        (109, "b15_has_green_key"), (204, "b15_has_signet_ring"),
                        (134, "b15_has_gm(KaiScreen) == 0"), (209, "**Lost 8 ENDURANCE."),
                        (292, "b15_has_oede_sabito == 1"), (212, "b15_has_oede_sabito = 0"),
                        (25, "split long"), (140, "split long")):
        if _need not in _tables.get(_sid, ""):
            errors.append(f"sect{_sid} P2 gate missing ({_need})")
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
