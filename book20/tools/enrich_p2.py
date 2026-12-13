#!/usr/bin/env python3
"""P2 gates/takes/gold/drains enrichment for Book 20 draft (idempotent).

Re-derived for B20 from B20 source maintext (Dec 10; see decisions.log
p2-*). B19 P2 method mirrored (TODO->comment/code at the TODO anchor,
visibility gates with open fallback kept, deterministic losses,
survivor prints, readability splits); every sect number/amount below
is B20-censused, never copied from B19. B19-only mechanisms with no
B20 counterpart are dropped; B20-only mechanisms are coded fresh:
LIVE Gold (spend/gate/drain census, toolkit add_gold cap 50 +
b20_pay_gold), Platinum Amulet in-book-only gates with Special-cap
exception forced records (sects89/296) and possession-wrapped
restores (sects48/281/303, P1 blocks), sect57 sum-gate erases with
the 6+20+31 trio toggles (takes sects139/100/155), Shamath's Potion
and Muntaag Honey Backpack chains, Blue Diamond/Korlinium item-chain
gates in non-TODO sects (27/220/258/331, B19 header-gate precedent),
Skarn-Ska take at sect307 setting b20_has_skarn_ska (record sect50).

Clears the P2-owned TODO categories after P1 (mech-item65/
mech-gold21/mech-meal5/nav-mech9/1-link-other31/evade-deferred2/
hand-rnt2 = 135) to 0, leaving only the P5-owned categories
immunity19/temp-mods14 = 33. Meals: exactly 5 forced GH-exempt
sects (88/95/158/196/204) coded basic via b20_require_meal (B19 P2
split; P3 owns print/variant upgrades). Deterministic prose losses
coded: sects24(-3)/138(-4)/167(-4)/181(-2)/212(-2)/236(-2)/
245(-2)/304(-1) + sect48 Deliverance +20 (possession/once-guarded);
survivor prints added for draft-coded fixed losses (sect76 excluded:
draft unconditional vs source Sun-Lord conditional, flagged P5).
Readability splits: sects160/90/23/84/33/13/232/89/180/53/290, all
// P2: split long (B19 P2 owned splits). Requires book20/rules.ink
P2 additions (tome/trio/diamond/shamath/honey toggles wired into
pack_used/special_count/lose-one/reset + offer/pay/meal/lose helpers).
Bare **bold**; fix_bold_cond guards later.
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
BOOK20 = HERE.parent
FULL = BOOK20 / "build" / "full"
CHUNKS = book_paths(BOOK20).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"

T_ITEM = "// TODO(mech-item)\n"
T_GOLD = "// TODO(mech-gold)\n"
T_MEAL = "// TODO(mech-meal)\n"
T_LINK = "// TODO(1-link-other)\n"
T_NAV = "// TODO(nav-mech)\n"
T_EVADE = "// TODO(evade-deferred)\n"
T_HAND = "// TODO(hand-rnt)\n"

TELE_GT = "b20_has_gm(Telegnosis) == 1 and b20_is_grand_thane() == 1"
ASSIM_GUARD = "b20_has_gm(Assimilance) == 1 and b20_is_guardian() == 1"
ASSIM_GH_OR = "b20_has_gm(Assimilance) == 1 or b20_has_gm(GrandHuntmastery) == 1"
EDGED = ("(weapons ? Sword or weapons ? Broadsword or weapons ? Axe or weapons ? Dagger "
         "or weapons ? BoneSword or special ? Sommerswerd or b20_has_skarn_ska == 1)")
SUM57 = ("b20_has_nzapok_amulet == 1 and b20_has_kunae_ring == 1 "
         "and b20_has_scarab_wingless_dragon == 1")
PLAT = "b20_has_platinum_amulet == 1"
SKARN = "b20_has_skarn_ska == 1"
SOMM = "has_sommerswerd() == 1"
GOLD_ANY = "gold > 0"


def _meal_code(sid):
    t = "ate%d" % sid
    return ("~ temp %s = b20_require_meal()\n" % t
            + "{ %s == 2:\n" % t
            + "    {\"\"}**Hunted a meal (Grand Huntmastery).**\n"
            + "}\n"
            + "{ %s == 1:\n" % t
            + "    {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ %s == 0:\n" % t
            + "    {\"\"}**Starved. Lost {b20_last_starve} END. (END: {lw_end})**\n"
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
            + "    { " + var + " == 1:\n"
            + "        **Left the found " + label + ". (Already carrying one - kept.)**\n"
            + "    }\n"
            + "    { " + var + " == 0:\n"
            + "        **Left the " + label + ".**\n"
            + "    }\n"
            + "-\n")


def _tl_special(var, label):
    return ("+ { " + var + " == 0 } [Take " + label + ".] **Take " + label + ".**\n"
            + "    ~ " + var + " = 1\n"
            + "    **Took " + label + " (Special).**\n"
            + "+ [Leave the " + label + ".] **Leave the " + label + ".**\n"
            + "    { " + var + " == 1:\n"
            + "        **Left the found " + label + ". (Already carrying one - kept.)**\n"
            + "    }\n"
            + "    { " + var + " == 0:\n"
            + "        **Left the " + label + ".**\n"
            + "    }\n"
            + "-\n")


def _gate(target, cond):
    return ("regex",
            r"\+ (\[[^\n]*?-> sect" + str(target) + r"\n)",
            r"+ {" + cond + r"} \1")


def _hdr(sid, comment):
    return ("str", "=== sect%d ===\n" % sid,
            "=== sect%d ===\n// P2: %s\n" % (sid, comment))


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
    return "-> b20_lose_n_pack_items(%d) ->\n" % n


def _forced_special(var, label):
    return ("{ " + var + " == 0:\n"
            + "    ~ " + var + " = 1\n"
            + "    {\"\"}**Recorded " + label + " (Special).**\n"
            + "}\n")


def _erase_special(var, label):
    return ("{ " + var + " == 1:\n"
            + "    ~ " + var + " = 0\n"
            + "    {\"\"}**Erased " + label + " (Special).**\n"
            + "}\n")


def _erase_pack(var, label):
    return ("{ " + var + " == 1:\n"
            + "    ~ " + var + " = 0\n"
            + "    {\"\"}**Erased " + label + " (Backpack).**\n"
            + "}\n")


def _gold_spend(sid, n):
    return ("~ temp paid%d = b20_pay_gold(%d)\n" % (sid, n)
            + "{\"\"}**Paid {paid%d} Gold Crowns. Gold {gold}/50.**\n" % sid)


def _offer(w):
    return "-> b20_offer_weapon(%s) ->\n" % w


# R5/tunnel-sweep (B20): the two exit branches formerly ended ->->
# (tunnel return). Sect260 is entered by normal divert, so a bare
# tunnel return pops an empty frame stack and crashes; branches now
# fall through the "-" gather to the continuation below.
def _arrows_take(sid, n):
    # R6: Arrows at sect260 are limited by Quiver space (source
    # sentence); taking Arrows records the Quiver if not held
    # (B18 _quiver_take form), closing the P4 LOUD no-quiver edge
    # and making the wizard Bow-without-Quiver warnings accurate.
    return ("+ [Take up to %d Arrows.] **Take up to %d Arrows.** ->\n" % (n, n)
            + "    { b20_has_quiver == 0:\n"
            + "        ~ b20_has_quiver = 1\n"
            + "        **Took Quiver (Special).**\n"
            + "    }\n"
            + "    ~ temp qa%d = 6 - b20_arrows\n" % sid
            + "    { qa%d < 0:\n" % sid
            + "        ~ qa%d = 0\n" % sid
            + "    }\n"
            + "    { qa%d > %d:\n" % (sid, n)
            + "        ~ qa%d = %d\n" % (sid, n)
            + "    }\n"
            + "    ~ b20_arrows = b20_arrows + qa%d\n" % sid
            + "    { qa%d > 0:\n" % sid
            + "        **Took {qa%d} Arrows. Arrows: {b20_arrows}.**\n" % sid
            + "    }\n"
            + "    { qa%d == 0:\n" % sid
            + "        **Arrows full (cap 6). Arrows: {b20_arrows}.**\n"
            + "    }\n"
            + "+ [Leave the Arrows.] **Leave the Arrows.** ->\n"
            + "-\n")


def _armoury260():
    # Source rack order: Sword/Spear/Axe/Broadsword/Arrows/Bow.
    return (_offer("Sword") + _offer("Spear") + _offer("Axe")
            + _offer("Broadsword") + _arrows_take(260, 6)
            + "-> b20_offer_bow ->\n")


def _fp(text):
    return "// P2: FP no txn (%s)\n" % text


def _drain_old(sid):
    return (T_GOLD + T_ITEM + T_HAND
            + "~ temp roll = roll_rnt()\n"
            + "**You pick {roll}.**\n"
            + "-> sect63\n")


def _drain_new(sid):
    return ("// P2: RNT drain coded (pick 0-4 lose 1 Backpack Item -- own choice inexpressible "
            "with unordered toggles, deterministic lose-one per B19 precedent / 5-9 lose ALL Gold)\n"
            + "~ temp pick%d = roll_rnt()\n" % sid
            + "{\"\"}**You pick {pick%d}.**\n" % sid
            + "~ temp got%d = 0\n" % sid
            + "~ temp gold%d = 0\n" % sid
            + "{ pick%d <= 4:\n" % sid
            + "    ~ got%d = b20_lose_one_pack_item()\n" % sid
            + "    { got%d == 1:\n" % sid
            + "        {\"\"}**Lost {b20_lost_item} (Backpack).**\n"
            + "    }\n"
            + "    { got%d == 0:\n" % sid
            + "        {\"\"}**No Backpack items to lose.**\n"
            + "    }\n"
            + "}\n"
            + "{ pick%d >= 5:\n" % sid
            + "    ~ gold%d = gold\n" % sid
            + "    ~ gold = 0\n"
            + "    { gold%d > 0:\n" % sid
            + "        {\"\"}**Lost all Gold Crowns ({gold%d}). Gold {gold}/50.**\n" % sid
            + "    }\n"
            + "    { gold%d == 0:\n" % sid
            + "        {\"\"}**Held no Gold Crowns to lose. Gold {gold}/50.**\n"
            + "    }\n"
            + "}\n"
            + "-> sect63\n")


def _amulet_wrap(sid, note, deliverance=False):
    old = ("// P1: Platinum restore pick(0=10)x2 capped lw_end_max (loud) before choice legs (%s)\n" % note
           + "~ temp pick%d = roll_rnt()\n" % sid
           + "{\"\"}**You pick {pick%d}.**\n" % sid
           + "{ pick%d == 0:\n" % sid
           + "    ~ pick%d = 10\n" % sid
           + "}\n"
           + "~ temp gain%d = pick%d + pick%d\n" % (sid, sid, sid)
           + "~ lw_end = lw_end + gain%d\n" % sid
           + "{ lw_end > lw_end_max:\n"
           + "    ~ lw_end = lw_end_max\n"
           + "}\n"
           + "{\"\"}**Restored END to {lw_end}.**\n")
    body = ("~ temp pick%d = roll_rnt()\n" % sid
            + "{\"\"}**You pick {pick%d}.**\n" % sid
            + "{ pick%d == 0:\n" % sid
            + "    ~ pick%d = 10\n" % sid
            + "}\n"
            + "~ temp gain%d = pick%d + pick%d\n" % (sid, sid, sid)
            + "~ temp pre%d = lw_end\n" % sid
            + "~ lw_end = lw_end + gain%d\n" % sid
            + "{ lw_end > lw_end_max:\n"
            + "    ~ lw_end = lw_end_max\n"
            + "}\n"
            + "{ pre%d < lw_end:\n" % sid
            + "    {\"\"}**Restored END to {lw_end}.**\n"
            + "}\n")
    indented = "".join("    " + ln + "\n" for ln in body.splitlines())
    # R1 marker preservation (B19 R1 pattern): re-emit the consumed
    # // P1: line so enrich_p1 standalone reruns on final chunks skip
    # this knot (comment-only, JSON unchanged).
    new = ("// P1: Platinum restore pick(0=10)x2 capped lw_end_max (loud) before choice legs (%s)\n" % note
           + "// P2: Platinum restore possession-wrapped (fires only if b20_has_platinum_amulet == 1; "
           "P1 roll block kept verbatim inside the gate)\n")
    if deliverance:
        new += ("// P2: Deliverance +20 prose restore coded (once-guarded by b20_deliverance_used, "
                "sect48 footnote; capped lw_end_max)\n"
                + "{ b20_has_gm(Deliverance) == 1 and b20_deliverance_used == 0:\n"
                + "    ~ b20_deliverance_used = 1\n"
                + "    ~ lw_end = lw_end + 20\n"
                + "    { lw_end > lw_end_max:\n"
                + "        ~ lw_end = lw_end_max\n"
                + "    }\n"
                + "    {\"\"}**Deliverance restored 20 ENDURANCE. (END: {lw_end})**\n"
                + "}\n")
    new += ("{ b20_has_platinum_amulet == 1:\n" + indented + "}\n")
    return ("str", old, new)


PATCHES = {
    5: [("str", T_ITEM,
         _fp("three-way secret-name guess recalled from memory; no record/take instruction; choices Hulka/Khula/Lukha kept open"))],
    8: [("str", T_ITEM,
         "// P2: Backpack loss coded below as deterministic lose-three (source: delete first three recorded Backpack Items -- exact list positions inexpressible with unordered toggles, B19 precedent); Telegnosis+GrandThane gate 269 coded below (-5 END already coded in draft, survivor print below; 348 open)\n"
         + _lose_n(3)),
        _gate(269, TELE_GT)],
    13: [("str", T_ITEM,
          _fp("death by sea creature, no item txn; ->game_over kept"))],
    20: [("str", T_ITEM,
          _fp("ring-to-worm fight is narrative; no item recorded; single ->228 kept"))],
    24: [("str", '-> combat("Haemodyls", 49, 45, 0, 0, 0) ->\n',
          "// P2: -3 END coded loss before combat (vine-lash prose, death-guarded; temp-mods/immunity TODOs above kept for P5)\n"
          + _loss(3) + '-> combat("Haemodyls", 49, 45, 0, 0, 0) ->\n')],
    27: [_hdr(27, "Korlinium Scabbard possession gate 258 coded below (341 open; P2-created item chain, records sects50/341; Somm leg upstream sect223 is P5)"),
         _gate(258, "b20_has_korlinium == 1")],
    28: [("str", T_ITEM,
          _fp("ring pickup/refusal is a player choice with no record instruction (pickup sect128 is a death trap); both legs kept open"))],
    33: [("str", T_ITEM,
          _fp("Tome consulted then stowed (already held, no new record at this sect); arch/ignore choices kept open"))],
    34: [("str", T_LINK,
          _fp("draft -2 END already coded and kept (survivor print below); single ->54 kept"))],
    41: [("str", T_GOLD + T_NAV,
          "// P2: Gold possession gate 109 coded below (any Gold Crowns; no payment here -- spends booked at outcome sects195/257/143 per source erase sentences; 65 open)\n"),
         _gate(109, GOLD_ANY)],
    48: [_amulet_wrap(48, "amulet entry gate P2; Deliverance +20 prose restore deferred P2", deliverance=True)],
    50: [("str", T_ITEM,
          "// P2: Skarn-Ska + Korlinium Scabbard forced Special records coded below (imperative record instructions, arrival via sect307 take; Skarn toggle already set at sect307 choice, guarded here); Platinum Amulet gate 180 coded below (296 open)\n"
          + _forced_special("b20_has_skarn_ska", "Skarn-Ska")
          + _forced_special("b20_has_korlinium", "Korlinium Scabbard")),
         _gate(180, PLAT)],
    53: [("str", T_ITEM + T_LINK,
          "// P2: Tome of Darkness forced Special record coded below (imperative record, cap exception no-discard at Special maximum; Platinum already possessed on this arrival, no amulet txn; single ->329 kept)\n"
          + _forced_special("b20_has_tome_of_darkness", "Tome of Darkness"))],
    54: [("str", T_ITEM,
          _fp("secret name shouted (learned sect84); no record/txn; single ->201 kept"))],
    56: [("str", T_ITEM,
          _fp("wrong-name arrival, death by spears; no item txn; ->game_over kept"))],
    57: [("str", T_ITEM,
          "// P2: sect57 erases coded below (all three sum items erased from Special on entry: Nza'pok Amulet 6, Kunae Ring 20, Scarab 31; RNT bands P1 kept)\n"
          + _erase_special("b20_has_nzapok_amulet", "Nza'pok Amulet")
          + _erase_special("b20_has_kunae_ring", "Kunae Ring")
          + _erase_special("b20_has_scarab_wingless_dragon", "Scarab of the Wingless Dragon"))],
    60: [("str", T_NAV,
          "// P2: Shamath's Potion possession gate 315 coded below (218 open)\n"),
         _gate(315, "b20_has_shamath_potion == 1")],
    68: [("str", T_GOLD,
          "// P2: FP no gold txn (gold is an armour simile only); Skarn-Ska gate 211 coded below (Sommerswerd leg 121 kept open -- Somm possession gates are the P5 audit per B19 partition; 282 open)\n"),
         _gate(211, SKARN)],
    71: [("str", T_ITEM,
          _fp("three-way secret-name guess as sect5; no record/txn; choices kept open"))],
    81: [("str", T_GOLD,
          "// P2: FP no gold txn (armour simile only); Skarn-Ska gate 211 coded below (Sommerswerd leg 121 kept open -- Somm possession gates are the P5 audit per B19 partition; 282 open)\n"),
         _gate(211, SKARN)],
    84: [("str", T_ITEM,
          _fp("Tome consulted and stowed; secret name revealed in prose is lore for sect54, no record/txn here; single ->275 kept"))],
    88: [("str", T_MEAL,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b20_require_meal; P3 owns print/variant upgrades per B19 split; single ->33 kept)\n"
          + _meal_code(88))],
    89: [("str", T_ITEM + T_LINK,
          "// P2: Platinum Amulet + Tome of Darkness forced Special records coded below (imperative records, cap exception no-discard at Special maximum; declined-sword arrival via sect307; single ->329 kept)\n"
          + _forced_special("b20_has_platinum_amulet", "Platinum Amulet")
          + _forced_special("b20_has_tome_of_darkness", "Tome of Darkness"))],
    95: [("str", T_MEAL + T_LINK,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b20_require_meal; P3 print upgrades; single ->220 kept)\n"
          + _meal_code(95))],
    100: [("str", T_ITEM,
           "// P2: Kunae Ring forced Special record coded below (imperative record, pocket, runic 20 for sect239; draft -2 END already coded, survivor print below); GrandHuntmastery gate 113 coded below (7 open)\n"
           + _forced_special("b20_has_kunae_ring", "Kunae Ring")),
          _gate(113, "b20_has_gm(GrandHuntmastery) == 1")],
    103: [("str", T_GOLD + T_ITEM + T_LINK,
           "// P2: Gold spend coded below (erase 2 Gold Crowns: square-slot coin + third circular coin, source erase-2 sentence; path total incl. sect143 spend = 3; draft -6 END already coded, survivor print below; mech-item/1-link FP here)\n"
           + _gold_spend(103, 2))],
    104: [("str", T_ITEM,
           _fp("potion properties revealed by Telegnosis narration; no record instruction in this sect (optional take is at sect286); retrieve/cover choices kept open"))],
    105: [("str", T_ITEM,
           _fp("choice-only sect after the binding word; amulet record is forced at sect139, no weapon-possession gate stated here; choices kept open"))],
    106: [("str", T_GOLD,
           "// P2: FP no gold txn (gold-leaf wings scenery; Platinum mention narrative); Assimilance+Guardian gate 72 + Assimilance-or-GrandHuntmastery gate 174 coded below (140 open; draft -4 END already coded, survivor print below)\n"),
          _gate(72, ASSIM_GUARD),
          _gate(174, ASSIM_GH_OR)],
    109: [("str", T_GOLD,
           "// P2: FP no local spend (coin taken from pouch, slot chosen here; source erase sentences book the spends downstream: circular sect195 erase1, square sect257 erase1, triangular sect143 erase1 -- no double-count at 109); slot choices kept open\n")],
    111: [("str", T_ITEM,
           "// P2: Telegnosis gate 76 coded below (spirit-walk leg; 177 open, declinable)\n"),
          _gate(76, "b20_has_gm(Telegnosis) == 1")],
    112: [("str", T_ITEM,
           "// P2: Muntaag Honey optional Backpack take coded below (may-record instruction; Maaken history legs 107/252 kept open ungated, no cross-book state, B19 precedent)\n"
           + _tl_pack("b20_has_muntaag_honey", "Muntaag Honey"))],
    115: [("str", T_EVADE,
           "// P2: evade-deferred resolved as pre-combat branch (no in-sect combat; evade ->35 / fight ->46 kept open, fight combat coded P1 at sect46)\n")],
    117: [("str", T_LINK,
           _fp("draft -4 END already coded and kept (survivor print below); single ->88 kept (meal coded at sect88)"))],
    118: [("str", T_LINK,
           _fp("draft -8 END already coded and kept (survivor print below); single ->290 kept"))],
    121: [_hdr(121, "FLAG P5: undead double-inflicted-loss modifier deferred (possession of Sommerswerd/Skarn-Ska is coded P2, combat modifier audit is P5 per p1-deferred; no code change here)")],
    124: [("str", T_ITEM,
           _fp("Tome consulted then stowed back (retained); secret-name/blood-pool lore carries no record instruction; single ->275 kept"))],
    126: [("str", T_ITEM,
           _fp("canoe escape ends in death; no item txn; ->game_over kept"))],
    128: [("str", T_ITEM,
           _fp("ring transforms into a trap maw; no take/erase instruction; ->game_over kept"))],
    129: [("str", _drain_old(129), _drain_new(129))],
    131: [("str", T_LINK,
           _fp("draft -2 END already coded and kept (survivor print below); single ->17 kept"))],
    138: [_hdr(138, "-4 END coded loss below (prayer prose, death-guarded; empties mech_untodoed debt)"),
          ("str", "-> sect272\n",
           "// P2: -4 END coded loss (prayer cost, prose-only in draft)\n" + _loss(4) + "-> sect272\n")],
    139: [("str", T_ITEM + T_LINK,
           "// P2: Nza'pok Amulet forced Special record coded below (imperative record, pocket, runic 6 for sect57 sum; election made at sect105; single ->314 kept)\n"
           + _forced_special("b20_has_nzapok_amulet", "Nza'pok Amulet"))],
    143: [("str", T_GOLD,
           "// P2: Gold spend coded below (erase 1 just-lost triangular coin per source; second coin in hand, its spend booked at sect195/103 destination; repeats are one-shot per source wording, no re-purchase loop)\n"
           + _gold_spend(143, 1)),
          ("str", "+ [Insert your second Gold Crown into the circular slot.] **Insert your second Gold Crown into the circular slot.** -> sect195\n"
           "+ [Insert the coin into the square slot.] **Insert the coin into the square slot.** -> sect103\n",
           "// R4: second-coin insert choices gated on holding the coin(s) (entry via sect109 guarantees >=1 for the head spend only; at gold 0/1 the free insert opened the portal for Paid 0/1 -- live bug)\n"
           "+ {gold >= 1} [Insert your second Gold Crown into the circular slot.] **Insert your second Gold Crown into the circular slot.** -> sect195\n"
           "+ {gold >= 2} [Insert the coin into the square slot.] **Insert the coin into the square slot.** -> sect103\n"
           "+ [Do not insert another coin (or have too few Gold Crowns).] **Do not insert another coin (or have too few Gold Crowns).** -> game_over\n")],
    145: [("str", T_ITEM,
           _fp("council-meeting lead-in only; item offers are choice legs at sect223 (Sommerswerd gate there is P5 audit); single ->223 kept"))],
    150: [("str", T_ITEM + T_LINK,
           "// P2: Tome of Darkness erased coded below (book ignites and is consumed on the bridge, explicit erase instruction; guarded; single ->248 kept)\n"
           + _erase_special("b20_has_tome_of_darkness", "Tome of Darkness"))],
    151: [("str", _drain_old(151), _drain_new(151))],
    152: [("str", T_ITEM,
           _fp("secret name shouted (knowledge from Tome lore, no record instruction); struck opal is scenery; single ->201 kept"))],
    155: [("str", T_ITEM,
           "// P2: Scarab of the Wingless Dragon forced Special record coded below (imperative record, pocket, runic 31 for sect57 sum; Helgor history legs 84/124 kept open ungated)\n"
           + _forced_special("b20_has_scarab_wingless_dragon", "Scarab of the Wingless Dragon"))],
    157: [("str", T_GOLD,
           "// P2: FP no gold txn (diamond/gold-leaf scenery); Assimilance+Guardian gate 72 + Assimilance-or-GrandHuntmastery gate 174 coded below (140 open)\n"),
          _gate(72, ASSIM_GUARD),
          _gate(174, ASSIM_GH_OR)],
    158: [("str", T_MEAL,
           "// P2: meal structure GrandHuntmastery-exempt basic coded below (b20_require_meal; P3 print upgrades; single ->33 kept)\n"
           + _meal_code(158))],
    159: [("str", T_ITEM,
           "// P2: Muntaag Honey erased coded below (package hurled to the beast on entry via sect268 gate; guarded; single ->210 kept)\n"
           + _erase_pack("b20_has_muntaag_honey", "Muntaag Honey"))],
    164: [("str", T_ITEM,
           "// P2: Dagger erased coded below (explicit erase-from-Weapons-List, tip melted in slot -- identity explicit, not a wielded proxy; draft -4 END already coded, survivor print below; single ->343 kept)\n"
           + "{ weapons ? Dagger:\n"
           + "    ~ weapons -= Dagger\n"
           + "    {\"\"}**Dagger destroyed. Weapons: {weapons}.**\n"
           + "}\n")],
    165: [("str", T_LINK,
           _fp("draft -3 END already coded and kept (survivor print below); single ->86 kept"))],
    167: [("str", "+ [Attempt to escape from these angry insects.] **Attempt to escape from these angry insects.** -> sect212\n",
           "// P2: -4 END coded loss before the choice (Kai-blast cost, prose-only in draft; empties mech_untodoed debt)\n"
           + _loss(4)
           + "+ [Attempt to escape from these angry insects.] **Attempt to escape from these angry insects.** -> sect212\n")],
    171: [("str", T_ITEM,
           _fp("Tome shown to minions is narrative (already recorded on the 180/296 routes); unconditional death, no txn; ->game_over kept"))],
    180: [("str", T_ITEM + T_LINK,
           "// P2: Tome of Darkness forced Special record coded below (imperative record, cap exception no-discard; Platinum already possessed on this arrival via sect50 gate; single ->329 kept)\n"
           + _forced_special("b20_has_tome_of_darkness", "Tome of Darkness"))],
    181: [("str", "// P1: GrandPathsmanship+1 GrandHuntmastery+1(add-another) <=2->342 <=7->117 else->221 (pre-pick -2 END prose deferred P2; R4: GH mod restored, missed at P1) (boring silent)\n",
           "// P2: -2 END coded loss before the pick (wagon-landing jolt prose, death-guarded)\n"
           + _loss(2)
           + "// P1: GrandPathsmanship+1 GrandHuntmastery+1(add-another) <=2->342 <=7->117 else->221 (pre-pick -2 END prose deferred P2; R4: GH mod restored, missed at P1) (boring silent)\n")],
    185: [("str", T_LINK,
           _fp("1-link-other only (temp-mods/immunity TODOs above kept for P5); sole exit ->70 already coded post-combat"))],
    186: [("str", T_ITEM,
           "// P2: END-partition gates coded below (current END <=4 ->276 / >=5 ->303, exclusive source partition; sect303 restore is possession-wrapped)\n"),
          _gate(276, "lw_end <= 4"),
          _gate(303, "lw_end >= 5")],
    187: [("str", T_LINK,
           _fp("draft -6 END already coded and kept (survivor print below); single ->290 kept"))],
    190: [("str", T_NAV,
           "// P2: Dagger-weapon gate 164 + Arrow gate 244 coded below (199 open; arrow erase at sect244 is the slot-use spend, coded with the bow pass P4 -- gate reads b20_arrows > 0 only)\n"),
          _gate(164, "weapons ? Dagger"),
          _gate(244, "b20_arrows > 0")],
    191: [("str", T_ITEM,
           "// P2: Muntaag Honey optional Backpack take coded below (may-record instruction; Maaken history legs kept open ungated)\n"
           + _tl_pack("b20_has_muntaag_honey", "Muntaag Honey"))],
    195: [("str", T_GOLD + T_ITEM + T_LINK,
           "// P2: Gold spend coded below (erase 1 Gold Crown, circular slot opens portal, source erase-1 sentence; mech-item/1-link FP here)\n"
           + _gold_spend(195, 1))],
    196: [("str", T_MEAL + T_LINK,
           "// P2: meal structure GrandHuntmastery-exempt basic coded below (b20_require_meal; P3 print upgrades; single ->220 kept)\n"
           + _meal_code(196))],
    198: [("str", T_ITEM,
           _fp("no txn/gate in this sect (wish choices already coded open); Shamath's Potion record is at sect253; retrieve/cover legs kept open"))],
    201: [("str", T_ITEM,
           "// P2: Telegnosis gate 104 coded below (198 open)\n"),
          _gate(104, "b20_has_gm(Telegnosis) == 1")],
    204: [("str", T_MEAL,
           "// P2: meal structure GrandHuntmastery-exempt basic coded below (b20_require_meal; P3 print upgrades; Tome consultation after is narrative, no new record; single ->33 kept)\n"
           + _meal_code(204))],
    212: [("str", '-> combat("Muntaag swarm", 47, 40, 0, 0, 0) ->\n',
           "// P2: -2 END coded loss before combat (briar-fall prose, death-guarded; psychic-double/temp TODOs are P5, P1 marker above kept)\n"
           + _loss(2) + '-> combat("Muntaag swarm", 47, 40, 0, 0, 0) ->\n')],
    213: [("str", T_ITEM,
           _fp("scarab prise-out is narrative in this sect; formal forced record coded at sect155 (its own mech-item patch); single ->155 kept"))],
    214: [("str", T_GOLD,
           "// P2: FP no local spend (square-slot coin lost here, no erase sentence in-sect; source books the spend at successor sect257 erase-the-just-lost-coin -- no double-count; draft -4 END already coded, survivor print below)\n")],
    219: [("str", T_LINK,
           _fp("draft -3 END already coded and kept (survivor print below); single ->290 kept"))],
    220: [_hdr(220, "Blue Diamond possession gate 295 coded below (239 open; P2-created item chain, take sect269)"),
         _gate(295, "b20_has_blue_diamond == 1")],
    221: [("str", T_LINK,
           _fp("draft -2 END already coded and kept (survivor print below); single ->88 kept"))],
    228: [("str", T_GOLD + T_ITEM,
           "// P2: FP no gold txn (gold rings are scenery, no amount); Assimilance+SunPrince gate 273 + Skarn-Ska gate 347 coded below (Sommerswerd leg 188 kept open for P5 audit; 306 open)\n"),
          _gate(273, "b20_has_gm(Assimilance) == 1 and b20_is_sun_prince() == 1"),
          _gate(347, SKARN)],
    230: [("str", T_LINK,
           _fp("draft -3 END already coded and kept (survivor print below); single ->86 kept"))],
    232: [("str", T_ITEM,
           _fp("Tome consulted and re-stowed (already held, no new record); ring lore points to the sect100 record; paddle/beach choices kept open"))],
    233: [("str", T_LINK,
           _fp("draft -5 END already coded and kept (survivor print below); single ->60 kept"))],
    236: [("str", T_ITEM,
           "// P2: -2 END coded loss (psychic-attack cost prose, death-guarded, was uncoded with no TODO) + Muntaag Honey optional Backpack take coded below (may-record instruction; Maaken history legs kept open ungated)\n"
           + _loss(2)
           + _tl_pack("b20_has_muntaag_honey", "Muntaag Honey"))],
    237: [("str", T_GOLD,
           "// P2: FP no gold txn (armour glints-like-gold simile only); Skarn-Ska gate 211 coded below (Sommerswerd leg 121 kept open -- Somm possession gates are the P5 audit per B19 partition; 282 open)\n"),
          _gate(211, SKARN)],
    239: [("str", T_ITEM,
           "// P2: Kunae Ring possession gate on Answer 10 coded below (correct = half the ring's runic 20, recorded sect100; incorrect/cannot ->172 kept open)\n"),
          _gate(10, "b20_has_kunae_ring == 1")],
    245: [("str", T_LINK,
           "// P2: -2 END coded loss below (Teleport spell cost prose, was uncoded; death-guarded)\n"
           + _loss(2))],
    249: [("str", T_ITEM,
           _fp("ring pickup/refusal choices are a trap setup (pickup ->128 death); no record instruction; choices kept open"))],
    250: [("str", T_GOLD,
           "// P2: FP no gold txn (gold = flame colours/treasure scenery, no Crown amount); RNT bands coded P1 kept\n")],
    253: [("str", T_ITEM,
           "// P2: Shamath's Potion optional Backpack take coded below (may-record instruction, phial already grabbed in prose; draft -1 END already coded after, survivor print below; single ->300 kept)\n"
           + _tl_pack("b20_has_shamath_potion", "Shamath's Potion"))],
    255: [("str", T_NAV,
           "// P2: edged-weapon gate 304 coded below (edged = Sword/Broadsword/Axe/Dagger/BoneSword/Sommerswerd/Skarn-Ska proxy list; 24 open)\n"),
          _gate(304, EDGED)],
    256: [("str", T_ITEM,
           "// P2: Shamath's Potion erased coded below (phial hurled at the Tormentress, explicit delete instruction; guarded; single ->150 kept)\n"
           + _erase_pack("b20_has_shamath_potion", "Shamath's Potion"))],
    257: [("str", T_GOLD,
           "// P2: Gold spend coded below (erase 1 just-lost square-slot coin per source; second coin in hand, its spend booked at sect195/309 destination)\n"
           + _gold_spend(257, 1)),
          ("str", "+ [Insert your second Gold Crown into the circular slot.] **Insert your second Gold Crown into the circular slot.** -> sect195\n"
           "+ [Insert the coin into the triangular slot.] **Insert the coin into the triangular slot.** -> sect309\n",
           "// R4: second-coin insert choices gated on holding the coin(s) (entry via sect109 guarantees >=1 for the head spend only; at gold 0/1 the free insert opened the portal for Paid 0/1 -- live bug)\n"
           "+ {gold >= 1} [Insert your second Gold Crown into the circular slot.] **Insert your second Gold Crown into the circular slot.** -> sect195\n"
           "+ {gold >= 2} [Insert the coin into the triangular slot.] **Insert the coin into the triangular slot.** -> sect309\n"
           "+ [Do not insert another coin (or have too few Gold Crowns).] **Do not insert another coin (or have too few Gold Crowns).** -> game_over\n")],
    258: [_hdr(258, "Platinum Amulet possession gate 53 coded below (296 open; task P2 central gate, sect had no draft TODO)"),
         _gate(53, PLAT)],
    260: [("str", T_ITEM + T_LINK,
           "// P2: armoury takes coded below in source order as sequential choices (Sword/Spear/Axe/Broadsword weapon offers, Arrows(6) capped take, Bow offer; keep-any per source list; single ->23 kept)\n"
           + _armoury260())],
    261: [("str", T_NAV,
           "// P2: edged gate 61 + not-edged gate 345 coded below (exclusive source pair: edged leg first, 345 gated on not-edged so the partition is complete for any held weapon)\n"),
          _gate(61, EDGED),
          _gate(345, "not " + EDGED)],
    265: [("str", T_GOLD + T_NAV,
           "// P2: Gold possession gate 109 coded below (any Gold Crowns, identical to sect41; no payment here; 65 open)\n"),
          _gate(109, GOLD_ANY)],
    267: [("str", T_ITEM,
           _fp("secret-name shout/weapon rush/opal narrative; no record/erase/gate instruction; single ->201 kept"))],
    268: [("str", T_NAV,
           "// P2: Muntaag Honey possession gate 159 coded below (321 open; erase on use at sect159)\n"),
          _gate(159, "b20_has_muntaag_honey == 1")],
    269: [("str", T_ITEM,
           "// P2: Blue Diamond optional Special take coded below (if-you-wish-to-keep record instruction; Maaken history legs kept open ungated)\n"
           + _tl_special("b20_has_blue_diamond", "Blue Diamond"))],
    272: [("str", T_NAV,
           "// P2: Shamath's Potion possession gate 256 coded below (146 open)\n"),
          _gate(256, "b20_has_shamath_potion == 1")],
    274: [("str", T_LINK,
           _fp("draft -5 END already coded and kept (survivor print below); single ->90 kept"))],
    281: [_amulet_wrap(281, "amulet entry gate P2")],
    283: [("str", T_NAV,
           "// P2: ordered rank/rope/bow gates coded below (GrandCrown ->246; else Rope ->111; else Bow ->271; else 30 open -- source sequential if/but chain)\n"),
          _gate(246, "b20_is_grand_crown() == 1"),
          _gate(111, "b20_is_grand_crown() == 0 and (b20_has_rope == 1 or pack ? Rope)"),
          _gate(271, "b20_is_grand_crown() == 0 and b20_has_rope == 0 and not (pack ? Rope) and b20_bow_held() == 1")],
    285: [("str", T_ITEM,
           "// P2: Muntaag Honey optional Backpack take coded below (may-record instruction; Maaken history legs kept open ungated)\n"
           + _tl_pack("b20_has_muntaag_honey", "Muntaag Honey"))],
    286: [("str", T_ITEM + T_LINK,
           "// P2: Shamath's Potion optional Backpack take coded below (may-record instruction, alternate leap route of sect253; single ->300 kept)\n"
           + _tl_pack("b20_has_shamath_potion", "Shamath's Potion"))],
    288: [("str", T_LINK,
           _fp("draft -8 END already coded and kept (survivor print below); Platinum mention is narrative precondition only, no branch/gate sentence here; single ->17 kept"))],
    292: [("str", T_LINK,
           _fp("draft -5 END already coded and kept (survivor print below); single ->54 kept"))],
    295: [("str", T_ITEM,
           _fp("Blue Diamond use result knot; possession ensured by the sect220 gate (coded P2 header), diamond retained, no record/erase here; single ->250 kept"))],
    296: [("str", T_ITEM + T_LINK,
           "// P2: Platinum Amulet + Tome of Darkness forced Special records coded below (imperative records, cap exception no-discard at Special maximum; single ->329 kept)\n"
           + _forced_special("b20_has_platinum_amulet", "Platinum Amulet")
           + _forced_special("b20_has_tome_of_darkness", "Tome of Darkness"))],
    297: [("str", T_ITEM,
           "// P2: possession sum gate on Answer 57 coded below (requires all three: Nza'pok Amulet 6 + Kunae Ring 20 + Scarab 31 = 57; incorrect/not-all ->game_over kept, erases at sect57)\n"),
          _gate(57, SUM57)],
    303: [_amulet_wrap(303, "amulet entry gate P2")],
    304: [("str", T_ITEM,
           _fp("mech-item only: no item take/erase/record in source (temp-mods/immunity TODOs above kept for P5; pre-combat -1 coded below before combat)")),
          ("str", '-> combat("Haemodyls", 49, 47, 0, 0, 0) ->\n',
           "// P2: -1 END coded loss before combat (vine-lash prose, death-guarded; immunity/temp TODOs above kept for P5)\n"
           + _loss(1) + '-> combat("Haemodyls", 49, 47, 0, 0, 0) ->\n')],
    307: [_hdr(307, "Skarn-Ska take coded below on the Take leg (sets b20_has_skarn_ska; forced record follows at sect50, guarded)"),
          ("str", "+ [Take this Special Item.] **Take this Special Item.** -> sect50\n",
           "+ [Take this Special Item.] **Take this Special Item.** ->\n"
           + "    { b20_has_skarn_ska == 0:\n"
           + "        ~ b20_has_skarn_ska = 1\n"
           + "        {\"\"}**Took Skarn-Ska (Special).**\n"
           + "    }\n"
           + "    -> sect50\n")],
    309: [("str", T_GOLD + T_ITEM + T_LINK,
           "// P2: Gold spend coded below (erase 2 Gold Crowns: failed triangular coin + third circular coin, source erase-2 sentence; path total incl. sect257 spend = 3; draft -6 END already coded, survivor print below)\n"
           + _gold_spend(309, 2))],
    311: [("str", T_GOLD + T_ITEM,
           _fp("gold ring is a material adjective, no Crown amount/txn; ring retrieve narrative, record downstream at sect100; single ->100 kept"))],
    314: [("str", T_ITEM,
           _fp("Nza'pok Amulet glow dispels the fake island, amulet slipped back in pocket (retained, recorded sect139); no txn here; single ->232 kept"))],
    # R5/tunnel-sweep (B20): exit branches formerly ended ->->; they now
    # fall through the "-" gather to the sect218 continuation below.
    315: [("str", T_ITEM + T_LINK + "To continue.\n-> sect218\n",
           "// P2: Shamath's Potion drink choices coded below (all: restore all lost END + erase potion / half: +5 END, potion kept; both ->218)\n"
           + "+ [Drink all of the potion.] **Drink all of the potion.** ->\n"
           + "    ~ temp pre315a = lw_end\n"
           + "    ~ lw_end = lw_end_max\n"
           + "    { b20_has_shamath_potion == 1:\n"
           + "        ~ b20_has_shamath_potion = 0\n"
           + "        {\"\"}**Erased Shamath's Potion (Backpack).**\n"
           + "    }\n"
           + "    { pre315a < lw_end_max:\n"
           + "        {\"\"}**Restored ENDURANCE to original level. (END: {lw_end})**\n"
           + "    }\n"
           + "+ [Drink half of the potion.] **Drink half of the potion.** ->\n"
           + "    ~ temp pre315h = lw_end\n"
           + "    ~ lw_end = lw_end + 5\n"
           + "    { lw_end > lw_end_max:\n"
           + "        ~ lw_end = lw_end_max\n"
           + "    }\n"
           + "    { lw_end > pre315h:\n"
           + "        {\"\"}**Restored {lw_end - pre315h} ENDURANCE. (END: {lw_end})**\n"
           + "    }\n"
           + "-\n"
           + "To continue.\n-> sect218\n")],
    322: [("str", T_LINK,
           _fp("bolt-dodge/leap narrative only, no mechanic; single ->60 kept"))],
    327: [("str", T_GOLD + T_ITEM,
           _fp("gold orb is material scenery, no Crown txn; scarab record downstream at sect155; keep/pocket choices kept open"))],
    330: [("str", T_ITEM,
           "// P2: Backpack loss coded below as deterministic lose-three (source: delete last-three recorded items, footnote-13 ambiguity ruled last-three-items deterministic first-held per B19 precedent); GrandHuntmastery+Guardian gate 123 coded below (78 open)\n"
           + _lose_n(3)),
          _gate(123, "b20_has_gm(GrandHuntmastery) == 1 and b20_is_guardian() == 1")],
    331: [_hdr(331, "Blue Diamond possession gate 157 coded below (106 open; P2-created item chain, take sect269)"),
         _gate(157, "b20_has_blue_diamond == 1")],
    332: [("str", T_GOLD,
           "// P2: FP no local spend (triangular coin lost here, no erase sentence in-sect; source books the spend at successor sect143 erase-the-just-lost-coin -- no double-count; draft -4 END already coded, survivor print below)\n")],
    334: [("str", T_EVADE,
           "// P2: evade-deferred resolved as pre-combat branch (no in-sect combat; attempt evade ->35 / try to fight ->46 kept open, fight combat coded P1 at sect46)\n")],
    336: [("str", T_ITEM,
           "// P2: FP no take (arrow shatters on armour -- the arrow erase there is a bow spend owned by P4, not coded here to avoid double-coding); GrandNexus+GrandCrown gate 98 + MagiMagic gate 294 + KaiAlchemy gate 135 coded below (224 open)\n"),
          _gate(98, "b20_has_gm(GrandNexus) == 1 and b20_is_grand_crown() == 1"),
          _gate(294, "b20_has_gm(MagiMagic) == 1"),
          _gate(135, "b20_has_gm(KaiAlchemy) == 1")],
    338: [("str", T_ITEM,
           "// P2: possession sum gate on Answer 57 coded below (identical to sect297: 6+20+31 all required; incorrect/not-all ->game_over kept, erases at sect57)\n"),
          _gate(57, SUM57)],
    341: [("str", T_ITEM,
           "// P2: Korlinium Scabbard forced Special record coded below (imperative record, old scabbard exchanged, cap exception no-discard); Platinum Amulet gate 53 coded below (296 open)\n"
           + _forced_special("b20_has_korlinium", "Korlinium Scabbard")),
          _gate(53, PLAT)],
    342: [("str", T_LINK,
           _fp("draft -10 END already coded and kept (survivor print below); single ->88 kept"))],
}


# Survivor prints for draft-coded fixed END losses (amounts unchanged;
# print block mirrors the _loss shape). Sect76 excluded (draft
# unconditional -2 vs source Sun-Lord-or-higher conditional; flagged
# for the P5 gate audit in decisions.log, no TODO carried it).
SURVIVOR_LOSS = {4: 3, 8: 5, 34: 2, 35: 2, 49: 2, 73: 1, 82: 1, 99: 2,
                 100: 2, 103: 6, 106: 4, 110: 3, 117: 4, 118: 8, 131: 2,
                 154: 1, 164: 4, 165: 3, 168: 3, 169: 2, 187: 6, 199: 2,
                 206: 3, 210: 1, 214: 4, 219: 3, 221: 2, 230: 3, 233: 5,
                 244: 4, 246: 1, 253: 1, 274: 5, 277: 2, 288: 8, 292: 5,
                 298: 1, 309: 6, 312: 4, 313: 4, 332: 4, 342: 10}
for _sid, _n in SURVIVOR_LOSS.items():
    _pat = (r" *~ lw_end = lw_end - %d\n *~ check_death\(\)\n"
            r" *\{lw_dead:\n *-> game_over\n *\}\n" % _n)
    _block = ("// P2: survivor print (amount as drafted)\n"
              "{lw_dead == 0:\n"
              "    {\"\"}**Lost %d ENDURANCE. (END: {lw_end})**\n"
              "}\n" % _n)
    if _sid not in PATCHES:
        PATCHES[_sid] = [_hdr(_sid, "survivor print coded below (amount as drafted)")]
    PATCHES[_sid].append(("regex", _pat, r"\g<0>" + _block))


def split_pass(errors):
    """Split long sects into pages (cut block per sid, B19 P2 pattern)."""
    targets = {160: (3, 9), 90: (2,), 23: (3,), 84: (1,), 33: (3,),
               13: (4,), 232: (3,), 89: (8,), 180: (9,), 53: (9,), 290: (2,)}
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


def main():
    errors = []
    patches = {k: v for k, v in PATCHES.items() if v}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 20 first (then enrich_p1)")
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
    for _sid, _need in ((50, "b20_has_platinum_amulet == 1"),
                        (258, "b20_has_platinum_amulet == 1"),
                        (341, "b20_has_korlinium = 1"),
                        (296, "b20_has_platinum_amulet = 1"),
                        (296, "b20_has_tome_of_darkness = 1"),
                        (89, "b20_has_platinum_amulet = 1"),
                        (53, "b20_has_tome_of_darkness = 1"),
                        (180, "b20_has_tome_of_darkness = 1"),
                        (150, "b20_has_tome_of_darkness = 0"),
                        (48, "b20_has_platinum_amulet == 1"),
                        (281, "b20_has_platinum_amulet == 1"),
                        (303, "b20_has_platinum_amulet == 1"),
                        (48, "b20_deliverance_used = 1"),
                        (307, "b20_has_skarn_ska = 1"),
                        (50, "b20_has_skarn_ska = 1"),
                        (100, "b20_has_kunae_ring = 1"),
                        (139, "b20_has_nzapok_amulet = 1"),
                        (155, "b20_has_scarab_wingless_dragon = 1"),
                        (57, "b20_has_nzapok_amulet = 0"),
                        (57, "b20_has_kunae_ring = 0"),
                        (57, "b20_has_scarab_wingless_dragon = 0"),
                        (297, "b20_has_nzapok_amulet == 1"),
                        (338, "b20_has_scarab_wingless_dragon == 1"),
                        (239, "b20_has_kunae_ring == 1"),
                        (129, "b20_lose_one_pack_item()"),
                        (129, "gold129 = gold"),
                        (151, "b20_lose_one_pack_item()"),
                        (151, "gold151 = gold"),
                        (103, "b20_pay_gold(2)"),
                        (143, "b20_pay_gold(1)"),
                        (195, "b20_pay_gold(1)"),
                        (257, "b20_pay_gold(1)"),
                        (309, "b20_pay_gold(2)"),
                        (41, "gold > 0"),
                        (265, "gold > 0"),
                        (88, "b20_require_meal()"),
                        (95, "b20_require_meal()"),
                        (158, "b20_require_meal()"),
                        (196, "b20_require_meal()"),
                        (204, "b20_require_meal()"),
                        (138, "lw_end = lw_end - 4"),
                        (167, "lw_end = lw_end - 4"),
                        (24, "lw_end = lw_end - 3"),
                        (181, "lw_end = lw_end - 2"),
                        (212, "lw_end = lw_end - 2"),
                        (236, "lw_end = lw_end - 2"),
                        (245, "lw_end = lw_end - 2"),
                        (304, "lw_end = lw_end - 1"),
                        (315, "b20_has_shamath_potion = 0"),
                        (253, "b20_has_shamath_potion = 1"),
                        (286, "b20_has_shamath_potion = 1"),
                        (256, "b20_has_shamath_potion = 0"),
                        (112, "b20_has_muntaag_honey = 1"),
                        (191, "b20_has_muntaag_honey = 1"),
                        (236, "b20_has_muntaag_honey = 1"),
                        (285, "b20_has_muntaag_honey = 1"),
                        (159, "b20_has_muntaag_honey = 0"),
                        (269, "b20_has_blue_diamond"),
                        (220, "b20_has_blue_diamond == 1"),
                        (331, "b20_has_blue_diamond == 1"),
                        (260, "b20_offer_weapon(Sword)"),
                        (260, "b20_offer_bow"),
                        (164, "weapons -= Dagger"),
                        (8, "b20_lose_n_pack_items(3)"),
                        (330, "b20_lose_n_pack_items(3)"),
                        (160, "split long"), (90, "split long"),
                        (23, "split long"), (84, "split long"),
                        (33, "split long"), (13, "split long"),
                        (232, "split long"), (89, "split long"),
                        (180, "split long"), (53, "split long"),
                        (290, "split long")):
        if _need not in _tables.get(_sid, ""):
            errors.append(f"sect{_sid} P2 gate missing ({_need})")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p2: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (cf. B19 enrich_p2): in-pipeline p2 sees the 33
    # P5-owned TODOs; a final-chunk standalone rerun after P5 sees 0.
    _deferred = {"immunity": 19, "temp-mods": 14}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"P2 TODO remaining {dict(sorted(counts.items()))} (want only P5-owned immunity19/temp14, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
