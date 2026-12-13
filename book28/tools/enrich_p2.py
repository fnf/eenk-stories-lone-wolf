#!/usr/bin/env python3
"""P2 bulk mechanics for Book 28 draft (idempotent, marker-safe).

Re-derived for B28 from 28thos source maintext + equipmnt (Dec 12;
see decisions.log p2-*). Structure mirrors book27/tools/enrich_p2.py
(lw_ops explicit_split_pass, _gate visibility ops, _loss/_meal_code
helpers, tunnel forms, split_pass); every sect/amount/band below is
B28-censused, asserted fail-loud against source + draft. R1 label sweep in _r1_rename_pass (R1 review: gated [Use it.] x40
named after their gate condition, bare [Do not.] x7 + possess x7 +
choose-not x12 sibling-derived; ungated bow wish legs untouched
for P4). Clears
every P2-owned TODO category (145 -> 12); the 12 temp-mods TODOs
(P5-owned, sects39/63/72/77/82/106/115/143/174/179/200/224) are
never touched by this pass. No P3 wizard, P4 bow/danger/media, or
P5 combat coding: bow wish legs kept open for P4, drink helpers
declared for the P5 offer caller, named combat bonuses/FN7-9 are
P5 readers of P2-set state. Requires book28/rules.ink P2 region.
Bare **bold**; fix_bold_cond guards later. Idempotent: knots with
// P2: skipped (explicit); split skips on // P2: split long.
Sect numbers, digits, code identifiers, short tokens only.
"""
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths, read_text, write_text, split_knots
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK28 = HERE.parent
FULL = BOOK28 / "build" / "full"
CHUNKS = book_paths(BOOK28).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"

T_ITEM = "// TODO(mech-item)\n"
T_GOLD = "// TODO(mech-gold)\n"
T_MEAL = "// TODO(mech-meal)\n"
T_LINK = "// TODO(1-link-other)\n"
T_HAND = "// TODO(hand-rnt)\n"
T_NAV = "// TODO(nav-mech)\n"

GH = "b28_has_gm(GrandHuntmastery) == 1"
GP = "b28_has_gm(GrandPathsmanship) == 1"
GWM = "b28_has_gm(GrandWeaponmastery) == 1"
ASSIM = "b28_has_gm(Assimilance) == 1"
DELIV = "b28_has_gm(Deliverance) == 1"
GNEX = "b28_has_gm(GrandNexus) == 1"
TELE = "b28_has_gm(Telegnosis) == 1"
MAGI = "b28_has_gm(MagiMagic) == 1"
KAICH = "b28_has_gm(KaiAlchemy) == 1"
KSURGE = "b28_has_gm(KaiSurge) == 1"
KSCREEN = "b28_has_gm(KaiScreen) == 1"
HERB = "b28_has_gm(Herbmastery) == 1"
ASTRO = "b28_has_gm(Astrology) == 1"
ELEM = "b28_has_gm(Elementalism) == 1"
GWMBOW = "b28_gwm_bow() == 1"
SUP = "b28_is_superior() == 1"
SEN = "b28_is_sentinel() == 1"
DEF = "b28_is_defender() == 1"
GUA = "b28_is_guardian() == 1"
SUNK = "b28_is_sun_knight() == 1"
SUNL = "b28_is_sun_lord() == 1"
SUNT = "b28_is_sun_thane() == 1"
ENDGE25 = "lw_end >= 25"
ENDLE15 = "lw_end <= 15"

# --- Locked P2 census (re-derived Dec 12 from B28 source+draft) ---
EXPECTED_TEMP = [39, 63, 72, 77, 82, 106, 115, 143, 174, 179, 200, 224]
EXPECTED_MEALS = [7, 9, 89, 97, 154, 295]
EXPECTED_UNCODED_LOSS = {17: 3, 18: 4, 243: 2, 262: 3}
EXPECTED_DELIV_LOSS = {138: (3, 1), 185: (4, 2), 213: (3, 2)}
# Draft boring rolls: bands as emitted (lim,target) list, else-leg last.
EXPECTED_DRAFT_BANDS = {
    10: [(4, 228), (None, 43)], 11: [(4, 288), (None, 30)],
    20: [(3, 217), (6, 64), (None, 163)],
    35: [(4, 228), (None, 43)], 49: [(4, 288), (None, 30)],
    86: [(4, 253), (None, 96)], 118: [(4, 288), (None, 30)],
    133: [(3, 226), (6, 21), (None, 218)],
    149: [(4, 206), (None, 57)], 151: [(4, 288), (None, 30)],
    216: [(4, 228), (None, 43)], 222: [(4, 82), (None, 106)],
    227: [(4, 194), (None, 88)], 252: [(4, 288), (None, 30)],
    268: [(3, 217), (6, 64), (None, 163)],
}
EXPECTED_HAND_BORING = [30, 61, 65, 73, 91, 146, 164, 170, 181, 238, 250, 277]
EXPECTED_HAND_LOUD = [218, 221, 234, 275]
# Source mod patterns (token+digit regexes over plain maintext lower).
EXPECTED_MOD_PATTERNS = {
    30: [r"grand nexus[^.]*add 3"],
    61: [r"25 or higher[^.]*add 2", r"15 or lower[^.]*deduct 2"],
    65: [r"grand weaponmastery with bow[^.]*add 5"],
    73: [r"grand weaponmastery with bow[^.]*add 5"],
    91: [r"grand huntmastery[^.]*add 3"],
    146: [r"kai-surge[^.]*add 1"],
    164: [r"25 or higher[^.]*add 2", r"15 or lower[^.]*deduct 2"],
    170: [r"grand huntmastery[^.]*add 2", r"assimilance[^.]*add 1"],
    181: [r"grand huntmastery[^.]*add 2", r"assimilance[^.]*add 1"],
    238: [r"grand huntmastery[^.]*add 2"],
    250: [r"grand huntmastery[^.]*add 1", r"15 or lower[^.]*deduct 1"],
    277: [r"grand huntmastery[^.]*add 2", r"assimilance[^.]*add 1"],
    275: [r"add 2 if you do not possess deliverance"],
    218: [r"deduct 2 endurance", r"deduct 4 endurance"],
    221: [r"equals the number of endurance points you lose"],
    234: [r"multiply this number by 10", r"ren you win"],
}
EXPECTED_RNT31 = sorted(
    list(EXPECTED_DRAFT_BANDS) + EXPECTED_HAND_BORING
    + EXPECTED_HAND_LOUD + [218, 221, 275])
EXPECTED_RNT31 = sorted(set(EXPECTED_RNT31))


