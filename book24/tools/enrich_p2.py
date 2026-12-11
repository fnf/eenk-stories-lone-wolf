#!/usr/bin/env python3
"""P2 gates/takes/GC-economy/shop/meals/RNT enrichment for Book 24 draft (idempotent).

Re-derived for B24 from B24 source maintext (Dec 11; see decisions.log
p2-*). B23 P2 method mirrored (TODO->comment/code at the TODO anchor,
visibility gates with open fallback kept, deterministic losses,
survivor prints, readability splits); every sect number/amount below
is B24-censused from Materials XHTML maintext, never copied from B23.
B24-only mechanisms coded fresh: single Gold-Crown pouch cap 50
(ruling B; b24_gain_gold/b24_pay_gold clamp 0..50 and return actuals;
the silver-coin bags at sects91/310 are loot flavour with no amount,
no pouch credit), rank gates x15 on the b24_rank_level helpers
(Defender x5, Sentinel-or-higher+Grand Pathsmanship x8, Superior x2;
ruling D >= semantics), danger sect321 (RNT +1 per rank above Senior,
<=6 ->275 else ->306), Grand Nexus hub sect319 gate, buy-only armoury
sect237 (GC price list, no sell leg), lodging offer tunnel sect328
(player-decided amount, spend booked at sect234), forced meals x23
(19 GH-exempt + 4 no-exemption sects13/63/162/194), lab-potion tray
takes sects128/274 + Ghilev sect225 + phosphor sect186 + chalice
sects91/310 + vial takes sects256/349 (hub175 gates only; vial
consumption/effects are P5), discipline-forfeit choice tunnels
sects61/289/334, RNT bands for all 18 hand-only sects + overlap parity
sect62 + sect321 danger + sect328 lodging tunnel (roll-only x17
verified partition-exact except sects222/288 zero-counts-as-10 mod
and sect328 player-amount mod, both corrected here).
Clears every P2-owned TODO category after P1 except the documented
P5 deferrals: immunity 11 + temp-mods 7 (combat sects4/29/68/75/92/
136/154/161/182/206/264/282/299/317). Bow firing spends/gates are P4;
Kai Weapon named triggers, Zorkaan vial effects, win-rounds and other
combat shapes are P5. Readability splits: the 11 P1 violators.
Requires book24/rules.ink P2(B24) additions (GC helpers, rank_level
contract + helpers, B24 item toggles wired into pack_used /
special_count / lose pools / reset, meal helpers incl. forced variant).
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
BOOK24 = HERE.parent
FULL = BOOK24 / "build" / "full"
CHUNKS = book_paths(BOOK24).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"

T_ITEM = "// TODO(mech-item)\n"
T_GOLD = "// TODO(mech-gold)\n"
T_MEAL = "// TODO(mech-meal)\n"
T_LINK = "// TODO(1-link-other)\n"
T_EVADE = "// TODO(evade-deferred)\n"
T_HAND = "// TODO(hand-rnt)\n"
T_NAV = "// TODO(nav-mech)\n"

GH = "b24_has_gm(GrandHuntmastery) == 1"
GN = "b24_has_gm(GrandNexus) == 1"
ASSIM = "b24_has_gm(Assimilance) == 1"
PATHMAN = "b24_has_gm(GrandPathsmanship) == 1"
KAICH = "b24_has_gm(KaiAlchemy) == 1"
MAGI = "b24_has_gm(MagiMagic) == 1"
KAISURGE = "b24_has_gm(KaiSurge) == 1"
KAISCREEN = "b24_has_gm(KaiScreen) == 1"
ANIMAL = "b24_has_gm(AnimalMastery) == 1"
DELIV = "b24_has_gm(Deliverance) == 1"
ELEM = "b24_has_elementalism == 1"
BARD = "b24_has_bardsmanship == 1"
ASTRO = "b24_has_astrology == 1"
SUP = "b24_is_superior() == 1"
SENT = "b24_is_sentinel() == 1"
DEF = "b24_is_defender() == 1"
GWMKAI = "b24_gwm_with_kai_type() == 1"
DAGGER_SPIKE = "weapons ? Dagger or b24_has_spike == 1"
CHALICE = "b24_has_tekaro_chalice == 1"
PHOSPHOR = "b24_has_phosphor_bomb == 1"
REDV = "b24_has_red_vial == 1"
BLUEV = "b24_has_blue_vial == 1"
YELV = "b24_has_yellow_vial == 1"


def _meal_code(sid):
    t = "ate%d" % sid
    return ("~ temp %s = b24_require_meal()\n" % t
            + "{ %s == 2:\n" % t
            + "    {\"\"}**Hunted a meal (Grand Huntmastery).**\n"
            + "}\n"
            + "{ %s == 1:\n" % t
            + "    {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ %s == 0:\n" % t
            + "    {\"\"}**Starved. Lost {b24_last_starve} END. (END: {lw_end})**\n"
            + "}\n"
            + "{lw_dead:\n"
            + "    -> game_over\n"
            + "}\n")


def _meal_code_forced(sid):
    # sects13/63/162/194: source states unable to use GH in this instance.
    t = "ate%d" % sid
    return ("~ temp %s = b24_require_meal_forced()\n" % t
            + "{ %s == 1:\n" % t
            + "    {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ %s == 0:\n" % t
            + "    {\"\"}**Starved. Lost {b24_last_starve} END. (END: {lw_end})**\n"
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
            + "    {\"\"}**Recorded " + label + " (Special Item).**\n"
            + "}\n")


def _spend(sid, n):
    return ("~ temp paid%d = b24_pay_gold(%d)\n" % (sid, n)
            + "{\"\"}**Paid {paid%d} of %d Gold Crowns. Pouch: {gold}/50 Gold Crowns.**\n" % (sid, n))


def _meal_gain(sid, n):
    return ("~ temp mg%d = add_meals_partial(%d)\n" % (sid, n)
            + "{ mg%d > 0:\n" % sid
            + "    {\"\"}**Gained {mg%d} Meals. Meals: {meals}.**\n" % sid
            + "}\n"
            + "{ mg%d == 0:\n" % sid
            + "    {\"\"}**No pack space for Meals. Meals: {meals}.**\n"
            + "}\n")


def _lose_one_loud(sid, suf=""):
    return ("~ temp got%d%s = b24_lose_one_pack_item()\n" % (sid, suf)
            + "{ got%d%s == 1:\n" % (sid, suf)
            + "    {\"\"}**Lost {b24_lost_item} (Backpack).**\n"
            + "}\n"
            + "{ got%d%s == 0:\n" % (sid, suf)
            + "    {\"\"}**No Backpack items to lose.**\n"
            + "}\n")


def _lose_two_pack(sid):
    # R3(B24): sect67 source excludes Kai Clothes ("excluding your Kai
    # Clothes") -- stash the toggle caller-locally so the generic pool
    # (which includes Clothes for sects284/333) cannot take it here.
    out = ("~ temp had_clothes%d = b24_has_kai_clothes\n" % sid
           + "~ b24_has_kai_clothes = 0\n")
    for suf in ("a", "b"):
        out += ("~ temp got%d%s = b24_lose_one_pack_item()\n" % (sid, suf)
                + "{ got%d%s == 1:\n" % (sid, suf)
                + "    {\"\"}**Lost {b24_lost_item} (Backpack).**\n"
                + "}\n"
                + "{ got%d%s == 0:\n" % (sid, suf)
                + "    {\"\"}**No Backpack items to lose.**\n"
                + "}\n")
    out += "~ b24_has_kai_clothes = had_clothes%d\n" % sid
    return out


def _lose_one_weapon_loud(sid):
    return ("~ temp gotw%d = b24_lose_one_weapon()\n" % sid
            + "{ gotw%d == 1:\n" % sid
            + "    {\"\"}**Lost {b24_lost_item} (Weapon). Weapons: {weapons}.**\n"
            + "}\n"
            + "{ gotw%d == 0:\n" % sid
            + "    {\"\"}**No Weapons to lose.**\n"
            + "}\n")


def _fp(text):
    return "// P2: FP no txn (%s)\n" % text


def _indent(block, ind="    "):
    return "".join(ind + ln + "\n" for ln in block.splitlines())


def _laum_gain(sid, n=2):
    return ("~ temp lg%d = laumspur\n" % sid
            + "~ add_laumspur(%d)\n" % n
            + "{\"\"}**Gained {laumspur - lg%d} of %d Potions of Laumspur (wild laumspur). Herbs: {laumspur} doses.**\n" % (sid, n))


def _erase_toggle(sid, var, label):
    # conditional consume: fires only if held (tray dests / hand-over / hurl).
    t = "er%d" % sid
    return ("~ temp %s = %s\n" % (t, var)
            + "~ %s = 0\n" % var
            + "{ %s == 1:\n" % t
            + "    {\"\"}**Used up the %s.**\n" % label
            + "}\n")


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


def _danger321():
    return ("// P2: danger RNT coded (roll +1 per rank level above Senior; total <=6 ->275 else ->306; sect275 lose-3/meals are dest-coded)\n"
            + "~ temp roll321 = roll_rnt()\n"
            + "~ roll321 = roll321 + (b24_rank_level - 5)\n"
            + "{\n"
            + "- roll321 <= 6:\n"
            + "    -> sect275\n"
            + "- else:\n"
            + "    -> sect306\n"
            + "}\n")


def _pack_cond(var):
    return "has_backpack == 1 and pack_used() < pack_cap and %s == 0" % var


def _tunnel_pack(sid, pairs, leave_label="Leave them"):
    out = "// P2: take-any tunnel coded below (keep-any-of-list sentence; pack-space gated; leave returns to knot flow)\n"
    out += "- (take%d)\n" % sid
    for var, label in pairs:
        out += ("+ { %s } [Take %s.] **Take %s.** ->\n" % (_pack_cond(var), label, label)
                + "    ~ %s = 1\n" % var
                + "    **Took %s (Backpack Item).**\n" % label
                + "    -> take%d\n" % sid)
    out += ("+ [%s.] **%s.** ->\n" % (leave_label, leave_label)
            + "    ->->\n"
            + "-\n")
    return out


def _tunnel_special(sid, pairs, leave_label="Leave them"):
    out = "// P2: take-any tunnel coded below (keep-any sentence; Special Items in pocket, cap is display-only series precedent)\n"
    out += "- (take%d)\n" % sid
    for var, label in pairs:
        out += ("+ { %s == 0 } [Take %s.] **Take %s.** ->\n" % (var, label, label)
                + "    ~ %s = 1\n" % var
                + "    **Took %s (Special Item).**\n" % label
                + "    -> take%d\n" % sid)
    out += ("+ [%s.] **%s.** ->\n" % (leave_label, leave_label)
            + "    ->->\n"
            + "-\n")
    return out


def _tunnel_mace_shovel(sid, leave_label="Leave them"):
    out = "// P2: take-either tunnel coded below (take either of these items sentence; Mace is a Weapon, Small Shovel a Backpack Item)\n"
    out += "- (take%d)\n" % sid
    out += ("+ { weapons ? Mace == 0 and b24_weapons_total() < 2 } [Take Mace.] **Take Mace.** ->\n"
            + "    ~ add_weapon(Mace)\n"
            + "    **Took Mace (Weapon). Weapons: {weapons}.**\n"
            + "    -> take%d\n" % sid)
    out += ("+ { %s } [Take Small Shovel.] **Take Small Shovel.** ->\n" % _pack_cond("b24_has_shovel")
            + "    ~ b24_has_shovel = 1\n"
            + "    **Took Small Shovel (Backpack Item).**\n"
            + "    -> take%d\n" % sid)
    out += ("+ [%s.] **%s.** ->\n" % (leave_label, leave_label)
            + "    ->->\n"
            + "-\n")
    return out


def _tools79_tunnel():
    sid = 79
    out = "// P2: workshop tools tunnel coded below (take-and-keep-any sentence; all except Axe are Backpack Items per source, Axe is a Weapon)\n"
    out += "- (take79)\n"
    for var, label in (("b24_has_hammer", "Hammer"), ("b24_has_rope", "Rope"),
                       ("b24_has_pliers", "Pliers"), ("b24_has_pincers", "Pincers"),
                       ("b24_has_spike", "Spike"), ("b24_has_plane", "Plane"),
                       ("b24_has_saw", "Saw")):
        out += ("+ { %s } [Take %s.] **Take %s.** ->\n" % (_pack_cond(var), label, label)
                + "    ~ %s = 1\n" % var
                + "    **Took %s (Backpack Item).**\n" % label
                + "    -> take79\n")
    out += ("+ { weapons ? Axe == 0 and b24_weapons_total() < 2 } [Take Axe.] **Take Axe.** ->\n"
            + "    ~ add_weapon(Axe)\n"
            + "    **Took Axe (Weapon). Weapons: {weapons}.**\n"
            + "    -> take79\n")
    out += ("+ [Make no selection.] **Make no selection.** ->\n"
            + "    ->->\n"
            + "-\n")
    return out


def _forfeit(sid):
    discs = (("GrandWeaponmastery", "Grand Weaponmastery", ""), ("AnimalMastery", "Animal Mastery", ""),
             ("Deliverance", "Deliverance", ""), ("Assimilance", "Assimilance", ""),
             ("GrandHuntmastery", "Grand Huntmastery", ""), ("GrandPathsmanship", "Grand Pathsmanship", ""),
             ("KaiSurge", "Kai-surge", ""), ("KaiScreen", "Kai-screen", ""),
             ("GrandNexus", "Grand Nexus", ""), ("Telegnosis", "Telegnosis", ""),
             ("MagiMagic", "Magi-magic", ""), ("KaiAlchemy", "Kai-alchemy", ""),
             ("Astrology", "Astrology", "    ~ b24_has_astrology = 0\n"),
             ("Herbmastery", "Herbmastery", "    ~ b24_has_herbmastery = 0\n"),
             ("Elementalism", "Elementalism", "    ~ b24_has_elementalism = 0\n"),
             ("Bardsmanship", "Bardsmanship", "    ~ b24_has_bardsmanship = 0\n"))
    out = ("// P2: discipline forfeit coded below (forfeit-the-use-of-one-Discipline sentence; player choice tunnel removes it from grand_master for the rest of this mission; rank level is attainment and is unchanged)\n"
           + "- (forfeit%d)\n" % sid)
    for tok, lab, extra in discs:
        out += ("+ { grand_master ? %s } [Forfeit %s.] **Forfeit %s.** ->\n" % (tok, lab, lab)
                + "    ~ grand_master -= %s\n" % tok
                + "    ~ b24_forfeited_disc = \"%s\"\n" % lab
                + extra
                + "    **Forfeited the use of %s for the rest of this mission.**\n" % lab
                + "    ->->\n")
    out += "-\n"
    return out


def _kai_clothes(sid):
    # R1(B24): discard only enough to fit 2 spaces (pack 10 -> lose 2,
    # pack 9 -> lose 1): the second lose re-tests pack_used()+2>cap
    # instead of unconditionally discarding two.
    return ("// P2: Kai Clothes stow coded below (kit-stow 2-space sentence; deterministic discard-enough-to-fit first, own-choice inexpressible; R1(B24) discard-enough fix)\n"
            + "{ b24_has_kai_clothes == 0 and pack_used() + 2 > pack_cap:\n"
            + _indent(_lose_one_loud(sid, "a"))
            + "    { pack_used() + 2 > pack_cap:\n"
            + _indent(_lose_one_loud(sid, "b"), "        ")
            + "    }\n"
            + "}\n"
            + "{ b24_has_kai_clothes == 0:\n"
            + "    ~ b24_has_kai_clothes = 1\n"
            + "    {\"\"}**Stowed Kai Clothes in Backpack (2 spaces). Pack: {pack_used()}/{pack_cap}.**\n"
            + "}\n")


def _shop237():
    out = "// P2: armoury shop coded below (buy-only sign price list; loop ->shop237, pouch/weapon-cap gates inside, no sell leg in source)\n"
    out += "- (shop237)\n"
    out += ("+ { gold >= 1 } [Buy 1 Arrow (1 Gold Crown).] **Buy 1 Arrow (1 Gold Crown).** ->\n"
            + "    ~ temp paid237_0 = b24_pay_gold(1)\n"
            + "    { b24_has_quiver == 0:\n"
            + "        ~ b24_has_quiver = 1\n"
            + "        **Took Quiver (Special Item).**\n"
            + "    }\n"
            + "    ~ b24_arrows = b24_arrows + 1\n"
            + "    **Paid {paid237_0} Gold Crowns. Arrows: {b24_arrows}. Pouch: {gold}/50 Gold Crowns.**\n"
            + "    -> shop237\n")
    # (token, price, label) in sign order. Short Sword and Sword are
    # separate sign lines/prices but share the Sword Armory token (no
    # ShortSword token exists; B22 precedent) -- both choices offered,
    # token-not-held gate prevents duplicates.
    weapons = (("Dagger", 3, "Dagger"), ("Quarterstaff", 3, "Quarterstaff"),
               ("Spear", 5, "Spear"), ("Sword", 6, "Short Sword"),
               ("Axe", 6, "Axe"), ("Mace", 6, "Mace"),
               ("Sword", 7, "Sword"), ("Warhammer", 7, "Warhammer"),
               ("Broadsword", 9, "Broadsword"))
    for i, (tok, price, lab) in enumerate(weapons, start=1):
        note = "Bought %s (recorded as Sword token). " % lab if lab == "Short Sword" else "Bought %s. " % lab
        out += ("+ { gold >= %d and weapons ? %s == 0 and b24_weapons_total() < 2 } [Buy %s (%d Gold Crowns).] **Buy %s (%d Gold Crowns).** ->\n"
                % (price, tok, lab, price, lab, price)
                + "    ~ temp paid237_%d = b24_pay_gold(%d)\n" % (i, price)
                + "    ~ add_weapon(%s)\n" % tok
                + "    **Paid {paid237_%d} Gold Crowns. %sWeapons: {weapons}. Pouch: {gold}/50 Gold Crowns.**\n" % (i, note)
                + "    -> shop237\n")
    out += ("+ { gold >= 10 and b24_has_bow == 0 and b24_weapons_total() < 2 } [Buy Bow (10 Gold Crowns).] **Buy Bow (10 Gold Crowns).** ->\n"
            + "    ~ temp paid237_10 = b24_pay_gold(10)\n"
            + "    ~ b24_has_bow = 1\n"
            + "    **Paid {paid237_10} Gold Crowns. Bought Bow. Pouch: {gold}/50 Gold Crowns.**\n"
            + "    -> shop237\n")
    out += "+ [Leave the armoury.] **Leave the armoury.** -> sect147\n"
    return out


def _lodging_tunnel():
    return ("// P2: lodging offer tunnel coded below (decide-how-many-Gold-Crowns sentence; each extra +1 to the counter, roll+amount <=8 ->32 fail else ->234; spend booked at dest sect234, fail dest sect32 keeps coins)\n"
            + "~ b24_lodging_gc = 0\n"
            + "- (lodge328)\n"
            + "+ { gold > b24_lodging_gc } [Offer 1 more Gold Crown.] **Offer 1 more Gold Crown.** ->\n"
            + "    ~ b24_lodging_gc = b24_lodging_gc + 1\n"
            + "    **Now offering {b24_lodging_gc} Gold Crowns.**\n"
            + "    -> lodge328\n"
            + "+ [Offer this amount for the lodging.] **Offer this amount for the lodging.** ->\n"
            + "    ~ temp roll328 = roll_rnt()\n"
            + "    ~ roll328 = roll328 + b24_lodging_gc\n"
            + "    {\n"
            + "    - roll328 <= 8:\n"
            + "        -> sect32\n"
            + "    - else:\n"
            + "        -> sect234\n"
            + "    }\n")


def _lodging_pay(sid):
    return ("// P2: lodging spend coded below (snatches-the-coins sentence; counter from sect328 tunnel, cleared here)\n"
            + "{ b24_lodging_gc > 0:\n"
            + "    ~ temp paid%d = b24_pay_gold(b24_lodging_gc)\n" % sid
            + "    ~ b24_lodging_gc = 0\n"
            + "    {\"\"}**Paid {paid%d} Gold Crowns for the lodging. Pouch: {gold}/50 Gold Crowns.**\n" % sid
            + "}\n")


def _meal_comment(sid, extra=""):
    return ("// P2: meal structure GrandHuntmastery-exempt basic coded below (b24_require_meal; P3 print upgrades%s)\n" % extra
            + _meal_code(sid))


def _meal_forced_comment(sid, extra=""):
    return ("// P2: meal structure NO Grand Huntmastery exemption coded below (b24_require_meal_forced; source states unable-to-use-GH in this instance%s)\n" % extra
            + _meal_code_forced(sid))


LAB_POTIONS = (("b24_has_gallowbrush", "Potion of Gallowbrush"),
               ("b24_has_graveweed", "Graveweed Concentrate"),
               ("b24_has_mokradon", "Potion of Mokradon"),
               ("b24_has_volzoc", "Potion of Volzoc"))
VIALS = (("b24_has_red_vial", "Red Vial"), ("b24_has_blue_vial", "Blue Vial"),
         ("b24_has_yellow_vial", "Yellow Vial"))

PATCHES = {
    3: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          "// P2: arm wound -2 END coded below (prose lose-2 sentence; draft carried no loss code) + RNT band coded below (Grand Huntmastery+Assimilance together +3)\n"
          + _loss(2)
          + _rnt_code(3, [(GH + " and " + ASSIM, 3)], [(3, 30), (None, 218)], "GH+Assimilance+3"))],
    5: [("str", T_ITEM,
          "// P2: Defender rank gate coded below (Deliverance+Defender leg ->286 gated; yet-to-attain ->114 kept open)\n"),
         _gate(286, DELIV + " and " + DEF)],
    9: [],
    10: [("str", T_ITEM,
          _fp("seeing-stone recognition narrative (Gwynian possesses an identical stone; NPC scenery, no item txn); single ->226 kept"))],
    13: [("str", T_MEAL + T_LINK,
          _meal_forced_comment(13, "; 1-link consumed by meal"))],
    14: [("str", T_ITEM,
          _fp("Captain-name answer choices narration (no item txn in source); legs kept"))],
    16: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(16, [(GH + " and " + ASSIM, 3)], [(3, 30), (None, 218)], "GH+Assimilance+3"))],
    19: [("str", T_ITEM,
          "// P2: pastries gain coded below (sufficient-food-for-2-Meals sentence, direct capped gain)\n"
          + _meal_gain(19, 2))],
    21: [("str", T_ITEM + T_LINK,
          _fp("tinderbox/torch are the fleeing thieves' gear (NPC scenery; Nexus untying narrative, no player item txn); single ->110 kept"))],
    22: [("str", T_LINK,
          "// P2: FP (draft -2 END already coded and kept -- survivor print below)\n")],
    23: [("str", T_ITEM,
          "// P2: Defender rank gates coded below (Bardsmanship+Defender leg ->86 gated / Kai-alchemy leg ->76 gated; neither-or-yet-to-attain ->127 kept open)\n"),
         _gate(86, BARD + " and " + DEF), _gate(76, KAICH)],
    26: [("str", T_ITEM,
          _fp("scribe quill-pen scenery narrative (no take/record sentence); single ->314 kept"))],
    35: [_hdr(35, "Defender rank gates coded below (Elementalism+Defender leg ->316 gated / Kai-alchemy leg ->69 gated; Bow leg ->238 kept open for P4 bow audit; neither ->73 kept open)"),
         _gate(316, ELEM + " and " + DEF), _gate(69, KAICH)],
    37: [("str", T_MEAL + T_LINK,
          _meal_comment(37, "; 1-link consumed by meal"))],
    39: [("str", T_ITEM + T_LINK,
          "// P2: hand-weapon erase coded below as deterministic lose-1 Weapon (erase-this-Weapon sentence; which weapon is reader discretion per source footnote, own-choice inexpressible); 1-link consumed here\n"
          + _lose_one_weapon_loud(39))],
    42: [("str", T_GOLD,
          _fp("10000-Gold-Crown bounty is terminal flavour (payable on delivery of your body; b24_pay_gold/b24_gain_gold not invoked -- no pouch txn); -> END kept"))],
    43: [("str", T_MEAL + T_LINK,
          _meal_comment(43, "; 1-link consumed by meal; draft calf-wound -3 END survivor print below"))],
    44: [("str", T_EVADE,
          _fp("evade-the-guards narrative branch choice (no combat evade txn in source; Bow return-fire leg ->291 kept open for P4 bow audit)"))],
    45: [("str", T_GOLD + T_ITEM,
          "// P2: bribe hand-over coded below (hand-over-the-10-Gold-Crowns erase sentence; gate gold>=10 coded at origin sect159)\n"
          + _spend(45, 10))],
    46: [("str", T_ITEM + T_EVADE,
          _fp("surrender/resist/evade narrative choices (Kai Weapon unsheathe is staging, no item txn; evade branch carries no combat evade txn)"))],
    49: [_hdr(49, "Fie food gift coded below (offers-food-enough-for-2-Meals sentence; P1 mech_untodoed debt emptied)"),
          ("str", "-> sect290\n",
          "// P2: +2 Meals gain coded below (Fie offers food for the road)\n" + _meal_gain(49, 2) + "-> sect290\n")],
    53: [_hdr(53, "ankle-sprain -2 END coded below (prose lose-2 sentence before the combat header; draft carried no loss code -- Farmer's Son halve shape is P5)"),
          ("str", "-> combat(\"Farmer\u2019s Son\", 19, 24, 0, 0, 0) ->\n",
          "// P2: -2 END coded loss below (source lose-2 sentence before combat header)\n"
          + _loss(2)
          + "-> combat(\"Farmer\u2019s Son\", 19, 24, 0, 0, 0) ->\n")],
    54: [("str", T_ITEM + T_LINK,
          "// P2: Dungeon Keys take coded below (take-these-keys record-as-Special pocket sentence, optional); 1-link consumed here\n"
          + _tunnel_special(54, (("b24_has_dungeon_keys", "Dungeon Keys"),), "Leave the Dungeon Keys"))],
    56: [("str", T_ITEM,
          "// P2: FP firing spans deferred P4 (Bow/arrow-shot narrative legs; no spend, no Bow gate coded at P2 per bow scope, legs kept open)\n")],
    58: [_hdr(58, "Sentinel rank gate coded below (Grand Pathsmanship+Sentinel-or-higher leg ->51 gated; yet-to-attain ->294 kept open)"),
         _gate(51, PATHMAN + " and " + SENT)],
    61: [("str", T_LINK,
          "// P2: discipline forfeit coded below (forfeit-one-Discipline sentence; draft mind-damage -4 END survivor print below)\n"
          + _forfeit(61))],
    62: [("str", T_HAND,
          "// P2: RNT parity END loss coded below after the draft roll (odd -2 / even -4 per source pick sentence; overlap knot: draft roll kept, hand band is the parity loss)\n"),
         ("str", "~ temp roll = roll_rnt()\n",
          "~ temp roll = roll_rnt()\n" + _parity_loss(62, 2, 4))],
    63: [("str", T_MEAL + T_LINK,
          _meal_forced_comment(63, "; 1-link consumed by meal"))],
    65: [("str", T_GOLD + T_NAV,
          "// P2: bribe gate coded below (possess-10-Gold-Crowns leg ->203 gated gold>=10; spend booked at dest sect203 hand-over sentence; insufficient-or-decline ->23 kept open)\n"),
         _gate(203, "gold >= 10")],
    67: [("str", T_ITEM + T_LINK,
          "// P2: Backpack losses coded below as deterministic lose-2 (erase-any-two sentence, Kai Clothes excluded per source (R3 caller-local stash; generic pool includes Clothes for sects284/333); own-choice inexpressible, B21 precedent); draft -6 END survivor print below; 1-link consumed here\n"
          + _lose_two_pack(67))],
    70: [_hdr(70, "Superior rank gate coded below (Animal Mastery+Superior-or-higher leg ->63 gated per ruling D >= audit; yet-to-attain ->299 combat kept open)"),
         _gate(63, ANIMAL + " and " + SUP)],
    71: [("str", T_ITEM,
          "// P2: Mace/Small Shovel takes coded below (take-either record sentence; tunnel)\n"
          + _tunnel_mace_shovel(71))],
    72: [("str", T_ITEM,
          "// P2: wild Laumspur coded below (clump sufficient-for-2-potions sentence, direct capped gain; parenthetical dose effect is not an immediate restore)\n"
          + _laum_gain(72, 2))],
    75: [("str", T_LINK,
          "// P2: FP combat-continuation 1-link (survive-3 combat exit; temp-mods/immunity markers above are P5-owned and KEPT)\n")],
    78: [("str", T_MEAL + T_LINK,
          _meal_comment(78, "; 1-link consumed by meal"))],
    79: [("str", T_ITEM + T_LINK,
          "// P2: workshop tools tunnel coded below (take-and-keep-any sentence; source: all except Axe are Backpack Items); 1-link consumed here\n"
          + _tools79_tunnel()),
         ("str", "take your choice of the following tools that are hanging from hooks on the wall:",
          "take your choice of the following tools that are hanging from hooks on the wall:\n"
          "// P2: R3(B24) source <ol> tool list printed (draft captures <p> only)\n"
          "Hammer, Pliers, Pincers, Axe (Weapon), Rope, Spike, Plane, Saw.")],
    81: [("str", T_ITEM,
          _fp("glassblower-shop/street navigation choices (dest sect186 carries the Phosphor Bomb take); legs kept"))],
    82: [_hdr(82, "Defender rank gate coded below (Elementalism+Defender leg ->199 gated; yet-to-attain ->25 kept open)"),
         _gate(199, ELEM + " and " + DEF)],
    85: [_hdr(85, "Sentinel rank gate coded below (Grand Pathsmanship+Sentinel-or-higher leg ->51 gated; yet-to-attain ->294 kept open)"),
         _gate(51, PATHMAN + " and " + SENT)],
    87: [("str", T_ITEM,
          "// P2: Gallowbrush tray use coded below (retrieve-from-pack sentence; toggle consumed at this dest)\n"
          + _erase_toggle(87, "b24_has_gallowbrush", "Potion of Gallowbrush"))],
    88: [("str", T_LINK,
          _fp("voyage-provisions hunger sentence is hosted-meal narrative (no Meal-unit txn, no record sentence); single ->138 kept"))],
    91: [("str", T_ITEM,
          "// P2: Tekaro Chalice take coded below (wish-to-take record-as-Backpack sentence, optional tunnel; silver-coin bags are flavour loot with no amount, no pouch credit)\n"
          + _tunnel_pack(91, (("b24_has_tekaro_chalice", "Tekaro Chalice"),), "Leave the Tekaro Chalice")),
         _gate(51, PATHMAN + " and " + SENT)],
    94: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          "// P2: arm wound -4 END coded below (prose lose-4 sentence; draft carried no loss code) + RNT band coded below (Grand Huntmastery+Assimilance together +3)\n"
          + _loss(4)
          + _rnt_code(94, [(GH + " and " + ASSIM, 3)], [(3, 30), (None, 218)], "GH+Assimilance+3"))],
    95: [("str", T_MEAL + T_LINK,
          _meal_comment(95, "; 1-link consumed by meal"))],
    99: [("str", T_MEAL + T_LINK,
          _meal_comment(99, "; 1-link consumed by meal; draft -8 END survivor print below"))],
    100: [("str", T_ITEM,
          _fp("weapon-staging narrative (staff-scrape / rune-aim prose, no item txn sentence); single ->44 kept"))],
    102: [("str", T_ITEM,
          _fp("boat bank/bridge navigation choices (enemy bows are scenery; no player item txn)"))],
    103: [("str", T_LINK,
          _fp("gully-slide narrative bridge only; single ->239 kept"))],
    105: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(105, [(GH, 1)], [(4, 53), (None, 112)], "GH+1"))],
    107: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(107, [(GH, 1)], [(4, 333), (None, 220)], "GH+1"))],
    110: [_hdr(110, "Fie food gift coded below (offers-food-enough-for-2-Meals sentence; P1 mech_untodoed debt emptied)"),
          ("str", "-> sect290\n",
          "// P2: +2 Meals gain coded below (Fie offers food for the road)\n" + _meal_gain(110, 2) + "-> sect290\n")],
    116: [("str", T_EVADE,
          _fp("evade-the-guards narrative branch choice (sheathe/surrender alternative; no combat evade txn in source)"))],
    119: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(119, [(GH, 2)], [(3, 41), (6, 305), (None, 254)], "GH+2"))],
    120: [("str", T_ITEM,
          "// P2: Astrology gate coded below (possess-Astrology leg ->308 gated; do-not ->231 kept open)\n"),
         _gate(308, ASTRO)],
    121: [("str", T_MEAL + T_LINK,
          _meal_comment(121, "; 1-link consumed by meal"))],
    122: [("str", T_ITEM,
          _fp("guard tinderbox candle-relight is NPC scenery (no player item txn); single ->10 kept"))],
    124: [_hdr(124, "Curing cost -2 END coded below (use-of-Discipline-costs sentence; P1 mech_untodoed/nodigit debt emptied; draft roll partition verified exact at census)"),
          ("str", "~ temp roll = roll_rnt()\n",
          "// P2: Curing -2 END coded loss below (source costs-2-ENDURANCE parenthetical)\n" + _loss(2) + "~ temp roll = roll_rnt()\n")],
    128: [("str", T_ITEM,
          "// P2: lab potions tunnel coded below (take-and-keep-any-of-these-potions record-as-Backpack sentence; leave returns to door/corridor choices)\n"
          + _tunnel_pack(128, LAB_POTIONS, "Take none of the potions")),
         ("str", "reveals four potions with which you are familiar:",
          "reveals four potions with which you are familiar:\n"
          "// P2: R3(B24) source <ol> potion descriptors printed (draft captures <p> only)\n"
          "Potion of Gallowbrush (induces sleep for 1–2 hours per dose), Graveweed Concentrate (fatal when swallowed), Potion of Mokradon (causes irreversible blindness in humans), and Potion of Volzoc (causes violent hallucinations).")],
    129: [_hdr(129, "Sentinel rank gate coded below (Grand Pathsmanship+Sentinel-or-higher leg ->51 gated; yet-to-attain ->294 kept open)"),
         _gate(51, PATHMAN + " and " + SENT)],
    130: [("str", T_EVADE,
          _fp("evade-the-serpent narrative branch choice while held by net (attack leg is the combat; no combat evade txn coded)"))],
    133: [("str", T_ITEM,
          "// P2: Kai-alchemy gate coded below (possess leg ->331 gated; do-not ->105 kept open)\n"),
         _gate(331, KAICH)],
    134: [("str", T_ITEM,
          _fp("crossbow-volley terminal narrative (enemy weapons scenery; no player item txn); -> game_over kept"))],
    136: [("str", T_LINK,
          "// P2: FP combat-continuation 1-link (Blue Vial combat exit; temp-mods/immunity markers above are P5-owned and KEPT)\n")],
    140: [("str", T_ITEM,
          "// P2: psychic-Discipline route gates coded below (Kai-surge-or-Kai-screen leg ->349 gated / neither leg ->256 gated to neither-required; vial takes are at dests)\n"),
         _gate(349, KAISURGE + " or " + KAISCREEN),
         _gate(256, "b24_has_gm(KaiSurge) == 0 and b24_has_gm(KaiScreen) == 0")],
    141: [("str", T_ITEM,
          "// P2: Defender rank gates coded below (Bardsmanship+Defender leg ->86 gated / Kai-alchemy leg ->76 gated; neither-or-yet-to-attain ->127 kept open)\n"),
         _gate(86, BARD + " and " + DEF), _gate(76, KAICH)],
    145: [("str", T_ITEM,
          _fp("arrow-whistle scenery narrative (RNT band coded below); no item txn here")),
         ("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(145, [(ASSIM, 3), (GH, 2)], [(3, 118), (6, 15), (None, 322)], "Assimilance+3 GH+2"))],
    150: [("str", T_LINK,
          "// P2: FP (draft -1 END already coded and kept -- survivor print below)\n")],
    151: [("str", T_LINK,
          _fp("cell-bar escape narrative bridge (spell-blast prose; gate/mechanics upstream, no txn here); single ->27 kept"))],
    153: [("str", T_MEAL + T_LINK,
          _meal_comment(153, "; 1-link consumed by meal; draft -3 END survivor print below"))],
    154: [("str", T_LINK,
          "// P2: FP combat-continuation 1-link (Yellow Vial combat exit; temp-mods/immunity markers above are P5-owned and KEPT)\n")],
    156: [("str", T_ITEM,
          _kai_clothes(156))],
    159: [("str", T_GOLD + T_NAV,
          "// P2: bribe gate coded below (possess-10-Gold-Crowns leg ->45 gated gold>=10; spend booked at dest sect45 hand-over sentence; insufficient-or-decline ->141 kept open)\n"),
         _gate(45, "gold >= 10")],
    162: [("str", T_MEAL + T_LINK,
          _meal_forced_comment(162, "; 1-link consumed by meal"))],
    163: [("str", T_ITEM,
          "// P2: Phosphor Bomb hurl-consume coded below (pull-bomb-and-hurl sentence, conditional erase if held) + discipline gates coded below (Kai-alchemy ->24 / Magi-magic ->277 gated; neither-or-decline ->126 kept open)\n"
          + _erase_toggle(163, "b24_has_phosphor_bomb", "Phosphor Bomb")),
         _gate(24, KAICH), _gate(277, MAGI)],
    165: [("str", T_ITEM + T_LINK,
          "// P2: Dungeon Keys take coded below (take-these-keys record-as-Special pocket sentence, optional); 1-link consumed here\n"
          + _tunnel_special(165, (("b24_has_dungeon_keys", "Dungeon Keys"),), "Leave the Dungeon Keys"))],
    166: [("str", T_ITEM,
          "// P2: Sentinel rank gate coded below (Grand Pathsmanship+Sentinel-or-higher leg ->51 gated; yet-to-attain ->294 kept open)\n"),
         _gate(51, PATHMAN + " and " + SENT)],
    169: [("str", T_ITEM,
          "// P2: Volzoc tray use coded below (retrieve-from-pack sentence; toggle consumed at this dest)\n"
          + _erase_toggle(169, "b24_has_volzoc", "Potion of Volzoc"))],
    171: [("str", T_LINK,
          _fp("lightning-dodge narrative bridge only; single ->324 kept"))],
    174: [_hdr(174, "Superior rank gates coded below (Assimilance+Superior-or-higher leg ->321 gated / Elementalism leg ->201 gated; boat legs ->117/185 kept open)"),
         _gate(321, ASSIM + " and " + SUP), _gate(201, ELEM)],
    175: [("str", T_ITEM,
          "// P2: vial possession gates coded below (Red ->182 / Blue ->136 / Yellow ->154 gated at origin; none-or-decline ->75 kept open; vial consumption and combat effects are P5)\n"),
         _gate(182, REDV), _gate(136, BLUEV), _gate(154, YELV)],
    177: [("str", T_ITEM,
          _fp("Kai Weapon sheathe/run narrative (combat-aftermath staging, no item txn); single ->164 kept"))],
    178: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(178, [(GH, 3), (GWMKAI, 2), (ANIMAL, 1)], [(3, 300), (None, 80)], "GH+3 GWM-with-KaiWeapon-type+2 Animal+1"))],
    182: [("str", T_LINK,
          "// P2: FP combat-continuation 1-link (Red Vial combat exit; temp-mods/immunity markers above are P5-owned and KEPT)\n")],
    183: [("str", T_ITEM,
          _fp("scribe-direction narrative bridge (no item txn); single ->314 kept"))],
    186: [("str", T_ITEM,
          "// P2: Phosphor Bomb take coded below (wish-to-take record-as-Backpack sentence, optional)\n"
          + _tunnel_pack(186, (("b24_has_phosphor_bomb", "Phosphor Bomb"),), "Leave the Phosphor Bomb"))],
    188: [("str", T_MEAL + T_LINK,
          _meal_comment(188, "; 1-link consumed by meal"))],
    189: [("str", T_MEAL,
          _meal_comment(189))],
    194: [("str", T_MEAL + T_LINK,
          _meal_forced_comment(194, "; 1-link consumed by meal"))],
    195: [("str", T_ITEM,
          "// P2: Graveweed tray use coded below (retrieve-from-pack sentence; toggle consumed at this dest)\n"
          + _erase_toggle(195, "b24_has_graveweed", "Graveweed Concentrate"))],
    197: [("str", T_ITEM,
          _fp("RNT-mod narrative (band coded below); no item txn here")),
         ("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(197, [(ASSIM, 3), (GH, 2)], [(2, 172), (7, 8), (None, 346)], "Assimilance+3 GH+2"))],
    202: [("str", T_ITEM,
          _fp("ladder-climb narrative bridge (no item txn); single ->100 kept"))],
    203: [("str", T_GOLD + T_ITEM,
          "// P2: bribe hand-over coded below (hand-over-the-10-Gold-Crowns erase sentence; gate gold>=10 coded at origin sect65)\n"
          + _spend(203, 10))],
    204: [_hdr(204, "Sentinel rank gate coded below (Grand Pathsmanship+Sentinel-or-higher leg ->51 gated; yet-to-attain ->294 kept open)"),
         _gate(51, PATHMAN + " and " + SENT)],
    213: [_hdr(213, "Sentinel rank gate coded below (Grand Pathsmanship+Sentinel-or-higher leg ->51 gated; yet-to-attain ->294 kept open)"),
         _gate(51, PATHMAN + " and " + SENT)],
    214: [("str", T_ITEM,
          "// P2: discipline-use gates coded below (Kai-alchemy ->130 / Magi-magic ->29 / Kai-surge ->4 / Animal-Mastery-or-Eye-of-Lhaz ->96 gated; none-or-decline ->317 kept open)\n"),
         _gate(130, KAICH), _gate(29, MAGI), _gate(4, KAISURGE),
         _gate(96, ANIMAL + " or b24_has_eye_lhaz == 1")],
    215: [("str", T_ITEM,
          _fp("Zorkaan-confrontation narrative lead-in (no item txn sentence); single ->340 kept"))],
    216: [("str", T_MEAL + T_LINK,
          _meal_comment(216, "; 1-link consumed by meal; draft -5 END survivor print below"))],
    219: [("str", T_LINK,
          _fp("tunnel-emergence narrative bridge only; single ->155 kept"))],
    220: [("str", T_MEAL + T_LINK,
          _meal_comment(220, "; 1-link consumed by meal; draft -1 END survivor print below"))],
    221: [("str", T_ITEM,
          "// P2: psychic-Discipline route gates coded below (Kai-surge-or-Kai-screen leg ->349 gated / neither leg ->256 gated to neither-required; vial takes are at dests)\n"),
         _gate(349, KAISURGE + " or " + KAISCREEN),
         _gate(256, "b24_has_gm(KaiSurge) == 0 and b24_has_gm(KaiScreen) == 0")],
    222: [_hdr(222, "zero-counts-as-10 mod coded below (in-this-instance-0-equals-10 sentence; draft silent partition corrected: roll 0 goes to the else leg)"),
          ("str", "~ temp roll = roll_rnt()\n",
          "~ temp roll = roll_rnt()\n{ roll == 0:\n    ~ roll = 10\n}\n"),
         ("str", "If the number you have picked is 3 or lower.",
          "// P2: R3(B24) dangling conditional completed (draft turn-to strip; wheelwright answers at dest sect232)\n"
          "If the number you have picked is 3 or lower, he tells you the way.")],
    224: [("str", T_LINK,
          "// P2: FP (draft -5 END already coded and kept -- survivor print below)\n"),
         ("str", "If you have survived this painful fall.",
          "// P2: R3(B24) dangling conditional completed (draft turn-to strip)\n"
          "If you have survived this painful fall, you may continue.")],
    225: [("str", T_ITEM + T_LINK,
          "// P2: Ghilev take coded below (scrape-one-dose keep-in-Backpack sentence, optional); 1-link consumed here\n"
          + _tunnel_pack(225, (("b24_has_ghilev", "Ghilev"),), "Gather no Ghilev"))],
    226: [("str", T_GOLD + T_ITEM + T_LINK,
          "// P2: rest restore coded below (rested-three-days restore-9-ENDURANCE parenthetical; draft carried no restore code) + bounty-poster gold word is flavour (no txn); 1-link consumed here\n"
          + _restore(226, 9))],
    227: [("str", T_ITEM,
          _fp("mission-briefing narrative (inner-strength wording is resolve flavour, no item/discipline txn); single ->102 kept"))],
    228: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(228, [(GH, 2)], [(3, 41), (6, 305), (None, 254)], "GH+2"))],
    230: [_hdr(230, "Fie food gift coded below (offers-food-enough-for-2-Meals sentence; P1 mech_untodoed debt emptied)"),
          ("str", "-> sect290\n",
          "// P2: +2 Meals gain coded below (Fie offers food for the road)\n" + _meal_gain(230, 2) + "-> sect290\n")],
    232: [("str", T_ITEM,
          _fp("glassblower-shop/street navigation choices (dest sect186 carries the Phosphor Bomb take); legs kept"))],
    234: [("str", T_GOLD + T_ITEM,
          _lodging_pay(234))],
    235: [("str", T_MEAL + T_LINK,
          _meal_comment(235, "; 1-link consumed by meal; draft -2 END survivor print below"))],
    237: [("str", T_ITEM,
          _shop237()),
         ("str", "+ [Leave the armoury.] **Leave the armoury.** -> sect147\n-> sect147\n",
          "+ [Leave the armoury.] **Leave the armoury.** -> sect147\n// P2: draft trailing divert removed (shop leave above is the sole sect147 edge, no double-count)\n"),
         ("str", "displays the price of his wares:",
          "displays the price of his wares:\n"
          "// P2: R3(B24) source <ol> sign price list printed (draft captures <p> only)\n"
          "Arrows 1 Gold Crown (per arrow), Daggers 3 Gold Crowns, Quarterstaves 3 Gold Crowns, Spears 5 Gold Crowns, Short Swords 6 Gold Crowns, Axes 6 Gold Crowns, Maces 6 Gold Crowns, Swords 7 Gold Crowns, Warhammers 7 Gold Crowns, Broadswords 9 Gold Crowns, Bows 10 Gold Crowns.")],
    240: [("str", T_ITEM,
          _fp("Kai Weapon raise/run narrative (staging before sect100, no item txn); single ->100 kept"))],
    243: [("str", T_ITEM + T_EVADE,
          _fp("surrender/resist/evade narrative choices (Kai Weapon unsheathe is staging, no item txn; evade branch carries no combat evade txn)"))],
    252: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(252, [(GH, 1)], [(3, 99), (8, 216), (None, 153)], "GH+1"))],
    253: [("str", T_ITEM,
          _fp("Kai Weapon unsheathe narrative (staging; arrow-hit dest narrative is sect262, spend P4 at origin); single ->340 kept"))],
    255: [("str", T_MEAL + T_LINK,
          _meal_comment(255, "; 1-link consumed by meal"))],
    256: [("str", T_ITEM + T_LINK,
          "// P2: vial takes coded below (keep-Red/Blue/Yellow record-as-Specials in tunic-pocket sentence, optional tunnel; effects via hub175 are P5); 1-link consumed here\n"
          + _tunnel_special(256, VIALS, "Keep none of the vials"))],
    258: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(258, [(ASSIM, 5), (GH, 2)], [(7, 245), (None, 278)], "Assimilance+5 GH+2"))],
    261: [("str", T_GOLD,
          _fp("hidden-gold wording is Fie-coin scenery in the looting narrative (no amount, no pouch txn)"))],
    262: [("str", T_ITEM,
          _fp("arrow-strikes-rune dest narrative (arrow spend is the P4 firing audit at origin sect56; no txn coded here)"))],
    263: [("str", T_NAV,
          "// P2: Chalice gate coded below (possess-Tekaro-Chalice leg ->335 gated; do-not-possess ->65 kept open, bribe Gold path there)\n"),
         _gate(335, CHALICE)],
    266: [("str", T_MEAL + T_LINK,
          _meal_comment(266, "; 1-link consumed by meal"))],
    270: [("str", T_NAV,
          "// P2: Chalice gate coded below (possess-Tekaro-Chalice leg ->296 gated; do-not-possess ->159 kept open, bribe Gold path there)\n"),
         _gate(296, CHALICE)],
    271: [("str", T_ITEM,
          "// P2: Ghilev tray use coded below (retrieve-from-pack sentence; toggle consumed at this dest)\n"
          + _erase_toggle(271, "b24_has_ghilev", "Ghilev"))],
    272: [("str", T_ITEM,
          _fp("ferry narrative (draft roll partition verified exact at census; horse abandonment is prose, no txn)"))],
    274: [("str", T_ITEM + T_LINK,
          "// P2: lab potions tunnel coded below (take-and-keep-any-of-these-potions record-as-Backpack sentence); 1-link consumed here\n"
          + _tunnel_pack(274, LAB_POTIONS, "Take none of the potions")),
         ("str", "reveals four potions with which you are familiar:",
          "reveals four potions with which you are familiar:\n"
          "// P2: R3(B24) source <ol> potion descriptors printed (draft captures <p> only)\n"
          "Potion of Gallowbrush (induces sleep for 1–2 hours per dose), Graveweed Concentrate (fatal when swallowed), Potion of Mokradon (causes irreversible blindness in humans), and Potion of Volzoc (causes violent hallucinations).")],
    275: [("str", T_MEAL + T_LINK,
          _meal_comment(275, "; 1-link consumed by meal; draft calf-wound -3 END survivor print below"))],
    278: [("str", T_ITEM,
          "// P2: Sentinel rank gate coded below (Grand Pathsmanship+Sentinel-or-higher leg ->51 gated; yet-to-attain ->294 kept open)\n"),
         _gate(51, PATHMAN + " and " + SENT)],
    279: [("str", T_LINK,
          _fp("cell-bar escape narrative bridge (mortar-crumble prose, no txn here); single ->27 kept"))],
    284: [("str", T_ITEM + T_LINK,
          "// P2: Backpack loss coded below as deterministic lose-1 (erase-any-single sentence; own-choice inexpressible); draft -3 END survivor print below; 1-link consumed here\n"
          + _lose_one_loud(284))],
    289: [("str", T_LINK,
          "// P2: discipline forfeit coded below (forfeit-the-use-of-one-Discipline sentence; choice tunnel)\n"
          + _forfeit(289))],
    292: [("str", T_ITEM,
          "// P2: vault keeps tunnel coded below (decide-to-keep-any alter-Chart sentence; Bowl/Mirror/Pitcher/Flute are Backpack Items per source)\n"
          + _tunnel_pack(292, (("b24_has_bowl", "Bowl"), ("b24_has_mirror", "Mirror"),
                              ("b24_has_pitcher", "Pitcher"), ("b24_has_flute", "Flute")), "Keep none of them")),
         ("str", "discover only four items that are intact and serviceable:",
          "discover only four items that are intact and serviceable:\n"
          "// P2: R3(B24) source <ol> vault list printed (draft captures <p> only)\n"
          "Bowl, Mirror, Pitcher, Flute.")],
    294: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(294, [(GN, 3), (GH, 2)], [(4, 67), (8, 284), (None, 171)], "GN+3 GH+2"))],
    296: [("str", T_GOLD + T_ITEM,
          "// P2: Chalice hand-over coded below (hand-over-the-Tekaro-Chalice erase sentence; gate coded at origin sect270; gold word in the scenery is the Chalice's own gold, no Gold Crown txn)\n"
          + _erase_toggle(296, "b24_has_tekaro_chalice", "Tekaro Chalice"))],
    302: [("str", T_MEAL + T_ITEM + T_LINK,
          _meal_comment(302, "; item FP: sergeant-farewell narrative carries no item txn; 1-link consumed by meal"))],
    303: [("str", T_ITEM,
          _fp("scribe-direction narrative bridge (no item txn); single ->314 kept"))],
    306: [("str", T_MEAL + T_LINK,
          _meal_comment(306, "; 1-link consumed by meal"))],
    307: [("str", T_LINK,
          "// P2: FP (draft -3 END already coded and kept -- survivor print below)\n")],
    309: [("str", T_LINK,
          _fp("tunnel-emergence narrative bridge only; single ->155 kept"))],
    310: [("str", T_ITEM + T_LINK,
          "// P2: Tekaro Chalice take coded below (wish-to-take record-as-Backpack sentence, optional tunnel; silver-coin bags are flavour loot with no amount, no pouch credit); 1-link consumed here\n"
          + _tunnel_pack(310, (("b24_has_tekaro_chalice", "Tekaro Chalice"),), "Leave the Tekaro Chalice"))],
    318: [("str", T_ITEM,
          _fp("ferry narrative twin (draft roll partition verified exact at census; no item txn)"))],
    319: [_hdr(319, "Grand Nexus hub gate coded below (possess-Grand-Nexus leg ->297 gated; do-not-possess ->148 kept open; P1 legs were left ungated, P2 owns gating)"),
         _gate(297, GN)],
    320: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(320, [(DAGGER_SPIKE, 1), (GN, 2)], [(3, 265), (7, 170), (None, 89)], "Dagger-or-Spike+1 GN+2"))],
    321: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _danger321())],
    323: [("str", T_ITEM,
          "// P2: Mace/Small Shovel takes coded below (take-either record sentence; tunnel)\n"
          + _tunnel_mace_shovel(323))],
    324: [("str", T_MEAL,
          _meal_comment(324)),
         _gate(36, KAICH)],
    326: [_hdr(326, "hay-loft store coded below (enough-for-2-Meals sentence; P1 mech_untodoed debt emptied)"),
          ("str", "+ [Leave the barn by way of the loading door.] **Leave the barn by way of the loading door.** -> sect133\n",
          "// P2: +2 Meals gain coded below (milk/cheese/eggs store in the hay-loft)\n" + _meal_gain(326, 2)
          + "+ [Leave the barn by way of the loading door.] **Leave the barn by way of the loading door.** -> sect133\n")],
    327: [("str", T_ITEM,
          "// P2: Mokradon tray use coded below (retrieve-from-pack sentence; toggle consumed at this dest)\n"
          + _erase_toggle(327, "b24_has_mokradon", "Potion of Mokradon"))],
    328: [("str", T_GOLD,
          _lodging_tunnel()),
         ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 8:\n    -> sect32\n- else:\n    -> sect234\n}\n",
          "// P2: draft silent roll replaced by the lodging tunnel above (source adds the offered Gold Crowns to the pick)\n")],
    330: [("str", T_GOLD,
          _fp("gold word is Vandyan's emerald-and-gold tunic scenery (no money txn)"))],
    333: [("str", T_MEAL + T_ITEM + T_LINK,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b24_require_meal; P3 print upgrades) + Backpack loss coded below as deterministic lose-1 (spear-skewers-backpack erase-the-recorded-item sentence; own-choice inexpressible); draft -3 END survivor print below; 1-link consumed here\n"
          + _lose_one_loud(333)
          + _meal_code(333))],
    334: [("str", T_LINK,
          "// P2: discipline forfeit coded below (forfeit-the-use-of-one-Discipline sentence; draft fire-damage -8 END survivor print below)\n"
          + _forfeit(334))],
    335: [("str", T_GOLD + T_ITEM,
          "// P2: Chalice hand-over coded below (hand-over-the-Tekaro-Chalice erase sentence; gate coded at origin sect263; gold word in the scenery is the Chalice's own gold, no Gold Crown txn)\n"
          + _erase_toggle(335, "b24_has_tekaro_chalice", "Tekaro Chalice"))],
    337: [("str", T_LINK,
          _fp("keep-observation narrative bridge only; single ->260 kept"))],
    338: [("str", T_ITEM,
          _fp("workshop-offer navigation choices (takes are coded at dest sect79; scroll-at-start is Hulsta's prop narrative)"))],
    339: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(339, [(PATHMAN, 3), (GH, 2), (GN, 1)], [(4, 224), (9, 307), (None, 103)], "GrandPathsmanship+3 GH+2 GN+1"))],
    340: [("str", T_NAV,
          "// P2: Phosphor Bomb gate coded below (possess leg ->163 gated; do-not-possess ->190 kept open)\n"),
         _gate(163, PHOSPHOR)],
    341: [("str", T_LINK,
          _fp("Flank-Wall directions narrative bridge only; single ->228 kept"))],
    343: [("str", T_ITEM,
          "// P2: Wristband + Battle-map forced Special records coded below (record-as-Specials sentence with source cap exception -- toggles excluded from special_count)\n"
          + _forced_special("b24_has_wristband", "Skull-Tor Wristband")
          + _forced_special("b24_has_battlemap", "Battle-map")),
         ("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(343, [(ASSIM, 1)], [(7, 14), (None, 212)], "Assimilance+1"))],
    347: [("str", T_LINK,
          _fp("cell-bar escape narrative bridge (mortar-crumble prose, no txn here); single ->27 kept"))],
    348: [("str", T_ITEM,
          _kai_clothes(348))],
    349: [("str", T_ITEM + T_LINK,
          "// P2: vial takes coded below (keep-Red/Blue/Yellow record-as-Specials in tunic-pocket sentence, optional tunnel; effects via hub175 are P5); 1-link consumed here\n"
          + _tunnel_special(349, VIALS, "Keep none of the vials"))],
    350: [("str", T_GOLD,
          _fp("Gold word is scout Gold Rain's name (no money txn)"))],
    32: [_hdr(32, "lodging refusal coded below (counts-how-few/proffered-coins sentence; counter from sect328 tunnel cleared here, no spend)"),
          ("str", "+ [Reveal that you are not an Eldenoran soldier.] **Reveal that you are not an Eldenoran soldier.** -> sect318\n",
          "// P2: lodging refusal coded below (she counts how few and refuses; offered coins stay in your pouch)\n"
          + "{ b24_lodging_gc > 0:\n"
          + "    ~ b24_lodging_gc = 0\n"
          + "    {\"\"}**Offered coins kept (she refused the lodging payment).**\n"
          + "}\n"
          + "+ [Reveal that you are not an Eldenoran soldier.] **Reveal that you are not an Eldenoran soldier.** -> sect318\n")],
    288: [_hdr(288, "zero-counts-as-10 mod coded below (in-this-instance-0-equals-10 sentence; draft silent partition corrected: roll 0 goes to the else leg)"),
          ("str", "~ temp roll = roll_rnt()\n",
          "~ temp roll = roll_rnt()\n{ roll == 0:\n    ~ roll = 10\n}\n")],
    40: [("str", T_NAV,
          "// P2: tray potion possession gates coded below (possess-and-wish-to-use legs ->87/195/327/169/271 gated to their potion toggles; none-or-decline ->31 kept open; toggles consumed at dests)\n"),
         _gate(87, "b24_has_gallowbrush == 1"), _gate(195, "b24_has_graveweed == 1"),
         _gate(327, "b24_has_mokradon == 1"), _gate(169, "b24_has_volzoc == 1"),
         _gate(271, "b24_has_ghilev == 1")],
    135: [("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+",
          _rnt_code(135, [(GN, 3), (GH, 2)], [(4, 67), (8, 284), (None, 171)], "GN+3 GH+2"))],
    208: [("str", T_LINK,
          _fp("hallway observation narrative (keys-from-pocket prose assumes the sect54/165 take; no txn here); single ->260 kept"))],
    267: [("str", T_GOLD + T_ITEM,
          _fp("10000-Gold-Crown bounty is terminal flavour (b24_pay_gold/b24_gain_gold not invoked -- no pouch txn); guard tinderbox is NPC scenery; -> END kept"))],
    280: [("str", T_NAV,
          "// P2: tray potion possession gates coded below (possess-and-wish-to-use legs ->87/195/327/169/271 gated to their potion toggles; none-or-decline ->31 kept open; toggles consumed at dests)\n"),
         _gate(87, "b24_has_gallowbrush == 1"), _gate(195, "b24_has_graveweed == 1"),
         _gate(327, "b24_has_mokradon == 1"), _gate(169, "b24_has_volzoc == 1"),
         _gate(271, "b24_has_ghilev == 1")],
}

# Survivor prints for draft-coded fixed END losses (amounts unchanged;
# print block mirrors the _loss shape, B23 P2 pattern).
SURVIVOR_LOSS = {22: 2, 43: 3, 61: 4, 67: 6, 99: 8, 150: 1, 153: 3,
                 216: 5, 220: 1, 224: 5, 235: 2, 275: 3, 284: 3,
                 307: 3, 333: 3, 334: 8}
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
    """Split long sects into pages (cut block per sid, B23 P2 pattern)."""
    targets = {1: (2,), 40: (4,), 102: (3,), 124: (7,), 226: (4,),
               227: (4,), 234: (3,), 261: (3,), 318: (4,), 348: (3,),
               350: (4, 8)}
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
                              draft_hint="run draft.py --book 24 first (then enrich_p1)")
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
    for _sid, _need in ((237, "shop237"),
                        (237, "b24_pay_gold(10)"),
                        (237, "Short Sword"),
                        (237, "Buy Sword (7 Gold Crowns)"),
                        (45, "b24_pay_gold(10)"),
                        (203, "b24_pay_gold(10)"),
                        (65, "gold >= 10"),
                        (159, "gold >= 10"),
                        (234, "b24_pay_gold(b24_lodging_gc)"),
                        (328, "lodge328"),
                        (32, "Offered coins kept"),
                        (5, "b24_is_defender()"),
                        (23, "b24_is_defender()"),
                        (141, "b24_is_defender()"),
                        (35, "b24_is_defender()"),
                        (82, "b24_is_defender()"),
                        (58, "b24_is_sentinel()"),
                        (85, "b24_is_sentinel()"),
                        (91, "b24_is_sentinel()"),
                        (129, "b24_is_sentinel()"),
                        (166, "b24_is_sentinel()"),
                        (204, "b24_is_sentinel()"),
                        (213, "b24_is_sentinel()"),
                        (278, "b24_is_sentinel()"),
                        (70, "b24_is_superior()"),
                        (174, "b24_is_superior()"),
                        (319, "GrandNexus"),
                        (321, "b24_rank_level - 5"),
                        (321, "roll321 <= 6"),
                        (128, "b24_has_graveweed = 1"),
                        (274, "b24_has_mokradon = 1"),
                        (225, "b24_has_ghilev = 1"),
                        (72, "add_laumspur(2)"),
                        (256, "b24_has_red_vial = 1"),
                        (349, "b24_has_blue_vial = 1"),
                        (54, "b24_has_dungeon_keys = 1"),
                        (91, "b24_has_tekaro_chalice = 1"),
                        (296, "b24_has_tekaro_chalice = 0"),
                        (343, "b24_has_wristband = 1"),
                        (79, "b24_has_pliers = 1"),
                        (292, "b24_has_bowl = 1"),
                        (156, "b24_has_kai_clothes = 1"),
                        (186, "b24_has_phosphor_bomb = 1"),
                        (340, "b24_has_phosphor_bomb == 1"),
                        (71, "add_weapon(Mace)"),
                        (40, "b24_has_gallowbrush == 1"),
                        (87, "b24_has_gallowbrush = 0"),
                        (175, "b24_has_red_vial == 1"),
                        (120, "b24_has_astrology == 1"),
                        (13, "b24_require_meal_forced()"),
                        (37, "b24_require_meal()"),
                        (49, "add_meals_partial(2)"),
                        (326, "add_meals_partial(2)"),
                        (124, "lw_end = lw_end - 2"),
                        (226, "lw_end + 9"),
                        (3, "roll3"),
                        (62, "roll == 1"),
                        (222, "roll = 10"),
                        (288, "roll = 10"),
                        (178, "b24_gwm_with_kai_type()"),
                        (320, "b24_has_spike == 1"),
                        (61, "forfeit61"),
                        (289, "forfeit289"),
                        (334, "forfeit334")):
        if _need not in _tables.get(_sid, ""):
            errors.append(f"sect{_sid} P2 gate missing ({_need})")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p2: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (B23 pattern): in-pipeline p2 sees the P5-owned
    # TODOs; a final-chunk standalone rerun sees fewer/0.
    _deferred = {"immunity": 11, "temp-mods": 7}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"P2 TODO remaining {dict(sorted(counts.items()))} (want only deferred immunity11/temp-mods7, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
