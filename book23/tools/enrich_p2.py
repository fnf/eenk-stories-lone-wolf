#!/usr/bin/env python3
"""P2 gates/takes/Lune-economy/shops/confiscation/meals/RNT enrichment for Book 23 draft (idempotent).

Re-derived for B23 from B23 source maintext (Dec 11; see decisions.log
p2-*). B22 P2 method mirrored (TODO->comment/code at the TODO anchor,
visibility gates with open fallback kept, deterministic losses,
survivor prints, readability splits); every sect number/amount below
is B23-censused from Materials XHTML maintext, never copied from B22.
B23-only mechanisms coded fresh: single internal Lune-unit pouch on
the shared `gold` VAR (ruling B: 1 Gold Crown = 4 Lune, 10 Ren = 4
Lune; toolkit add_gold cap-50 NOT used -- b23_gain_lune/b23_pay_lune
clamp cap 200 and return actuals), Sentinel rank gates x7 on the
b23_is_sentinel() contract helper (P3 wizard drives the VAR),
confiscation asterisk family sects130/247 (Weapons+Kai Weapon+
Backpack+Specials held, pouch KEPT) with recoveries sects39/131/150/
211/324, shops sect166 + sell tunnel sect120 (Lune price lists),
bribe-RNT offer tunnels sects112/209 (per-Gold-Crown +1 mods),
RNT bands for all 23 hand-only sects + overlap parity x5 + roll-only
x12 partition verification (no missed mods; sect114 GH+1 found at
census), forced meals x25, deterministic drains/restores/takes.
Clears every P2-owned TODO category after P1 except the documented
P5 deferrals: immunity 7 + temp-mods 12 (combat sects10/25/34/81/83/
103/107/128/159/217/244/254/284/301). Evade-deferred x2 resolved as
branch FPs (rounds P5). Bow firing spends deferred P4 (possession
gates coded here). Readability splits: the 20 P1 violators.
Requires book23/rules.ink P2(B23) additions (Lune helpers, B23 item
toggles wired into pack_used/special_count/lose pools/reset,
confiscation flag + offer guards, meal helpers, rank contract).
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
BOOK23 = HERE.parent
FULL = BOOK23 / "build" / "full"
CHUNKS = book_paths(BOOK23).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"

T_ITEM = "// TODO(mech-item)\n"
T_GOLD = "// TODO(mech-gold)\n"
T_MEAL = "// TODO(mech-meal)\n"
T_LINK = "// TODO(1-link-other)\n"
T_EVADE = "// TODO(evade-deferred)\n"
T_HAND = "// TODO(hand-rnt)\n"
T_NAV = "// TODO(nav-mech)\n"

GH = "b23_has_gm(GrandHuntmastery) == 1"
GN = "b23_has_gm(GrandNexus) == 1"
ASSIM = "b23_has_gm(Assimilance) == 1"
PATHMAN = "b23_has_gm(GrandPathsmanship) == 1"
KAICH = "b23_has_gm(KaiAlchemy) == 1"
MAGI = "b23_has_gm(MagiMagic) == 1"
TELEG = "b23_has_gm(Telegnosis) == 1"
ANIMAL = "b23_has_gm(AnimalMastery) == 1"
GWM = "b23_has_gm(GrandWeaponmastery) == 1"
KAISURGE = "b23_has_gm(KaiSurge) == 1"
KAISCREEN = "b23_has_gm(KaiScreen) == 1"
ELEM = "b23_has_elementalism == 1"
HERB = "b23_has_herbmastery == 1"
BARD = "b23_has_bardsmanship == 1"
SENT = "b23_is_sentinel() == 1"
BOW = "b23_bow_held() == 1"
ROPE = "b23_has_rope == 1"
DAGGER = "weapons ? Dagger"
SCROLL = "b23_has_scroll == 1"
KEY = "b23_has_tehda_key == 1"
TICKET = "b23_has_ticket == 1"


def _meal_code(sid):
    t = "ate%d" % sid
    return ("~ temp %s = b23_require_meal()\n" % t
            + "{ %s == 2:\n" % t
            + "    {\"\"}**Hunted a meal (Grand Huntmastery).**\n"
            + "}\n"
            + "{ %s == 1:\n" % t
            + "    {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ %s == 0:\n" % t
            + "    {\"\"}**Starved. Lost {b23_last_starve} END. (END: {lw_end})**\n"
            + "}\n"
            + "{lw_dead:\n"
            + "    -> game_over\n"
            + "}\n")


def _meal_code_forced(sid):
    # sect245 only: source states no GH exemption at this sect.
    t = "ate%d" % sid
    return ("~ temp %s = b23_require_meal_forced()\n" % t
            + "{ %s == 1:\n" % t
            + "    {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ %s == 0:\n" % t
            + "    {\"\"}**Starved. Lost {b23_last_starve} END. (END: {lw_end})**\n"
            + "}\n"
            + "{lw_dead:\n"
            + "    -> game_over\n"
            + "}\n")


def _restore(sid, n):
    return ("~ temp preR%d = lw_end\n" % sid
            + "~ lw_end = lw_end + %d\n" % n
            + "{ lw_end > lw_end_max:\n"
            + "    ~ lw_end = lw_end_max\n"
            + "}\n"
            + "{ preR%d < lw_end:\n" % sid
            + "    {\"\"}**Restored {lw_end - preR%d} ENDURANCE. (END: {lw_end})**\n" % sid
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


def _forced_special(var, label):
    return ("{ " + var + " == 0:\n"
            + "    ~ " + var + " = 1\n"
            + "    {\"\"}**Recorded " + label + " (Special).**\n"
            + "}\n")


def _spend(sid, n, unit):
    # n/unit in SOURCE currency of this sect; n is Lune units internally.
    return ("~ temp paid%d = b23_pay_lune(%d)\n" % (sid, n)
            + "{\"\"}**Paid {paid%d} of %d %s. Pouch: {gold}/200 Lune.**\n" % (sid, n, unit))


def _meal_gain(sid, n):
    return ("~ temp mg%d = add_meals_partial(%d)\n" % (sid, n)
            + "{ mg%d > 0:\n" % sid
            + "    {\"\"}**Gained {mg%d} Meals. Meals: {meals}.**\n" % sid
            + "}\n"
            + "{ mg%d == 0:\n" % sid
            + "    {\"\"}**No pack space for Meals. Meals: {meals}.**\n"
            + "}\n")


def _lose_one_loud(sid):
    return ("~ temp got%d = b23_lose_one_pack_item()\n" % sid
            + "{ got%d == 1:\n" % sid
            + "    {\"\"}**Lost {b23_lost_item} (Backpack).**\n"
            + "}\n"
            + "{ got%d == 0:\n" % sid
            + "    {\"\"}**No Backpack items to lose.**\n"
            + "}\n")


def _lose_two_pack(sid):
    out = ""
    for suf in ("a", "b"):
        out += ("~ temp got%d%s = b23_lose_one_pack_item()\n" % (sid, suf)
                + "{ got%d%s == 1:\n" % (sid, suf)
                + "    {\"\"}**Lost {b23_lost_item} (Backpack).**\n"
                + "}\n"
                + "{ got%d%s == 0:\n" % (sid, suf)
                + "    {\"\"}**No Backpack items to lose.**\n"
                + "}\n")
    return out


def _lose_one_weapon_loud(sid):
    return ("~ temp gotw%d = b23_lose_one_weapon()\n" % sid
            + "{ gotw%d == 1:\n" % sid
            + "    {\"\"}**Lost {b23_lost_item} (Weapon). Weapons: {weapons}.**\n"
            + "}\n"
            + "{ gotw%d == 0:\n" % sid
            + "    {\"\"}**No Weapons to lose.**\n"
            + "}\n")


def _lose_one_special_loud(sid):
    return ("~ temp gots%d = b23_lose_one_special()\n" % sid
            + "{ gots%d == 1:\n" % sid
            + "    {\"\"}**Lost {b23_lost_item} (Special).**\n"
            + "}\n"
            + "{ gots%d == 0:\n" % sid
            + "    {\"\"}**No Special Items to lose.**\n"
            + "}\n")


def _fp(text):
    return "// P2: FP no txn (%s)\n" % text


def _indent(block, ind="    "):
    return "".join(ind + ln + "\n" for ln in block.splitlines())


def _confiscate():
    return ("~ b23_gear_confiscated = 1\n"
            + "~ b23_arrows_saved = b23_arrows\n"  # R2(B23): snapshot own arrows before seizing (source asterisk = mark, do not erase); restored additive at return/recovery, cell found-arrows stack on top
            + "~ b23_arrows = 0\n"
            + "{\"\"}**Weapons, Kai Weapon, Backpack Items and Special Items confiscated (asterisk-held). Belt Pouch kept.**\n")


def _confiscate_return():
    return ("{ b23_gear_confiscated == 1:\n"
            + "    ~ b23_gear_confiscated = 0\n"
            + "    ~ b23_arrows = b23_arrows + b23_arrows_saved\n"
            + "    ~ b23_arrows_saved = 0\n"
            + "    {\"\"}**Confiscated equipment restored (asterisks erased).**\n"
            + "}\n")


def _cell(sid, arrows, with_weapons):
    out = _confiscate_return()
    out += ("{ b23_has_bow == 0 and b23_weapons_total() < 2:\n"
            + "    ~ b23_has_bow = 1\n"
            + "    {\"\"}**Took Bow (Weapon).**\n"
            + "}\n")
    out += ("{ b23_has_quiver == 0:\n"
            + "    ~ b23_has_quiver = 1\n"
            + "    {\"\"}**Took Quiver (Special).**\n"
            + "}\n")
    out += ("~ b23_arrows = b23_arrows + %d\n" % arrows
            + "{\"\"}**Took %d Arrows. Arrows: {b23_arrows}.**\n" % arrows)
    out += _meal_gain(sid, 1)
    if with_weapons:
        for tok in ("Spear", "Axe"):
            out += ("{ weapons ? %s == 0 and b23_weapons_total() < 2:\n" % tok
                    + "    ~ add_weapon(%s)\n" % tok
                    + "    {\"\"}**Took %s (Weapon). Weapons: {weapons}.**\n" % tok
                    + "}\n")
    return out


def _laum_gain(sid):
    return ("~ temp lg%d = laumspur\n" % sid
            + "~ add_laumspur(3)\n"
            + "{\"\"}**Gained {laumspur - lg%d} of 3 Potions of Laumspur (wild laumspur). Herbs: {laumspur} doses.**\n" % sid)


def _rnt_code(sid, mods, bands, note):
    out = ("// P2: RNT band coded (%s)\n" % note
           + "~ temp roll%d = roll_rnt()\n" % sid)
    for cond, delta in mods:
        sign = "+" if delta >= 0 else "-"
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


def _parity_loss(sid, odd_n, even_n):
    odd = "(roll == 1 or roll == 3 or roll == 5 or roll == 7 or roll == 9)"
    return ("{ %s:\n" % odd
            + _indent(_loss(odd_n))
            + "- else:\n"
            + _indent(_loss(even_n))
            + "}\n")


def _parity314():
    def arm(n, kw):
        return ("    ~ temp pre314%s = lw_end\n" % kw
                + "    ~ lw_end = lw_end - %d\n" % n
                + "    { b23_has_gm(KaiScreen) == 1:\n"
                + "        ~ lw_end = lw_end + 2\n"
                + "    }\n"
                + "    ~ check_death()\n"
                + "    {lw_dead:\n"
                + "        -> game_over\n"
                + "    }\n"
                + "    {lw_dead == 0:\n"
                + "        { b23_has_gm(KaiScreen) == 1:\n"
                + "            {\"\"}**Lost {pre314%s - lw_end} ENDURANCE (Kai-screen reduction applied). (END: {lw_end})**\n" % kw
                + "        }\n"
                + "        { b23_has_gm(KaiScreen) == 0:\n"
                + "            {\"\"}**Lost {pre314%s - lw_end} ENDURANCE. (END: {lw_end})**\n" % kw
                + "        }\n"
                + "    }\n")
    odd = "(roll == 1 or roll == 3 or roll == 5 or roll == 7 or roll == 9)"
    return ("{ %s:\n" % odd + arm(4, "a")
            + "- else:\n" + arm(7, "b") + "}\n")


def _bribe(sid, lim, fail, win, who):
    return ("// P2: bribe offer tunnel coded below (base 2 Gold Crowns offered in prose; each extra +1; spend booked at dest pockets/erase sentence; gold>=8 base gate coded at origin legs sects243/260)\n"
            + "~ b23_bribe_gc = 2\n"
            + "- (bribe%d)\n" % sid
            + "+ { gold >= (b23_bribe_gc + 1) * 4 } [Offer 1 more Gold Crown to the %s.] **Offer 1 more Gold Crown to the %s.** ->\n" % (who, who)
            + "    ~ b23_bribe_gc = b23_bribe_gc + 1\n"
            + "    **Now offering {b23_bribe_gc} Gold Crowns.**\n"
            + "    -> bribe%d\n" % sid
            + "+ [Let him decide.] **Let him decide.** ->\n"
            + "    ~ temp roll%d = roll_rnt()\n" % sid
            + "    ~ roll%d = roll%d + b23_bribe_gc - 2\n" % (sid, sid)
            + "    {\n"
            + "    - roll%d <= %d:\n" % (sid, lim)
            + "        -> sect%d\n" % fail
            + "    - else:\n"
            + "        -> sect%d\n" % win
            + "    }\n")


def _bribe_pay(sid, note):
    return ("// P2: bribe spend coded below (%s; booked here at the dest sentence, counter cleared)\n" % note
            + "{ b23_bribe_gc > 0:\n"
            + "    ~ temp paid%d = b23_pay_lune(b23_bribe_gc * 4)\n" % sid
            + "    ~ b23_bribe_gc = 0\n"
            + "    {\"\"}**Paid {paid%d} Lune (bribe in Gold Crowns). Pouch: {gold}/200 Lune.**\n" % sid
            + "}\n")


def _shop166():
    out = "- (shop166)\n"
    out += ("+ { gold >= 4 and has_backpack == 1 and pack_used() < pack_cap } [Buy 1 Meal (4 Lune).] **Buy 1 Meal (4 Lune).** ->\n"
            + "    ~ temp paid166_0 = b23_pay_lune(4)\n"
            + "    ~ temp mg166 = add_meals_partial(1)\n"
            + "    **Paid {paid166_0} Lune. Meals: {meals} (+{mg166}). Pouch: {gold}/200 Lune.**\n"
            + "    -> shop166\n")
    out += ("+ { gold >= 4 } [Buy 1 Arrow (4 Lune).] **Buy 1 Arrow (4 Lune).** ->\n"
            + "    ~ temp paid166_1 = b23_pay_lune(4)\n"
            + "    { b23_has_quiver == 0:\n"
            + "        ~ b23_has_quiver = 1\n"
            + "        **Took Quiver (Special).**\n"
            + "    }\n"
            + "    ~ b23_arrows = b23_arrows + 1\n"
            + "    **Paid {paid166_1} Lune. Arrows: {b23_arrows}. Pouch: {gold}/200 Lune.**\n"
            + "    -> shop166\n")
    for i, (var, label, price) in enumerate((
            ("b23_has_rope", "Rope", 8), ("b23_has_lantern", "Lantern", 8),
            ("b23_has_alether", "Potion of Alether", 12))):
        cond = "gold >= %d and has_backpack == 1 and pack_used() < pack_cap and %s == 0" % (price, var)
        out += ("+ { %s } [Buy %s (%d Lune).] **Buy %s (%d Lune).** ->\n" % (cond, label, price, label, price)
                + "    ~ temp paid166_%d = b23_pay_lune(%d)\n" % (i + 2, price)
                + "    ~ %s = 1\n" % var
                + "    **Paid {paid166_%d} Lune. Bought %s. Pouch: {gold}/200 Lune.**\n" % (i + 2, label)
                + "    -> shop166\n")
    out += ("+ { gold >= 20 and weapons ? Quarterstaff == 0 and b23_weapons_total() < 2 } [Buy Quarterstaff (20 Lune).] **Buy Quarterstaff (20 Lune).** ->\n"
            + "    ~ temp paid166_5 = b23_pay_lune(20)\n"
            + "    ~ add_weapon(Quarterstaff)\n"
            + "    **Paid {paid166_5} Lune. Bought Quarterstaff. Weapons: {weapons}. Pouch: {gold}/200 Lune.**\n"
            + "    -> shop166\n")
    out += ("+ { gold >= 32 and b23_has_bow == 0 and b23_weapons_total() < 2 } [Buy Bow (32 Lune).] **Buy Bow (32 Lune).** ->\n"
            + "    ~ temp paid166_6 = b23_pay_lune(32)\n"
            + "    ~ b23_has_bow = 1\n"
            + "    **Paid {paid166_6} Lune. Bought Bow. Pouch: {gold}/200 Lune.**\n"
            + "    -> shop166\n")
    out += "+ [Leave the trading post.] **Leave the trading post.** -> sect58\n"
    return out


def _sell120():
    out = "- (sell120)\n"
    for j, (var, label, price) in enumerate((
            ("b23_has_rice_wine", "Bottle of Rice Wine", 8),
            ("b23_has_ivory_comb", "Ivory Comb", 10),
            ("b23_has_jewelled_knife", "Jewelled Knife", 20),
            ("b23_has_silver_signet_ring", "Silver Signet Ring", 24))):
        out += ("+ { %s == 1 } [Sell %s (%d Lune).] **Sell %s (%d Lune).** ->\n" % (var, label, price, label, price)
                + "    ~ temp sg120_%d = b23_gain_lune(%d)\n" % (j, price)
                + "    ~ %s = 0\n" % var
                + "    **Sold %s. Received {sg120_%d} of %d Lune. Pouch: {gold}/200 Lune.**\n" % (label, j, price)
                + "    -> sell120\n")
    out += ("+ [Examine the items stored on the shelves.] **Examine the items stored on the shelves.** -> sect166\n"
            + "+ [Leave this trading post.] **Leave this trading post.** -> sect58\n")
    return out


def _meal_comment(sid, extra=""):
    return ("// P2: meal structure GrandHuntmastery-exempt basic coded below (b23_require_meal; P3 print upgrades%s)\n" % extra
            + _meal_code(sid))


# R5/tunnel-sweep (book23) CRASH FIX: exit/leave/confirm branches in the
# inline sect templates below (sects 4/32/37/74/132/171/246/259/288/325)
# formerly ended with a bare tunnel-return in normal-divert sect knots --
# inkcpp_cl pop_frame crash (B21 R2 / B29 R5 class). Branches now fall
# through their "-" gather to the continuation below; loop-back take /
# exchange branches already divert to their named gather and are unchanged.
PATCHES = {
    1: [("str", T_ITEM,
         _fp("Caeno visited/never choices are veteran carry-over memory (wizard wiring is P3); legs kept open, no item txn"))],
    2: [("str", T_ITEM + T_LINK,
         _fp("tickets shown to the seller (ticket possession gate coded at dest sect46); single ->46 kept"))],
    3: [("str", T_ITEM + T_LINK,
         "// P2: river losses coded below as deterministic lose-1 Weapon + lose-1 Backpack (own-choice erase inexpressible, B21 precedent); 1-link consumed here\n"
         + _lose_one_weapon_loud(3) + _lose_one_loud(3))],
    4: [("str", T_ITEM,
         "// P2: secret-cache takes coded below (keep-any tunnel: 100 Ren = 40 Lune capped-actual / Jewelled Knife / Silver Signet Ring Backpack toggles; single ->100 kept)\n"
         "- (cache4)\n"
         "+ { gold < 200 and b23_took_ren4 == 0 } [Take 100 Ren.] **Take 100 Ren.** ->\n"
         "    ~ b23_took_ren4 = 1\n"
         "    ~ temp tg4 = b23_gain_lune(40)\n"
         "    **Gained {tg4} of 40 Lune (100 Ren). Pouch: {gold}/200 Lune.**\n"
         "    -> cache4\n"
         "+ { has_backpack == 1 and pack_used() < pack_cap and b23_has_jewelled_knife == 0 } [Take Jewelled Knife.] **Take Jewelled Knife.** ->\n"
         "    ~ b23_has_jewelled_knife = 1\n"
         "    **Took Jewelled Knife (Backpack).**\n"
         "    -> cache4\n"
         "+ { has_backpack == 1 and pack_used() < pack_cap and b23_has_silver_signet_ring == 0 } [Take Silver Signet Ring.] **Take Silver Signet Ring.** ->\n"
         "    ~ b23_has_silver_signet_ring = 1\n"
         "    **Took Silver Signet Ring (Backpack).**\n"
         "    -> cache4\n"
         "+ [Leave the cache.] **Leave the cache.** ->\n"
         "-\n")],
    5: [("str", T_LINK,
         _fp("single-link narrative bridge only; single ->285 kept"))],
    7: [("str", T_ITEM,
         "// P2: FP (draft -3 END already coded and kept -- survivor print below)\n")],
    8: [("str", T_ITEM,
         "// P2: wild laumspur coded below (discover-enough-for-3-potions sentence, direct capped gain as B22 sect102 gift; draft -1 END survivor print below)\n"
         + _laum_gain(8))],
    9: [_hdr(9, "Curing cost -2 END coded below (use-of-skill-costs sentence; P1 mech_untodoed debt emptied); emissary/recruit legs kept open"),
        ("str", "+ [Say that you are special emissaries on your way to Seroa to witness the crowning.] **Say that you are special emissaries on your way to Seroa to witness the crowning.** -> sect116\n",
         "// P2: Curing -2 END coded below\n" + _loss(2)
         + "+ [Say that you are special emissaries on your way to Seroa to witness the crowning.] **Say that you are special emissaries on your way to Seroa to witness the crowning.** -> sect116\n")],
    12: [("str", T_ITEM,
          "// P2: discipline/item gates coded below (Kai-alchemy ->97 / Magi-magic ->205 / Bow ->135; neither-or-decline ->314 kept open; source If-you-possess sentences)\n"),
         _gate(97, KAICH), _gate(205, MAGI), _gate(135, BOW)],
    13: [("str", T_ITEM,
          _fp("haul-the-Prince-out narrative (Rope leg gated at sect177 origin); single ->200 kept"))],
    15: [("str", T_LINK,
          "// P2: FP (draft -1 END already coded and kept -- survivor print below)\n")],
    16: [_hdr(16, "Kai-surge gate coded below (surge leg ->172 gated; Do-not-possess ->313 kept open)"),
         _gate(172, KAISURGE)],
    19: [_hdr(19, "Kai-alchemy gate coded below (use leg ->262 gated; choose-not ->95 kept open)"),
         _gate(262, KAICH)],
    21: [_hdr(21, "Kai-alchemy gate coded below (possess leg ->228 gated; do-not ->175 kept open)"),
         _gate(228, KAICH)],
    24: [("str", T_ITEM,
          "// P2: Backpack losses coded below as deterministic lose-4 (erase-any-four sentence; own-choice inexpressible, B21 precedent); draft -5 END survivor print below\n"
          "-> b23_lose_n_pack_items(4) ->\n")],
    26: [_hdr(26, "bribe spend coded below (pockets-your-bribe sentence; counter from sect112 tunnel)"),
         ("str", "-> sect308\n",
          _bribe_pay(26, "trader pockets the bribe") + "-> sect308\n")],
    27: [("str", T_ITEM,
          _fp("lost-ticket excuse narrative (ticket gate is upstream at sect46; no ticket txn here); single ->332 kept"))],
    28: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(28, [(GH, 1)], [(4, 96), (None, 269)], "GH+1"))],
    32: [("str", T_MEAL + T_GOLD + T_ITEM + T_LINK,
          "// P2: farmer cash-or-barter coded below (pay-8-Lune tunnel choice gated gold>=8 / give-1-Weapon / give-1-Backpack deterministic per source either-or) + meal structure GrandHuntmastery-exempt basic coded below; 1-link consumed here\n"
          "- (farm32)\n"
          "+ { gold >= 8 } [Pay the farmer 8 Lune (or 2 Gold Crowns).] **Pay the farmer 8 Lune (or 2 Gold Crowns).** ->\n"
          "    ~ temp paid32 = b23_pay_lune(8)\n"
          "    **Paid {paid32} of 8 Lune. Pouch: {gold}/200 Lune.**\n"
          "+ { b23_weapons_total() > 0 } [Give him 1 Weapon.] **Give him 1 Weapon.** ->\n"
          "    ~ temp gotw32 = b23_lose_one_weapon()\n"
          "    { gotw32 == 1:\n"
          "        **Gave him the {b23_lost_item} (Weapon). Weapons: {weapons}.**\n"
          "    }\n"
          "+ { pack_used() > 0 } [Give him 1 Backpack Item.] **Give him 1 Backpack Item.** ->\n"
          "    ~ temp got32 = b23_lose_one_pack_item()\n"
          "    { got32 == 1:\n"
          "        **Gave him the {b23_lost_item} (Backpack).**\n"
          "    }\n"
          "+ { gold < 8 and b23_weapons_total() == 0 and pack_used() == 0 } [Give him what you can.] **Give him what you can.** ->\n"
          "    ~ temp paid32c = b23_pay_lune(gold)\n"
          "    { paid32c > 0:\n"
          "        **Gave him what you can: {paid32c} Lune. Pouch: {gold}/200 Lune.**\n"
          "    }\n"
          "    { paid32c == 0:\n"
          "        **Nothing to give or pay.**\n"
          "    }\n"
          "-\n"
          + _meal_code(32))],
    33: [("str", T_MEAL + T_LINK,
          _meal_comment(33, "; 1-link consumed by meal; draft -3 END survivor print below"))],
    35: [("str", T_MEAL + T_ITEM,
          _meal_comment(35, "; item FP: saddlebag-look/remain-hidden choices are navigation (loot coded at dest sect145), legs kept"))],
    36: [("str", T_ITEM,
          "// P2: confiscation coded below (Marshal orders confiscation of Weapons and equipment; terminal deadend -- no recovery sect exists, flag set loud for honesty)\n"
          + _confiscate())],
    37: [("str", T_GOLD + T_ITEM + T_LINK,
          "// P2: ale payment + favourable exchange coded below (2 Gold Crowns tendered booked at the keeper-examines-coins sentence as 8 Lune; exchange-any loop at source 5 Lune per Gold Crown -- non-multiple-of-4 rate is why the pouch is Lune-denominated; single ->272 kept)\n"
          + _spend(37, 8, "Lune (2 Gold Crowns for the ales)")
          + "~ b23_exch37_left = (gold - (gold % 4)) / 4\n"  # R1(B23): bound exchanges by Gold Crowns held at entry (single-pouch +1/cycle mint fix; print rate 5 Lune/GC kept)
          + "- (exch37)\n"
          "+ { gold >= 4 and b23_exch37_left > 0 } [Exchange 1 Gold Crown for 5 Lune.] **Exchange 1 Gold Crown for 5 Lune.** ->\n"
          "    ~ b23_exch37_left = b23_exch37_left - 1\n"
          "    ~ temp px37 = b23_pay_lune(4)\n"
          "    ~ temp gx37 = b23_gain_lune(5)\n"
          "    **Exchanged {px37} Lune (1 Gold Crown) for {gx37} Lune. Pouch: {gold}/200 Lune.**\n"
          "    -> exch37\n"
          "+ [Keep the rest of your money.] **Keep the rest of your money.** ->\n"
          "-\n")],
    38: [("str", T_ITEM,
          "// P2: FP (draft -5 END already coded and kept -- survivor print below)\n")],
    39: [("str", T_ITEM,
          "// P2: confiscation recovery coded below (erase-asterisks sentence clears the flag) + cell discoveries coded as cap-honest forced gains (Bow/6 Arrows/1 Meal/Spear/Axe list; Karvas takes his own sword/belt/rope)\n"
          + _cell(39, 6, True))],
    40: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          "// P2: lance-wound -2 END coded loss below (prose amount; draft carried no loss code) + RNT band coded below (Grand Weaponmastery +3 / Grand Huntmastery +2 / Assimilance +1)\n"
          + _loss(2)
          + _rnt_code(40, [(GWM, 3), (GH, 2), (ASSIM, 1)], [(3, 343), (7, 117), (None, 263)], "GWM+3 GH+2 Assim+1"))],
    45: [("str", T_MEAL + T_LINK,
          _meal_comment(45, "; 1-link consumed by meal, single ->340 kept"))],
    46: [("str", T_NAV,
          "// P2: sleep restore coded below (revived-strength +3 sentence) + Riverboat Ticket possession gate coded below (ticket leg ->153 gated; do-not-possess ->27 kept open)\n"
          + _restore(46, 3)),
         _gate(153, TICKET)],
    48: [_hdr(48, "Kai-alchemy gate coded below (possess leg ->192 gated; choose-not ->243 kept open)"),
         _gate(192, KAICH)],
    49: [("str", T_LINK,
          "// P2: FP (draft -10 END already coded and kept -- survivor print below)\n")],
    50: [("str", T_ITEM,
          _fp("combat-aftermath narrative (last-lunge sidestep); no item sentence; single ->148 kept"))],
    51: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(51, [(GH + " or " + ELEM, 2)], [(2, 201), (7, 179), (None, 42)], "GH-or-Elementalism +2"))],
    52: [_hdr(52, "farmer-fee possession gate coded below (pay-8-Lune leg ->193 gated gold>=8; spend booked at dest sect193 erase sentence; decline ->32 kept open)"),
         _gate(193, "gold >= 8")],
    53: [_hdr(53, "discipline/item gates coded below (Bow ->102 / Kai-alchemy ->210 / Magi-magic ->28; nor-Bow-or-decline ->301 kept open)"),
         _gate(102, BOW), _gate(210, KAICH), _gate(28, MAGI)],
    55: [("str", T_ITEM,
          "// P2: Stone Dagger possession gate coded below (dagger leg ->36 gated; do-not-possess ->247 kept open; both dests confiscate)\n"),
         _gate(36, "b23_has_stone_dagger == 1")],
    57: [_hdr(57, "healing cost -3 END coded below (effort-costs sentence; P1 mech_untodoed/nodigit debt emptied)"),
         ("str", "-> sect282\n",
          "// P2: healing -3 END coded below\n" + _loss(3) + "-> sect282\n")],
    61: [("str", T_ITEM,
          _fp("aftermath/rest narrative duplicate (no item sentence); single ->270 kept"))],
    63: [_hdr(63, "Sentinel rank gate coded below (Pathsmanship+Sentinel leg ->156 gated; yet-to-attain ->235 kept open)"),
         _gate(156, PATHMAN + " and " + SENT)],
    64: [("str", T_ITEM,
          "// P2: wild laumspur coded below (discover-enough-for-3-potions sentence, direct capped gain)\n"
          + _laum_gain(64))],
    65: [("str", T_ITEM,
          "// P2: Riverboat Ticket forced Special record coded below (Record sentence; source cap-discard exception -- toggle excluded from special count in rules)\n"
          + _forced_special("b23_has_ticket", "Riverboat Ticket"))],
    66: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(66, [(DAGGER, 2)], [(3, 233), (None, 279)], "Dagger-held +2"))],
    67: [("str", T_MEAL + T_LINK,
          _meal_comment(67, "; 1-link consumed by meal, single ->171 kept"))],
    68: [("str", T_LINK,
          "// P2: FP (draft -5 END already coded and kept -- survivor print below)\n")],
    70: [("str", T_GOLD,
          _fp("gold word is the banner gold-braids scenery (no money txn in source)")),
         ("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(70, [(GH, 3), (ASSIM, 1)], [(4, 261), (None, 6)], "GH+3 Assim+1"))],
    72: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(72, [(ANIMAL, 3)], [(3, 289), (None, 64)], "Animal Mastery +3"))],
    73: [_hdr(73, "Sentinel rank gates coded below (Bardsmanship+Sentinel leg ->81 gated / Kai-surge leg ->344 gated; yet-to-attain ->25 kept open)"),
         _gate(81, BARD + " and " + SENT), _gate(344, KAISURGE)],
    74: [("str", T_GOLD + T_ITEM + T_LINK,
          "// P2: Torq exchange coded below (exchange-any loop at source 4 Torqs per Gold Crown; Torqs tracked as flavour count -- census: no Torq spend exists beyond the sect161 possession leg; single ->127 kept)\n"
          "- (torq74)\n"
          "+ { gold >= 4 } [Exchange 1 Gold Crown for 4 Torqs.] **Exchange 1 Gold Crown for 4 Torqs.** ->\n"
          "    ~ temp px74 = b23_pay_lune(4)\n"
          "    ~ b23_torqs = b23_torqs + 4\n"
          "    **Exchanged {px74} Lune (1 Gold Crown) for 4 Torqs. Torqs: {b23_torqs}.**\n"
          "    -> torq74\n"
          "+ [No more exchanges.] **No more exchanges.** ->\n"
          "-\n")],
    75: [("str", T_ITEM + T_LINK,
          "// P2: Sadanzo Scroll forced Special record coded below (take/Record sentence; source cap-discard exception -- toggle excluded from special count); 1-link consumed here\n"
          + _forced_special("b23_has_scroll", "Sadanzo Scroll"))],
    76: [("str", T_ITEM,
          "// P2: item FP (climb/RNT narrative carries no item txn; Rope possession mod coded in the RNT below)\n"),
         ("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(76, [(GH, 2), (ROPE, 1)], [(5, 163), (None, 231)], "GH+2 Rope+1"))],
    77: [("str", T_LINK,
          "// P2: hostelry restore coded below (feast-and-rooms +6 sentence; 1-link consumed here)\n"
          + _restore(77, 6))],
    79: [("str", T_ITEM,
          "// P2: FP (draft -1 END already coded and kept -- survivor print below)\n")],
    81: [("str", T_ITEM,
          "// P2: FP no item txn here (Flute retrieve/play narrative; Flute+Sentinel possession gated at origin legs sects73/335; immunity marker above is P5-owned and kept)\n")],
    82: [("str", T_MEAL + T_LINK,
          _meal_comment(82, "; 1-link consumed by meal, single ->340 kept"))],
    83: [("str", T_ITEM,
          "// P2: FP no item txn (Kai Weapon unsheathe is pre-combat staging; combat shape/immunity is P5 -- immunity marker above kept)\n")],
    84: [("str", T_ITEM,
          _fp("concealed-panel choice narrative (emblem mechanics coded at dest sect185); legs kept"))],
    86: [_hdr(86, "Kai-alchemy gate coded below (use leg ->217 gated; choose-not ->244 kept open)"),
         _gate(217, KAICH)],
    88: [_hdr(88, "discipline/item gates coded below (Bow ->345 / Kai-alchemy ->242 / Magi-magic ->138 / Elementalism ->291; neither-or-decline ->18 kept open)"),
         _gate(345, BOW), _gate(242, KAICH), _gate(138, MAGI), _gate(291, ELEM)],
    89: [("str", T_ITEM,
          _fp("all-your-money demand scene (wipe coded at dest sect346 hand-over sentence); agree/refuse legs kept"))],
    90: [("str", T_ITEM,
          _fp("city-area navigation choices (dest mechanics coded at sects48/321/226); legs kept"))],
    94: [_hdr(94, "discipline gates coded below (Elementalism ->213 / Magi-magic ->71; choose-not ->109 kept open)"),
         _gate(213, ELEM), _gate(71, MAGI)],
    96: [("str", T_LINK,
          "// P2: FP (draft -3 END already coded and kept -- survivor print below)\n")],
    97: [("str", T_ITEM,
          _fp("Kai-alchemy dest narrative (gate coded at sect12 origin leg); single ->250 kept"))],
    100: [("str", T_GOLD,
          _fp("gold word is the shrine fashioned-from-gold scenery (no money txn)")),
         ("str", T_ITEM,
          _fp("escape/projectile narrative (RNT band coded below); no item txn")),
         ("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(100, [(GH, 3), (ASSIM, 2), ("lw_end >= 20", 1)], [(4, 24), (7, 223), (None, 307)], "GH+3 Assim+2 END>=20+1"))],
    101: [_hdr(101, "discipline gates coded below (Grand Nexus ->265 / Elementalism ->11; choose-not ->239 kept open)"),
         _gate(265, GN), _gate(11, ELEM)],
    102: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          "// P2: FP arrow-fire spend deferred P4 (Bow shot fired in prose; no decrement coded at P2 per bow scope, band coded below)\n"
          + _rnt_code(102, [(GH, 1)], [(4, 96), (None, 269)], "GH+1"))],
    105: [("str", T_GOLD,
          "// P2: bribe-fail coded below (trader refusal text: offered coins never left your hand -- counter cleared, no spend; draft -2 END survivor print below)\n"
          "{ b23_bribe_gc > 0:\n"
          "    ~ b23_bribe_gc = 0\n"
          "    {\"\"}**Offered coins kept (the trader refused the bribe; no Gold Crowns paid).**\n"
          "}\n")],
    107: [_hdr(107, "pre-combat wound -3 END coded below (thigh-wound prose amount before the combat header; draft carried no loss code -- temp-mods marker below is P5-owned and kept)"),
          ("str", "-> combat(\"Tehda Stables Guard\", 24, 24, 0, 0, 0) ->\n",
          "// P2: -3 END coded loss below (source lose-3 sentence before combat header)\n"
          + _loss(3)
          + "-> combat(\"Tehda Stables Guard\", 24, 24, 0, 0, 0) ->\n")],
    108: [_hdr(108, "discipline gates coded below (Kai-alchemy ->234 / Magi-magic ->337; choose-not ->273 kept open)"),
          _gate(234, KAICH), _gate(337, MAGI)],
    109: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(109, [(GH, 3)], [(4, 257), (None, 45)], "GH+3"))],
    112: [("regex", r"// TODO\(mech-gold\)\n// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _bribe(112, 5, 105, 26, "trader"))],
    113: [("str", T_GOLD,
          _fp("Lune-per-Gold-Crown value is a puzzle clue digit (printed clue for the tumbler; pouch helpers b23_pay_lune/b23_gain_lune not invoked -- no money txn); P1 answer legs kept"))],
    114: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(114, [(GH, 1)], [(1, 339), (7, 212), (None, 3)], "GH+1 (census-added mod)"))],
    115: [("str", T_MEAL + T_LINK,
          _meal_comment(115, "; 1-link consumed by meal, single ->340 kept"))],
    117: [("str", T_HAND,
          "// P2: RNT parity END loss coded below after the draft roll (odd -2 / even -4 per source pick sentence)\n"),
         ("str", "~ temp roll = roll_rnt()\n",
          "~ temp roll = roll_rnt()\n" + _parity_loss(117, 2, 4))],
    118: [("str", T_NAV,
          "// P2: Sadanzo Scroll possession gate coded below (scroll leg ->83 gated; do-not-possess ->162 kept open)\n"),
         _gate(83, SCROLL)],
    119: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(119, [(GH + " or " + ELEM, 2)], [(2, 201), (7, 179), (None, 42)], "GH-or-Elementalism +2"))],
    120: [("str", T_ITEM
          + "+ [Examine the items stored on the shelves.] **Examine the items stored on the shelves.** -> sect166\n"
          + "+ [Leave this trading post.] **Leave this trading post.** -> sect58\n",
          "// P2: sell tunnel coded below at source Lune prices (one-shot possession-gated sells: RiceWine8/IvoryComb10/JewelledKnife20/SilverSignet24; gains booked here; examine ->166 / leave ->58 kept)\n"
          + _sell120())],
    121: [("str", T_MEAL + T_LINK,
          _meal_comment(121, "; Curing narrative carries no END cost sentence; 1-link consumed by meal"))],
    122: [("str", T_ITEM + T_HAND,
          "// P2: RNT parity END loss coded below after the draft roll (odd -4 / even -2 per source pick sentence); item marker consumed here\n"),
         ("str", "~ temp roll = roll_rnt()\n",
          "~ temp roll = roll_rnt()\n" + _parity_loss(122, 4, 2))],
    124: [_hdr(124, "gathered food coded below (hunt/gather +2 Meals sentence; P1 mech_untodoed debt emptied; draft roll partition verified exact at census)"),
          ("str", "~ temp roll = roll_rnt()\n",
          "// P2: +2 Meals gain coded below (gather-enough-for-2-Meals sentence)\n" + _meal_gain(124, 2)
          + "~ temp roll = roll_rnt()\n")],
    125: [("str", T_ITEM,
          _fp("answer-choices narration (Knight Bachelor scene; no item txn in source); legs kept"))],
    126: [("str", T_ITEM,
          _fp("scroll handed back = returned to you and kept (no erase sentence); single ->70 kept"))],
    129: [("str", T_MEAL + T_LINK,
          _meal_comment(129, "; 1-link consumed by meal, single ->292 kept"))],
    130: [("str", T_ITEM + T_LINK,
          "// P2: total confiscation coded below (source list: Weapons + Kai Weapon + Backpack + all Special Items asterisk-held; Belt Pouch explicitly left; 1-link consumed here)\n"
          + _confiscate())],
    131: [("str", T_ITEM + T_LINK,
          "// P2: confiscation return coded below (return-your-confiscated-Weapons sentence clears the flag) + reviving-meal restore coded below (+3 END); 1-link consumed here\n"
          + _confiscate_return() + _restore(131, 3))],
    132: [("str", T_MEAL + T_GOLD + T_ITEM + T_LINK,  # Dec 11: +T_GOLD (shared-draft list para)
          "// P2: soldier loot tunnel coded below (keep-any loop: 30 Ren = 12 Lune / Spear / Dagger weapon-cap gates / 1 Meal / Tehda Key Special take with source cap exception) + meal structure GrandHuntmastery-exempt basic coded below; 1-link consumed here\n"
          "- (loot132)\n"
          "+ { gold < 200 and b23_took_ren132 == 0 } [Take 30 Ren.] **Take 30 Ren.** ->\n"
          "    ~ b23_took_ren132 = 1\n"
          "    ~ temp tg132 = b23_gain_lune(12)\n"
          "    **Gained {tg132} of 12 Lune (30 Ren). Pouch: {gold}/200 Lune.**\n"
          "    -> loot132\n"
          "+ { weapons ? Spear == 0 and b23_weapons_total() < 2 } [Take Spear.] **Take Spear.** ->\n"
          "    ~ add_weapon(Spear)\n"
          "    **Took Spear (Weapon). Weapons: {weapons}.**\n"
          "    -> loot132\n"
          "+ { weapons ? Dagger == 0 and b23_weapons_total() < 2 } [Take Dagger.] **Take Dagger.** ->\n"
          "    ~ add_weapon(Dagger)\n"
          "    **Took Dagger (Weapon). Weapons: {weapons}.**\n"
          "    -> loot132\n"
          "+ { has_backpack == 1 and pack_used() < pack_cap and b23_took_meal132 == 0 } [Take 1 Meal.] **Take 1 Meal.** ->\n"
          "    ~ b23_took_meal132 = 1\n"
          "    ~ temp mg132 = add_meals_partial(1)\n"
          "    **Took {mg132} Meal. Meals: {meals}.**\n"
          "    -> loot132\n"
          "+ { b23_has_tehda_key == 0 } [Take Tehda Key.] **Take Tehda Key.** ->\n"
          "    ~ b23_has_tehda_key = 1\n"
          "    **Took Tehda Key (Special).**\n"
          "    -> loot132\n"
          "+ [Leave the loot.] **Leave the loot.** ->\n"
          "-\n"
          + _meal_code(132))],
    135: [("str", T_ITEM,
          _fp("arrow shot at the gem narrative (Bow possession gated at sect12 origin leg; arrow spend is P4 debt); single ->250 kept"))],
    139: [_hdr(139, "Animal Mastery gate coded below (possess leg ->208 gated; do-not ->298 kept open)"),
          _gate(208, ANIMAL)],
    141: [("str", T_GOLD,
          "// P2: bribe-fail spend coded below (erase-the-number-lost-here sentence: all offered Gold Crowns slapped away and lost; booked here, counter cleared)\n"
          "{ b23_bribe_gc > 0:\n"
          "    ~ temp paid141 = b23_pay_lune(b23_bribe_gc * 4)\n"
          "    ~ b23_bribe_gc = 0\n"
          "    {\"\"}**Lost the offered Gold Crowns: paid {paid141} Lune. Pouch: {gold}/200 Lune.**\n"
          "}\n")],
    145: [("str", T_ITEM,
          "// P2: Tehda Key forced Special record coded below (slip-key-into-pocket / record-this-key sentences; cap exception) -- saddlebag contents (Blanket/2 Meals/Dagger/Tinderbox) are peered at and left (bag rebuckled), no takes coded\n"
          + _forced_special("b23_has_tehda_key", "Tehda Key"))],
    146: [("str", T_ITEM + T_LINK,
          "// P2: FP no item txn (Kai Weapon dropped and picked up again in prose -- weapon kept; draft -3 END survivor print below); 1-link consumed here\n")],
    150: [("str", T_ITEM,
          "// P2: confiscation recovery coded below (erase-asterisks sentence) + cell discoveries coded as cap-honest forced gains (Bow/6 Arrows/1 Meal/Spear/Axe)\n"
          + _cell(150, 6, True))],
    151: [_hdr(151, "discipline gates coded below (Kai-alchemy ->87 / Elementalism ->22; choose-not ->189 kept open)"),
          _gate(87, KAICH), _gate(22, ELEM)],
    152: [("str", T_ITEM,
          "// P2: FP (draft -6 END already coded and kept -- survivor print below)\n")],
    154: [_hdr(154, "Grand Nexus gate coded below (possess leg ->66 gated; do-not-possess ->197 kept open)"),
          _gate(66, GN)],
    153: [("str", "-> sect12\n",
          "// P2: R3 Riverboat Ticket taken by the guard coded below (present-tickets sentence: guard takes them, no return narrated -- erased if held, so the sect212 Special pool cannot consume a surrendered ticket)\n"
          "{ b23_has_ticket == 1:\n"
          "    ~ b23_has_ticket = 0\n"
          "    {\"\"}**Riverboat Ticket taken by the guard: erased (Special).**\n"
          "}\n"
          "-> sect12\n")],
    155: [("str", T_NAV,
          "// P2: bridge-toll possession gate coded below (40-Lune pay leg ->221 gated gold>=40; spend booked at dest sect221 pockets-your-money sentence; refuse ->254 kept open)\n"),
         _gate(221, "gold >= 40")],
    157: [_hdr(157, "discipline/item gates coded below (Kai-alchemy ->191 / Magi-magic ->305 / Bow ->286; nor-Bow-or-decline ->137 kept open)"),
          _gate(191, KAICH), _gate(305, MAGI), _gate(286, BOW)],
    158: [("str", T_LINK,
          "// P2: mount-healing cost coded below (-2 END prose amount; draft carried no loss code); 1-link consumed here\n"
          + _loss(2))],
    160: [("str", T_MEAL + T_LINK,
          _meal_comment(160, "; 1-link consumed by meal, single ->340 kept"))],
    161: [_hdr(161, "Torq possession gate coded below (possess-any-Torqs leg ->236 gated b23_torqs>0, exchange coded at sect74; do-not ->19 kept open; donation amount unstated in source -- no spend coded)"),
          _gate(236, "b23_torqs > 0")],
    162: [("str", T_ITEM,
          "// P2: confiscation coded below (surrender then confiscate-Weapons-and-equipment order; terminal deadend, no recovery sect -- flag set loud)\n"
          + _confiscate())],
    163: [_hdr(163, "Magi-magic gate coded below (possess leg ->216 gated; do-not-possess ->107 kept open)"),
          _gate(216, MAGI)],
    164: [("str", T_ITEM,
          _fp("horn retrieve/blow narrative (Golden Hunting Horn take coded at sect288 tunnel; no possession-gate leg in source; single ->144 kept)"))],
    165: [("str", T_ITEM,
          _fp("rendezvous narrative (Caeno-veteran dest from sect1); single ->90 kept"))],
    166: [("str", T_GOLD + T_ITEM + T_LINK + "To leave the trading post.\n-> sect58\n",
          "// P2: trading-post shop loop coded below at source sign prices in Lune (Meal4/Arrow4-each/Rope8/Lantern8/Alether12/Quarterstaff20/Bow32; Gold Crowns accepted at 4-Lune conversion by the Lune pouch, Ren refused per source -- direct Ren payment inexpressible in the single pouch; leave ->58 kept)\n"
          + _shop166())],
    167: [("str", T_ITEM,
          _fp("half-pouch bribe explicitly refused in source (no spend); ticket-buyer legs kept"))],
    169: [_hdr(169, "discipline gates coded below (Pathsmanship+Telegnosis ->349 / Kai-alchemy ->91; choose-not ->229 kept open)"),
          _gate(349, PATHMAN + " and " + TELEG), _gate(91, KAICH)],
    171: [("str", T_ITEM,
          "// P2: surplus-food keep coded below (keep-one-or-both-of-2-Meals tunnel, capped actuals)\n"
          "- (sur171)\n"
          "+ { has_backpack == 1 and pack_used() + 2 <= pack_cap } [Take both Meals.] **Take both Meals.** ->\n"
          "    ~ temp mg171a = add_meals_partial(2)\n"
          "    **Kept {mg171a} of 2 Meals (surplus food). Meals: {meals}.**\n"
          "+ { has_backpack == 1 and pack_used() < pack_cap } [Take 1 Meal.] **Take 1 Meal.** ->\n"
          "    ~ temp mg171b = add_meals_partial(1)\n"
          "    **Kept {mg171b} Meal (surplus food). Meals: {meals}.**\n"
          "+ [Take no food.] **Take no food.** ->\n"
          "-\n"),
         ("str", T_EVADE,
          "// P2: evade-deferred resolved as branch (stand ->93 / attempt-evade ->277 kept open; evade-rounds pricing is P5)\n")],
    172: [("str", T_MEAL + T_LINK,
          "// P2: Kai-surge use cost coded below (-1 END prose amount before the meal sentence; draft carried no loss code) + meal structure GrandHuntmastery-exempt basic coded below; 1-link consumed here\n"
          + _loss(1) + _meal_code(172))],
    174: [("str", T_MEAL,
          _meal_comment(174))],
    175: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(175, [(GH, 2), ("lw_end <= 15", -1)], [(4, 168), (None, 294)], "GH+2 END<=15-1"))],
    176: [("str", T_MEAL + T_LINK,
          _meal_comment(176, "; 1-link consumed by meal, single ->267 kept"))],
    177: [("str", T_NAV,
          "// P2: skill/item gates coded below (Kai-alchemy leg ->110 gated / Rope leg ->13 gated; do-not-possess ->326 kept open)\n"),
         _gate(110, KAICH), _gate(13, ROPE)],
    178: [("str", T_ITEM,
          _fp("Alema-undead bonus value is a puzzle clue digit in prose (Kai named bonus is P5 scope); P1 answer legs kept"))],
    180: [("str", T_NAV,
          "// P2: Tehda Key possession gate coded below (key leg ->136 gated; do-not-possess ->274 kept open; sect136 Invisibility is retained-discipline narrative, no gate coded there)\n"),
         _gate(136, KEY)],
    181: [("str", T_ITEM,
          "// P2: Riverboat Ticket forced Special record coded below (Record sentence; cap-discard exception)\n"
          + _forced_special("b23_has_ticket", "Riverboat Ticket"))],
    182: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(182, [(GH, 2)], [(3, 29), (None, 248)], "GH+2"))],
    183: [("str", T_LINK,
          _fp("riverbank narrative bridge (no loss sentence at this variant); single ->80 kept"))],
    184: [_hdr(184, "Sentinel rank gate coded below (Grand Weaponmastery+Sentinel leg ->306 gated; else leg ->113 puzzle kept open per source)"),
          _gate(306, GWM + " and " + SENT)],
    185: [("str", T_ITEM + T_LINK,
          "// P2: Stone Dagger optional Special take coded below (wish-to-keep/record sentence, counts toward cap); 1-link consumed here\n"
          + _tl_special("b23_has_stone_dagger", "Stone Dagger"))],
    187: [_hdr(187, "Grand Pathsmanship gate coded below (possess leg ->214 gated; do-not-possess ->315 kept open)"),
          _gate(214, PATHMAN)],
    188: [("str", T_ITEM,
          _fp("Kai-alchemy dest narrative (gate coded at sect198 origin leg); single ->86 kept"))],
    190: [_hdr(190, "Kai-surge gate coded below (surge leg ->172 gated; do-not-possess ->313 kept open)"),
          _gate(172, KAISURGE)],
    193: [("str", T_MEAL + T_ITEM + T_LINK,
          "// P2: farmer fee spend coded below (pay-the-farmer/erase-sum sentence, 8 Lune; arrival via gated sect52 pay leg, no double-count) + meal structure GrandHuntmastery-exempt basic coded below; 1-link consumed here\n"
          + _spend(193, 8, "Lune") + _meal_code(193))],
    194: [("str", T_ITEM,
          _fp("lost-ticket excuse narrative variant (ticket gate upstream at sect46); single ->332 kept"))],
    195: [("str", T_ITEM,
          "// P2: wild laumspur coded below (discover-enough-for-3-potions sentence, direct capped gain; draft -3 END survivor print below)\n"
          + _laum_gain(195))],
    196: [("str", T_LINK,
          "// P2: FP (draft -4 END already coded and kept -- survivor print below)\n")],
    197: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(197, [(DAGGER, 2)], [(5, 21), (None, 4)], "Dagger-held +2"))],
    198: [("str", T_ITEM,
          "// P2: Sentinel rank gates coded below (Elementalism+Sentinel leg ->23 gated / Kai-alchemy leg ->188 gated; rank-or-decline ->232 kept open)\n"),
         _gate(23, ELEM + " and " + SENT), _gate(188, KAICH)],
    199: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(199, [(GH, 1)], [(4, 68), (None, 328)], "GH+1"))],
    200: [_hdr(200, "Sentinel rank gate coded below (Herbmastery+Sentinel leg ->259 gated; yet-to-attain ->151 kept open)"),
          _gate(259, HERB + " and " + SENT)],
    202: [("str", T_GOLD + T_ITEM,
          _fp("fare pouch of 50 Orla and horses are Karvas/NPC funds (20-Orla fare context; no b23_pay_lune spend here -- offer-money leg narrative, all-money wipe coded at dest sect346)"))],
    204: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(204, [(ANIMAL, 2), (GN, 1)], [(1, 319), (6, 158), (None, 5)], "Animal+2 GN+1"))],
    205: [("str", T_ITEM,
          _fp("Magi-magic dest narrative (gate coded at sect12 origin leg); single ->250 kept"))],
    206: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(206, [(GH, 2)], [(4, 29), (None, 160)], "GH+2"))],
    209: [("regex", r"// TODO\(mech-gold\)\n// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _bribe(209, 7, 141, 347, "blacksmith"))],
    210: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(210, [(GH, 1)], [(4, 96), (None, 269)], "GH+1"))],
    211: [("str", T_ITEM,
          "// P2: confiscation recovery coded below (erase-asterisks sentence) + cell discoveries coded as cap-honest forced gains (Bow/6 Arrows/1 Meal/Spear/Axe)\n"
          + _cell(211, 6, True))],
    212: [("str", T_ITEM + T_LINK,
          "// P2: river losses coded below (lost-1-Special deterministic pool / lose-1-Weapon / lose-2-Backpack, own-choice inexpressible; half Belt Pouch money lost as floor-half snapshot) + draft -2 END survivor print below; 1-link consumed here\n"
          + _lose_one_special_loud(212) + _lose_one_weapon_loud(212) + _lose_two_pack(212)
          + "~ temp pre212 = gold\n"
          + "~ gold = gold / 2\n"
          + "{\"\"}**Lost half Belt Pouch money: {pre212 - gold} Lune. Pouch: {gold}/200 Lune.**\n")],
    215: [("str", T_MEAL + T_LINK,
          _meal_comment(215, "; 1-link consumed by meal, single ->267 kept"))],
    220: [("str", T_MEAL,
          _meal_comment(220))],
    221: [("str", T_MEAL + T_ITEM + T_LINK,
          "// P2: bridge-toll spend coded below (pockets-your-money/erase-amount sentence, 40 Lune; arrival via gated sect155 pay leg) + meal structure GrandHuntmastery-exempt basic coded below; 1-link consumed here\n"
          + _spend(221, 40, "Lune") + _meal_code(221))],
    222: [_hdr(222, "Kai-alchemy gate coded below (use leg ->65 gated; choose-not ->181 kept open)"),
          _gate(65, KAICH)],
    223: [_hdr(223, "Curing cost -2 END coded below (use-of-skill-costs sentence; P1 mech_untodoed debt emptied)"),
          ("str", "-> sect88\n",
          "// P2: Curing -2 END coded below\n" + _loss(2) + "-> sect88\n")],
    224: [("str", T_ITEM + T_LINK,
          "// P2: Backpack loss coded below as deterministic lose-1 (second-on-list position inexpressible, B21 precedent); 1-link consumed here\n"
          + _lose_one_loud(224))],
    226: [_hdr(226, "Kai-alchemy gate coded below (use leg ->14 gated; choose-not ->260 kept open)"),
          _gate(14, KAICH)],
    231: [("str", T_ITEM,
          "// P2: Rope-use erase coded below (if-you-made-use-of-a-Rope-erase-it conditional; possession proxy -- Rope held at the climb sect is erased, B22 possession-proxy precedent)\n"
          "{ b23_has_rope == 1:\n"
          "    ~ b23_has_rope = 0\n"
          "    {\"\"}**Rope used in the climb: erased (Backpack).**\n"
          "}\n")],
    232: [("str", T_ITEM,
          _fp("decline-dest narrative (gate coded at sect198 origin); single ->86 kept"))],
    233: [("str", T_ITEM,
          "// P2: Dagger-snap erase coded below (if-you-used-a-Dagger-blade-snapped conditional; possession proxy as sect231) + Kai-alchemy gate coded below (possess leg ->228 gated; do-not ->175 kept open)\n"
          "{ weapons ? Dagger:\n"
          "    ~ drop_weapon(Dagger)\n"
          "    {\"\"}**Dagger blade snapped picking the lock: Dagger erased (Weapon). Weapons: {weapons}.**\n"
          "}\n"),
         _gate(228, KAICH)],
    239: [("str", T_HAND,
          "// P2: RNT parity END loss coded below after the draft roll (odd -3 / even -5 per source pick sentence)\n"),
         ("str", "~ temp roll = roll_rnt()\n",
          "~ temp roll = roll_rnt()\n" + _parity_loss(239, 3, 5))],
    241: [("str", T_ITEM,
          "// P2: Ren payment coded below (abandon-the-Ren/erase-these sentence = 20 Ren = 8 Lune booked here; arrival via gated sect266 Ren leg)\n"
          + _spend(241, 8, "Lune (20 Ren)"))],
    243: [("str", T_GOLD + T_NAV,
          _fp("coins-shown scene (offer leg is the sect112 bribe tunnel; put-coins-back leg kept)")),
         _gate(112, "gold >= 8")],
    245: [("str", T_MEAL,
          "// P2: meal structure NO Grand-Huntmastery exemption coded below (sect245 source sentence states no unless-clause, verified per-sect; b23_require_meal_forced)\n"
          + _meal_code_forced(245))],
    246: [("str", T_ITEM + T_LINK,
          "// P2: guard-pocket loot tunnel coded below (NOT a shop -- source is a pocket search: keep-any loop 20 Ren = 8 Lune / Dagger weapon-cap gate / 1 Laumspur dose); 1-link consumed here\n"
          "- (loot246)\n"
          "+ { gold < 200 and b23_took_ren246 == 0 } [Take 20 Ren.] **Take 20 Ren.** ->\n"
          "    ~ b23_took_ren246 = 1\n"
          "    ~ temp tg246 = b23_gain_lune(8)\n"
          "    **Gained {tg246} of 8 Lune (20 Ren). Pouch: {gold}/200 Lune.**\n"
          "    -> loot246\n"
          "+ { weapons ? Dagger == 0 and b23_weapons_total() < 2 } [Take Dagger.] **Take Dagger.** ->\n"
          "    ~ add_weapon(Dagger)\n"
          "    **Took Dagger (Weapon). Weapons: {weapons}.**\n"
          "    -> loot246\n"
          "+ { has_backpack == 1 and b23_took_laum246 == 0 and (pack ? Herbs or pack_used() < pack_cap) } [Take Potion of Laumspur.] **Take Potion of Laumspur.** ->\n"
          "    ~ b23_took_laum246 = 1\n"
          "    ~ temp lg246 = laumspur\n"
          "    ~ add_laumspur(1)\n"
          "    **Took Potion of Laumspur (+{laumspur - lg246} dose). Herbs: {laumspur} doses.**\n"
          "    -> loot246\n"
          "+ [Leave the loot.] **Leave the loot.** ->\n"
          "-\n")],
    247: [("str", T_ITEM + T_LINK,
          "// P2: total confiscation coded below (Marshal confiscates Weapons + Kai Weapon + Backpack + all Special Items asterisk-held; Belt Pouch left); 1-link consumed here\n"
          + _confiscate())],
    248: [("str", T_MEAL + T_LINK,
          _meal_comment(248, "; 1-link consumed by meal, single ->340 kept"))],
    249: [("str", T_EVADE,
          "// P2: evade-deferred resolved as branch (return-fire ->278 / attempt-evade ->133 kept open; arrow spend is P4 debt, evade-rounds pricing is P5)\n")],
    250: [("str", T_ITEM + T_NAV,
          "// P2: Sadanzo Scroll possession gate coded below (scroll leg ->61 gated; do-not-possess ->296 kept open)\n"),
         _gate(61, SCROLL)],
    252: [("str", T_ITEM,
          _fp("seal retrieve/return narrative (Sadanzo Seal take coded at sect288 tunnel; no gate leg or cost sentence in source); single ->55 kept"))],
    255: [("str", T_MEAL + T_LINK,
          _meal_comment(255, "; draft -2 END survivor print below; 1-link consumed by meal"))],
    259: [("str", T_ITEM + T_LINK,
          "// P2: offered-Meal take coded below (accept-his-offer +1 Meal tunnel choice, capped actual via add_meals_partial; decline choice falls through to single ->47 kept); 1-link consumed here\n"
          "+ { has_backpack == 1 and pack_used() < pack_cap } [Accept his offer (+1 Meal).] **Accept his offer.** ->\n"
          "    ~ temp mg259 = add_meals_partial(1)\n"
          "    **Gained {mg259} Meal. Meals: {meals}.**\n"
          "+ [Decline his offer.] **Decline his offer.** ->\n"
          "-\n")],
    260: [("str", T_GOLD + T_NAV,
          _fp("bribe-offer scene narration (bribe tunnel coded at dest sect209; base-2GC possession gate gold>=8 coded on the offer leg below; choose-not leg kept)")),
         _gate(209, "gold >= 8")],
    261: [("str", T_LINK,
          "// P2: FP (draft -3 END already coded and kept -- survivor print below)\n")],
    262: [("str", T_ITEM,
          "// P2: FP (draft -2 END already coded and kept -- survivor print below; surrender narrative ->130 confiscation coded there)\n")],
    264: [("str", T_ITEM,
          _fp("seal retrieve/offer/return narrative as sect252 (no gate leg or cost sentence); single ->55 kept"))],
    266: [("str", T_GOLD,
          "// P2: ale-payment possession gates coded below (2-Gold-Crowns leg ->37 gated gold>=8, spend booked at dest sect37; 20-Ren leg ->241 gated gold>=8, booked at dest sect241 erase sentence)\n"),
         _gate(37, "gold >= 8"), _gate(241, "gold >= 8")],
    268: [("str", T_LINK,
          _fp("riverbank/composure narrative bridge; single ->51 kept"))],
    269: [("str", T_LINK,
          "// P2: FP (draft -1 END already coded and kept -- survivor print below)\n")],
    271: [_hdr(271, "Kai-alchemy gate coded below (possess leg ->228 gated; do-not-possess ->175 kept open)"),
          _gate(228, KAICH)],
    273: [("str", T_LINK,
          "// P2: FP (draft -2 END already coded and kept -- survivor print below)\n")],
    274: [_hdr(274, "Kai-alchemy gate coded below (possess leg ->336 gated; choose-not ->76 kept open)"),
          _gate(336, KAICH)],
    276: [("str", T_GOLD,
          _fp("put-coins-back narrative (no spend sentence in source); single ->187 kept"))],
    280: [("str", T_ITEM,
          _fp("hosted reviving-meal narrative carries no Meal-unit txn; road/riverboat legs kept"))],
    283: [("str", T_ITEM,
          _fp("answer-choices narration duplicate of sect125 (no item txn); legs kept"))],
    288: [("str", T_ITEM,
          "// P2: treasure takes coded below (decide-to-take Backpack tunnel: Golden Hunting Horn / Jewelled Tankard / Sadanzo Seal one-shot pack toggles; single ->178 kept)\n"
          "- (treas288)\n"
          "+ { has_backpack == 1 and pack_used() < pack_cap and b23_has_golden_horn == 0 } [Take Golden Hunting Horn.] **Take Golden Hunting Horn.** ->\n"
          "    ~ b23_has_golden_horn = 1\n"
          "    **Took Golden Hunting Horn (Backpack).**\n"
          "    -> treas288\n"
          "+ { has_backpack == 1 and pack_used() < pack_cap and b23_has_jewelled_tankard == 0 } [Take Jewelled Tankard.] **Take Jewelled Tankard.** ->\n"
          "    ~ b23_has_jewelled_tankard = 1\n"
          "    **Took Jewelled Tankard (Backpack).**\n"
          "    -> treas288\n"
          "+ { has_backpack == 1 and pack_used() < pack_cap and b23_has_seal == 0 } [Take Sadanzo Seal.] **Take Sadanzo Seal.** ->\n"
          "    ~ b23_has_seal = 1\n"
          "    **Took Sadanzo Seal (Backpack).**\n"
          "    -> treas288\n"
          "+ [Leave the treasures.] **Leave the treasures.** ->\n"
          "-\n")],
    290: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(290, [], [(2, 268), (7, 149), (None, 341)], "no mods (verified)"))],
    292: [_hdr(292, "Sentinel rank gate coded below (Grand Pathsmanship+Sentinel leg ->348 gated; yet-to-attain ->238 kept open)"),
          _gate(348, PATHMAN + " and " + SENT)],
    293: [("str", T_NAV,
          "// P2: Sadanzo Scroll possession gate coded below (scroll leg ->126 gated; do-not-possess ->317 kept open)\n"),
         _gate(126, SCROLL)],
    295: [("str", T_MEAL + T_ITEM + T_LINK,
          _meal_comment(295, "; Curing narrative carries no END cost sentence here; item/1-link FP consumed by meal"))],
    296: [("str", T_ITEM,
          _fp("fleeing-aftermath narrative (scroll-not path combat aftermath); single ->270 kept"))],
    299: [("str", T_ITEM,
          _fp("rendezvous narrative (Caeno-veteran dest from sect1); single ->90 kept"))],
    300: [_hdr(300, "Kai-screen gate coded below (possess leg ->218 gated; do-not-possess ->196 kept open)"),
          _gate(218, KAISCREEN)],
    302: [("str", T_ITEM,
          _fp("rope-locker/helm choice narrative duplicate (no item txn); legs kept"))],
    304: [("str", T_MEAL + T_LINK,
          _meal_comment(304, "; 1-link consumed by meal, single ->340 kept"))],
    309: [("str", T_ITEM,
          "// P2: Riverboat Ticket forced Special record coded below (Record sentence; cap-discard exception)\n"
          + _forced_special("b23_has_ticket", "Riverboat Ticket"))],
    310: [("str", T_ITEM,
          "// P2: wild laumspur coded below (find-enough-for-3-potions sentence, direct capped gain)\n"
          + _laum_gain(310))],
    311: [_hdr(311, "Elementalism gate coded below (possess leg ->182 gated; choose-not ->206 kept open)"),
          _gate(182, ELEM)],
    312: [("str", T_LINK,
          "// P2: FP (draft -3 END already coded and kept -- survivor print below)\n")],
    314: [("str", T_ITEM + T_HAND,
          "// P2: RNT parity END loss coded below after the draft roll (odd -4 / even -7 per source pick sentence, Kai-screen -2 reduction where possessed); item marker consumed here\n"),
         ("str", "~ temp roll = roll_rnt()\n",
          "~ temp roll = roll_rnt()\n" + _parity314())],
    316: [_hdr(316, "Kai-surge gate coded below (surge leg ->172 gated; do-not-possess ->313 kept open)"),
          _gate(172, KAISURGE)],
    320: [("str", T_ITEM,
          "// P2: Riverboat Ticket forced Special record coded below (Record sentence; cap-discard exception)\n"
          + _forced_special("b23_has_ticket", "Riverboat Ticket"))],
    321: [("str", T_GOLD,
          _fp("queue-choice narration (Torq clerk exchange is coded at sect74 via sect334 leg; reeve queue ->127 kept); legs kept"))],
    324: [("str", T_ITEM,
          "// P2: confiscation recovery coded below (erase-asterisks sentence) + cell discoveries coded as cap-honest forced gains (Bow/3 Arrows/1 Meal variant list)\n"
          + _cell(324, 3, False))],
    325: [("str", T_MEAL + T_GOLD + T_ITEM + T_LINK,  # Dec 11: +T_GOLD (shared-draft list para)
          "// P2: soldier loot tunnel coded below (keep-any loop: 30 Ren = 12 Lune / Spear / Sword / Dagger weapon-cap gates / Rice Wine + Ivory Comb Backpack toggles / 1 Meal) + meal structure GrandHuntmastery-exempt basic coded below; 1-link consumed here\n"
          "- (loot325)\n"
          "+ { gold < 200 and b23_took_ren325 == 0 } [Take 30 Ren.] **Take 30 Ren.** ->\n"
          "    ~ b23_took_ren325 = 1\n"
          "    ~ temp tg325 = b23_gain_lune(12)\n"
          "    **Gained {tg325} of 12 Lune (30 Ren). Pouch: {gold}/200 Lune.**\n"
          "    -> loot325\n"
          "+ { weapons ? Spear == 0 and b23_weapons_total() < 2 } [Take Spear.] **Take Spear.** ->\n"
          "    ~ add_weapon(Spear)\n"
          "    **Took Spear (Weapon). Weapons: {weapons}.**\n"
          "    -> loot325\n"
          "+ { weapons ? Sword == 0 and b23_weapons_total() < 2 } [Take Sword.] **Take Sword.** ->\n"
          "    ~ add_weapon(Sword)\n"
          "    **Took Sword (Weapon). Weapons: {weapons}.**\n"
          "    -> loot325\n"
          "+ { weapons ? Dagger == 0 and b23_weapons_total() < 2 } [Take Dagger.] **Take Dagger.** ->\n"
          "    ~ add_weapon(Dagger)\n"
          "    **Took Dagger (Weapon). Weapons: {weapons}.**\n"
          "    -> loot325\n"
          "+ { has_backpack == 1 and pack_used() < pack_cap and b23_has_rice_wine == 0 } [Take Bottle of Rice Wine.] **Take Bottle of Rice Wine.** ->\n"
          "    ~ b23_has_rice_wine = 1\n"
          "    **Took Bottle of Rice Wine (Backpack).**\n"
          "    -> loot325\n"
          "+ { has_backpack == 1 and pack_used() < pack_cap and b23_took_meal325 == 0 } [Take 1 Meal.] **Take 1 Meal.** ->\n"
          "    ~ b23_took_meal325 = 1\n"
          "    ~ temp mg325 = add_meals_partial(1)\n"
          "    **Took {mg325} Meal. Meals: {meals}.**\n"
          "    -> loot325\n"
          "+ { has_backpack == 1 and pack_used() < pack_cap and b23_has_ivory_comb == 0 } [Take Ivory Comb.] **Take Ivory Comb.** ->\n"
          "    ~ b23_has_ivory_comb = 1\n"
          "    **Took Ivory Comb (Backpack).**\n"
          "    -> loot325\n"
          "+ [Leave the loot.] **Leave the loot.** ->\n"
          "-\n"
          + _meal_code(325))],
    326: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(326, [(GH, 3)], [(0, 225), (5, 333), (None, 219)], "GH+3"))],
    327: [("str", T_LINK,
          _fp("test-passed narrative bridge (no txn); single ->131 kept"))],
    328: [("str", T_LINK,
          "// P2: FP (draft -3 END already coded and kept -- survivor print below)\n")],
    329: [("str", T_MEAL + T_ITEM + T_LINK,
          "// P2: sleep restore coded below (refreshed-alert +3 sentence) + meal structure GrandHuntmastery-exempt basic coded below; item/1-link consumed here\n"
          + _restore(329, 3) + _meal_code(329))],
    330: [("str", T_ITEM + T_HAND,
          "// P2: RNT parity END loss coded below after the draft roll (odd -3 / even -1 per source pick sentence); item marker consumed here\n"),
         ("str", "~ temp roll = roll_rnt()\n",
          "~ temp roll = roll_rnt()\n" + _parity_loss(330, 3, 1))],
    331: [("str", T_ITEM,
          _fp("Curing narrative carries no END cost sentence at this sect (contrast sects9/57/158/223); single ->124 kept"))],
    333: [("str", T_ITEM + T_LINK,
          "// P2: Backpack loss coded below as deterministic lose-1 (erase-any-one-of-your-choice sentence; own-choice inexpressible, B21 precedent); 1-link consumed here\n"
          + _lose_one_loud(333))],
    335: [_hdr(335, "Sentinel rank gates coded below (Bardsmanship+Flute+Sentinel leg ->81 gated / Kai-surge leg ->344 gated; yet-to-attain ->25 kept open)"),
          _gate(81, BARD + " and b23_has_flute == 1 and " + SENT), _gate(344, KAISURGE)],
    346: [("str", T_ITEM + T_LINK,
          "// P2: all-money hand-over coded below (hand-over-all/erase-everything sentence: pouch wiped to 0 with snapshot actual print); 1-link consumed here\n"
          "~ temp pre346 = gold\n"
          "~ gold = 0\n"
          "{\"\"}**Handed over all money: lost {pre346} Lune (Belt Pouch erased). Pouch: {gold}/200 Lune.**\n")],
    347: [_hdr(347, "bribe spend coded below (pockets-your-bribe sentence; counter from sect209 tunnel)"),
          ("str", "-> sect187\n",
          _bribe_pay(347, "blacksmith pockets the bribe") + "-> sect187\n")],
}

# Survivor prints for draft-coded fixed END losses (amounts unchanged;
# print block mirrors the _loss shape, B22 P2 pattern).
SURVIVOR_LOSS = {7: 3, 8: 1, 15: 1, 24: 5, 33: 3, 38: 5, 49: 10, 68: 5,
                 79: 1, 96: 3, 105: 2, 146: 3, 152: 6, 195: 3, 196: 4,
                 212: 2, 255: 2, 261: 3, 262: 2, 269: 1, 273: 2, 312: 3,
                 328: 3}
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
    """Split long sects into pages (cut block per sid, B22 P2 pattern)."""
    targets = {12: (3,), 35: (1,), 48: (2,), 55: (1, 2), 70: (4, 6),
               90: (2,), 124: (8,), 132: (4,), 162: (4,), 170: (4, 5),
               174: (1,), 187: (4,), 220: (2,), 226: (3,), 280: (3,),
               283: (3,), 323: (4,), 325: (4,), 331: (5,), 340: (2,)}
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
PATCHES.setdefault(4, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(246, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))

def main():
    errors = []
    patches = {k: v for k, v in PATCHES.items() if v}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 23 first (then enrich_p1)")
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
    for _sid, _need in ((130, "b23_gear_confiscated = 1"),
                        (130, "b23_arrows = 0"),
                        (247, "b23_gear_confiscated = 1"),
                        (247, "b23_arrows = 0"),
                        (39, "b23_gear_confiscated = 0"),
                        (131, "b23_gear_confiscated = 0"),
                        (131, "lw_end + 3"),
                        (150, "b23_gear_confiscated = 0"),
                        (211, "b23_gear_confiscated = 0"),
                        (324, "b23_gear_confiscated = 0"),
                        (166, "shop166"),
                        (166, "b23_pay_lune(32)"),
                        (120, "sell120"),
                        (120, "b23_gain_lune(24)"),
                        (37, "b23_pay_lune(8)"),
                        (74, "b23_torqs"),
                        (161, "b23_torqs > 0"),
                        (112, "bribe112"),
                        (209, "bribe209"),
                        (141, "b23_bribe_gc * 4"),
                        (26, "b23_pay_lune(b23_bribe_gc * 4)"),
                        (347, "b23_pay_lune(b23_bribe_gc * 4)"),
                        (65, "b23_has_ticket = 1"),
                        (75, "b23_has_scroll = 1"),
                        (185, "b23_has_stone_dagger"),
                        (198, "b23_is_sentinel()"),
                        (63, "b23_is_sentinel()"),
                        (73, "b23_is_sentinel()"),
                        (184, "b23_is_sentinel()"),
                        (200, "b23_is_sentinel()"),
                        (292, "b23_is_sentinel()"),
                        (335, "b23_is_sentinel()"),
                        (245, "b23_require_meal_forced()"),
                        (32, "b23_require_meal()"),
                        (193, "b23_pay_lune(8)"),
                        (221, "b23_pay_lune(40)"),
                        (241, "b23_pay_lune(8)"),
                        (346, "pre346"),
                        (9, "lw_end = lw_end - 2"),
                        (57, "lw_end = lw_end - 3"),
                        (223, "lw_end = lw_end - 2"),
                        (124, "add_meals_partial(2)"),
                        (212, "b23_lose_one_special()"),
                        (4, "b23_gain_lune(40)"),
                        (246, "loot246"),
                        (288, "treas288"),
                        (46, "b23_has_ticket == 1"),
                        (155, "gold >= 40"),
                        (28, "roll28"),
                        (40, "roll40"),
                        (51, "b23_has_elementalism"),
                        (66, "weapons ? Dagger"),
                        (114, "roll114"),
                        (314, "KaiScreen"),
                        (77, "lw_end + 6"),
                        (329, "lw_end + 3"),
                        (8, "add_laumspur(3)"),
                        (132, "b23_has_tehda_key = 1"),
                        (145, "b23_has_tehda_key = 1")):
        if _need not in _tables.get(_sid, ""):
            errors.append(f"sect{_sid} P2 gate missing ({_need})")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p2: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (B22 pattern): in-pipeline p2 sees the P5-owned
    # TODOs; a final-chunk standalone rerun sees fewer/0.
    _deferred = {"immunity": 7, "temp-mods": 12}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"P2 TODO remaining {dict(sorted(counts.items()))} (want only deferred immunity7/temp-mods12, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
