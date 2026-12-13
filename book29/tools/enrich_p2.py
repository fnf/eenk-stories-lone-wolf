#!/usr/bin/env python3
"""P2 bulk mechanics for Book 29 draft (idempotent, marker-safe).

Re-derived for B29 from 29tsoc source maintext + equipmnt (Dec 12;
see decisions.log p2-*). Structure mirrors book28/tools/enrich_p2.py
(lw_ops explicit_split_pass, _gate visibility ops, _loss/_meal_code
helpers, tunnel forms, split_pass); every sect/amount/band below is
B29-censused, asserted fail-loud against source + draft. Clears
every P2-owned TODO category (239 -> 25); the 25 temp-mods TODOs
(P5-owned, sects[2,23,28,51,70,83,100,101,116,121,131,161,174,207,
222,230,242,256,268,296,304,307,319,328,347]) are never touched by
this pass (temp-mods TODO lines preserved verbatim where a sect
also carries P2 TODOs). No P3 wizard, P4 bow/danger/media, or P5
combat coding: bow wish legs x12 kept open for P4, drink helpers
declared for the P5 offer caller, named combat bonuses/drains are
P5 readers of P2-set state. Requires book29/rules.ink P2 region.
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
BOOK29 = HERE.parent
FULL = BOOK29 / "build" / "full"
CHUNKS = book_paths(BOOK29).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"

T_ITEM = "// TODO(mech-item)\n"
T_GOLD = "// TODO(mech-gold)\n"
T_MEAL = "// TODO(mech-meal)\n"
T_LINK = "// TODO(1-link-other)\n"
T_HAND = "// TODO(hand-rnt)\n"
T_NAV = "// TODO(nav-mech)\n"
T_TRAIL = "// TODO(trailing)\n"
T_EVADE = "// TODO(evade-deferred)\n"
T_IMMUNE = "// TODO(immunity)\n"

GH = "b29_has_gm(GrandHuntmastery) == 1"
GP = "b29_has_gm(GrandPathsmanship) == 1"
GWM = "b29_has_gm(GrandWeaponmastery) == 1"
ASSIM = "b29_has_gm(Assimilance) == 1"
DELIV = "b29_has_gm(Deliverance) == 1"
GNEX = "b29_has_gm(GrandNexus) == 1"
TELE = "b29_has_gm(Telegnosis) == 1"
MAGI = "b29_has_gm(MagiMagic) == 1"
KAICH = "b29_has_gm(KaiAlchemy) == 1"
KSURGE = "b29_has_gm(KaiSurge) == 1"
KSCREEN = "b29_has_gm(KaiScreen) == 1"
ANIMAL = "b29_has_gm(AnimalMastery) == 1"
ELEM = "b29_has_gm(Elementalism) == 1"
GWMBOW = "b29_gwm_bow() == 1"
SEN = "b29_is_sentinel() == 1"
DEF = "b29_is_defender() == 1"
GUA = "b29_is_guardian() == 1"
SUNK = "b29_is_sun_knight() == 1"
SUNL = "b29_is_sun_lord() == 1"
SUNT = "b29_is_sun_thane() == 1"
GT = "b29_is_grand_thane() == 1"
EQ12 = "b29_rank_level == 12"

# --- Locked P2 census (re-derived Dec 12 from B29 source+draft) ---
EXPECTED_TEMP = [2, 23, 28, 51, 70, 83, 100, 101, 116, 121, 131, 161,
                 174, 207, 222, 230, 242, 256, 268, 296, 304, 307,
                 319, 328, 347]
EXPECTED_MEALS = [55, 97, 184, 216, 299, 308, 347]
EXPECTED_HAND = [37, 57, 72, 75, 81, 88, 91, 100, 117, 120, 145, 189,
                 210, 211, 228, 290, 323, 333]
EXPECTED_EVDEFER = [9, 204, 274, 332, 343]
EXPECTED_IMMUNE = [100, 121, 256]
EXPECTED_DRAIN = {20: 3, 29: 5, 42: 4, 46: 3, 86: 5, 134: 5, 136: 3,
                  151: 6, 235: 2, 236: 5, 260: 4, 275: 1, 287: 5, 340: 2}
EXPECTED_DRAFT_BANDS = {
    18: [(6, 235), (None, 219)],
    159: [(5, 66), (None, 234)],
    234: [(5, 131), (None, 243)],
    169: [(2, 37), (6, 81), (None, 117)],
}
EXPECTED_RNT26 = [18, 37, 38, 57, 72, 75, 81, 88, 91, 100, 117, 120,
                  145, 159, 169, 185, 189, 200, 210, 211, 228, 234,
                  290, 323, 333, 339]
# Source mod patterns (token+digit regexes over plain maintext lower).
EXPECTED_MOD_PATTERNS = {
    18: [r"grand weaponmastery with bow[^.]*add 3"],
    37: [r"kai-screen[^.]*deduct 2"],
    81: [r"kai-screen[^.]*deduct 2"],
    88: [r"0\s*=\s*-10", r"lose 2 endurance"],
    91: [r"grand weaponmastery with bow[^.]*add 3"],
    117: [r"kai-screen[^.]*deduct 2"],
    120: [r"grand huntmastery[^.]*add 3"],
    145: [r"grand huntmastery[^.]*deduct 2",
          r"lose 3 endurance", r"lose 5 endurance",
          r"lose 7 endurance"],
    159: [r"grand weaponmastery with bow[^.]*add 2",
          r"sun knight or higher[^.]*add another 2"],
    189: [r"grand weaponmastery[^.]*add 5"],
    210: [r"grand huntmastery[^.]*deduct 2",
          r"lose 3 endurance", r"lose 5 endurance",
          r"lose 7 endurance"],
    211: [r"grand weaponmastery with bow[^.]*add 5"],
    228: [r"grand huntmastery[^.]*add 2"],
    234: [r"grand weaponmastery with bow[^.]*add 2",
          r"grand defender or higher[^.]*add another 2"],
    290: [r"grand huntmastery[^.]*add 3",
          r"20 or less[^.]*deduct 1"],
    323: [r"backpack contains 6 or more[^.]*add 2"],
    333: [r"grand weaponmastery with bow[^.]*add 5"],
    72: [r"6–9[^.]*reduce[^.]*by 1"],
    38: [r"consuming karmo[^.]*pick a number", r"0\s*=\s*zero"],
    185: [r"consuming karmo[^.]*pick a number", r"0\s*=\s*zero"],
    200: [r"consuming karmo[^.]*pick a number", r"0\s*=\s*zero"],
    339: [r"consuming karmo[^.]*pick a number", r"0\s*=\s*zero"],
}


def _meal_code(sid, lose_n):
    t = "ate%d" % sid
    return ("~ temp %s = b29_require_meal(%d)\n" % (t, lose_n)
            + "{ %s == 2:\n" % t
            + "    {\"\"}**Hunted a meal (Grand Huntmastery).**\n"
            + "}\n"
            + "{ %s == 1:\n" % t
            + "    {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ %s == 0:\n" % t
            + "    {\"\"}**Starved. Lost {b29_last_starve} END. (END: {lw_end})**\n"
            + "}\n"
            + "{lw_dead:\n"
            + "    -> game_over\n"
            + "}\n")


def _provided_meal(sid):
    return ("~ temp b29_meal%d = 1\n" % sid
            + "{\"\"}**Ate a meal (provided).**\n")


def _eat_meal_code(sid):
    t = "ate%d" % sid
    return ("~ temp %s = b29_eat_meal()\n" % t
            + "{ %s == 1:\n" % t
            + "    {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ %s == 0:\n" % t
            + "    {\"\"}**No Meal to eat.**\n"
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


def _gain(sid, n):
    return ("~ temp bef%d = lw_end\n" % sid
            + "~ lw_end = lw_end + %d\n" % n
            + "{ lw_end > lw_end_max:\n"
            + "    ~ lw_end = lw_end_max\n"
            + "}\n"
            + "{\"\"}**Restored {lw_end - bef%d} ENDURANCE. (END: {lw_end})**\n" % sid)


def _gain_full(sid):
    return ("~ temp bef%d = lw_end\n" % sid
            + "~ lw_end = lw_end_max\n"
            + "{\"\"}**Restored {lw_end_max - bef%d} ENDURANCE. (END: {lw_end})**\n" % sid)


def _drain(sid, n):
    d = "drain%d" % sid
    return ("// P2: Eye drain coded below (Kai-screen cap 1 per sect192 print; Kenga Ring per-drain pick sect72 whenever print: 6-9 reduces this drain by 1, 0-5 no effect; loud actual + death routing)\n"
            + "~ temp %s = %d\n" % (d, n)
            + "{ %s and %s > 1:\n" % (KSCREEN, d)
            + "    ~ %s = 1\n" % d
            + "}\n"
            + "{ b29_has_kenga_ring == 1 and %s > 0:\n" % d
            + "    ~ temp rring%d = roll_rnt()\n" % sid
            + "    {\"\"}**You pick {rring%d}.**\n" % sid
            + "    { rring%d >= 6:\n" % sid
            + "        ~ %s = %s - 1\n" % (d, d)
            + "        {\"\"}**Kenga Ring reduces the drain by 1 ENDURANCE.**\n"
            + "    }\n"
            + "    { rring%d <= 5:\n" % sid
            + "        {\"\"}**Kenga Ring has no effect.**\n"
            + "    }\n"
            + "}\n"
            + "~ lw_end = lw_end - %s\n" % d
            + "~ check_death()\n"
            + "{lw_dead:\n"
            + "    -> game_over\n"
            + "}\n"
            + "{lw_dead == 0:\n"
            + "    {\"\"}**Lost {%s} ENDURANCE. (END: {lw_end})**\n" % d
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


def _record_counted(sid, tag, var, label):
    ok = "ok%d%s" % (sid, tag)
    disc = "disc%d%s" % (sid, tag)
    return ("{ %s == 0:\n" % var
            + "    ~ temp %s = 0\n" % ok
            + "    { b29_special_count() < 12:\n"
            + "        ~ %s = 1\n" % ok
            + "    }\n"
            + "    { b29_special_count() >= 12:\n"
            + "        ~ temp %s = b29_lose_one_special()\n" % disc
            + "        { %s == 1:\n" % disc
            + "            ~ %s = 1\n" % ok
            + "            {\"\"}**Discarded {b29_lost_item} (Special Item) in favour of the %s.**\n" % label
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


def _loud_total(sid, mods, conv10, note, floor0=True):
    out = ("// P2: %s\n" % note
           + "~ temp roll%d = roll_rnt()\n" % sid
           + "{\"\"}**You pick {roll%d}.**\n" % sid)
    out += "~ temp loss%d = roll%d\n" % (sid, sid)
    if conv10:
        out += ("{ loss%d == 0:\n" % sid
                + "    ~ loss%d = 10\n" % sid
                + "}\n")
    for cond, delta in mods:
        sign = "+" if delta >= 0 else "-"
        out += ("{ %s:\n" % cond
                + "    ~ loss%d = loss%d %s %d\n" % (sid, sid, sign, abs(delta))
                + "}\n")
    if floor0:
        out += ("{ loss%d < 0:\n" % sid
                + "    ~ loss%d = 0\n" % sid
                + "}\n")
    out += ("~ lw_end = lw_end - loss%d\n" % sid
            + "~ check_death()\n"
            + "{lw_dead:\n"
            + "    -> game_over\n"
            + "}\n"
            + "{lw_dead == 0:\n"
            + "    {\"\"}**Lost {loss%d} ENDURANCE. (END: {lw_end})**\n" % sid
            + "}\n")
    return out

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


def _take_pack(var, label):
    return ("{ %s == 0 and pack_used() < pack_cap:\n" % var
            + "    ~ %s = 1\n" % var
            + "    {\"\"}**Took %s (Backpack Item).**\n" % label
            + "}\n"
            + "{ %s == 0 and pack_used() >= pack_cap:\n" % var
            + "    {\"\"}**No room in Backpack for the %s.**\n" % label
            + "}\n"
            + "{ %s == 1:\n" % var
            + "    {\"\"}**%s already held.**\n" % label
            + "}\n")


def _take_dose(var, label):
    return ("{ %s > 0 or pack_used() < pack_cap:\n" % var
            + "    ~ %s = %s + 1\n" % (var, var)
            + "    {\"\"}**Took %s. %s doses: {%s}.**\n" % (label, label, var)
            + "}\n"
            + "{ %s == 0 and pack_used() >= pack_cap:\n" % var
            + "    {\"\"}**No room in Backpack for the %s.**\n" % label
            + "}\n")


def _lose_pack_x(sid, count, note):
    out = "// P2: %s\n" % note
    for i in range(count):
        t = "lx%d%s" % (sid, "abc"[i])
        out += ("~ temp %s = b29_lose_one_pack()\n" % t
                + "{ %s == 1:\n" % t
                + "    {\"\"}**Lost {b29_lost_item} (Backpack Item).**\n"
                + "}\n"
                + "{ %s == 0:\n" % t
                + "    {\"\"}**No Backpack Item to lose.**\n"
                + "}\n")
    return out


def _pay_block(sid, label, target, n):
    unit = "Gold Crown" if n == 1 else "Gold Crowns"
    return ("+ {gold >= %d} [%s] **%s** ->\n" % (n, label, label)
            + "    ~ temp paid%d = b29_pay_gold(%d)\n" % (sid, n)
            + "    {\"\"}**Paid {paid%d} %s. Pouch: {gold}/50 Gold Crowns.**\n" % (sid, unit)
            + "    -> sect%d\n" % target)


def _gc_unit(n):
    return "Gold Crown" if n == 1 else "Gold Crowns"


def _shop_tunnel(sid, items, sell_price, note, page=False, karmo=False):
    # items: (kind, label, price, arg); kind pack/dose/stockdose/weapon/bow/arrows
    # page=True (R1): buys paged 4+3 via b29_shop{sid}_page VAR,
    #   armoury sect344 form ([Turn the page.]/[Turn back a page.]),
    #   leave ungated. R2: sell gated page 1 (was page 0) and the
    #   post-shop sect exits sit in a named shop{sid}_exit gather --
    #   per-page visible = page0 buys4+turn+leave (6) / page1
    #   buys3+sell+turnback+leave (6), exits separate gather x2;
    #   even merged with exits each page projects <=8.
    # karmo=True (R1): [Drink Karmo.] leg (doses>0) diverts to the
    #   karmo_drink{sid} stitch below the gather (consume + RNT
    #   loss + next-combat doubling flag; NO shop-exit roll).
    #   R3: leg also gated { and b29_karmo_active == 0 } -- a second
    #   drink in the same visit stays hidden until the next combat
    #   clears the active flag at its exits (roll-lose per dose
    #   still applies across separate visits combats).
    # R5 CRASH FIX: the leave leg formerly ended ->-> (tunnel return)
    # in a normal-divert sect knot -- inkcpp_cl pops an empty frame
    # stack (runtime exception; B21 R2 class, harness sect291).
    # Non-karmo shops fall through the "-" gather to the continuation
    # below; karmo shops divert to shop{sid}_done, placed after the
    # karmo_drink stitch (fallthrough would run the drink code).
    out = ("// P2: %s\n" % note
           + ("~ b29_shop%d_page = 0\n" % sid if page else "")
           + "- (shop%d)\n" % sid)
    tags = "abcdefghijklmnop"
    for idx, (kind, label, price, arg) in enumerate(items):
        tag = tags[idx]
        paid = "paid%d%s" % (sid, tag)
        unit = _gc_unit(price)
        buy_label = "Buy %s (%d %s)." % (label, price, unit)
        if kind == "pack":
            gate = "gold >= %d and %s == 0 and pack_used() < pack_cap" % (price, arg)
            body = ("    ~ %s = 1\n" % arg
                    + "    {\"\"}**Took %s (Backpack Item).**\n" % label)
        elif kind == "dose":
            gate = "gold >= %d and (%s > 0 or pack_used() < pack_cap)" % (price, arg)
            body = ("    ~ %s = %s + 1\n" % (arg, arg)
                    + "    {\"\"}**Took %s. %s doses: {%s}.**\n" % (label, label, arg))
        elif kind == "stockdose":
            counter, stock = arg
            gate = ("gold >= %d and %s > 0 and (%s > 0 or pack_used() < pack_cap)"
                    % (price, stock, counter))
            body = ("    ~ %s = %s - 1\n" % (stock, stock)
                    + "    ~ %s = %s + 1\n" % (counter, counter)
                    + "    {\"\"}**Took %s. %s doses: {%s}.**\n" % (label, label, counter))
        elif kind == "weapon":
            gate = ("gold >= %d and weapons ? %s == 0 and b29_weapons_total() < 2"
                    % (price, arg))
            body = ("    ~ add_weapon(%s)\n" % arg
                    + "    {\"\"}**Took %s (Weapon). Weapons: {weapons}.**\n" % label)
        elif kind == "bow":
            gate = "gold >= %d and b29_has_bow == 0 and b29_weapons_total() < 2" % price
            body = ("    ~ b29_has_bow = 1\n"
                    + "    {\"\"}**Took Bow (Weapon).**\n")
        elif kind == "arrows":
            buy_label = "Buy 1 Arrow (1 %s)." % _gc_unit(1)
            gate = "gold >= 1"
            body = ("    ~ b29_arrows = b29_arrows + 1\n"
                    + "    {\"\"}**Took 1 Arrow. Arrows: {b29_arrows}.**\n")
            price = 1
        else:
            raise ValueError(kind)
        if page:
            gate = ("b29_shop%d_page == %d and " % (sid, 0 if idx < 4 else 1)) + gate
        out += ("+ { %s } [%s] **%s** ->\n" % (gate, buy_label, buy_label)
                + "    ~ temp %s = b29_pay_gold(%d)\n" % (paid, price)
                + "    {\"\"}**Paid {%s} %s. Pouch: {gold}/50 Gold Crowns.**\n" % (paid, _gc_unit(price))
                + body
                + "    -> shop%d\n" % sid)
    if sell_price:
        sold = "sold%d" % sid
        gained = "gain%d" % sid
        _sell_gate = ("b29_shop%d_page == 1 and pack_used() > meals" % sid if page
                      else "pack_used() > meals")
        out += ("+ { %s } [Sell 1 Backpack Item (%d %s).] **Sell 1 Backpack Item (%d %s).** ->\n"
                % ((_sell_gate, sell_price, _gc_unit(sell_price), sell_price, _gc_unit(sell_price)))
                + "    ~ temp %s = b29_lose_one_pack()\n" % sold
                + "    { %s == 1:\n" % sold
                + "        {\"\"}**Sold {b29_lost_item}.**\n"
                + "    }\n"
                + "    { %s == 0:\n" % sold
                + "        {\"\"}**Nothing to sell.**\n"
                + "    }\n"
                + "    { %s == 1:\n" % sold
                + "        ~ temp %s = b29_gain_gold(%d)\n" % (gained, sell_price)
                + "        {\"\"}**Gained {%s} %s. Pouch: {gold}/50 Gold Crowns.**\n" % (gained, _gc_unit(sell_price))
                + "    }\n"
                + "    -> shop%d\n" % sid)
    if karmo:
        out += ("+ { b29_karmo_doses > 0 and b29_karmo_active == 0 } [Drink Karmo.] **Drink Karmo.** -> karmo_drink%d\n" % sid)
    if page:
        out += ("+ { b29_shop%d_page == 0 } [Turn the page.] **Turn the page.** ->\n" % sid
                + "    ~ b29_shop%d_page = 1\n" % sid
                + "    -> shop%d\n" % sid
                + "+ { b29_shop%d_page == 1 } [Turn back a page.] **Turn back a page.** ->\n" % sid
                + "    ~ b29_shop%d_page = 0\n" % sid
                + "    -> shop%d\n" % sid)
    out += ("+ [Buy nothing more and leave.] **Buy nothing more and leave.** ->\n"
            + ("    -> shop%d_done\n" % sid if karmo else "")
            + ("- (shop%d_exit)\n" % sid if page else "-\n"))
    if karmo:
        out += ("- (karmo_drink%d)\n" % sid
                + "// R1(B29): Karmo consume coded here (source consuming-Karmo pick sentence; loss = picked number, 0 = zero; arms next-combat END doubling in the P5 clone)\n"
                + "    ~ b29_karmo_doses = b29_karmo_doses - 1\n"
                + "    {\"\"}**Drank Karmo. Karmo doses: {b29_karmo_doses}.**\n"
                + "    ~ temp roll%d = roll_rnt()\n" % sid
                + "    {\"\"}**You pick {roll%d}.**\n" % sid
                + "    ~ lw_end = lw_end - roll%d\n" % sid
                + "    ~ check_death()\n"
                + "    {lw_dead:\n"
                + "        -> game_over\n"
                + "    }\n"
                + "    {lw_dead == 0:\n"
                + "        {\"\"}**Lost {roll%d} ENDURANCE. (END: {lw_end})**\n" % sid
                + "    }\n"
                + "    ~ b29_karmo_active = 1\n"
                + "    {\"\"}**Karmo will double your ENDURANCE for the next combat.**\n"
                + "    -> shop%d\n" % sid
                + "- (shop%d_done)\n" % sid)
    return out


# R5 CRASH FIX (all sect-knot gathers in this file): exit branches
# formerly ended ->-> (tunnel return) with no tunnel frame -- crashes
# inkcpp_cl (minimal repro rc1 pop_frame; fallthrough variant rc0;
# B21 R2 class, harness sect291). Exit branches now fall through
# their "-" gather to the continuation below (shop karmo exception:
# see _shop_tunnel). p6 locks chunk tunnel-return count == 0.
# Legit tunnel returns in rules.ink/engine untouched.
def _tunnel105():
    out = ("// P2: buy+sell coded below (buy Oxydine4/Laumspur5/Alether6/Malavan6 GC; sell potion 2GC deterministic dose pool; sell Karmo 20GC gated; leave flow kept below)\n"
           + "- (shop105)\n")
    buys = [("Oxydine", 4, "b29_oxydine_doses"), ("Laumspur", 5, "b29_laumspur_doses"),
            ("Alether", 6, "b29_alether_doses"), ("Malavan", 6, "b29_malavan_doses")]
    for i, (label, price, var) in enumerate(buys):
        tag = "abcd"[i]
        out += ("+ { gold >= %d and (%s > 0 or pack_used() < pack_cap) } [Buy %s (%d Gold Crowns).] **Buy %s (%d Gold Crowns).** ->\n"
                % (price, var, label, price, label, price)
                + "    ~ temp paid105%s = b29_pay_gold(%d)\n" % (tag, price)
                + "    {\"\"}**Paid {paid105%s} Gold Crowns. Pouch: {gold}/50 Gold Crowns.**\n" % tag
                + "    ~ %s = %s + 1\n" % (var, var)
                + "    {\"\"}**Took %s. %s doses: {%s}.**\n" % (label, label, var)
                + "    -> shop105\n")
    out += ("+ { b29_dose_total_excl_karmo() > 0 } [Sell 1 potion (2 Gold Crowns).] **Sell 1 potion (2 Gold Crowns).** ->\n"
            + "    ~ temp sold105 = b29_sell_one_dose()\n"
            + "    { sold105 == 1:\n"
            + "        {\"\"}**Sold {b29_lost_item}.**\n"
            + "    }\n"
            + "    { sold105 == 0:\n"
            + "        {\"\"}**Nothing to sell.**\n"
            + "    }\n"
            + "    { sold105 == 1:\n"
            + "        ~ temp gain105 = b29_gain_gold(2)\n"
            + "        {\"\"}**Gained {gain105} Gold Crowns. Pouch: {gold}/50 Gold Crowns.**\n"
            + "    }\n"
            + "    -> shop105\n")
    out += ("+ { b29_karmo_doses > 0 } [Sell the Karmo (20 Gold Crowns).] **Sell the Karmo (20 Gold Crowns).** ->\n"
            + "    ~ b29_karmo_doses = b29_karmo_doses - 1\n"
            + "    {\"\"}**Sold Karmo.**\n"
            + "    ~ temp gain105k = b29_gain_gold(20)\n"
            + "    {\"\"}**Gained {gain105k} Gold Crowns. Pouch: {gold}/50 Gold Crowns.**\n"
            + "    -> shop105\n")
    out += ("+ [Buy and sell nothing more and leave.] **Buy and sell nothing more and leave.** ->\n"
            + "-\n")
    return out


def _tunnel199():
    out = ("// P2: free-take coded below (stock Laumwortx2/Laumspurx3/Oxydinex1/Aletherx1/Malavanx1 per source list; pack-space gated; leave flow kept below)\n"
           + "- (take199)\n")
    takes = [("Laumwort", "b29_laumwort_doses", "b29_stock199_laumwort"),
             ("Laumspur", "b29_laumspur_doses", "b29_stock199_laumspur"),
             ("Oxydine", "b29_oxydine_doses", "b29_stock199_oxydine"),
             ("Alether", "b29_alether_doses", "b29_stock199_alether"),
             ("Malavan", "b29_malavan_doses", "b29_stock199_malavan")]
    for label, var, stock in takes:
        out += ("+ { %s > 0 and (%s > 0 or pack_used() < pack_cap) } [Take 1 %s.] **Take 1 %s.** ->\n"
                % (stock, var, label, label)
                + "    ~ %s = %s - 1\n" % (stock, stock)
                + "    ~ %s = %s + 1\n" % (var, var)
                + "    {\"\"}**Took %s. %s doses: {%s}.**\n" % (label, label, var)
                + "    -> take199\n")
    out += ("+ [Take nothing more and leave.] **Take nothing more and leave.** ->\n"
            + "-\n")
    return out


def _tunnel176():
    out = ("// P2: free-choice coded below (choose 1 of Laumspur/Tazheng/Sabito dose per source list; leave choice kept for pack-full softlock guard)\n"
           + "- (take176)\n")
    for label, var in (("Laumspur", "b29_laumspur_doses"),
                       ("Tazheng", "b29_tazheng_doses"),
                       ("Tincture of Sabito Root", "b29_sabito_doses")):
        out += ("+ { %s > 0 or pack_used() < pack_cap } [Take the %s.] **Take the %s.** ->\n"
                % (var, label, label)
                + "    ~ %s = %s + 1\n" % (var, var)
                + "    {\"\"}**Took %s. %s doses: {%s}.**\n" % (label, label, var)
                )
    out += ("+ [Take none of them.] **Take none of them.** ->\n"
            + "-\n")
    return out


def _tunnel344():
    out = ("// P2: armoury takes coded below (free list, visibility-paged page0 LIST weapons / page1 adjuncts; Short Sword maps to Sword token B21/B28 precedent; per-weapon CS-bonus prints are P5 readers, possession state here; bow/quiver/arrow firing rules P4)\n"
           + "~ b29_armoury_page = 0\n"
           + "- (take344)\n")
    for tok in ("Sword", "Dagger", "Broadsword", "Axe", "Mace", "Warhammer"):
        out += ("+ { b29_armoury_page == 0 and weapons ? %s == 0 and b29_weapons_total() < 2 } [Take %s.] **Take %s.** ->\n"
                % (tok, tok, tok)
                + "    ~ add_weapon(%s)\n" % tok
                + "    {\"\"}**Took %s (Weapon). Weapons: {weapons}.**\n" % tok
                + "    -> take344\n")
    out += ("+ { b29_armoury_page == 1 and weapons ? Sword == 0 and b29_weapons_total() < 2 } [Take Short Sword.] **Take Short Sword.** ->\n"
            + "    ~ add_weapon(Sword)\n"
            + "    {\"\"}**Took Short Sword (Weapon). Weapons: {weapons}.**\n"
            + "    -> take344\n")
    out += ("+ { b29_armoury_page == 1 and b29_has_bow == 0 and b29_weapons_total() < 2 } [Take Bow.] **Take Bow.** ->\n"
            + "    ~ b29_has_bow = 1\n"
            + "    {\"\"}**Took Bow (Weapon).**\n"
            + "    -> take344\n")
    out += ("+ { b29_armoury_page == 1 and b29_has_quiver == 0 } [Take Quiver.] **Take Quiver.** ->\n"
            + "    ~ b29_has_quiver = 1\n"
            + "    {\"\"}**Took Quiver (Special Item).**\n"
            + "    -> take344\n")
    out += ("+ { b29_armoury_page == 1 and b29_has_quiver == 1 and b29_arrows < 12 } [Fill your Quiver with Arrows.] **Fill your Quiver with Arrows.** ->\n"
            + "    ~ temp bef344 = b29_arrows\n"
            + "    ~ b29_arrows = 12\n"
            + "    {\"\"}**Took {12 - bef344} Arrows. Arrows: {b29_arrows}.**\n"
            + "    -> take344\n")
    out += ("+ { b29_armoury_page == 0 } [Turn the page.] **Turn the page.** ->\n"
            + "    ~ b29_armoury_page = 1\n"
            + "    -> take344\n")
    out += ("+ { b29_armoury_page == 1 } [Turn back a page.] **Turn back a page.** ->\n"
            + "    ~ b29_armoury_page = 0\n"
            + "    -> take344\n")
    out += ("+ [Take nothing more and leave.] **Take nothing more and leave.** ->\n"
            + "-\n")
    return out


def _tunnel72_ring():
    out = ("- (take72)\n"
           + "+ { b29_has_kenga_ring == 0 and b29_special_count() < 12 } [Take the Kenga Ring.] **Take the Kenga Ring.** ->\n"
           + "    ~ b29_has_kenga_ring = 1\n"
           + "    {\"\"}**Took Kenga Ring (Special Item).**\n"
           )
    out += ("+ { b29_has_kenga_ring == 0 and b29_special_count() >= 12 } [Take the Kenga Ring.] **Take the Kenga Ring.** ->\n"
            + "    ~ temp disc72 = b29_lose_one_special()\n"
            + "    { disc72 == 1:\n"
            + "        {\"\"}**Discarded {b29_lost_item} (Special Item) in favour of the Kenga Ring.**\n"
            + "    }\n"
            + "    { disc72 == 0:\n"
            + "        {\"\"}**Special Items at maximum: discard another Special Item for the Kenga Ring.**\n"
            + "    }\n"
            + "    { disc72 == 1:\n"
            + "        ~ b29_has_kenga_ring = 1\n"
            + "        {\"\"}**Took Kenga Ring (Special Item).**\n"
            + "    }\n"
            )
    out += ("+ [Leave the ring.] **Leave the ring.** ->\n"
            + "-\n")
    return out


def _wager_tunnel(sid, note, box_gather=False):
    s = "stake%d" % sid
    return ("// P2: %s\n" % note
            + "~ temp %s = 0\n" % s
            + "- (wager%d)\n" % sid
            + "{\"\"}**Wager stake {%s} / {gold} Gold Crowns.**\n" % s
            + "+ {%s < gold} [+1 Gold Crown.] **+1 Gold Crown.** ->\n" % s
            + "    ~ %s = %s + 1\n" % (s, s)
            + "    -> wager%d\n" % sid
            + "+ {%s + 5 <= gold} [+5 Gold Crowns.] **+5 Gold Crowns.** ->\n" % s
            + "    ~ %s = %s + 5\n" % (s, s)
            + "    -> wager%d\n" % sid
            + "+ {%s > 0} [-1 Gold Crown.] **-1 Gold Crown.** ->\n" % s
            + "    ~ %s = %s - 1\n" % (s, s)
            + "    -> wager%d\n" % sid
            + "+ {%s >= 5} [-5 Gold Crowns.] **-5 Gold Crowns.** ->\n" % s
            + "    ~ %s = %s - 5\n" % (s, s)
            + "    -> wager%d\n" % sid
            + "+ {%s >= 1} [Wager {%s} Gold Crowns.] **Wager {%s} Gold Crowns.** ->\n" % (s, s, s)
            + "    ~ b29_wager = %s\n" % s
            + "    ~ temp paid%d = b29_pay_gold(%s)\n" % (sid, s)
            + "    {\"\"}**Wagered {paid%d} Gold Crowns. Pouch: {gold}/50 Gold Crowns.**\n" % sid
            + "+ [Place no wager.] **Place no wager.** ->\n"
            + "    ~ b29_wager = 0\n"
            + ("- (wager%d_box)\n" % sid if box_gather else "-\n"))


# R1(B29): former _karmo_code shop-exit auto-consume/roll DELETED
# (source has no exit roll); consume lives in the _shop_tunnel
# karmo_drink stitch (doses>0 Drink leg, roll+loss+doubling flag).

# ---- gate-only families (wish legs; complements kept open) ----
def _gate_patch(sid, pairs, note):
    tgts = "/".join(str(t) for t, _c in pairs)
    ops = [_hdr(sid, "%s coded below (possess legs ->%s gated; complement kept open)" % (note, tgts))]
    for tgt, cond in pairs:
        ops.append(_gate(tgt, cond))
    return ops


def _gate_todo_patch(sid, todo, pairs, note):
    tgts = "/".join(str(t) for t, _c in pairs)
    ops = [("str", todo,
            "// P2: %s coded below (possess legs ->%s gated; complement kept open)\n" % (note, tgts))]
    for tgt, cond in pairs:
        ops.append(_gate(tgt, cond))
    return ops


PATCHES = {
    # ---- sect1: Tracker-Gem record + Elementalism/Guardian gate ----
    1: [("str", T_ITEM,
         "// P2: Tracker-Gem record coded below (record-as-Special sentence); Elementalism+Guardian-or-higher gate ->166 coded below (not-yet ->272 kept open)\n"
         + _record_counted(1, "a", "b29_has_tracker_gem", "Tracker-Gem")),
        _gate(166, ELEM + " and " + GUA)],
    # ---- deterministic Eye drains (TODO position = after-prose) ----
    20: [("str", T_ITEM, _drain(20, 3))],
    235: [("str", T_ITEM, _drain(235, 2))],
    46: [("str", T_ITEM,
          "// P2: FP example-loss removed below (Laumspur example sentence double-coded by draft; real drain coded conditional)\n"),
         ("regex",
          r"~ lw_end = lw_end - 3\n~ check_death\(\)\n\{lw_dead:\n    -> game_over\n\}\n~ lw_end = lw_end - 3\n~ check_death\(\)\n\{lw_dead:\n    -> game_over\n\}\n",
          _drain(46, 3))],
    275: [("str", T_ITEM,
           "// P2: FP example-loss removed below (Laumspur example sentence double-coded by draft; real drain coded conditional)\n"),
          ("regex",
           r"~ lw_end = lw_end - 1\n~ check_death\(\)\n\{lw_dead:\n    -> game_over\n\}\n~ lw_end = lw_end - 3\n~ check_death\(\)\n\{lw_dead:\n    -> game_over\n\}\n",
           _drain(275, 1))],
    # ---- sect22 Kai-screen-conditional loss (draft unconditional corrected) ----
    22: [("str", T_LINK,
          _fp("conditional loss coded below (unless-Kai-screen sentence; draft unconditional -1 corrected to conditional amount, loud actual); 1-link consumed here")),
         ("regex",
          r"~ lw_end = lw_end - 1\n~ check_death\(\)\n\{lw_dead:\n    -> game_over\n\}\n",
          "// P2: Kai-screen-conditional loss coded below (lose-1 unless Kai-screen sentence)\n"
          + "~ temp loss22 = 1\n"
          + "{ %s:\n" % KSCREEN
          + "    ~ loss22 = 0\n"
          + "}\n"
          + "~ lw_end = lw_end - loss22\n"
          + "~ check_death()\n"
          + "{lw_dead:\n"
          + "    -> game_over\n"
          + "}\n"
          + "{lw_dead == 0:\n"
          + "    {\"\"}**Lost {loss22} ENDURANCE. (END: {lw_end})**\n"
          + "}\n")],
    # ---- sect10 forced Meal handover ----
    10: [("str", T_ITEM,
          "// P2: Meal handover coded below (eat/erase-your-Meal sentence; guarded, loud)\n"
          + _eat_meal_code(10))],
    # ---- positional pack erases ----
    32: [("str", T_ITEM, _lose_pack_x(32, 2, "lose two Backpack items coded below (erase-two sentence; deterministic precedence, chart position inexpressible; loud names)"))],
    79: [("str", T_ITEM, _lose_pack_x(79, 2, "erase two Backpack items coded below (erase-two sentence; deterministic precedence; draft -1 END kept)"))],
    123: [("str", T_ITEM, _lose_pack_x(123, 3, "erase three Backpack items coded below (erase-three sentence; deterministic precedence; draft -3 END kept)"))],
    315: [("str", T_ITEM, _lose_pack_x(315, 2, "lose two Backpack items coded below (lose-two sentence; deterministic precedence; loud names)"))],
    # ---- sect76 finds ----
    76: [("str", T_ITEM + T_LINK,
          "// P2: finds coded below (Rope/Lantern/Compass take sentences; guarded pack-space takes, loud); 1-link consumed here\n"
          + _take_pack("b29_has_rope", "Rope")
          + _take_pack("b29_has_lantern", "Lantern")
          + _take_pack("b29_has_compass", "Compass"))],
    # ---- records / takes / administers ----
    15: [("str", T_ITEM,
          "// P2: Samor Queen record coded below (record-as-Special sentence; counted, discard-if-max per no-exemption print)\n"
          + _record_counted(15, "a", "b29_has_samor_queen", "Samor Queen"))],
    36: [("str", T_ITEM + T_LINK,
          "// P2: Consulate Pass record coded below (record-as-Special sentence; counted, discard-if-max); 1-link consumed here\n"
          + _record_counted(36, "a", "b29_has_consulate_pass", "Consulate Pass"))],
    192: [("str", T_ITEM,
           "// P2: Eye of Agarash record coded below (record-as-Special + discard-if-max sentences; counted; Kai-screen drain-cap-1 sentence is a P2 drain-sect reader + P5 combat reader)\n"
           + _record_counted(192, "a", "b29_has_eye", "Eye of Agarash"))],
    84: [("str", T_ITEM,
          "// P2: Tazheng swallow coded below (retrieve+swallow sentences; 1 dose consumed guarded, loud)\n"
          + _administer(84, "b29_tazheng_doses", "Tazheng"))],
    232: [("str", T_ITEM + T_LINK,
           "// P2: Sabito swallow coded below (retrieve+consume 1 dose guarded; erase-two Backpack deterministic precedence); 1-link consumed here\n"
           + _administer(232, "b29_sabito_doses", "Tincture of Sabito Root")
           + _lose_pack_x(232, 2, "erase two Backpack items coded below (erase-two sentence at Sabito swallow)"))],
    125: [("str", T_ITEM + T_LINK,
           "// P2: Kirusami take coded below (record-in-Weapons + discard-one-Weapon-if-max sentences; conditional take/discard loud); 1-link consumed here\n"
           + "{ b29_has_kirusami == 0 and b29_weapons_total() < 2:\n"
           + "    ~ b29_has_kirusami = 1\n"
           + "    {\"\"}**Took Kirusami (Weapon).**\n"
           + "}\n"
           + "{ b29_has_kirusami == 0 and b29_weapons_total() >= 2:\n"
           + "    ~ temp disc125 = b29_lose_one_weapon()\n"
           + "    { disc125 == 1:\n"
           + "        {\"\"}**Discarded {b29_lost_item} (Weapon) in favour of the Kirusami.**\n"
           + "    }\n"
           + "    { disc125 == 0:\n"
           + "        {\"\"}**No Weapon to discard for the Kirusami.**\n"
           + "    }\n"
           + "    { disc125 == 1:\n"
           + "        ~ b29_has_kirusami = 1\n"
           + "        {\"\"}**Took Kirusami (Weapon).**\n"
           + "    }\n"
           + "}\n")],
    128: [("str", T_GOLD + T_ITEM + T_LINK,
           "// P2: exchange coded below (Samor Queen erased for Wardstone record sentences; guarded swap, loud; counted Wardstone record); 1-link consumed here\n"
           + "{ b29_has_samor_queen == 1:\n"
           + "    ~ b29_has_samor_queen = 0\n"
           + "    {\"\"}**Lost Samor Queen (Special Item).**\n"
           + "}\n"
           + "{ b29_has_samor_queen == 0:\n"
           + "    {\"\"}**No Samor Queen to exchange.**\n"
           + "}\n"
           + _record_counted(128, "a", "b29_has_wardstone", "Wardstone"))],
    226: [("str", T_ITEM,
           "// P2: Alether Berries gain coded below (take-1-dose sentence; margin item 0 pack slots per print)\n"
           + "~ b29_alether_berries = b29_alether_berries + 1\n"
           + "{\"\"}**Took Alether Berries. Alether Berries doses: {b29_alether_berries}.**\n")],
    186: [("str", T_ITEM + T_LINK,
           "// P2: concoction coded below (swallow +8 END sentence, capped loud; Laumspur offer space-permitting guarded take); 1-link consumed here\n"
           + _gain(186, 8)
           + _take_dose("b29_laumspur_doses", "Laumspur"))],
    288: [("str", T_ITEM + T_LINK,
           "// P2: prayer coded below (+5 END sentence, capped loud; Laumspur offer space-permitting guarded take); 1-link consumed here\n"
           + _gain(288, 5)
           + _take_dose("b29_laumspur_doses", "Laumspur"))],
    350: [("str", T_ITEM,
           "// P2: Eye handover coded below (give-the-Eye sentence; guarded erase, loud)\n"
           + "{ b29_has_eye == 1:\n"
           + "    ~ b29_has_eye = 0\n"
           + "    {\"\"}**Gave the Eye of Agarash.**\n"
           + "}\n"
           + "{ b29_has_eye == 0:\n"
           + "    {\"\"}**No Eye of Agarash to give.**\n"
           + "}\n")],
    101: [("str", T_ITEM,
           "// P2: weapon erase coded below (erase-1-Weapon sentence at combat entry; deterministic precedence; temp-mods TODO above preserved for P5)\n"
           + "~ temp lost101 = b29_lose_one_weapon()\n"
           + "{ lost101 == 1:\n"
           + "    {\"\"}**Lost {b29_lost_item} (Weapon).**\n"
           + "}\n"
           + "{ lost101 == 0:\n"
           + "    {\"\"}**No Weapon to lose.**\n"
           + "}\n")],
    # ---- arrow-spend FP at temp sects (P4 firing) ----
    83: [("str", T_ITEM,
          _fp("bow-shot arrow-spend narrative (erase-2-arrows print is P4 firing; possession only here; temp-mods TODO above preserved for P5)"))],
    328: [("str", T_ITEM,
           _fp("bow-shot arrow-spend narrative (erase-2-arrows print is P4 firing; possession only here; temp-mods TODO above preserved for P5)"))],
    # ---- shops 13/45/73/95/105/171/245 (general + sell) ----
    13: [("str", T_GOLD + T_ITEM,
          _shop_tunnel(13, [("pack", "Candles", 2, "b29_has_candles"),
                            ("pack", "Lantern", 2, "b29_has_lantern"),
                            ("pack", "Manacles", 3, "b29_has_manacles"),
                            ("pack", "Whetstone", 3, "b29_has_whetstone"),
                            ("pack", "Rope", 3, "b29_has_rope"),
                            ("dose", "Laumspur", 4, "b29_laumspur_doses"),
                            ("pack", "Compass", 5, "b29_has_compass")],
                         1, "shop coded below (buy list per source prices Ren/10; sell 1GC/item deterministic; leave flow kept below)", page=True))],
    45: [("str", T_GOLD + T_ITEM,
          _shop_tunnel(45, [("pack", "Mortar and Pestle", 2, "b29_has_mortar_pestle"),
                            ("pack", "Lantern", 2, "b29_has_lantern"),
                            ("pack", "Chisel", 2, "b29_has_chisel"),
                            ("pack", "Hammer", 3, "b29_has_hammer"),
                            ("pack", "Rope", 3, "b29_has_rope"),
                            ("dose", "Laumspur", 4, "b29_laumspur_doses"),
                            ("pack", "Telescope", 6, "b29_has_telescope")],
                         1, "shop coded below (buy list per source prices Ren/10; sell 1GC/item deterministic; leave flow kept below)", page=True))],
    73: [("str", T_GOLD + T_ITEM + T_LINK,
          _shop_tunnel(73, [("pack", "Blanket", 1, "b29_has_blanket"),
                            ("arrows", "Arrow", 1, None),
                            ("pack", "Lantern", 2, "b29_has_lantern"),
                            ("pack", "Rope", 3, "b29_has_rope"),
                            ("dose", "Laumspur", 4, "b29_laumspur_doses"),
                            ("pack", "Compass", 5, "b29_has_compass")],
                         None, "shop coded below (buy list per source prices Ren/10; leave flow kept below); 1-link consumed here"))],
    95: [("str", T_GOLD + T_ITEM + T_LINK,
          _shop_tunnel(95, [], 2, "sell-only coded below (sell 2GC/item deterministic per source gain digits; leave flow kept below); 1-link consumed here"))],
    171: [("str", T_GOLD + T_ITEM,
           _shop_tunnel(171, [("arrows", "Arrow", 1, None),
                              ("pack", "Lantern", 2, "b29_has_lantern"),
                              ("pack", "Rope", 3, "b29_has_rope"),
                              ("dose", "Laumspur", 4, "b29_laumspur_doses")],
                          2, "shop coded below (buy list per source prices Ren/10; sell 2GC/item deterministic; leave flow kept below)"))],
    245: [("str", T_GOLD + T_ITEM,
           _shop_tunnel(245, [("pack", "Crowbar", 2, "b29_has_crowbar"),
                              ("pack", "Lantern", 2, "b29_has_lantern"),
                              ("pack", "Iron Pot", 2, "b29_has_iron_pot"),
                              ("pack", "Hammer", 3, "b29_has_hammer"),
                              ("pack", "Rope", 3, "b29_has_rope"),
                              ("dose", "Laumspur", 4, "b29_laumspur_doses"),
                              ("pack", "Spyglass", 5, "b29_has_spyglass")],
                          1, "shop coded below (buy list per source prices Ren/10; sell 1GC/item deterministic; leave flow kept below)", page=True))],
    105: [("str", T_GOLD + T_ITEM + T_TRAIL, _tunnel105())],
    # ---- weapon shops 71/124/325 ----
    71: [("str", T_GOLD,
          _shop_tunnel(71, [("weapon", "Axe", 8, "Axe"),
                            ("bow", "Bow", 20, None),
                            ("arrows", "Arrow", 1, None),
                            ("weapon", "Dagger", 5, "Dagger"),
                            ("weapon", "Sword", 10, "Sword"),
                            ("weapon", "Mace", 10, "Mace")],
                         None, "weapon shop coded below (buy list per source prices Ren/10, 1 unit per buy, no quantity stepper invented; leave flow kept below)"))],
    124: [("str", T_GOLD,
           _shop_tunnel(124, [("weapon", "Axe", 8, "Axe"),
                              ("bow", "Bow", 20, None),
                              ("arrows", "Arrow", 1, None),
                              ("weapon", "Dagger", 5, "Dagger"),
                              ("weapon", "Sword", 10, "Sword"),
                              ("weapon", "Mace", 10, "Mace")],
                            None, "weapon shop coded below (buy list per source prices Ren/10, 1 unit per buy, no quantity stepper invented; leave flow kept below)"))],
    325: [("str", T_GOLD,
           _shop_tunnel(325, [("arrows", "Arrow", 1, None),
                              ("weapon", "Dagger", 5, "Dagger"),
                              ("weapon", "Axe", 8, "Axe"),
                              ("weapon", "Sword", 10, "Sword"),
                              ("weapon", "Mace", 10, "Mace"),
                              ("bow", "Bow", 20, None)],
                            None, "weapon shop coded below (buy list per source prices Ren/10, 1 unit per buy, no quantity stepper invented; leave flow kept below)"))],
    # ---- potion shops ----
    43: [("str", T_GOLD + T_ITEM,
          _shop_tunnel(43, [("dose", "Laumspur", 4, "b29_laumspur_doses"),
                            ("dose", "Alether", 5, "b29_alether_doses"),
                            ("dose", "Malavan", 6, "b29_malavan_doses"),
                            ("dose", "Tincture of Sabito Root", 10, "b29_sabito_doses")],
                         None, "potion shop coded below (buy list per source prices Ren/10; dose effects are drink-helper/P5 readers; leave flow kept below)"))],
    185: [("str", T_GOLD + T_ITEM,
           _shop_tunnel(185, [("dose", "Laumwort", 2, "b29_laumwort_doses"),
                              ("dose", "Oxydine", 4, "b29_oxydine_doses"),
                              ("dose", "Laumspur", 5, "b29_laumspur_doses"),
                              ("dose", "Alether", 6, "b29_alether_doses"),
                              ("dose", "Malavan", 6, "b29_malavan_doses"),
                              ("dose", "Karmo", 10, "b29_karmo_doses")],
                            None, "potion shop coded below (buy list per source prices Ren/10; leave flow kept below)", karmo=True)
           )],
    258: [("str", T_GOLD + T_ITEM + T_LINK,
           _shop_tunnel(258, [("stockdose", "Laumspur", 4, ("b29_laumspur_doses", "b29_stock258_laumspur")),
                              ("dose", "Alether", 5, "b29_alether_doses")],
                            None, "potion shop coded below (Laumspur 4GC x2 stock, Alether 5GC per source list; leave flow kept below); 1-link consumed here"))],
    336: [("str", T_GOLD + T_ITEM,
           _shop_tunnel(336, [("stockdose", "Laumspur", 6, ("b29_laumspur_doses", "b29_stock336_laumspur"))],
                            None, "potion shop coded below (Laumspur 6GC x3 stock per source list; leave flow kept below)"))],
    199: [("str", T_ITEM + T_LINK, _tunnel199() + "// P2: 1-link consumed here (free-take tunnel above)\n")],
    176: [("str", T_ITEM, _tunnel176())],
    344: [("str", T_ITEM, _tunnel344())],
    # ---- Wardstone buy chain 225 -> 241 ----
    225: [("str", T_GOLD + T_ITEM,
           "// P2: Wardstone price gate coded below (possess leg ->241 gated gold>=20 per 200Ren/20GC print; cannot-afford ->26 kept open)\n"),
          _gate(241, "gold >= 20")],
    241: [("str", T_GOLD + T_ITEM + T_LINK,
           "// P2: Wardstone pay+record coded below (erase-20GC pay sentence actual-loud; counted record, discard-if-max); 1-link consumed here\n"
           + "~ temp paid241 = b29_pay_gold(20)\n"
           + "{\"\"}**Paid {paid241} Gold Crowns. Pouch: {gold}/50 Gold Crowns.**\n"
           + _record_counted(241, "a", "b29_has_wardstone", "Wardstone"))],
    # ---- tolls / pay choices ----
    39: [("str", T_GOLD + T_NAV,
          "// P2: toll coded below (pay leg gated gold>=2 with deduct loud; insufficient ->94 kept open)\n"),
         ("str", "+ [Pay the night toll.] **Pay the night toll.** -> sect156\n",
          _pay_block(39, "Pay the night toll.", 156, 2))],
    191: [("str", T_GOLD + T_NAV,
           "// P2: toll coded below (pay leg gated gold>=2 with deduct loud; insufficient ->94 kept open)\n"),
          ("str", "+ [Deduct 2 Gold Crowns from Belt Pouch.] **Deduct 2 Gold Crowns from Belt Pouch.** -> sect156\n",
           _pay_block(191, "Deduct 2 Gold Crowns from Belt Pouch.", 156, 2))],
    215: [("str", T_GOLD + T_NAV,
           "// P2: toll coded below (pay leg gated gold>=2 with deduct loud; insufficient ->94 kept open)\n"),
          ("str", "+ [Pay the entry toll.] **Pay the entry toll.** -> sect156\n",
           _pay_block(215, "Pay the entry toll.", 156, 2))],
    345: [("str", T_GOLD + T_NAV,
           "// P2: toll coded below (pay leg gated gold>=2 with deduct loud; insufficient ->94 kept open)\n"),
          ("str", "+ [Pay the night toll.] **Pay the night toll.** -> sect156\n",
           _pay_block(345, "Pay the night toll.", 156, 2))],
    94: [("str", T_NAV,
          "// P2: toll coded below (pay leg gated gold>=1 with deduct loud; no-money ->57 kept open)\n"),
         ("str", "+ [You decide it would be best to pay the guard the night toll rather than be turned.] **You decide it would be best to pay the guard the night toll rather than be turned.** -> sect190\n",
          _pay_block(94, "You decide it would be best to pay the guard the night toll rather than be turned.", 190, 1))],
    254: [("str", T_GOLD + T_NAV,
           "// P2: pay coded below (pay leg gated gold>=3 with deduct loud; insufficient ->339 kept open)\n"),
          ("str", "+ [Pay the girl 3 Gold Crowns.] **Pay the girl 3 Gold Crowns.** -> sect200\n",
           _pay_block(254, "Pay the girl 3 Gold Crowns.", 200, 3))],
    317: [("str", T_GOLD + T_ITEM,
           "// P2: pay coded below (pay leg gated gold>=4 with deduct loud per 40Ren=4GC tray print; choose-not ->77 kept open)\n"),
          ("str", "+ [Pay for the ales.] **Pay for the ales.** -> sect154\n",
           _pay_block(317, "Pay for the ales.", 154, 4))],
    303: [_hdr(303, "fare pay-choice coded below (+1GC driver deduct on pay leg; no-money ->39 kept open)"),
          ("str", "+ [Pay the driver 10 Ren (1 Gold Crown) to ride in his wagon to the city's south gate.] **Pay the driver 10 Ren (1 Gold Crown) to ride in his wagon to the city's south gate.** -> sect215\n",
           _pay_block(303, "Pay the driver 10 Ren (1 Gold Crown) to ride in his wagon to the city's south gate.", 215, 1))],
    209: [("str", T_GOLD + T_ITEM,
           "// P2: horseshoe-fix pay coded below (pay-2GC-determine sentence actual-loud, deterministic at entry; route choices kept below)\n"
           + "~ temp paid209 = b29_pay_gold(2)\n"
           + "{\"\"}**Paid {paid209} Gold Crowns. Pouch: {gold}/50 Gold Crowns.**\n")],
    # ---- wager chain A/B/C ----
    62: [("str", T_GOLD + T_ITEM,
          _wager_tunnel(62, "wager stake coded below (stepper tunnel B02 form, stake VAR b29_wager, deduct loud at confirm; correct ->12 pays double, incorrect ->132 loses stake; no-wager/leave choices kept below)")),
         ("str", "+ [You now leave the inn.] **You now leave the inn.** -> sect59\n",
          "+ [You now leave the inn.] **You now leave the inn.** ->\n"
          + "    { b29_wager > 0:\n"
          + "        {\"\"}**Lost wager {b29_wager} Gold Crowns.**\n"
          + "    }\n"
          + "    ~ b29_wager = 0\n"
          + "    -> sect59\n")],
    314: [("str", T_GOLD + T_ITEM,
           _wager_tunnel(314, "wager stake coded below (stepper tunnel B02 form, stake VAR b29_wager, deduct loud at confirm; correct ->12 pays double, incorrect ->132 loses stake; no-wager/leave choices kept below)")),
          ("str", "+ [You now leave the inn.] **You now leave the inn.** -> sect59\n",
           "+ [You now leave the inn.] **You now leave the inn.** ->\n"
           + "    { b29_wager > 0:\n"
           + "        {\"\"}**Lost wager {b29_wager} Gold Crowns.**\n"
           + "    }\n"
           + "    ~ b29_wager = 0\n"
           + "    -> sect59\n")],
    114: [("str", T_GOLD + T_ITEM,
           "// P2: loan coded below (lend-3GC-if-none sentence actual-loud before wager tunnel)\n"
           + "{ gold == 0:\n"
           + "    ~ temp loan114 = b29_gain_gold(3)\n"
           + "    {\"\"}**Loaned {loan114} Gold Crowns (30 Ren lent by Quang). Pouch: {gold}/50 Gold Crowns.**\n"
           + "}\n"
           + _wager_tunnel(114, "wager stake coded below (stepper tunnel B02 form, stake VAR b29_wager, deduct loud at confirm; Gold Box ->320 pays double, Silver/Bronze ->147/5 loses stake; no-wager choice kept; R2: box-decide choices in named wager114_box gather after tunnel return)", box_gather=True))],
    291: [("str", T_GOLD + T_ITEM,
           _wager_tunnel(291, "wager stake coded below (stepper tunnel B02 form, stake VAR b29_wager, deduct loud at confirm, minimum stake 1GC per print; correct ->41 restores stake + adds double, incorrect ->187 loses stake; no-wager choice kept)"))],
    12: [("str", T_GOLD,
          "// P2: wager payout coded below (double-stake add sentence; cap-actual loud; stake cleared)\n"
          + "~ temp win12 = b29_wager * 2\n"
          + "~ temp gain12 = b29_gain_gold(win12)\n"
          + "{\"\"}**Won {gain12} Gold Crowns from your wager. Pouch: {gold}/50 Gold Crowns.**\n"
          + "~ b29_wager = 0\n")],
    320: [("str", T_GOLD + T_ITEM,
           "// P2: wager payout coded below (double-stake add sentence; cap-actual loud; stake cleared)\n"
           + "~ temp win320 = b29_wager * 2\n"
           + "~ temp gain320 = b29_gain_gold(win320)\n"
           + "{\"\"}**Won {gain320} Gold Crowns from your wager. Pouch: {gold}/50 Gold Crowns.**\n"
           + "~ b29_wager = 0\n")],
    41: [("str", T_GOLD + T_ITEM,
          "// P2: wager payout coded below (restore-stake + add-double sentences; cap-actual loud total credit; stake cleared)\n"
          + "~ temp win41w = b29_wager\n"
          + "~ temp win41x = b29_wager * 2\n"
          + "~ temp gain41 = b29_gain_gold(win41w + win41x)\n"
          + "{\"\"}**Restored {win41w} Gold Crowns and won {win41x} Gold Crowns from your wager ({gain41} gained). Pouch: {gold}/50 Gold Crowns.**\n"
          + "~ b29_wager = 0\n")],
    132: [("str", T_GOLD,
           "// P2: wager loss coded below (lose-stake sentence; stake already deducted at entry, loud + cleared, no second deduct)\n"
           + "{ b29_wager > 0:\n"
           + "    {\"\"}**Lost wager {b29_wager} Gold Crowns.**\n"
           + "}\n"
           + "~ b29_wager = 0\n")],
    147: [("str", T_GOLD + T_ITEM,
           "// P2: wager loss coded below (lose-stake sentence; stake already deducted at entry, loud + cleared, no second deduct)\n"
           + "{ b29_wager > 0:\n"
           + "    {\"\"}**Lost wager {b29_wager} Gold Crowns.**\n"
           + "}\n"
           + "~ b29_wager = 0\n")],
    5: [("str", T_GOLD + T_ITEM,
         "// P2: wager loss coded below (lose-stake sentence; stake already deducted at entry, loud + cleared, no second deduct)\n"
         + "{ b29_wager > 0:\n"
         + "    {\"\"}**Lost wager {b29_wager} Gold Crowns.**\n"
         + "}\n"
         + "~ b29_wager = 0\n")],
    187: [_hdr(187, "wager loss coded below (lose-stake at wrong-answer destination; NPC 4Ren token in source is no player pouch leg)"),
          ("regex", r"^\+ \[Wager on Shou Len's second riddle\.\]",
           "// P2: wager loss coded below (stake already deducted at sect291 entry, loud + cleared)\n"
           + "{ b29_wager > 0:\n"
           + "    {\"\"}**Lost wager {b29_wager} Gold Crowns.**\n"
           + "}\n"
           + "~ b29_wager = 0\n"
           + "+ [Wager on Shou Len's second riddle.]")],
    110: [("str", T_GOLD + T_NAV,
           "// P2: wager gate fixed below (have-100Ren = 10GC condition; draft gold>=100 Ren-as-GC corrected to gold>=10; decline ->286 kept open)\n"),
          ("str", "{gold >= 100}", "{gold >= 10}")],
    172: [("str", T_GOLD + T_ITEM,
           "// P2: wager pay coded below (erase-10GC sentence actual-loud)\n"
           + "~ temp paid172 = b29_pay_gold(10)\n"
           + "{\"\"}**Paid {paid172} Gold Crowns. Pouch: {gold}/50 Gold Crowns.**\n")],
    33: [("str", T_GOLD + T_ITEM,
          "// P2: wager pay coded below (erase-10GC sentence actual-loud)\n"
          + "~ temp paid33 = b29_pay_gold(10)\n"
          + "{\"\"}**Paid {paid33} Gold Crowns. Pouch: {gold}/50 Gold Crowns.**\n")],
    15: [("str", T_ITEM,
          "// P2: Samor Queen record coded below (record-as-Special sentence; counted, discard-if-max per no-exemption print)\n"
          + _record_counted(15, "b", "b29_has_samor_queen", "Samor Queen"))],
    # ---- sect220 label digit removal ----
    220: [("str", "+ [After having chosen to go west (section 239).] **After having chosen to go west (section 239).** -> sect332\n",
           "// P2: label digit token removed (number-free label, mechanics unchanged)\n"
           + "+ [After having chosen to go west.] **After having chosen to go west.** -> sect332\n")],
}

# sect15 also is wager-win record (single patch above); remove duplicate key guard below.

# ---- forced meals ----
PATCHES[55] = [("str", T_MEAL + T_ITEM,
                "// P2: forced meal coded below (unless-you-have-a-Meal lose-3 sentence; starve form loud actual); mech-item keyword consumed here\n"
                + _meal_code(55, 3))]
for _sid in (97, 216, 308):
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = [("str", T_MEAL,
                      "// P2: provided meal coded below (eat-provided-meal narrative; no Backpack Meal tick in source, loud FP)\n"
                      + _provided_meal(_sid))]
PATCHES[184] = [("str", T_MEAL,
                 "// P2: provided meal coded below (provided-meal + breakfast narrative, no tick) + nightmare loss coded below (lose-2 sentence, loud + death routing)\n"
                 + _provided_meal(184)
                 + _loss(2))]
PATCHES[299] = [("str", T_MEAL + T_ITEM,
                 "// P2: provided meal coded below (innkeeper meal narrative, no tick) + parcel Meal gain coded below (accept-parcel record-Meal sentence, pack-space partial loud; draft -2 END kept)\n"
                 + _provided_meal(299)
                 + "~ temp mg299 = add_meals_partial(1)\n"
                 + "{\"\"}**Gained {mg299} Meals. Meals: {meals}.**\n")]
PATCHES[347] = [("str", T_MEAL + T_ITEM,
                 "// P2: meal choice coded below (eat-Backpack-Meal guarded vs Kai Hunting forage sentence; temp-mods TODO above preserved for P5)\n"
                 + "+ [Eat a Meal from your Backpack.] **Eat a Meal from your Backpack.** ->\n"
                 + "    ~ temp ate347 = b29_eat_meal()\n"
                 + "    { ate347 == 1:\n"
                 + "        {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
                 + "    }\n"
                 + "    { ate347 == 0:\n"
                 + "        {\"\"}**No Meal to eat.**\n"
                 + "    }\n"
                 + "    -> meal347\n"
                 + "+ [Use your Kai Hunting to forage for a Meal.] **Use your Kai Hunting to forage for a Meal.** ->\n"
                 + "    {\"\"}**Foraged a meal (Kai Hunting).**\n"
                 + "    -> meal347\n"
                 + "- (meal347)\n")]

# ---- Karmo potion shops 38/200/339 (shop tunnel + consume/roll) ----
for _sid in (38, 200, 339):
    assert _sid not in PATCHES, _sid
    _eat = _eat_meal_code(_sid) if _sid == 38 else ""
    _pay200 = ("// R4(B29): entry pay coded below (retrieve-3GC-from-belt-pouch/hand sentence at knot head, actual-loud before shop tunnel; sisters sects38/339 carry no intro amount per source census)\n"
               + "~ temp paid200 = b29_pay_gold(3)\n"
               + "{\"\"}**Paid {paid200} Gold Crowns. Pouch: {gold}/50 Gold Crowns.**\n") if _sid == 200 else ""
    PATCHES[_sid] = [("str", T_GOLD + T_ITEM + T_LINK,
                      ("// P2: Meal consume coded below (retrieve-a-Meal-from-Backpack sentence; guarded, loud)\n" + _eat if _sid == 38 else "")
                      + _pay200
                      + _shop_tunnel(_sid, [("dose", "Laumspur", 5, "b29_laumspur_doses"),
                                            ("dose", "Tazheng", 6, "b29_tazheng_doses"),
                                            ("dose", "Tincture of Sabito Root", 8, "b29_sabito_doses"),
                                            ("dose", "Karmo", 12, "b29_karmo_doses")],
                                     None, "potion shop coded below (buy list per source prices Ren/10; leave flow kept below); 1-link consumed here", karmo=True))]

# ---- sect72 ring + RNT drain-reduce ----
PATCHES[72] = [("regex",
                r"// TODO\(mech-gold\)\n// TODO\(mech-item\)\n// TODO\(hand-rnt\)\n",
                "// P2: FP gold (gold signet-ring scenery, no pouch txn in source)\n"
                + "// P2: Kenga Ring take coded below (record-as-Special + discard-if-max sentences, Eye cannot-discard per print; optional take)\n"
                + _tunnel72_ring()
                + "// P2: Kenga Ring per-drain pick coded in drain readers (sect72 whenever print; no sect72 roll)\n"),
               ("str",
                "~ temp roll = roll_rnt()\n**You pick {roll}.**\n",
                "// P2: draft sect72 entry roll removed (R4: ring picks are per-drain at drain sects)\n")]

# ---- silent band sects with source mods (draft roll blocks corrected) ----
PATCHES[18] = [_hdr(18, "silent RNT bands coded below (GWM-Bow+3 mod per source; draft bare bands corrected)"),
                ("regex", r"(?s)// silent RNT \(boring turn-to, no stakes text\)\n~ temp roll = roll_rnt\(\)\n// silent RNT \(boring turn-to, no stakes text\)\n\{roll <= 6:.*?-> sect219\n\}\n",
                 _rnt_code(18, [(GWMBOW, 3)], [(6, 235), (None, 219)], "GWM-Bow+3"))]
PATCHES[159] = [_hdr(159, "silent RNT bands coded below (GWM-Bow+2 + SunKnight+2 mods per source; draft bare bands corrected)"),
                 ("regex", r"(?s)// silent RNT \(boring turn-to, no stakes text\)\n~ temp roll = roll_rnt\(\)\n// silent RNT \(boring turn-to, no stakes text\)\n\{roll <= 5:.*?-> sect234\n\}\n",
                  _rnt_code(159, [(GWMBOW, 2), (SUNK, 2)], [(5, 66), (None, 234)], "GWM-Bow+2 SunKnight+2"))]
PATCHES[234] = [_hdr(234, "silent RNT bands coded below (GWM-Bow+2 + Defender+2 mods per source; draft bare bands corrected)"),
                 ("regex", r"(?s)// silent RNT \(boring turn-to, no stakes text\)\n~ temp roll = roll_rnt\(\)\n// silent RNT \(boring turn-to, no stakes text\)\n\{roll <= 5:.*?-> sect243\n\}\n",
                  _rnt_code(234, [(GWMBOW, 2), (DEF, 2)], [(5, 131), (None, 243)], "GWM-Bow+2 Defender+2"))]
PATCHES[169] = [_hdr(169, "draft silent RNT bands verified partition-exact at census (bare rolls 0-9, no modifiers in source)"),
                 ("str", T_ITEM, _fp("cloak/boots/backpack narrative at sleep (no item txn in source)"))]

# ---- loud total-loss RNT sects ----
_LOUD_OLD = T_HAND + "~ temp roll = roll_rnt()\n**You pick {roll}.**\n"
PATCHES[37] = [("str", _LOUD_OLD,
                _loud_total(37, [(KSCREEN, -2)], True,
                            "RNT total loss coded below (loud pick retained; 0 counts as 10, Kai-screen -2, floor 0; total = END lost)"))]
PATCHES[81] = [("str", _LOUD_OLD,
                _loud_total(81, [(KSCREEN, -2)], True,
                            "RNT total loss coded below (loud pick retained; 0 counts as 10, Kai-screen -2, floor 0; total = END lost)"))]
PATCHES[117] = [("str", _LOUD_OLD,
                 _loud_total(117, [(KSCREEN, -2)], True,
                             "RNT total loss coded below (loud pick retained; 0 counts as 10, Kai-screen -2, floor 0; total = END lost)"))]
PATCHES[88] = [("str", _LOUD_OLD,
                "// R1(B29): fall loss coded below (deterministic -2 END before the RNT per source fall sentence; death routes before the roll)\n"
                + _loss(2)
                + _loud_total(88, [], True,
                            "RNT picked-number loss coded below (loud pick retained; 0 counts as 10 per print; picked = END lost)", floor0=False))]
PATCHES[323] = [("str", T_ITEM + T_HAND + "~ temp roll = roll_rnt() + 2\n**You pick {roll}.**\n",
                  _loud_total(323, [("pack_used() >= 6", 2)], True,
                              "RNT total loss coded below (loud pick retained; 0 counts as 10, +2 if Backpack 6+ items; draft unconditional +2 corrected)"))]

# ---- backpack-slot sects 57/75 (deterministic lose-one form) ----
for _sid in (57, 75):
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = [("str", T_ITEM + _LOUD_OLD,
                      "// P2: backpack-slot loss coded below (loud pick retained; slot = picked 0=10; deterministic lose-one precedence -- exact chart slot inexpressible in hybrid pack, B16/B27 ruling)\n"
                      + "~ temp roll%d = roll_rnt()\n" % _sid
                      + "{\"\"}**You pick {roll%d}.**\n" % _sid
                      + "~ temp slot%d = roll%d\n" % (_sid, _sid)
                      + "{ slot%d == 0:\n" % _sid
                      + "    ~ slot%d = 10\n" % _sid
                      + "}\n"
                      + "~ temp lost%d = b29_lose_one_pack()\n" % _sid
                      + "{ lost%d == 1:\n" % _sid
                      + "    {\"\"}**Lost {b29_lost_item} (Backpack Item, slot {slot%d}).**\n" % _sid
                      + "}\n"
                      + "{ lost%d == 0:\n" % _sid
                      + "    {\"\"}**No Backpack Item to lose (slot {slot%d}).**\n" % _sid
                      + "}\n")]

# ---- lightning band sects 145/210 ----
def _lightning(sid):
    out = ("// P2: RNT banded loss coded below (loud pick retained; GH -2 mod; bands lose3/5/7, total 9 = death all-END; draft roll>=4-only -5 corrected)\n"
           + "~ temp roll%d = roll_rnt()\n" % sid
           + "{\"\"}**You pick {roll%d}.**\n" % sid
           + "~ temp tot%d = roll%d\n" % (sid, sid)
           + "{ %s:\n" % GH
           + "    ~ tot%d = tot%d - 2\n" % (sid, sid)
           + "}\n"
           + "~ temp loss%d = 3\n" % sid
           + "{ tot%d >= 4 and tot%d <= 6:\n" % (sid, sid)
           + "    ~ loss%d = 5\n" % sid
           + "}\n"
           + "{ tot%d >= 7 and tot%d <= 8:\n" % (sid, sid)
           + "    ~ loss%d = 7\n" % sid
           + "}\n"
           + "{ tot%d >= 9:\n" % sid
           + "    ~ loss%d = lw_end\n" % sid
           + "}\n"
           + "~ lw_end = lw_end - loss%d\n" % sid
           + "~ check_death()\n"
           + "{lw_dead:\n"
           + "    -> game_over\n"
           + "}\n"
           + "{lw_dead == 0:\n"
           + "    {\"\"}**Lost {loss%d} ENDURANCE. (END: {lw_end})**\n" % sid
           + "}\n")
    return out


for _sid in (145, 210):
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = [("regex", r"(?s)// TODO\(hand-rnt\)\n.*?-> sect162\n",
                      _lightning(_sid) + "-> sect162\n")]

# ---- hand band sects (draft total-choice legs gated by silent roll) ----
def _hand_band(sid, mods, lo_tgt, lo_lim, hi_tgt):
    code = ("// P2: RNT total coded below (silent roll + mods; draft total-choice legs gated by roll bands below)\n"
            + "~ temp roll%d = roll_rnt()\n" % sid)
    for cond, delta in mods:
        sign = "+" if delta >= 0 else "-"
        code += ("{ %s:\n" % cond
                 + "    ~ roll%d = roll%d %s %d\n" % (sid, sid, sign, abs(delta))
                 + "}\n")
    return [("str", T_HAND, code),
            _gate(lo_tgt, "roll%d <= %d" % (sid, lo_lim)),
            _gate(hi_tgt, "roll%d >= %d" % (sid, lo_lim + 1))]


PATCHES[91] = _hand_band(91, [(GWMBOW, 3)], 331, 5, 134)
PATCHES[189] = _hand_band(189, [(GWMBOW, 5)], 121, 5, 198)
PATCHES[211] = _hand_band(211, [(GWMBOW, 5)], 307, 5, 23)
PATCHES[228] = _hand_band(228, [(GH, 2)], 35, 4, 182)
PATCHES[290] = _hand_band(290, [(GH, 3), ("lw_end <= 20", -1)], 206, 4, 129)
PATCHES[333] = _hand_band(333, [(GWMBOW, 5)], 109, 4, 217)
PATCHES[120] = [("str", T_HAND,
                 "// P2: RNT total coded below (silent roll + GH+3 mod; Magi-Magic leg ->281 gated discipline, draft total-choice legs gated by roll bands below)\n"
                 + "~ temp roll120 = roll_rnt()\n"
                 + "{ %s:\n" % GH
                 + "    ~ roll120 = roll120 + 3\n"
                 + "}\n"),
                _gate(281, MAGI),
                _gate(306, "roll120 <= 5"),
                _gate(6, "roll120 >= 6")]

# ---- sect100 Kai-blast pick (P5-owned combat form; FP consume) ----
PATCHES[100] = [("str", T_HAND,
                 _fp("Kai-blast RNT pick is a P5-owned combat-damage form (optional discipline use at combat entry; no P2 sect-flow roll coded)")),
                ("str", T_IMMUNE,
                 _fp("immunity verified (immune_mb=1 at this call per P1 draft census; form is P5-owned; temp-mods TODO above preserved for P5)"))]

# ---- gate sects carrying a mech-item TODO (combined) ----
PATCHES[16] = _gate_todo_patch(16, T_ITEM, [(282, TELE + " and " + SUNK)],
                               "compound discipline+rank gate")
PATCHES[69] = _gate_todo_patch(69, T_ITEM, [(25, KSCREEN)], "discipline gate")
PATCHES[166] = _gate_todo_patch(166, T_ITEM, [(79, KAICH + " and " + SUNT)],
                                "compound discipline+rank gate")
PATCHES[196] = _gate_todo_patch(196, T_ITEM, [(122, ELEM + " and " + GUA)],
                                "compound discipline+rank gate")
PATCHES[261] = _gate_todo_patch(261, T_ITEM, [(122, ELEM + " and " + GUA)],
                                "compound discipline+rank gate")
PATCHES[272] = _gate_todo_patch(272, T_ITEM, [(79, KAICH + " and " + SUNT)],
                                "compound discipline+rank gate (draft -2 END kept)")
PATCHES[273] = _gate_todo_patch(273, T_ITEM, [(25, KSCREEN)], "discipline gate")
PATCHES[326] = _gate_todo_patch(326, T_ITEM, [(214, GP + " and " + SEN)],
                                "compound discipline+rank gate")
PATCHES[263] = _gate_todo_patch(263, T_ITEM, [(249, MAGI), (197, KAICH)],
                                "discipline gates (Bow leg ->301 kept open for P4)")
PATCHES[127] = [("str", T_GOLD + T_ITEM,
                 _fp("gold-leaf/waistcoat scenery narrative (no pouch/item txn in source x2)"))]
PATCHES[188] = [("str", T_ITEM,
                 "// P2: Kirusami erase coded below (erase-from-Action-Chart sentence after gate use; guarded, loud)\n"
                 + "{ b29_has_kirusami == 1:\n"
                 + "    ~ b29_has_kirusami = 0\n"
                 + "    {\"\"}**Lost Kirusami (Weapon).**\n"
                 + "}\n"
                 + "{ b29_has_kirusami == 0:\n"
                 + "    {\"\"}**No Kirusami to lose.**\n"
                 + "}\n")]
PATCHES[300] = [("str", T_ITEM,
                 _fp("narrative keyword only (no player item txn in source)")),
                ("str", T_GOLD,
                 _fp("gold-word keyword narrative: robe trim scenery (no pouch txn in source)"))]

# ---- nav item gates ----
PATCHES[35] = [("str", T_NAV,
                "// P2: item gate coded below (Tazheng leg ->84 gated doses>0; not-possess ->253 kept open; draft -4 END kept)\n"),
               _gate(84, "b29_tazheng_doses > 0")]
PATCHES[160] = [("str", T_NAV,
                 "// P2: item gate coded below (Kirusami leg ->188 gated held; not-possess ->89 kept open)\n"),
                _gate(188, "b29_has_kirusami == 1")]

# ---- immunity FP (sect100 handled above) ----
for _sid in (121, 256):
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = [("str", T_IMMUNE,
                      _fp("immunity verified (immune_mb=0 at this call per P1 draft census; form is P5-owned; temp-mods TODO preserved for P5)"))]

# ---- mech x12 deterministic gains/losses (no TODO anchors) ----
def _mech_patch(sid, anchor, code):
    return [_hdr(sid, "deterministic mech coded below (see code; loud + death routing where loss)"),
            ("str", anchor, code + anchor)]


PATCHES[86] = _mech_patch(86, "-> sect10\n", _drain(86, 5))
PATCHES[42] = [_hdr(42, "conditional drain coded below (draft unconditional -4 corrected to Kai-screen-cap/Ring form)"),
               ("regex",
                r"~ lw_end = lw_end - 4\n~ check_death\(\)\n\{lw_dead:\n    -> game_over\n\}\n",
                _drain(42, 4))]
PATCHES[136] = [_hdr(136, "conditional drain coded below (Eye drain 3; Kai-screen-cap/Ring form)"),
                ("str", T_LINK, _fp("conditional drain coded below; 1-link consumed here")),
                ("str", "-> sect294\n", _drain(136, 3) + "-> sect294\n")]
PATCHES[151] = [_hdr(151, "conditional drain coded below (Eye drain 6; Kai-screen-cap/Ring form)"),
                ("str", T_LINK, _fp("conditional drain coded below; 1-link consumed here")),
                ("str", "-> sect309\n", _drain(151, 6) + "-> sect309\n")]
PATCHES[29] = [("str", T_LINK, _fp("conditional drain coded below (draft unconditional -5 corrected to Kai-screen-cap/Ring form); 1-link consumed here")),
               ("regex",
                r"~ lw_end = lw_end - 5\n~ check_death\(\)\n\{lw_dead:\n    -> game_over\n\}\n",
                _drain(29, 5))]
PATCHES[61] = [("str", T_LINK, _fp("full-restore gain coded below (fully-restored sentence); 1-link consumed here")),
               ("str", "-> sect102\n",
                "// P2: full-restore gain coded below (restore-all-lost sentence, to starting total)\n"
                + _gain_full(61) + "-> sect102\n")]
PATCHES[134] = _mech_patch(134, "-> sect10\n", _drain(134, 5))
PATCHES[236] = _mech_patch(236, "-> sect10\n", _drain(236, 5))
PATCHES[287] = _mech_patch(287, "-> sect10\n", _drain(287, 5))
PATCHES[340] = _mech_patch(340, "-> sect100\n", _drain(340, 2))
PATCHES[240] = _mech_patch(240, "-> sect151\n", _gain(240, 1))
PATCHES[305] = _mech_patch(305, "-> sect145\n", _gain(305, 10))
PATCHES[223] = _mech_patch(223, "-> sect133\n", _gain(223, 3))
PATCHES[260] = _mech_patch(
    260,
    "+ [Leave the cabin and investigate what made the loud shriek.] **Leave the cabin and investigate what made the loud shriek.** -> sect9\n",
    _drain(260, 4))
PATCHES[322] = _mech_patch(
    322,
    "+ [Enter and follow Maoshen Avenue towards the north.] **Enter and follow Maoshen Avenue towards the north.** -> sect185\n",
    _gain(322, 1))
PATCHES[337] = _mech_patch(
    337,
    "+ [Enter and follow Maoshen Avenue towards the north.] **Enter and follow Maoshen Avenue towards the north.** -> sect185\n",
    _gain(337, 1))
PATCHES[179] = [_hdr(179, "conditional gains coded below (restore-3 if END below starting total; restore-5 if tea cooled via GP+SunThane leg sect144->52) + Samor Queen item gate ->128 coded below (not-possess ->225 kept open)"),
                ("str",
                 "+ [The Samor Queen.] **The Samor Queen.** -> sect128\n",
                 "{ lw_end < lw_end_max:\n"
                 + "    ~ temp bef179a = lw_end\n"
                 + "    ~ lw_end = lw_end + 3\n"
                 + "    { lw_end > lw_end_max:\n"
                 + "        ~ lw_end = lw_end_max\n"
                 + "    }\n"
                 + "    {\"\"}**Restored {lw_end - bef179a} ENDURANCE. (END: {lw_end})**\n"
                 + "}\n"
                 + "{ %s and %s:\n" % (GP, SUNT)
                 + "    ~ temp bef179b = lw_end\n"
                 + "    ~ lw_end = lw_end + 5\n"
                 + "    { lw_end > lw_end_max:\n"
                 + "        ~ lw_end = lw_end_max\n"
                 + "    }\n"
                 + "    {\"\"}**Restored {lw_end - bef179b} ENDURANCE. (END: {lw_end})**\n"
                 + "}\n"
                 + "+ [The Samor Queen.] **The Samor Queen.** -> sect128\n"),
                _gate(128, "b29_has_samor_queen == 1")]

# ---- discipline/rank/item wish gates (simple + compound) ----
_GATE_ONLY = {
    3: ([(252, MAGI + " and " + GT)], "compound discipline+rank gate (Grand Thane print)"),
    8: ([(22, ANIMAL)], "discipline gate"),
    25: ([(51, EQ12), (319, GT)], "rank partition gates (SunThane ==12 / GrandThane legs; neither ->2 kept open)"),
    47: ([(178, MAGI), (96, KAICH)], "discipline gates"),
    56: ([(233, ANIMAL + " and " + EQ12)], "compound discipline+rank gate (SunThane-alone ==12 per no-or-higher print; Bow leg ->115 kept open for P4, Kai Weapon wish leg ->194 kept open)"),
    58: ([(322, ASSIM)], "discipline gate"),
    74: ([(24, MAGI)], "discipline gate"),
    85: ([(61, KSCREEN + " and " + GT)], "compound discipline+rank gate (Grand Thane print)"),
    90: ([(61, KSCREEN + " and " + GT)], "compound discipline+rank gate (Grand Thane print)"),
    102: ([(298, KSURGE)], "discipline gate"),
    103: ([(268, ANIMAL + " and " + GT)], "compound discipline+rank gate (Grand Thane print; Bow leg ->211 kept open for P4)"),
    106: ([(275, KSCREEN)], "discipline gate"),
    137: ([(324, ANIMAL + " and " + SUNT)], "compound discipline+rank gate (or-higher print)"),
    138: ([(269, KSCREEN)], "discipline gate"),
    144: ([(52, GP + " and " + SUNT)], "compound discipline+rank gate (or-higher print)"),
    153: ([(24, MAGI)], "discipline gate (Bow leg ->74 kept open for P4)"),
    156: ([(255, ASSIM)], "discipline gate"),
    165: ([(31, ASSIM + " and " + GUA)], "compound discipline+rank gate (or-higher print; Bow leg ->91 kept open for P4)"),
    181: ([(92, ELEM), (14, KAICH + " and " + SUNK)], "discipline gates + compound discipline+rank gate"),
    237: ([(85, ANIMAL)], "discipline gate"),
    238: ([(78, MAGI), (170, KAICH + " and " + SUNK)], "discipline gates + compound discipline+rank gate"),
    243: ([(61, KSCREEN + " and " + GT)], "compound discipline+rank gate (Grand Thane print; R1 identical form sects85/90/313)"),
    250: ([(80, GNEX + " and " + GT), (173, MAGI), (271, KAICH)], "compound discipline+rank gate (Grand Thane print) + discipline gates (Bow leg ->18 kept open for P4)"),
    252: ([(92, ELEM), (14, KAICH + " and " + SUNK)], "discipline gates + compound discipline+rank gate"),
    264: ([(92, ELEM), (14, KAICH + " and " + SUNK)], "discipline gates + compound discipline+rank gate"),
    269: ([(67, EQ12), (305, GT)], "rank partition gates (SunThane ==12 / GrandThane legs; neither ->348 kept open)"),
    293: ([(311, MAGI), (164, KSURGE), (63, GNEX + " and " + GT)], "discipline gates + compound discipline+rank gate (Grand Thane print)"),
    294: ([(226, GH)], "discipline gate"),
    295: ([(19, DELIV + " and " + SUNK)], "compound discipline+rank gate (or-higher print)"),
    298: ([(70, SUNL)], "rank gate (or-higher print)"),
    302: ([(278, GH + " and " + SUNL)], "compound discipline+rank gate (or-higher print)"),
    310: ([(22, ANIMAL)], "discipline gate"),
    313: ([(61, KSCREEN + " and " + GT)], "compound discipline+rank gate (Grand Thane print)"),
    334: ([(167, KAICH + " and " + SUNT), (232, "b29_sabito_doses > 0")],
          "compound discipline+rank gate (or-higher print) + item gate (Sabito leg; neither ->323 kept open)"),
    130: ([(321, "b29_has_kirusami == 1")], "item gate (Kirusami leg; complement kept open)"),
    140: ([(342, "b29_has_kirusami == 1")], "item gate (Kirusami leg; complement kept open)"),
    155: ([(231, "b29_has_consulate_pass == 1")], "item gate (Consulate Pass leg; complement kept open)"),
    212: ([(231, "b29_has_consulate_pass == 1")], "item gate (Consulate Pass leg; complement kept open)"),
    289: ([(231, "b29_has_consulate_pass == 1")], "item gate (Consulate Pass leg; complement kept open)"),
}
for _sid, (_pairs, _note) in _GATE_ONLY.items():
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = _gate_patch(_sid, _pairs, _note)

# GATE_ALL for source token asserts (sect -> pairs).
GATE_ALL = {}
for _sid, (_pairs, _note) in _GATE_ONLY.items():
    GATE_ALL[_sid] = _pairs
GATE_ALL.update({
    1: [(166, ELEM + " and " + GUA)],
    16: [(282, TELE + " and " + SUNK)],
    35: [(84, "b29_tazheng_doses > 0")],
    69: [(25, KSCREEN)],
    120: [(281, MAGI)],
    160: [(188, "b29_has_kirusami == 1")],
    166: [(79, KAICH + " and " + SUNT)],
    179: [(128, "b29_has_samor_queen == 1")],
    196: [(122, ELEM + " and " + GUA)],
    261: [(122, ELEM + " and " + GUA)],
    263: [(249, MAGI), (197, KAICH)],
    272: [(79, KAICH + " and " + SUNT)],
    273: [(25, KSCREEN)],
    326: [(214, GP + " and " + SEN)],
})

# ---- 1-link FP families ----
_LINK_FP_LOSS = {53: 3, 67: 1, 129: 1, 206: 3, 282: 1, 331: 3}
for _sid, _n in _LINK_FP_LOSS.items():
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = [("str", T_LINK, "// P2: FP (draft -%d END already coded and kept); 1-link consumed here\n" % _n)]

for _sid in (26, 49, 50, 167):
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = [("str", T_LINK, _fp("unconditional narrative link in source (no printed possession/transaction condition); single forward exit kept; 1-link consumed here"))]

# R1(B29): sect119 transmutation (after the sect342 Kluz fight,
# before the ->228 link; sect119 itself is noncombat). Guarded on
# holding the Kirusami (a later sect125 take stays unenhanced).
PATCHES[119] = [("str", T_LINK,
                 "// P2: FP (unconditional narrative link in source; single forward exit kept; 1-link consumed here)\n"
                 + "// R1(B29): Kirusami enhancement coded below (transmutation sentence; P5 clone readers x3/cost-4)\n"
                 + "{ b29_has_kirusami == 1:\n"
                 + "    ~ b29_kirusami_enhanced = 1\n"
                 + "    {\"\"}**Kirusami enhanced.**\n"
                 + "}\n"
                 + "{ b29_has_kirusami == 0:\n"
                 + "    {\"\"}**No Kirusami to enhance.**\n"
                 + "}\n")]

# ---- mech-item FP families (narrative-only keyword sects) ----
_ITEM_FP = {
    30: "NPC provisions narrative (no player item txn)",
    65: "ranged-attack narrative (bow firing spend is P4-owned; no P2 item txn)",
    133: "narrative keyword only (no player item txn in source)",
    149: "narrative keyword only (no player item txn in source)",
    175: "inn narrative (no player item txn)",
    183: "dressing/checking narrative (no player item txn)",
    190: "narrative keyword only (no player item txn in source)",
    202: "narrative keyword only (no player item txn in source)",
    203: "narrative keyword only (no player item txn in source)",
    213: "narrative keyword only (no player item txn in source)",
    219: "enemy bow-drop narrative (possession retained at P2; drop/firing forms P4/P5-owned)",
    270: "bowed-heads word narrative (no player item txn)",
    276: "narrative keyword only (no player item txn in source)",
    312: "narrative keyword only (no player item txn in source)",
    338: "narrative keyword only (no player item txn in source)",
}
for _sid in (135, 297):
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = [("str", T_ITEM,
                      "// P2: full-restore gain coded below (good-night-rest restore-all sentence, to starting total; re-equip narrative no item txn)\n"),
                     ("str", "+ [Stop and investigate what has just happened to Kenga.] **Stop and investigate what has just happened to Kenga.** -> sect54\n",
                      "// P2: full-restore gain coded below (restore-all-lost sentence)\n"
                      + _gain_full(_sid)
                      + "+ [Stop and investigate what has just happened to Kenga.] **Stop and investigate what has just happened to Kenga.** -> sect54\n")]
for _sid, _why in _ITEM_FP.items():
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = [("str", T_ITEM, _fp(_why))]

# ---- mech-gold FP families (scenery / undisturbed contents) ----
_GOLD_FP = {
    247: "gold-word keyword narrative: port emblem scenery (no pouch txn in source)",
    267: "gold-word keyword narrative: plated necklace scenery, little monetary value (no pouch txn)",
}
for _sid, _why in _GOLD_FP.items():
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = [("str", T_GOLD, _fp(_why))]
PATCHES[329] = [("str", T_GOLD + T_LINK,
                 _fp("sack contents left undisturbed per source (1000Ren/100GC print is tag scenery, no pouch txn); 1-link consumed here"))]

# ---- evade-deferred FP family (P5-owned handoffs, verified noncombat) ----
for _sid in EXPECTED_EVDEFER:
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = [("str", T_EVADE,
                      _fp("evade-deferred verified (evade narrative at noncombat choice; no combat() here; P5 handoff)"))]

# readability splits: filled from post-coding wrapped census (see main).
SPLIT_TARGETS = {
    1: [4, 9, 15], 36: [6], 38: [3], 55: [4], 65: [7], 79: [3],
    106: [4], 107: [6, 11], 114: [5, 15], 123: [3], 128: [12],
    135: [3], 171: [5], 184: [3], 196: [9], 200: [3], 203: [7, 13],
    252: [4], 261: [11], 270: [10], 276: [4], 297: [3], 312: [4],
    339: [4], 349: [11], 350: [5, 12],
}


def split_pass(errors):
    """Split long sects into pages (cut block per sid, B28 P2 pattern)."""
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
    (18, "roll18 + 3"), (159, "roll159 + 2"), (234, "roll234 + 2"),
    (91, "roll91 + 3"), (189, "roll189 + 5"), (290, "roll290 - 1"),
    (37, "loss37 < 0"), (323, "loss323 + 2"), (145, "loss145 = 7"),
    (57, "b29_lose_one_pack()"), (75, "slot75"),
    (72, "per-drain pick"), (72, "take72)"), (72, "draft sect72 entry roll removed"),
    (200, "paid200 = b29_pay_gold(3)"), (86, "rring86 = roll_rnt()"),
    (186, "b29_laumspur_doses > 0 or pack_used() < pack_cap"),
    (288, "b29_laumspur_doses > 0 or pack_used() < pack_cap"),
    (344, "b29_has_quiver == 1 and b29_arrows < 12"),
    (62, "Lost wager {b29_wager} Gold Crowns"), (314, "Lost wager {b29_wager} Gold Crowns"),
    (55, "b29_require_meal(3)"), (347, "b29_eat_meal()"),
    (13, "shop13)"), (13, "b29_pay_gold(2)"), (71, "shop71)"),
    (105, "b29_sell_one_dose()"), (105, "b29_gain_gold(20)"),
    (199, "take199)"), (176, "take176)"), (344, "take344)"),
    (62, "wager62)"), (291, "b29_wager"), (12, "win12 = b29_wager * 2"),
    (41, "win41w + win41x"), (110, "gold >= 10"),
    (39, "paid39 = b29_pay_gold(2)"), (94, "paid94 = b29_pay_gold(1)"),
    (254, "paid254 = b29_pay_gold(3)"),
    (15, "b29_has_samor_queen = 1"), (128, "b29_has_wardstone = 1"),
    (192, "b29_has_eye = 1"), (125, "b29_has_kirusami = 1"),
    (1, "b29_has_tracker_gem = 1"), (1, "b29_is_guardian() == 1"),
    (25, "b29_rank_level == 12"), (56, "b29_rank_level == 12"),
    (334, "b29_sabito_doses > 0"), (35, "b29_tazheng_doses > 0"),
    (86, "drain86 = 5"), (179, "bef179a"), (305, "lw_end + 10"),
    (220, "chosen to go west.]"),
    (38, "roll38 = roll_rnt()"), (185, "b29_karmo_doses - 1"),
    (88, "Lost 2 ENDURANCE"), (119, "b29_kirusami_enhanced = 1"),
    (243, "b29_has_gm(KaiScreen) == 1 and b29_is_grand_thane() == 1"),
    (38, "[Drink Karmo.]"), (185, "(karmo_drink185)"), (200, "(karmo_drink200)"),
    (339, "(karmo_drink339)"), (13, "b29_shop13_page == 1"), (45, "b29_shop45_page == 1"),
    (245, "b29_shop245_page == 1"), (38, "b29_karmo_active = 1"),
    (13, "(shop13_exit)"), (45, "(shop45_exit)"), (245, "(shop245_exit)"),
    (13, "b29_shop13_page == 1 and pack_used() > meals"),
    (45, "b29_shop45_page == 1 and pack_used() > meals"),
    (245, "b29_shop245_page == 1 and pack_used() > meals"),
    (114, "(wager114_box)"),
    (46, "drain46 = 3"), (22, "loss22 = 0"),
    (136, "drain136 = 3"), (151, "drain151 = 6"), (42, "drain42 = 4"),
    (29, "drain29 = 5"), (61, "bef61"), (135, "bef135"), (297, "bef297"),
)


def _source_dir(errors):
    import json
    import os
    try:
        cfg = json.loads(read_text(str(BOOK29 / "book.json")))
        materials = Path(os.environ.get("LONEWOLF_MATERIALS")
                         or BOOK29.parent / "Materials")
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
    """Fail-loud B29 source census for P2-owned figures (tokens/digits)."""
    src = _source_dir(errors)
    if src is None:
        return
    plain = {sid: _plain_maintext(src, sid).lower() for sid in range(1, 351)}
    # RNT26 set == pick-a-number / random-number census.
    rnt = sorted(s for s, p in plain.items()
                 if "pick a number" in p or "random number" in p)
    if rnt != EXPECTED_RNT26:
        errors.append(f"source RNT26 mismatch: got {rnt} want {EXPECTED_RNT26}")
    # RNT mod patterns per sect.
    for sid, pats in EXPECTED_MOD_PATTERNS.items():
        for pat in pats:
            if not re.search(pat, plain[sid]):
                errors.append(f"sect{sid} source RNT mod pattern missing: {pat}")
    # R1: sect88 deterministic fall loss precedes the RNT pick.
    _m88 = re.search(r"lose 2 endurance", plain[88])
    _r88 = re.search(r"pick a number", plain[88])
    if not (_m88 and _r88 and _m88.start() < _r88.start()):
        errors.append("sect88 source order drift (want lose-2 before RNT pick)")
    # Slot sects 57/75 tokens.
    for sid in (57, 75):
        if "numbered 1" not in plain[sid] or "first item" not in plain[sid]:
            errors.append(f"sect{sid} source slot census mismatch")
    # Meals: sect55 lose-3 conditional; provided-meal forms; 184 lose-2; 299 parcel; 347 forage.
    if not re.search(r"unless you have a meal[^.]*lose 3 endurance", plain[55]):
        errors.append("sect55 source meal census mismatch")
    if "eat your meal" not in plain[97]:
        errors.append("sect97 source provided-meal census mismatch")
    if "provide everyone with a meal" not in plain[216] \
            or "provide everyone with a meal" not in plain[308]:
        errors.append("sect216/308 source provided-meal census mismatch")
    if not re.search(r"lose 2 endurance", plain[184]):
        errors.append("sect184 source lose-2 census mismatch")
    if "record it on your action chart as a meal" not in plain[299]:
        errors.append("sect299 source parcel census mismatch")
    if "kai hunting" not in plain[347] or "forage" not in plain[347]:
        errors.append("sect347 source forage census mismatch")
    # GH x meal-word intersection x0 (P1 census, re-asserted fail-loud).
    gh_sects = sorted(s for s, p in plain.items() if "huntmastery" in p)
    meal_sects = sorted(s for s, p in plain.items()
                        if re.search(r"\bmeal\b|\beat\b|\bate\b", p))
    if set(gh_sects) & set(meal_sects):
        errors.append(f"GH x meal-word intersection nonzero: {sorted(set(gh_sects) & set(meal_sects))}")
    # Eye drains (non-combat P2 set) + Kai-screen cap print sect192.
    for sid, n in EXPECTED_DRAIN.items():
        if not re.search(r"(drain|drains you of|drained you of|lose) %d" % n, plain[sid]):
            errors.append(f"sect{sid} source drain digit {n} missing")
    if "kai-screen" not in plain[192] or "limited to only 1" not in plain[192]:
        errors.append("sect192 source Kai-screen drain-cap census mismatch")
    if "cannot discard the eye" not in plain[72]:
        errors.append("sect72 source Eye cannot-discard census mismatch")
    # Deterministic gains mech set.
    gain_pats = {179: [r"restore 3 points", r"restore 5 endurance"],
                 223: [r"restore 3"],
                 240: [r"restore 1 endurance"],
                 305: [r"restore 10 endurance"],
                 322: [r"restore 1 endurance"],
                 337: [r"restore 1 endurance"],
                 186: [r"restores 8 endurance"],
                 288: [r"restores 5 endurance"]}
    for sid, pats in gain_pats.items():
        for pat in pats:
            if not re.search(pat, plain[sid]):
                errors.append(f"sect{sid} source gain pattern missing: {pat}")
    # Gate-token census: each gated sect source carries its
    # discipline/item/rank tokens (full table asserted via ops below).
    disc_tok = {"GrandWeaponmastery": "grand weaponmastery",
                "AnimalMastery": "animal mastery",
                "Deliverance": "deliverance",
                "Assimilance": "assimilance",
                "GrandHuntmastery": "grand huntmastery",
                "GrandPathsmanship": "grand pathsmanship",
                "KaiSurge": "kai-surge",
                "KaiScreen": "kai-screen",
                "GrandNexus": "grand nexus",
                "Telegnosis": "telegnosis",
                "MagiMagic": "magi-magic",
                "KaiAlchemy": "kai-alchemy",
                "Astrology": "astrology",
                "Herbmastery": "herbmastery",
                "Elementalism": "elementalism",
                "Bardsmanship": "bardsmanship"}
    rank_tok = [("b29_is_superior", "superior"), ("b29_is_sentinel", "sentinel"),
                ("b29_is_defender", "defender"), ("b29_is_guardian", "guardian"),
                ("b29_is_sun_knight", "sun knight"), ("b29_is_sun_lord", "sun lord"),
                ("b29_is_sun_thane", "sun thane"), ("b29_is_grand_thane", "grand thane"),
                ("b29_rank_level == 12", "sun thane")]
    item_tok = [("b29_tazheng_doses", "tazheng"),
                ("b29_sabito_doses", "sabito"),
                ("b29_has_kirusami", "kirusami"),
                ("b29_has_consulate_pass", "consulate"),
                ("b29_has_samor_queen", "samor queen")]
    for sid, pairs in GATE_ALL.items():
        for _tgt, cond in pairs:
            for dname, tok in disc_tok.items():
                if dname in cond and tok not in plain[sid]:
                    errors.append(f"sect{sid} source gate discipline token missing: {tok}")
            for frag, tok in rank_tok:
                if frag in cond and tok not in plain[sid]:
                    errors.append(f"sect{sid} source gate rank token missing: {tok}")
            for frag, tok in item_tok:
                if frag in cond and tok not in plain[sid]:
                    errors.append(f"sect{sid} source gate item token missing: {tok}")
    # Economy figures: equipmnt conversion + cap tokens.
    eq = read_text(str(src / "equipmnt.htm")).lower()
    eq = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", eq))
    for tok in ("500 ren", "50 gold crowns", "10 ren"):
        if tok not in eq:
            errors.append(f"equipmnt source token missing: {tok}")
    # Shop Ren-price spot census (amounts per sect from source lists).
    shop_ren = {13: ["20", "30", "40", "50"], 38: ["50", "60", "80", "120"],
                43: ["40", "50", "60", "100"], 45: ["20", "30", "40", "60"],
                71: ["80", "200", "10", "50", "100"], 73: ["10", "20", "30", "40", "50"],
                105: ["40", "50", "60"],
                124: ["80", "200", "10", "50", "100"],
                171: ["10", "20", "30", "40"], 185: ["20", "40", "50", "60", "100"],
                200: ["50", "60", "80", "120"], 245: ["20", "30", "40", "50"],
                258: ["40", "50"], 325: ["10", "50", "80", "100", "200"],
                336: ["60"], 339: ["50", "60", "80", "120"]}
    for sid, amts in shop_ren.items():
        got = re.findall(r"([\d,]+) ren", plain[sid])
        got = [g.replace(",", "") for g in got]
        for a in amts:
            if a not in got:
                errors.append(f"sect{sid} source Ren price {a} missing (got {got})")
    # Wager figures.
    if "double" not in plain[62] or "deduct" not in plain[62]:
        errors.append("sect62 source wager census mismatch")
    if "double" not in plain[12]:
        errors.append("sect12 source wager payout census mismatch")
    if "restore" not in plain[41] or "twice" not in plain[41]:
        errors.append("sect41 source wager payout census mismatch")
    if not re.search(r"minimum bet of 1 gold crown", plain[291]):
        errors.append("sect291 source min-bet census mismatch")
    if "30 ren" not in plain[114] or "double" not in plain[114]:
        errors.append("sect114 source loan/wager census mismatch")
    if not re.search(r"retrieve 3 gold crowns from your belt pouch", plain[200]):
        errors.append("sect200 source entry-pay census mismatch")
    if "100 ren" not in plain[110] or "10 gold crowns" not in plain[110]:
        errors.append("sect110 source wager-condition census mismatch")
    if "erase 10 gold crowns" not in plain[172] or "erase 10 gold crowns" not in plain[33]:
        errors.append("sect172/33 source pay-10 census mismatch")
    if "200 ren" not in plain[241] and "20 gold crowns" not in plain[241]:
        errors.append("sect241 source Wardstone price census mismatch")
    # Item-record prints.
    item_pats = {1: [r"tracker-gem[^.]*special item"],
                 15: [r"samor queen[^.]*special item"],
                 36: [r"consulate[^.]*special item|pass[^.]*special item"],
                 192: [r"eye of agarash is a special item"],
                 125: [r"kirusami is a special item",
                       r"recorded in the weapons section"],
                 344: [r"quiver[^.]*12 arrows|maximum of 12 arrows"],
                 226: [r"alether"],
                 350: [r"give him the eye of agarash"]}
    for sid, pats in item_pats.items():
        for pat in pats:
            if not re.search(pat, plain[sid]):
                errors.append(f"sect{sid} source item pattern missing: {pat}")
    print(f"p2: source census RNT={len(rnt)} drains={len(EXPECTED_DRAIN)} "
          f"gates={len(GATE_ALL)} shops={len(shop_ren)}")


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
        if hand != EXPECTED_HAND:
            errors.append(f"fresh hand-rnt mismatch: got {hand} want {EXPECTED_HAND}")
        evd = sorted(s for s, k in knots.items() if "// TODO(evade-deferred)" in k)
        if evd != EXPECTED_EVDEFER:
            errors.append(f"fresh evade-deferred mismatch: got {evd} want {EXPECTED_EVDEFER}")
        imm = sorted(s for s, k in knots.items() if "// TODO(immunity)" in k)
        if imm != EXPECTED_IMMUNE:
            errors.append(f"fresh immunity mismatch: got {imm} want {EXPECTED_IMMUNE}")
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
        print(f"p2: fresh-draft census hand={len(EXPECTED_HAND)} draft-bands={len(EXPECTED_DRAFT_BANDS)}")
    else:
        # Post-coding stage: only temp-mods TODOs may remain.
        counts = todo_counts(FULL, CHUNKS)
        bad = {k: v for k, v in counts.items() if k != "temp-mods"}
        if bad:
            errors.append(f"coded-stage TODO residue (want temp-mods only): {bad}")
        print(f"p2: coded-stage census TODO={dict(sorted(counts.items()))}")
    # Never touch temp-mods TODO lines/sects' combat coding.
    for sid in EXPECTED_TEMP:
        if sid in PATCHES:
            for op in PATCHES[sid]:
                if isinstance(op, (tuple, list)) and len(op) > 1 \
                        and isinstance(op[1], str) and "temp-mods" in op[1]:
                    errors.append(f"sect{sid} patch op touches temp-mods TODO (P5-owned)")


def _r1_rename_pass(errors):
    # R1(B29): ambiguous positive labels named by cond discipline
    # (B28 _r1_rename_pass form; paired-side validation, bold-count
    # ==1 both sides, unmapped cond = error, <=85). Scoped to the
    # R1-censused sects only; OK classes (bare Do-not / possess /
    # complements) untouched. Idempotent: renamed legs no longer
    # match, count 0 allowed on rerun.
    use_map = (("b29_has_gm(MagiMagic) == 1", "Magi-magic"),
               ("b29_has_gm(KaiAlchemy) == 1", "Kai-alchemy"),
               ("b29_has_gm(KaiSurge) == 1", "Kai-surge"),
               ("b29_has_gm(GrandNexus) == 1", "Grand Nexus"))
    ambig = re.compile(r"^\+\s*\{([^}]*)\}\s*\[(Use it(?: \(\d+\))?\.|Use your advanced skill\.)\]")
    counts = {"use": 0, "advanced": 0}
    for fname in CHUNKS:
        pth = FULL / fname
        text = read_text(pth)
        _head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid in (47, 238, 250, 263, 293):
            if sid not in knots:
                continue
            out_lines = []
            for ln in knots[sid].splitlines(keepends=True):
                m = ambig.match(ln) if ln.lstrip().startswith("+") else None
                if not m:
                    out_lines.append(ln)
                    continue
                cond, lab = m.group(1), m.group(2)
                cls = "advanced" if lab.startswith("Use your") else "use"
                name = next((n for tok, n in use_map if tok in cond), None)
                if name is None:
                    errors.append(f"sect{sid} R1 rename unmapped cond: {cond}")
                    out_lines.append(ln)
                    continue
                newlab = "Use %s." % name
                if len(newlab) > 85:
                    errors.append(f"sect{sid} R1 rename label >85: {newlab}")
                    out_lines.append(ln)
                    continue
                if ln.count("[%s]" % lab) != 1 or ln.count("**%s**" % lab) != 1:
                    errors.append(f"sect{sid} R1 rename paired-side drift: {lab}")
                    out_lines.append(ln)
                    continue
                out_lines.append(ln.replace("[%s]" % lab, "[%s]" % newlab).replace("**%s**" % lab, "**%s**" % newlab))
                counts[cls] += 1
                dirty = True
            knots[sid] = "".join(out_lines)
        if dirty:
            out = [_head]
            for sid2, _s, _e in spans:
                out.append(knots[sid2])
            write_text(pth, "".join(out))
    for cls, want in (("use", 9), ("advanced", 2)):
        if counts[cls] not in (0, want):
            errors.append(f"R1 rename count {cls}={counts[cls]} (want {want} or 0 idempotent)")
    print(f"p2-r1-rename: {counts}")
    return counts


def _r4_rename_pass(errors):
    # R4(B29): elliptical bow-complement labels named (sole-pair
    # complements of the Fire your Bow gated legs; paired-side
    # validation, <=85). Idempotent: renamed legs no longer match.
    pairs = {99: ("Choose not to use it.", "Choose not to fire your Bow."),
             104: ("Should decide not to use it.", "Should decide not to fire your Bow."),
             177: ("Should decide not to use it.", "Should decide not to fire your Bow.")}
    counts = {"bowcomp": 0}
    for fname in CHUNKS:
        pth = FULL / fname
        text = read_text(pth)
        _head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, (old, new) in pairs.items():
            if sid not in knots:
                continue
            knot = knots[sid]
            if "[%s]" % new in knot:
                continue
            if knot.count("[%s]" % old) != 1 or knot.count("**%s**" % old) != 1:
                errors.append(f"sect{sid} R4 rename paired-side drift: {old}")
                continue
            if len(new) > 85:
                errors.append(f"sect{sid} R4 rename label >85: {new}")
                continue
            knots[sid] = (knot.replace("[%s]" % old, "[%s]" % new)
                          .replace("**%s**" % old, "**%s**" % new))
            counts["bowcomp"] += 1
            dirty = True
        if dirty:
            out = [_head]
            for sid2, _s, _e in spans:
                out.append(knots[sid2])
            write_text(pth, "".join(out))
    if counts["bowcomp"] not in (0, 3):
        errors.append(f"R4 rename count bowcomp={counts['bowcomp']} (want 3 or 0 idempotent)")
    print(f"p2-r4-rename: {counts}")
    return counts


def main():
    errors = []
    _check_source(errors)
    _check_draft(errors)
    patches = {k: v for k, v in PATCHES.items() if v}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 29 first (then enrich_p1)")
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
    if set(sp) | set(ss) != set(SPLIT_TARGETS):
        errors.append("p2-split: sect census drift (want SPLIT_TARGETS union=%s, got patched=%s skipped=%s)"
                      % (sorted(SPLIT_TARGETS), sorted(set(sp)), sorted(set(ss))))
    _r1_rename_pass(errors)
    _r4_rename_pass(errors)
    tables = _load_knots()
    for _sid, _need in _FRAG_CHECKS:
        if _need not in tables.get(_sid, ""):
            errors.append(f"sect{_sid} P2 frag missing ({_need})")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p2: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    for _k, _v in counts.items():
        if _k != "temp-mods" or _v not in (0, len(EXPECTED_TEMP)):
            errors.append(f"P2 TODO remaining {dict(sorted(counts.items()))} (want only temp-mods25, full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