def _meal_code(sid):
    t = "ate%d" % sid
    return ("~ temp %s = b28_require_meal()\n" % t
            + "{ %s == 2:\n" % t
            + "    {\"\"}**Hunted a meal (Grand Huntmastery).**\n"
            + "}\n"
            + "{ %s == 1:\n" % t
            + "    {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ %s == 0:\n" % t
            + "    {\"\"}**Starved. Lost {b28_last_starve} END. (END: {lw_end})**\n"
            + "}\n"
            + "{lw_dead:\n"
            + "    -> game_over\n"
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


def _loss_deliv(sid, full_n, deliv_n):
    return ("~ temp dmg%d = %d\n" % (sid, full_n)
            + "{ %s:\n" % DELIV
            + "    ~ dmg%d = %d\n" % (sid, deliv_n)
            + "}\n"
            + "~ lw_end = lw_end - dmg%d\n" % sid
            + "~ check_death()\n"
            + "{lw_dead:\n"
            + "    -> game_over\n"
            + "}\n"
            + "{lw_dead == 0:\n"
            + "    {\"\"}**Lost {dmg%d} ENDURANCE. (END: {lw_end})**\n" % sid
            + "}\n")


def _gate(target, cond):
    return ("regex",
            r"\+ (\[[^\n]*?-> sect" + str(target) + r"\n)",
            r"+ {" + cond + r"} \1")


def _hdr(sid, comment):
    return ("str", "=== sect%d ===\n" % sid,
            "=== sect%d ===\n// P2: %s\n" % (sid, comment))


def _fp(text):
    return "// P2: FP no txn (%s)\n" % text


def _record_exempt(var, label):
    return ("{ %s == 0:\n" % var
            + "    ~ %s = 1\n" % var
            + "    {\"\"}**Recorded %s (Special Item).**\n" % label
            + "}\n")


def _record_counted(sid, tag, var, label):
    ok = "ok%d%s" % (sid, tag)
    disc = "disc%d%s" % (sid, tag)
    return ("{ %s == 0:\n" % var
            + "    ~ temp %s = 0\n" % ok
            + "    { b28_special_count() < 12:\n"
            + "        ~ %s = 1\n" % ok
            + "    }\n"
            + "    { b28_special_count() >= 12:\n"
            + "        ~ temp %s = b28_lose_one_special()\n" % disc
            + "        { %s == 1:\n" % disc
            + "            ~ %s = 1\n" % ok
            + "            {\"\"}**Discarded {b28_lost_item} (Special Item) in favour of the %s.**\n" % label
            + "        }\n"
            + "        { %s == 0:\n" % disc
            + "            {\"\"}**Special Items at maximum: discard another Special Item for the %s.**\n" % label
            + "        }\n"
            + "    }\n"
            + "    { %s == 1:\n" % ok
            + "        ~ %s = 1\n" % var
            + "        {\"\"}**Recorded %s (Special Item).**\n" % label
            + "    }\n"
            + "}\n")


def _rnt_code(sid, mods, bands, note):
    out = ("// P2: RNT band coded (%s)\n" % note
           + "~ temp roll%d = roll_rnt()\n" % sid)
    for cond, delta in mods:
        sign = "+" if delta >= 0 else "-"
        if cond is None:
            out += "~ roll%d = roll%d %s %d\n" % (sid, sid, sign, abs(delta))
        else:
            out += ("{ %s:\n" % cond
                    + "    ~ roll%d = roll%d %s %d\n" % (sid, sid, sign, abs(delta))
                    + "}\n")
    out += "{\n"
    for lim, tgt in bands:
        if lim is None:
            out += "- else:\n"
        else:
            out += "- roll%d <= %d:\n" % (sid, lim)
        out += "    -> sect%d\n" % tgt
    out += "}\n"
    return out


def _hand_rnt(code):
    return ("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+", code)


def _administer(sid, var, label):
    was = "was%d" % sid
    return ("~ temp %s = %s\n" % (was, var)
            + "{ %s > 0:\n" % was
            + "    ~ %s = %s - 1\n" % (var, var)
            + "    {\"\"}**Used 1 %s. %s doses: {%s}.**\n" % (label, label, var)
            + "}\n"
            + "{ %s == 0:\n" % was
            + "    {\"\"}**No %s to give.**\n" % label
            + "}\n")


# R5/tunnel-sweep (book28) CRASH FIX: leave branches in _tunnel87/
# _tunnel124/_tunnel192/_tunnel227/_tunnel237 formerly ended ->-> (bare
# tunnel return) in sect knots entered by normal divert (no tunnel
# frame) -- inkcpp_cl pop_frame crash (B21 R2/B29 R5 class). Branches
# now fall through their dash gather to the continuation below. No
# affected sect is tunnel-called; sect192 checked: below its gather is
# only the -> sect20 divert (no skip-stitch), sect227 continues to RNT.
def _tunnel87():
    out = ("// P2: workshop search coded below (search-finds list; Laumspur x2 doses live via sect196 gate; Gallowbrush/Ashexa inert takes, 0 use sects in source)\n"
           + "- (take87)\n")
    out += ("+ { b28_took87_laumspur == 0 and (b28_laumspur_potions > 0 or pack_used() < pack_cap) } [Take the Laumspur (2 doses).] **Take the Laumspur (2 doses).** ->\n"
            + "    ~ b28_took87_laumspur = 1\n"
            + "    ~ b28_laumspur_potions = b28_laumspur_potions + 2\n"
            + "    **Took 2 Laumspur doses. Laumspur doses: {b28_laumspur_potions}.**\n"
            + "    -> take87\n")
    out += ("+ { b28_has_gallowbrush == 0 and pack_used() < pack_cap } [Take the Gallowbrush (1 dose).] **Take the Gallowbrush (1 dose).** ->\n"
            + "    ~ b28_has_gallowbrush = 1\n"
            + "    **Took Gallowbrush (Backpack Item).**\n"
            + "    -> take87\n")
    out += ("+ { b28_has_ashexa == 0 and pack_used() < pack_cap } [Take the Ashexa Concentrate (1 dose).] **Take the Ashexa Concentrate (1 dose).** ->\n"
            + "    ~ b28_has_ashexa = 1\n"
            + "    **Took Ashexa Concentrate (Backpack Item).**\n"
            + "    -> take87\n")
    out += ("+ [Take nothing more and leave.] **Take nothing more and leave.** ->\n"
            + "-\n")
    return out


def _tunnel124():
    out = ("// P2: buy list coded below (shop census x1: Meal 1GC, 2 Arrows 1GC, Rice Wine 1GC per source prices; buy-loop tunnel, 1 unit per buy, no quantity stepper invented; leave -> sect268 flow)\n"
           + "- (shop124)\n")
    out += ("+ { gold >= 1 and pack_used() < pack_cap } [Buy 1 Meal (1 Gold Crown).] **Buy 1 Meal (1 Gold Crown).** ->\n"
            + "    ~ temp paid124a = b28_pay_gold(1)\n"
            + "    **Paid {paid124a} Gold Crown. Pouch: {gold}/50 Gold Crowns.**\n"
            + "    ~ temp mg124 = add_meals_partial(1)\n"
            + "    **Gained {mg124} Meals. Meals: {meals}.**\n"
            + "    -> shop124\n")
    out += ("+ { gold >= 1 } [Buy 2 Arrows (1 Gold Crown).] **Buy 2 Arrows (1 Gold Crown).** ->\n"
            + "    ~ temp paid124b = b28_pay_gold(1)\n"
            + "    **Paid {paid124b} Gold Crown. Pouch: {gold}/50 Gold Crowns.**\n"
            + "    ~ b28_arrows = b28_arrows + 2\n"
            + "    **Took 2 Arrows. Arrows: {b28_arrows}.**\n"
            + "    -> shop124\n")
    out += ("+ { gold >= 1 and b28_has_rice_wine == 0 and pack_used() < pack_cap } [Buy Rice Wine (1 Gold Crown).] **Buy Rice Wine (1 Gold Crown).** ->\n"
            + "    ~ temp paid124c = b28_pay_gold(1)\n"
            + "    **Paid {paid124c} Gold Crown. Pouch: {gold}/50 Gold Crowns.**\n"
            + "    ~ b28_has_rice_wine = 1\n"
            + "    **Took Rice Wine (Backpack Item).**\n"
            + "    -> shop124\n")
    out += ("+ [Buy nothing more and leave.] **Buy nothing more and leave.** ->\n"
            + "-\n")
    return out


def _tunnel192():
    none_held = ("b28_klorva_doses == 0 and b28_has_sabito_root == 0 "
                 "and b28_has_andui_flask == 0")
    out = ("// P2: trade coded below (4GC each / 10GC all-three / swap-1-Special-for-all-three per source terms; bundle+swap gated on none-held + pack slots; leave -> sect20 flow)\n"
           + "- (trade192)\n")
    out += ("+ { gold >= 4 and (b28_klorva_doses > 0 or pack_used() < pack_cap) } [Buy the Potion of Klorva (4 Gold Crowns).] **Buy the Potion of Klorva (4 Gold Crowns).** ->\n"
            + "    ~ temp paid192a = b28_pay_gold(4)\n"
            + "    **Paid {paid192a} Gold Crowns. Pouch: {gold}/50 Gold Crowns.**\n"
            + "    ~ b28_klorva_doses = b28_klorva_doses + 1\n"
            + "    **Took Potion of Klorva. Klorva doses: {b28_klorva_doses}.**\n"
            + "    -> trade192\n")
    out += ("+ { gold >= 4 and b28_has_sabito_root == 0 and pack_used() < pack_cap } [Buy the Sabito Root (4 Gold Crowns).] **Buy the Sabito Root (4 Gold Crowns).** ->\n"
            + "    ~ temp paid192b = b28_pay_gold(4)\n"
            + "    **Paid {paid192b} Gold Crowns. Pouch: {gold}/50 Gold Crowns.**\n"
            + "    ~ b28_has_sabito_root = 1\n"
            + "    **Took Sabito Root (Backpack Item).**\n"
            + "    -> trade192\n")
    out += ("+ { gold >= 4 and b28_has_andui_flask == 0 and pack_used() < pack_cap } [Buy the Andui Flask (4 Gold Crowns).] **Buy the Andui Flask (4 Gold Crowns).** ->\n"
            + "    ~ temp paid192c = b28_pay_gold(4)\n"
            + "    **Paid {paid192c} Gold Crowns. Pouch: {gold}/50 Gold Crowns.**\n"
            + "    ~ b28_has_andui_flask = 1\n"
            + "    **Took Andui Flask (Backpack Item).**\n"
            + "    -> trade192\n")
    gain3 = ("    ~ b28_klorva_doses = b28_klorva_doses + 1\n"
             + "    **Took Potion of Klorva. Klorva doses: {b28_klorva_doses}.**\n"
             + "    ~ b28_has_sabito_root = 1\n"
             + "    **Took Sabito Root (Backpack Item).**\n"
             + "    ~ b28_has_andui_flask = 1\n"
             + "    **Took Andui Flask (Backpack Item).**\n")
    out += ("+ { gold >= 10 and %s and b28_can_take_all3() == 1 } [Buy all three items (10 Gold Crowns).] **Buy all three items (10 Gold Crowns).** ->\n" % none_held
            + "    ~ temp paid192d = b28_pay_gold(10)\n"
            + "    **Paid {paid192d} Gold Crowns. Pouch: {gold}/50 Gold Crowns.**\n"
            + gain3
            + "    -> trade192\n")
    out += ("+ { b28_special_count() > 1 and %s and b28_can_take_all3() == 1 } [Swap 1 Special Item for all three items.] **Swap 1 Special Item for all three items.** ->\n" % none_held
            + "    ~ temp arrows_before192 = b28_arrows\n"
            + "    ~ temp lost192 = b28_lose_one_special()\n"
            + "    { lost192 == 1:\n"
            + "        {\"\"}**Lost {b28_lost_item} (Special Item).**\n"
            + "    }\n"
            + "    { lost192 == 1 and b28_lost_item == \"Quiver\" and arrows_before192 > 0:\n"
            + "        {\"\"}**Lost {arrows_before192} Arrows with the Quiver. Arrows: 0.**\n"
            + "    }\n"
            + "    { lost192 == 0:\n"
            + "        {\"\"}**No Special Item to trade.**\n"
            + "    }\n"
            + "    { lost192 == 1:\n"
            + "".join("    " + _gl + "\n" for _gl in gain3.splitlines())
            + "    }\n"
            + "    -> trade192\n")
    out += ("+ [Trade nothing more and leave.] **Trade nothing more and leave.** ->\n"
            + "-\n")
    return out


def _tunnel227():
    out = ("// P2: surplus food coded below (decide-to-take sentence; up to 2 Meals this visit, pack-space gated; leave returns to RNT flow)\n"
           + "- (take227)\n")
    out += ("+ { b28_took227_meals == 0 and pack_used() < pack_cap } [Take food for 2 Meals.] **Take food for 2 Meals.** ->\n"
            + "    ~ b28_took227_meals = 1\n"
            + "    ~ temp mg227 = add_meals_partial(2)\n"
            + "    **Gained {mg227} Meals. Meals: {meals}.**\n"
            + "    -> take227\n")
    out += ("+ [Take nothing more and leave.] **Take nothing more and leave.** ->\n"
            + "-\n")
    return out


def _tunnel237():
    out = ("// P2: armoury takes coded below (take-any list, free; visibility-paged page0 LIST weapons / page1 adjuncts+specials; Short Sword maps to Sword token, B21 precedent; Kirusami +1CS / Angsei enemy-CS effects are P5 readers, possession state here; bow/quiver/arrow firing rules P4)\n"
           + "~ b28_armoury_page = 0\n"
           + "- (take237)\n")
    for tok in ("Sword", "Broadsword", "Dagger", "Axe", "Warhammer", "Mace"):
        out += ("+ { b28_armoury_page == 0 and weapons ? %s == 0 and b28_weapons_total() < 2 } [Take %s.] **Take %s.** ->\n"
                % (tok, tok, tok)
                + "    ~ add_weapon(%s)\n" % tok
                + "    **Took %s (Weapon). Weapons: {weapons}.**\n" % tok
                + "    -> take237\n")
    out += ("+ { b28_armoury_page == 1 and weapons ? Sword == 0 and b28_weapons_total() < 2 } [Take Short Sword.] **Take Short Sword.** ->\n"
            + "    ~ add_weapon(Sword)\n"
            + "    **Took Short Sword (Weapon). Weapons: {weapons}.**\n"
            + "    -> take237\n")
    out += ("+ { b28_armoury_page == 1 and b28_has_kirusami == 0 and b28_weapons_total() < 2 } [Take Kirusami.] **Take Kirusami.** ->\n"
            + "    ~ b28_has_kirusami = 1\n"
            + "    **Took Kirusami (Weapon).**\n"
            + "    -> take237\n")
    out += ("+ { b28_armoury_page == 1 and b28_has_bow == 0 and b28_weapons_total() < 2 } [Take Bow.] **Take Bow.** ->\n"
            + "    ~ b28_has_bow = 1\n"
            + "    **Took Bow (Weapon).**\n"
            + "    -> take237\n")
    out += ("+ { b28_armoury_page == 1 and b28_has_quiver == 0 } [Take Quiver.] **Take Quiver.** ->\n"
            + "    ~ b28_has_quiver = 1\n"
            + "    **Took Quiver (Special Item).**\n"
            + "    -> take237\n")
    out += ("+ { b28_armoury_page == 1 and b28_took237_arrows == 0 } [Take 6 Arrows.] **Take 6 Arrows.** ->\n"
            + "    ~ b28_took237_arrows = 1\n"
            + "    ~ b28_arrows = b28_arrows + 6\n"
            + "    **Took 6 Arrows. Arrows: {b28_arrows}.**\n"
            + "    -> take237\n")
    out += ("+ { b28_armoury_page == 1 and b28_has_angsei == 0 } [Take Angsei.] **Take Angsei.** ->\n"
            + "    ~ b28_has_angsei = 1\n"
            + "    **Recorded Angsei (Special Item).**\n"
            + "    -> take237\n")
    out += ("+ { b28_armoury_page == 0 } [Turn the page.] **Turn the page.** ->\n"
            + "    ~ b28_armoury_page = 1\n"
            + "    -> take237\n")
    out += ("+ { b28_armoury_page == 1 } [Turn back a page.] **Turn back a page.** ->\n"
            + "    ~ b28_armoury_page = 0\n"
            + "    -> take237\n")
    out += ("+ [Take nothing more and leave.] **Take nothing more and leave.** ->\n"
            + "-\n")
    return out


def _bare_verified(sid):
    return _hdr(sid, "draft silent RNT bands verified partition-exact at census (bare rolls 0-9, no modifiers in source)")


# ---- gate-only families (wish legs; complements kept open) ----
def _gate_patch(sid, pairs, note):
    tgts = "/".join(str(t) for t, _c in pairs)
    ops = [_hdr(sid, "%s coded below (possess legs ->%s gated; complement kept open)" % (note, tgts))]
    for tgt, cond in pairs:
        ops.append(_gate(tgt, cond))
    return ops


PATCHES = {
    8: [("str", T_ITEM,
         "// P2: half-coins loss coded below (reduce-coins-by-half sentence; floor-half snapshot, actual-delta loud print)\n"
         + "~ temp pre8 = gold\n"
         + "~ gold = gold / 2\n"
         + "{\"\"}**Lost half Belt Pouch money: {pre8 - gold} Gold Crowns. Pouch: {gold}/50 Gold Crowns.**\n")],
    34: [("str", T_ITEM + T_LINK,
          "// P2: Xi-die record coded below (record-as-Special sentence, cap-exempt per need-not-discard print); 1-link consumed here\n"
          + _record_exempt("b28_has_xi_die", "Xi-die"))],
    42: [("str", T_ITEM + T_LINK,
          _fp("Telegnosis weight-reduction narrative (no item txn in source); 1-link consumed here"))],
    45: [("str", T_ITEM,
          _fp("spring-water drink narrative (no item txn in source)"))],
    55: [("str", T_ITEM + T_LINK,
          _fp("enemy-arrow snap narrative (no player item txn; draft -4 END kept); 1-link consumed here"))],
    64: [("str", T_ITEM,
          _fp("rope/canvas shelter narrative (no player item txn; draft -3 END kept)"))],
    66: [("str", T_ITEM,
          _fp("spring-water drink narrative (no item txn in source)"))],
    87: [("str", T_ITEM + T_LINK, _tunnel87() + "// P2: 1-link consumed here (search tunnel above)\n")],
    90: [("str", T_ITEM,
          _fp("potion-preparation narrative by NPC (no player item txn in source)"))],
    100: [("str", T_GOLD,
          "// P2: Kai-screen gate coded below (possess leg ->294 gated; do-not ->28 kept open; gold-word FP: armour filigree scenery, no pouch txn)\n"),
          _gate(294, KSCREEN)],
    102: [("str", T_ITEM + T_LINK,
          "// P2: Sabito erase coded below (erase-after-use sentence; consumed guarded, loud); 1-link consumed here\n"
          + "{ b28_has_sabito_root == 1:\n"
          + "    ~ b28_has_sabito_root = 0\n"
          + "    {\"\"}**Lost Sabito Root (Backpack).**\n"
          + "}\n"
          + "{ b28_has_sabito_root == 0:\n"
          + "    {\"\"}**No Sabito Root to lose.**\n"
          + "}\n")],
    120: [("str", T_ITEM,
          "// P2: Klorva administer coded below (retrieve+administer+erase sentences; 1 dose consumed guarded, loud; no player restore)\n"
          + _administer(120, "b28_klorva_doses", "Potion of Klorva"))],
    124: [("str", T_GOLD + T_ITEM + T_LINK,
          _tunnel124() + "// P2: 1-link consumed here (buy tunnel above)\n")],
    129: [("str", T_ITEM, _fp("enemy bow narrative (Kronar unslings bow; no player item txn)"))],
    139: [("str", T_ITEM + T_LINK,
          "// P2: Kai Weapon steal coded below (erase-from-Special-Items sentence; name stashed for sects12/128 restore); 1-link consumed here\n"
          + "~ temp was139 = b28_kai_weapon\n"
          + "{ was139 != \"\":\n"
          + "    ~ b28_kai_weapon_lost = was139\n"
          + "    ~ b28_kai_weapon = \"\"\n"
          + "    {\"\"}**Lost {was139} (Kai Weapon stolen).**\n"
          + "}\n"
          + "{ was139 == \"\":\n"
          + "    {\"\"}**Kai Weapon not held.**\n"
          + "}\n")],
    140: [("str", T_GOLD, _fp("gold-word keyword narrative: flag emblem scenery (no pouch txn in source)"))],
    153: [("str", T_ITEM + T_LINK,
          "// P2: Xi-die record coded below (record-as-Special sentence, cap-exempt per need-not-discard print); 1-link consumed here\n"
          + _record_exempt("b28_has_xi_die", "Xi-die"))],
    163: [("str", T_ITEM, _fp("rope/canvas shelter narrative (no player item txn; draft -2 END kept)"))],
    166: [("str", T_GOLD, _fp("gold-word keyword narrative: dice gold designs (no pouch txn in source)"))],
    172: [("str", T_ITEM,
          _fp("Kai Weapon dropped narrative at combat entry (possession retained at P2; without-Kai-Weapon combat form is P5-owned, sect139 steal coded there-route)"))],
    188: [("str", T_ITEM + T_LINK, _fp("psychic-skills narrative at combat entry (no item txn; mindblast combat form P5 sect254-family census, noncombat here); 1-link consumed here"))],
    190: [("str", T_ITEM + T_LINK,
          "// P2: Xi-die record coded below (record-as-Special sentence, cap-exempt per need-not-discard print); 1-link consumed here\n"
          + _record_exempt("b28_has_xi_die", "Xi-die"))],
    192: [("str", T_GOLD + T_ITEM + T_LINK,
          _tunnel192() + "// P2: 1-link consumed here (trade tunnel above)\n")],
    196: [("str", T_NAV,
          "// P2: potion gates coded below (Laumspur leg ->297 gated doses>0 / Klorva leg ->120 gated doses>0; neither ->90 kept open)\n"),
          _gate(297, "b28_laumspur_potions > 0"),
          _gate(120, "b28_klorva_doses > 0")],
    217: [("str", T_ITEM, _fp("rope/canvas shelter narrative (no player item txn)"))],
    223: [("str", T_ITEM + T_LINK,
          _fp("enemy stave/axe narrative (no player item txn); 1-link consumed here"))],
    225: [("str", T_ITEM,
          _fp("Kai Weapon dropped narrative at combat entry (possession retained at P2; without-Kai-Weapon combat form is P5-owned)"))],
    227: [_hdr(227, "surplus Meals coded below + draft silent RNT bands verified partition-exact (bare rolls 0-9)"),
         ("str", T_ITEM, _tunnel227())],
    237: [("str", T_ITEM + T_LINK,
          _tunnel237() + "// P2: 1-link consumed here (armoury tunnel above)\n")],
    265: [("str", T_ITEM + T_LINK,
          "// P2: Tome record coded below (record-as-Special sentence; counted, discard-if-max per no-exemption print); 1-link consumed here\n"
          + _record_counted(265, "a", "b28_has_tome_of_tzu", "Tome of Tzu"))],
    267: [("str", T_LINK,
          "// P2: Arrow of Atonement record coded below (record-as-Special + discard-if-max sentences; counted); 1-link consumed here\n"
          + _record_counted(267, "a", "b28_has_arrow_of_atonement", "Arrow of Atonement"))],
    289: [("str", T_GOLD,
          "// P2: Defender rank gate coded below (attained-or-higher leg ->85 gated rank>=8; yet-to-attain ->104 kept open; gold-word FP: dice designs, no pouch txn)\n"),
          _gate(85, DEF)],
    297: [("str", T_ITEM,
          "// P2: Laumspur administer coded below (retrieve+administer+erase sentences; 1 dose consumed guarded, loud; no player restore)\n"
          + _administer(297, "b28_laumspur_potions", "Laumspur"))],
    # ---- uncoded pre-combat deterministic losses (no TODO anchor) ----
    17: [_hdr(17, "pre-combat loss coded below (lose-3 sentence before combat call; loud + death routing)"),
         ("str", "-> combat(", "// P2: pre-combat -3 END coded below\n" + _loss(3) + "-> combat(")],
    18: [_hdr(18, "pre-combat loss coded below (lose-4 sentence before combat call; loud + death routing)"),
         ("str", "-> combat(", "// P2: pre-combat -4 END coded below\n" + _loss(4) + "-> combat(")],
    243: [_hdr(243, "pre-combat loss coded below (lose-2 sentence before combat call; loud + death routing)"),
         ("str", "-> combat(", "// P2: pre-combat -2 END coded below\n" + _loss(2) + "-> combat(")],
    262: [_hdr(262, "pre-combat loss coded below (lose-3 sentence before combat call; loud + death routing)"),
         ("str", "-> combat(", "// P2: pre-combat -3 END coded below\n" + _loss(3) + "-> combat(")],
    # ---- Deliverance-reduced losses (draft full amount corrected) ----
    138: [("str", T_LINK,
          "// P2: Deliverance-reduced loss coded below (lose-3 sentence + reduce-to-1 parenthetical; draft unconditional -3 corrected to conditional amount, loud actual)\n"),
          ("str", "~ lw_end = lw_end - 3\n",
           _loss_deliv(138, 3, 1))],
    185: [("str", T_LINK,
          "// P2: Deliverance-reduced loss coded below (lose-4 sentence + reduce-by-half parenthetical = 2; draft unconditional -4 corrected to conditional amount, loud actual)\n"),
          ("str", "~ lw_end = lw_end - 4\n",
           _loss_deliv(185, 4, 2))],
    213: [("str", T_LINK,
          "// P2: Deliverance-reduced loss coded below (lose-3 sentence + reduce-by-1 parenthetical = 2; draft unconditional -3 corrected to conditional amount, loud actual)\n"),
          ("str", "~ lw_end = lw_end - 3\n",
           _loss_deliv(213, 3, 2))],
    # ---- Kai Weapon restore (no TODO anchor) ----
    12: [_hdr(12, "Kai Weapon restore coded below (retrieve-from-robber sentence; stash name restored guarded, loud)"),
         ("str", "-> sect240\n",
          "// P2: Kai Weapon restore coded below (sect139 stash)\n"
          + "~ temp was12 = b28_kai_weapon\n"
          + "{ was12 == \"\" and b28_kai_weapon_lost != \"\":\n"
          + "    ~ b28_kai_weapon = b28_kai_weapon_lost\n"
          + "    ~ b28_kai_weapon_lost = \"\"\n"
          + "    {\"\"}**Restored {b28_kai_weapon} (Kai Weapon).**\n"
          + "}\n"
          + "{ was12 != \"\":\n"
          + "    {\"\"}**Kai Weapon already recorded.**\n"
          + "}\n"
          + "{ was12 == \"\" and b28_kai_weapon_lost == \"\":\n"
          + "    {\"\"}**No Kai Weapon to restore.**\n"
          + "}\n"
          + "-> sect240\n")],
    128: [_hdr(128, "Kai Weapon restore coded below (retrieve-from-robber sentence; stash name restored guarded, loud)"),
          ("str", "-> sect240\n",
           "// P2: Kai Weapon restore coded below (sect139 stash)\n"
           + "~ temp was128 = b28_kai_weapon\n"
           + "{ was128 == \"\" and b28_kai_weapon_lost != \"\":\n"
           + "    ~ b28_kai_weapon = b28_kai_weapon_lost\n"
           + "    ~ b28_kai_weapon_lost = \"\"\n"
           + "    {\"\"}**Restored {b28_kai_weapon} (Kai Weapon).**\n"
           + "}\n"
           + "{ was128 != \"\":\n"
           + "    {\"\"}**Kai Weapon already recorded.**\n"
           + "}\n"
           + "{ was128 == \"\" and b28_kai_weapon_lost == \"\":\n"
           + "    {\"\"}**No Kai Weapon to restore.**\n"
           + "}\n"
           + "-> sect240\n")],
}

# ---- forced meals x6 (GH-exempt, starve 3) ----
for _sid in EXPECTED_MEALS:
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = [("str", T_MEAL + T_LINK,
                      "// P2: forced meal coded below (GH-exempt eat-or-lose-3 sentence); 1-link consumed here\n"
                      + _meal_code(_sid))]

# ---- discipline/item gate sects carrying a mech-item TODO ----
PATCHES[92] = [("str", T_ITEM,
                "// P2: discipline gates coded below (Kai-alchemy leg ->22 gated / Magi-magic leg ->215 gated; neither ->170 kept open; mech-item keyword is enemy-bow narrative, no item txn)\n"),
               _gate(22, KAICH), _gate(215, MAGI)]
PATCHES[95] = [("str", T_ITEM,
                "// P2: compound gate coded below (Kai-alchemy+Sun-Knight-or-higher leg ->165 gated rank>=10; do-not/yet-to-attain ->275 kept open)\n"),
               _gate(165, KAICH + " and " + SUNK)]

# ---- hand-RNT boring x12 (silent) ----
_RNT_HAND = {
    30: _rnt_code(30, [(GNEX, 3)], [(4, 180), (None, 98)], "GNex+3"),
    61: _rnt_code(61, [(ENDGE25, 2), (ENDLE15, -2)],
                  [(3, 271), (8, 131), (None, 291)], "END>=25+2 END<=15-2"),
    73: _rnt_code(73, [(GWMBOW, 5)], [(6, 17), (None, 26)], "GWM-Bow+5"),
    91: _rnt_code(91, [(GH, 3)], [(4, 48), (None, 258)], "GH+3"),
    146: _rnt_code(146, [(KSURGE, 1)], [(4, 68), (None, 181)], "KaiSurge+1"),
    164: _rnt_code(164, [(ENDGE25, 2), (ENDLE15, -2)],
                    [(3, 271), (8, 131), (None, 291)], "END>=25+2 END<=15-2"),
    170: _rnt_code(170, [(GH, 2), (ASSIM, 1)], [(6, 55), (None, 285)], "GH+2 Assim+1"),
    181: _rnt_code(181, [(GH, 2), (ASSIM, 1)],
                    [(4, 75), (7, 169), (None, 35)], "GH+2 Assim+1"),
    238: _rnt_code(238, [(GH, 2)], [(3, 93), (None, 162)], "GH+2"),
    250: _rnt_code(250, [(GH, 1), (ENDLE15, -1)],
                    [(2, 177), (5, 158), (7, 70), (None, 232)], "GH+1 END<=15-1"),
}
for _sid, _code in _RNT_HAND.items():
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = [_hand_rnt(_code)]

# sect65/277: mech-item TODO precedes hand-rnt TODO (FP + silent bands)
PATCHES[65] = [("regex",
                r"// TODO\(mech-item\)\n// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
                _fp("bow-shot narrative (Arrow of Atonement firing spend is P4-owned; no P2 item txn)")
                + _rnt_code(65, [(GWMBOW, 5)],
                            [(4, 79), (8, 238), (None, 273)], "GWM-Bow+5"))]
PATCHES[277] = [("regex",
                 r"// TODO\(mech-item\)\n// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
                 _fp("enemy bow narrative (no player item txn)")
                 + _rnt_code(277, [(GH, 2), (ASSIM, 1)],
                             [(5, 201), (None, 29)], "GH+2 Assim+1"))]

# ---- loud-interesting hand RNT x4 (pick prose + pick print kept) ----
def _loud_loss_code(sid, body, note):
    return ("// P2: %s\n" % note
            + "~ temp roll%d = roll_rnt()\n" % sid
            + "{\"\"}**You pick {roll%d}.**\n" % sid
            + body)


PATCHES[218] = [("str", "// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n",
                 _loud_loss_code(218,
                     "~ temp loss218 = 4\n"
                     + "{ roll218 == 1 or roll218 == 3 or roll218 == 5 or roll218 == 7 or roll218 == 9:\n"
                     + "    ~ loss218 = 2\n"
                     + "}\n"
                     + "~ lw_end = lw_end - loss218\n"
                     + "~ check_death()\n"
                     + "{lw_dead:\n"
                     + "    -> game_over\n"
                     + "}\n"
                     + "{lw_dead == 0:\n"
                     + "    {\"\"}**Lost {loss218} ENDURANCE. (END: {lw_end})**\n"
                     + "}\n",
                     "RNT parity loss coded below (loud pick retained; odd lose2 / even lose4 sentences)"))]
PATCHES[221] = [("str", "// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n",
                 _loud_loss_code(221,
                     "~ temp loss221 = roll221\n"
                     + "{ loss221 == 0:\n"
                     + "    ~ loss221 = 10\n"
                     + "}\n"
                     + "~ lw_end = lw_end - loss221\n"
                     + "~ check_death()\n"
                     + "{lw_dead:\n"
                     + "    -> game_over\n"
                     + "}\n"
                     + "{lw_dead == 0:\n"
                     + "    {\"\"}**Lost {loss221} ENDURANCE. (END: {lw_end})**\n"
                     + "}\n",
                     "RNT picked-number loss coded below (loud pick retained; lose picked number, 0 counts as 10)"))]
PATCHES[275] = [("str", "// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n",
                 _loud_loss_code(275,
                     "~ temp loss275 = roll275\n"
                     + "{ loss275 == 0:\n"
                     + "    ~ loss275 = 10\n"
                     + "}\n"
                     + "{ %s:\n" % DELIV.replace("== 1", "== 0")
                     + "    ~ loss275 = loss275 + 2\n"
                     + "}\n"
                     + "~ lw_end = lw_end - loss275\n"
                     + "~ check_death()\n"
                     + "{lw_dead:\n"
                     + "    -> game_over\n"
                     + "}\n"
                     + "{lw_dead == 0:\n"
                     + "    {\"\"}**Lost {loss275} ENDURANCE. (END: {lw_end})**\n"
                     + "}\n",
                     "RNT picked-number loss coded below (loud pick retained; 0 counts as 10, +2 if Deliverance not possessed = loss)"))]
PATCHES[234] = [("str", T_HAND,
                 "// P2: RNT Ren win coded below (loud pick retained; picked x10 Ren won = picked Gold Crowns at 10:1 ruling B, cap-actual loud print; plain return/explore choices kept below)\n"
                 + "~ temp roll234 = roll_rnt()\n"
                 + "{\"\"}**You pick {roll234}.**\n"
                 + "~ temp win234 = roll234\n"
                 + "{ win234 == 0:\n"
                 + "    ~ win234 = 10\n"
                 + "}\n"
                 + "~ temp ren234 = win234 * 10\n"
                 + "~ temp gc234 = b28_gain_gold(win234)\n"
                 + "{\"\"}**Won {ren234} Ren ({gc234} Gold Crowns gained). Pouch: {gold}/50 Gold Crowns.**\n")]

# ---- draft-roll bare verified (14; sect227 entry above) ----
for _sid in (10, 11, 20, 35, 49, 86, 118, 133, 149, 151, 216, 222, 252, 268):
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = [_bare_verified(_sid)]

# ---- discipline/rank/item wish gates (simple + compound) ----
_GATE_SIMPLE = {
    41: [(246, GP)],
    58: [(289, ASTRO)],
    67: [(220, KAICH)],
    78: [(32, HERB)],
    96: [(246, GP)],
    119: [(246, GP)],
    203: [(246, GP)],
    228: [(193, KAICH)],
    244: [(220, KAICH)],
    255: [(272, GP)],
    259: [(248, ASTRO)],
}
for _sid, _pairs in _GATE_SIMPLE.items():
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = _gate_patch(_sid, _pairs, "discipline gates")

_GATE_MIXED = {
    44: ([(156, KAICH), (142, MAGI)],
         "discipline gates (Bow leg ->73 kept open for P4)"),
    103: ([(63, ELEM), (179, KAICH)],
          "discipline gates (Magi+Bow+Arrow+Guardian leg ->77 kept open for P4)"),
    272: ([(115, KAICH), (72, MAGI)],
          "discipline gates (Bow leg ->174 kept open for P4)"),
    288: ([(156, KAICH), (142, MAGI)],
          "discipline gates (Bow leg ->73 kept open for P4)"),
}
for _sid, (_pairs, _note) in _GATE_MIXED.items():
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = _gate_patch(_sid, _pairs, _note)

PATCHES.update({
    16: _gate_patch(16, [(144, GWM + " and " + SEN)],
                    "compound discipline+rank gate"),
    25: _gate_patch(25, [(80, KAICH), (231, KSURGE)], "discipline gates"),
    36: _gate_patch(36, [(233, KAICH + " and " + SUNK),
                        (185, KAICH + " and b28_rank_level <= 9")],
                    "compound discipline+rank gates (rank partition >=10 / <=9)"),
    38: _gate_patch(38, [(254, KSURGE + " and " + GUA),
                        (136, ASSIM + " and " + GUA)],
                    "compound discipline+rank gates"),
    109: _gate_patch(109, [(141, KAICH), (132, MAGI), (219, KSURGE)],
                     "discipline gates"),
    127: _gate_patch(127, [(152, KAICH), (230, KSURGE)], "discipline gates"),
    147: _gate_patch(147, [(33, KAICH), (212, MAGI), (188, KSURGE),
                          (242, ELEM + " and " + SUP)],
                     "discipline + compound discipline+rank gates"),
    155: _gate_patch(155, [(42, TELE + " and " + SUNL)],
                     "compound discipline+rank gate"),
    168: _gate_patch(168, [(56, KAICH + " and " + SUNT), (221, GNEX),
                          (102, "b28_has_sabito_root == 1")],
                     "compound discipline+rank gate + discipline gate + item gate"),
    178: _gate_patch(178, [(15, DELIV + " and " + DEF)],
                     "compound discipline+rank gate"),
    198: _gate_patch(198, [(80, KAICH), (231, KSURGE)], "discipline gates"),
    208: _gate_patch(208, [(46, HERB), (269, GNEX), (191, DELIV)],
                     "discipline gates"),
    209: _gate_patch(209, [(254, KSURGE + " and " + GUA),
                          (136, ASSIM + " and " + GUA)],
                     "compound discipline+rank gates"),
    211: _gate_patch(211, [(31, ELEM), (299, KAICH), (175, MAGI)],
                     "discipline gates"),
    229: _gate_patch(229, [(159, ASTRO + " and " + SUNT), (245, KAICH)],
                     "compound discipline+rank gate + discipline gate"),
    233: _gate_patch(233, [(213, "b28_has_kirusami == 1")],
                     "item gate (Kai Weapon choice leg ->138 kept open: wish-choice print, no possess condition)"),
    248: _gate_patch(248, [(62, SUNK),
                          (126, DEF + " and b28_has_xi_die == 1")],
                     "rank gate + compound rank+item gate"),
    249: _gate_patch(249, [(214, KAICH), (52, MAGI)], "discipline gates"),
    253: _gate_patch(253, [(203, KAICH), (41, MAGI)], "discipline gates"),
    261: _gate_patch(261, [(186, MAGI + " and " + SUNL)],
                     "compound discipline+rank gate"),
    276: _gate_patch(276, [(214, KAICH), (52, MAGI)], "discipline gates"),
    287: _gate_patch(287, [(254, KSURGE + " and " + GUA),
                          (136, ASSIM + " and " + GUA)],
                     "compound discipline+rank gates"),
    296: _gate_patch(296, [(152, KAICH), (230, KSURGE)], "discipline gates"),
})

# ---- 1-link FP families ----
_LINK_FP_LOSS = {21: 5, 28: 3, 29: 1, 48: 4, 57: 3, 70: 1, 75: 4, 131: 4,
                 142: 2, 156: 4, 158: 1, 165: 2, 169: 2, 177: 2, 201: 4,
                 206: 1, 210: 1, 241: 2, 285: 1, 291: 2, 294: 1}
for _sid, _n in _LINK_FP_LOSS.items():
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = [("str", T_LINK, "// P2: FP (draft -%d END already coded and kept)\n" % _n)]

for _sid in (26, 40, 51, 52, 56, 69, 74, 85, 104, 122, 130, 150, 161, 182,
             186, 187, 193, 197, 214, 232, 239, 240, 264, 266, 278, 279, 280, 298):
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = [("str", T_LINK, _fp("unconditional narrative link in source (no printed possession/transaction condition); single forward exit kept"))]

# readability splits: filled from post-coding wrapped census (see main).
SPLIT_TARGETS = {}


def split_pass(errors):
    """Split long sects into pages (cut block per sid, B27 P2 pattern)."""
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
        for sid, cuts in SPLIT_TARGETS.items():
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
            prose_idxs = [i for i in range(heal_idx + 1, len(lines))
                          if not is_code(lines[i].strip())]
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


_FRAG_CHECKS = (
    (124, "shop124)"), (124, "b28_pay_gold(1)"),
    (192, "trade192)"), (192, "b28_pay_gold(10)"), (192, "b28_lose_one_special()"),
    (87, "take87)"), (87, "b28_laumspur_potions + 2"),
    (237, "take237)"), (237, "b28_has_kirusami = 1"), (237, "b28_has_angsei = 1"),
    (227, "take227)"),
    (139, "b28_kai_weapon_lost = was139"),
    (12, "Restored {b28_kai_weapon}"),
    (120, "b28_klorva_doses - 1"),
    (297, "b28_laumspur_potions - 1"),
    (102, "b28_has_sabito_root = 0"),
    (8, "gold = gold / 2"),
    (17, "lw_end = lw_end - 3"), (18, "lw_end = lw_end - 4"),
    (243, "lw_end = lw_end - 2"), (262, "lw_end = lw_end - 3"),
    (138, "dmg138 = 1"), (185, "dmg185 = 2"), (213, "dmg213 = 2"),
    (30, "roll30 + 3"), (61, "roll61 - 2"), (65, "roll65 + 5"),
    (218, "loss218 = 2"), (221, "loss221 = 10"), (275, "loss275 + 2"),
    (234, "b28_gain_gold(win234)"),
    (7, "b28_require_meal()"), (295, "b28_require_meal()"),
    (196, "b28_laumspur_potions > 0"), (196, "b28_klorva_doses > 0"),
    (36, "b28_rank_level <= 9"),
    (248, "b28_has_xi_die == 1"),
    (233, "b28_has_kirusami == 1"),
    (168, "b28_has_sabito_root == 1"),
    (34, "b28_has_xi_die = 1"),
    (265, "b28_has_tome_of_tzu = 1"),
    (267, "b28_has_arrow_of_atonement = 1"),
)


def _source_dir(errors):
    import json
    import os
    try:
        cfg = json.loads(read_text(str(BOOK28 / "book.json")))
        materials = Path(os.environ.get("LONEWOLF_MATERIALS")
                         or BOOK28.parent / "Materials")
        src = materials / cfg["materials_dir"] / cfg["source_subdir"]
    except Exception as exc:
        errors.append(f"source resolve failed: {exc}")
        return None
    if not src.is_dir():
        errors.append(f"source dir missing: {src}")
        return None
    return src


def _plain_maintext(src, sid):
    txt = read_text(str(src / f"sect{sid}.htm"))
    m = re.search(r'<div class="maintext[^"]*"[^>]*>', txt, re.I)
    s = txt[m.end():] if m else txt
    for pat in (r'<p id="page-navigation"', r'<section id="footnotes"',
                r"<footer>"):
        mm = re.search(pat, s, re.I)
        if mm:
            s = s[:mm.start()]
    s = re.sub(r'<p class="combat"[^>]*>.*?</p>', " ", s, flags=re.S | re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def _check_source(errors):
    """Fail-loud B28 source census for P2-owned figures (tokens/digits)."""
    src = _source_dir(errors)
    if src is None:
        return
    plain = {sid: _plain_maintext(src, sid).lower() for sid in range(1, 301)}
    # RNT31 set == pick-a-number census.
    rnt = sorted(s for s, p in plain.items()
                 if "pick a number" in p or "random number" in p)
    if rnt != EXPECTED_RNT31:
        errors.append(f"source RNT31 mismatch: got {rnt} want {EXPECTED_RNT31}")
    # RNT mod patterns per sect.
    for sid, pats in EXPECTED_MOD_PATTERNS.items():
        for pat in pats:
            if not re.search(pat, plain[sid]):
                errors.append(f"sect{sid} source RNT mod pattern missing: {pat}")
    # Forced meals: starve digit 3 + GH sentence token per sect.
    for sid in EXPECTED_MEALS:
        if not re.search(r"lose 3 endurance", plain[sid]) \
                or "grand huntmastery" not in plain[sid]:
            errors.append(f"sect{sid} source meal census mismatch")
    # Uncoded pre-combat losses.
    for sid, n in EXPECTED_UNCODED_LOSS.items():
        if not re.search(r"lose %d endurance" % n, plain[sid]):
            errors.append(f"sect{sid} source loss digit {n} missing")
    # Deliverance variants: base loss digit + reduced digit present.
    deliv_src_digit = {138: 1, 185: 2, 213: 1}
    for sid, (full_n, deliv_n) in EXPECTED_DELIV_LOSS.items():
        p = plain[sid]
        m = re.search(r"deliverance.*?(\d+) endurance", p)
        if not re.search(r"lose %d endurance" % full_n, p) \
                or not m or int(m.group(1)) != deliv_src_digit[sid]:
            errors.append(f"sect{sid} source Deliverance variant mismatch (want {full_n}->{deliv_n})")
    # Economy figures.
    if re.findall(r"(\d+) gold crown", plain[124]) != ["1", "1", "1"]:
        errors.append("sect124 source GC prices mismatch (want [1,1,1])")
    if re.findall(r"(\d+) gold crowns", plain[192]) != ["4", "10"]:
        errors.append("sect192 source GC prices mismatch (want [4,10])")
    if "half" not in plain[8] or "coins" not in plain[8]:
        errors.append("sect8 source half-coins census mismatch")
    # Gate-token census: each patched gate sect source carries its
    # discipline/item/rank tokens (full table asserted via ops below).
    gate_tokens = {
        16: ["grand weaponmastery", "sentinel"],
        36: ["kai-alchemy", "sun knight", "guardian"],
        95: ["kai-alchemy", "sun knight"],
        147: ["elementalism", "superior"],
        155: ["telegnosis", "sun lord"],
        168: ["kai-alchemy", "sun thane", "sabito"],
        229: ["astrology", "sun thane"],
        248: ["sun knight", "defender", "xi-die"],
        261: ["magi-magic", "sun lord"],
        289: ["defender"],
        233: ["kirusami"],
        196: ["laumspur", "klorva"],
    }
    for sid, toks in gate_tokens.items():
        for tok in toks:
            if tok not in plain[sid]:
                errors.append(f"sect{sid} source gate token missing: {tok}")
    print(f"p2: source census RNT={len(rnt)} meals={len(EXPECTED_MEALS)} "
          f"uncoded-loss={len(EXPECTED_UNCODED_LOSS)} deliv={len(EXPECTED_DELIV_LOSS)}")


def _load_knots():
    knots = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            knots[sid] = text[s:e]
    return knots


def _check_draft(errors):
    """Dual-stage draft asserts (fresh shapes full; coded stage tolerant)."""
    knots = _load_knots()
    if any("TODO(hand-rnt)" in k for k in knots.values()):
        # Fresh-draft shapes.
        for sid in EXPECTED_TEMP:
            if "// TODO(temp-mods)" not in knots.get(sid, ""):
                errors.append(f"sect{sid} fresh temp-mods TODO missing")
        for sid in EXPECTED_MEALS:
            if "// TODO(mech-meal)" not in knots.get(sid, ""):
                errors.append(f"sect{sid} fresh mech-meal TODO missing")
        hand = sorted(s for s, k in knots.items() if "// TODO(hand-rnt)" in k)
        want_hand = sorted(EXPECTED_HAND_BORING + EXPECTED_HAND_LOUD)
        if hand != want_hand:
            errors.append(f"fresh hand-rnt mismatch: got {hand} want {want_hand}")
        for sid, bands in EXPECTED_DRAFT_BANDS.items():
            k = knots.get(sid, "")
            got, pending = [], "unset"
            for ln in k.splitlines():
                s = ln.strip()
                m = re.search(r"roll <= (\d+):", s)
                if m:
                    pending = int(m.group(1))
                elif s.startswith("- else:"):
                    pending = None
                m = re.search(r"-> sect(\d+)$", s)
                if m and pending != "unset":
                    got.append((pending, int(m.group(1))))
                    pending = "unset"
            if got != bands:
                errors.append(f"sect{sid} draft bands mismatch: got {got} want {bands}")
        print(f"p2: fresh-draft census hand={len(want_hand)} draft-bands={len(EXPECTED_DRAFT_BANDS)}")
    else:
        # Post-coding stage: only temp-mods TODOs may remain.
        counts = todo_counts(FULL, CHUNKS)
        bad = {k: v for k, v in counts.items() if k != "temp-mods"}
        if bad:
            errors.append(f"coded-stage TODO residue (want temp-mods only): {bad}")
        print(f"p2: coded-stage census TODO={dict(sorted(counts.items()))}")
    # Never patch a temp-mods sect.
    for sid in EXPECTED_TEMP:
        if sid in PATCHES:
            errors.append(f"sect{sid} temp-mods sect must not be patched at P2")


# R1 label sweep (B27 R1/R2 rename-pass form, B28 census): gated
# "[Use it.]" legs x40 -> named after their gate condition (numeric
# "(n)" suffixes dropped once named); bare "[Do not.]" x7 ->
# sibling-derived complements; "[Do not possess ...]" x7 ->
# "Do not use <stem>." (possess-but-decline also lands on these
# legs, so a flat non-possession claim would be false when the
# gate is held); "Choose/Decide not to use it/them/any..." x12 ->
# sibling-named complements. Ungated bow wish legs ([Use it.] at
# FIRE_SOURCE sects44/160/272/288) are NOT touched here (no cond):
# P4 gates them to [Fire your Bow.] / the sect103 compound leg.
R1_USE_MAP = (("b28_has_gm(KaiAlchemy) == 1", "Kai-alchemy"),
              ("b28_has_gm(MagiMagic) == 1", "Magi-magic"),
              ("b28_has_gm(KaiSurge) == 1", "Kai-surge"),
              ("b28_has_gm(Elementalism) == 1", "Elementalism"),
              ("b28_has_gm(GrandNexus) == 1", "Grand Nexus"),
              ("b28_has_gm(Herbmastery) == 1", "Herbmastery"),
              ("b28_has_gm(Deliverance) == 1", "Deliverance"),
              ("b28_has_kirusami == 1", "Kirusami"))
R1_USE_RE = re.compile(r"^\+\s*\{([^}]*)\}\s*\[(?:Use it(?: \(\d+\))?)\.\]")
R1_POSSESS_RE = re.compile(r"^\+\s*\[Do not possess ([^\]]+)\.\]")
R1_CHOOSE_RE = re.compile(r"^\+\s*\[(Choose|Decide) not to use (?:it|them|any of them|any)\.\]")
R1_EXPLICIT_LABELS = {
    (160, "Do not."): "Do not fire your Bow.",
    (36, "Choose not to use it."): "Choose not to use Kai-alchemy.",
    (248, "Do not possess this Special Item."):
        "Do not meet either of the above requirements.",
}
R1_EXPECTED = {"use": 40, "bare": 7, "possess": 7, "choose": 12}


def _r1_stem(label):
    s = label.rstrip(".")
    for _pre in ("The Discipline of ", "Use ", "Fire "):
        if s.startswith(_pre):
            s = s[len(_pre):]
            break
    if re.fullmatch(r"it( \(\d+\))?", s):
        return "your Bow"
    if s.startswith(("A ", "An ", "The ")):
        _art, _rest = s.split(" ", 1)
        s = _art.lower() + " " + _rest
    return s


def _r1_join(stems):
    _u = []
    for _s in stems:
        if _s not in _u:
            _u.append(_s)
    if len(_u) == 1:
        return _u[0]
    if len(_u) == 2:
        return "%s or %s" % (_u[0], _u[1])
    return ", ".join(_u[:-1]) + " or " + _u[-1]


def _r1_rename_pass(errors):
    """Rename draft choice labels per R1 sweep classes (idempotent)."""
    patched = []
    counts = {"use": 0, "bare": 0, "possess": 0, "choose": 0}
    for fname in CHUNKS:
        pth = FULL / fname
        text = read_text(pth)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, knot in knots.items():
            lines = knot.splitlines(keepends=True)
            changed = False
            block = []
            for i, ln in enumerate(lines):
                if not ln.startswith("+ "):
                    if ln.strip() == "" or (not ln[0].isspace()
                                            and not ln.startswith("//")):
                        block = []
                    continue
                gm = re.search(r"\[([^\]]*)\]", ln)
                lab = gm.group(1) if gm else None
                simple = (lab is not None and re.search(
                    r"-> sect\d+\s*$", ln.strip()) is not None)
                if lab is not None and (sid, lab) in R1_EXPLICIT_LABELS:
                    newlab = R1_EXPLICIT_LABELS[(sid, lab)]
                    # R2 paired-side validation (B27 R3 class): bracket
                    # and bold sides must each occur exactly once.
                    if ln.count("[%s]" % lab) != 1 or ln.count("**%s**" % lab) != 1:
                        errors.append(f"sect{sid} R1 rename: explicit label sides !=1x1: {lab!r}")
                        continue
                    if len(newlab) > 85:
                        errors.append(f"sect{sid} R1 rename: label too long: {newlab!r}")
                        continue
                    lines[i] = ln.replace("[%s]" % lab, "[%s]" % newlab).replace(
                        "**%s**" % lab, "**%s**" % newlab)
                    changed = True
                    counts["bare" if lab == "Do not." else
                           "choose" if lab.startswith(("Choose", "Decide"))
                           else "possess"] += 1
                    continue
                mu = R1_USE_RE.match(ln)
                if mu:
                    cond = mu.group(1)
                    name = None
                    for frag, nm in R1_USE_MAP:
                        if frag in cond:
                            name = nm
                            break
                    if name is None:
                        errors.append(f"sect{sid} R1 rename: unmapped Use-it cond {cond!r}")
                        continue
                    newlab = "Use %s." % name
                    # R2 paired-side validation: bracket + bold each x1.
                    if len(re.findall(r"\[Use it(?: \(\d+\))?\.\]", ln)) != 1 \
                            or len(re.findall(r"\*\*Use it(?: \(\d+\))?\.\*\*", ln)) != 1:
                        errors.append(f"sect{sid} R1 rename: Use-it label sides !=1x1")
                        continue
                    lines[i] = re.sub(r"\[Use it(?: \(\d+\))?\.\]",
                                      "[%s]" % newlab, ln)
                    lines[i] = re.sub(r"\*\*Use it(?: \(\d+\))?\.\*\*",
                                      "**%s**" % newlab, lines[i])
                    changed = True
                    counts["use"] += 1
                    if simple:
                        block.append(newlab)
                    continue
                pm = R1_POSSESS_RE.match(ln)
                if pm:
                    obj = pm.group(1)
                    if not block:
                        errors.append(f"sect{sid} R1 rename: possess complement {obj!r} without sibling block")
                        continue
                    newlab = "Do not use %s." % _r1_join([_r1_stem(b) for b in block])
                    if len(newlab) > 85:
                        errors.append(f"sect{sid} R1 rename: possess label too long ({len(newlab)}): {newlab!r}")
                        continue
                    # R2 paired-side validation: bare label text x2
                    # (bracket side + bold side, no ** wrapper needed).
                    if ln.count("Do not possess %s." % obj) != 2:
                        errors.append(f"sect{sid} R1 rename: possess label sides !=2: {obj!r}")
                        continue
                    lines[i] = ln.replace("Do not possess %s." % obj, newlab)
                    changed = True
                    counts["possess"] += 1
                    continue
                cm = R1_CHOOSE_RE.match(ln)
                if cm:
                    if not block:
                        errors.append(f"sect{sid} R1 rename: choose complement {lab!r} without sibling block")
                        continue
                    newlab = "%s not to use %s." % (cm.group(1), _r1_join([_r1_stem(b) for b in block]))
                    if len(newlab) > 85:
                        errors.append(f"sect{sid} R1 rename: derived label too long: {newlab!r}")
                        continue
                    # R2 paired-side validation: bracket + bold each x1.
                    if ln.count("[%s]" % lab) != 1 or ln.count("**%s**" % lab) != 1:
                        errors.append(f"sect{sid} R1 rename: choose label sides !=1x1: {lab!r}")
                        continue
                    lines[i] = ln.replace("[%s]" % lab, "[%s]" % newlab).replace(
                        "**%s**" % lab, "**%s**" % newlab)
                    changed = True
                    counts["choose"] += 1
                    continue
                if lab == "Do not.":
                    if not block:
                        errors.append(f"sect{sid} R1 rename: bare Do-not without sibling block")
                        continue
                    if len(block) == 1 and block[0].split(" ", 1)[0] in ("Attempt", "Search", "Accept", "Try"):
                        _stem = block[0].rstrip(".")
                        newlab = "Do not " + _stem[0].lower() + _stem[1:] + "."
                    else:
                        newlab = "Choose not to use %s." % _r1_join([_r1_stem(b) for b in block])
                    if len(newlab) > 85:
                        errors.append(f"sect{sid} R1 rename: derived label too long: {newlab!r}")
                        continue
                    # R2 paired-side validation: bracket + bold each x1.
                    if ln.count("[%s]" % lab) != 1 or ln.count("**%s**" % lab) != 1:
                        errors.append(f"sect{sid} R1 rename: bare label sides !=1x1: {lab!r}")
                        continue
                    lines[i] = ln.replace("[%s]" % lab, "[%s]" % newlab).replace(
                        "**%s**" % lab, "**%s**" % newlab)
                    changed = True
                    counts["bare"] += 1
                    continue
                if simple:
                    block.append(lab)
                else:
                    block = []
            if changed:
                knots[sid] = "".join(lines)
                patched.append(sid)
                dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(pth, "".join(out))
    for _cls, _want in sorted(R1_EXPECTED.items()):
        if counts[_cls] not in (0, _want):
            errors.append(f"R1 rename {_cls} count {counts[_cls]} (want 0 rerun or {_want} fresh)")
    print(f"p2-r1rename: counts={counts} patched={sorted(patched)}")
    return patched


# R2 label round 2 (supersedes the R1 ruled-kept Yet/Have x16): the
# remaining elliptical sibling-complement labels fail the standalone
# test (label alone on e-ink, no sibling context). Each is renamed
# to name its sibling discipline/rank/object explicitly (explicit
# per-sect map; same old label maps differently per sect where the
# gated sibling differs). Census occ x16 / sects x16; sect248's old
# form is the R1 explicit output, so this pass runs after the R1
# pass. Paired-side validation (bracket + bold each x1) per R2.
R2_LABELS = {
    (16, "Yet to attain this level of Kai Mastery."):
        "Do not use Grand Weaponmastery, or have not reached Kai Grand Sentinel.",
    (95, "Yet to attain this level of Kai Mastery."):
        "Do not use Kai-alchemy, or have not attained the rank of Sun Knight.",
    (155, "Yet to attain this level of Kai Mastery."):
        "Do not use Telegnosis, or have not attained the rank of Sun Lord.",
    (178, "Yet to attain this level of Kai Mastery."):
        "Do not use Deliverance, or have not attained the rank of Kai Grand Defender.",
    (261, "Yet to attain this level of Kai Mastery."):
        "Do not use Magi-magic, or have not attained the rank of Sun Lord.",
    (289, "Yet to attain this level of Kai Mastery."):
        "Have not attained the rank of Kai Grand Defender.",
    (103, "Yet to attain the required level of Kai Mastery, or if you choose not to use any."):
        "Use none of Elementalism, Kai-alchemy or Magi-magic.",
    (147, "Yet to attain the required level of Kai Mastery, or if you choose not to use any."):
        "Use none of Kai-alchemy, Magi-magic, Kai-surge or Elementalism.",
    (38, "Have not attained the required rank, or if you should choose not to use them."):
        "Use neither Kai-surge nor Assimilance.",
    (209, "Have not attained the required rank, or if you should choose not to use them."):
        "Use neither Kai-surge nor Assimilance.",
    (287, "Have not attained the required rank, or if you should choose not to use them."):
        "Use neither Kai-surge nor Assimilance.",
    (229, "Have yet to attain the required rank, or if you choose not to use either of them."):
        "Use neither Astrology at Sun Thane rank nor Kai-alchemy.",
    (168, "Nor the Backpack Item, or have yet to attain the required level of Kai Mastery."):
        "Use none of Kai-alchemy at Sun Thane, Grand Nexus or Sabito Root.",
    (196, "Neither of these potions."):
        "Take neither Laumspur nor the Potion of Klorva.",
    (248, "Do not meet either of the above requirements."):
        "Meet neither the Sun Knight nor the Kai Grand Defender with Xi-die requirement.",
    (76, "I.e. if you reduce the trapdoor's ENDURANCE points to zero."):
        "If you reduce the trapdoor's ENDURANCE points to zero.",
}


def _r2_rename_pass(errors):
    """Rename elliptical complement labels per R2 sweep (idempotent)."""
    patched = []
    count = 0
    for fname in CHUNKS:
        pth = FULL / fname
        text = read_text(pth)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, knot in knots.items():
            lines = knot.splitlines(keepends=True)
            changed = False
            for i, ln in enumerate(lines):
                if not ln.startswith("+ "):
                    continue
                gm = re.search(r"\[([^\]]*)\]", ln)
                lab = gm.group(1) if gm else None
                if lab is None or (sid, lab) not in R2_LABELS:
                    continue
                newlab = R2_LABELS[(sid, lab)]
                if ln.count("[%s]" % lab) != 1 or ln.count("**%s**" % lab) != 1:
                    errors.append(f"sect{sid} R2 rename: label sides !=1x1: {lab!r}")
                    continue
                if len(newlab) > 85:
                    errors.append(f"sect{sid} R2 rename: label too long ({len(newlab)}): {newlab!r}")
                    continue
                lines[i] = ln.replace("[%s]" % lab, "[%s]" % newlab).replace(
                    "**%s**" % lab, "**%s**" % newlab)
                changed = True
                count += 1
            if changed:
                knots[sid] = "".join(lines)
                patched.append(sid)
                dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(pth, "".join(out))
    if count not in (0, len(R2_LABELS)):
        errors.append(f"R2 rename count {count} (want 0 rerun or {len(R2_LABELS)} fresh)")
    print(f"p2-r2rename: counts={count} patched={sorted(patched)}")
    return patched


R4_LABELS = {
    (274, "Hide from them."): "Hide from the tomb robbers.",
    (274, "Confront them."): "Confront the tomb robbers.",
}


def _r4_rename_pass(errors):
    """Rename pronoun-object labels per R4 sweep (idempotent)."""
    patched = []
    count = 0
    for fname in CHUNKS:
        pth = FULL / fname
        text = read_text(pth)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, knot in knots.items():
            lines = knot.splitlines(keepends=True)
            changed = False
            for i, ln in enumerate(lines):
                if not ln.startswith("+ "):
                    continue
                gm = re.search(r"\[([^\]]*)\]", ln)
                lab = gm.group(1) if gm else None
                if lab is None or (sid, lab) not in R4_LABELS:
                    continue
                newlab = R4_LABELS[(sid, lab)]
                if ln.count("[%s]" % lab) != 1 or ln.count("**%s**" % lab) != 1:
                    errors.append(f"sect{sid} R4 rename: label sides !=1x1: {lab!r}")
                    continue
                if len(newlab) > 85:
                    errors.append(f"sect{sid} R4 rename: label too long ({len(newlab)}): {newlab!r}")
                    continue
                lines[i] = ln.replace("[%s]" % lab, "[%s]" % newlab).replace(
                    "**%s**" % lab, "**%s**" % newlab)
                changed = True
                count += 1
            if changed:
                knots[sid] = "".join(lines)
                patched.append(sid)
                dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(pth, "".join(out))
    if count not in (0, len(R4_LABELS)):
        errors.append(f"R4 rename count {count} (want 0 rerun or {len(R4_LABELS)} fresh)")
    print(f"p2-r4rename: counts={count} patched={sorted(patched)}")
    return patched


def main():
    errors = []
    _check_source(errors)
    _check_draft(errors)
    patches = {k: v for k, v in PATCHES.items() if v}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 28 first (then enrich_p1)")
    if res is None:
        return 1
    patched, skipped = res
    _missing = report_missing(patches, set(patched) | set(skipped), errors)
    if _missing:
        errors.append("p2: sections not in draft: %s" % (_missing,))
    print(f"p2: patched={len(patched)} sects {sorted(patched)}")
    print(f"p2: skipped={len(skipped)} sects {sorted(skipped)}")
    sp, ss = split_pass(errors)
    print(f"p2-split: patched={sp} skipped={ss}")
    _rn = _r1_rename_pass(errors)
    print(f"p2-r1rename: patched={sorted(_rn)}")
    _rn2 = _r2_rename_pass(errors)
    print(f"p2-r2rename: patched={sorted(_rn2)}")
    _rn4 = _r4_rename_pass(errors)
    print(f"p2-r4rename: patched={sorted(_rn4)}")
    tables = _load_knots()
    for _sid, _need in _FRAG_CHECKS:
        if _need not in tables.get(_sid, ""):
            errors.append(f"sect{_sid} P2 frag missing ({_need})")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p2: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    for _k, _v in counts.items():
        if _k != "temp-mods" or _v not in (0, len(EXPECTED_TEMP)):
            errors.append(f"P2 TODO remaining {dict(sorted(counts.items()))} (want only temp-mods12, full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
