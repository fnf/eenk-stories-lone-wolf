#!/usr/bin/env python3
"""P2 gates+bulk enrichment for Book 14 draft (idempotent, stdlib only).

Clears all 97 TODO instances across 70 sids (mech-item52/1-link-other28/
mech-meal7/mech-gold5/nav-mech4/immunity1-sect12) + 18 no-TODO extras
(explicit END changes sects6/21/83/101/207/208, Guardian routes
11/85/107/203/266/349, election END splits 69/108, possession legs
94/130/192, sect243 footnote gate) = 88 patch keys: discipline/item/
gold gates with open fallback legs, list takes (sects20/76/114/230),
statuette/key pack+special toggles, weapon offers + quiver/arrows
cap6, lose-all-Gold + lose-one-pack losses (9/112/165/342), uniform
wear/dispose (70/186), bow losses (102/199), lantern/torch erase
(223), Oede consume (306), riddle diverts (127/319->3, 181->20,
220->8), Guardian route gates, election once-per-discipline flags
(23/50/131/320) + END<=14/>=15 splits (69/108), basic meals
(b14_require_meal / _ghgn sect86; P3 upgrades variants), conditional
loss wraps (55/209/297 GrandNexus, 186 KaiScreen), basic explicit
END restores/losses (6/21/83/101/207/208/225/7; P3 heal sweep
revisits), split sect1.
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + divert targets + TODOs).

Requires book14/rules.ink P2 extensions (multi-slot pack_used,
item toggles/doses, b14_offer_weapon/bow, b14_require_meal,
b14_lose_one_pack_item) before inklecate. Bare **bold**; fix_bold_cond
guards later. No new roll_rnt knots (expects locked 48) and no new
combat calls (expects locked 41). Bow-strict firing gates are P9.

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
BOOK14 = HERE.parent
FULL = BOOK14 / "build" / "full"
CHUNKS = book_paths(BOOK14).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"

GH_G = "b14_has_gm(GrandHuntmastery) == 1 and b14_is_guardian() == 1"
MM_G = "b14_has_gm(MagiMagic) == 1 and b14_is_guardian() == 1"
KA_G = "b14_has_gm(KaiAlchemy) == 1 and b14_is_guardian() == 1"
LANTERN_TORCH = "(b14_has_lantern == 1 or (b14_has_torch == 1 and b14_has_tinderbox == 1))"


def _meal_code(sid, ghgn=False):
    fn = "b14_require_meal_ghgn" if ghgn else "b14_require_meal"
    hunted = ("Hunted a meal (Grand Huntmastery + Grand Nexus)." if ghgn
              else "Hunted a meal (Grand Huntmastery).")
    return ("~ temp ate%d = %s()\n" % (sid, fn)
            + "{ ate%d == 2:\n" % sid
            + "    {\"\"}**" + hunted + "**\n"
            + "}\n"
            + "{ ate%d == 1:\n" % sid
            + "    {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ ate%d == 0:\n" % sid
            + "    {\"\"}**Starved. Lost {b14_last_starve} END. (END: {lw_end})**\n"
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
    return ("+ { has_backpack == 1 and pack_used() < pack_cap and b14_has_rope == 0 } [Take Rope.] **Take Rope.**\n"
            + "    ~ b14_has_rope = 1\n"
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


def _elect(target, cond, flagvar, dlabel):
    return ("regex",
            r"\+\s*(?:\{[^}]*\}\s*)?\[[^\n]*?-> sect" + str(target) + r"\n",
            "+ { " + cond + " } [Use " + dlabel + " as Guardian (once).] **Use " + dlabel + " as Guardian (once).**\n"
            + "    ~ " + flagvar + " = 1\n"
            + "    -> sect" + str(target) + "\n")


def _hdr(sid, comment):
    return ("str", "=== sect%d ===\n" % sid,
            "=== sect%d ===\n// P2: %s\n" % (sid, comment))


def _gold_gain(n):
    return ("~ temp goldbefore14 = gold\n"
            + "~ add_gold(%d)\n" % n
            + "**Took {gold - goldbefore14} Gold Crowns. Gold: {gold}.**\n")


def _gold_take(n, label):
    return ("+ [Take " + label + ".] **Take " + label + ".**\n"
            + "    ~ temp goldbefore14 = gold\n"
            + "    ~ add_gold(%d)\n" % n
            + "    **Took {gold - goldbefore14} Gold Crowns. Gold: {gold}.**\n"
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _offers(weapons):
    return "".join("-> b14_offer_weapon(%s) ->\n" % w for w in weapons)


def _quiver_take():
    return ("+ { b14_has_quiver == 0 } [Take Quiver.] **Take Quiver.**\n"
            + "    ~ b14_has_quiver = 1\n"
            + "    **Took Quiver (Special).**\n"
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _arrows_take(sid, n, quiver_gate=True):
    if n >= 6:
        sp = ("    ~ temp sp%d = 6 - b14_arrows\n" % sid
              + "    { sp%d < 0:\n" % sid
              + "        ~ sp%d = 0\n" % sid
              + "    }\n"
              + "    { sp%d > 6:\n" % sid
              + "        ~ sp%d = 6\n" % sid
              + "    }\n")
    else:
        sp = ("    ~ temp sp%d = %d\n" % (sid, n)
              + "    { b14_arrows + sp%d > 6:\n" % sid
              + "        ~ sp%d = 6 - b14_arrows\n" % sid
              + "    }\n"
              + "    { sp%d < 0:\n" % sid
              + "        ~ sp%d = 0\n" % sid
              + "    }\n")
    cond = "{ b14_has_quiver == 1 }" if quiver_gate else "{ b14_arrows < 6 }"
    extra = ("" if quiver_gate else
             "    { b14_has_quiver == 0:\n"
             "        {\"\"}**Took Quiver (Special).**\n"
             "    }\n"
             "    ~ b14_has_quiver = 1\n")
    return ("+ " + cond + " [Take Arrows.] **Take Arrows.**\n"
            + sp
            + "    ~ b14_arrows = b14_arrows + sp%d\n" % sid
            + extra
            + "    **Took {sp%d} Arrows. Arrows: {b14_arrows}.**\n" % sid
            + "+ [Leave it.] **Leave it.**\n"
            + "    **Left it.**\n"
            + "-\n")


def _lose_one(sid):
    return ("~ temp lost%d = b14_lose_one_pack_item()\n" % sid
            + "{ lost%d == 1:\n" % sid
            + "    {\"\"}**Lost {b14_lost_item} (Backpack).**\n"
            + "}\n"
            + "{ lost%d == 0:\n" % sid
            + "    {\"\"}**No Backpack items to lose.**\n"
            + "}\n")


def _gold_erase_lose(sid):
    return ("~ temp goldbefore14 = gold\n"
            + "~ gold = 0\n"
            + "{ \"\"}**Lost {goldbefore14} Gold Crowns (pouch).**\n"
            + _lose_one(sid))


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


def _bow_loss(sid):
    return ("~ temp had%d = b14_has_bow\n" % sid
            + "{ had%d == 1:\n" % sid
            + "    ~ b14_has_bow = 0\n"
            + "    {\"\"}**Lost Bow.**\n"
            + "}\n")


def _wrap_loss(n, cond_neg):
    old = ("~ lw_end = lw_end - %d\n" % n
           + "~ check_death()\n"
           + "{lw_dead:\n"
           + "    -> game_over\n"
           + "}\n")
    new = ("{ " + cond_neg + ":\n"
           + "    ~ lw_end = lw_end - %d\n" % n
           + "    ~ check_death()\n"
           + "    {lw_dead:\n"
           + "        -> game_over\n"
           + "    }\n"
           + "    {lw_dead == 0:\n"
           + "        {\"\"}**Lost %d ENDURANCE. (END: {lw_end})**\n" % n
           + "    }\n"
           + "}\n")
    return ("str", old, new)


def _riddle(target, fallback):
    return ("str", "-> sect%d\n" % fallback,
            "+ [Answer %d.] **Answer %d.** -> sect%d\n" % (target, target, target)
            + "+ [Incorrect or cannot answer.] **Incorrect or cannot answer.** -> sect%d\n" % fallback)


def _whistle_brass():
    return (_tl_pack("b14_has_whistle", "Whistle")
            + _tl_pack("b14_has_brass_key", "Brass Key"))


PATCHES = {
    6: [("str", "-> sect281\n",
         "// P2: explicit restore 3 END coded basic (cap at max; P3 heal sweep revisits; single ->281 kept)\n"
         + _restore(3) + "-> sect281\n")],
    7: [("str", "// TODO(mech-meal)\n// TODO(1-link-other)\n",
         "// P2: -3 exertion coded basic + meal structure Grand Huntmastery-exempt basic (b14_require_meal; P3 upgrades variants; single ->201 kept)\n"
         + _loss(3) + _meal_code(7))],
    9: [("str", "// TODO(mech-gold)\n// TODO(mech-item)\n",
         "// P2: erase all Gold Crowns + lose 1 Backpack item (deterministic named loss; single ->82 kept)\n"
         + _gold_erase_lose(9))],
    11: [_hdr(11, "MagiMagic+Guardian gate 227 (73 open, declinable); no Arrow cost stated in sect11/227 (fn13 cost is sect243 only)"),
         _gate(227, MM_G)],
    12: [("str", "// TODO(immunity)\n",
          "// P2: Jewelled Mace/Helshezag possession gate 330 (212 open, declinable)\n"),
         _gate(330, "(b14_has_jewelled_mace == 1 or b14_has_helshezag == 1)")],
    13: [("str", "// TODO(mech-item)\n",
          "// P2: Statuette of Zagarna take (Special Item; choices 56/44 kept open)\n"
          + _tl_special("b14_has_statuette_zagarna", "Statuette of Zagarna"))],
    20: [("str", "// TODO(mech-item)\n",
          "// P2: armoury list takes Sword/Dagger/Broadsword offers + Quiver + 4 Arrows cap6 (choices 308/152 kept open)\n"
          + _offers(["Sword", "Dagger", "Broadsword"])
          + _quiver_take()
          + _arrows_take(20, 4, quiver_gate=False))],
    21: [("str", "-> sect229\n",
          "// P2: explicit restore 4 END coded basic (cap at max; P3 heal sweep revisits; single ->229 kept)\n"
          + _restore(4) + "-> sect229\n")],
    23: [("str", "// TODO(mech-item)\n",
          "// P2: Kai-alchemy+Guardian election ->69 once-per-book per discipline (fn7; Bow leg 245 / fallback 338 kept open)\n"),
         _elect(69, KA_G + " and b14_elected_kai_alchemy == 0", "b14_elected_kai_alchemy", "Kai-alchemy")],
    25: [("str", "// TODO(mech-item)\n",
          "// P2: takes Whistle/Brass Key (Backpack Items; single ->47 kept)\n"
          + _whistle_brass())],
    33: [("str", "// TODO(1-link-other)\n",
           "// P2: -8 kept as coded (single ->196 kept)\n")],
    37: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: Statuette of Zagarna take (Special Item; single ->209 kept)\n"
          + _tl_special("b14_has_statuette_zagarna", "Statuette of Zagarna"))],
    40: [("str", "// TODO(mech-item)\n",
          "// P2: Brass Key take (Backpack Item; single ->304 kept)\n"
          + _tl_pack("b14_has_brass_key", "Brass Key"))],
    41: [("str", "// TODO(1-link-other)\n",
           "// P2: -6 kept as coded (single ->213 kept)\n")],
    50: [("str", "// TODO(mech-item)\n",
          "// P2: elections KaiAlch+Guardian ->69 / MagiMagic+Guardian ->108 once-per-book per discipline (Bow leg 245 / fallback 338 kept open)\n"),
         _elect(69, KA_G + " and b14_elected_kai_alchemy == 0", "b14_elected_kai_alchemy", "Kai-alchemy"),
         _elect(108, MM_G + " and b14_elected_magi_magic == 0", "b14_elected_magi_magic", "Magi-magic")],
    55: [("str", "// TODO(1-link-other)\n",
          "// P2: -5 unless GrandNexus coded (conditional wrap; single ->133 kept)\n"),
         _wrap_loss(5, "b14_has_gm(GrandNexus) == 0")],
    69: [_hdr(69, "END split <=14->320 / >=15->120 coded (complementary legs, one always open)"),
         _gate(320, "lw_end <= 14"),
         _gate(120, "lw_end >= 15")],
    70: [("str", "// TODO(mech-item)\n",
          "// P2: Drakkarim uniform taken+worn (margin, no slot) + KaiSurge+KaiAlchemy gate 314 (26 open, declinable)\n"
          + "~ b14_has_uniform = 1\n"
          + "**Wearing the Drakkarim uniform (worn, not Backpack).**\n"),
         _gate(314, "b14_has_gm(KaiSurge) == 1 and b14_has_gm(KaiAlchemy) == 1")],
    76: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
          "// P2: chamber list takes (all Backpack Items): Tinderbox/Laumspur-3-doses/VialGoldDust/Conch/SilverFlask/GreenKey/BrassKey/CopperKey/Rope/Comb (single ->331 kept)\n"
          + _tl_pack("b14_has_tinderbox", "Tinderbox")
          + _laumspur_take(76, 3)
          + _tl_pack("b14_has_vial_gold_dust", "Vial of Gold Dust")
          + _tl_pack("b14_has_conch_shell", "Conch Shell")
          + _tl_pack("b14_has_silver_flask", "Silver Flask")
          + _tl_pack("b14_has_green_key", "Green Key")
          + _tl_pack("b14_has_brass_key", "Brass Key")
          + _tl_pack("b14_has_copper_key", "Copper Key")
          + _rope_take()
          + _tl_pack("b14_has_comb", "Comb"))],
    83: [("str", "-> sect290\n",
          "// P2: explicit restore 6 END coded basic (cap at max; P3 heal sweep revisits; single ->290 kept)\n"
          + _restore(6) + "-> sect290\n")],
    85: [_hdr(85, "Assimilance+Guardian gate 324 / KaiAlchemy gate 74 (153 open, declinable)"),
         _gate(324, "b14_has_gm(Assimilance) == 1 and b14_is_guardian() == 1"),
         _gate(74, "b14_has_gm(KaiAlchemy) == 1")],
    86: [("str", "// TODO(mech-meal)\n",
          "// P2: meal structure dual-exempt GrandHuntmastery+GrandNexus basic (b14_require_meal_ghgn; P3 upgrades variants; single ->300 kept)\n"
          + _meal_code(86, ghgn=True))],
    94: [_hdr(94, "Lantern-or-(Torch+Tinderbox) possession gate 223 (14 open, declinable)"),
         _gate(223, LANTERN_TORCH)],
    97: [("str", "// TODO(mech-item)\n",
          "// P2: FP no txn (weapon retrieved flavour; silent RNT coded P1)\n")],
    101: [("str", "-> sect267\n",
           "// P2: explicit -3 END coded basic (healing-transfer cost; single ->267 kept)\n"
           + _loss(3) + "-> sect267\n")],
    102: [("str", "// TODO(mech-item)\n",
           "// P2: Bow lost if held before P1 combat (had-guarded)\n"
           + _bow_loss(102))],
    103: [("str", "// TODO(1-link-other)\n",
           "// P2: -8 kept as coded (Nexus stated insufficient; single ->39 kept)\n")],
    107: [_hdr(107, "GrandHuntmastery+Guardian gate 22 (232 open, declinable)"),
          _gate(22, GH_G)],
    108: [("str", "// TODO(mech-item)\n",
           "// P2: END split <=14->23 / >=15->296 coded (complementary legs, one always open)\n"),
          _gate(23, "lw_end <= 14"),
          _gate(296, "lw_end >= 15")],
    110: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
           "// P2: -3 END loss before Statuette of Zagarna take (R2: source order; draft loss below removed, single ->209 kept)\n"
           + _loss(3)
           + _tl_special("b14_has_statuette_zagarna", "Statuette of Zagarna")),
          ("str", "~ lw_end = lw_end - 3\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect209\n",
           "-> sect209\n")],
    112: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
           "// P2: lose 1 Backpack item damaged beyond repair (deterministic named loss; single ->337 kept)\n"
           + _lose_one(112))],
    114: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
           "// P2: trunk list takes (all Backpack Items): Rope/Lantern/SilverBowl/Whistle/BrassKey/BlackKey/Hammer + 2 Meals partial (single ->224 kept)\n"
           + _rope_take()
           + _tl_pack("b14_has_lantern", "Lantern")
           + _tl_pack("b14_has_silver_bowl", "Silver Bowl")
           + _tl_pack("b14_has_whistle", "Whistle")
           + _tl_pack("b14_has_brass_key", "Brass Key")
           + _tl_pack("b14_has_black_key", "Black Key")
           + _tl_pack("b14_has_hammer", "Hammer")
           + _meal_partial_take(114, 2))],
    115: [("str", "// TODO(mech-meal)\n",
           "// P2: meal structure Grand Huntmastery-exempt basic (b14_require_meal; P3 upgrades variants; fatigue loud pick coded P1 below)\n"
           + _meal_code(115))],
    116: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (orb flavour; choices 208/86 kept open)\n")],
    117: [("str", "// TODO(1-link-other)\n",
           "// P2: -4 kept as coded (single ->72 kept)\n")],
    119: [("str", "// TODO(mech-item)\n",
           "// P2: Brass Key take (Backpack Item; single ->304 kept)\n"
           + _tl_pack("b14_has_brass_key", "Brass Key"))],
    120: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (sphere spell-success flavour; single ->188 kept)\n")],
    127: [("str", "// TODO(1-link-other)\n",
           "// P2: combination-lock answers 3 correct (fn4) / 43 incorrect-or-cannot kept\n"),
          _riddle(3, 43)],
    130: [_hdr(130, "Oede possession gate 306 (49 open, declinable)"),
          _gate(306, "b14_dose_oede > 0")],
    131: [_hdr(131, "elections KaiAlch+Guardian ->69 / MagiMagic+Guardian ->108 once-per-book per discipline (fn9; fallback 338 kept open)"),
          _elect(69, KA_G + " and b14_elected_kai_alchemy == 0", "b14_elected_kai_alchemy", "Kai-alchemy"),
          _elect(108, MM_G + " and b14_elected_magi_magic == 0", "b14_elected_magi_magic", "Magi-magic")],
    140: [("str", "// TODO(mech-item)\n",
           "// P2: Spear offer (single ->47 kept)\n"
           + _offers(["Spear"]))],
    141: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (Brass Key possession gate coded sect271)\n")],
    143: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (arrow sphere-success flavour; bow-strict firing is P9; single ->188 kept)\n")],
    157: [("str", "// TODO(nav-mech)\n",
           "// P2: Statuette of Zagarna possession gate 336 (87 open, declinable)\n"),
          _gate(336, "b14_has_statuette_zagarna == 1")],
    159: [("str", "// TODO(mech-item)\n",
           "// P2: takes Whistle/Brass Key (Backpack Items; single ->47 kept)\n"
           + _whistle_brass())],
    164: [("str", "// TODO(mech-item)\n",
           "// P2: Rope+1 coded P1; Rope takes sects76/114 wire b14_has_rope\n")],
    165: [("str", "// TODO(mech-gold)\n// TODO(mech-item)\n",
           "// P2: erase all Gold Crowns + lose 1 Backpack item (deterministic named loss; single ->82 kept)\n"
           + _gold_erase_lose(165))],
    176: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
           "// P2: Statuette of Slutar take (Special Item; single ->7 kept)\n"
           + _tl_special("b14_has_statuette_slutar", "Statuette of Slutar"))],
    180: [("str", "// TODO(mech-item)\n",
           "// P2: Statuette of Zagarna take (Special Item; choices 56/44 kept open)\n"
           + _tl_special("b14_has_statuette_zagarna", "Statuette of Zagarna"))],
    181: [("str", "// TODO(1-link-other)\n",
           "// P2: combination-lock answers 20 correct (fn6) / 297 incorrect-or-cannot kept\n"),
          _riddle(20, 297)],
    186: [("str", "// TODO(mech-item)\n",
           "// P2: Drakkarim uniform disposed if worn (fn11) + -3 unless KaiScreen coded (conditional wrap; choices 116/86 kept open)\n"
           + "{ b14_has_uniform == 1:\n"
           + "    ~ b14_has_uniform = 0\n"
           + "    {\"\"}**Disposed of the Drakkarim uniform.**\n"
           + "}\n"),
          _wrap_loss(3, "b14_has_gm(KaiScreen) == 0")],
    190: [("str", "// TODO(mech-meal)\n// TODO(1-link-other)\n",
           "// P2: meal structure Grand Huntmastery-exempt basic (b14_require_meal; P3 upgrades variants; single ->201 kept)\n"
           + _meal_code(190))],
    191: [("str", "// TODO(1-link-other)\n",
           "// P2: -4 kept as coded (single ->229 kept)\n")],
    192: [_hdr(192, "Lantern-or-(Torch+Tinderbox) possession gate 223 (14 open, declinable)"),
          _gate(223, LANTERN_TORCH)],
    195: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (retained AnimalControl flavour; combat coded P1)\n")],
    199: [("str", "// TODO(mech-item)\n",
           "// P2: Bow lost if held before combat sect (had-guarded; arrow pulp is P9 bow-strict)\n"
           + _bow_loss(199))],
    203: [_hdr(203, "GrandHuntmastery+Guardian gate 2 (269 open, declinable)"),
          _gate(2, GH_G)],
    204: [("str", "// TODO(nav-mech)\n",
           "// P2: Statuette of Slutar possession gate 336 (87 open, declinable)\n"),
          _gate(336, "b14_has_statuette_slutar == 1")],
    207: [("str", "-> sect267\n",
           "// P2: explicit -3 END coded basic (healing-transfer cost; single ->267 kept)\n"
           + _loss(3) + "-> sect267\n")],
    208: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
           "// P2: explicit restore 3 END coded basic (cap at max; P3 heal sweep revisits; single ->86 kept)\n"
           + _restore(3))],
    209: [("str", "// TODO(1-link-other)\n",
           "// P2: -5 unless GrandNexus coded (conditional wrap; single ->133 kept)\n"),
          _wrap_loss(5, "b14_has_gm(GrandNexus) == 0")],
    216: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (terminal narration, -> game_over kept)\n")],
    220: [("str", "// TODO(1-link-other)\n",
           "// P2: combination-lock answers 8 correct (fn5) / 154 incorrect-or-cannot kept\n"),
          _riddle(8, 154)],
    223: [("str", "// TODO(mech-item)\n",
           "// P2: erase Lantern else Torch if held (single ->200 kept)\n"
           + "~ temp had223 = b14_has_lantern\n"
           + "{ had223 == 1:\n"
           + "    ~ b14_has_lantern = 0\n"
           + "    {\"\"}**Lost Lantern.**\n"
           + "}\n"
           + "{ had223 == 0 and b14_has_torch == 1:\n"
           + "    ~ b14_has_torch = 0\n"
           + "    {\"\"}**Lost Torch.**\n"
           + "}\n")],
    225: [("str", "// TODO(1-link-other)\n",
           "// P2: explicit -3 END cost coded basic (single ->172 kept)\n"
           + _loss(3))],
    229: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn beyond P1 combat flags (MB/Psi immune, Kai-surge halved)\n")],
    230: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
           "// P2: takes Brass Key (keep one) + Sword/Dagger offers + 2 Meals partial + 80 Kika = 8 Gold Crowns + Bottle of Wine (single ->68 kept)\n"
           + _tl_pack("b14_has_brass_key", "Brass Key")
           + _offers(["Sword", "Dagger"])
           + _meal_partial_take(230, 2)
           + _gold_take(8, "8 Gold Crowns (80 Kika)")
           + _tl_pack("b14_has_wine", "Bottle of Wine"))],
    239: [("str", "// TODO(nav-mech)\n",
           "// P2: Vashna/Helshezag possession gate 61 (137 open, declinable)\n"),
          _gate(61, "(b14_has_vashna == 1 or b14_has_helshezag == 1)")],
    243: [_hdr(243, "Flameshaft MagiMagic+Guardian gate 52 with 1 Arrow cost (fn13, inserted leg) + KaiAlchemy gate 346 (94 open, declinable)"),
          ("regex",
           r"(\+\s*(?:\{[^}]*\}\s*)?\[[^\n]*?-> sect346\n)",
           "+ { b14_has_gm(MagiMagic) == 1 and b14_is_guardian() == 1 and b14_arrows > 0 } [Use Flameshaft as Magi-magic Guardian.] **Use Flameshaft as Magi-magic Guardian.**\n"
           "    ~ b14_arrows = b14_arrows - 1\n"
           "    {\"\"}**Used 1 Arrow (Flameshaft). Arrows: {b14_arrows}.**\n"
           "    -> sect52\n"
           "\\1"),
          _gate(346, "b14_has_gm(KaiAlchemy) == 1")],
    245: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (bow-shot flavour; silent RNT coded P1, bow-strict firing is P9)\n")],
    246: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
           "// P2: Statuette of Zagarna take (Special Item; single ->209 kept)\n"
           + _tl_special("b14_has_statuette_zagarna", "Statuette of Zagarna"))],
    257: [("str", "// TODO(mech-item)\n",
           "// P2: takes Whistle/Brass Key (Backpack Items; single ->47 kept)\n"
           + _whistle_brass())],
    259: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (sphere-success flavour; single ->188 kept)\n")],
    266: [_hdr(266, "GrandHuntmastery+Guardian gate 22 (232 open, declinable)"),
          _gate(22, GH_G)],
    268: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (wall-torch bonfire flavour; silent RNT coded P1)\n")],
    271: [("str", "// TODO(nav-mech)\n",
           "// P2: Brass Key possession gate 141 (255 open, declinable)\n"),
          _gate(141, "b14_has_brass_key == 1")],
    276: [("str", "// TODO(mech-item)\n",
           "// P2: Green Key take record (single ->133 kept; sect76 Backpack record shares toggle)\n"
           + _tl_pack("b14_has_green_key", "Green Key"))],
    277: [("str", "// TODO(mech-item)\n",
           "// P2: Rope+1 coded P1; Rope takes sects76/114 wire b14_has_rope\n")],
    278: [("str", "// TODO(mech-meal)\n",
           "// P2: meal structure Grand Huntmastery-exempt basic (b14_require_meal; P3 upgrades variants; single ->70 kept)\n"
           + _meal_code(278))],
    288: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn beyond coded -10 pre-loss (combat coded P1)\n")],
    296: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (sphere spell-success flavour; single ->188 kept)\n")],
    297: [("str", "// TODO(1-link-other)\n",
           "// P2: -5 unless GrandNexus coded (conditional wrap; single ->133 kept)\n"),
          _wrap_loss(5, "b14_has_gm(GrandNexus) == 0")],
    298: [("str", "// TODO(mech-meal)\n// TODO(1-link-other)\n",
           "// P2: meal structure Grand Huntmastery-exempt basic (b14_require_meal; P3 upgrades variants; single ->201 kept)\n"
           + _meal_code(298))],
    300: [("str", "// TODO(mech-gold)\n// TODO(mech-item)\n",
           "// P2: FP no txn (gold-veined flavour; single ->240 kept)\n")],
    304: [("str", "// TODO(mech-meal)\n// TODO(mech-gold)\n// TODO(mech-item)\n",
           "// P2: meal structure Grand Huntmastery-exempt basic (b14_require_meal; P3 upgrades variants) + gold FP no amount + KaiAlchemy gate 18 / Telegnosis gate 274 (146 open, declinable)\n"
           + _meal_code(304)),
          _gate(18, "b14_has_gm(KaiAlchemy) == 1"),
          _gate(274, "b14_has_gm(Telegnosis) == 1")],
    306: [("str", "// TODO(mech-item)\n",
           "// P2: Oede dose consumed if held (single ->172 kept)\n"
           + "{ b14_dose_oede > 0:\n"
           + "    ~ b14_dose_oede = b14_dose_oede - 1\n"
           + "    {\"\"}**Used 1 dose of Oede. Oede: {b14_dose_oede}.**\n"
           + "}\n"
           + "{ b14_dose_oede == 0:\n"
           + "    {\"\"}**No Oede held.**\n"
           + "}\n")],
    308: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
           "// P2: Statuette of Zagarna take (Special Item; single ->209 kept)\n"
           + _tl_special("b14_has_statuette_zagarna", "Statuette of Zagarna"))],
    319: [("str", "// TODO(1-link-other)\n",
           "// P2: combination-lock answers 3 correct (fn4) / 297 incorrect-or-cannot kept\n"),
          _riddle(3, 297)],
    320: [_hdr(320, "MagiMagic+Guardian election ->108 once-per-book per discipline (fn15; Bow leg 245 / fallback 338 kept open)"),
          _elect(108, MM_G + " and b14_elected_magi_magic == 0", "b14_elected_magi_magic", "Magi-magic")],
    322: [("str", "// TODO(1-link-other)\n",
           "// P2: -15 kept as coded (single ->72 kept)\n")],
    326: [("str", "// TODO(mech-item)\n// TODO(1-link-other)\n",
           "// P2: Statuette of Zagarna take (Special Item; single ->209 kept)\n"
           + _tl_special("b14_has_statuette_zagarna", "Statuette of Zagarna"))],
    336: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (statuette possession gates coded sects157/204; possession retained; single ->200 kept)\n")],
    338: [("str", "// TODO(mech-item)\n",
           "// P2: FP no txn (thrown-weapon flavour; silent RNT coded P1)\n")],
    342: [("str", "// TODO(mech-gold)\n// TODO(mech-item)\n",
           "// P2: erase all Gold Crowns + lose 1 Backpack item (deterministic named loss; -3 coded below; single ->82 kept)\n"
           + _gold_erase_lose(342))],
    349: [_hdr(349, "KaiScreen+Guardian gate 84 (129 open, declinable)"),
          _gate(84, "b14_has_gm(KaiScreen) == 1 and b14_is_guardian() == 1")],
    218: [_hdr(218, "R1: unconditional -2 END coded (number-word amount missed by draft digit parser; single ->57 kept)"),
          ("str", "-> sect57\n", _loss(2) + "-> sect57\n")],
    236: [_hdr(236, "R1: unconditional -3 END before choices coded (number-word amount missed by draft digit parser; choices 29/177 kept)"),
          ("str", "+ [Stop here for a few minutes rest.]", _loss(3) + "+ [Stop here for a few minutes rest.]")],
}


# R1: survivor-only Lost prints for draft-coded fixed losses (draft pattern
# had check_death + game-over divert but no print; amounts per source census).
def _loss_print(n):
    old = ("~ lw_end = lw_end - %d\n" % n
           + "~ check_death()\n{lw_dead:\n    -> game_over\n}\n")
    return ("str", old, old
            + "{lw_dead == 0:\n    {\"\"}**Lost %d ENDURANCE. (END: {lw_end})**\n}\n" % n)


DRAFT_LOSS_PRINT = {18: 1, 28: 2, 32: 4, 33: 8, 41: 6, 45: 5, 51: 2, 103: 8,
                    113: 2, 117: 4, 154: 5, 178: 7, 179: 2, 191: 4,
                    198: 2, 241: 3, 247: 4, 258: 5, 265: 4, 317: 4, 322: 15,
                    323: 1, 342: 3, 348: 1}
for _sid, _n in sorted(DRAFT_LOSS_PRINT.items()):
    if _sid in PATCHES:
        PATCHES[_sid].append(_loss_print(_n))
    else:
        PATCHES[_sid] = [_hdr(_sid, "R1: survivor-only Lost print for draft-coded -%d END loss" % _n),
                         _loss_print(_n)]

# R1: discipline-name labels for generic "Use it." legs gated at P2.
for _sid, _old, _new in (
        (85, "[Use it.] **Use it.** -> sect74", "[Use Kai-alchemy.] **Use Kai-alchemy.** -> sect74"),
        (304, "[Use it.] **Use it.** -> sect18", "[Use Kai-alchemy.] **Use Kai-alchemy.** -> sect18"),
        (304, "[Use it (2).] **Use it (2).** -> sect274", "[Use Telegnosis.] **Use Telegnosis.** -> sect274")):
    PATCHES[_sid].append(("str", _old, _new))


def split_pass(errors):
    """Split sect1 into pages <=40 wrapped (cut block per sid)."""
    targets = {1: (2, 4)}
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
            if sid == 1 and "-> sect309" not in new_knot:
                errors.append("sect1 split broke divert 309")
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
PATCHES.setdefault(76, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(230, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))

def main():
    errors = []
    patches = {k: v for k, v in PATCHES.items() if v}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 14 first (then enrich_p1)")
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
    for _sid, _need in ((7, "b14_require_meal()"), (7, "lw_end - 3"),
                        (86, "b14_require_meal_ghgn()"), (115, "b14_require_meal()"),
                        (190, "b14_require_meal()"), (278, "b14_require_meal()"),
                        (298, "b14_require_meal()"), (304, "b14_require_meal()"),
                        (12, "b14_has_jewelled_mace"), (12, "b14_has_helshezag"),
                        (70, "b14_has_uniform"), (70, "KaiSurge"),
                        (186, "b14_has_uniform = 0"), (186, "KaiScreen"),
                        (157, "b14_has_statuette_zagarna"), (204, "b14_has_statuette_slutar"),
                        (13, "b14_has_statuette_zagarna"), (176, "b14_has_statuette_slutar"),
                        (239, "b14_has_vashna"), (271, "b14_has_brass_key"),
                        (11, "MagiMagic"), (11, "b14_is_guardian"),
                        (85, "Assimilance"), (85, "KaiAlchemy"),
                        (107, "GrandHuntmastery"), (203, "GrandHuntmastery"),
                        (266, "GrandHuntmastery"), (349, "KaiScreen"),
                        (23, "b14_elected_kai_alchemy"), (50, "b14_elected_magi_magic"),
                        (131, "b14_elected_kai_alchemy"), (320, "b14_elected_magi_magic"),
                        (69, "lw_end <= 14"), (108, "lw_end >= 15"),
                        (243, "b14_arrows"), (243, "-> sect52"), (243, "KaiAlchemy"),
                        (127, "-> sect3"), (181, "-> sect20"), (220, "-> sect8"), (319, "-> sect3"),
                        (20, "b14_offer_weapon(Sword)"), (20, "b14_has_quiver"),
                        (76, "b14_has_tinderbox"), (76, "add_laumspur(3)"), (76, "b14_has_rope"),
                        (114, "b14_has_lantern"), (230, "add_gold(8)"),
                        (140, "b14_offer_weapon(Spear)"),
                        (9, "gold = 0"), (165, "b14_lose_one_pack_item"),
                        (112, "b14_lose_one_pack_item"), (342, "gold = 0"),
                        (102, "b14_has_bow = 0"), (199, "b14_has_bow = 0"),
                        (6, "lw_end + 3"), (21, "lw_end + 4"), (83, "lw_end + 6"),
                        (208, "lw_end + 3"), (101, "lw_end - 3"), (207, "lw_end - 3"),
                        (225, "lw_end - 3"),
                        (55, "GrandNexus"), (209, "GrandNexus"), (297, "GrandNexus"),
                        (306, "b14_dose_oede"), (130, "b14_dose_oede"),
                        (223, "b14_has_lantern = 0"), (94, "b14_has_lantern"), (192, "b14_has_lantern"),
                        (276, "b14_has_green_key"), (304, "Telegnosis"), (304, "KaiAlchemy"),
                        (1, "split long")):
        _txt = _tables.get(_sid, "")
        if _need not in _txt:
            if _need.startswith("b14_require_meal") and "require_meal" in _txt:
                continue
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
