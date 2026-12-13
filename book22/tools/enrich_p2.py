#!/usr/bin/env python3
"""P2 gates/takes/Nobles/shops/confiscation/meals/RNT enrichment for Book 22 draft (idempotent).

Re-derived for B22 from B22 source maintext (Dec 11; see decisions.log
p2-*). B21 P2 method mirrored (TODO->comment/code at the TODO anchor,
visibility gates with open fallback kept, deterministic losses,
survivor prints, readability splits); every sect number/amount below
is B22-censused from Materials XHTML maintext, never copied from B21.
B21-only mechanisms with no B22 counterpart are dropped (treasure
trio/haggle chain, Cowana, haggle sect79, room tiers, offering
platform); B22-only mechanisms coded fresh: LIVE Nobles at print
scale under the single-pouch alias ruling (Nobles = Gold Crowns 1:1,
one `gold` variable as B21, source currency word printed per sect;
sect57 coded NORMAL despite its Gold-refusal sentence), shops
sects57/156/61 + curio tolls sects126/21/99 + sell tunnels
sects156/164/278 at source prices, asterisk-held gaol confiscation
family sects52/148/210/228/345 (returns 45/81/187/234/302), sect20
total confiscation incl. Moonstone/pouch (snapshot restore sect308),
sect221 Weapons confiscation chain (returns sects279/33), sect223
robbery pouch wipe + Special loss excl. Moonstone, RNT bands for all
19 hand-only sects + overlap parity losses + sect248 END mod (discipline
checks via the existing b22_has_gm helper; wizard rewrite is P3),
forced meals x8, deterministic restores sects15/119/267.
Clears every P2-owned TODO category after P1 except the documented
P5 deferrals: immunity 7 + temp-mods 6 (combat sects19/67/74/122/
166/169/224). Evade-deferred x4 resolved as branch FPs (rounds P5).
Readability splits: sects1/119/49/8 (B21 P2 owned splits).
Requires book22/rules.ink P2(B22) additions (B22 item toggles wired
into pack_used/special_count/lose-one/reset + confiscation flags;
b22_pay_gold/b22_require_meal pre-exist in clone).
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
BOOK22 = HERE.parent
FULL = BOOK22 / "build" / "full"
CHUNKS = book_paths(BOOK22).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"

T_ITEM = "// TODO(mech-item)\n"
T_GOLD = "// TODO(mech-gold)\n"
T_MEAL = "// TODO(mech-meal)\n"
T_LINK = "// TODO(1-link-other)\n"
T_EVADE = "// TODO(evade-deferred)\n"
T_HAND = "// TODO(hand-rnt)\n"

GH = "b22_has_gm(GrandHuntmastery) == 1"
GN = "b22_has_gm(GrandNexus) == 1"
ASSIM = "b22_has_gm(Assimilance) == 1"
PATHMAN = "b22_has_gm(GrandPathsmanship) == 1"
KAICH = "b22_has_gm(KaiAlchemy) == 1"
MAGI = "b22_has_gm(MagiMagic) == 1"
TELEG = "b22_has_gm(Telegnosis) == 1"
DELIV = "b22_has_gm(Deliverance) == 1"
ELEM = "b22_has_elementalism == 1"
GWM_BOW = "b22_gwm_bow() == 1"
BOW = "b22_bow_held() == 1"


def _meal_code(sid):
    t = "ate%d" % sid
    return ("~ temp %s = b22_require_meal()\n" % t
            + "{ %s == 2:\n" % t
            + "    {\"\"}**Hunted a meal (Grand Huntmastery).**\n"
            + "}\n"
            + "{ %s == 1:\n" % t
            + "    {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ %s == 0:\n" % t
            + "    {\"\"}**Starved. Lost {b22_last_starve} END. (END: {lw_end})**\n"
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


def _restore_max(sid):
    return ("~ temp preR%d = lw_end\n" % sid
            + "~ lw_end = lw_end_max\n"
            + "{ preR%d < lw_end:\n" % sid
            + "    {\"\"}**Restored {lw_end - preR%d} ENDURANCE to original score. (END: {lw_end})**\n" % sid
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


# R5/tunnel-sweep (B22): both exit branches formerly ended ->->
# (tunnel return). Sect knots are entered by normal divert, so a bare
# tunnel return pops an empty frame stack and crashes; branches now
# fall through the "-" gather to the continuation below.
def _tl_gold(sid, n, cur="Gold Crowns"):
    unit = cur[:-1] if n == 1 else cur
    return ("+ { gold < 50 } [Take %d %s.] **Take %d %s.** ->\n" % (n, unit, n, unit)
            + "    ~ temp tg%d = gold\n" % sid
            + "    ~ add_gold(%d)\n" % n
            + "    **Gained {gold - tg%d} %s. Gold: {gold}/50.**\n" % (sid, unit)
            + "+ [Leave the money.] **Leave the money.** ->\n"
            + "-\n")


# R5/tunnel-sweep (B22): same fallthrough fix as _tl_gold (no ->->).
def _tl_loot(sid, n, choice_label, print_label):
    return ("+ { gold < 50 } [Take %s.] **Take %s.** ->\n" % (choice_label, choice_label)
            + "    ~ temp tg%d = gold\n" % sid
            + "    ~ add_gold(%d)\n" % n
            + "    **Gained {gold - tg%d} of %d (%s). Gold: {gold}/50.**\n" % (sid, n, print_label)  # R2 actual-of-nominal (gate gold<50 partial)
            + "+ [Leave the money.] **Leave the money.** ->\n"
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


def _spend(sid, n, unit):
    # unit = source currency word for this sect (singular/plural as printed)
    return ("~ temp paid%d = b22_pay_gold(%d)\n" % (sid, n)
            + "{\"\"}**Paid {paid%d} of %d %s. Gold: {gold}/50.**\n" % (sid, n, unit))


def _gain(sid, n, unit):
    return ("~ temp sg%d = gold\n" % sid
            + "~ add_gold(%d)\n" % n
            + "{\"\"}**Gained {gold - sg%d} of %d %s. Gold: {gold}/50.**\n" % (sid, n, unit))


def _pay_leg(sid, n, unit, label, dest, plural=None):
    return ("+ { gold >= %d } [%s] **%s** ->\n" % (n, label, label)
            + "    ~ temp paid%d = b22_pay_gold(%d)\n" % (sid, n)
            + "    **Paid {paid%d} %s. Gold: {gold}/50.**\n" % (sid, plural or unit)
            + "    -> sect%d\n" % dest)


def _meal_gain(sid, n):
    return ("~ temp mg%d = add_meals_partial(%d)\n" % (sid, n)
            + "{ mg%d > 0:\n" % sid
            + "    {\"\"}**Gained {mg%d} Meals. Meals: {meals}.**\n" % sid
            + "}\n"
            + "{ mg%d == 0:\n" % sid
            + "    {\"\"}**No pack space for Meals. Meals: {meals}.**\n"
            + "}\n")


def _lose_one_loud(sid):
    return ("~ temp got%d = b22_lose_one_pack_item()\n" % sid
            + "{ got%d == 1:\n" % sid
            + "    {\"\"}**Lost {b22_lost_item} (Backpack).**\n"
            + "}\n"
            + "{ got%d == 0:\n" % sid
            + "    {\"\"}**No Backpack items to lose.**\n"
            + "}\n")


def _lose_two_pack(sid):
    out = ""
    for suf in ("a", "b"):
        out += ("~ temp got%d%s = b22_lose_one_pack_item()\n" % (sid, suf)
                + "{ got%d%s == 1:\n" % (sid, suf)
                + "    {\"\"}**Lost {b22_lost_item} (Backpack).**\n"
                + "}\n"
                + "{ got%d%s == 0:\n" % (sid, suf)
                + "    {\"\"}**No Backpack items to lose.**\n"
                + "}\n")
    return out


def _lose_one_weapon_loud(sid):
    return ("~ temp gotw%d = b22_lose_one_weapon()\n" % sid
            + "{ gotw%d == 1:\n" % sid
            + "    {\"\"}**Lost {b22_lost_item} (Weapon). Weapons: {weapons}.**\n"
            + "}\n"
            + "{ gotw%d == 0:\n" % sid
            + "    {\"\"}**No Weapons to lose.**\n"
            + "}\n")


def _fp(text):
    return "// P2: FP no txn (%s)\n" % text


def _indent(block, ind="    "):
    return "".join(ind + ln + "\n" for ln in block.splitlines())


def _unit(cur, price):
    return cur[:-1] if price == 1 and cur.endswith("s") else cur


def _buy_toggle(sid, idx, var, label, price, cur="Nobles"):
    u = _unit(cur, price)
    cond = "gold >= %d and has_backpack == 1 and pack_used() < pack_cap and %s == 0" % (price, var)
    return ("+ { %s } [Buy %s (%d %s).] **Buy %s (%d %s).** ->\n" % (cond, label, price, u, label, price, u)
            + "    ~ temp paid%d_%d = b22_pay_gold(%d)\n" % (sid, idx, price)
            + "    ~ %s = 1\n" % var
            + "    **Paid {paid%d_%d} %s. Bought %s. Gold: {gold}.**\n" % (sid, idx, u, label)
            + "    -> shop%d\n" % sid)


def _buy_weapon(sid, idx, token, label, price, cur="Nobles", print_note=""):
    u = _unit(cur, price)
    cond = "gold >= %d and weapons ? %s == 0 and b22_weapons_total() < 2" % (price, token)
    return ("+ { %s } [Buy %s (%d %s).] **Buy %s (%d %s).** ->\n" % (cond, label, price, u, label, price, u)
            + "    ~ temp paid%d_%d = b22_pay_gold(%d)\n" % (sid, idx, price)
            + "    ~ add_weapon(%s)\n" % token
            + "    **Paid {paid%d_%d} %s. Bought %s. Weapons: {weapons}. Gold: {gold}.**\n" % (sid, idx, u, label + print_note)
            + "    -> shop%d\n" % sid)


def _buy_bow(sid, idx, price, cur="Nobles"):
    u = _unit(cur, price)
    cond = "gold >= %d and b22_has_bow == 0 and b22_weapons_total() < 2" % price
    return ("+ { %s } [Buy Bow (%d %s).] **Buy Bow (%d %s).** ->\n" % (cond, price, u, price, u)
            + "    ~ temp paid%d_%d = b22_pay_gold(%d)\n" % (sid, idx, price)
            + "    ~ b22_has_bow = 1\n"
            + "    **Paid {paid%d_%d} %s. Bought Bow. Gold: {gold}.**\n" % (sid, idx, u)
            + "    -> shop%d\n" % sid)


def _buy_laumspur(sid, idx, price, cur="Nobles"):
    u = _unit(cur, price)
    cond = "gold >= %d and has_backpack == 1 and (pack ? Herbs or pack_used() < pack_cap)" % price
    return ("+ { %s } [Buy Potion of Laumspur (%d %s).] **Buy Potion of Laumspur (%d %s).** ->\n" % (cond, price, u, price, u)
            + "    ~ temp paid%d_%d = b22_pay_gold(%d)\n" % (sid, idx, price)
            + "    ~ add_laumspur(1)\n"
            + "    **Paid {paid%d_%d} %s. Bought Potion of Laumspur (1 dose). Herbs: {laumspur} doses. Gold: {gold}.**\n" % (sid, idx, u)
            + "    -> shop%d\n" % sid)


def _buy_arrows6(sid, idx, price, cur="Nobles"):
    return ("+ { gold >= %d and b22_arrows == 0 } [Buy 6 Arrows (%d %s).] **Buy 6 Arrows (%d %s).** ->\n" % (price, price, cur, price, cur)
            + "    ~ temp paid%d_%d = b22_pay_gold(%d)\n" % (sid, idx, price)
            + "    { b22_has_quiver == 0:\n"
            + "        ~ b22_has_quiver = 1\n"
            + "        {\"\"}**Took Quiver (Special).**\n"
            + "    }\n"
            + "    ~ b22_arrows = 6\n"
            + "    **Paid {paid%d_%d} %s. Bought 6 Arrows. Arrows: {b22_arrows}. Gold: {gold}.**\n" % (sid, idx, cur)
            + "    -> shop%d\n" % sid)


SPECIAL_POOL = [("b22_has_silver_clasp", "Silver Clasp"),  # R1: aligned with b22_has_offerable_special() -- Kutyan/Temujun/Iron Skull added (veteran-carried Specials; source sects164/223 excl. only Moonstone)
                ("b22_has_leonghi_scroll", "Leonghi's Scroll"),
                ("b22_has_emerald_medallion", "Emerald Medallion"),
                ("b22_has_seota_dust", "Pouch of Seota Dust"),
                ("b22_has_talisman_defiance", "Talisman of Defiance"),
                ("b22_has_eye_lhaz", "Eye of Lhaz"),
                ("b22_has_crystal_prism", "Crystal Prism"),
                ("b22_has_siyen_crown", "Siyen Crown"),
                ("b22_has_kutyan_emerald", "Kutyan Emerald"),
                ("b22_has_temujun_ring", "Temujun's Ring"),
                ("b22_has_quiver", "Quiver"),
                ("b22_has_iron_key", "Iron Key"),
                ("b22_has_iron_skull", "Iron Skull")]


def _shop57():
    out = "- (shop57)\n"
    for i, (var, label, price) in enumerate((
            ("b22_has_hammer", "Hammer", 1), ("b22_has_rope", "Rope", 2),
            ("b22_has_mirror", "Silver Mirror", 2), ("b22_has_blanket", "Blanket", 1),
            ("b22_has_steel_flask", "Steel Flask", 1), ("b22_has_pewter_goblet", "Pewter Goblet", 1))):
        out += _buy_toggle(57, i, var, label, price)
    out += "+ [Leave the emporium.] **Leave the emporium.** -> sect97\n"
    return out


def _shop61():
    out = "- (shop61)\n"
    out += _buy_laumspur(61, 0, 3)
    out += _buy_toggle(61, 1, "b22_has_alether", "Potion of Alether", 3)
    out += "+ [Leave the emporium.] **Leave the emporium.** -> sect168\n"
    return out


def _shop156():
    out = "- (shop156)\n"
    out += _buy_weapon(156, 0, "Sword", "Sword", 2)
    out += _buy_toggle(156, 1, "b22_has_whip", "Whip", 2)
    out += _buy_weapon(156, 2, "Axe", "Axe", 2)
    out += _buy_bow(156, 3, 3)
    out += _buy_arrows6(156, 4, 2)
    out += _buy_toggle(156, 5, "b22_has_spyglass", "Spyglass", 3)
    out += _buy_toggle(156, 6, "b22_has_quill_pen", "Quill Pen", 1)
    out += _buy_toggle(156, 7, "b22_has_pot_of_ink", "Pot of Ink", 2)
    for j, (var, label, price) in enumerate((
            ("b22_has_seota_dust", "Pouch of Seota Dust", 10),
            ("b22_has_talisman_defiance", "Talisman of Defiance", 15),
            ("b22_has_eye_lhaz", "Eye of Lhaz", 20))):
        out += ("+ { %s == 1 } [Sell %s (%d Nobles).] **Sell %s (%d Nobles).** ->\n" % (var, label, price, label, price)
                + "    ~ temp sg156_%d = gold\n" % j
                + "    ~ %s = 0\n" % var
                + "    ~ add_gold(%d)\n" % price
                + "    **Sold %s (Special). Received {gold - sg156_%d} of %d Nobles. Gold: {gold}.**\n" % (label, j, price)
                + "    -> shop156\n")
    out += "+ { " + DELIV + " } [The Grand Master Discipline of Deliverance.] **The Grand Master Discipline of Deliverance.** -> sect141\n"
    out += "+ [Do not possess this skill.] **Do not possess this skill.** -> sect58\n"
    return out


def _sell164():
    out = "- (sell164)\n"
    # Source: any Special (Moonstone excluded) 8N / any Weapon 2N / any
    # Backpack Item 1N. One-shot per item (losses are permanent); tunnel
    # is a single linear visit, so no repeat-farm is possible.
    out += "+ { b22_has_offerable_special() == 1 } [Sell 1 Special Item (8 Nobles).] **Sell 1 Special Item (8 Nobles).** ->\n"
    out += "    ~ temp sg164s = gold\n"
    out += "    ~ temp sold164 = 0\n"
    for var, label in SPECIAL_POOL:
        out += ("    { sold164 == 0 and %s == 1:\n" % var
                + "        ~ %s = 0\n" % var
                + ("        ~ b22_arrows = 0\n" if var == "b22_has_quiver" else "")  # R2 quiver sold: strand 0 arrows (veteran No-Quiver mirror; sect156 rebuy gate arrows==0)
                + "        ~ sold164 = 1\n"
                + "        **Sold %s (Special).**\n" % label
                + "    }\n")
    out += ("    { sold164 == 1:\n"
            "        ~ add_gold(8)\n"
            "        **Received {gold - sg164s} of 8 Nobles. Gold: {gold}.**\n"
            "    }\n"
            "    -> sell164\n")
    out += "+ { b22_weapons_total() > 0 } [Sell 1 Weapon (2 Nobles).] **Sell 1 Weapon (2 Nobles).** ->\n"  # R3: Bow/Silver Bow are (Weapons) -- LIST-only gate hid Bow-only holders
    out += ("    ~ temp sg164w = gold\n"
            "    ~ temp gw164 = b22_lose_one_weapon()\n"
            "    { gw164 == 1:\n"
            "        ~ add_gold(2)\n"
            "        **Sold {b22_lost_item}. Received {gold - sg164w} of 2 Nobles. Weapons: {weapons}. Gold: {gold}.**\n"
            "    }\n"
            "    -> sell164\n")
    out += "+ { pack_used() > 0 } [Sell 1 Backpack Item (1 Noble).] **Sell 1 Backpack Item (1 Noble).** ->\n"  # R3: generic pool (Meals last-resort); B22 sect164 has no Meals exclusion -- no-meal helper was B21 sect58 clone residue
    out += ("    ~ temp sg164p = gold\n"
            "    ~ temp gp164 = b22_lose_one_pack_item()\n"
            "    { gp164 == 1:\n"
            "        ~ add_gold(1)\n"
            "        **Sold {b22_lost_item} (Backpack). Received {gold - sg164p} of 1 Noble. Gold: {gold}.**\n"
            "    }\n"
            "    -> sell164\n")
    out += "+ [Leave the merchant.] **Leave the merchant.** -> sect5\n"
    return out


def _sell278():
    out = "- (sell278)\n"
    for j, (var, label, price) in enumerate((
            ("b22_has_nhang_doll", "Nhang Doll", 12),
            ("b22_has_crystal_prism", "Crystal Prism", 8),
            ("b22_has_scava", "Scava Liqueur", 4))):
        out += ("+ { %s == 1 } [Sell %s (%d Nobles).] **Sell %s (%d Nobles).** ->\n" % (var, label, price, label, price)
                + "    ~ temp sg278_%d = gold\n" % j
                + "    ~ %s = 0\n" % var
                + "    ~ add_gold(%d)\n" % price
                + "    **Sold %s. Received {gold - sg278_%d} of %d Nobles. Gold: {gold}.**\n" % (label, j, price)
                + "    -> sell278\n")
    out += "+ [Leave after selling.] **Leave after selling.** -> sect232\n"
    out += "+ [Keep them.] **Keep them.** -> sect320\n"
    return out


def _armoury152():
    out = "- (arm152)\n"
    for token, label in (("Spear", "Spear"), ("Sword", "Short Sword (recorded as Sword)"),
                         ("Mace", "Mace"), ("Warhammer", "Warhammer"), ("Broadsword", "Broadsword")):
        out += ("+ { weapons ? %s == 0 and b22_weapons_total() < 2 } [Take %s.] **Take %s.** ->\n" % (token, label, label)
                + "    ~ add_weapon(%s)\n" % token
                + "    **Took %s (Weapon). Weapons: {weapons}.**\n" % label
                + "    -> arm152\n")
    out += ("+ { b22_has_bow == 0 and b22_weapons_total() < 2 } [Take Bow.] **Take Bow.** ->\n"
            "    ~ b22_has_bow = 1\n"
            "    **Took Bow (Weapon).**\n"
            "    -> arm152\n")
    out += "+ [Leave the armoury.] **Leave the armoury.** -> sect49\n"
    return out


def _rnt_code(sid, mods, bands, note):
    # mods: [(cond_expr, delta)]; bands: [(limit_or_None, target)] on total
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


def _gaol_confiscate():
    return ("~ b22_gear_confiscated = 1\n"
            + "{\"\"}**Weapons, Kai Weapon and Backpack Items confiscated (asterisk-held). Special Items kept.**\n")


def _gaol_return():
    return ("{ b22_gear_confiscated == 1:\n"
            + "    ~ b22_gear_confiscated = 0\n"
            + "    {\"\"}**Confiscated equipment retrieved (asterisks erased).**\n"
            + "}\n")


def _all_confiscate():
    return ("~ b22_gold_confiscated = gold\n"
            + "~ gold = 0\n"
            + "~ b22_all_confiscated = 1\n"
            + "{\"\"}**All equipment confiscated, including Kai Weapon, Belt Pouch and the Moonstone satchel.**\n")


def _all_return(sid):
    return ("{ b22_all_confiscated == 1:\n"
            + "    ~ b22_all_confiscated = 0\n"
            + "    ~ temp gg%d = gold\n" % sid
            + "    ~ add_gold(b22_gold_confiscated)\n"
            + "    {\"\"}**Confiscated equipment restored, including Moonstone and Belt Pouch (+{gold-gg%d} Gold Crowns restored). Gold: {gold}.**\n" % sid
            + "}\n")


def _weapons_confiscate():
    return ("~ b22_weapons_confiscated = 1\n"
            + "{\"\"}**Weapons confiscated (including Kai Weapon).**\n")


def _weapons_return():
    return ("{ b22_weapons_confiscated == 1:\n"
            + "    ~ b22_weapons_confiscated = 0\n"
            + "    {\"\"}**Weapons restored.**\n"
            + "}\n")


def _meal_comment(sid, extra=""):
    return ("// P2: meal structure GrandHuntmastery-exempt basic coded below (b22_require_meal; P3 print upgrades%s)\n" % extra
            + _meal_code(sid))


PATCHES = {
    1: [("str", T_ITEM,
         "// P2: Moonstone forced Special record coded below (imperative record; counts toward Special-12, no cap-exception wording, no discard coded)\n"
         + _forced_special("b22_has_moonstone", "Moonstone"))],
    4: [("str", T_MEAL + T_ITEM + T_LINK,
         _meal_comment(4, "; item/1-link FP: wreckers-escape narrative only, single ->290 kept"))],
    7: [_hdr(7, "loot money tunnel coded below (discover-items list: 3 Gold Crowns + 6 Nobles = 9 single-pouch; listed weapons are own-choice beyond the 2-weapon cap, no record instruction in source -- not tracked)"),
        ("str", "-> sect119\n",
         "// P2: loot money take coded below (keep/leave tunnel, alias total 9)\n"
         + _tl_loot(7, 9, "the looted money (3 Gold Crowns and 6 Nobles)", "3 Gold Crowns and 6 Nobles")
         + "-> sect119\n")],
    8: [("str", T_GOLD + T_HAND,
         "// P2: RNT parity payout coded below (odd pick wins 4 Nobles / even wins 6 Nobles, source parenthetical 1 Noble = 1 Gold Crown; capped actual prints)\n"
         "~ temp roll8 = roll_rnt()\n"
         "{ (roll8 == 1 or roll8 == 3 or roll8 == 5 or roll8 == 7 or roll8 == 9):\n"
         "    ~ temp sg8 = gold\n"
         "    ~ add_gold(4)\n"
         "    {\"\"}**Won {gold - sg8} of 4 Nobles. Gold: {gold}/50.**\n"
         "- else:\n"
         "    ~ temp sg8e = gold\n"
         "    ~ add_gold(6)\n"
         "    {\"\"}**Won {gold - sg8e} of 6 Nobles. Gold: {gold}/50.**\n"
         "}\n")],
    12: [("str", T_HAND,
          "// P2: RNT parity END loss coded below after the draft roll (odd -3 / even -5 per source pick sentence)\n"),
         ("str", "~ temp roll = roll_rnt()\n",
          "~ temp roll = roll_rnt()\n" + _parity_loss(12, 3, 5))],
    13: [("str", T_ITEM,
          "// P2: Meals spoiled coded below (erase-all-Meals sentence; count snapshot print) + broken-rest -1 END coded loss below (draft carried no loss code for this prose amount)\n"
          "~ temp pre13m = meals\n"
          "~ meals = 0\n"
          "{ pre13m > 0:\n"
          "    {\"\"}**Meals spoiled by rats: erased {pre13m}. Meals: {meals}.**\n"
          "}\n"
          "{ pre13m == 0:\n"
          "    {\"\"}**No Meals to spoil.**\n"
          "}\n"
          + _loss(1))],
    14: [("str", T_ITEM,
          _fp("instrument-play narrative (Eldenoran anthem); no possession condition or item txn in source; single ->268 kept"))],
    15: [_hdr(15, "restore-to-original END coded below (Shianti vitality sentence; 'may restore' taken as the sect's sole-exit mechanic)"),
         ("str", "-> sect350\n",
          "// P2: END restored to original score coded below\n" + _restore_max(15) + "-> sect350\n")],
    20: [("str", T_ITEM,
          "// P2: total confiscation coded below (source: all equipment incl. Kai Weapon, Belt Pouch and Moonstone satchel; snapshot-restore sect308; discipline gates coded on Use legs below, none ->226 kept open)\n"
          + _all_confiscate()),
         _gate(328, ASSIM),
         _gate(151, KAICH),
         _gate(3, MAGI)],
    21: [("str", T_GOLD + T_ITEM + T_LINK,
          "// P2: Gold spend coded below (subtract-10 sentence; arrival via gated sect126 buy leg) + Nhang Doll Backpack take coded below (record sentence)\n"
          + _spend(21, 10, "Gold Crowns")
          + "{ b22_has_nhang_doll == 0:\n"
          + "    ~ b22_has_nhang_doll = 1\n"
          + "    {\"\"}**Recorded Nhang Doll (Backpack).**\n"
          + "}\n")],
    23: [_hdr(23, "R1: buy-leg gold gate coded below (food-and-ale leg ->201 gated gold>=2; dest sect201 pay-2 sentence booked there; un-gated clamped pay made passage free at gold<2 -- B20 R4 portal precedent; sibling ->42 kept open)"),
         _gate(201, "gold >= 2")],
    29: [("str", T_MEAL,
          "// P2: meal FP here (Meal bought/paid at sect114 -- spend booked on its Buy leg tunnel, sect93 leg kept; no Meal-unit txn in this sect) + insect-bite -2 END coded loss below (draft carried no loss code for this prose amount)\n"
          + _loss(2))],
    30: [_hdr(30, "R1: buy-leg gold gate coded below (ale leg ->264 gated gold>=1; dest sect264 pay-1 sentence booked there; sibling Do-not ->83 kept open)"),
         _gate(264, "gold >= 1")],
    32: [("str", T_EVADE,
          "// P2: evade-deferred resolved as branch (evade-hide ->210 / stand ->52 kept open; gaol confiscation coded at dests; evade-rounds pricing is P5)\n")],
    33: [_hdr(33, "confiscated-Weapons return coded below (sect221-chain solitary path;Weapons restored sentence)"),
         ("str", "-> sect250\n",
          "// P2: Weapons restored coded below\n" + _weapons_return() + "-> sect250\n")],
    34: [("str", T_ITEM,
          _fp("bridge-dest narrative (Power Word severs the bandit's rope); Magi-magic gate coded at sect196 Use leg; single ->205 kept"))],
    37: [("str", T_HAND,
          "// P2: RNT parity END loss coded below after the draft roll (odd -3 / even -5 per source pick sentence)\n"),
         ("str", "~ temp roll = roll_rnt()\n",
          "~ temp roll = roll_rnt()\n" + _parity_loss(37, 3, 5))],
    38: [("str", T_MEAL + T_ITEM + T_LINK,
          _meal_comment(38, "; item/1-link FP: no item sentence in source, single ->300 kept"))],
    40: [("str", T_HAND
          + "+ [If your total score is now 5 or less.] **If your total score is now 5 or less.** -> sect241\n"
          + "+ [If it is 6 or higher.] **If it is 6 or higher.** -> sect135\n",
          "// P2: vomit -2 END coded loss below (Nexus prose amount; draft carried no loss code) + RNT band coded below (Grand Huntmastery and Grand Nexus +3)\n"
          + _loss(2)
          + _rnt_code(40, [(GH + " and " + GN, 3)], [(5, 241), (None, 135)], "GH+GN +3"))],
    45: [("str", T_ITEM,
          "// P2: Iron Key forced Special record coded below (Mark sentence; cap-discard exception per source -- toggle excluded from special count in rules) + gaol confiscation return coded below (retrieve-equipment sentence)\n"
          + _forced_special("b22_has_iron_key", "Iron Key")
          + _gaol_return())],
    52: [("str", T_ITEM,
          "// P2: gaol-wagon confiscation coded below (asterisk-held: Weapons/Kai Weapon/Backpack Items held flag, Special Items kept per source; Belt Pouch not confiscated; returns sects45/81/187/234/302)\n"
          + _gaol_confiscate())],
    54: [("str", T_ITEM + T_LINK,
          "// P2: underwater losses coded below as deterministic lose-1 Backpack (first-item position inexpressible) + lose-1 Weapon (own-choice inexpressible, B21 precedent); 1-link consumed here\n"
          + _lose_one_loud(54) + _lose_one_weapon_loud(54))],
    55: [("str", T_ITEM + T_HAND
          + "+ [If your total score is 5 or lower.] **If your total score is 5 or lower.** -> sect44\n"
          + "+ [If it is 6 or higher.] **If it is 6 or higher.** -> sect246\n",
          "// P2: item FP (root-climbing narrative; Rope possession mod coded in the RNT below) + RNT band coded below (Grand Huntmastery +3 / Rope +2 / END<=10 -1)\n"
          + _rnt_code(55, [(GH, 3), ("b22_has_rope == 1", 2), ("lw_end <= 10", -1)],
                      [(5, 44), (None, 246)], "GH+3 Rope+2 END<=10-1"))],
    57: [("str", T_GOLD + T_ITEM + "-> sect97\n",
          "// P2: emporium shop loop coded below at sign prices in Nobles (Hammer1/Rope2/Silver Mirror2/Blanket1/Steel Flask1/Pewter Goblet1; sect57 Gold-refusal sentence coded NORMAL per single-pouch alias ruling -- buys pay from the one pouch; leave ->97 kept)\n"
          + _shop57())],
    60: [("str", T_ITEM,
          _fp("bridge-escape narrative only (bandit rope severed upstream); no item sentence; single ->205 kept"))],
    61: [("str", T_GOLD + T_ITEM + T_LINK + "To leave the emporium and continue along the main street.\n-> sect168\n",
          "// P2: herbalist shop loop coded below (Laumspur 3 Nobles dose live via post-combat offer / Alether 3 Nobles inert take, drink hook deferred P5; leave ->168 kept; 1-link consumed by loop)\n"
          + _shop61())],
    63: [("str", T_HAND
          + "+ [If your total score is now 0–1.] **If your total score is now 0–1.** -> sect162\n"
          + "+ [If it is 2–6.] **If it is 2–6.** -> sect297\n"
          + "+ [If it is 7 or higher.] **If it is 7 or higher.** -> sect256\n",
          _rnt_code(63, [(GH, 1), (ASSIM, 2)], [(1, 162), (6, 297), (None, 256)], "GH+1 Assim+2"))],
    66: [("str", T_ITEM,
          "// P2: ferry possession gate coded below on the afford leg (2 Nobles fare; spend booked at dest sect188 hand-over sentence, no double-count; Do-not-have ->287 kept open, barter delete coded there)\n"),
         _gate(188, "gold >= 2")],
    71: [("str", T_ITEM,
          "// P2: soothsayer fee coded on the Pay leg below (5 Nobles-or-Gold-Crowns tunnel spend, single-pouch alias; dest sect283 'count out five coins' carries no second spend)\n"),
         ("str", "+ [Pay the Soothsayer 5 Nobles (or 5 Gold Crowns).] **Pay the Soothsayer 5 Nobles (or 5 Gold Crowns).** -> sect283\n",
          _pay_leg(71, 5, "Noble", "Pay the Soothsayer 5 Nobles (or 5 Gold Crowns).", 283, plural="Nobles"))],
    73: [("str", T_ITEM,
          _fp("gate-leap/tug-of-war narrative (Melchar loses HIS breeches); no item sentence; single ->174 kept"))],
    78: [("str", T_GOLD,
          _fp("gold word is the night guards' gold armour description; Bisutan visited/not legs kept open (veteran carry-over wiring is P3 wizard scope, not coded here)"))],
    80: [("str", T_LINK,
          _fp("puzzle answer sect (P1 sect2 divert); single ->15 kept"))],
    81: [("str", T_ITEM,
          "// P2: gaol confiscation return coded below (retrieve-equipment sentence; flag from sects52/148/210/228/345)\n"
          + _gaol_return())],
    82: [("str", T_ITEM,
          "// P2: FP no item txn (creature grips your forearm/weapon narrative, weapon kept; draft -3 END already coded, survivor print below)\n")],
    83: [_hdr(83, "information fee coded on the Pay leg below (3 Nobles tunnel spend; dest sect315 carries no second spend; refuse ->217 kept open)"),
         ("str", "+ [Pay the man 3 Nobles (1 Noble = 1 Gold Crown).] **Pay the man 3 Nobles (1 Noble = 1 Gold Crown).** -> sect315\n",
          _pay_leg(83, 3, "Noble", "Pay the man 3 Nobles (1 Noble = 1 Gold Crown).", 315, plural="Nobles"))],
    84: [("str", T_GOLD + T_ITEM + T_LINK,
          "// P2: Silver Clasp forced Special record coded below (record sentence, pocket) + offered 10 Gold Crowns coded as keep-choice tunnel below (if-you-decide-to-accept sentence)\n"
          + _forced_special("b22_has_silver_clasp", "Silver Clasp")
          + _tl_gold(84, 10))],
    85: [("str", T_ITEM + T_HAND
          + "+ [If your total score is now 4 or lower.] **If your total score is now 4 or lower.** -> sect311\n"
          + "+ [If it is 5 or higher.] **If it is 5 or higher.** -> sect134\n",
          "// P2: item FP (magnified-vision narrative, retained discipline needs no gate; no item txn) + RNT band coded below (Grand Huntmastery +2 / Assimilance +1)\n"
          + _rnt_code(85, [(GH, 2), (ASSIM, 1)], [(4, 311), (None, 134)], "GH+2 Assim+1"))],
    91: [("str", T_HAND
          + "+ [If your total score is now 0–3.] **If your total score is now 0–3.** -> sect28\n"
          + "+ [If it is now 4–6.] **If it is now 4–6.** -> sect348\n"
          + "+ [If it is 7 or higher.] **If it is 7 or higher.** -> sect231\n",
          _rnt_code(91, [(GH, 2)], [(3, 28), (6, 348), (None, 231)], "GH+2"))],
    93: [("str", T_MEAL,
          "// P2: insect-bite -2 END coded loss below (prose amount before the meal sentence; draft carried no loss code) + meal structure GrandHuntmastery-exempt basic coded below\n"
          + _loss(2) + _meal_code(93))],
    94: [("str", T_ITEM,
          "// P2: equipment losses coded below as deterministic lose-2 Backpack (erase-any-two sentence; own-choice inexpressible, B21 precedent)\n"
          + _lose_two_pack(94))],
    97: [_hdr(97, "information fee coded on the Pay leg below (3 Nobles tunnel spend; dest sect315 carries no second spend; refuse ->217 kept open)"),
         ("str", "+ [Pay the man 3 Nobles (1 Noble = 1 Gold Crown).] **Pay the man 3 Nobles (1 Noble = 1 Gold Crown).** -> sect315\n",
          _pay_leg(97, 3, "Noble", "Pay the man 3 Nobles (1 Noble = 1 Gold Crown).", 315, plural="Nobles"))],
    98: [("str", T_ITEM,
          _fp("market-stall narrative: Laumspur advertised at 2 Nobles in prose but source offers no purchase choice/instruction here (ask-vendor ->238 / leave ->53 kept); no buy invented"))],
    99: [("str", T_GOLD + T_ITEM + T_LINK,
          "// P2: barter spend coded below (7 Gold Crowns sentence; arrival via gated sect126 barter leg) + Nhang Doll Backpack take coded below (record sentence)\n"
          + _spend(99, 7, "Gold Crowns")
          + "{ b22_has_nhang_doll == 0:\n"
          + "    ~ b22_has_nhang_doll = 1\n"
          + "    {\"\"}**Recorded Nhang Doll (Backpack).**\n"
          + "}\n")],
    101: [("str", T_MEAL,
          _meal_comment(101))],
    102: [("str", T_MEAL + T_ITEM + T_LINK,
          "// P2: Laumspur gift coded below (two-Potions direct gain, capped actual print; offer carries no keep-condition sentence) + meal structure GrandHuntmastery-exempt basic coded below\n"
          "~ temp lg102 = laumspur\n"
          "~ add_laumspur(2)\n"
          "{\"\"}**Gained {laumspur - lg102} Potions of Laumspur. Herbs: {laumspur} doses.**\n"
          + _meal_code(102))],
    # R5/tunnel-sweep (B22): the three exit branches formerly ended
    # ->->; they now fall through the "-" gather to sect205 below.
    104: [("str", T_ITEM + T_LINK,
          "// P2: Liera potion takes coded below (keep 1/2 of two Potions of Liera as Backpack Items, 1 slot each; 1-link consumed by tunnel)\n"
          "+ { has_backpack == 1 and pack_used() + 1 <= pack_cap and b22_liera == 0 } [Take 1 Potion of Liera.] **Take 1 Potion of Liera.** ->\n"
          "    ~ b22_liera = 1\n"
          "    **Took 1 Potion of Liera (Backpack).**\n"
          "+ { has_backpack == 1 and pack_used() + 2 <= pack_cap and b22_liera == 0 } [Take 2 Potions of Liera.] **Take 2 Potions of Liera.** ->\n"
          "    ~ b22_liera = 2\n"
          "    **Took 2 Potions of Liera (Backpack).**\n"
          "+ [Leave the Liera.] **Leave the Liera.** ->\n"
          "-\n")],
    105: [("str", T_ITEM,
          "// P2: FP no item txn (first-round-unarmed/hurled-Kai-Weapon combat staging; combat-shape pricing is P5 per B21 sect31 pattern)\n")],
    106: [("str", T_ITEM + T_LINK,
          "// P2: Bow cleaved coded below (explicit delete-Bow sentence before combat; Kai Weapon kept per source)\n"
          "{ b22_has_bow == 1:\n"
          "    ~ b22_has_bow = 0\n"
          "    {\"\"}**Bow cleaved in two (deleted).**\n"
          "}\n")],
    109: [("str", T_ITEM,
          "// P2: Leonghi's Scroll forced Special record coded below (record sentence, tunic pocket; erased on delivery sect275)\n"
          + _forced_special("b22_has_leonghi_scroll", "Leonghi's Scroll"))],
    110: [("str", T_ITEM,
          _fp("purse of 100,000 Nobles is Wrok's race fortune, not player money; pre-combat narrative only"))],
    112: [("str", T_EVADE,
          "// P2: evade-deferred resolved as pre-combat branch (no in-sect combat; stand ->270 / evade-climb ->242 kept open; evade-rounds pricing is P5 at combat sects, B21 sect295 pattern)\n")],
    114: [_hdr(114, "meal buy coded on the Buy leg below (4 Nobles tunnel spend; dest sect29 FP no double-count; Decide-not ->93 kept open)"),
         ("str", "+ [Buy a Meal here.] **Buy a Meal here.** -> sect29\n",
          "+ { gold >= 4 } [Buy a Meal here.] **Buy a Meal here.** ->\n"
          "    ~ temp paid114 = b22_pay_gold(4)\n"
          "    **Paid {paid114} Nobles. Gold: {gold}/50.**\n"
          "    -> sect29\n")],
    116: [("str", T_ITEM,
          _fp("market-stall narrative as sect98 (2-Noble Laumspur advertisement carries no purchase choice in source); legs kept"))],
    119: [("str", T_ITEM,
          "// P2: sleep restore coded below (may-restore-6 sentence, deterministic restore); Curing+Moonstone cure prose is narrative (no item txn, Moonstone kept)\n"
          + _restore(119, 6))],
    120: [("str", T_LINK,
          _fp("puzzle answer sect (P1 sect107 divert); single ->15 kept"))],
    124: [("str", T_ITEM,
          "// P2: room spend coded below (place-two-coins sentence; entry gated at sect138 Enter leg gold>=2, no double-count there)\n"
          + _spend(124, 2, "Nobles"))],
    126: [("str", T_GOLD,
          "// P2: doll possession gates coded below (Willing leg ->21 / barter leg ->99; spends booked at dests sects21/99; Leave curio shop ->204 kept open; R2 legs = buy-toggle pack form)\n"),
          _gate(21, "gold >= 10 and has_backpack == 1 and pack_used() < pack_cap and b22_has_nhang_doll == 0"),  # R2 buy-toggle pack form (was gold-only: full-pack 11th slot resellable sect278)
          _gate(99, "gold >= 7 and has_backpack == 1 and pack_used() < pack_cap and b22_has_nhang_doll == 0")],
    128: [("str", T_HAND,
          "// P2: RNT parity END loss coded below after the draft roll (odd -3 / even -5 per source pick sentence)\n"),
         ("str", "~ temp roll = roll_rnt()\n",
          "~ temp roll = roll_rnt()\n" + _parity_loss(128, 3, 5))],
    129: [("str", T_HAND
          + "+ [If your total score is now 3 or less.] **If your total score is now 3 or less.** -> sect9\n"
          + "+ [If it is 4 or more.] **If it is 4 or more.** -> sect183\n",
          _rnt_code(129, [(GH, 2)], [(3, 9), (None, 183)], "GH+2"))],
    130: [("str", T_ITEM + T_HAND
          + "+ [If your total score is now 4 or lower.] **If your total score is now 4 or lower.** -> sect222\n"
          + "+ [If it is 5 or higher.] **If it is 5 or higher.** -> sect81\n",
          "// P2: item FP (hurled-torch narrative; torch is untracked scenery, no record/erase sentence) + RNT band coded below (Assimilance +3)\n"
          + _rnt_code(130, [(ASSIM, 3)], [(4, 222), (None, 81)], "Assim+3"))],
    135: [("str", T_LINK,
          _fp("draft -1 END already coded and kept (survivor print below); single ->77 kept"))],
    138: [_hdr(138, "tavern possession gate coded below (Enter leg gold>=2; spend booked at dest sect124 two-coins sentence; Choose-not ->36 kept open)"),
          _gate(124, "gold >= 2")],
    141: [("str", T_ITEM + T_LINK,
          "// P2: Emerald Medallion optional Special take coded below (wish-to-accept record sentence, pocket; 1-link consumed by tunnel)\n"
          + _tl_special("b22_has_emerald_medallion", "Emerald Medallion"))],
    142: [("str", T_HAND
          + "+ [If your total score is now 4 or lower.] **If your total score is now 4 or lower.** -> sect132\n"
          + "+ [If it is 5 or higher.] **If it is 5 or higher.** -> sect198\n",
          _rnt_code(142, [(GH, 2)], [(4, 132), (None, 198)], "GH+2"))],
    148: [("str", T_ITEM,
          "// P2: gaol-wagon confiscation coded below (asterisk-held model as sect52; Special Items kept)\n"
          + _gaol_confiscate())],
    150: [("str", T_ITEM,
          "// P2: Bow possession gate coded below (fire-Arrow use leg ->233; Do-not-have ->105 kept open; arrow spend pricing is P4)\n"),
          _gate(233, BOW)],
    152: [("str", T_ITEM + T_LINK + "To leave the armoury.\n-> sect49\n",
          "// P2: armoury weapon takes coded below (wish-to-take sentence; loop gathered, 2-weapon cap gates inside; Short Sword recorded as Sword token -- Armory has no ShortSword token, B21 mapping precedent; leave ->49 kept)\n"
          + _armoury152())],
    153: [_hdr(153, "meal gain coded below (up-to-3-Meals sentence, capped actual print) + Elementalism gate coded below (Do-not-possess ->94 kept open)"),
          ("str", "+ [Elementalism.] **Elementalism.** -> sect117\n",
           "// P2: Meal gain coded below (mule-and-food sentence)\n" + _meal_gain(153, 3)
           + "+ [Elementalism.] **Elementalism.** -> sect117\n"),
          _gate(117, ELEM)],
    156: [("str", T_ITEM
          + "+ [The Grand Master Discipline of Deliverance.] **The Grand Master Discipline of Deliverance.** -> sect141\n"
          + "+ [Do not possess this skill.] **Do not possess this skill.** -> sect58\n",
          "// P2: Nhang shop loop coded below at source prices in Nobles (buys Sword2/Whip2/Axe2/Bow3/6 Arrows2/Spyglass3/Quill Pen1/Pot of Ink2; one-shot sells of the three sect167 Specials at 10/15/20; Whip recorded as Backpack toggle -- Armory has no Whip token; Deliverance exit ->141 gated inside loop, absent ->58 kept)\n"
          + _shop156())],
    164: [("str", T_ITEM + "-> sect5\n",
          "// P2: fence sell tunnel coded below (any Special excl. Moonstone 8N / any Weapon 2N / any Backpack Item 1N per source offer sentence; deterministic first-held losses, one-shot per item, single linear visit; leave ->5)\n"
          + _sell164())],
    167: [("str", T_ITEM + T_LINK,
          "// P2: three Kitaezi Specials forced records coded below (presented-with-three-special-items sentence; Seota Dust one-use restore/Talisman/Eye effects are item-use hooks -- sellable sect156, use pricing deferred with combat/item hooks P5)\n"
          + _forced_special("b22_has_seota_dust", "Pouch of Seota Dust")
          + _forced_special("b22_has_talisman_defiance", "Talisman of Defiance")
          + _forced_special("b22_has_eye_lhaz", "Eye of Lhaz"))],
    171: [("str", T_MEAL + T_ITEM,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b22_require_meal; P3 print upgrades); item FP: map-unfold/Moonstone-possession narrative, no item txn\n"
          + _meal_code(171))],
    180: [("str", T_ITEM,
          "// P2: FP no txn (emporium browsing narrative; price enquiry ->57 and sell-only ->278 legs kept open, mechanics coded at those dests)\n")],
    187: [("str", T_ITEM,
          "// P2: gaol confiscation return coded below (retrieve-equipment sentence)\n"
          + _gaol_return())],
    188: [_hdr(188, "ferry fare spend coded below (hand-over-your-money sentence; sole dest of gated afford legs sects66/211/341; cannot-pay dest sect287 barter delete coded there)"),
         ("str", "-> sect197\n",
          "// P2: fare spend coded below (2 Nobles)\n" + _spend(188, 2, "Nobles") + "-> sect197\n")],
    189: [("str", T_HAND
          + "+ [If your total is now 4 or less.] **If your total is now 4 or less.** -> sect133\n"
          + "+ [If it is 5 or higher.] **If it is 5 or higher.** -> sect87\n",
          _rnt_code(189, [(GH, 3)], [(4, 133), (None, 87)], "GH+3"))],
    196: [("str", T_ITEM,
          "// P2: discipline gates coded below (Kai-alchemy ->332 / Elementalism ->251 / Magi-magic ->34; none-or-decline ->140 kept open; source If-you-possess sentences)\n"),
          _gate(332, KAICH),
          _gate(251, ELEM),
          _gate(34, MAGI)],
    201: [_hdr(201, "food-and-ale spend coded below (pay-him-2-Nobles sentence; hosted meal carries no Meal-unit txn)"),
          ("str", "-> sect71\n",
           "// P2: 2 Nobles spend coded below\n" + _spend(201, 2, "Nobles") + "-> sect71\n")],
    202: [("str", T_HAND,
          "// P2: half-pike wound -4 END coded loss below (prose amount before the pick; draft carried no loss code) + RNT parity END loss coded below after the draft roll (odd -3 / even -5)\n"
          + _loss(4)),
         ("str", "~ temp roll = roll_rnt()\n",
          "~ temp roll = roll_rnt()\n" + _parity_loss(202, 3, 5))],
    205: [("str", T_MEAL + T_LINK,
          _meal_comment(205, "; 1-link FP single ->177 kept"))],
    206: [_hdr(206, "loot money tunnel coded below (discover-items list money: 8 Nobles; listed weapons own-choice beyond cap, no record instruction -- not tracked)"),
          ("str", "+ [Attempt to leave the racetrack by the main exit.] **Attempt to leave the racetrack by the main exit.** -> sect179\n",
           "// P2: loot money take coded below (keep/leave tunnel)\n"
           + _tl_loot(206, 8, "the looted money (8 Nobles)", "8 Nobles")
           + "+ [Attempt to leave the racetrack by the main exit.] **Attempt to leave the racetrack by the main exit.** -> sect179\n")],
    208: [("str", "-> combat(\"Zhürc\", 52, 40, 0, 0, 0) ->\n",
           "// P2: -4 END coded loss below (source lose-4 sentence before combat header; draft carried no marker/loss code for this prose amount -- R1 audit find; death-guarded via _loss)\n"
           + _loss(4)
           + "-> combat(\"Zhürc\", 52, 40, 0, 0, 0) ->\n")],
    210: [("str", T_ITEM,
          "// P2: gaol-wagon confiscation coded below (asterisk-held model as sect52; Special Items kept)\n"
          + _gaol_confiscate())],
    211: [_hdr(211, "ferry possession gate coded below (afford leg gold>=2 ->188; spend booked at sect188; Do-not-have ->287 kept open)"),
          _gate(188, "gold >= 2")],
    213: [_hdr(213, "Kai-alchemy gate coded below (elder-amulet use leg ->17; Do-not-possess ->229 kept open)"),
          _gate(17, KAICH)],
    220: [_hdr(220, "meal gain coded below (another-3-Meals fruit sentence, capped actual print) + Elementalism gate coded below (Choose-not ->284 kept open)"),
          ("str", "+ [Use it.] **Use it.** -> sect48\n",
           "// P2: Meal gain coded below\n" + _meal_gain(220, 3)
           + "+ [Use it.] **Use it.** -> sect48\n"),
          _gate(48, ELEM)],
    221: [_hdr(221, "Weapons confiscation coded below (City Guard sentence incl. Kai Weapon; Backpack/Specials not taken here; returns sects279/33; Kai-alchemy Mind-Charm leg ->279 gated below)"),
          ("str", "+ [Kai-alchemy.] **Kai-alchemy.** -> sect279\n",
           "// P2: Weapons confiscation coded below (held flag; restored sects279/33)\n"
           + _weapons_confiscate()
           + "+ [Kai-alchemy.] **Kai-alchemy.** -> sect279\n"),
          _gate(279, KAICH)],
    224: [("str", T_ITEM,
          "// P2: FP no item txn (Kai Weapon raise narrative; Valiance situational +8 and immunity/temp families are P5 scope -- deferred markers above kept)\n")],
    223: [("str", T_GOLD + T_ITEM,
          "// P2: robbery coded below (erase-all-Gold-Crowns-and-Nobles sentence = single pouch to 0 under alias; lose-one-Special deterministic pool excl. Moonstone per source -- own-choice inexpressible, B21 precedent; R1: pre-gold snapshot print = actual delta)\n"
          "~ temp pre223gold = gold\n"
          "~ gold = 0\n"
          "{\"\"}**Belt Pouch emptied: all Gold Crowns and Nobles erased (lost {pre223gold}). Gold: {gold}/50.**\n"
          "~ temp done223 = 0\n"
          + "".join("{ done223 == 0 and %s == 1:\n    ~ %s = 0\n%s    ~ done223 = 1\n    {\"\"}**Erased %s (Special).**\n}\n" % (v, v, ("    ~ b22_arrows = 0\n" if v == "b22_has_quiver" else ""), l)  # R2 quiver erased: strand 0 arrows
                    for v, l in SPECIAL_POOL)
          + "{ done223 == 0:\n"
          + "    {\"\"}**No Special Items to lose (Moonstone kept).**\n"
          + "}\n")],
    227: [("str", T_HAND
          + "+ [If your total score is now 4 or less.] **If your total score is now 4 or less.** -> sect208\n"
          + "+ [If it is 5 or more.] **If it is 5 or more.** -> sect11\n",
          _rnt_code(227, [(GH, 2), ("lw_end <= 14", -1), ("lw_end >= 15", 1)],
                    [(4, 208), (None, 11)], "GH+2 END<=14-1 END>=15+1"))],
    228: [("str", T_ITEM,
          "// P2: gaol-wagon confiscation coded below (asterisk-held model as sect52; Special Items kept)\n"
          + _gaol_confiscate())],
    229: [("str", T_HAND
          + "+ [If your total score is now 3 or lower.] **If your total score is now 3 or lower.** -> sect79\n"
          + "+ [If it is 4 or higher.] **If it is 4 or higher.** -> sect199\n",
          _rnt_code(229, [(GH, 2)], [(3, 79), (None, 199)], "GH+2"))],
    232: [_hdr(232, "R1: buy-leg gold gate coded below (ale leg ->264 gated gold>=1; dest sect264 pay-1 sentence booked there; sibling Do-not ->83 kept open)"),
          _gate(264, "gold >= 1")],
    234: [("str", T_ITEM,
          "// P2: gaol confiscation return coded below (retrieve-equipment sentence)\n"
          + _gaol_return())],
    237: [("str", T_HAND
          + "+ [If your total score is now 5 or less.] **If your total score is now 5 or less.** -> sect241\n"
          + "+ [If it is 6 or higher.] **If it is 6 or higher.** -> sect135\n",
          _rnt_code(237, [(GH + " and " + GN, 3)], [(5, 241), (None, 135)], "GH+GN +3"))],
    241: [("str", T_LINK,
          _fp("draft -3 END already coded and kept (survivor print below); single ->77 kept"))],
    244: [("str", T_MEAL + T_LINK,
          _meal_comment(244, "; 1-link FP single ->109 kept"))],
    245: [("str", T_LINK,
          _fp("pre-combat staging narrative (Medallion of Weaponskill title); single ->combat kept, combat-shape/temp pricing is P5"))],
    247: [("str", T_ITEM,
          "// P2: arrow spends coded below as guarded decrement (two Arrows fired in prose; print actual; bow-gate/spend audit refinement is P4, B21 partition)\n"
          "{ b22_arrows >= 2:\n"
          "    ~ b22_arrows = b22_arrows - 2\n"
          "    {\"\"}**Arrows spent: 2. Arrows: {b22_arrows}.**\n"
          "- else:\n"
          "    {\"\"}**No Arrows to fire.**\n"
          "}\n")],
    248: [("str", "~ temp roll = roll_rnt()\n"
          + "// silent RNT (boring turn-to, no stakes text)\n"
          + "{roll <= 2:\n"
          + "    -> sect321\n"
          + "- else:\n"
          + "    -> sect261\n"
          + "}\n",
          _rnt_code(248, [("lw_end <= 8", -1)], [(2, 321), (None, 261)], "END<=8-1 (draft silent partition corrected)"))],
    251: [("str", T_ITEM,
          _fp("bridge-dest narrative (Elementalism rockfall severs the bandit's rope); gate coded at sect196 Use leg; single ->205 kept"))],
    256: [("str", T_LINK,
          _fp("draft -2 END already coded and kept (survivor print below); single ->280 kept"))],
    259: [_hdr(259, "innkeeper spend coded below (pay-the-innkeeper-6-Nobles sentence; arrival via gated sect300 Pay leg)"),
          ("str", "~ end_section_healing(0)\n",
           "~ end_section_healing(0)\n// P2: 6 Nobles spend coded below\n" + _spend(259, 6, "Nobles"))],
    264: [("str", T_GOLD,
          "// P2: ale spend coded below (erase either 1 Gold Crown or 1 Noble -- single-pouch alias pays 1) + Telegnosis/Kai-alchemy gates coded on Use legs below (neither ->340 kept open)\n"
          + _spend(264, 1, "Noble")),
         _gate(159, TELEG),
         _gate(326, KAICH)],
    266: [("str", T_EVADE,
          "// P2: evade-deferred resolved as branch (draft -3 END coded above with survivor print; attack ->82 / evade ->143 kept open; evade-rounds pricing is P5)\n")],
    267: [_hdr(267, "deterministic +3 END restore coded below (food-and-wine sentence; empties mech_untodoed debt) + Bow/Kai-alchemy/Elementalism gates coded on Use legs below (none ->276 kept open)"),
          ("str", "+ [Use it.] **Use it.** -> sect306\n",
           "// P2: +3 END coded restore (village food and wine)\n" + _restore(267, 3)
           + "+ [Use it.] **Use it.** -> sect306\n"),
          _gate(306, BOW),
          _gate(240, KAICH),
          _gate(62, ELEM)],
    269: [("str", T_ITEM,
          "// P2: FP no item txn (instrument-play narrative carries no possession condition in source; instrument state is P3 kit scope); psychic-susceptibility combat mod kept for P5 (immunity/temp family)\n")],
    271: [("str", T_ITEM,
          "// P2: Scava bottle optional Backpack take coded below (wish-to-accept record sentence; saleable sect278 as Scava Liqueur)\n"
          + _tl_pack("b22_has_scava", "Bottle of Scava"))],
    274: [("str", T_HAND
          + "+ [If your total score is now 0–8.] **If your total score is now 0–8.** -> sect106\n"
          + "+ [If it is 9 or higher.] **If it is 9 or higher.** -> sect317\n",
          _rnt_code(274, [(GWM_BOW, 5)], [(8, 106), (None, 317)], "Grand Weaponmastery with Bow +5"))],
    275: [("str", T_ITEM,
          "// P2: Leonghi's Scroll delivery erase coded below (erase-this-item sentence; guarded) + Elementalism/Kai-alchemy gates coded on Use legs below (neither ->76 kept open)\n"
          + _erase_special("b22_has_leonghi_scroll", "Leonghi's Scroll")),
         _gate(329, ELEM),
         _gate(191, KAICH)],
    278: [("str", "+ [Make the appropriate adjustments to your Action Chart.] **Make the appropriate adjustments to your Action Chart.** -> sect232\n"
          + "+ [Keep them.] **Keep them.** -> sect320\n",
          "// P2: sell tunnel coded below (one-shot sells: Nhang Doll 12 / Crystal Prism 8 / Scava Liqueur 4 Nobles, possession-gated toggles erased on sale; gains booked here, dest sect232 receipt prose carries no second gain)\n"
          + _sell278())],
    279: [_hdr(279, "confiscated-Weapons return coded below (Mind-Charm apology sentence, sect221 seizure flag)"),
         ("str", "-> sect250\n",
          "// P2: Weapons restored coded below\n" + _weapons_return() + "-> sect250\n")],
    280: [_hdr(280, "Siyen Crown possession gate coded below (Crown leg ->333; Do-not-possess ->123 kept open)"),
          _gate(333, "b22_has_siyen_crown == 1")],
    287: [("str", T_ITEM,
          "// P2: ferry barter coded below as deterministic lose-1 Backpack (delete-one-of-your-choosing sentence; own-choice inexpressible, B21 precedent)\n"
          + _lose_one_loud(287))],
    294: [("str", T_HAND
          + "+ [If your total score is now 3 or lower.] **If your total score is now 3 or lower.** -> sect207\n"
          + "+ [If it is 4 or higher.] **If it is 4 or higher.** -> sect175\n",
          _rnt_code(294, [(GH, 2)], [(3, 207), (None, 175)], "GH+2"))],
    295: [("str", T_ITEM,
          "// P2: ferry barter coded below as deterministic lose-1 Backpack (accept-one-Backpack-Item-in-lieu sentence, post-robbery path)\n"
          + _lose_one_loud(295))],
    297: [("str", T_LINK,
          _fp("draft -5 END already coded and kept (survivor print below); single ->280 kept"))],
    300: [_hdr(300, "inn possession gate coded below (Pay leg gold>=6 ->259; spend booked at dest sect259 pay sentence; Do-not ->325 kept open)"),
          _gate(259, "gold >= 6")],
    302: [("str", T_ITEM,
          "// P2: gaol confiscation return coded below (retrieve-equipment sentence; Grand-Nexus torch prose is narrative, retained discipline)\n"
          + _gaol_return())],
    304: [("str", T_ITEM + T_LINK,
          "// P2: underwater loss coded below as deterministic lose-1 Backpack (third-item position inexpressible, B21 precedent); 1-link consumed here\n"
          + _lose_one_loud(304))],
    305: [("str", T_HAND
          + "+ [If your total score is now 4 or less.] **If your total score is now 4 or less.** -> sect241\n"
          + "+ [If it is 5 or higher.] **If it is 5 or higher.** -> sect135\n",
          _rnt_code(305, [(GH + " and " + GN, 3)], [(4, 241), (None, 135)], "GH+GN +3 (threshold differs from sects40/237)"))],
    307: [("str", T_EVADE,
          "// P2: evade-deferred resolved as branch (attack ->82 / evade ->143 kept open; evade-rounds pricing is P5)\n")],
    308: [_hdr(308, "sect20 total-confiscation restore coded below (snapshot pouch restored, Moonstone satchel recovered) + Crystal Prism take tunnel coded below (shack list tags it Special Item; remaining shack list carries no record sentence in source -- own-choice scenery loot not tracked, see decisions p2-confiscation)"),
          ("str", "-> sect137\n",
           "// P2: confiscated equipment restored coded below\n" + _all_return(308)
           + _tl_special("b22_has_crystal_prism", "Crystal Prism")
           + "-> sect137\n")],
    311: [("str", T_HAND,
          "// P2: RNT parity END loss coded below after the draft roll (odd -4 / even -2, reversed vs sects12/37/128/202 per source)\n"),
         ("str", "~ temp roll = roll_rnt()\n",
          "~ temp roll = roll_rnt()\n" + _parity_loss(311, 4, 2))],
    312: [("str", T_HAND
          + "+ [If your total score is now 4 or lower.] **If your total score is now 4 or lower.** -> sect202\n"
          + "+ [If it is 5 or higher.] **If it is 5 or higher.** -> sect12\n",
          _rnt_code(312, [(GH, 2)], [(4, 202), (None, 12)], "GH+2"))],
    314: [("str", T_HAND
          + "+ [If your total score is now 4 or lower.] **If your total score is now 4 or lower.** -> sect337\n"
          + "+ [If it is 5 or higher.] **If it is 5 or higher.** -> sect286\n",
          _rnt_code(314, [(GN, 3)], [(4, 337), (None, 286)], "Grand Nexus +3"))],
    316: [_hdr(316, "FP: all-equipment confiscation incl. satchel here is terminal (escape fails, quest ends in-sect, game_over kept); bribe amount never stated in source -- no spend coded, no return sect exists")],
    317: [("str", T_ITEM,
          "// P2: Kai-alchemy gate coded below (Levitation use leg ->75; Do-not-possess ->142 kept open)\n"),
          _gate(75, KAICH)],
    332: [("str", T_ITEM,
          _fp("bridge-dest narrative (Lightning Hand severs trailing rope); Kai-alchemy gate coded at sect196 Use leg; single ->205 kept"))],
    333: [("str", T_ITEM,
          "// P2: Siyen Crown hand-over erase coded below (erase-this-Special-Item sentence; arrival via gated sect280 Crown leg; portrait-as-Backpack wording conflict noted, coded Special per erase sentence)\n"
          + _erase_special("b22_has_siyen_crown", "Siyen Crown"))],
    337: [("str", T_HAND
          + "+ [If your total score is now 3 or lower.] **If your total score is now 3 or lower.** -> sect309\n"
          + "+ [If it is 4–7.] **If it is 4–7.** -> sect88\n"
          + "+ [If it is 8 or higher.] **If it is 8 or higher.** -> sect10\n",
          _rnt_code(337, [(PATHMAN, 1), (GH, 2), (ASSIM, 3)],
                    [(3, 309), (7, 88), (None, 10)], "Pathsmanship+1 GH+2 Assim+3 stackable"))],
    339: [("str", T_GOLD,
          _fp("Melchar gives the smiling man HER Gold Crown (not player funds -- no player txn); harbour narrative only; legs kept"))],
    341: [_hdr(341, "ferry possession gate coded below (afford leg gold>=2 ->188; spend booked at sect188; Do-not-have ->287 kept open; draft -3 END survivor print below)") ,
          _gate(188, "gold >= 2")],
    345: [("str", T_ITEM,
          "// P2: gaol-wagon confiscation coded below (asterisk-held model as sect52; Special Items kept)\n"
          + _gaol_confiscate())],
}


# Survivor prints for draft-coded fixed END losses (amounts unchanged;
# print block mirrors the _loss shape, B21 P2 pattern).
SURVIVOR_LOSS = {10: 2, 25: 3, 28: 6, 41: 4, 46: 3, 48: 3, 52: 3, 79: 3,
                 82: 3, 88: 4, 90: 8, 115: 3, 132: 3, 135: 1, 147: 6,
                 148: 3, 182: 3, 210: 2, 226: 2, 231: 2, 241: 3, 256: 2,
                 266: 3, 285: 3, 297: 5, 298: 1, 309: 8, 323: 1, 341: 3, 348: 4}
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
    """Split long sects into pages (cut block per sid, B21 P2 pattern)."""
    targets = {1: (2, 4), 119: (2, 4), 49: (2, 4), 8: (2, 4)}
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
PATCHES.setdefault(7, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(308, []).append(("str", "// TODO(mech-item)\n", "// P2: source list printed by shared draft Dec 11 (mech-item marker from list items; no new txn)\n"))

def main():
    errors = []
    patches = {k: v for k, v in PATCHES.items() if v}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 22 first (then enrich_p1)")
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
    for _sid, _need in ((1, "b22_has_moonstone = 1"),
                        (109, "b22_has_leonghi_scroll = 1"),
                        (84, "b22_has_silver_clasp = 1"),
                        (84, "add_gold(10)"),
                        (141, "b22_has_emerald_medallion = 1"),
                        (167, "b22_has_seota_dust = 1"),
                        (167, "b22_has_eye_lhaz = 1"),
                        (275, "b22_has_leonghi_scroll = 0"),
                        (333, "b22_has_siyen_crown = 0"),
                        (280, "b22_has_siyen_crown == 1"),
                        (308, "b22_has_crystal_prism = 1"),
                        (308, "b22_all_confiscated = 0"),
                        (20, "b22_all_confiscated = 1"),
                        (52, "b22_gear_confiscated = 1"),
                        (45, "b22_gear_confiscated = 0"),
                        (45, "b22_has_iron_key = 1"),
                        (81, "b22_gear_confiscated = 0"),
                        (302, "b22_gear_confiscated = 0"),
                        (221, "b22_weapons_confiscated = 1"),
                        (279, "b22_weapons_confiscated = 0"),
                        (33, "b22_weapons_confiscated = 0"),
                        (223, "done223"),
                        (223, "gold = 0"),
                        (106, "b22_has_bow = 0"),
                        (57, "shop57"),
                        (57, "b22_has_steel_flask"),
                        (61, "shop61"),
                        (61, "b22_has_alether = 1"),
                        (156, "shop156"),
                        (156, "b22_has_eye_lhaz = 0"),
                        (164, "sell164"),
                        (278, "sell278"),
                        (152, "arm152"),
                        (21, "b22_pay_gold(10)"),
                        (21, "b22_has_nhang_doll = 1"),
                        (99, "b22_pay_gold(7)"),
                        (126, "gold >= 10"),
                        (126, "gold >= 7"),
                        (8, "roll8"),
                        (8, "add_gold(4)"),
                        (12, "roll == 9"),
                        (311, "roll == 9"),
                        (248, "roll248"),
                        (40, "roll40"),
                        (55, "b22_has_rope == 1"),
                        (63, "roll63"),
                        (91, "roll91"),
                        (129, "roll129"),
                        (130, "roll130"),
                        (142, "roll142"),
                        (189, "roll189"),
                        (227, "lw_end >= 15"),
                        (229, "roll229"),
                        (237, "roll237"),
                        (274, "b22_gwm_bow()"),
                        (294, "roll294"),
                        (305, "roll305"),
                        (312, "roll312"),
                        (314, "roll314"),
                        (337, "roll337"),
                        (4, "b22_require_meal()"),
                        (38, "b22_require_meal()"),
                        (93, "b22_require_meal()"),
                        (101, "b22_require_meal()"),
                        (102, "b22_require_meal()"),
                        (171, "b22_require_meal()"),
                        (205, "b22_require_meal()"),
                        (244, "b22_require_meal()"),
                        (13, "pre13m"),
                        (15, "lw_end_max"),
                        (119, "lw_end + 6"),
                        (267, "lw_end + 3"),
                        (153, "add_meals_partial(3)"),
                        (220, "add_meals_partial(3)"),
                        (138, "gold >= 2"),
                        (124, "b22_pay_gold(2)"),
                        (188, "b22_pay_gold(2)"),
                        (66, "gold >= 2"),
                        (211, "gold >= 2"),
                        (71, "b22_pay_gold(5)"),
                        (259, "b22_pay_gold(6)"),
                        (300, "gold >= 6"),
                        (264, "b22_pay_gold(1)"),
                        (201, "b22_pay_gold(2)"),
                        (104, "b22_liera = 2"),
                        (271, "b22_has_scava = 1"),
                        (247, "b22_arrows - 2"),
                        (23, "gold >= 2"), (30, "gold >= 1"), (232, "gold >= 1"),
                        (208, "lw_end = lw_end - 4"), (223, "pre223gold"),
                        (1, "split long"), (119, "split long"),
                        (49, "split long"), (8, "split long")):
        if _need not in _tables.get(_sid, ""):
            errors.append(f"sect{_sid} P2 gate missing ({_need})")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p2: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (B21 pattern): in-pipeline p2 sees the P5-owned
    # TODOs; a final-chunk standalone rerun sees fewer/0.
    _deferred = {"immunity": 7, "temp-mods": 6}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"P2 TODO remaining {dict(sorted(counts.items()))} (want only deferred immunity7/temp-mods6, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
