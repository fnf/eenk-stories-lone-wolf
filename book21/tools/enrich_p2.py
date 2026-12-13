#!/usr/bin/env python3
"""P2 gates/takes/gold/meals/drains enrichment for Book 21 draft (idempotent).

Re-derived for B21 from B21 source maintext (Dec 10; see decisions.log
p2-*). B20 P2 method mirrored (TODO->comment/code at the TODO anchor,
visibility gates with open fallback kept, deterministic losses,
survivor prints, readability splits); every sect number/amount below
is B21-censused, never copied from B20. B20-only mechanisms with no
B21 counterpart are dropped (Platinum/Sommerswerd/Skarn-Ska/Tome
chains, portal-coin spends); B21-only mechanisms coded fresh: LIVE
Gold at print scale (spends at erase/deduct/hand-over sentences,
gains at settled-sum sentences, possession gates, room tiers
sects34/321 with barter fallback, haggle sect79->7, treasure sell
chain sects310/54/134/201/298, sell-man loop sect155), Moonstone
forced Special record sect1 (counts to 12, no cap exception),
treasure trio takes sects108/117/215 + Temujun Ring sect102,
offering platform sect251 legs coded at dests 103/182/277,
Cowana doses sect317 (+Herbmastery header gates sects65/224),
new-discipline gate toggles (Astrology/Herbmastery/Elementalism/
Bardsmanship VARs, wizard wiring P3), shop loops sects7/62/142/
151/324 (+253 Meal buy) at source prices, Alether shop-take coded
(drink hook deferred P5), 4 flat/END-mod RNT bands coded (15
discipline-dependent hand-RNT sects deferred P3), deterministic
restores sects28/159 (+8/52/132/347) clearing mech_untodoed_allow,
pre-combat losses at immunity sects43/120/204/248/266/279 (immunity
TODOs kept P5).

Clears the P2-owned TODO categories after P1 to 0 except the
documented deferrals: hand-rnt 15 (P3 wizard), immunity 13 +
temp-mods 5 + evade-rounds 2 (P5), mech-item 2 on the deferred
RNT sects126/212 (consumed with the RNT at P3). Meals: exactly 12
forced GH-exempt sects coded basic via b21_require_meal (P3 owns
print/variant upgrades); meal gains sects132/242/249/330/347.
Readability splits: sects287/150/281/235/344/1/290/232, all
// P2: split long (B20 P2 owned splits). Requires book21/rules.ink
P2(B21) additions (moonstone/treasure/shop/new-disc/Cowana toggles
wired into pack_used/special_count/lose-one/reset + no-meal/weapon/
offerable helpers; b21_pay_gold/b21_require_meal already present).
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
BOOK21 = HERE.parent
FULL = BOOK21 / "build" / "full"
CHUNKS = book_paths(BOOK21).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"

T_ITEM = "// TODO(mech-item)\n"
T_GOLD = "// TODO(mech-gold)\n"
T_MEAL = "// TODO(mech-meal)\n"
T_LINK = "// TODO(1-link-other)\n"
T_NAV = "// TODO(nav-mech)\n"
T_EVADE = "// TODO(evade-deferred)\n"
T_HAND = "// TODO(hand-rnt)\n"
T_TRAIL = "// TODO(trailing)\n"

ELEM = "b21_has_elementalism == 1"
HERB = "b21_has_herbmastery == 1"


def _meal_code(sid):
    t = "ate%d" % sid
    return ("~ temp %s = b21_require_meal()\n" % t
            + "{ %s == 2:\n" % t
            + "    {\"\"}**Hunted a meal (Grand Huntmastery).**\n"
            + "}\n"
            + "{ %s == 1:\n" % t
            + "    {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ %s == 0:\n" % t
            + "    {\"\"}**Starved. Lost {b21_last_starve} END. (END: {lw_end})**\n"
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


def _tl_gold(sid, n):
    # R2: "up to" label (gate {gold<50} guarantees only headroom, cap-delta
    # print carries actual); singular Crown iff n == 1. R2 CRASH FIX: the
    # old template ended each choice branch with ->-> (tunnel return) in a
    # knot entered by normal divert -> inkcpp_cl runtime exception
    # "pop_frame when no frames exist" (B29 sect291 class; minimal-pattern
    # repro rc1). Branches now fall through to the "-" gather, which is
    # the intended flow (continuation below the gather diverts onward).
    word = "Gold Crown" if n == 1 else "Gold Crowns"
    return ("+ { gold < 50 } [Take up to %d %s.] **Take up to %d %s.** ->\n" % (n, word, n, word)
            + "    ~ temp tg%d = gold\n" % sid
            + "    ~ add_gold(%d)\n" % n
            + "    **Gained {gold - tg%d} {gold - tg%d == 1: Gold Crown | Gold Crowns}. Gold: {gold}/50.**\n" % (sid, sid)
            + "+ [Leave the Gold Crowns.] **Leave the Gold Crowns.** ->\n"
            + "-\n")


def _tl_meals(sid, n):
    word = "Meal" if n == 1 else "Meals"
    # R1: "up to" label (B19 form) -- gate guarantees >=1 slot only,
    # add_meals_partial print carries the actual count taken.
    # R2 CRASH FIX: branches fall through to "-" gather (no ->->; see
    # _tl_gold note -- normal-divert knot, tunnel return crashes inkcpp).
    return ("+ { has_backpack == 1 and pack_used() < pack_cap } [Take up to %d %s.] **Take up to %d %s.** ->\n" % (n, word, n, word)
            + "    ~ temp mg%d = add_meals_partial(%d)\n" % (sid, n)
            + "    **Took {mg%d} %s. Meals: {meals}.**\n" % (sid, word)
            + "+ [Leave the food.] **Leave the food.** ->\n"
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


def _erase_special(var, label):
    return ("{ " + var + " == 1:\n"
            + "    ~ " + var + " = 0\n"
            + "    {\"\"}**Erased " + label + " (Special).**\n"
            + "}\n")


def _gold_spend(sid, n):
    return ("~ temp paid%d = b21_pay_gold(%d)\n" % (sid, n)
            + "{\"\"}**Paid {paid%d} of %d {paid%d == 1: Gold Crown | Gold Crowns}. Gold: {gold}/50.**\n" % (sid, n, sid))


def _gold_gain(sid, n):
    return ("~ temp sg%d = gold\n" % sid
            + "~ add_gold(%d)\n" % n
            + "{\"\"}**Gained {gold - sg%d} {gold - sg%d == 1: Gold Crown | Gold Crowns}. Gold: {gold}/50.**\n" % (sid, sid))


def _meal_gain(sid, n):
    return ("~ temp mg%d = add_meals_partial(%d)\n" % (sid, n)
            + "{ mg%d > 0:\n" % sid
            + "    {\"\"}**Gained {mg%d} Meals. Meals: {meals}.**\n" % sid
            + "}\n"
            + "{ mg%d == 0:\n" % sid
            + "    {\"\"}**No pack space for Meals. Meals: {meals}.**\n"
            + "}\n")


def _lose_one_loud(sid):
    return ("~ temp got%d = b21_lose_one_pack_item()\n" % sid
            + "{ got%d == 1:\n" % sid
            + "    {\"\"}**Lost {b21_lost_item} (Backpack).**\n"
            + "}\n"
            + "{ got%d == 0:\n" % sid
            + "    {\"\"}**No Backpack items to lose.**\n"
            + "}\n")


def _lose_one_weapon_loud(sid):
    return ("~ temp gotw%d = b21_lose_one_weapon()\n" % sid
            + "{ gotw%d == 1:\n" % sid
            + "    {\"\"}**Lost {b21_lost_item} (Weapon). Weapons: {weapons}.**\n"
            + "}\n"
            + "{ gotw%d == 0:\n" % sid
            + "    {\"\"}**No Weapons to lose.**\n"
            + "}\n")


def _lose_n(n):
    return "-> b21_lose_n_pack_items(%d) ->\n" % n


def _offer(w):
    return "-> b21_offer_weapon(%s) ->\n" % w


def _fp(text):
    return "// P2: FP no txn (%s)\n" % text


def _indent(block, ind="    "):
    return "".join(ind + ln + "\n" for ln in block.splitlines())


SPECIAL_POOL = [("b21_has_temujun_ring", "Temujun's Ring"),
                ("b21_has_siyen_crown", "Siyen Crown"),
                ("b21_has_kutyan_emerald", "Kutyan Emerald"),
                ("b21_has_quiver", "Quiver")]


def _barter_block(sid, pack_n=2):
    # Deterministic barter cascade (own-choice items inexpressible):
    # pack_n Backpack Items -> 1 Weapon -> 1 Special (Moonstone/Iron Skull
    # protected from choiceless loss; see decisions.log p2-barter).
    # R1: rooms sects34/321 pass pack_n=1 (source barter sentence is
    # singular: "barter a normal Weapon, Backpack Item, or Special Item");
    # tithe sect143 keeps pack_n=2 per its source fallback sentence.
    out = "~ temp done%d = 0\n" % sid
    if pack_n == 1:
        out += ("{ done%d == 0 and pack_used() >= 1:\n" % sid
                + "    ~ done%d = 1\n" % sid
                + "    ~ temp bg%da = b21_lose_one_pack_item()\n" % sid
                + "    {\"\"}**Lost {b21_lost_item} (Backpack).**\n"
                + "}\n")
    else:
        out += ("{ done%d == 0 and pack_used() >= 2:\n" % sid
                + "    ~ done%d = 1\n" % sid
                + "    ~ temp bg%da = b21_lose_one_pack_item()\n" % sid
                + "    {\"\"}**Lost {b21_lost_item} (Backpack).**\n"
                + "    ~ temp bg%db = b21_lose_one_pack_item()\n" % sid
                + "    {\"\"}**Lost {b21_lost_item} (Backpack).**\n"
                + "}\n")
    out += ("{ done%d == 0:\n" % sid
            + "    ~ temp bw%d = b21_lose_one_weapon()\n" % sid
            + "    { bw%d == 1:\n" % sid
            + "        ~ done%d = 1\n" % sid
            + "        {\"\"}**Lost {b21_lost_item} (Weapon). Weapons: {weapons}.**\n"
            + "    }\n"
            + "}\n")
    for var, label in SPECIAL_POOL:
        out += ("{ done%d == 0 and %s == 1:\n" % (sid, var)
                + "    ~ %s = 0\n" % var
                + "    ~ done%d = 1\n" % sid
                + "    {\"\"}**Erased %s (Special).**\n" % label
                + "}\n")
    out += ("{ done%d == 0:\n" % sid
            + "    {\"\"}**Nothing to barter.**\n"
            + "}\n")
    return out


def _buy_toggle(sid, idx, var, label, price, price_label=None, price_expr=None, extra_cond="", mark_var=None):
    pe = price_expr if price_expr is not None else str(price)
    pl = price_label if price_label is not None else pe
    cond = "gold >= %s and has_backpack == 1 and pack_used() < pack_cap and %s == 0" % (pe, var)
    if extra_cond:
        cond += " and " + extra_cond
    word = "Gold Crown" if pl == "1" else "Gold Crowns"  # R2: singular at price 1
    mark = ("    ~ %s = 1\n" % mark_var) if mark_var else ""  # R3: sect7 visit marker
    return ("+ { %s } [Buy %s (%s %s).] **Buy %s (%s %s).** ->\n" % (cond, label, pl, word, label, pl, word)
            + "    ~ temp paid%d_%d = b21_pay_gold(%s)\n" % (sid, idx, pe)
            + "    ~ %s = 1\n" % var
            + mark
            + "    **Paid {paid%d_%d} {paid%d_%d == 1: Gold Crown | Gold Crowns}. Bought %s. Gold: {gold}.**\n" % (sid, idx, sid, idx, label)
            + "    -> shop%d\n" % sid)


def _buy_weapon(sid, idx, token, label, price, print_note=""):
    cond = "gold >= %d and weapons ? %s == 0 and b21_weapons_total() < 2" % (price, token)
    word = "Gold Crown" if price == 1 else "Gold Crowns"  # R2: singular at price 1
    return ("+ { %s } [Buy %s (%d %s).] **Buy %s (%d %s).** ->\n" % (cond, label, price, word, label, price, word)
            + "    ~ temp paid%d_%d = b21_pay_gold(%d)\n" % (sid, idx, price)
            + "    ~ add_weapon(%s)\n" % token
            + "    **Paid {paid%d_%d} {paid%d_%d == 1: Gold Crown | Gold Crowns}. Bought %s. Weapons: {weapons}. Gold: {gold}.**\n" % (sid, idx, sid, idx, label + print_note)
            + "    -> shop%d\n" % sid)


def _buy_laumspur(sid, idx, price, price_expr=None, price_label=None, mark_var=None):
    pe = price_expr if price_expr is not None else str(price)
    pl = price_label if price_label is not None else pe
    cond = "gold >= %s and has_backpack == 1 and (pack ? Herbs or pack_used() < pack_cap)" % pe
    mark = ("    ~ %s = 1\n" % mark_var) if mark_var else ""  # R3: sect7 visit marker
    return ("+ { %s } [Buy Potion of Laumspur (%s Gold Crowns).] **Buy Potion of Laumspur (%s Gold Crowns).** ->\n" % (cond, pl, pl)
            + "    ~ temp paid%d_%d = b21_pay_gold(%s)\n" % (sid, idx, pe)
            + "    ~ add_laumspur(1)\n"
            + mark
            + "    **Paid {paid%d_%d} Gold Crowns. Bought Potion of Laumspur (1 dose). Herbs: {laumspur} doses. Gold: {gold}.**\n" % (sid, idx)
            + "    -> shop%d\n" % sid)


def _buy_arrows3(sid, idx):
    # R1: arrow buy records the Quiver if not held (B20 sect260 R6 /
    # B18 _quiver_take form; equipmnt requires Quiver+Arrow to fire,
    # and the wizard warning promises a later-found Quiver).
    return ("+ { gold >= 1 and b21_arrows <= 3 } [Buy 3 Arrows (1 Gold Crown).] **Buy 3 Arrows (1 Gold Crown).** ->\n"
            + "    ~ temp paid%d_%d = b21_pay_gold(1)\n" % (sid, idx)
            + "    { b21_has_quiver == 0:\n"
            + "        ~ b21_has_quiver = 1\n"
            + "        {\"\"}**Took Quiver (Special).**\n"
            + "    }\n"
            + "    ~ b21_arrows = b21_arrows + 3\n"
            + "    **Paid {paid%d_%d} Gold Crown. Bought 3 Arrows. Arrows: {b21_arrows}. Gold: {gold}.**\n" % (sid, idx)
            + "    -> shop%d\n" % sid)


def _buy_arrow1(sid, idx):
    # R1: see _buy_arrows3 (Quiver recorded on arrow take).
    return ("+ { gold >= 1 and b21_arrows < 6 } [Buy 1 Arrow (1 Gold Crown).] **Buy 1 Arrow (1 Gold Crown).** ->\n"
            + "    ~ temp paid%d_%d = b21_pay_gold(1)\n" % (sid, idx)
            + "    { b21_has_quiver == 0:\n"
            + "        ~ b21_has_quiver = 1\n"
            + "        {\"\"}**Took Quiver (Special).**\n"
            + "    }\n"
            + "    ~ b21_arrows = b21_arrows + 1\n"
            + "    **Paid {paid%d_%d} Gold Crown. Bought 1 Arrow. Arrows: {b21_arrows}. Gold: {gold}.**\n" % (sid, idx)
            + "    -> shop%d\n" % sid)


def _shop7():
    i = 0
    # R3: per-visit purchase marker (reset at sect7 entry, set by every buy
    # leg) gates the decline-to-79 haggle leg -- the source decline wording
    # is "do not wish to buy anything", so haggling after buying is closed.
    out = "~ b21_bought7 = 0\n"
    out += "- (shop7)\n"
    out += _buy_laumspur(7, i, 3, price_expr="3 - b21_haggle7", price_label="{3 - b21_haggle7}", mark_var="b21_bought7")
    i += 1
    for var, label in (("b21_has_alether", "Potion of Alether"),
                       ("b21_has_mustow", "Potion of Mustow"),
                       ("b21_has_sebaris", "Potion of Sebaris")):
        out += _buy_toggle(7, i, var, label, 3, price_label="{3 - b21_haggle7}", price_expr="3 - b21_haggle7", mark_var="b21_bought7")
        i += 1
    out += "+ [Leave the shop.] **Leave the shop.** -> sect221\n"
    out += "+ {b21_bought7 == 0} [Do not wish to buy anything from this stall.] **Do not wish to buy anything from this stall.** -> sect79\n"
    return out


def _shop62():
    out = "- (shop62)\n"
    for i, (var, label, price) in enumerate((
            ("b21_has_rope", "Rope", 3), ("b21_has_blanket", "Blanket", 2),
            ("b21_has_hourglass", "Hourglass", 3), ("b21_has_tinderbox", "Tinderbox", 2),
            ("b21_has_spyglass", "Spyglass", 2))):
        out += _buy_toggle(62, i, var, label, price)
    out += "+ [Leave the shop.] **Leave the shop.** -> sect17\n"
    return out


def _shop142():
    out = "- (shop142)\n"
    out += _buy_weapon(142, 0, "Dagger", "Dagger", 1)
    i = 1
    for var, label in (("b21_has_scented_oil", "Scented Oil"), ("b21_has_candles", "3 Candles"),
                       ("b21_has_slippers", "Slippers"), ("b21_has_copper_cup", "Copper Cup"),
                       ("b21_has_rope", "Rope"), ("b21_has_lantern", "Lantern"),
                       ("b21_has_lyre", "Lyre"), ("b21_has_chalk_ball", "Ball of Chalk")):
        out += _buy_toggle(142, i, var, label, 1)
        i += 1
    out += _buy_arrows3(142, i)
    out += "+ [Leave the vendor.] **Leave the vendor.** ->\n"
    out += "-\n"  # R2 CRASH FIX: no ->-> (normal-divert knot; falls through to road legs)
    return out


def _shop151():
    out = "- (shop151)\n"
    out += _buy_weapon(151, 0, "Broadsword", "Broadsword", 8)
    out += _buy_weapon(151, 1, "Warhammer", "Warhammer", 7)
    out += _buy_weapon(151, 2, "Dagger", "Dagger", 3)
    out += _buy_weapon(151, 3, "Axe", "Axe", 8)
    out += _buy_weapon(151, 4, "Sword", "Short Sword", 4,
                       print_note=" (recorded as Sword; Armory has no ShortSword token)")
    out += _buy_arrow1(151, 5)
    out += "+ [Leave the shop.] **Leave the shop.** -> sect17\n"
    return out


def _shop324():
    out = "- (shop324)\n"
    out += _buy_laumspur(324, 0, 3)
    out += _buy_toggle(324, 1, "b21_has_gallowbrush", "Potion of Gallowbrush", 3)
    out += _buy_toggle(324, 2, "b21_has_alether", "Potion of Alether", 3)
    out += "+ [Leave the shop.] **Leave the shop.** -> sect17\n"
    return out


def _meal_shop253():
    return ("- (shop253)\n"
            "+ { gold >= 2 and has_backpack == 1 and pack_used() < pack_cap } [Buy 1 Meal (2 Gold Crowns).] **Buy 1 Meal (2 Gold Crowns).** ->\n"
            "    ~ temp paid253m = b21_pay_gold(2)\n"
            "    ~ temp mg253 = add_meals_partial(1)\n"
            "    **Paid {paid253m} Gold Crowns. Bought {mg253} Meal. Meals: {meals}. Gold: {gold}.**\n"
            "    -> shop253\n"
            "+ [Leave the food stall.] **Leave the food stall.** -> sect180\n")


def _sell155():
    out = "- (sell155)\n"
    # Sell one Special (10GC, Moonstone excluded by source; deterministic
    # pool order Temujun/Quiver first, treasures last to protect haggle chain)
    # R3: Bow (Weapons-class per equipmnt + P5 sect33 ruling) and Kai Weapon
    # (Special-class per P3 ruling) get their own sell legs -- the source
    # pool is "any Weapon" / "any Special Item (excluding the Moonstone)".
    out += "+ { b21_has_offerable_special() == 1 or b21_has_iron_skull == 1 } [Sell 1 Special Item (10 Gold Crowns).] **Sell 1 Special Item (10 Gold Crowns).** ->\n"
    out += "    ~ temp sg155s = gold\n"
    out += "    ~ temp sold155 = 0\n"
    for var, label in (("b21_has_temujun_ring", "Temujun's Ring"), ("b21_has_quiver", "Quiver"),
                       ("b21_has_siyen_crown", "Siyen Crown"), ("b21_has_kutyan_emerald", "Kutyan Emerald"),
                       ("b21_has_iron_skull", "Iron Skull")):
        out += ("    { sold155 == 0 and %s == 1:\n" % var
                + "        ~ %s = 0\n" % var
                + "        ~ sold155 = 1\n"
                + "        **Sold %s (Special).**\n" % label
                + "    }\n")
    out += ("    { sold155 == 1:\n"
            "        ~ add_gold(10)\n"
            "        **Received {gold - sg155s} of 10 Gold Crowns. Gold: {gold}.**\n"
            "    }\n"
            "    -> sell155\n")
    out += "+ { LIST_COUNT(weapons) > 0 } [Sell 1 Weapon (3 Gold Crowns).] **Sell 1 Weapon (3 Gold Crowns).** ->\n"
    out += ("    ~ temp sg155w = gold\n"
            "    ~ temp gw155 = b21_lose_one_weapon()\n"
            "    { gw155 == 1:\n"
            "        ~ add_gold(3)\n"
            "        **Sold {b21_lost_item}. Received {gold - sg155w} of 3 Gold Crowns. Weapons: {weapons}. Gold: {gold}.**\n"
            "    }\n"
            "    -> sell155\n")
    out += "+ { b21_has_bow == 1 } [Sell your Bow (3 Gold Crowns).] **Sell your Bow (3 Gold Crowns).** ->\n"
    out += ("    ~ temp sg155b = gold\n"
            "    ~ b21_has_bow = 0\n"
            "    ~ add_gold(3)\n"
            "    **Sold Bow (Weapon). Received {gold - sg155b} of 3 Gold Crowns. Gold: {gold}.**\n"
            "    -> sell155\n")
    out += "+ { b21_kai_weapon != \"\" } [Sell your Kai Weapon (10 Gold Crowns).] **Sell your Kai Weapon (10 Gold Crowns).** ->\n"
    out += ("    ~ temp sg155k = gold\n"
            "    ~ temp kai155 = b21_kai_weapon\n"
            "    ~ b21_kai_weapon = \"\"\n"
            "    ~ b21_kai_weapon_type = \"\"\n"
            "    ~ add_gold(10)\n"
            "    **Sold {kai155} (Special). Received {gold - sg155k} of 10 Gold Crowns. Gold: {gold}.**\n"
            "    -> sell155\n")
    out += "+ { pack_used() > meals } [Sell 1 Backpack Item (1 Gold Crown).] **Sell 1 Backpack Item (1 Gold Crown).** ->\n"
    out += ("    ~ temp sg155p = gold\n"
            "    ~ temp gp155 = b21_lose_one_pack_no_meal()\n"
            "    { gp155 == 1:\n"
            "        ~ add_gold(1)\n"
            "        **Sold {b21_lost_item} (Backpack). Received {gold - sg155p} of 1 Gold Crown. Gold: {gold}.**\n"
            "    }\n"
            "    -> sell155\n")
    out += "+ [Leave the man.] **Leave the man.** ->\n"
    out += "-\n"  # R2 CRASH FIX: no ->-> (see _tl_gold note)
    return out


def _rooms(sid):
    barter = _indent(_barter_block(sid + 700, pack_n=1))
    return ("// P2: room tiers coded on the choice legs (Standard 2GC ->216 / Best 4GC ->138; gold<2 Standard falls back to deterministic barter pack1->weapon->special per source barter sentence (R1: singular 'a ... Item'); spends booked here, dests sects138/216 FP no double-count)\n"
            + "+ { gold >= 2 } [Buy a Standard room for the night (2 Gold Crowns).] **Buy a Standard room for the night (2 Gold Crowns).** ->\n"
            + "    ~ temp paid%ds = b21_pay_gold(2)\n" % sid
            + "    **Paid {paid%ds} Gold Crowns. Gold: {gold}/50.**\n" % sid
            + "    -> sect216\n"
            + "+ { gold < 2 } [Buy a Standard room for the night (barter).] **Buy a Standard room for the night (barter).** ->\n"
            + barter
            + "    -> sect216\n"
            + "+ { gold >= 4 } [Buy a Best room (4 Gold Crowns).] **Buy a Best room (4 Gold Crowns).** ->\n"
            + "    ~ temp paid%db = b21_pay_gold(4)\n" % sid
            + "    **Paid {paid%db} Gold Crowns. Gold: {gold}/50.**\n" % sid
            + "    -> sect138\n")


def _treasure_sale(sid, items):
    # R1: per-item prints snapshot actual delta (sect155 form) -- at the
    # gold cap the old hardcoded "for N" prints overstated the gain.
    out = "~ temp tg%d = gold\n" % sid
    for idx, (var, label, price) in enumerate(items):
        out += ("{ %s == 1:\n" % var
                + "    ~ temp tg%d_%d = gold\n" % (sid, idx)
                + "    ~ %s = 0\n" % var
                + "    ~ add_gold(%d)\n" % price
                + "    {\"\"}**Sold %s (Special). Received {gold - tg%d_%d} of %d Gold Crowns.**\n" % (label, sid, idx, price)
                + "}\n")
    out += "{\"\"}**Received {gold - tg%d} {gold - tg%d == 1: Gold Crown | Gold Crowns}. Gold: {gold}/50.**\n" % (sid, sid)
    return out


def _offering103():
    out = "~ temp pre103 = lw_end\n"
    out += "~ temp off103 = 0\n"
    for var, label in (("b21_has_siyen_crown", "Siyen Crown"), ("b21_has_kutyan_emerald", "Kutyan Emerald"),
                       ("b21_has_temujun_ring", "Temujun's Ring"), ("b21_has_quiver", "Quiver")):
        out += ("{ off103 == 0 and %s == 1:\n" % var
                + "    ~ %s = 0\n" % var
                + "    ~ off103 = 1\n"
                + "    {\"\"}**Offered %s (Special).**\n" % label
                + "}\n")
    out += ("{ off103 == 1:\n"
            "    ~ lw_end = lw_end + 6\n"
            "    { lw_end > lw_end_max:\n"
            "        ~ lw_end = lw_end_max\n"
            "    }\n"
            "    { pre103 < lw_end:\n"
            "        {\"\"}**Restored {lw_end - pre103} ENDURANCE. (END: {lw_end})**\n"
            "    }\n"
            "}\n"
            "{ off103 == 0:\n"
            "    {\"\"}**No eligible Special Item to offer (Moonstone and Iron Skull may not be offered).**\n"
            "}\n")
    return out


def _rnt_bands(sid, var, bands):
    # bands: [(limit_or_None_for_else, target), ...]
    out = "{\n"
    for lim, tgt in bands:
        if lim is None:
            out += "- else:\n"
        else:
            out += "- %s <= %d:\n" % (var, lim)
        out += "    -> sect%d\n" % tgt
    out += "}\n"
    return out


def _rnt_flat(sid, bands):
    # P6-fix: roll<SID> naming (was pick<SID>) for qa_fuzz RNT_UNIT parser; semantics unchanged.
    return ("// P2: RNT band coded (flat pick, silent shape per draft RNT)\n"
            + "~ temp roll%d = roll_rnt()\n" % sid
            + _rnt_bands(sid, "roll%d" % sid, bands))


def _rnt_endmod(sid, mods, bands):
    # P6-fix: roll<SID> naming (was pick/tot<SID>) for qa_fuzz RNT_UNIT parser; semantics unchanged.
    out = ("// P2: RNT band coded (END-threshold mods only, silent shape; discipline mods censused deferred P3 where present)\n"
           + "~ temp roll%d = roll_rnt()\n" % sid)
    for cond, delta in mods:
        sign = "+" if delta >= 0 else "-"
        out += ("{ lw_end %s:\n" % cond
                + "    ~ roll%d = roll%d %s %d\n" % (sid, sid, sign, abs(delta))
                + "}\n")
    out += _rnt_bands(sid, "roll%d" % sid, bands)
    return out


PATCHES = {
    1: [("str", T_ITEM,
         "// P2: Moonstone forced Special record coded below (imperative record; counts toward Special-12, no cap-exception wording, no discard coded)\n"
         + _forced_special("b21_has_moonstone", "Moonstone"))],
    6: [_hdr(6, "donation gate 166 coded below (R1: minimum donation 3GC at dest sect166, so the give leg requires gold>=3; refuse ->12 kept open; R2 labels name the 3GC precondition/amount)"),
        _gate(166, "gold >= 3"),
        ("str", "+ {gold >= 3} [Give these children some Gold Crowns.] **Give these children some Gold Crowns.** -> sect166\n",
         "+ {gold >= 3} [Give these children 3 Gold Crowns.] **Give these children 3 Gold Crowns.** -> sect166\n"),
        ("str", "+ [Do not.] **Do not.** -> sect12\n",
         "+ [Do not have 3 Gold Crowns, or do not wish to give them.] **Do not have 3 Gold Crowns, or do not wish to give them.** -> sect12\n")],
    7: [("str", T_GOLD + T_ITEM
         + "+ [Make a purchase.] **Make a purchase.** -> sect221\n"
         + "+ [Do not wish to buy anything from this stall.] **Do not wish to buy anything from this stall.** -> sect79\n",
         "// P2: potion stall shop loop coded below at source prices (Laumspur/Alether/Mustow/Sebaris @3GC, haggle sect79 sets 2GC; Laumspur dose live via post-combat offer, Alether/Mustow/Sebaris inert takes with drink/use hooks deferred P5; leave ->221 purchase aftermath, decline ->79 gated on nothing bought this visit (R3 marker))\n"
         + _shop7())],
    8: [("str", T_GOLD,
         "// P2: may-restore 3 END coded below (inn sleep prose, deterministic restore); stabling-fee gate coded on Pay leg below (spend booked at sect346 deduct sentence, no double-count)\n"
         + _restore(8, 3)),
        ("str", "+ [Pay her 1 Gold Crown.] **Pay her 1 Gold Crown.** -> sect346\n",
         "+ { gold >= 1 } [Pay her 1 Gold Crown.] **Pay her 1 Gold Crown.** -> sect346\n")],
    10: [("str", T_ITEM,
          _fp("bow dropped to raise weapon is narrative combat staging; no delete instruction here (explicit Bow-delete contrast sect82); single ->300 kept"))],
    13: [("str", T_ITEM,
          "// P2: discipline gates coded below (Magi-magic ->303 / Elementalism ->210; neither-or-decline ->162 kept open)\n"),
         _gate(303, "b21_has_gm(MagiMagic) == 1"),
         _gate(210, ELEM)],
    15: [("str", T_LINK,
          _fp("draft -6 END already coded and kept (survivor print below); single ->132 kept"))],
    17: [("str", T_GOLD + T_ITEM,
          "// P2: Gold spend coded below (erase 3 room Crowns, or all remaining if fewer -- pay_gold clamp per source; item FP: ale declined in prose, no item txn)\n"
          + _gold_spend(17, 3))],
    23: [("str", T_MEAL + T_GOLD + T_LINK,
          "// P2: Gold gain coded below (10GC riddle prize, capped actual print; max-share clause = add_gold cap) + meal structure GrandHuntmastery-exempt basic coded below (b21_require_meal; P3 print upgrades; 1-link consumed by both codes)\n"
          + _gold_gain(23, 10) + _meal_code(23))],
    24: [_hdr(24, "toss-1GC gate 219 coded below (R1: dest sect219 erases 1 Gold Crown, so the give leg requires gold>=1; decline ->313 kept open; R2 complement names cannot-afford)"),
         _gate(219, "gold >= 1"),
         ("str", "+ [Choose not to give him anything.] **Choose not to give him anything.** -> sect313\n",
          "+ [Have no Gold Crown, or choose not to give him anything.] **Have no Gold Crown, or choose not to give him anything.** -> sect313\n")],
    27: [_hdr(27, "survivor print coded below (amount as drafted)")],
    28: [_hdr(28, "deterministic +3 END restore coded below (sumptuous-meal prose; empties mech_untodoed debt)"),
         ("str", "-> sect188\n",
          "// P2: +3 END coded restore (meal prose)\n" + _restore(28, 3) + "-> sect188\n")],
    30: [("str", T_GOLD + T_ITEM,
          "// P2: keep-coin choice coded below (may-keep 1GC tunnel) + first-Backpack-item erase coded below as deterministic lose-one (thief escape sentence; own-choice/first-position inexpressible, B20 precedent)\n"
          + _tl_gold(30, 1) + _lose_one_loud(30))],
    31: [("str", T_ITEM,
          _fp("weapon-unsheathe/slaver narrative only; combat coded in draft, win-rounds legs kept open (combat-shape audit P5)"))],
    33: [("str", T_ITEM,
          "// P2: normal Weapons confiscation coded below (delete all normal Weapons; Kai Weapon explicitly kept per source)\n"
          + "~ temp nw33 = LIST_COUNT(weapons)\n"
          + "{ nw33 > 0:\n"
          + "    ~ weapons = ()\n"
          + "    {\"\"}**All normal Weapons deleted. (Kai Weapon kept.) Weapons: {weapons}.**\n"
          + "}\n"
          + "{ nw33 == 0:\n"
          + "    {\"\"}**No normal Weapons to hand over. (Kai Weapon kept.)**\n"
          + "}\n")],
    34: [("str", T_GOLD + T_ITEM
         + "+ [Buy a Standard room for the night.] **Buy a Standard room for the night.** -> sect216\n"
         + "+ [Buy a Best room.] **Buy a Best room.** -> sect138\n",
         _rooms(34))],
    37: [_hdr(37, "bridge-fee spend coded below at the hand-over sentence (sole inbound sect152 gate gold>=20; no double-count at 152) + Bardsmanship/instrument gate 272 coded below (P2-created chain: Lyre take shop142, Flute kit setter P3; 8 open)"),
         ("str", "+ [The Grand Master Discipline of Bardsmanship and you possess a musical instrument.] **The Grand Master Discipline of Bardsmanship and you possess a musical instrument.** -> sect272\n",
          "// P2: 20GC hand-over spend coded below (erase sentence sits here)\n"
          + _gold_spend(37, 20)
          + "+ [The Grand Master Discipline of Bardsmanship and you possess a musical instrument.] **The Grand Master Discipline of Bardsmanship and you possess a musical instrument.** -> sect272\n"),
         _gate(272, "b21_has_bardsmanship == 1 and (b21_has_flute == 1 or b21_has_lyre == 1)")],
    40: [("str", T_GOLD,
          _fp("10GC riddle prize is offered in prose here; prize gain booked at dest sect23 (collect-prize sentence), no local double-count; Answer23/Incorrect legs kept"))],
    43: [_hdr(43, "pre-combat -2 END coded loss below (claw-glance prose, death-guarded; immunity TODO above kept for P5)"),
         ("str", '-> combat("Deathstalker (mate)", 42, 40, 0, 0, 1) ->\n',
          "// P2: -2 END coded loss before combat (wound prose)\n" + _loss(2) + '-> combat("Deathstalker (mate)", 42, 40, 0, 0, 1) ->\n')],
    52: [("str", T_LINK,
          "// P2: may-restore 3 END coded below (restful-night prose, deterministic restore); 1-link FP: meal/prayer/watch narrative, single ->142 kept\n"
          + _restore(52, 3))],
    54: [_hdr(54, "treasure-sale item gates coded below (P2-created haggle chain; takes sects108/117/215, sales sects134/201/298)"),
         _gate(201, "b21_has_iron_skull == 1"),
         _gate(134, "b21_has_siyen_crown == 1"),
         _gate(298, "b21_has_kutyan_emerald == 1")],
    55: [("str", T_HAND
         + "+ [If the number you have chosen is 0 or 1.] **If the number you have chosen is 0 or 1.** -> sect16\n"
         + "+ [If it is 2–9.] **If it is 2–9.** -> sect294\n",
         _rnt_flat(55, [(1, 16), (None, 294)]))],
    56: [("str", T_ITEM + T_LINK,
          "// P2: first-Backpack-item erase coded below as deterministic lose-one (thief pickpocket sentence; first-position inexpressible, B20 precedent); 1-link FP single ->96 kept\n"
          + _lose_one_loud(56))],
    58: [("str", T_GOLD + T_ITEM
         + "+ [Erase any two Backpack Items from your Action Chart (excluding Meals).] **Erase any two Backpack Items from your Action Chart (excluding Meals).** -> sect333\n",
          "// P2: barter-2-Backpack deal coded on the Erase leg below (source excludes Meals -- no-meal deterministic pool x2; gold TODO FP: six Crowns are the declined alternative, no gold moves on this leg; Do-not-agree ->224 kept)\n"
          + "+ { pack_used() - meals >= 2 } [Erase any two Backpack Items from your Action Chart (excluding Meals).] **Erase any two Backpack Items from your Action Chart (excluding Meals).** ->\n"
          + "    ~ temp got58a = b21_lose_one_pack_no_meal()\n"
          + "    { got58a == 1:\n"
          + "        **Lost {b21_lost_item} (Backpack).**\n"
          + "    }\n"
          + "    ~ temp got58b = b21_lose_one_pack_no_meal()\n"
          + "    { got58b == 1:\n"
          + "        **Lost {b21_lost_item} (Backpack).**\n"
          + "    }\n"
          + "    -> sect333\n")],
    62: [("str", T_ITEM + T_LINK + "To leave the shop.\n-> sect17\n",
          "// P2: shop loop coded below at sign prices (Rope3/Blanket2/Hourglass3/Tinderbox2/Spyglass2 Backpack takes; pack/gold gates inside; leave ->17 kept; 1-link consumed by loop)\n"
          + _shop62())],
    63: [("str", T_ITEM + T_LINK,
          _fp("pirate-ship breakaway narrative; no item/gate/link mechanic; single ->281 kept"))],
    65: [_hdr(65, "Herbmastery gate 317 coded below (P2-created Cowana chain, take sect317; toggle wizard-set at P3; 228 open)"),
         _gate(317, HERB)],
    69: [("str", T_GOLD + T_LINK,
          _fp("fortune-teller palm invitation narrative; the 1GC payment is tunnel-coded on the Accept legs at sects95/333 (no double-count here); single ->242 kept"))],
    70: [("str", T_LINK,
          _fp("plume-and-fireball narrative; draft -10 END already coded and kept (survivor print below); single ->132 kept"))],
    73: [("str", T_ITEM,
          _fp("road-choice narrative only; no item sentence; coastal/mountain legs kept open"))],
    77: [("str", T_GOLD + T_NAV,
          "// P2: fare possession gate 253 coded below (7GC slate price; spend booked at sect253 erase-7 sentence; Do-not-possess ->164 kept open)\n"),
         _gate(253, "gold >= 7")],
    79: [("str", T_GOLD + T_TRAIL
         + "+ [Buy one or more of his potions.] **Buy one or more of his potions.** -> sect7\n",
          "// P2: haggle coded on Buy leg below (any potion now 2GC -- flag consumed by sect7 shop-loop prices; trailing TODO consumed here)\n"
          + "+ [Buy one or more of his potions.] **Buy one or more of his potions.** ->\n"
          + "    ~ b21_haggle7 = 1\n"
          + "    **Prices lowered: any potion 2 Gold Crowns.**\n"
          + "    -> sect7\n")],
    80: [("str", T_NAV,
          "// P2: Cowana possession gate 243 coded below (dose-count >0; dose erased at sect243)\n"),
         _gate(243, "b21_cowana > 0")],
    82: [("str", T_ITEM,
          "// P2: Bow confiscation coded below (explicit delete-Bow instruction; flag set for sect268 return; Weapons/Kai Weapon otherwise kept per source)\n"
          + "{ b21_has_bow == 1:\n"
          + "    ~ b21_has_bow = 0\n"
          + "    ~ b21_bow_confiscated = 1\n"
          + "    {\"\"}**Bow confiscated (deleted).**\n"
          + "}\n")],
    83: [("str", T_ITEM,
          "// P2: discipline gates coded below (Kai-alchemy ->30 / Bardsmanship ->286; neither-or-decline ->318 kept open; filched-item narrative carries no erase here -- erase booked at dests sects56/318)\n"),
         _gate(30, "b21_has_gm(KaiAlchemy) == 1"),
         _gate(286, "b21_has_bardsmanship == 1")],
    89: [_hdr(89, "Iron Skull possession gate 237 coded below (P2-created treasure chain, take sect108; hand-over erase sect264; 332 open)"),
         _gate(237, "b21_has_iron_skull == 1")],
    91: [("str", T_GOLD + T_HAND
         + "+ [If your total score is now 3 or lower.] **If your total score is now 3 or lower.** -> sect304\n"
         + "+ [If it is 4 or higher.] **If it is 4 or higher.** -> sect193\n",
          "// P2: RNT band coded (END-threshold mods only: END>=20 +2 / END<=8 -2, silent shape); gold FP here (Torvax purse is his stakes narrative, no player txn in-sect)\n"
          + _rnt_endmod(91, [(">= 20", 2), ("<= 8", -2)], [(3, 304), (None, 193)]))],
    92: [("str", T_GOLD,
          "// P2: FP no gold txn (spider sized like a Gold Crown -- simile only); Animal Mastery gate 153 coded below (280 open)\n"),
         _gate(153, "b21_has_gm(AnimalMastery) == 1")],
    95: [("str", T_GOLD,
          "// P2: fortune-teller fee coded on Accept leg below (1GC tunnel spend; sect69 dest carries no second spend)\n"),
         ("str", "+ [Accept the old woman's offer.] **Accept the old woman's offer.** -> sect69\n",
          "+ { gold >= 1 } [Accept the old woman's offer.] **Accept the old woman's offer.** ->\n"
          "    ~ temp paid95 = b21_pay_gold(1)\n"
          "    **Paid {paid95} Gold Crown. Gold: {gold}/50.**\n"
          "    -> sect69\n")],
    96: [("str", T_GOLD + T_NAV,
          "// P2: room possession gate 183 coded below (3GC sign price; spend booked at sect183 deduct-3 sentence; Do-not ->155 kept open)\n"),
         _gate(183, "gold >= 3")],
    97: [("str", T_ITEM,
          "// P2: discipline gates coded below (Magi-magic ->303 / Elementalism ->210; neither-or-decline ->162 kept open)\n"),
         _gate(303, "b21_has_gm(MagiMagic) == 1"),
         _gate(210, ELEM)],
    99: [("str", T_MEAL + T_LINK,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b21_require_meal; P3 print upgrades; 1-link FP single ->249 kept)\n"
          + _meal_code(99))],
    102: [("str", T_ITEM,
          "// P2: Temujun's Ring forced Special record coded below (imperative record, pocket; ring proffered and taken in prose before both legs)\n"
          + _forced_special("b21_has_temujun_ring", "Temujun's Ring"))],
    103: [("str", T_LINK,
          "// P2: offering coded below (restore 6 per Special offered; deterministic single offering Siyen/Kutyan/Temujun/Quiver order -- own-choice/count inexpressible; Moonstone + Iron Skull excluded per source; arrival via gated sect251 Special leg)\n"
          + _offering103())],
    104: [("str", T_MEAL + T_LINK,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b21_require_meal; P3 print upgrades; 1-link FP single ->181 kept)\n"
          + _meal_code(104))],
    108: [("str", T_ITEM + T_LINK,
          "// P2: Iron Skull optional Special take coded below (if-you-wish-to-keep record instruction, pocket; 1-link FP single ->217 kept)\n"
          + _tl_special("b21_has_iron_skull", "Iron Skull"))],
    109: [("str", T_MEAL,
          "// P2: mosquito -3 END coded loss below (prose, death-guarded) + meal structure GrandHuntmastery-exempt basic coded below (further lose 3 unless GH; b21_require_meal; P3 print upgrades)\n"
          + _loss(3) + _meal_code(109))],
    117: [("str", T_ITEM,
          "// P2: Siyen Crown optional Special take coded below (if-you-wish-to-keep record instruction)\n"
          + _tl_special("b21_has_siyen_crown", "Siyen Crown"))],
    118: [("str", T_ITEM,
          _fp("staff-points-at-ring narrative; ring already recorded at sect102, possession gate coded at sect302; single ->347 kept"))],
    120: [_hdr(120, "pre-combat -4 END coded loss below (claw-rake prose, death-guarded; immunity TODO above kept for P5)"),
         ("str", '-> combat("Deathstalker (mate)", 42, 40, 0, 0, 1) ->\n',
          "// P2: -4 END coded loss before combat (wound prose)\n" + _loss(4) + '-> combat("Deathstalker (mate)", 42, 40, 0, 0, 1) ->\n')],
    121: [("str", T_ITEM,
          "// P2: discipline gates coded below (Magi-magic ->303 / Elementalism ->210; neither-or-decline ->162 kept open)\n"),
         _gate(303, "b21_has_gm(MagiMagic) == 1"),
         _gate(210, ELEM)],
    127: [("str", T_GOLD + T_ITEM + T_LINK,
          "// P2: Gold spend coded below (erase 2 breakfast Crowns; item/1-link FP: meal-expectation narrative only, single ->176 kept)\n"
          + _gold_spend(127, 2))],
    129: [("str", T_ITEM,
          "// P2: FP no item txn (Moonstone-calm narrative; Moonstone already recorded sect1); Elementalism gate 197 coded below (51 open)\n"),
         _gate(197, ELEM)],
    132: [("str", T_GOLD + T_ITEM + T_LINK,
          "// P2: gratitude offers coded below in source order (Sword/Dagger weapon offers + 20GC pouch keep-choice tunnel; amend-chart sentence) + breakfast may-restore 3 coded below + 2 Meals gain coded below (link FP single ->100 kept)\n"
          + _offer("Sword") + _offer("Dagger") + _tl_gold(132, 20)
          + _restore(132, 3) + _meal_gain(132, 2))],
    134: [_hdr(134, "treasure sale coded below (Siyen Crown base 20GC + cross-prices Iron Skull 10 / Kutyan Emerald 30 if also possessed, per source parenthetical; arrival gated at sect54)"),
         ("str", T_GOLD + T_ITEM,
          "// P2: treasure-sale TODOs consumed by the header-coded sale below (haggle-settled 20GC + cross-item prices; no separate local spend/gain beyond the sale block)\n"),
         ("str", "-> sect349\n",
          "// P2: treasure sale coded below (all possessed trio items sold at source prices)\n"
          + _treasure_sale(134, [("b21_has_siyen_crown", "Siyen Crown", 20),
                                 ("b21_has_iron_skull", "Iron Skull", 10),
                                 ("b21_has_kutyan_emerald", "Kutyan Emerald", 30)])
          + "-> sect349\n")],
    137: [("str", T_MEAL + T_LINK,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b21_require_meal; P3 print upgrades; 1-link FP single ->207 kept)\n"
          + _meal_code(137))],
    138: [("str", T_ITEM,
          _fp("room-arrival narrative; room Crowns already booked at entry sect34 Best-room leg (erase sentence there/in-sect pocketing carries no second spend -- no double-count); silent RNT above kept"))],
    140: [("str", T_ITEM,
          _fp("weapons-placed-on-floor audience staging; no delete instruction and pickup leg ->149 implies Weapons retained; Moonstone-detection narrative carries no txn here (recorded sect1); legs kept open"))],
    142: [("str", T_GOLD + T_ITEM,
          "// P2: vendor loop coded below at 1GC each (Dagger weapon / Scented Oil / 3 Candles as-1 / Slippers / Copper Cup / Rope / Lantern / Lyre / Ball of Chalk Backpack takes + 3 Arrows as-1 capped; pack/gold/weapon gates inside; road choices after loop kept)\n"
          + _shop142())],
    143: [("str", T_GOLD + T_ITEM + T_LINK,
          "// P2: tithe barter coded below as deterministic cascade (2 Backpack Items -> 1 normal Weapon -> 1 Special substitute per source fallback order; own-choice items inexpressible; Moonstone/Iron Skull protected from choiceless loss; gold FP: elder declines gold in prose, no GC moves; link FP single ->347 kept)\n"
          + _barter_block(143))],
    146: [("str", T_GOLD + T_ITEM,
          _fp("Oriah gives the boy HER Gold Crown (not from player pouch -- no player txn); horse-minding narrative only; single ->31 kept"))],
    148: [("str", T_ITEM,
          _fp("campfire fish-meal narrative; no Meal/item txn sentence; single ->323 kept"))],
    149: [("str", T_GOLD + T_ITEM,
          "// P2: Gold gain coded below (restore-2 imperative: money-back sentence, capped actual print); item FP: money only, no item txn\n"
          + _gold_gain(149, 2))],
    151: [("str", T_ITEM + T_LINK + "To leave the shop.\n-> sect17\n",
          "// P2: weapon-shop loop coded below at sign prices (Broadsword8/Warhammer7/Dagger3/Axe8/ShortSword4-as-Sword-token/Arrows1ea; weapons-cap2 incl Bow + gold gates inside; leave ->17 kept; Short Sword maps to Sword per Armory-token precedent)\n"
          + _shop151())],
    152: [("str", T_GOLD + T_NAV,
          "// P2: bridge-fee possession gate 37 coded below (20GC price; spend booked once at sect37 hand-over sentence; refuse ->338 kept open)\n"),
         _gate(37, "gold >= 20")],
    155: [("str", T_GOLD + T_ITEM + T_NAV,
          "// P2: fence sell-loop coded below (Special10 excl. Moonstone / Weapon3 / Backpack1 per source price sentence; deterministic first-held losses, treasures last in Special pool; leave returns to gold-gate choices below; possession gate 291 coded below)\n"
          + _sell155()),
         _gate(291, "gold >= 3"),
         _gate(214, "gold < 3")],
    157: [("str", T_HAND
         + "+ [If your total score is now 4 or less.] **If your total score is now 4 or less.** -> sect218\n"
         + "+ [If it is 5 or higher.] **If it is 5 or higher.** -> sect307\n",
          _rnt_endmod(157, [(">= 20", 2)], [(4, 218), (None, 307)]))],
    159: [_hdr(159, "deterministic +2 END restore coded below (fish-roe supper prose; empties mech_untodoed debt)"),
         ("str", "-> sect179\n",
          "// P2: +2 END coded restore (supper prose)\n" + _restore(159, 2) + "-> sect179\n")],
    161: [("str", T_GOLD,
          "// P2: room-fee spend coded on Place leg below (2GC tunnel; board message in prose; Ask leg ->131 kept open)\n"),
         ("str", "+ [Place 2 Gold Crowns on the counter.] **Place 2 Gold Crowns on the counter.** -> sect191\n",
          "+ { gold >= 2 } [Place 2 Gold Crowns on the counter.] **Place 2 Gold Crowns on the counter.** ->\n"
          "    ~ temp paid161 = b21_pay_gold(2)\n"
          "    **Paid {paid161} Gold Crowns. Gold: {gold}/50.**\n"
          "    -> sect191\n")],
    164: [("str", T_ITEM,
          "// P2: fare barter coded below as deterministic cascade (erase 1 Weapon or 2 Backpack Items per source -- coded 2-Pack-first then 1-Weapon own-choice ruling, loud; no Gold Crowns move on this leg)\n"
          + "{ pack_used() >= 2:\n"
          + "    ~ temp bg164a = b21_lose_one_pack_item()\n"
          + "    {\"\"}**Lost {b21_lost_item} (Backpack).**\n"
          + "    ~ temp bg164b = b21_lose_one_pack_item()\n"
          + "    {\"\"}**Lost {b21_lost_item} (Backpack).**\n"
          + "- else:\n"
          + "    ~ temp bw164 = b21_lose_one_weapon()\n"
          + "    { bw164 == 1:\n"
          + "        {\"\"}**Lost {b21_lost_item} (Weapon). Weapons: {weapons}.**\n"
          + "    }\n"
          + "    { bw164 == 0:\n"
          + "        {\"\"}**Nothing to barter.**\n"
          + "    }\n"
          + "}\n")],
    166: [("str", T_GOLD + T_ITEM,
          "// P2: donation spend coded below at deterministic minimum 3GC (source: delete however many you wish, minimum 3 -- own amount inexpressible, minimum coded; item FP crowd narrative)\n"
          + _gold_spend(166, 3))],
    172: [("str", T_GOLD + T_NAV,
          "// P2: balance spend coded on Pay leg below (12GC less marines' 6 = balance 6GC tunnel; refuse ->58 barter deal kept open)\n"),
         ("str", "+ [Pay the balance of the bill.] **Pay the balance of the bill.** -> sect95\n",
          "+ { gold >= 6 } [Pay the balance of the bill.] **Pay the balance of the bill.** ->\n"
          "    ~ temp paid172 = b21_pay_gold(6)\n"
          "    **Paid {paid172} of 6 Gold Crowns. Gold: {gold}/50.**\n"
          "    -> sect95\n")],
    179: [("str", T_ITEM,
          "// P2: FP no item txn (Weapons-cleaning dawn narrative); GrandHuntmastery+Telegnosis gate 316 coded below (211 open)\n"),
         _gate(316, "b21_has_gm(GrandHuntmastery) == 1 and b21_has_gm(Telegnosis) == 1")],
    181: [("str", T_GOLD,
          "// P2: FP no gold txn (pooled-Crowns/horse-price narrative, no player spend sentence); Animal Mastery gate 267 coded below (325 open)\n"),
         _gate(267, "b21_has_gm(AnimalMastery) == 1")],
    182: [("str", T_GOLD + T_LINK,
          "// P2: offering coded below (restore 1 per Gold Crown placed; deterministic single-coin offering -- own amount inexpressible, minimal faithful offering; arrival via gated sect251 Gold leg)\n"
          + "~ temp paid182 = b21_pay_gold(1)\n"
          + "{\"\"}**Offered {paid182} Gold Crown. Gold: {gold}/50.**\n"
          + "{ paid182 == 1:\n"
          + "    ~ temp pre182 = lw_end\n"
          + "    ~ lw_end = lw_end + 1\n"
          + "    { lw_end > lw_end_max:\n"
          + "        ~ lw_end = lw_end_max\n"
          + "    }\n"
          + "    { pre182 < lw_end:\n"
          + "        {\"\"}**Restored {lw_end - pre182} ENDURANCE. (END: {lw_end})**\n"
          + "    }\n"
          + "}\n")],
    183: [("str", T_GOLD,
          "// P2: Gold spend coded below (deduct-3 key sentence; arrival via gated sect96 Stay leg)\n"
          + _gold_spend(183, 3))],
    184: [("str", T_GOLD + T_ITEM,
          "// P2: finds coded below (9GC keep-choice tunnel + Dagger weapon offer; if-you-wish-to-keep sentence)\n"
          + _tl_gold(184, 9) + _offer("Dagger"))],
    185: [("str", T_MEAL + T_LINK,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b21_require_meal; P3 print upgrades; 1-link FP single ->290 kept)\n"
          + _meal_code(185))],
    188: [("str", T_MEAL,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b21_require_meal; P3 print upgrades)\n"
          + _meal_code(188))],
    190: [("str", T_ITEM,
          "// P2: Backpack loss coded below as deterministic lose-two (erase-two-items-of-choice sentence; own-choice inexpressible, B20 precedent; draft -3 END already coded, survivor print below); Kai-alchemy gate 158 coded below (247 open)\n"
          + _lose_n(2)),
         _gate(158, "b21_has_gm(KaiAlchemy) == 1")],
    194: [("str", T_GOLD,
          "// P2: FP no gold txn (spider sized like a Gold Crown -- simile only); Animal Mastery gate 22 coded below (173 open)\n"),
         _gate(22, "b21_has_gm(AnimalMastery) == 1")],
    198: [("str", T_GOLD,
          _fp("Oriah's wreck finds (dagger + handful of coins are hers, no amount and no player txn); single ->240 kept"))],
    201: [_hdr(201, "treasure sale coded below (Iron Skull base 10GC + cross-prices Siyen Crown 20 / Kutyan Emerald 30 if also possessed, per source parenthetical; arrival gated at sect54)"),
         ("str", T_GOLD + T_ITEM,
          "// P2: treasure-sale TODOs consumed by the header-coded sale below (haggle-settled 10GC + cross-item prices; no separate local spend/gain beyond the sale block)\n"),
         ("str", "-> sect349\n",
          "// P2: treasure sale coded below (all possessed trio items sold at source prices)\n"
          + _treasure_sale(201, [("b21_has_iron_skull", "Iron Skull", 10),
                                 ("b21_has_siyen_crown", "Siyen Crown", 20),
                                 ("b21_has_kutyan_emerald", "Kutyan Emerald", 30)])
          + "-> sect349\n")],
    203: [("str", T_LINK,
          _fp("narrative transition only, no mechanic sentence in source; single ->132 kept"))],
    204: [_hdr(204, "pre-combat -2 END coded loss below (wall-slam prose, death-guarded; immunity TODO above kept for P5)"),
         ("str", '-> combat("Deathstalker", 40, 40, 0, 0, 1) ->\n',
          "// P2: -2 END coded loss before combat (impact prose)\n" + _loss(2) + '-> combat("Deathstalker", 40, 40, 0, 0, 1) ->\n')],
    207: [("str", T_LINK,
          _fp("caravan-catching narrative lead-in; fare gate/price coded at sects77/253; single ->77 kept"))],
    208: [("str", T_GOLD + T_ITEM,
          "// P2: stabling barter coded below (1 Backpack Item in lieu of a Gold Crown, else 1 Weapon per source fallback; deterministic pools; item FP beyond the barter erase)\n"
          + "~ temp got208p = b21_lose_one_pack_item()\n"
          + "{ got208p == 1:\n"
          + "    {\"\"}**Lost {b21_lost_item} (Backpack).**\n"
          + "}\n"
          + "{ got208p == 0:\n"
          + "    ~ temp got208w = b21_lose_one_weapon()\n"
          + "    { got208w == 1:\n"
          + "        {\"\"}**Lost {b21_lost_item} (Weapon). Weapons: {weapons}.**\n"
          + "    }\n"
          + "    { got208w == 0:\n"
          + "        {\"\"}**Nothing to give.**\n"
          + "    }\n"
          + "}\n")],
    213: [("str", T_MEAL + T_ITEM + T_LINK,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b21_require_meal; P3 print upgrades; item/1-link FP: Backpack-unshoulder collapse narrative only, single ->328 kept)\n"
          + _meal_code(213))],
    214: [("str", T_GOLD + T_ITEM,
          "// P2: Gold gain coded below at source net sum (+7 = 10 winnings less 3 lodging, add-total sentence, capped actual print); item FP dice-table narrative\n"
          + _gold_gain(214, 7))],
    215: [("str", T_ITEM + T_LINK,
          "// P2: Kutyan Emerald optional Special take coded below (wish-to-take-and-keep record instruction, pocket; 1-link FP single ->344 kept)\n"
          + _tl_special("b21_has_kutyan_emerald", "Kutyan Emerald"))],
    216: [("str", T_ITEM,
          _fp("room-arrival narrative; room Crowns already booked at entry sect34 Standard leg (pocketing sentence carries no second spend -- no double-count); silent RNT above kept"))],
    219: [("str", T_GOLD + T_ITEM,
          "// P2: Gold spend coded below (erase-1 toss sentence); item FP: coin only, no item txn\n"
          + _gold_spend(219, 1))],
    221: [("str", T_ITEM,
          _fp("slip-purchase-in-Backpack aftermath narrative; filched-item erase is booked at dests sects56/318 (thief confrontations), no local txn; legs kept open"))],
    232: [("str", T_MEAL + T_GOLD + T_ITEM,
          "// P2: Gold spend coded below (deduct-10 food+lodging sentence; meal TODO FP: hosted meal narrative covered by the 10GC price, no Meal txn); Telegnosis gate 329 coded below (301 open)\n"
          + _gold_spend(232, 10)),
         _gate(329, "b21_has_gm(Telegnosis) == 1")],
    233: [("str", T_ITEM,
          "// P2: Backpack loss coded below as deterministic lose-one (erase-last-recorded-item sentence; list position inexpressible, B20 precedent); Kai-alchemy gate 85 coded below (98 open)\n"
          + _lose_one_loud(233)),
         _gate(85, "b21_has_gm(KaiAlchemy) == 1")],
    236: [("str", T_ITEM,
          _fp("Backpack-tug narrative beat (thief setup identical to sect221); no erase instruction here, booked at dests; legs kept open"))],
    238: [("str", T_ITEM,
          "// P2: FP no item txn (Sixth-Sense warning use-legs kept open, retained discipline needs no gate; draft -5 END already coded, survivor print below)\n")],
    241: [("str", T_MEAL + T_GOLD + T_LINK,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b21_require_meal; P3 print upgrades; gold/1-link FP: campfire-tired narrative only, single ->290 kept)\n"
          + _meal_code(241))],
    242: [("str", T_ITEM,
          "// P2: Meal gain coded below as keep-choice tunnel (if-you-decide-to-keep-food may-record sentence, 2 Meals)\n"
          + _tl_meals(242, 2))],
    243: [("str", T_ITEM,
          "// P2: Cowana dose erase coded below (erase-the-Cowana sentence on rub-in use; guarded dose decrement; draft -3 END already coded, survivor print below)\n"
          + "{ b21_cowana > 0:\n"
          + "    ~ b21_cowana = b21_cowana - 1\n"
          + "    {\"\"}**Erased Cowana (1 dose). Doses: {b21_cowana}.**\n"
          + "}\n")],
    248: [_hdr(248, "pre-combat -2 END coded loss below (floor-impact prose, death-guarded; immunity TODO above kept for P5)"),
         ("str", '-> combat("Deathstalker", 40, 40, 0, 0, 1) ->\n',
          "// P2: -2 END coded loss before combat (impact prose)\n" + _loss(2) + '-> combat("Deathstalker", 40, 40, 0, 0, 1) ->\n')],
    249: [("str", T_ITEM,
          "// P2: Meal gain coded below as keep-choice tunnel (if-you-decide-to-keep-food may-record sentence, 2 Meals)\n"
          + _tl_meals(249, 2))],
    251: [("str", T_NAV,
          "// P2: offering-leg possession gates coded below (Gold leg gold>0 / Backpack leg pack non-empty / Special leg offerable-special helper; nothing-to-offer ->321 P1 footnote leg kept open; dest mechanics at sects103/182/277)\n"),
         _gate(182, "gold > 0"),
         _gate(277, "pack_used() > 0"),
         _gate(103, "b21_has_offerable_special() == 1"),
         # R2: dests code deterministic single-item offerings (P2 ruling);
         # labels name the amount actually charged/taken at the dest.
         ("str", "+ {gold > 0} [Make an offering of Gold Crowns.] **Make an offering of Gold Crowns.** -> sect182\n",
          "+ {gold > 0} [Make an offering of 1 Gold Crown.] **Make an offering of 1 Gold Crown.** -> sect182\n"),
         ("str", "+ {pack_used() > 0} [Make an offering of a Backpack Item.] **Make an offering of a Backpack Item.** -> sect277\n",
          "+ {pack_used() > 0} [Make an offering of 1 Backpack Item.] **Make an offering of 1 Backpack Item.** -> sect277\n"),
         ("str", "+ {b21_has_offerable_special() == 1} [Make an offering of a Special Item.] **Make an offering of a Special Item.** -> sect103\n",
          "+ {b21_has_offerable_special() == 1} [Make an offering of 1 Special Item.] **Make an offering of 1 Special Item.** -> sect103\n")],
    253: [("str", T_GOLD + T_ITEM + "-> sect180\n",
          "// P2: fare spend coded below (erase-7 sentence; arrival via gated sect77) + Meal buy loop coded below (2GC per Meal source price)\n"
          + _gold_spend(253, 7) + _meal_shop253())],
    255: [("str", T_GOLD,
          _fp("Kol ship-place offer repeated with no price stated in-sect (gold word is his cargo speech; no GC amount/txn); legs kept open"))],
    262: [("str", T_MEAL + T_LINK,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b21_require_meal; P3 print upgrades; 1-link FP single ->207 kept)\n"
          + _meal_code(262))],
    264: [_hdr(264, "Iron Skull hand-over erase coded below (P2-created chain: gate sect89->237 arrival; retrieved-and-offered sentence)"),
         ("str", "-> sect347\n",
          "// P2: Iron Skull handed over coded below (guarded erase)\n"
          + _erase_special("b21_has_iron_skull", "Iron Skull")
          + "-> sect347\n")],
    266: [("str", T_ITEM,
          "// P2: FP no item txn (wall-slam narrative; pre-combat -2 coded below, immunity TODO above kept for P5)\n"),
         ("str", '-> combat("Deathstalker (grazed)", 39, 38, 0, 0, 1) ->\n',
          "// P2: -2 END coded loss before combat (impact prose)\n" + _loss(2) + '-> combat("Deathstalker (grazed)", 39, 38, 0, 0, 1) ->\n')],
    268: [("str", T_GOLD + T_LINK,
          "// P2: Gold gain coded below (20GC pouch handed over, capped actual print) + confiscated-Bow return coded below (sect82 flag; 1-link FP single ->128 kept)\n"
          + _gold_gain(268, 20)
          + "{ b21_bow_confiscated == 1:\n"
          + "    ~ b21_bow_confiscated = 0\n"
          + "    ~ b21_has_bow = 1\n"
          + "    {\"\"}**Bow returned.**\n"
          + "}\n")],
    269: [("str", T_ITEM,
          "// P2: Elementalism gate 197 coded below (51 open; item TODO consumed by gate -- fireball-flight narrative carries no item txn)\n"),
         _gate(197, ELEM)],
    272: [("str", T_GOLD + T_ITEM + T_LINK,
          "// P2: Gold gain coded below at source total (+7 = 5 refusal fee + 2 appreciation, add-total sentence, capped actual print); item FP: instrument possession ensured by sole-inbound sect37 gate, no local txn; link FP single ->8 kept\n"
          + _gold_gain(272, 7))],
    275: [("str", T_ITEM,
          _fp("road-choice narrative only; no item sentence; coastal/mountain legs kept open"))],
    277: [("str", T_ITEM + T_LINK,
          "// P2: offering coded below (restore 3 per Backpack Item placed; deterministic single-item offering -- own-choice/count inexpressible; arrival via gated sect251 Backpack leg)\n"
          + "~ temp got277 = b21_lose_one_pack_item()\n"
          + "{ got277 == 1:\n"
          + "    {\"\"}**Lost {b21_lost_item} (Backpack).**\n"
          + "    ~ temp pre277 = lw_end\n"
          + "    ~ lw_end = lw_end + 3\n"
          + "    { lw_end > lw_end_max:\n"
          + "        ~ lw_end = lw_end_max\n"
          + "    }\n"
          + "    { pre277 < lw_end:\n"
          + "        {\"\"}**Restored {lw_end - pre277} ENDURANCE. (END: {lw_end})**\n"
          + "    }\n"
          + "}\n"
          + "{ got277 == 0:\n"
          + "    {\"\"}**No Backpack items to offer.**\n"
          + "}\n")],
    279: [("str", T_ITEM,
          "// P2: FP no item txn (wall-slam narrative; pre-combat -2 coded below, immunity TODO above kept for P5)\n"),
         ("str", '-> combat("Deathstalker (wounded)", 38, 36, 0, 0, 1) ->\n',
          "// P2: -2 END coded loss before combat (impact prose)\n" + _loss(2) + '-> combat("Deathstalker (wounded)", 38, 36, 0, 0, 1) ->\n')],
    282: [("str", T_GOLD,
          "// P2: consultation fee coded on Pay leg below (2GC tunnel spend; R2 labels name amount + cannot-afford complement)\n"),
         ("str", "+ [Pay the fee.] **Pay the fee.** -> sect140\n",
          "+ { gold >= 2 } [Pay the fee (2 Gold Crowns).] **Pay the fee (2 Gold Crowns).** ->\n"
          "    ~ temp paid282 = b21_pay_gold(2)\n"
          "    **Paid {paid282} Gold Crowns. Gold: {gold}/50.**\n"
          "    -> sect140\n"),
         ("str", "+ [Choose not to pay it.] **Choose not to pay it.** -> sect234\n",
          "+ [Do not have 2 Gold Crowns, or choose not to pay it.] **Do not have 2 Gold Crowns, or choose not to pay it.** -> sect234\n")],
    283: [("str", T_HAND
         + "+ [If your total score is now 4 or less.] **If your total score is now 4 or less.** -> sect218\n"
         + "+ [If it is 5 or higher.] **If it is 5 or higher.** -> sect307\n",
          _rnt_endmod(283, [(">= 25", 2), ("<= 10", -1)], [(4, 218), (None, 307)]))],
    287: [("str", T_GOLD,
          _fp("hospitality/assistance offers carry no Gold Crown amount or txn in-sect; single ->150 kept"))],
    289: [("str", T_ITEM,
          _fp("slaver-laughter narrative only; no item sentence; legs kept open"))],
    291: [("str", T_GOLD + T_ITEM,
          "// P2: Gold spend coded below (hand-her-3GC erase sentence)\n"
          + _gold_spend(291, 3))],
    292: [("str", "~ temp roll = roll_rnt()\n"
          + "// silent RNT (boring turn-to, no stakes text)\n"
          + "{roll <= 4:\n"
          + "    -> sect44\n"
          + "- else:\n"
          + "    -> sect261\n"
          + "}\n",
          _rnt_endmod(292, [("<= 20", -2)], [(4, 44), (None, 261)]))],
    308: [("str", "~ temp roll = roll_rnt()\n"
          + "// silent RNT (boring turn-to, no stakes text)\n"
          + "{roll <= 4:\n"
          + "    -> sect44\n"
          + "- else:\n"
          + "    -> sect261\n"
          + "}\n",
          _rnt_endmod(308, [("<= 20", -2)], [(4, 44), (None, 261)]))],
    295: [("str", T_EVADE,
          "// P2: evade-deferred resolved as pre-combat branch (no in-sect combat; obey ->105 / attempt evade ->36 kept open; evade-rounds pricing is P5 at combat sects)\n")],
    224: [_hdr(224, "Herbmastery gate 317 coded below (P2-created Cowana chain, take sect317; toggle wizard-set at P3; 228 open)"),
         _gate(317, HERB)],
    239: [("str", T_LINK,
          _fp("psychic-probe shield narrative; draft -3 END already coded and kept (survivor print below); single ->109 kept"))],
    246: [("str", T_LINK,
          _fp("draft -4 END already coded and kept (survivor print below); single ->132 kept"))],
    276: [("str", T_ITEM,
          "// P2: FP no item txn (dust-burial regain narrative; draft -5 END already coded, survivor print below)\n")],
    298: [_hdr(298, "treasure sale coded below (Kutyan Emerald base 30GC + cross-prices Iron Skull 10 / Siyen Crown 20 if also possessed, per source parenthetical; arrival gated at sect54)"),
         ("str", T_GOLD + T_ITEM,
          "// P2: treasure-sale TODOs consumed by the header-coded sale below (haggle-settled 30GC + cross-item prices; no separate local spend/gain beyond the sale block)\n"),
         ("str", "-> sect349\n",
          "// P2: treasure sale coded below (all possessed trio items sold at source prices)\n"
          + _treasure_sale(298, [("b21_has_kutyan_emerald", "Kutyan Emerald", 30),
                                 ("b21_has_iron_skull", "Iron Skull", 10),
                                 ("b21_has_siyen_crown", "Siyen Crown", 20)])
          + "-> sect349\n")],
    299: [("str", T_ITEM,
          "// P2: discipline gates coded below (Magi-magic ->303 / Elementalism ->210; neither-or-decline ->162 kept open)\n"),
         _gate(303, "b21_has_gm(MagiMagic) == 1"),
         _gate(210, ELEM)],
    302: [("str", T_NAV,
          "// P2: Temujun's Ring possession gate 118 coded below (recorded sect102; Do-not-possess ->143 kept open)\n"),
         _gate(118, "b21_has_temujun_ring == 1")],
    305: [("str", T_LINK,
          _fp("narrative transition only, no mechanic sentence in source; single ->132 kept"))],
    310: [_hdr(310, "treasure-possession gate 54 coded below (P2-created haggle chain: any of Iron Skull/Kutyan Emerald/Siyen Crown possessed; 262 open)"),
         _gate(54, "(b21_has_iron_skull == 1 or b21_has_kutyan_emerald == 1 or b21_has_siyen_crown == 1)")],
    314: [("str", T_MEAL + T_LINK,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b21_require_meal; P3 print upgrades; 1-link FP single ->113 kept)\n"
          + _meal_code(314))],
    317: [("str", T_ITEM + T_LINK,
          "// P2: Cowana dose takes coded below (keep 1/2/3 doses as Backpack Items, 1 space EACH dose per source; up to three doses grow here; 1-link FP single ->99 kept) + R2 CRASH FIX: branches fall through to gather (no tunnel-return)\n"
          + "+ { has_backpack == 1 and pack_used() + 1 <= pack_cap and b21_cowana == 0 } [Take 1 dose of Cowana.] **Take 1 dose of Cowana.** ->\n"
          + "    ~ b21_cowana = 1\n"
          + "    **Took 1 dose of Cowana (Backpack). Doses: {b21_cowana}.**\n"
          + "+ { has_backpack == 1 and pack_used() + 2 <= pack_cap and b21_cowana == 0 } [Take 2 doses of Cowana.] **Take 2 doses of Cowana.** ->\n"
          + "    ~ b21_cowana = 2\n"
          + "    **Took 2 doses of Cowana (Backpack). Doses: {b21_cowana}.**\n"
          + "+ { has_backpack == 1 and pack_used() + 3 <= pack_cap and b21_cowana == 0 } [Take 3 doses of Cowana.] **Take 3 doses of Cowana.** ->\n"
          + "    ~ b21_cowana = 3\n"
          + "    **Took 3 doses of Cowana (Backpack). Doses: {b21_cowana}.**\n"
          + "+ [Leave the Cowana.] **Leave the Cowana.** ->\n"
          + "-\n")],
    318: [("str", T_ITEM,
          "// P2: stolen-item erase coded below as deterministic lose-one (erase-first-item sentence; first-position inexpressible, B20 precedent)\n"
          + _lose_one_loud(318))],
    321: [("str", T_GOLD + T_ITEM
         + "+ [Buy a Standard room for the night.] **Buy a Standard room for the night.** -> sect216\n"
         + "+ [Buy a Best room.] **Buy a Best room.** -> sect138\n",
         _rooms(321))],
    324: [("str", T_GOLD + T_ITEM + T_LINK + "To leave the shop.\n-> sect17\n",
          "// P2: potion shop loop coded below at source prices (Laumspur dose @3 live via post-combat offer / Gallowbrush @3 inert take / Alether @3 inert take with drink hook deferred P5; leave ->17 kept)\n"
          + _shop324())],
    327: [("str", T_GOLD,
          _fp("Fernant pays the ferryman 20GC for Oriah's passage (not player funds -- no player txn); single ->35 kept"))],
    328: [("str", T_GOLD + T_ITEM,
          "// P2: Gold spend coded below (erase-10 horse price, or all remaining if fewer -- pay_gold clamp per source; item FP: saddle/horse narrative, no tracked item state)\n"
          + _gold_spend(328, 10))],
    330: [("str", T_MEAL,
          "// P2: Meal gain coded below (breakfast leftovers enough for 2 Meals, direct gain capped actual print)\n"
          + _meal_gain(330, 2))],
    333: [("str", T_GOLD,
          "// P2: fortune-teller fee coded on Accept leg below (1GC tunnel spend; sect69 dest carries no second spend)\n"),
         ("str", "+ [Accept the old woman's offer.] **Accept the old woman's offer.** -> sect69\n",
          "+ { gold >= 1 } [Accept the old woman's offer.] **Accept the old woman's offer.** ->\n"
          "    ~ temp paid333 = b21_pay_gold(1)\n"
          "    **Paid {paid333} Gold Crown. Gold: {gold}/50.**\n"
          "    -> sect69\n")],
    336: [("str", T_GOLD + T_ITEM,
          _fp("Oriah gives the boy HER Gold Crown (not from player pouch -- no player txn); market narrative only; single ->31 kept"))],
    338: [("str", T_GOLD + T_ITEM,
          "// P2: toll coded below (deduct-1 per source; no-money fallback erases 1 Backpack Item deterministic lose-one; item FP beyond the toll erase; draft -3 END already coded, survivor print below)\n"
          + "{ gold > 0:\n"
          + "    ~ temp paid338 = b21_pay_gold(1)\n"
          + "    {\"\"}**Paid {paid338} Gold Crown. Gold: {gold}/50.**\n"
          + "- else:\n"
          + "    ~ temp got338 = b21_lose_one_pack_item()\n"
          + "    { got338 == 1:\n"
          + "        {\"\"}**Lost {b21_lost_item} (Backpack).**\n"
          + "    }\n"
          + "    { got338 == 0:\n"
          + "        {\"\"}**No Gold Crowns or Backpack items.**\n"
          + "    }\n"
          + "}\n")],
    340: [("str", T_ITEM + T_LINK,
          _fp("leaderless enemies discard THEIR weapons/armour in flight (not player equipment -- no player txn); single ->281 kept"))],
    342: [("str", T_LINK,
          _fp("draft -15 END already coded and kept (survivor print below); single ->132 kept"))],
    344: [("str", T_GOLD + T_ITEM,
          _fp("Oriah gives the boy HER Gold Crown (not from player pouch -- no player txn); market narrative only; single ->31 kept"))],
    346: [("str", T_GOLD + T_ITEM,
          "// P2: Gold spend coded below (remember-to-deduct-1 sentence at this dest; entry gate at sect8 Pay leg, no double-count there)\n"
          + _gold_spend(346, 1))],
    347: [("str", T_LINK,
          "// P2: deterministic +3 END restore coded below (relaxed-dawn prose) + Meal gain coded below (enough-for-1-Meal fruit sentence, capped actual print); 1-link consumed by both codes\n"
          + _restore(347, 3) + _meal_gain(347, 1))],
    349: [("str", T_MEAL + T_LINK,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b21_require_meal; P3 print upgrades; 1-link FP single ->207 kept)\n"
          + _meal_code(349))],
}


# Survivor prints for draft-coded fixed END losses (amounts unchanged;
# print block mirrors the _loss shape, B20 P2 pattern).
SURVIVOR_LOSS = {9: 1, 12: 2, 15: 6, 22: 2, 26: 8, 27: 1, 29: 3, 36: 3,
                 57: 5, 70: 10, 84: 2, 112: 3, 122: 2, 153: 2, 163: 8,
                 189: 2, 190: 3, 209: 2, 225: 6, 227: 2, 231: 2, 238: 5,
                 239: 3, 243: 3, 246: 4, 276: 5, 296: 1, 319: 4, 332: 2,
                 338: 3, 341: 4, 342: 15}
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
    """Split long sects into pages (cut block per sid, B20 P2 pattern)."""
    targets = {287: (2,), 150: (3,), 281: (1,), 235: (1, 2),
               344: (2,), 1: (3,), 290: (3,), 232: (2,)}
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
PATCHES.setdefault(62, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(151, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))

def main():
    errors = []
    patches = {k: v for k, v in PATCHES.items() if v}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 21 first (then enrich_p1)")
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
    for _sid, _need in ((1, "b21_has_moonstone = 1"),
                        (102, "b21_has_temujun_ring = 1"),
                        (108, "b21_has_iron_skull == 0"),
                        (117, "b21_has_siyen_crown == 0"),
                        (215, "b21_has_kutyan_emerald == 0"),
                        (317, "b21_cowana = 3"),
                        (243, "b21_cowana = b21_cowana - 1"),
                        (80, "b21_cowana > 0"),
                        (65, "b21_has_herbmastery == 1"),
                        (224, "b21_has_herbmastery == 1"),
                        (89, "b21_has_iron_skull == 1"),
                        (264, "b21_has_iron_skull = 0"),
                        (310, "b21_has_kutyan_emerald == 1"),
                        (54, "b21_has_siyen_crown == 1"),
                        (134, "add_gold(20)"),
                        (201, "add_gold(10)"),
                        (298, "add_gold(30)"),
                        (103, "off103"),
                        (182, "paid182"),
                        (277, "got277"),
                        (251, "b21_has_offerable_special() == 1"),
                        (251, "pack_used() > 0"),
                        (7, "shop7"),
                        (7, "3 - b21_haggle7"),
                        (79, "b21_haggle7 = 1"),
                        (62, "shop62"),
                        (142, "shop142"),
                        (142, "b21_has_lyre = 1"),
                        (151, "shop151"),
                        (324, "shop324"),
                        (253, "b21_pay_gold(7)"),
                        (253, "shop253"),
                        (155, "sell155"),
                        (155, "gold >= 3"),
                        (34, "b21_pay_gold(4)"),
                        (34, "barter"),
                        (321, "b21_pay_gold(2)"),
                        (138, "FP no txn"),
                        (37, "b21_pay_gold(20)"),
                        (152, "gold >= 20"),
                        (77, "gold >= 7"),
                        (96, "gold >= 3"),
                        (17, "b21_pay_gold(3)"),
                        (183, "b21_pay_gold(3)"),
                        (291, "b21_pay_gold(3)"),
                        (328, "b21_pay_gold(10)"),
                        (346, "b21_pay_gold(1)"),
                        (23, "add_gold(10)"),
                        (23, "b21_require_meal()"),
                        (99, "b21_require_meal()"),
                        (104, "b21_require_meal()"),
                        (109, "b21_require_meal()"),
                        (137, "b21_require_meal()"),
                        (185, "b21_require_meal()"),
                        (188, "b21_require_meal()"),
                        (213, "b21_require_meal()"),
                        (241, "b21_require_meal()"),
                        (262, "b21_require_meal()"),
                        (314, "b21_require_meal()"),
                        (349, "b21_require_meal()"),
                        (132, "add_meals_partial(2)"),
                        (330, "add_meals_partial(2)"),
                        (347, "add_meals_partial(1)"),
                        (242, "add_meals_partial(2)"),
                        (28, "lw_end + 3"),
                        (159, "lw_end + 2"),
                        (52, "lw_end + 3"),
                        (347, "lw_end + 3"),
                        (55, "roll_rnt()"),
                        (91, "roll91"),
                        (157, "roll157"),
                        (283, "roll283"),
                        (43, "lw_end = lw_end - 2"),
                        (120, "lw_end = lw_end - 4"),
                        (266, "lw_end = lw_end - 2"),
                        (13, "b21_has_elementalism == 1"),
                        (129, "b21_has_elementalism == 1"),
                        (92, "b21_has_gm(AnimalMastery) == 1"),
                        (302, "b21_has_temujun_ring == 1"),
                        (33, "weapons = ()"),
                        (82, "b21_bow_confiscated = 1"),
                        (268, "b21_bow_confiscated = 0"),
                        (58, "b21_lose_one_pack_no_meal()"),
                        (143, "b21_lose_one_weapon()"),
                        (190, "b21_lose_n_pack_items(2)"),
                        (287, "split long"), (150, "split long"),
                        (281, "split long"), (235, "split long"),
                        (344, "split long"), (1, "split long"),
                        (290, "split long"), (232, "split long")):
        if _need not in _tables.get(_sid, ""):
            errors.append(f"sect{_sid} P2 gate missing ({_need})")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p2: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (cf. B20 enrich_p2): in-pipeline p2 sees the
    # P3/P5-owned TODOs; a final-chunk standalone rerun sees fewer/0.
    _deferred = {"hand-rnt": 15, "immunity": 13, "temp-mods": 5,
                 "evade-rounds": 2, "mech-item": 2}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"P2 TODO remaining {dict(sorted(counts.items()))} (want only deferred hand-rnt15/immunity13/temp5/evade2/mech-item2, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
