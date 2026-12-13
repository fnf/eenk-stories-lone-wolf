#!/usr/bin/env python3
"""P2 gates+bulk enrichment for Book 18 draft (idempotent, stdlib only).

Re-derived for B18 from B18 source maintext (Dec 10; see decisions.log
p2-*). B17 P2 method mirrored (TODO->comment/code at the TODO anchor,
visibility gates with open fallback kept, deterministic own-choice losses,
basic meal shape); every sect number/amount below is B18-censused, never
copied from B17. Clears all 129 TODO instances after P1
(mech-item75/mech-gold21/mech-meal13/nav-mech2/evade-deferred1 sect81/
1-link-other17) to 0, plus header-anchored extras with no draft TODO:
debt sects13/19/51/59/210/225/346, price gate sect75, discovered coded
losses sect95 (-4 under its gold TODO) / sect164 (-3) / sect254 (-1).
Meals (21 meal-word sects + sect75 artefact): 13 forced GH-exempt sects coded via
b18_require_meal; 19/59/210 are restore-after-meal (no Meal eaten);
109/202/270 are meal gains (add_meals_partial); 42/75/154 mention-only.
Gold (28 signal sects): pays/loot/gates/confiscations coded; sect175 +
broad gold-word sects FP; sect154 self-chosen donation FP (no fixed sum
in source). Lune (14 sects): NO wallet -- 4:1 GC conversions at
transactional sects (add_gold clamp 50; sect109 260 Lune = 65 GC-eq
overflow prints actual taken); 11/126/152/154 mention-only FP.
Sect339 shop coded as a loop menu at source GC prices (buy>sell);
Helmet/Breastplate END bonuses are footnoted speculative -> NO-HOOK.
Grand Thane gates coded only in TODO sects (108/233/300) via the new
b18_is_grand_thane() helper; non-TODO legs deferred to P5 (censused in
decisions; landed at P5 [R3 hygiene]). No new combat/RNT knots (P1 locks 34/34/33 held).
Bow-strict firing/spends are P4; meal/restore print upgrades are P3;
formal discipline-gate audit is P5. Readability splits: sects121/238/
271 (1 cut each) + sect270 (2 cuts; P2 take prints count on the last
page), all // P2: split long.
Requires book18/rules.ink P2(B18) additions (Grand Thane helper + new
b18_has_* toggles wired into pack_used/lose-one/reset/special-count).
Bare **bold**; fix_bold_cond guards later.

R1 (Dec 10 review round): sect42 short-pay print (paid<3 loud, no route
change); shop339 Sell prints actual gold received (pouch-cap honest);
sect89/202 forced-record weapon/Bow via b18_forced_weapon/bow (swap if
hands full, no Leave leg); _tl_pack/_tl_special Leave prints honest when
the item is already carried; survivor Lost prints for draft-coded fixed
END losses (SURVIVOR_LOSS below + sect345 branches; heat sects 34/46/76/
213/242 second loss printed in enrich_p5 HEAT_NEW); label honesty sweep
(R1_RENAMES below, complements named). Meals census corrected: 21
meal-word sects + sect75 "moth-eaten" eat-token artefact (no meal).

R2 (Dec 10 review round): sect113 both-held snapshot (had_oede113/
had_matho113) + sect317 short317 snapshot-before-pay fixes; confiscation
per-category prints sects236/290/335; gold-take full/partial partitions +
sect234 paid==5/<5; shop339 Buy Bow bow_held gate; label honesty round 2
(R2_RENAMES below).

R3 (Dec 10 review round): sect97 pay-2 switched to _pay_print_short
(paid==2 / paid==0 / 0<paid<2 partitions; sect42 paid==0 wording fixed
in the shared helper); sect202 Backpack record guarded has_backpack==0
like Rope/Quiver; label honesty round 3 (R3_RENAMES below; sect256 +
sect300 reviewed-kept per R2 rulings, see decisions.log r3-*).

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
BOOK18 = HERE.parent
FULL = BOOK18 / "build" / "full"
CHUNKS = book_paths(BOOK18).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"

GH_SL = "b18_has_gm(GrandHuntmastery) == 1 and b18_is_sun_lord() == 1"
GN_GT = "b18_has_gm(GrandNexus) == 1 and b18_is_grand_thane() == 1"
MAGI_GT = "b18_has_gm(MagiMagic) == 1 and b18_is_grand_thane() == 1"
ASSIM_GUARD = "b18_has_gm(Assimilance) == 1 and b18_is_guardian() == 1"
KA_ST = "b18_has_gm(KaiAlchemy) == 1 and b18_is_sun_thane() == 1"

T_ITEM = "// TODO(mech-item)\n"
T_GOLD = "// TODO(mech-gold)\n"
T_MEAL = "// TODO(mech-meal)\n"
T_LINK = "// TODO(1-link-other)\n"
T_NAV = "// TODO(nav-mech)\n"
T_EVADE = "// TODO(evade-deferred)\n"

# New B18 pack toggles added in rules.ink at P2 (name, label).
NEW_PACK = [
    ("b18_has_talisman_of_ishir", "Talisman of Ishir"),
    ("b18_has_matho_potion", "Matho's Potion"),
    ("b18_has_oede", "Oede herb"),
    ("b18_has_tinderbox", "Tinderbox"),
    ("b18_has_blanket", "Blanket"),
    ("b18_has_boar_whip", "Boar Whip"),
    ("b18_has_hammer", "Hammer"),
    ("b18_has_lantern", "Lantern"),
    ("b18_has_mirror", "Mirror"),
    ("b18_has_tobacco", "Tobacco"),
    ("b18_has_military_pass", "Military Pass"),
    ("b18_has_map_palmyrion", "Map of Palmyrion"),
    ("b18_has_flask_of_aquas", "Flask of Aquas"),
]
OLD_PACK = [
    ("b18_has_rope", "Rope"), ("b18_has_sabito", "Sabito"),
    ("b18_has_stone_bowl", "Stone Bowl"), ("b18_has_crystal_tiara", "Crystal Tiara"),
    ("b18_has_coil_rope", "Coil of Oiled Rope"), ("b18_has_small_sack", "Small Sack"),
    ("b18_has_spyglass", "Spyglass"), ("b18_has_iron_key", "Iron Key"),
]

# Deterministic Special-loss pool (sects317/331): toggle order documented
# in decisions p2-losses; toolkit special LIST excluded.
SPECIAL_POOL = [
    ("b18_has_sun_crystal", "Sun-crystal", ""),
    ("b18_has_silver_seal", "Silver Seal", ""),
    ("b18_has_platinum_amulet", "Platinum Amulet", ""),
    ("b18_has_helmet", "Helmet", ""),
    ("b18_has_breastplate", "Breastplate", ""),
    ("b18_has_onyx_key", "Onyx Key", ""),
    ("b18_has_green_gem", "Green Gem", ""),
    ("b18_has_power_spike", "Power Spike", ""),
    ("b18_has_korlinium", "Korlinium Scabbard", ""),
    ("b18_has_jewelled_mace", "Jewelled Mace", ""),
    ("b18_has_silver_bracers", "Silver Bracers", ""),
    ("b18_has_kagonite", "Kagonite Chainmail", ""),
    ("b18_has_vashna", "Dagger of Vashna", ""),
    ("b18_has_helshezag", "Helshezag", ""),
    ("b18_has_quiver", "Quiver", "    ~ b18_arrows = 0\n"),
]


def _meal_code(sid):
    t = "ate%d" % sid
    return ("~ temp %s = b18_require_meal()\n" % t
            + "{ %s == 2:\n" % t
            + "    {\"\"}**Hunted a meal (Grand Huntmastery).**\n"
            + "}\n"
            + "{ %s == 1:\n" % t
            + "    {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ %s == 0:\n" % t
            + "    {\"\"}**Starved. Lost {b18_last_starve} END. (END: {lw_end})**\n"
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


# R5/tunnel-sweep (book18): exit branches in _tl_listpack/_gold_take/
# _meal_partial_take/_quiver_take/_laumspur_take formerly ended
# ->-> (bare tunnel return) in sect knots entered by normal divert --
# inkcpp_cl pops an empty frame stack and crashes (B21 R2/B29 R5 class).
# Exit branches now fall through their "-" gather to the continuation
# below (next take/leave gather or sect divert). No affected sect is
# tunnel-called and no stitch sits below these gathers, so plain
# fallthrough is safe. p6 locks chunk ->-> count == 0. Legit
# rules.ink tunnels untouched.
def _tl_listpack(sid, token, label):
    return ("+ { has_backpack == 1 and pack_used() < pack_cap and pack ? " + token + " == 0 } [Take " + label + ".] **Take " + label + ".** ->\n"
            + "    ~ temp gs%d = add_pack(%s)\n" % (sid, token)
            + "    { gs%d == 1:\n" % sid
            + "        **Took " + label + " (Backpack). Pack: {pack_used()}.**\n"
            + "    }\n"
            + "    { gs%d == 0:\n" % sid
            + "        **No room for " + label + ". Pack full or no Backpack.**\n"
            + "    }\n"
            + "+ [Leave the " + label + ".] **Leave the " + label + ".** ->\n"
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
    return "-> b18_lose_n_pack_items(%d) ->\n" % n


def _forced_special(var, label):
    return ("{ " + var + " == 0:\n"
            + "    ~ " + var + " = 1\n"
            + "    {\"\"}**Recorded " + label + " (Special).**\n"
            + "}\n")


def _forced_pack(var, label):
    return ("{ " + var + " == 0:\n"
            + "    ~ " + var + " = 1\n"
            + "    {\"\"}**Recorded " + label + " (Backpack).**\n"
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


def _pay_print(sid, n):
    return ("~ temp paid%d = b18_pay_gold(%d)\n" % (sid, n)
            + "{\"\"}**Paid {paid%d} Gold Crowns. Gold: {gold}.**\n" % sid)


def _pay_print_short(sid, n, suffix):
    # R1 sect42: source states no insufficient-funds fallback (meal+room
    # are given regardless), so the route is unchanged but the print must
    # not claim a full payment when the pouch held less (B16 sect62 form).
    # R3: paid==0 sub-partition (sects42/97 reachable at gold 0) + empty
    # suffix spacing (sect97 fee carries no suffix clause).
    sfx = (suffix + " ") if suffix else ""
    return ("~ temp paid%d = b18_pay_gold(%d)\n" % (sid, n)
            + "{ paid%d == %d:\n" % (sid, n)
            + "    {\"\"}**Paid %d Gold Crowns. %sGold: {gold}.**\n" % (n, sfx)
            + "}\n"
            + "{ paid%d == 0:\n" % sid
            + "    {\"\"}**Paid no Gold Crowns carried (short of the %d asked). %sGold: {gold}.**\n" % (n, sfx)
            + "}\n"
            + "{ paid%d < %d:\n" % (sid, n)
            + "    {\"\"}**Paid all {paid%d} Gold Crowns carried (short of the %d asked). %sGold: {gold}.**\n" % (sid, n, sfx)
            + "}\n")


def _gold_take(sid, n):
    return ("+ [Take %d Gold Crowns.] **Take %d Gold Crowns.** ->\n" % (n, n)
            + "    ~ temp gb%d = gold\n" % sid
            + "    ~ add_gold(%d)\n" % n
            + "    { gold - gb%d == %d:\n" % (sid, n)
            + "        {\"\"}**Took {gold - gb%d} Gold Crowns. Gold: {gold}.**\n" % sid
            + "    }\n"
            + "    { gold - gb%d == 0:\n" % sid
            + "        {\"\"}**Pouch full. No Gold Crowns taken. Gold: {gold}.**\n"
            + "    }\n"
            + "    { gold - gb%d > 0 and gold - gb%d < %d:\n" % (sid, sid, n)
            + "        {\"\"}**Pouch full (cap 50). {gold - gb%d} of %d Gold Crowns taken.**\n" % (sid, n)
            + "    }\n"
            + "+ [Leave the %d Gold Crowns.] **Leave the %d Gold Crowns.** ->\n" % (n, n)
            + "-\n")


def _gold_add_forced(sid, n):
    return ("~ temp gb%d = gold\n" % sid
            + "~ add_gold(%d)\n" % n
            + "{ gold - gb%d == %d:\n" % (sid, n)
            + "    {\"\"}**Took {gold - gb%d} Gold Crowns. Gold: {gold}.**\n" % sid
            + "}\n"
            + "{ gold - gb%d == 0:\n" % sid
            + "    {\"\"}**Pouch full. No Gold Crowns taken. Gold: {gold}.**\n"
            + "}\n"
            + "{ gold - gb%d > 0 and gold - gb%d < %d:\n" % (sid, sid, n)
            + "    {\"\"}**Pouch full (cap 50). {gold - gb%d} of %d Gold Crowns taken.**\n" % (sid, n)
            + "}\n")


def _meal_partial_take(sid, n):
    return ("+ { has_backpack == 1 and pack_used() < pack_cap } [Take up to %d Meals.] **Take up to %d Meals.** ->\n" % (n, n)
            + "    ~ temp got%d = add_meals_partial(%d)\n" % (sid, n)
            + "    { got%d > 0:\n" % sid
            + "        **Took {got%d} Meals. Meals: {meals}.**\n" % sid
            + "    }\n"
            + "    { got%d == 0:\n" % sid
            + "        **No room for Meals. Pack full or no Backpack.**\n"
            + "    }\n"
            + "+ [Leave the Meals.] **Leave the Meals.** ->\n"
            + "-\n")


def _meal_forced(sid, n):
    return ("~ temp got%d = add_meals_partial(%d)\n" % (sid, n)
            + "{ got%d > 0:\n" % sid
            + "    {\"\"}**Took {got%d} Meals. Meals: {meals}.**\n" % sid
            + "}\n"
            + "{ got%d == 0:\n" % sid
            + "    {\"\"}**No room for Meals. Pack full or no Backpack.**\n"
            + "}\n")


def _arrows_add_lines(sid, n, indent):
    return (indent + "~ temp qa%d = 6 - b18_arrows\n" % sid
            + indent + "{ qa%d < 0:\n" % sid
            + indent + "    ~ qa%d = 0\n" % sid
            + indent + "}\n"
            + indent + "{ qa%d > %d:\n" % (sid, n)
            + indent + "    ~ qa%d = %d\n" % (sid, n)
            + indent + "}\n"
            + indent + "~ b18_arrows = b18_arrows + qa%d\n" % sid)


def _quiver_take(sid, n):
    return ("+ [Take Quiver and %d Arrows.] **Take Quiver and %d Arrows.** ->\n" % (n, n)
            + "    { b18_has_quiver == 0:\n"
            + "        ~ b18_has_quiver = 1\n"
            + "        **Took Quiver (Special).**\n"
            + "    }\n"
            + _arrows_add_lines(sid, n, "    ")
            + "    { qa%d > 0:\n" % sid
            + "        **Took {qa%d} Arrows. Arrows: {b18_arrows}.**\n" % sid
            + "    }\n"
            + "    { qa%d == 0:\n" % sid
            + "        **Arrows full (cap 6). Arrows: {b18_arrows}.**\n"
            + "    }\n"
            + "+ [Leave the Quiver and Arrows.] **Leave the Quiver and Arrows.** ->\n"
            + "-\n")


def _quiver_forced(sid, n):
    return ("{ b18_has_quiver == 0:\n"
            + "    ~ b18_has_quiver = 1\n"
            + "    {\"\"}**Recorded Quiver (Special).**\n"
            + "}\n"
            + _arrows_add_lines(sid, n, "")
            + "{ qa%d > 0:\n" % sid
            + "    {\"\"}**Took {qa%d} Arrows. Arrows: {b18_arrows}.**\n" % sid
            + "}\n"
            + "{ qa%d == 0:\n" % sid
            + "    {\"\"}**Arrows full (cap 6). Arrows: {b18_arrows}.**\n"
            + "}\n")


def _offer(w):
    return "-> b18_offer_weapon(%s) ->\n" % w


def _bow_offer():
    return "-> b18_offer_bow ->\n"


def _laumspur_take(sid, n):
    return ("+ [Take %d Potions of Laumspur.] **Take %d Potions of Laumspur.** ->\n" % (n, n)
            + "    ~ temp gl%d = add_laumspur(%d)\n" % (sid, n)
            + "    { gl%d > 0:\n" % sid
            + "        **Took {gl%d} Laumspur. Laumspur: {laumspur}.**\n" % sid
            + "    }\n"
            + "    { gl%d == 0:\n" % sid
            + "        **No room for Laumspur.**\n"
            + "    }\n"
            + "+ [Leave the Laumspur.] **Leave the Laumspur.** ->\n"
            + "-\n")


def _lose_one_special(sid, exclude_sun, extra_cond=""):
    t = "sl%d" % sid
    out = "~ temp %s = 0\n" % t
    for var, label, extra in SPECIAL_POOL:
        if exclude_sun and var == "b18_has_sun_crystal":
            continue
        cond = (extra_cond + " and " if extra_cond else "") + "%s == 0 and %s == 1" % (t, var)
        out += ("{ " + cond + ":\n"
                + "    ~ " + var + " = 0\n" + extra
                + "    ~ " + t + " = 1\n"
                + "    {\"\"}**Lost " + label + " (Special).**\n"
                + "}\n")
    cond = (extra_cond + " and " if extra_cond else "") + t + " == 0"
    out += ("{ " + cond + ":\n"
            + "    {\"\"}**No Special Items to lose.**\n"
            + "}\n")
    return out


def _confiscate(sid):
    out = ("~ temp nw%d = LIST_COUNT(weapons) + b18_has_bow\n" % sid
           + "~ temp pk%d = pack_used()\n" % sid
           + "~ temp pd%d = b18_pay_gold(gold)\n" % sid
           + "~ weapons = ()\n"
           + "~ b18_has_bow = 0\n"
           + "~ pack = ()\n"
           + "~ meals = 0\n"
           + "~ laumspur = 0\n"
           + "~ has_backpack = 0\n")
    for var, _lab in OLD_PACK + NEW_PACK:
        out += "~ %s = 0\n" % var
    out += ("{ pd%d > 0:\n" % sid
            + "    {\"\"}**Confiscated {pd%d} Gold Crowns (all carried). Gold: {gold}.**\n" % sid
            + "}\n"
            + "{ pd%d == 0:\n" % sid
            + "    {\"\"}**No Gold Crowns to confiscate. Gold: {gold}.**\n"
            + "}\n"
            + "{ nw%d > 0:\n" % sid
            + "    {\"\"}**Confiscated Weapons (Special Items kept).**\n"
            + "}\n"
            + "{ pk%d > 0:\n" % sid
            + "    {\"\"}**Confiscated Backpack (Special Items kept).**\n"
            + "}\n"
            + "{ nw%d == 0 and pk%d == 0 and pd%d == 0:\n" % (sid, sid, sid)
            + "    {\"\"}**Nothing to confiscate (Special Items kept).**\n"
            + "}\n")
    return out


def _shop339():
    # (token, buy, sell) sign prices: we sell = buy price, we buy = sell-back.
    weapons = [("Sword", 4, 2), ("Spear", 6, 3), ("Axe", 2, 1),
               ("Dagger", 2, 1), ("Broadsword", 6, 3), ("Mace", 2, 1)]
    out = "- (shop339)\n"
    for i, (tok, buy, sell) in enumerate(weapons):
        out += ("+ { gold >= %d and weapons ? %s == 0 and b18_weapons_total() < 2 } [Buy %s (%d Gold Crowns).] **Buy %s (%d Gold Crowns).** ->\n" % (buy, tok, tok, buy, tok, buy)
                + "    ~ temp paid339w%d = b18_pay_gold(%d)\n" % (i, buy)
                + "    ~ add_weapon(%s)\n" % tok
                + "    **Paid {paid339w%d} Gold Crowns. Bought %s. Weapons: {weapons}. Gold: {gold}.**\n" % (i, tok)
                + "    -> shop339\n"
                + "+ { weapons ? %s } [Sell %s (%d Gold Crowns).] **Sell %s (%d Gold Crowns).** ->\n" % (tok, tok, sell, tok, sell)
                + "    ~ weapons -= %s\n" % tok
                + "    ~ temp sg339w%d = gold\n" % i
                + "    ~ add_gold(%d)\n" % sell
                + "    **Sold %s. Received {gold - sg339w%d} of %d Gold Crowns. Weapons: {weapons}. Gold: {gold}.**\n" % (tok, i, sell)
                + "    -> shop339\n")
    out += ("+ { gold >= 6 and b18_bow_held() == 0 and b18_weapons_total() < 2 } [Buy Bow (6 Gold Crowns).] **Buy Bow (6 Gold Crowns).** ->\n"
            "    ~ temp paid339bow = b18_pay_gold(6)\n"
            "    ~ b18_has_bow = 1\n"
            "    **Paid {paid339bow} Gold Crowns. Bought Bow. Gold: {gold}.**\n"
            "    -> shop339\n"
            "+ { b18_has_bow == 1 } [Sell Bow (3 Gold Crowns).] **Sell Bow (3 Gold Crowns).** ->\n"
            "    ~ b18_has_bow = 0\n"
            "    ~ temp sg339bow = gold\n"
            "    ~ add_gold(3)\n"
            "    **Sold Bow. Received {gold - sg339bow} of 3 Gold Crowns. Gold: {gold}.**\n"
            "    -> shop339\n"
            "+ { gold >= 1 and b18_arrows < 6 } [Buy 1 Arrow (1 Gold Crown).] **Buy 1 Arrow (1 Gold Crown).** ->\n"
            "    ~ temp paid339arr = b18_pay_gold(1)\n"
            "    ~ b18_arrows = b18_arrows + 1\n"
            "    **Paid {paid339arr} Gold Crowns. Bought 1 Arrow. Arrows: {b18_arrows}. Gold: {gold}.**\n"
            "    -> shop339\n"
            "+ { b18_arrows >= 2 } [Sell 2 Arrows (1 Gold Crown).] **Sell 2 Arrows (1 Gold Crown).** ->\n"
            "    ~ b18_arrows = b18_arrows - 2\n"
            "    ~ temp sg339arr = gold\n"
            "    ~ add_gold(1)\n"
            "    **Sold 2 Arrows. Received {gold - sg339arr} of 1 Gold Crown (sign: 1/2 GC each). Arrows: {b18_arrows}. Gold: {gold}.**\n"
            "    -> shop339\n")
    for var, label in (("b18_has_helmet", "Helmet"), ("b18_has_breastplate", "Breastplate")):
        short = label.lower()
        out += ("+ { gold >= 6 and %s == 0 } [Buy %s (6 Gold Crowns).] **Buy %s (6 Gold Crowns).** ->\n" % (var, label, label)
                + "    ~ temp paid339%s = b18_pay_gold(6)\n" % short
                + "    ~ %s = 1\n" % var
                + "    **Paid {paid339%s} Gold Crowns. Bought %s. Gold: {gold}.**\n" % (short, label)
                + "    -> shop339\n"
                + "+ { %s == 1 } [Sell %s (3 Gold Crowns).] **Sell %s (3 Gold Crowns).** ->\n" % (var, label, label)
                + "    ~ %s = 0\n" % var
                + "    ~ temp sg339%s = gold\n" % short
                + "    ~ add_gold(3)\n"
                + "    **Sold %s. Received {gold - sg339%s} of 3 Gold Crowns. Gold: {gold}.**\n" % (label, short)
                + "    -> shop339\n")
    out += "+ [Leave the shop.] **Leave the shop.** -> sect36\n"
    return out


def _saddle_takes(sid):
    """Identical 8-item saddle list (sects14/85/110/174/260), source order."""
    return (_offer("Sword")
            + _tl_pack("b18_has_rope", "Rope")
            + _tl_pack("b18_has_tinderbox", "Tinderbox")
            + _tl_pack("b18_has_blanket", "Blanket")
            + _bow_offer()
            + _quiver_take(sid, 5)
            + _gold_take(sid, 3)
            + _tl_pack("b18_has_spyglass", "Spyglass"))


def _fp(text):
    return "// P2: FP no txn (%s)\n" % text


def _saddle_patch(sid, extra=""):
    return [("str", T_MEAL + T_GOLD + T_ITEM + T_LINK,  # Dec 11: +T_GOLD (shared-draft list para)
             "// P2: saddle list takes coded below as sequential choices (Sword offer/Rope/Tinderbox/Blanket/Bow offer/Quiver+5 Arrows/12 Lune=3 GC/Spyglass; keep-any, B17 list pattern); meal structure GrandHuntmastery-exempt basic coded below (b18_require_meal; P3 upgrades variants)" + extra + "\n"
             + _saddle_takes(sid) + _meal_code(sid))]


PATCHES = {
    1: [("str", T_ITEM,
         _fp("route map handed over in narrative, no record instruction; single ->175 kept"))],
    8: [("str", T_ITEM,
         _fp("Sun-crystal shown to the council, no record/erase instruction; single ->94 kept"))],
    9: [("str", T_ITEM,
         _fp("combat coded P1 (psi-immune); Ring of Power is the foe's item, dagger scenery; win ->89 kept"))],
    10: [("str", T_ITEM,
         _fp("RNT coded P1 (GH+3/GN+2/GP+1, END<=11-1); Sun-crystal lying there is destination flavour"))],
    13: [_hdr(13, "-1 END loss coded below (prose-only in draft; single ->255 kept)"),
         ("str", "~ end_section_healing(0)\n",
          "~ end_section_healing(0)\n"
          + "// P2: -1 END coded basic (death-guarded)\n" + _loss(1))],
    14: _saddle_patch(14, "; -1 END graze already coded in draft"),
    19: [_hdr(19, "+3 END restore coded below (evening meal; single pair of RNT legs 81/229 kept; meal is rest, no Meal eaten)"),
         ("str", "~ end_section_healing(0)\n",
          "~ end_section_healing(0)\n"
          + "// P2: +3 END restore coded basic (P3 actual-delta upgrade)\n" + _restore(3))],
    20: [("str", T_ITEM,
          _fp("library/Gwynian scenery; single ->268 kept"))],
    23: [("str", T_NAV,
          "// P2: Oede herb or Matho's Potion possession gate 113 coded below (128 open, declinable)\n"),
         _gate(113, "b18_has_oede == 1 or b18_has_matho_potion == 1")],
    28: [("str", T_GOLD + T_ITEM,
          "// P2: forced donation coded below (pay 5 GC if held, else erase 1 Backpack Item deterministic (own-choice inexpressible, B17 precedent); single ->319 kept)\n"
          + "{gold >= 5:\n"
          + "    ~ temp paid28 = b18_pay_gold(5)\n"
          + "    {\"\"}**Paid {paid28} Gold Crowns. Gold: {gold}.**\n"
          + "- else:\n"
          + "    {\"\"}**Fewer than 5 Gold Crowns: erase 1 Backpack Item instead.**\n"
          + "    ~ temp got28 = b18_lose_one_pack_item()\n"
          + "    { got28 == 1:\n"
          + "        {\"\"}**Erased {b18_lost_item} (Backpack) instead of Gold Crowns.**\n"
          + "    }\n"
          + "    { got28 == 0:\n"
          + "        {\"\"}**No Backpack items to erase. Gold: {gold}.**\n"
          + "    }\n"
          + "}\n")],
    30: [("str", T_ITEM,
          "// P2: FP no txn (ENDURANCE-band choice legs 232/177 kept open ungated at P2; formal gate audit is P5)\n")],
    31: [("str", T_GOLD,
          _fp("golden towers/marble-and-gold architecture and guards' spyglasses are flavour; single ->60 kept"))],
    40: [("str", T_ITEM,
          "// P2: GrandPathsmanship+Telegnosis gate 291 coded below (127 open, declinable)\n"),
         _gate(291, "b18_has_gm(GrandPathsmanship) == 1 and b18_has_gm(Telegnosis) == 1")],
    42: [("str", T_GOLD + T_ITEM,
          "// P2: bought meal+room pay 3 GC coded below (unconditional source wording; bought meal is not a require_meal eat/starve structure); choices 231/56 kept open; R1 short-pay print if pouch holds <3 (no source fallback leg, route unchanged)\n"
          + _pay_print_short(42, 3, "Meal and room."))],
    43: [("str", T_MEAL + T_LINK,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b18_require_meal; P3 upgrades variants; single ->313 kept)\n"
          + _meal_code(43))],
    49: [("str", T_ITEM,
          _fp("Sun-crystal in pocket touched, dialogue only, no record/erase instruction; single ->40 kept"))],
    51: [_hdr(51, "restore-all-lost END coded below (prose-only in draft; single ->180 kept)"),
         ("str", "~ end_section_healing(0)\n",
          "~ end_section_healing(0)\n"
          + "// P2: restore all lost END coded basic full (P3 actual-delta upgrade)\n" + _restore_full())],
    54: [("str", T_ITEM,
          _fp("Sun-crystal hurled into the Shadow Gate with no erase/record instruction in sect; toggle retained (terminal ->350); Slow Fall narrative"))],
    59: [_hdr(59, "+3 END restore coded below (trout supper; choices 152/330 kept open; no Meal eaten)"),
         ("str", "~ end_section_healing(0)\n",
          "~ end_section_healing(0)\n"
          + "// P2: +3 END restore coded basic (P3 actual-delta upgrade)\n" + _restore(3))],
    60: [("str", T_ITEM,
          _fp("Rope ladder/hawsers are the crew's scenery; single ->44 kept"))],
    64: [("str", T_ITEM,
          "// P2: Sun-crystal erased coded below (explicit erase instruction, guarded); GrandNexus gate 321 + Platinum Amulet gate 208 + Talisman of Ishir gate 18 coded below (131 open, declinable)\n"
          + _erase_special("b18_has_sun_crystal", "Sun-crystal")),
         _gate(321, "b18_has_gm(GrandNexus) == 1"),
         _gate(208, "b18_has_platinum_amulet == 1"),
         _gate(18, "b18_has_talisman_of_ishir == 1")],
    75: [_hdr(75, "blacksmith price gate 234 coded below (20 Lune = 5 GC; pay coded at sect234; 259 open)"),
         _gate(234, "gold >= 5")],
    79: [("str", T_GOLD,
          _fp("vision only: remembered pouch of gold handed to a prisoner, no amount/txn; single ->326 kept"))],
    81: [("str", T_EVADE,
          "// P2: evade-deferred resolved as pre-combat branch (no in-sect combat; defend ->293 / evade ->241 kept open, downstream combats coded P1, sect241 meal coded P2)\n")],
    83: [("str", T_MEAL,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below before the shelter choices (b18_require_meal; P3 upgrades variants; choices 318/42 kept open)\n"
          + _meal_code(83))],
    85: _saddle_patch(85),
    86: [("str", T_ITEM,
          _fp("mob torches/staves/rope coils are scenery; constable healing narrative states no END amount; single ->161 kept"))],
    89: [("str", T_ITEM,
          "// P2: Lutha's Dagger take coded below as weapon offer (source: record in Weapons List; offer form is cap-safe, dagger retained for the panel); single ->150 kept\n// R1: forced-record instead (source imperative stoop-to-pick-up + the dagger is used on the panel below; b18_forced_weapon swaps if hands full, no Leave leg)\n"
          + "-> b18_forced_weapon(Dagger) ->\n")],
    90: [("str", T_ITEM,
          "// P2: FP no txn (previous-adventure history legs 348/184 kept open ungated; completed-books state deferred, B17 sect150 precedent)\n")],
    92: [("str", T_MEAL + T_GOLD + T_ITEM,
          "// P2: card-game net coded below as add balance 5 GC only (source parenthetical instructs the +5 balance, maximum permitting = pouch clamp with actual-delta print; gross +30/-25 not coded as separate txns); meal structure GrandHuntmastery-exempt basic coded below (b18_require_meal); horse/lodging words are scenery; single ->138 kept\n"
          + _gold_add_forced(92, 5) + _meal_code(92))],
    94: [("str", T_ITEM,
          "// P2: GrandHuntmastery+SunLord gate 203 coded below (151 open, declinable)\n"),
         _gate(203, GH_SL)],
    95: [("str", T_GOLD,
          "// P2: FP no gold txn (vision gold pouch, remembered image only); -4 END Psi-surge effort coded below (prose-only in draft, death-guarded); single ->326 kept\n"
          + _loss(4))],
    97: [("str", T_GOLD + T_ITEM,
          "// P2: re-boarding fee pay 2 GC coded below (forced source wording); lost travel ticket is narrative, no ticket item; single ->77 kept; R3 short-pay partition (sect42 form)\n"
          + _pay_print_short(97, 2, ""))],
    99: [("str", T_ITEM,
          _fp("Dorst's men grabbing bows/quivers and loosing arrows at Kraan is NPC armament scenery, player takes/spends nothing; single ->275 kept"))],
    100: [("str", T_ITEM,
          "// P2: Sun-crystal recorded as Special coded (forced take; discard-in-favour at full Special cap not modelled, B17 precedent; single ->323 kept)\n"
          + _forced_special("b18_has_sun_crystal", "Sun-crystal"))],
    103: [("str", T_GOLD,
          "// P2: room pay 2 GC coded below + sleep restore +3 END coded basic (breakfast declined, not a meal structure; single ->176 kept)\n"
          + _pay_print(103, 2) + _restore(3))],
    106: [("str", T_ITEM,
          "// P2: FP no txn (-4 END electrification already coded in draft and kept; Platinum Amulet neither consumed nor erased here; single ->150 kept)\n")],
    108: [("str", T_ITEM,
          "// P2: GrandNexus+GrandThane gate 247 coded below (88 open, declinable)\n"),
         _gate(247, GN_GT)],
    109: [("str", T_ITEM + T_LINK,
          "// P2: battlefield list takes coded below (keep-any; weapon offers per type once -- source multiplicities 6/4/2/5 capped by Weapons 2 -- / 260 Lune = 65 GC optional take with pouch-cap actual-delta print / food for 12 Meals partial take / Rope/Boar Whip/Hammer-tool/Lantern/Blanket/Spyglass Backpack takes / Silver Seal Special take; 4 Backpacks are container duplicates, unmodelled; single ->340 kept)\n"
          + _offer("Sword") + _offer("Axe") + _offer("Broadsword") + _offer("Spear") + _offer("Dagger")
          + _gold_take(109, 65)
          + _meal_partial_take(109, 12)
          + _tl_pack("b18_has_rope", "Rope")
          + _tl_pack("b18_has_boar_whip", "Boar Whip")
          + _tl_pack("b18_has_hammer", "Hammer")
          + _tl_pack("b18_has_lantern", "Lantern")
          + _tl_pack("b18_has_blanket", "Blanket")
          + _tl_pack("b18_has_spyglass", "Spyglass")
          + _tl_special("b18_has_silver_seal", "Silver Seal"))],
    110: _saddle_patch(110, "; -1 END psychic blast already coded in draft"),
    112: [("str", T_ITEM,
          "// P2: FP no txn (previous-adventure history legs 348/184 kept open ungated, cf. sect90)\n")],
    113: [("str", T_ITEM,
          "// P2: Oede herb or Matho's Potion consumed coded below (Oede first if both held -- R2 snapshot temps had_oede113/had_matho113 so both-held consumes Oede only; -6 END already coded in draft and kept; single ->193 kept)\n"
          + "~ temp had_oede113 = b18_has_oede\n"
          + "~ temp had_matho113 = b18_has_matho_potion\n"
          + "{ had_oede113 == 1:\n"
          + "    ~ b18_has_oede = 0\n"
          + "    {\"\"}**Erased Oede herb (Backpack).**\n"
          + "}\n"
          + "{ had_oede113 == 0 and had_matho113 == 1:\n"
          + "    ~ b18_has_matho_potion = 0\n"
          + "    {\"\"}**Erased Matho's Potion (Backpack).**\n"
          + "}\n"
          + "{ had_oede113 == 0 and had_matho113 == 0:\n"
          + "    {\"\"}**No Oede herb or Matho's Potion to erase.**\n"
          + "}\n")],
    118: [("str", T_ITEM,
          "// P2: Silver Seal optional take coded below as Special choice (source: if you wish to keep, record as Special Item; single ->11 kept)\n"
          + _tl_special("b18_has_silver_seal", "Silver Seal"))],
    134: [("str", T_ITEM,
          _fp("Sun-crystal hurled into the Shadow Gate, no record/erase instruction in sect; toggle retained (terminal ->350)"))],
    136: [("str", T_ITEM,
          _fp("Sun-crystal shown to the council, no take/erase instruction; single ->94 kept"))],
    138: [("str", T_NAV,
          "// P2: inn price gate 103 coded below (sign states 2 GC/night; pay coded at sect103, not double-charged here; 302 open)\n"),
         _gate(103, "gold >= 2")],
    139: [("str", T_ITEM,
          _fp("Sun-crystal deflected by Lavas and dropped among rocks, failed retrieve with no lose/erase instruction; toggle retained; single ->108 kept"))],
    141: [("str", T_ITEM,
          _fp("RNT coded P1 (<=4->139 else->233); hurried Sun-crystal throw states no record/erase instruction, toggle retained"))],
    143: [("str", T_ITEM,
          _fp("RNT coded P1 (Rope+2/GH+1 reads b18_has_rope); rockfall climb states no Rope erase, Rope retained"))],
    146: [("str", T_GOLD + T_ITEM,
          "// P2: found 10 GC optional take coded below (source: may record, maximum permitting = take/leave choice with pouch-cap prints; single ->83 kept)\n"
          + _gold_take(146, 10))],
    154: [("str", T_GOLD + T_ITEM + T_LINK,
          "// P2: Flask of Aquas + Talisman of Ishir forced takes coded below (source offers both as Backpack Items with no decline leg); FIXED gold FP (player donation is a self-decided number with no menu/amounts in source -- no sum invented; Nathor's 50 Lune donation is an NPC action); -3 END lack-of-rest already coded in draft and kept; single ->16 kept\n"
          + _forced_pack("b18_has_flask_of_aquas", "Flask of Aquas")
          + _forced_pack("b18_has_talisman_of_ishir", "Talisman of Ishir"))],
    161: [("str", T_MEAL + T_LINK,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b18_require_meal; P3 upgrades variants; single ->75 kept)\n"
          + _meal_code(161))],
    164: [("str", T_ITEM,
          "// P2: -3 END healing-the-boy cost coded below (prose-only in draft, death-guarded; Ring of Power is Lutha's, information only; single ->255 kept)\n"
          + _loss(3))],
    168: [("str", T_ITEM,
          _fp("arrival/Gwynian greeting, no item txn; single ->268 kept"))],
    172: [("str", T_ITEM,
          _fp("combat coded P1 (pre-combat -3 + psi-immune already in draft); Ring of Power is the foe's item, not taken; win ->89 kept"))],
    174: _saddle_patch(174),
    175: [("str", T_GOLD,
          "// P2: FP no gold txn (gold uniform insignia only, no amount); previous-adventure history leg 292/48 kept open ungated (completed-books state deferred)\n")],
    180: [("str", T_ITEM,
          _fp("Sun-crystal shown from pocket, monastery tour scenery, no take/erase instruction; single ->256 kept"))],
    188: [("str", T_GOLD + T_ITEM,
          "// P2: optional accept takes coded below (40 Lune = 10 GC take/leave with pouch-cap prints + Matho's Potion Backpack take/leave; single ->315 kept)\n"
          + _gold_take(188, 10)
          + _tl_pack("b18_has_matho_potion", "Matho's Potion"))],
    191: [("str", T_MEAL + T_LINK,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b18_require_meal; P3 upgrades variants; single ->313 kept)\n"
          + _meal_code(191))],
    194: [("str", T_ITEM,
          "// P2: FP no txn (previous-adventure history legs 348/184 kept open ungated, cf. sect90)\n")],
    199: [("str", T_GOLD + T_ITEM,
          "// P2: offered 10 GC optional accept coded below (source: if you choose to accept; glittering stone is offered to the accused man, NPC scenery; single ->31 kept)\n"
          + _gold_take(199, 10))],
    202: [("str", T_ITEM,
          "// P2: forced replacement kit coded below (source: record these items, they replace the confiscated ones -- Backpack container restored, Rope, food for 2 Meals partial, Sword forced-record, +3 GC forced with pouch prints, Bow forced-record, Quiver + 3 Arrows forced capped; choices 97/30 kept open; R1: Sword/Bow via b18_forced_weapon/bow so hands-full arrivals swap instead of a false Recorded print, no Leave leg; R3 Backpack record guarded has_backpack==0 like Rope/Quiver below)\n"
          + "{ has_backpack == 0:\n"
          + "    ~ has_backpack = 1\n"
          + "    {\"\"}**Recorded Backpack (replaces confiscated).**\n"
          + "}\n"
          + _forced_pack("b18_has_rope", "Rope")
          + _meal_forced(202, 2)
          + "-> b18_forced_weapon(Sword) ->\n"
          + _gold_add_forced(202, 3)
          + "-> b18_forced_bow ->\n"
          + _quiver_forced(202, 3))],
    210: [_hdr(210, "restore-all-lost END coded below (monks' meal, prose-only in draft; Telegnosis leg 61/198 kept open ungated at P2 -- formal gate audit is P5)"),
         ("str", "~ end_section_healing(0)\n",
          "~ end_section_healing(0)\n"
          + "// P2: restore all lost END coded basic full (P3 actual-delta upgrade)\n" + _restore_full())],
    220: [("str", T_ITEM,
          "// P2: FP no item txn (Fabri patrol/horses observation scenery); AnimalMastery gate 260 coded below (189 open, declinable)\n"),
         _gate(260, "b18_has_gm(AnimalMastery) == 1")],
    225: [_hdr(225, "-1 END loss coded below (psychic burst, prose-only in draft; single ->167 kept)"),
         ("str", "~ end_section_healing(0)\n",
          "~ end_section_healing(0)\n"
          + "// P2: -1 END coded basic (death-guarded)\n" + _loss(1))],
    229: [("str", T_MEAL + T_LINK,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b18_require_meal; P3 upgrades variants; single ->340 kept)\n"
          + _meal_code(229))],
    233: [("str", T_ITEM,
          "// P2: kept-as-coded -3 END (already in draft below this comment); GrandNexus+GrandThane gate 247 coded below (88 open, declinable)\n"),
         _gate(247, GN_GT)],
    234: [("str", T_GOLD + T_ITEM,
          "// P2: blacksmith pay 5 GC coded below (source: 5 Gold Crowns or 20 Lune -- GC wallet only, Lune converted 4:1; actual-paid print with shortfall line if pouch holds less; shoeing narrative is no item txn; single ->104 kept)\n"
          + "~ temp paid234 = b18_pay_gold(5)\n"
          + "{ paid234 == 5:\n"
          + "    {\"\"}**Paid {paid234} Gold Crowns. Gold: {gold}.**\n"
          + "}\n"
          + "{ paid234 < 5:\n"
          + "    {\"\"}**Paid all carried Gold Crowns (short of 5). Gold: {gold}.**\n"
          + "}\n")],
    236: [("str", T_ITEM,
          "// P2: confiscation coded below (Weapons/Belt Pouch/Backpack deleted; Special Items kept per source -- plain Bow erased as a Weapon, Silver Bow/Quiver/Arrows kept under the magical-item clause, LOUD flag in decisions; cape has no state; -3 END already coded in draft and kept; single ->300 kept)\n"
          + _confiscate(236))],
    238: [("str", T_GOLD,
          "// P2: FP no gold txn (rewards-of-gold flavour, no amount); choices 132/111 kept open\n")],
    241: [("str", T_MEAL + T_LINK,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b18_require_meal; P3 upgrades variants; single ->340 kept)\n"
          + _meal_code(241))],
    244: [("str", T_MEAL,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b18_require_meal; P3 upgrades variants; single ->138 kept)\n"
          + _meal_code(244))],
    246: [("str", T_ITEM,
          _fp("Kai healing of Nathor is narrative with no END/item txn to Lone Wolf; mob rope coils are scenery; single ->161 kept"))],
    254: [("str", T_GOLD,
          "// P2: FP no gold txn (vision gold pouch, remembered image only); -1 END spell cost coded below (prose-only in draft, death-guarded); single ->326 kept\n"
          + _loss(1))],
    255: [("str", T_ITEM,
          _fp("route choice legs 271/38 kept open ('take the route' words are travel, no item txn)"))],
    257: [("str", T_ITEM,
          _fp("Ring of Power is Lutha's; plunge narrative states no take/erase; single ->150 kept"))],
    258: [("str", T_ITEM,
          _fp("terminal death ending kept (-> game_over in draft); no item txn survives"))],
    259: [("str", T_ITEM,
          "// P2: barter erase coded below as deterministic lose-one Backpack item (source: third recorded item -- exact list position inexpressible with unordered toggles, B17 precedent; single ->104 kept)\n"
          + _lose_n(1))],
    260: _saddle_patch(260),
    267: [("str", T_ITEM,
          _fp("Sommerswerd wielded in narrative, no gate/take/END txn in sect; single ->17 kept"))],
    270: [("str", T_ITEM,
          "// P2: saddle-bag list takes coded below (food for 2 Meals partial take / Mace offer / Rope, Tinderbox, Mirror Backpack takes / 8 Lune = 2 GC optional take; rain-cape explicitly not recorded in source, no-hook; choices 236/50 kept open)\n"
          + _meal_partial_take(270, 2)
          + _offer("Mace")
          + _tl_pack("b18_has_rope", "Rope")
          + _tl_pack("b18_has_tinderbox", "Tinderbox")
          + _gold_take(270, 2)
          + _tl_pack("b18_has_mirror", "Mirror"))],
    276: [("str", T_ITEM,
          "// P2: KaiAlchemy+SunThane-or-higher gate 54 coded below (10 open, declinable)\n"),
         _gate(54, KA_ST)],
    277: [("str", T_ITEM + T_LINK,
          "// P2: officer's-possessions list takes coded below (keep-any: Map of Palmyrion Backpack take / Dagger offer / Scroll Backpack-list take / 12 GC optional take with pouch prints / 2 Laumspur take / Tobacco + Military Pass Backpack takes; the spare Backpack container duplicate is unmodelled -- kit Backpack already held; single ->133 kept)\n"
          + _tl_pack("b18_has_map_palmyrion", "Map of Palmyrion")
          + _offer("Dagger")
          + _tl_listpack(277, "Scroll", "Scroll")
          + _gold_take(277, 12)
          + _laumspur_take(277, 2)
          + _tl_pack("b18_has_tobacco", "Tobacco")
          + _tl_pack("b18_has_military_pass", "Military Pass"))],
    280: [("str", T_GOLD,
          "// P2: FP no gold txn (burnished-gold wings are creature description, no amount); previous-adventure history legs 147/67 kept open ungated (second leg label as drafted, apparent source erratum -- LOUD flag in decisions)\n")],
    282: [("str", T_ITEM,
          _fp("Sun-crystal-in-pocket narrative, no record/erase instruction in sect; toggle unchanged; single ->40 kept"))],
    287: [("str", T_ITEM,
          "// P2: Platinum Amulet possession gate 106 coded below (345 open, declinable; amulet has 0 in-book gains, carry-over only)\n"),
         _gate(106, "b18_has_platinum_amulet == 1")],
    290: [("str", T_ITEM,
          "// P2: confiscation coded below (same form/ruling as sect236: Weapons/Belt Pouch/Backpack deleted, Special Items kept; -3 END already coded in draft and kept; single ->300 kept)\n"
          + _confiscate(290))],
    291: [("str", T_ITEM,
          _fp("RNT coded P1 (<=4->139 else->233); Sun-crystal throw narrative states no record/erase, toggle retained"))],
    300: [("str", T_GOLD + T_ITEM,
          "// P2: FP no gold txn (gold embellishment on the tunic, no amount); MagiMagic+GrandThane gate 9 + Assimilance+GrandGuardian-or-higher gate 172 + KaiAlchemy gate 306 coded below (Sommerswerd leg 267 kept open ungated at P2 -- formal audit is P5; fallback 287 open)\n"),
         _gate(9, MAGI_GT),
         _gate(172, ASSIM_GUARD),
         _gate(306, "b18_has_gm(KaiAlchemy) == 1")],
    306: [("str", T_ITEM,
          _fp("combat coded P1 (psi-immune); Ring of Power is the foe's item, not taken; win ->89 kept"))],
    307: [("str", T_ITEM,
          _fp("route choice legs 271/38 kept open (duplicate of sect255 wording, no item txn)"))],
    308: [("str", T_ITEM,
          "// P2: FP no txn (previous-adventure history legs 348/184 kept open ungated, cf. sect90)\n")],
    312: [("str", T_LINK,
          "// P2: FP no txn (-5 END already coded in draft and kept; single ->136 kept)\n")],
    313: [("str", T_ITEM,
          "// P2: Deliverance+GrandPathsmanship gate 169 coded below (212 open, declinable)\n"),
         _gate(169, "b18_has_gm(Deliverance) == 1 and b18_has_gm(GrandPathsmanship) == 1")],
    317: [("str", T_GOLD + T_ITEM + T_LINK,
          "// P2: bribe coded below (pay 20 GC if held, loud actual -- R2 snapshot fix: short317 captured BEFORE the pay, half/header/pool legs gate on it (was gold<20 re-tested after paying, double-charging 20-39 GC holders); else settle for half the Backpack items -- ceil(pack_used/2) deterministic drain, own-choice rounding unspecified in source -- plus one Special Item deterministic first-held from the documented toggle pool (own-choice inexpressible, B17 precedent); single ->209 kept)\n"
          + "~ temp paid317 = 0\n"
          + "~ temp half317 = 0\n"
          + "~ temp short317 = 0\n"
          + "{gold < 20:\n"
          + "    ~ short317 = 1\n"
          + "}\n"
          + "{short317 == 0:\n"
          + "    ~ paid317 = b18_pay_gold(20)\n"
          + "}\n"
          + "{short317 == 1:\n"
          + "    ~ half317 = (pack_used() + 1) / 2\n"
          + "    {\"\"}**Fewer than 20 Gold Crowns: settle with half your Backpack items plus one Special Item.**\n"
          + "}\n"
          + "{paid317 > 0:\n"
          + "    {\"\"}**Paid {paid317} Gold Crowns. Gold: {gold}.**\n"
          + "}\n"
          + "-> b18_lose_n_pack_items(half317) ->\n"
          + _lose_one_special(317, exclude_sun=False, extra_cond="short317 == 1"))],
    318: [("str", T_ITEM,
          "// P2: FP no txn (-1 END already coded in draft and kept; cabbage words are flavour; single ->42 kept)\n")],
    323: [("str", T_GOLD,
          "// P2: toll leg coded below as gold>=4-gated choice with pay 4 GC inside the ->74 branch (cannot-pay/not-wish leg 331 kept open, no pay there)\n"),
         ("str", "+ [Pay the gateman his toll of 4 Gold Crowns.] **Pay the gateman his toll of 4 Gold Crowns.** -> sect74\n",
          "+ { gold >= 4 } [Pay the gateman his toll of 4 Gold Crowns.] **Pay the gateman his toll of 4 Gold Crowns.** ->\n"
          "    ~ temp paid323 = b18_pay_gold(4)\n"
          "    **Paid {paid323} Gold Crowns. Gold: {gold}.**\n"
          "    -> sect74\n")],
    331: [("str", T_ITEM + T_LINK,
          "// P2: barter Special loss coded below as deterministic first-held toggle erase (source: one Special Item of your choosing, excluding the Sun-crystal -- choice inexpressible, B17 deterministic precedent; single ->74 kept)\n"
          + _lose_one_special(331, exclude_sun=True))],
    335: [("str", T_ITEM,
          "// P2: confiscation coded below (same form/ruling as sect236: Weapons/Belt Pouch/Backpack deleted, Special Items kept; -3 END already coded in draft and kept; single ->300 kept)\n"
          + _confiscate(335))],
    339: [("str", T_GOLD + T_ITEM + T_LINK + "To leave this weapons shop.\n-> sect36\n",
          "// P2: shop coded below as a loop menu at the sign prices (we-sell/we-buy GC: Sword 4/2, Spear 6/3, Axe 2/1, Dagger 2/1, Bow 6/3, Arrows 1 each buy and 2-for-1 sell-back for the 1/2 GC sign price, Broadsword 6/3, Mace 2/1, Helmet 6/3, Breastplate 6/3; full suit of armour is by special arrangement with no price -- no choice coded; weapons cap 2 incl Bow, gold clamp 50; Helmet/Breastplate END bonuses footnoted speculative/not official rules -> NO-HOOK, items only)\n"
          + _shop339())],
    345: [_hdr(345, "conditional -10/-6 END loss coded below (only 6 if Kai-screen possessed; P6 numeric-sweep fix superseding the draft unconditional -10 kept at P2)"),
         ("str", "~ lw_end = lw_end - 10\n",
          "~ temp el345 = 10\n"
          "{ b18_has_gm(KaiScreen) == 1:\n"
          "    ~ el345 = 6\n"
          "    ~ lw_end = lw_end - 6\n"
          "}\n"
          "{ b18_has_gm(KaiScreen) == 0:\n"
          "    ~ lw_end = lw_end - 10\n"
          "}\n"),
         ("str", "~ check_death()\n{lw_dead:\n    -> game_over\n}\n",
          "~ check_death()\n{lw_dead:\n    -> game_over\n}\n"
          "// P2: survivor print (R1; variable amount captured in branches)\n"
          "{lw_dead == 0:\n"
          "    {\"\"}**Lost {el345} ENDURANCE. (END: {lw_end})**\n"
          "}\n")],
    346: [_hdr(346, "restore-all-lost END coded below (prose-only in draft; single ->180 kept)"),
         ("str", "~ end_section_healing(0)\n",
          "~ end_section_healing(0)\n"
          + "// P2: restore all lost END coded basic full (P3 actual-delta upgrade)\n" + _restore_full())],
    350: [("str", T_ITEM,
          _fp("terminal victory ending kept (-> END in draft); Sun-crystal flash is narrative, no txn"))],
}


# R1: survivor prints for draft-coded fixed END losses (B17 R3 pattern;
# amounts unchanged; print block mirrors the _loss shape). Heat sects
# 46/76/213/242 (+34's second -3) are excluded here -- their loss is
# wrapped conditional by enrich_p5 HEAT_NEW, which carries the print.
# Sect34's unconditional -4 and sect345's conditional -6/-10 (above)
# are included at their shapes.
SURVIVOR_LOSS = {27: 2, 29: 3, 34: 4, 87: 5, 88: 3, 106: 4, 113: 6,
                 131: 3, 151: 6, 154: 3, 219: 3, 233: 3, 236: 3, 261: 5,
                 272: 6, 290: 3, 298: 3, 302: 2, 305: 4, 310: 4, 312: 5,
                 318: 1, 335: 3}
for _sid, _n in SURVIVOR_LOSS.items():
    _pat = (r" *~ lw_end = lw_end - %d\n *~ check_death\(\)\n"
            r" *\{lw_dead:\n *-> game_over\n *\}\n" % _n)
    _block = ("// P2: survivor print (R1; amount as drafted)\n"
              "{lw_dead == 0:\n"
              "    {\"\"}**Lost %d ENDURANCE. (END: {lw_end})**\n"
              "}\n" % _n)
    if _sid not in PATCHES:
        PATCHES[_sid] = [_hdr(_sid, "R1 survivor print coded below (amount as drafted)")]
    PATCHES[_sid].append(("regex", _pat, r"\g<0>" + _block))

# R1: label honesty sweep (B17 R1/R2/R3 pattern) -- generic/anaphoric
# draft labels on complement legs renamed to name what is declined.
# (sid, old label, new label, target sect) -- target disambiguates.
R1_RENAMES = [
    (42, "Do not.", "Do not ask them about your homeland.", 56),
    (75, "Do not.", "Do not pay the blacksmith 5 Gold Crowns.", 259),
    (114, "Do not.", "Do not fire your Bow.", 78),
    (156, "Do not.", "Do not fire your Bow.", 142),
    (158, "Do not.", "Do not fire your Bow.", 4),
    (293, "Do not.", "Do not fire your Bow.", 63),
    (138, "Do not.", "Do not pay 2 Gold Crowns to stay the night.", 302),
    (121, "Not.", "Never visited the Palmyrion military post at Stonewatch.", 84),
    (175, "Not.", "Never visited Garthen or Torgar in a previous Lone Wolf adventure.", 48),
    (323, "Do not wish to.", "Do not pay the gateman's 4 Gold Crown toll.", 331),
    (300, "Use it.", "Use Kai-alchemy.", 306),
    (80, "Choose not to use it.", "Choose not to fire your Bow.", 122),
    (200, "Choose not to use them.", "Choose not to use Kai-alchemy or Magi-magic.", 303),
    (203, "Choose not to use them.", "Choose not to use Kai-alchemy or Grand Nexus.", 22),
    (30, "If it is 11 or more.", "If your ENDURANCE is 11 or more.", 177),
    (280, "Ever visited these places.", "Never visited Ixia or Lake Vorndarol.", 67),
    (3, "Do not possess this Special Item.", "Do not possess the Silver Seal or choose not to use it.", 317),
    (15, "Do not possess this Grand Master Discipline.", "Do not possess Kai-screen or choose not to use it.", 99),
    (25, "Do not possess this Grand Master Discipline.", "Do not possess Kai-screen or choose not to use it.", 99),
    (44, "Do not possess this Discipline.", "Do not possess Telegnosis or choose not to use it.", 124),
    (116, "Do not possess this Grand Master Discipline.", "Do not possess Animal Mastery or choose not to use it.", 156),
    (120, "Do not possess this Special Item.", "Do not possess the Sommerswerd or choose not to use it.", 72),
    (122, "Do not possess this Discipline.", "Do not possess Kai-alchemy or choose not to use it.", 153),
    (125, "Do not possess this Grand Master Discipline.", "Do not possess Animal Mastery or choose not to use it.", 156),
    (186, "Do not possess this Grand Master Discipline.", "Do not possess Kai-alchemy or choose not to use it.", 143),
    (193, "Do not possess this Special Item.", "Do not possess the Silver Seal or choose not to use it.", 317),
    (205, "Do not possess this Discipline.", "Do not possess Kai-screen or choose not to use it.", 253),
    (210, "Do not possess this Grand Master Discipline.", "Do not possess Telegnosis or choose not to use it.", 198),
    (220, "Do not possess this Discipline.", "Do not possess Animal Mastery or choose not to use it.", 189),
    (279, "Do not possess this Discipline.", "Do not possess Kai-screen or choose not to use it.", 253),
    (287, "Do not possess this Special Item.", "Do not possess the Platinum Amulet or choose not to use it.", 345),
    (298, "Do not possess this Grand Master Discipline.", "Do not possess Animal Mastery or choose not to use it.", 156),
    (301, "Do not possess this Grand Master Discipline.", "Do not possess Kai-alchemy or choose not to use it.", 137),
    (316, "Do not possess this Special Item.", "Do not possess the Sommerswerd or choose not to use it.", 239),
    (326, "Do not possess this Discipline.", "Do not possess Grand Nexus or choose not to use it.", 261),
    (330, "Do not possess this Grand Master Discipline.", "Do not possess Kai-screen or choose not to use it.", 99),
    (338, "Do not possess this Discipline.", "Do not possess Kai-alchemy or choose not to use it.", 155),
    (349, "Do not possess this skill.", "Do not possess Grand Nexus or choose not to use it.", 23),
    (40, "Do not possess both of these skills.", "Do not possess both Grand Pathsmanship and Telegnosis, or choose not to use both.", 127),
    (313, "Do not possess both of these Grand Master Disciplines.", "Do not possess both Deliverance and Grand Pathsmanship, or choose not to use both.", 212),
    (69, "Yet to attain this level of Kai Mastery.", "Do not possess Grand Nexus as a Grand Thane, or choose not to use it.", 305),
    (94, "Yet to attain this level of Kai Mastery.", "Do not possess Grand Huntmastery as a Sun Lord or higher, or choose not to use it.", 151),
    (108, "Yet to attain this level of Kai Mastery.", "Do not possess Grand Nexus as a Grand Thane, or choose not to use it.", 88),
    (142, "Yet to attain this level of Kai Mastery.", "Do not possess Assimilance as a Guardian or higher, or choose not to use it.", 216),
    (145, "Yet to attain this level of Kai Mastery.", "Do not possess Grand Huntmastery as a Guardian or higher, or choose not to use it.", 162),
    (181, "Yet to attain this level of Kai Mastery.", "Do not possess Assimilance as a Grand Thane, or choose not to use it.", 207),
    (196, "Yet to attain this level of Kai Mastery.", "Do not possess Magi-magic as a Sun Lord or higher, or choose not to use it.", 334),
    (206, "Yet to attain this level of Kai Mastery.", "Do not possess Deliverance as a Sun Knight or higher, or choose not to use it.", 35),
    (211, "Yet to attain this level of Kai Mastery.", "Do not possess Telegnosis as a Grand Thane, or choose not to use it.", 294),
    (217, "Yet to attain this level of Kai Mastery.", "Do not possess Telegnosis as a Sun Lord or higher, or choose not to use it.", 296),
    (230, "Yet to attain the necessary level of Kai Mastery.", "Do not possess Magi-magic or Kai-surge as a Grand Thane, or choose not to use either.", 195),
    (232, "Yet to attain the necessary levels of Kai Mastery.", "Do not possess Kai-alchemy or Telegnosis at needed ranks, or decline.", 251),
    (233, "Yet to attain this level of Kai Mastery.", "Do not possess Grand Nexus as a Grand Thane, or choose not to use it.", 88),
    (250, "Yet to attain this level of Kai Mastery.", "Do not possess Kai-screen as a Kai Grand Guardian or higher, or choose not to use it.", 328),
    (276, "Yet to attain this level of Kai Mastery.", "Do not possess Kai-alchemy as a Sun Thane or higher, or choose not to use it.", 10),
    (289, "Yet to attain this level of Kai Mastery.", "Do not possess Deliverance as a Sun Knight or higher, or choose not to use it.", 13),
    (300, "Yet to attain the relevant levels of Kai Mastery.", "Do not possess the Sommerswerd or any of the above skills, or choose not to use any.", 287),
    (345, "Yet to attain this level of Kai Mastery.", "Do not possess Grand Nexus as a Sun Knight or higher, or choose not to use it.", 257),
]
_rename_sids = set()
for _sid, _old, _new, _tgt in R1_RENAMES:
    _pat = r"\+ (\{[^}]*\} )?\[%s\] \*\*%s\*\* -> sect%d" % (
        re.escape(_old), re.escape(_old), _tgt)
    _repl = r"+ \1[%s] **%s** -> sect%d" % (_new, _new, _tgt)
    if _sid not in PATCHES:
        PATCHES[_sid] = [_hdr(_sid, "R1 label honesty renames coded below (complements named)")]
    PATCHES[_sid].append(("regex", _pat, _repl))
    _rename_sids.add(_sid)


# R2: label honesty sweep round 2 (B17 R2 pattern) -- gated positives
# omitting their rank term, lumped complements, and history/armoury
# decliners renamed to name the place/skill/item declined.
R2_RENAMES = [
    (206, "The Grand Master Discipline of Deliverance.", "Deliverance and have reached the rank of Sun Knight or higher.", 337),
    (301, "Kai-alchemy but have yet to reach this level of Kai rank.", "Kai-alchemy but have not reached the Kai rank of Sun Thane or higher.", 52),
    (64, "Nor either of these Special Items.", "Nor Grand Nexus, Platinum Amulet or Talisman of Ishir.", 131),
    (23, "Neither of these items.", "Have neither Oede herb nor Matho's Potion, or decline both.", 128),
    (132, "Neither of these Grand Master Disciplines or choose not to use them.", "Have neither Kai-alchemy nor Kai-surge, or decline both.", 95),
    (189, "Neither of these Grand Master Disciplines or choose not to use them.", "Have neither Kai-surge nor Kai-alchemy, or decline both.", 33),
    (56, "Never visited this city before.", "Never visited Varetta before.", 62),
    (90, "Never visited any of these places.", "Never visited Tahou or Lake Vorndarol.", 184),
    (112, "Never visited any of these places.", "Never visited Tahou or Lake Vorndarol.", 184),
    (194, "Never visited any of these places.", "Never visited Tahou or Lake Vorndarol.", 184),
    (308, "Never visited any of these places.", "Never visited Tahou or Lake Vorndarol.", 184),
    (240, "Visited neither of these places.", "Visited neither Quarlen nor the Isle of Ghosts.", 205),
    (77, "Decide not to enter.", "Do not enter this armoury.", 36),
    (177, "Decide not to enter.", "Do not enter this armoury.", 36),
    (327, "Decide not to enter.", "Do not enter this armoury.", 36),
    (157, "Choose not to accompany him.", "Choose not to accompany Captain Cearmaine to his wounded son.", 307),
    (285, "Neither a Bow nor any of the above skills (or should you decide not to use them).", "No Bow shot, Magi-magic as a Grand Thane or Kai-surge, or decline all.", 55),
]
for _sid, _old, _new, _tgt in R2_RENAMES:
    _pat = r"\+ (\{[^}]*\} )?\[%s\] \*\*%s\*\* -> sect%d" % (
        re.escape(_old), re.escape(_old), _tgt)
    _repl = r"+ \1[%s] **%s** -> sect%d" % (_new, _new, _tgt)
    if _sid not in PATCHES:
        PATCHES[_sid] = [_hdr(_sid, "R2 label honesty renames coded below (complements named)")]
    PATCHES[_sid].append(("regex", _pat, _repl))
    _rename_sids.add(_sid)


# R3: label honesty round 3 -- decliner-only complements that omit the
# not-possess case and verbless lumped complements from the R1/R2 forms
# (B17 R3 superseding-kept pattern; old strings for sects64/232/285 are
# the landed R2/R1 forms, applied sequentially after them in PATCHES
# order). Sect256 noun-phrase leg + sect300 lumped complement kept per
# R2 rulings (decisions r3-reviewed-kept).
R3_RENAMES = [
    (80, "Choose not to fire your Bow.", "Do not possess a Bow shot or choose not to fire your Bow.", 122),
    (200, "Choose not to use Kai-alchemy or Magi-magic.", "Do not possess Kai-alchemy or Magi-magic, or choose not to use either.", 303),
    (203, "Choose not to use Kai-alchemy or Grand Nexus.", "Do not possess Kai-alchemy or Grand Nexus, or choose not to use either.", 22),
    (64, "Nor Grand Nexus, Platinum Amulet or Talisman of Ishir.", "Possess none of Grand Nexus, Platinum Amulet or Talisman of Ishir, or decline all.", 131),
    (285, "No Bow shot, Magi-magic as a Grand Thane or Kai-surge, or decline all.", "Do not have a Bow shot, Magi-magic as a Grand Thane or Kai-surge, or decline all.", 55),
    (232, "Do not possess Kai-alchemy or Telegnosis at needed ranks, or decline.", "Do not meet Kai-alchemy/Telegnosis rank needs, or decline.", 251),
]
for _sid, _old, _new, _tgt in R3_RENAMES:
    _pat = r"\+ (\{[^}]*\} )?\[%s\] \*\*%s\*\* -> sect%d" % (
        re.escape(_old), re.escape(_old), _tgt)
    _repl = r"+ \1[%s] **%s** -> sect%d" % (_new, _new, _tgt)
    if _sid not in PATCHES:
        PATCHES[_sid] = [_hdr(_sid, "R3 label honesty renames coded below (complements named)")]
    PATCHES[_sid].append(("regex", _pat, _repl))
    _rename_sids.add(_sid)


def split_pass(errors):
    """Split long sects into pages (cut block per sid, B17 P2 pattern)."""
    targets = {121: (3,), 238: (6,), 270: (3, 6), 271: (4,)}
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
PATCHES.setdefault(109, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(202, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(270, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(277, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))

def main():
    errors = []
    patches = {k: v for k, v in PATCHES.items() if v}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 18 first (then enrich_p1)")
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
    for _sid, _need in ((14, "b18_require_meal()"), (260, "b18_require_meal()"),
                        (229, "b18_require_meal()"), (244, "b18_require_meal()"),
                        (19, "~ lw_end = lw_end + 3"), (13, "~ lw_end = lw_end - 1"),
                        (225, "~ lw_end = lw_end - 1"), (51, "~ lw_end = lw_end_max"),
                        (346, "~ lw_end = lw_end_max"), (210, "~ lw_end = lw_end_max"),
                        (59, "~ lw_end = lw_end + 3"), (95, "~ lw_end = lw_end - 4"),
                        (164, "~ lw_end = lw_end - 3"), (254, "~ lw_end = lw_end - 1"),
                        (103, "b18_pay_gold(2)"), (103, "~ lw_end = lw_end + 3"),
                        (234, "b18_pay_gold(5)"), (317, "b18_pay_gold(20)"),
                        (317, "b18_lose_n_pack_items(half317)"),
                        (331, "b18_has_silver_seal = 0"),
                        (236, "~ weapons = ()"), (290, "b18_pay_gold(gold)"),
                        (335, "~ has_backpack = 0"),
                        (339, "(shop339)"), (339, "b18_has_helmet = 1"),
                        (339, "b18_pay_gold(6)"), (339, "Sell 2 Arrows"),
                        (100, "b18_has_sun_crystal = 1"), (64, "b18_has_sun_crystal = 0"),
                        (64, "b18_has_talisman_of_ishir == 1"),
                        (23, "b18_has_oede == 1"), (113, "b18_has_oede = 0"),
                        (188, "b18_has_matho_potion = 1"),
                        (118, "[Take Silver Seal.]"), (109, "add_gold(65)"),
                        (109, "add_meals_partial(12)"), (202, "add_meals_partial(2)"),
                        (202, "b18_forced_bow"), (202, "b18_forced_weapon(Sword)"),
                        (89, "b18_forced_weapon(Dagger)"), (42, "short of the 3 asked"),
                        (339, "sg339w0"), (270, "add_meals_partial(2)"),
                        (277, "add_laumspur(2)"), (277, "add_pack(Scroll)"),
                        (108, "b18_is_grand_thane() == 1"),
                        (233, "b18_is_grand_thane() == 1"),
                        (300, "b18_is_grand_thane() == 1"),
                        (300, "b18_is_guardian() == 1"),
                        (75, "gold >= 5"), (138, "gold >= 2"),
                        (323, "paid323"), (259, "b18_lose_n_pack_items(1)"),
                        (154, "b18_has_talisman_of_ishir = 1"),
                        (154, "b18_has_flask_of_aquas = 1"),
                        (121, "split long"), (238, "split long"),
                        (270, "split long"), (271, "split long")):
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
