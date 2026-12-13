#!/usr/bin/env python3
"""P2 gates/takes/loot/meals/RNT enrichment for Book 27 draft (idempotent).

Re-derived for B27 from B27 source maintext + frontmatter (Dec 11;
see decisions.log p2-*). B25/B26 P2 method mirrored (TODO->comment/
code at the TODO anchor, visibility gates with open fallback kept,
deterministic losses, survivor prints, readability splits); every
sect number, amount and band below is B27-censused from Materials
XHTML maintext (27v sect files + equipmnt/gamerulz/levels/discplnz/
imprvdsc), never copied from a predecessor. B27 census highlights:
no in-source shop exists (sects80/311 are free-loot + Ren->GC
conversion points, ruling B coded as gain/pay legs: robe prices
sects2/181/258/343, bridge toll sects159/133/241/280, inn stabling
sects149/273 deferred-narrative FP); 1-link sects carry no printed
possession gate (all 93 coded FP or consumed by a transaction);
discipline/rank/item gates sit on the multi-choice wish legs
(coded below per printed condition, Bow legs kept open for P4,
Magnara gate sect106 coded on b27_kai_weapon); forced GH-exempt
meals x8 (sects20/27/31/128/291/314/322/327, all -3 starve);
deterministic restore sect155; Claw template sects46/122/248/323
(Kai Weapon bonus penalty state for P5, no stacking possible);
RNT bands+mods for all 60 sects (22 draft rolls verified bare
except rank mods sects51/266; 38 hand coded; parity sects64/293
rebuilt; END-word mods are roll modifiers, not END losses, so
all 60 classify silent/boring -- no interesting RNT, no mix
skip needed at census); readability splits sects1/225. Clears
R1 label sweep in _r1_rename_pass (R1 review: gated [Use it.] x49
named after their gate discipline, bare [Do not.] x14 + possess
complements x5 sibling-derived, Nor-a-Bow compounds x3 explicit;
ungated bow wish legs untouched for P4). Clears every P2-owned
TODO category; deferred to P5: immunity 4 +
temp-mods 3 + evade-deferred 1 (sect347). Bow legs (sects32/223
->312, 239->115, 271->23, 245/304->317) are P4-owned and kept
open here. Wizard-created state (grand_master, b27_gwm, Kai
Weapon + type, Bow/Arrows/Quiver, Rope toggle, pouch, rank
level) is read here and written by P3. Requires book27/rules.ink
P2(B27) additions. Bare **bold**; the fix_bold_cond pass guards
later. Idempotent: knots with // P2: skipped (explicit); split
skips on // P2: split long. Fails loudly (exit 1) if a pattern
is missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths, read_text, write_text, split_knots
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK27 = HERE.parent
FULL = BOOK27 / "build" / "full"
CHUNKS = book_paths(BOOK27).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"

T_ITEM = "// TODO(mech-item)\n"
T_GOLD = "// TODO(mech-gold)\n"
T_MEAL = "// TODO(mech-meal)\n"
T_LINK = "// TODO(1-link-other)\n"
T_HAND = "// TODO(hand-rnt)\n"
T_NAV = "// TODO(nav-mech)\n"

GH = "b27_has_gm(GrandHuntmastery) == 1"
GP = "b27_has_gm(GrandPathsmanship) == 1"
ANIMAL = "b27_has_gm(AnimalMastery) == 1"
ASSIM = "b27_has_gm(Assimilance) == 1"
KAICH = "b27_has_gm(KaiAlchemy) == 1"
MAGI = "b27_has_gm(MagiMagic) == 1"
KAISURGE = "b27_has_gm(KaiSurge) == 1"
KAISCREEN = "b27_has_gm(KaiScreen) == 1"
HERB = "b27_has_gm(Herbmastery) == 1"
DELIV = "b27_has_gm(Deliverance) == 1"
ASTRO = "b27_has_gm(Astrology) == 1"
BARD = "b27_has_gm(Bardsmanship) == 1"
ELEM = "b27_has_gm(Elementalism) == 1"
GNEX = "b27_has_gm(GrandNexus) == 1"
TELE = "b27_has_gm(Telegnosis) == 1"
GWBOW = "b27_gwm_bow() == 1"
SUP = "b27_is_superior() == 1"
SEN = "b27_is_sentinel() == 1"
DEF = "b27_is_defender() == 1"
GUA = "b27_is_guardian() == 1"
SUNLORD = "b27_is_sun_lord() == 1"
REDKEY = "b27_has_red_key == 1"
POGHLAM = "b27_has_poghlam == 1"
TIGER = "b27_has_tiger_ring == 1"
TALISMAN = "b27_has_gold_talisman == 1"
ANIMAL_OR_EYE = ANIMAL + " or b27_has_eye_of_lhaz == 1"
MAGNARA = 'b27_kai_weapon == "Magnara"'


def _meal_code(sid):
    t = "ate%d" % sid
    return ("~ temp %s = b27_require_meal()\n" % t
            + "{ %s == 2:\n" % t
            + "    {\"\"}**Hunted a meal (Grand Huntmastery).**\n"
            + "}\n"
            + "{ %s == 1:\n" % t
            + "    {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ %s == 0:\n" % t
            + "    {\"\"}**Starved. Lost {b27_last_starve} END. (END: {lw_end})**\n"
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


def _restore_code(sid, n):
    return ("~ temp rh%d = lw_end + %d\n" % (sid, n)
            + "{ rh%d > lw_end_max:\n" % sid
            + "    ~ rh%d = lw_end_max\n" % sid
            + "}\n"
            + "~ temp rhd%d = rh%d - lw_end\n" % (sid, sid)
            + "~ lw_end = rh%d\n" % sid
            + "{ rhd%d > 0:\n" % sid
            + "    {\"\"}**Restored {rhd%d} ENDURANCE. (END: {lw_end})**\n" % sid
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


def _pay_code(sid, n):
    return ("~ temp paid%d = b27_pay_gold(%d)\n" % (sid, n)
            + "{\"\"}**Paid {paid%d} Gold Crown(s). Pouch: {gold}/50 Gold Crowns.**\n" % sid)


def _pay_robe_code(sid):
    return ("~ temp paid%d = b27_pay_gold(b27_robe_price)\n" % sid
            + "{\"\"}**Paid {paid%d} Gold Crowns (robe price). Pouch: {gold}/50 Gold Crowns.**\n" % sid)


def _lose_last_loud(sid, suf=""):
    return ("~ temp gotl%d%s = b27_lose_last_pack_item()\n" % (sid, suf)
            + "{ gotl%d%s == 1:\n" % (sid, suf)
            + "    {\"\"}**Lost {b27_lost_item} (Backpack).**\n"
            + "}\n"
            + "{ gotl%d%s == 0:\n" % (sid, suf)
            + "    {\"\"}**No Backpack items to lose.**\n"
            + "}\n")


def _lose_weapon_loud(sid):
    return ("~ temp gotw%d = b27_lose_one_weapon()\n" % sid
            + "{ gotw%d == 1:\n" % sid
            + "    {\"\"}**Lost {b27_lost_item} (Weapon).**\n"
            + "}\n"
            + "{ gotw%d == 0:\n" % sid
            + "    {\"\"}**No Weapon to lose.**\n"
            + "}\n")


def _erase_all_code(sid):
    return ("// P2: erase-all-Backpack coded below (source must-now-erase-everything sentence; loop over the deterministic lose pool with loud per-item prints)\n"
            + "- (erase%d)\n" % sid
            + "{ b27_has_losable_pack_item() == 1:\n"
            + "    ~ temp eg%d = b27_lose_last_pack_item()\n" % sid
            + "    **Lost {b27_lost_item} (Backpack).**\n"
            + "    -> erase%d\n" % sid
            + "}\n")


def _record_special(sid, tag, var, label):
    ok = "ok%d%s" % (sid, tag)
    disc = "disc%d%s" % (sid, tag)
    return ("{ %s == 0:\n" % var
            + "    ~ temp %s = 0\n" % ok
            + "    { b27_special_count() < 12:\n"
            + "        ~ %s = 1\n" % ok
            + "    }\n"
            + "    { b27_special_count() >= 12:\n"
            + "        ~ temp %s = b27_lose_one_special()\n" % disc
            + "        { %s == 1:\n" % disc
            + "            ~ %s = 1\n" % ok
            + "            {\"\"}**Discarded {b27_lost_item} (Special Item) in favour of the %s.**\n" % label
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


def _claw_code(sid, n):
    return ("// P2: Claw Kai Weapon penalty coded below (permanent reduction of %d to the Kai Weapon COMBAT SKILL bonus; state setter for the P5 combat reader; draft END loss kept); 1-link consumed here\n" % n
            + "~ b27_claw_kai_penalty = %d\n" % n
            + "{\"\"}**Kai Weapon bonus permanently reduced by %d.**\n" % n)


def _pack_cond(var):
    return "has_backpack == 1 and pack_used() < pack_cap and %s == 0" % var


def _rnt_code(sid, mods, bands, note, rank_baseline=None):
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
    if rank_baseline is not None:
        out += ("{ b27_rank_level > %d:\n" % rank_baseline
                + "    ~ roll%d = roll%d + (b27_rank_level - %d)\n" % (sid, sid, rank_baseline)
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


def _rnt_rank(sid, baseline, bands, note):
    return _rnt_code(sid, [], bands,
                     "%s; +1 per rank level above %d" % (note, baseline),
                     rank_baseline=baseline)


def _parity_code(sid, even_tgt, odd_tgt):
    out = ("// P2: parity RNT coded below (even/odd branches, silent roll; no END loss at this sect)\n"
           + "~ temp roll%d = roll_rnt()\n" % sid
           + "{\n"
           + "- (roll%d == 0 or roll%d == 2 or roll%d == 4 or roll%d == 6 or roll%d == 8):\n"
             % (sid, sid, sid, sid, sid)
           + "    -> sect%d\n" % even_tgt
           + "- else:\n"
           + "    -> sect%d\n" % odd_tgt
           + "}\n")
    return out


def _hand_rnt(sid, code):
    return ("regex", r"// TODO\(hand-rnt\)\n(?:\+ [^\n]*\n)+", code)


# R5/tunnel-sweep (book27) CRASH FIX: leave branches in _tunnel_pack/
# _tunnel_dose/_tunnel80/_tunnel311 formerly ended ->-> (bare tunnel
# return) in sect knots entered by normal divert (no tunnel frame) --
# inkcpp_cl pop_frame crash (B21 R2/B29 R5 class). Branches now fall
# through their dash gather to the continuation below. No affected sect
# is tunnel-called and no stitch sits below these gathers.
def _tunnel_pack(sid, pairs, leave_label="Take nothing more and leave"):
    out = "// P2: take tunnel coded below (optional record sentence; pack-space gated; leave returns to knot flow)\n"
    out += "- (take%d)\n" % sid
    for var, label in pairs:
        out += ("+ { %s } [Take %s.] **Take %s.** ->\n" % (_pack_cond(var), label, label)
                + "    ~ %s = 1\n" % var
                + "    **Took %s (Backpack Item).**\n" % label
                + "    -> take%d\n" % sid)
    out += ("+ [%s.] **%s.** ->\n" % (leave_label, leave_label)
            + "-\n")
    return out


def _tunnel_dose(sid, var, label, article_label):
    out = ("// P2: dose pick coded below (wish-to-pick sentence; 1 dose, 1 pack slot while held)\n"
           + "- (take%d)\n" % sid)
    out += ("+ { has_backpack == 1 and pack_used() < pack_cap and %s == 0 } [Pick the %s (1 dose).] **Pick the %s (1 dose).** ->\n"
            % (var, article_label, article_label)
            + "    ~ %s = 1\n" % var
            + "    **Picked %s (%s dose).**\n" % (label, label)
            + "    -> take%d\n" % sid)
    out += ("+ [Pick nothing and leave.] **Pick nothing and leave.** ->\n"
            + "-\n")
    return out


_LOSE_POOL = (("b27_has_red_key", "Red Key"),
              ("b27_has_poghlam", "Poghlam"),
              ("b27_has_rope", "Rope"),
              ("b27_has_flute", "Flute"))


# R5/tunnel-sweep (book27) CRASH FIX: the {lost_count>=3} conditional and
# the lose-no-more exit formerly ended ->-> (tunnel return) -- plain
# deletion of the conditional would fall through to the lose choices and
# allow losing >3 items, so it now diverts to lose72_done (the former
# unnamed dash-continuation gather, now named; lose-no-more falls through
# it). Sect72 is entered by normal divert (no tunnel frame): bare ->->
# popped an empty frame stack (B21 R2/B29 R5 class).
def _tunnel_lose72():
    sid = 72
    out = ("// P2: Claw loss + choice erase coded below (source must-erase sentence: Claw of Naar plus any 3 Backpack Items of your choosing; forced tunnel, leave gated on pool-empty)\n"
           + "~ temp was72 = b27_has_claw_of_naar\n"
           + "{ was72 == 1:\n"
           + "    ~ b27_has_claw_of_naar = 0\n"
           + "    {\"\"}**Lost Claw of Naar (Special Item).**\n"
           + "}\n"
           + "{ was72 == 0:\n"
           + "    {\"\"}**Claw of Naar not held.**\n"
           + "}\n"
           + "~ b27_lost_count = 0\n"
           + "- (lose72)\n"
           + "{ b27_lost_count >= 3:\n"
           + "    -> lose72_done\n"
           + "}\n")
    for var, label in _LOSE_POOL:
        out += ("+ { %s == 1 } [Lose the %s.] **Lose the %s.** ->\n" % (var, label, label)
                + "    ~ %s = 0\n" % var
                + "    ~ b27_lost_count = b27_lost_count + 1\n"
                + "    **Lost %s (Backpack).**\n" % label
                + "    -> lose72\n")
    out += ("+ { b27_laumspur_potions > 0 } [Lose the Potions of Laumspur.] **Lose the Potions of Laumspur.** ->\n"
            + "    ~ b27_laumspur_potions = 0\n"
            + "    ~ b27_lost_count = b27_lost_count + 1\n"
            + "    **Lost Potions of Laumspur (Backpack).**\n"
            + "    -> lose72\n")
    out += ("+ { b27_klorva_doses > 0 } [Lose the Klorva.] **Lose the Klorva.** ->\n"
            + "    ~ b27_klorva_doses = 0\n"
            + "    ~ b27_lost_count = b27_lost_count + 1\n"
            + "    **Lost Klorva (Backpack).**\n"
            + "    -> lose72\n")
    out += ("+ { b27_omaldro_doses > 0 } [Lose the Omaldro.] **Lose the Omaldro.** ->\n"
            + "    ~ b27_omaldro_doses = 0\n"
            + "    ~ b27_omaldro_active = 0\n"
            + "    ~ b27_lost_count = b27_lost_count + 1\n"
            + "    **Lost Omaldro (Backpack).**\n"
            + "    -> lose72\n")
    out += ("+ { LIST_COUNT(pack) > 0 } [Lose a Backpack Item.] **Lose a Backpack Item.** ->\n"
            + "    ~ temp gl72 = remove_one_pack_item()\n"
            + "    ~ b27_lost_count = b27_lost_count + 1\n"
            + "    **Lost Backpack Item.**\n"
            + "    -> lose72\n")
    out += ("+ { meals > 0 } [Lose a Meal.] **Lose a Meal.** ->\n"
            + "    ~ meals = meals - 1\n"
            + "    ~ b27_lost_count = b27_lost_count + 1\n"
            + "    **Lost Meal (Backpack).**\n"
            + "    -> lose72\n")
    out += ("+ { b27_has_losable_pack_item() == 0 } [Lose no more items.] **Lose no more items.** ->\n"
            + "- (lose72_done)\n")
    return out


def _tunnel80():
    out = ("// P2: guards' pockets loot coded below (search-finds list; Mirror/Comb are flavour loot with no mechanical use in source -- no txn coded for those two; Ren 50 taken as 5 GC per ruling B; visibility-paged: page0 weapons+gold 5 visible / page1 pack+special+meals 5 visible)\n"
           + "~ b27_loot80_page = 0\n"
           + "- (take80)\n")
    for tok, label in (("Dagger", "Dagger"), ("Sword", "Sword"), ("Spear", "Spear")):
        out += ("+ { b27_loot80_page == 0 and weapons ? %s == 0 and b27_weapons_total() < 2 } [Take %s.] **Take %s.** ->\n"
                % (tok, label, label)
                + "    ~ add_weapon(%s)\n" % tok
                + "    **Took %s (Weapon). Weapons: {weapons}.**\n" % label
                + "    -> take80\n")
    out += ("+ { b27_loot80_page == 0 and b27_took80_gc == 0 and gold < 50 } [Take 50 Ren (5 Gold Crowns).] **Take 50 Ren (5 Gold Crowns).** ->\n"
            + "    ~ b27_took80_gc = 1\n"
            + "    ~ temp gc80 = b27_gain_gold(5)\n"
            + "    **Took {gc80} Gold Crowns (50 Ren). Pouch: {gold}/50 Gold Crowns.**\n"
            + "    -> take80\n")
    out += ("+ { %s } [Take the Rope.] **Take the Rope.** ->\n" % ("b27_loot80_page == 0 and " + _pack_cond("b27_has_rope"))
            .replace("b27_loot80_page == 0 and ", "b27_loot80_page == 1 and ")
            + "    ~ b27_has_rope = 1\n"
            + "    **Took Rope (Backpack Item).**\n"
            + "    -> take80\n")
    out += ("+ { b27_loot80_page == 1 and b27_has_gold_talisman == 0 } [Take the Gold Talisman.] **Take the Gold Talisman.** ->\n"
            + "    ~ b27_has_gold_talisman = 1\n"
            + "    **Took Gold Talisman (Special Item).**\n"
            + "    -> take80\n")
    out += ("+ { b27_loot80_page == 1 and b27_took80_meals == 0 and pack_used() < pack_cap } [Take food for 2 Meals.] **Take food for 2 Meals.** ->\n"
            + "    ~ b27_took80_meals = 1\n"
            + "    ~ temp mg80 = add_meals_partial(2)\n"
            + "    **Gained {mg80} Meals. Meals: {meals}.**\n"
            + "    -> take80\n")
    out += ("+ { b27_loot80_page == 0 } [Turn the page.] **Turn the page.** ->\n"
            + "    ~ b27_loot80_page = 1\n"
            + "    -> take80\n")
    out += ("+ { b27_loot80_page == 1 } [Turn back a page.] **Turn back a page.** ->\n"
            + "    ~ b27_loot80_page = 0\n"
            + "    -> take80\n")
    out += ("+ [Take nothing more and leave.] **Take nothing more and leave.** ->\n"
            + "-\n")
    return out


def _tunnel311():
    out = ("// P2: chamber loot coded below (keep-any-of-the-above sentence; Bar of Soap is flavour loot with no mechanical use in source -- no txn coded; Ren 100 taken as 10 GC per ruling B; 5 Arrows gained without a Quiver (none in list); visibility-paged: page0 weapons 6 visible / page1 doses+meals+arrows+gold 6 visible)\n"
           + "~ b27_loot311_page = 0\n"
           + "- (take311)\n")
    for tok, label in (("Dagger", "Dagger"), ("Axe", "Axe"), ("Sword", "Sword")):
        out += ("+ { b27_loot311_page == 0 and weapons ? %s == 0 and b27_weapons_total() < 2 } [Take %s.] **Take %s.** ->\n"
                % (tok, label, label)
                + "    ~ add_weapon(%s)\n" % tok
                + "    **Took %s (Weapon). Weapons: {weapons}.**\n" % label
                + "    -> take311\n")
    out += ("+ { b27_loot311_page == 0 and b27_has_bow == 0 and b27_weapons_total() < 2 } [Take Bow.] **Take Bow.** ->\n"
            + "    ~ b27_has_bow = 1\n"
            + "    **Took Bow (Weapon).**\n"
            + "    -> take311\n")
    out += ("+ { b27_loot311_page == 1 and b27_took311_laumspur == 0 and (b27_laumspur_potions > 0 or pack_used() < pack_cap) } [Take the 3 Laumspur doses.] **Take the 3 Laumspur doses.** ->\n"
            + "    ~ b27_took311_laumspur = 1\n"
            + "    ~ b27_laumspur_potions = b27_laumspur_potions + 3\n"
            + "    **Took 3 Laumspur doses. Laumspur doses: {b27_laumspur_potions}.**\n"
            + "    -> take311\n")
    out += ("+ { b27_loot311_page == 1 and b27_took311_meals == 0 and pack_used() < pack_cap } [Take food for 3 Meals.] **Take food for 3 Meals.** ->\n"
            + "    ~ b27_took311_meals = 1\n"
            + "    ~ temp mg311 = add_meals_partial(3)\n"
            + "    **Gained {mg311} Meals. Meals: {meals}.**\n"
            + "    -> take311\n")
    out += ("+ { b27_loot311_page == 1 and b27_took311_arrows == 0 } [Take 5 Arrows.] **Take 5 Arrows.** ->\n"
            + "    ~ b27_took311_arrows = 1\n"
            + "    ~ b27_arrows = b27_arrows + 5\n"
            + "    **Took 5 Arrows. Arrows: {b27_arrows}.**\n"
            + "    -> take311\n")
    out += ("+ { b27_loot311_page == 1 and b27_took311_gc == 0 and gold < 50 } [Take 100 Ren (10 Gold Crowns).] **Take 100 Ren (10 Gold Crowns).** ->\n"
            + "    ~ b27_took311_gc = 1\n"
            + "    ~ temp gc311 = b27_gain_gold(10)\n"
            + "    **Took {gc311} Gold Crowns (100 Ren). Pouch: {gold}/50 Gold Crowns.**\n"
            + "    -> take311\n")
    out += ("+ { b27_loot311_page == 0 } [Turn the page.] **Turn the page.** ->\n"
            + "    ~ b27_loot311_page = 1\n"
            + "    -> take311\n")
    out += ("+ { b27_loot311_page == 1 } [Turn back a page.] **Turn back a page.** ->\n"
            + "    ~ b27_loot311_page = 0\n"
            + "    -> take311\n")
    out += ("+ [Take nothing more and leave.] **Take nothing more and leave.** ->\n"
            + "-\n")
    return out


def _robe_afford_line(old_line, cond, price, tgt):
    text = old_line[2:] if old_line.startswith("+ ") else old_line
    return ("+ { %s } %s ->\n" % (cond, text)
            + "    ~ b27_robe_price = %d\n" % price
            + "    -> sect%d\n" % tgt)


def _poghlam_drink(sid):
    return ("// P2: Poghlam drink coded below (down-the-powder restore-4 sentence; consumed, gate sect117 guarantees possession on the reachable route)\n"
            + "~ temp wasp%d = b27_has_poghlam\n" % sid
            + "{ wasp%d == 1:\n" % sid
            + "    ~ b27_has_poghlam = 0\n"
            + _restore_code(sid, 4)
            + "{ rhd%d == 0:\n" % sid
            + "    {\"\"}**Drank Poghlam. No ENDURANCE restored. (END: {lw_end})**\n"
            + "}\n"
            + "}\n"
            + "{ wasp%d == 0:\n" % sid
            + "    {\"\"}**No Poghlam to drink.**\n"
            + "}\n")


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
    1: [("str", T_LINK, _fp("opening Cloud-dancer narrative bridge (no txn); single forward exit kept; readability split below"))],
    2: [("str", T_GOLD + T_NAV, "// P2: robe price gate coded below (afford leg ->218 gated gold>=15 with price 15 set on the leg, paid at sect218; insufficient ->83 kept open)\n"),
        ("str", "+ [Can afford to pay the trader's price.] **Can afford to pay the trader's price.** -> sect218\n",
         _robe_afford_line("+ [Can afford to pay the trader's price.] **Can afford to pay the trader's price.**", "gold >= 15", 15, 218))],
    5: [("str", T_ITEM + T_LINK, _poghlam_drink(5) + "// P2: 1-link consumed here (Poghlam drink above)\n")],
    9: [("str", T_ITEM + T_LINK, _erase_all_code(9) + "// P2: 1-link consumed here (erase-all above; draft -2 END kept)\n")],
    20: [("str", T_MEAL + T_LINK, "// P2: forced meal coded below (GH-exempt eat-or-lose-3 sentence); 1-link consumed here\n" + _meal_code(20))],
    27: [("str", T_MEAL + T_LINK, "// P2: forced meal coded below (GH-exempt eat-or-lose-3 sentence); 1-link consumed here\n" + _meal_code(27))],
    31: [("str", T_MEAL + T_LINK, "// P2: forced meal coded below (GH-exempt eat-or-lose-3 sentence; draft -2 END coded BEFORE meal per R2 source order: lose-2 sentence precedes meal sentence); 1-link consumed here\n" + "~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n" + _meal_code(31)),
         ("str", "To continue.\n~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect59\n", "To continue.\n-> sect59\n")],
    45: [("str", T_GOLD + T_ITEM, "// P2: robe trade coded below (1 Weapon + 3 Gold Crowns + 1 Backpack Item sentence; deterministic lose pools, loud)\n"
         + _lose_weapon_loud(45) + _pay_code(45, 3) + _lose_last_loud(45))],
    46: [("str", T_LINK, _claw_code(46, 2))],
    48: [("str", T_ITEM + T_LINK, _erase_all_code(48) + "// P2: 1-link consumed here (erase-all above; draft -2 END kept)\n")],
    51: [("str", "~ temp roll = roll_rnt()\n",
          "// P2: RNT rank mod coded below (draft silent bands kept; +1 per Kai rank level above Grand Master Superior, source rank-mod sentence)\n"
          + "~ temp roll = roll_rnt()\n"
          + "{ b27_rank_level > 6:\n"
          + "    ~ roll = roll + (b27_rank_level - 6)\n"
          + "}\n")],
    52: [("str", T_ITEM + T_LINK,
          "// P2: second-Backpack-item loss coded below (erase-second-recorded sentence; fixed precedence walk per rules helper; R2: no sole-item fallback -- no second item means nothing erased; draft -2 END kept); 1-link consumed here\n"
          + "~ temp got52 = b27_lose_second_pack_item()\n"
          + "{ got52 == 1:\n"
          + "    {\"\"}**Lost {b27_lost_item} (Backpack).**\n"
          + "}\n"
          + "{ got52 == 0:\n"
          + "    {\"\"}**No second Backpack item to lose.**\n"
          + "}\n")],
    72: [_hdr(72, "item losses coded below (Claw erase + any-3 choice tunnel at the mech-item anchor; draft silent RNT bands verified bare partition-exact)"),
         ("str", T_ITEM, _tunnel_lose72())],
    76: [("str", T_ITEM + T_LINK, _tunnel_pack(76, (("b27_has_poghlam", "Poghlam"), ("b27_has_red_key", "Red Key"))) + "// P2: 1-link consumed here (take tunnel above)\n")],
    80: [("str", T_GOLD + T_ITEM + T_LINK, _tunnel80() + "// P2: 1-link consumed here (loot tunnel above)\n")],
    83: [("str", T_GOLD + T_ITEM, "// P2: robe trade coded below (1 Weapon + 4 Gold Crowns + 1 Backpack Item sentence; deterministic lose pools, loud)\n"
         + _lose_weapon_loud(83) + _pay_code(83, 4) + _lose_last_loud(83))],
    86: [("str", T_ITEM + T_NAV, "// P2: Red Key gate coded below (possess leg ->166 gated; do-not-possess ->226 kept open)\n"),
         _gate(166, REDKEY)],
    87: [("str", T_GOLD, _fp("Gold Talisman name keyword (show-item narrative via the sect207 gate; no pouch txn)"))],
    100: [("str", T_ITEM, "// P2: Animal Mastery gate coded below (possess leg ->224 gated; do-not ->97 combat kept open)\n"),
          _gate(224, ANIMAL)],
    103: [("str", T_ITEM, "// P2: Claw+Compass records coded below (record-as-Special sentence; discard two in their favour if at the 12 maximum, coded one discard per record)\n"
          + _record_special(103, "a", "b27_has_siyenese_compass", "Siyenese Compass")
          + _record_special(103, "b", "b27_has_claw_of_naar", "Claw of Naar")),
         _gate(205, HERB)],
    106: [("str", T_NAV, "// P2: Magnara gate coded below (possess leg ->325 gated on the named Kai Weapon; do-not ->154 kept open; draft -2 END kept)\n"),
          _gate(325, MAGNARA)],
    117: [("str", T_NAV, "// P2: Poghlam gate coded below (possess leg ->175 gated; do-not-possess ->285 kept open)\n"),
          _gate(175, POGHLAM)],
    112: [("str", T_GOLD, _fp("gold-word keyword in RNT sect narrative (no pouch txn in source); draft silent RNT bands verified bare partition-exact"))],
    118: [("str", T_GOLD, _fp("shop-front scenery narrative on the city avenue (no buy/sell txn in source; inn choice legs kept open)"))],
    120: [("str", T_ITEM + T_LINK,
          "// P2: Tiger Ring forced record coded below (record-as-Special sentence, CAP-EXEMPT per print -- no discard); 1-link consumed here\n"
          + "{ b27_has_tiger_ring == 0:\n"
          + "    ~ b27_has_tiger_ring = 1\n"
          + "    {\"\"}**Recorded Tiger Ring (Special Item).**\n"
          + "}\n")],
    122: [("str", T_LINK, _claw_code(122, 1))],
    128: [("str", T_MEAL + T_ITEM + T_LINK, "// P2: forced meal coded below (GH-exempt eat-or-lose-3 sentence; mech-item keyword is the meal sentence itself -- no separate item txn); 1-link consumed here\n" + _meal_code(128))],
    131: [("str", T_LINK,
          "// P2: Arrows half-loss coded below (erase half the Arrows carried, rounded up; draft -2 END kept); 1-link consumed here\n"
          + "{ b27_arrows > 0:\n"
          + "    ~ temp lost131 = (b27_arrows + 1) / 2\n"
          + "    ~ b27_arrows = b27_arrows - lost131\n"
          + "    {\"\"}**Lost {lost131} Arrows. Arrows: {b27_arrows}.**\n"
          + "}\n"
          + "{ b27_arrows == 0:\n"
          + "    {\"\"}**No Arrows to lose.**\n"
          + "}\n")],
    133: [("str", T_GOLD, "// P2: bridge toll (GC leg) coded below (pay-the-toll sentence on entry, equivalent 20 Ren = 2 GC per ruling B; further-2 leg ->280 gated gold>=2 (R2), paid at sect280)\n"
          + _pay_code(133, 2)),
         _gate(280, "gold >= 2")],
    141: [("str", T_ITEM, _fp("confiscation narrative at the dungeon terminal (game-over route; no inventory state change coded)"))],
    159: [_hdr(159, "bridge toll gates coded below (Ren leg ->241 and GC leg ->133 both gated gold>=2 per ruling B conversion, paid 2 GC at destinations; cannot-pay ->297 combat kept open)"),
         _gate(241, "gold >= 2"), _gate(133, "gold >= 2")],
    166: [("str", T_ITEM + T_LINK, "// P2: FP no txn (Red Key use narrated; source states no erase -- retained after use per source-literal ruling); 1-link consumed here\n")],
    175: [("str", T_ITEM + T_LINK, _poghlam_drink(175) + "// P2: 1-link consumed here (Poghlam drink above)\n")],
    181: [("str", T_GOLD + T_NAV, "// P2: robe price gate coded below (afford leg ->286 gated gold>=12 with price 12 set on the leg, paid at sect286; insufficient ->45 kept open)\n"),
         ("str", "+ [Can afford to pay the man's price.] **Can afford to pay the man's price.** -> sect286\n",
          _robe_afford_line("+ [Can afford to pay the man's price.] **Can afford to pay the man's price.**", "gold >= 12", 12, 286))],
    197: [("str", T_ITEM, "// P2: Kai-alchemy gate coded below (possess leg ->120 gated; choose-not ->15 kept open)\n"),
          _gate(120, KAICH)],
    205: [("str", T_ITEM + T_LINK, _tunnel_dose(205, "b27_klorva_doses", "Klorva", "Klorva leaves") + "// P2: 1-link consumed here (dose pick above)\n")],
    207: [("str", T_NAV, "// P2: item gates coded below (Tiger Ring leg ->320 gated / Gold Talisman leg ->87 gated; neither ->55 kept open)\n"),
          _gate(320, TIGER), _gate(87, TALISMAN)],
    218: [("str", T_GOLD + T_ITEM, "// P2: robe full-price payment coded below (hand-over-the-Gold-Crowns sentence; amount set on the sect2 afford leg)\n"
          + _pay_robe_code(218))],
    224: [("str", T_ITEM, _fp("rangers' rope narrative (NPC rope; no player item txn; rank RNT coded below)")),
         _hand_rnt(224, _rnt_rank(224, 9, [(6, 315), (None, 276)], "rank-above-Guardian"))],
    225: [("str", T_ITEM + T_LINK, _fp("rangers' provisions narrative (food dropped by Lord Rimoah's crew to the rangers; player Meal/item delta 0 as printed)") + _fp("single forward exit kept; readability split below"))],
    228: [("str", T_ITEM, "// P2: Claw+Compass records coded below (record-as-Special sentence; discard two in their favour if at the 12 maximum, coded one discard per record)\n"
          + _record_special(228, "a", "b27_has_siyenese_compass", "Siyenese Compass")
          + _record_special(228, "b", "b27_has_claw_of_naar", "Claw of Naar")),
         _gate(305, HERB)],
    241: [("str", "-> sect272\n", "// P2: bridge toll (Ren leg) coded below (hand-the-money sentence; 20 Ren converted to 2 GC per ruling B)\n" + _pay_code(241, 2) + "-> sect272\n")],
    246: [("str", T_ITEM, "// P2: Claw restore coded below (restore-as-Special sentence; discard one in its favour if at the 12 maximum)\n"
          + _record_special(246, "c", "b27_has_claw_of_naar", "Claw of Naar"))],
    248: [("str", T_LINK, _claw_code(248, 1))],
    258: [("str", T_GOLD + T_NAV, "// P2: robe price gate coded below (afford leg ->286 gated gold>=12 with price 12 set on the leg, paid at sect286; insufficient ->45 kept open)\n"),
         ("str", "+ [Can afford to pay the man's price.] **Can afford to pay the man's price.** -> sect286\n",
          _robe_afford_line("+ [Can afford to pay the man's price.] **Can afford to pay the man's price.**", "gold >= 12", 12, 286))],
    260: [("str", T_ITEM, _fp("Kai Weapon narrative choice legs (strike/tip/throw; weapon retained on every leg per destination prose; no item txn)"))],
    280: [("str", T_GOLD, "// P2: extra toll payment coded below (another-2-Gold-Crowns sentence from sect133; paid once here)\n" + _pay_code(280, 2))],
    286: [("str", T_GOLD + T_ITEM, "// P2: robe full-price payment coded below (hand-over-the-Gold-Crowns sentence; amount set on the afford legs sects181/258=12, sect343=16)\n"
          + _pay_robe_code(286))],
    291: [("str", T_MEAL + T_LINK, "// P2: forced meal coded below (GH-exempt eat-or-lose-3 sentence); 1-link consumed here\n" + _meal_code(291))],
    294: [("str", T_ITEM, _fp("surrender/execution narrative at the parade-ground terminal (game-over route; no inventory txn)"))],
    302: [("str", T_ITEM, _fp("Claw sighting narrative (distant mace-like weapon identification; no item txn; RNT coded below)")),
         _hand_rnt(302, _rnt_code(302, [(GH, 1)], [(5, 238), (None, 30)], "GH+1"))],
    305: [("str", T_ITEM + T_LINK, _tunnel_dose(305, "b27_omaldro_doses", "Omaldro", "Omaldro berries") + "// P2: 1-link consumed here (dose pick above)\n")],
    307: [("str", T_ITEM, _fp("Kai Weapon kept explicit in source (grip retained after the flesh wound; draft -2 END kept; no item txn)")),
         ("str", T_LINK, "// P2: FP (draft -2 END already coded and kept)\n")],
    311: [("str", T_GOLD + T_ITEM + T_LINK, _tunnel311() + "// P2: 1-link consumed here (loot tunnel above)\n")],
    314: [("str", T_MEAL + T_LINK, "// P2: forced meal coded below (GH-exempt eat-or-lose-3 sentence); 1-link consumed here\n" + _meal_code(314))],
    315: [("str", T_ITEM, _fp("Ulnarias unique-property bonus sentence (P5 named-trigger combat reader; no inventory txn at P2; immunity TODO kept for P5)"))],
    316: [("str", T_GOLD + T_ITEM + T_LINK, "// P2: 1 GC toss payment coded below (single-Gold-Crown sentence from sect15; paid once here); 1-link consumed here\n" + _pay_code(316, 1))],
    318: [("str", T_GOLD, "// P2: Grand Huntmastery+Sun Lord gate coded below (possess leg ->49 gated; yet-to-attain ->74 kept open; gold keyword is uniform-braid scenery -- no pouch txn)\n"),
         _gate(49, GH + " and " + SUNLORD)],
    320: [("str", T_ITEM, _fp("Tiger Ring shown to the sergeant (show-item narrative via the sect207 gate; consume 0 -- source states no erase, ring retained)"))],
    322: [("str", T_MEAL + T_LINK, "// P2: forced meal coded below (GH-exempt eat-or-lose-3 sentence); 1-link consumed here\n" + _meal_code(322))],
    323: [("str", T_LINK, _claw_code(323, 2))],
    327: [("str", T_MEAL + T_ITEM + T_LINK, "// P2: forced meal coded below (GH-exempt eat-or-lose-3 sentence; mech-item keyword is the meal sentence itself -- no separate item txn); 1-link consumed here\n" + _meal_code(327))],
    334: [("str", T_ITEM, "// P2: Grand Huntmastery-or-Grand Pathsmanship gate coded below (possess leg ->318 gated OR-form; neither ->112 kept open; rangers' rope/platform narrative -- no item txn)\n"),
         _gate(318, GH + " or " + GP)],
    343: [("str", T_GOLD + T_NAV, "// P2: robe price gate coded below (afford leg ->286 gated gold>=16 with price 16 set on the leg, paid at sect286; insufficient ->45 kept open)\n"),
         ("str", "+ [Can afford to pay the man's price.] **Can afford to pay the man's price.** -> sect286\n",
          _robe_afford_line("+ [Can afford to pay the man's price.] **Can afford to pay the man's price.**", "gold >= 16", 16, 286))],
    # ---- sect155 deterministic restore (no TODO anchor; healing-anchor insert) ----
    155: [_hdr(155, "restore +3 END coded below (rested/wake-refreshed restore-3-ENDURANCE sentence; P1 mech_untodoed/nodigit debt emptied)"),
          ("regex", r"~ end_section_healing\(0\)\n",
           "~ end_section_healing(0)\n// P2: restore +3 END coded below (source restore-3-ENDURANCE sentence)\n" + _restore_code(155, 3))],
}

# ---- hand-RNT sects (38; all silent/boring at census) ----
_RNT_HAND = {
    28: _rnt_code(28, [(GP, 1), (TELE, 2)], [(3, 19), (None, 162)], "GP+1 Tele+2"),
    30: _rnt_code(30, [(GH, 1)], [(1, 308), (6, 278), (None, 147)], "GH+1"),
    38: _rnt_code(38, [(ANIMAL, 2)], [(1, 142), (5, 198), (None, 44)], "Animal+2"),
    54: _rnt_code(54, [(GWBOW, 5)], [(4, 326), (None, 29)], "GWM-Bow+5"),
    56: _rnt_code(56, [(GH, 1), ("lw_end < 16", -2)], [(5, 161), (None, 210)],
                  "GH+1 rank-above-Sentinel END<16-2", rank_baseline=7),
    63: _rnt_code(63, [(ANIMAL, 1), ("lw_end >= 20", 1), ("lw_end <= 10", -1)],
                  [(2, 160), (7, 31), (None, 322)], "Animal+1 END>=20+1 END<=10-1"),
    64: _parity_code(64, 323, 248),
    69: _rnt_rank(69, 7, [(4, 33), (None, 61)], "rank-above-Sentinel"),
    92: _rnt_rank(92, 7, [(4, 33), (None, 61)], "rank-above-Sentinel"),
    95: _rnt_code(95, [(ASSIM, 3)], [(4, 207), (None, 331)], "Assim+3"),
    98: _rnt_code(98, [(GH, 1)], [(1, 8), (None, 211)], "GH+1"),
    105: _rnt_code(105, [(ASSIM, 2), (GH, 1)], [(5, 189), (None, 348)], "Assim+2 GH+1"),
    107: _rnt_code(107, [(GH, 1)], [(2, 279), (8, 307), (None, 190)], "GH+1"),
    116: _rnt_code(116, [(ASSIM, 2), (GH, 1)], [(3, 262), (None, 288)], "Assim+2 GH+1"),
    119: _rnt_code(119, [(GH, 1)], [(2, 308), (7, 278), (None, 147)], "GH+1"),
    132: _rnt_code(132, [(ASSIM, 1)], [(4, 145), (None, 193)], "Assim+1"),
    134: _rnt_code(134, [(GH, 1)], [(3, 165), (None, 66)], "GH+1"),
    151: _rnt_code(151, [(KAISCREEN, 3), ("lw_end <= 15", -2)], [(4, 337), (None, 101)], "Kai-screen+3 END<=15-2"),
    164: _rnt_code(164, [(KAISCREEN, 3)], [(6, 25), (None, 208)], "Kai-screen+3"),
    169: _rnt_code(169, [(GH, 1)], [(2, 279), (8, 307), (None, 190)], "GH+1"),
    178: _rnt_code(178, [(ASSIM, 3), (GH, 1)], [(2, 8), (None, 211)], "Assim+3 GH+1"),
    194: _rnt_code(194, [(ANIMAL, 2)], [(1, 42), (None, 90)], "Animal+2"),
    196: _rnt_code(196, [(ASSIM, 2)], [(0, 336), (4, 102), (None, 82)], "Assim+2"),
    219: _rnt_code(219, [(ASSIM, 2)], [(0, 123), (3, 254), (7, 300), (None, 192)], "Assim+2"),
    222: _rnt_code(222, [(ASSIM, 3), (GH, 1)], [(2, 8), (None, 211)], "Assim+3 GH+1"),
    230: _rnt_code(230, [(GH, 1)], [(3, 191), (7, 93), (None, 7)], "GH+1"),
    237: _rnt_code(237, [("lw_end >= 25", 1), ("lw_end <= 15", -1)],
                    [(3, 252), (6, 26), (None, 129)], "END>=25+1 END<=15-1"),
    243: _rnt_code(243, [(GH, 2)], [(4, 106), (None, 67)], "GH+2"),
    244: _rnt_code(244, [(ASSIM, 1)], [(1, 50), (5, 265), (None, 292)], "Assim+1"),
    251: _rnt_code(251, [(GH, 1)], [(3, 308), (8, 278), (None, 147)], "GH+1"),
    274: _rnt_code(274, [(GP, 1), (ASSIM, 2)], [(7, 186), (None, 121)], "GP+1 Assim+2"),
    281: _rnt_code(281, [(KAISCREEN, 3), ("lw_end <= 15", -2)], [(4, 337), (None, 101)], "Kai-screen+3 END<=15-2"),
    289: _rnt_code(289, [(GH, 1)], [(4, 8), (None, 211)], "GH+1"),
    293: _parity_code(293, 46, 122),
    301: _rnt_code(301, [(GH, 1)], [(4, 165), (None, 66)], "GH+1"),
    349: _rnt_code(349, [(GH, 2), (ASSIM, 1)], [(3, 234), (None, 99)], "GH+2 Assim+1"),
}
for _sid, _code in _RNT_HAND.items():
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = [_hand_rnt(_sid, _code)]

# Parity sects: draft kept the pick prompt line (all other silent
# sects had it stripped by draft.py); suppress it per the silent
# RNT presentation rule (roll itself prints nothing).
for _sid in (64, 293):
    PATCHES[_sid] = [("str", "Pick a number from the Random Number Table.\n",
                      "// P2: silent parity RNT (pick prompt suppressed; silent roll below)\n")] + PATCHES[_sid]

# ---- draft-roll rank mod (sect266; sect51 in PATCHES above) ----
PATCHES[266] = [("str", "~ temp roll = roll_rnt()\n",
                 "// P2: RNT rank mod coded below (draft silent bands kept; +1 per Kai rank level above Grand Sentinel, source rank-mod sentence)\n"
                 + "~ temp roll = roll_rnt()\n"
                 + "{ b27_rank_level > 7:\n"
                 + "    ~ roll = roll + (b27_rank_level - 7)\n"
                 + "}\n")]

# ---- draft-roll bare verified (20 sects; sect72 gets its own entry above) ----
for _sid in (14, 40, 47, 57, 74, 85, 152, 158, 168, 177, 183, 212, 249, 262, 275, 287, 288, 324):
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = [_bare_verified(_sid)]

# ---- discipline/rank wish gates (simple families) ----
_GATE_SIMPLE = {
    4: [(158, KAICH)],
    11: [(222, GNEX), (98, ASSIM), (178, ELEM)],
    26: [(65, KAICH), (263, MAGI)],
    34: [(221, KAICH)],
    41: [(319, KAICH), (214, MAGI), (180, ELEM)],
    53: [(151, KAICH), (281, KAISURGE)],
    55: [(182, KAICH), (235, KAISURGE)],
    59: [(257, ASTRO)],
    60: [(247, KAICH)],
    124: [(151, KAICH), (53, MAGI), (281, KAISURGE)],
    136: [(171, DELIV)],
    143: [(329, ANIMAL)],
    146: [(237, GNEX)],
    154: [(266, MAGI), (135, KAICH), (51, ELEM)],
    170: [(32, KAISCREEN)],
    179: [(27, ANIMAL)],
    200: [(75, KAICH), (233, MAGI), (148, KAISURGE)],
    201: [(332, ASTRO)],
    213: [(10, DELIV)],
    217: [(247, KAICH)],
    238: [(119, ASSIM)],
    252: [(65, KAICH), (263, MAGI)],
    273: [(215, KAICH), (153, BARD)],
    298: [(222, GNEX), (98, ASSIM), (178, ELEM)],
    303: [(257, ASTRO)],
    312: [(151, KAICH), (53, MAGI), (124, ELEM), (281, KAISURGE)],
    313: [(65, KAICH), (263, MAGI)],
}
for _sid, _pairs in _GATE_SIMPLE.items():
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = _gate_patch(_sid, _pairs, "discipline gates")

# ---- compound / rank / item wish gates (explicit) ----
PATCHES.update({
    22: _gate_patch(22, [(229, HERB + " and " + SUNLORD), (111, KAISURGE + " and " + GUA)],
                     "compound discipline+rank gates"),
    23: _gate_patch(23, [(284, MAGI + " and " + SUNLORD)], "compound discipline+rank gate"),
    115: _gate_patch(115, [(173, MAGI + " and " + SUNLORD)], "compound discipline+rank gate"),
    130: _gate_patch(130, [(70, ANIMAL_OR_EYE)], "discipline-or-item gate"),
    240: _gate_patch(240, [(183, ELEM + " and " + SEN)], "compound discipline+rank gate"),
    261: _gate_patch(261, [(17, ASSIM + " and " + SUP), (333, ELEM + " and " + DEF)],
                     "compound discipline+rank gates"),
    268: _gate_patch(268, [(340, TELE + " or " + GP)], "discipline-or gate"),
    272: _gate_patch(272, [(113, GP + " and " + SEN)], "compound discipline+rank gate"),
    290: _gate_patch(290, [(229, HERB + " and " + SUNLORD), (111, KAISURGE + " and " + GUA)],
                     "compound discipline+rank gates"),
    317: _gate_patch(317, [(6, MAGI + " and " + GUA)], "compound discipline+rank gate"),
    32: [_hdr(32, "wish-to-use gates coded below (Kai-alchemy leg ->151 gated / Magi-magic leg ->53 gated / Elementalism leg ->124 gated / Kai-surge leg ->281 gated; Bow leg ->312 kept open for P4; none ->164 kept open)"),
         _gate(151, KAICH), _gate(53, MAGI), _gate(124, ELEM), _gate(281, KAISURGE)],
    223: [_hdr(223, "wish-to-use gates coded below (Kai-alchemy leg ->151 gated / Magi-magic leg ->53 gated / Elementalism leg ->124 gated / Kai-surge leg ->281 gated; Bow leg ->312 kept open for P4; none ->164 kept open)"),
          _gate(151, KAICH), _gate(53, MAGI), _gate(124, ELEM), _gate(281, KAISURGE)],
    239: [_hdr(239, "wish-to-use gates coded below (Magi-magic leg ->92 gated / Kai-alchemy leg ->69 gated / Elementalism leg ->267 gated; Bow leg ->115 kept open for P4; none ->282 kept open)"),
          _gate(92, MAGI), _gate(69, KAICH), _gate(267, ELEM)],
    271: [_hdr(271, "wish-to-use gates coded below (Kai-alchemy leg ->199 gated / Magi-magic leg ->330 gated; Bow leg ->23 kept open for P4; none ->126 kept open)"),
          _gate(199, KAICH), _gate(330, MAGI)],
})

# ---- 1-link FP families ----
_LINK_FP_LOSS = {25: 4, 39: 1, 42: 5, 88: 3, 93: 1, 101: 1, 135: 1, 145: 3,
                 161: 5, 165: 1, 172: 2, 185: 1, 189: 3, 192: 2, 193: 1,
                 195: 3, 208: 2, 209: 4, 216: 1, 254: 1, 259: 2, 264: 2,
                 265: 4, 278: 6, 292: 2, 300: 3, 321: 2, 337: 3, 348: 1}
for _sid, _n in _LINK_FP_LOSS.items():
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = [("str", T_LINK, "// P2: FP (draft -%d END already coded and kept)\n" % _n)]

for _sid in (6, 7, 10, 12, 16, 36, 66, 77, 79, 89, 104, 114, 127,
             129, 139, 140, 147, 157, 190, 199, 204, 206, 220, 221, 255,
             283, 299, 330):
    assert _sid not in PATCHES, _sid
    PATCHES[_sid] = [("str", T_LINK, _fp("unconditional narrative link in source (no printed possession/transaction condition); single forward exit kept"))]

PATCHES.update({
    82: [("str", T_LINK, "// P2: healing-cost loss coded below (hurried healing costs 1 ENDURANCE sentence; draft left it uncoded); 1-link consumed here\n" + _loss(1))],
    102: [("str", T_LINK, "// P2: healing-cost loss coded below (hurried healing costs 1 ENDURANCE sentence; draft left it uncoded); 1-link consumed here\n" + _loss(1))],
    3: [("str", T_GOLD, _fp("gold-word keyword narrative (no pouch txn in source)")),
        ("str", T_LINK, _fp("unconditional narrative link; single forward exit kept"))],
    94: [("str", T_ITEM, _fp("Backpack contents scattered narrative (contents already erased at sects9/48; no further txn)")),
         ("str", T_LINK, _fp("unconditional narrative link; single forward exit kept"))],
    276: [("str", T_ITEM, _fp("rangers' rope narrative (NPC rope; no player item txn)")),
          ("str", T_LINK, _fp("unconditional narrative link; single forward exit kept"))],
    328: [("str", T_ITEM, _fp("rangers' rope narrative (NPC rope; no player item txn)")),
          ("str", T_LINK, _fp("unconditional narrative link; single forward exit kept"))],
    332: [("str", T_ITEM, _fp("map/Astrology navigation narrative (no item txn)")),
          ("str", T_LINK, _fp("unconditional narrative link in source (Astrology leg family from sect201; no gate at this sect); single forward exit kept"))],
})


def split_pass(errors):
    """Split long sects into pages (cut block per sid, B25/B26 P2 pattern)."""
    targets = {1: (4,), 225: (5,)}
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
    (80, "b27_gain_gold(5)"),
    (80, "b27_loot80_page == 1"),
    (311, "b27_gain_gold(10)"),
    (311, "b27_laumspur_potions = b27_laumspur_potions + 3"),
    (72, "b27_has_claw_of_naar = 0"),
    (72, "b27_lost_count = b27_lost_count + 1"),
    (46, "b27_claw_kai_penalty = 2"),
    (122, "b27_claw_kai_penalty = 1"),
    (248, "b27_claw_kai_penalty = 1"),
    (323, "b27_claw_kai_penalty = 2"),
    (155, "rh155 = lw_end + 3"),
    (20, "b27_require_meal()"),
    (327, "b27_require_meal()"),
    (86, "b27_has_red_key == 1"),
    (106, 'b27_kai_weapon == "Magnara"'),
    (207, "b27_has_tiger_ring == 1"),
    (51, "b27_rank_level - 6"),
    (266, "b27_rank_level - 7"),
    (56, "lw_end < 16"),
    (64, "roll64 == 0"),
    (293, "roll293 == 0"),
    (2, "b27_robe_price = 15"),
    (343, "b27_robe_price = 16"),
    (286, "b27_pay_gold(b27_robe_price)"),
    (1, "// P2: split long"),
    (225, "// P2: split long"),
)


# R1 label sweep (B26 R1 rename-pass form, B27 census): gated
# "[Use it.]" legs -> named after their gate condition (numeric
# "(n)" suffixes dropped once named); bare "[Do not.]" complements
# -> sibling-derived "Choose not to use <stem>."; "[Do not possess
# this ...]" complements -> "Do not use <stem>." (possess-but-decline
# also lands on these legs, so a flat non-possession claim would be
# false when the gate is held); "Nor a Bow, or ..." compound
# complements at sects32/223/271 -> explicit short form. Ungated bow
# wish legs ([Use it.] at FIRE_SOURCE sects32/223/239/245/271/304)
# are NOT touched here (no cond): P4 gates them to [Fire your Bow.].
R1_USE_MAP = (("b27_has_gm(KaiAlchemy) == 1", "Kai-alchemy"),
              ("b27_has_gm(MagiMagic) == 1", "Magi-magic"),
              ("b27_has_gm(Elementalism) == 1", "Elementalism"),
              ("b27_has_gm(Assimilance) == 1", "Assimilance"),
              ("b27_has_gm(KaiSurge) == 1", "Kai-surge"),
              ("b27_has_gm(Bardsmanship) == 1", "Bardsmanship"),
              ("b27_has_gm(GrandNexus) == 1", "Grand Nexus"))
R1_USE_RE = re.compile(r"^\+\s*\{([^}]*)\}\s*\[(?:Use it(?: \(\d+\))?|Use your ability|Use this ability(?: \(\d+\))?|Use your Discipline)\.")
R1_POSSESS_RE = re.compile(r"^\+\s*\[Do not possess ([^\]]+)\.\]")
R1_GENERIC_LABELS = {"Do not."}
# R2: pronoun complements (antecedent only in sibling choices)
# -> named complements derived from the sibling block.
R2_PRONOUN_LABELS = {"Choose not to use it.", "Choose not to use them.",
                    "Choose not to use any of them."}
R1_EXPLICIT_LABELS = {
    (32, "Nor a Bow, or if you choose not to use them."):
        "Do not use your Bow or any of them.",
    (223, "Nor a Bow, or if you choose not to use them."):
        "Do not use your Bow or any of them.",
    (271, "Nor a Bow, or if you choose not to use any of them."):
        "Do not use your Bow or any of them.",
    (117, "Do not possess this potion."):
        "Do not use the Poghlam.",
}


def _r1_stem(label):
    s = label.rstrip(".")
    for pre in ("The Discipline of ", "Use ", "Fire "):
        if s.startswith(pre):
            s = s[len(pre):]
            break
    if re.fullmatch(r"it( \(\d+\))?", s):
        return "your Bow"
    if s.startswith(("A ", "An ", "The ")):
        art, rest = s.split(" ", 1)
        s = art.lower() + " " + rest
    return s


def _r1_generic_new(sid, block, errors, oldlab):
    """Derive an honest complement label from sibling block labels."""
    if not block:
        errors.append(f"sect{sid} R1 rename: generic complement {oldlab!r} without sibling block")
        return None
    if len(block) == 1:
        sib = block[0]
        if sib.split(" ", 1)[0] in ("Attempt", "Search", "Accept", "Try"):
            stem = sib.rstrip(".")
            return "Do not " + stem[0].lower() + stem[1:] + "."
        return "Choose not to use %s." % _r1_stem(sib)
    if any(b.split(" ", 1)[0] in ("Attempt", "Search", "Accept", "Try")
           for b in block):
        errors.append(f"sect{sid} R1 rename: action sibling in multi-block for {oldlab!r}")
        return None
    return "Choose not to use %s." % " or ".join(_r1_stem(b) for b in block)


def _r2_generic_new(sid, block, errors, oldlab):
    """Derive a named complement label from sibling block labels (R2)."""
    if not block:
        errors.append(f"sect{sid} R2 rename: pronoun complement {oldlab!r} without sibling block")
        return None
    stems = [_r1_stem(b) for b in block]
    if any(s.split(" ", 1)[0] in ("Attempt", "Search", "Accept", "Try")
           for s in stems):
        errors.append(f"sect{sid} R2 rename: action sibling in pronoun block for {oldlab!r}")
        return None
    if len(stems) == 1:
        return "Do not use %s." % stems[0]
    return "Do not use %s or %s." % (", ".join(stems[:-1]), stems[-1])


def _r1_rename_pass(errors):
    """Rename draft choice labels per R1 sweep classes (idempotent; R2 adds the pronoun-complement class)."""
    patched = []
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
                    if len(newlab) > 85:
                        errors.append(f"sect{sid} R1 rename: label too long: {newlab!r}")
                        continue
                    if ln.count("**%s**" % lab) != 1:
                        errors.append(f"sect{sid} R1 rename: bold side diverges for {lab!r}")
                        continue
                    lines[i] = ln.replace("[%s]" % lab, "[%s]" % newlab, 1).replace(
                        "**%s**" % lab, "**%s**" % newlab, 1)
                    changed = True
                    if simple:
                        block.append(newlab)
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
                    cand = re.sub(r"\[(?:Use it(?: \(\d+\))?|Use your ability|Use this ability(?: \(\d+\))?|Use your Discipline)\.\]",
                                      "[%s]" % newlab, ln)
                    cand = re.sub(r"\*\*(?:Use it(?: \(\d+\))?|Use your ability|Use this ability(?: \(\d+\))?|Use your Discipline)\.\*\*",
                                      "**%s**" % newlab, cand)
                    if ("[%s]" % newlab) not in cand or ("**%s**" % newlab) not in cand:
                        errors.append(f"sect{sid} R1 rename: Use-it bold side diverges for {lab!r}")
                        continue
                    lines[i] = cand
                    changed = True
                    if simple:
                        block.append(newlab)
                    continue
                pm = R1_POSSESS_RE.match(ln)
                if pm:
                    obj = pm.group(1)
                    if obj.startswith("this "):
                        if not block:
                            errors.append(f"sect{sid} R1 rename: possess complement {obj!r} without sibling block")
                            continue
                        newlab = "Do not use %s." % _r1_stem(block[-1])
                    else:
                        newlab = "Do not use %s." % obj
                    if len(newlab) > 85:
                        errors.append(f"sect{sid} R1 rename: possess label too long ({len(newlab)}): {newlab!r}")
                        continue
                    lines[i] = ln.replace("Do not possess %s." % obj, newlab)
                    changed = True
                    continue
                if lab in R1_GENERIC_LABELS or lab in R2_PRONOUN_LABELS:
                    newlab = (_r2_generic_new(sid, block, errors, lab)
                          if lab in R2_PRONOUN_LABELS
                          else _r1_generic_new(sid, block, errors, lab))
                    if newlab is None:
                        continue
                    if len(newlab) > 85:
                        errors.append(f"sect{sid} R1 rename: derived label too long: {newlab!r}")
                        continue
                    if ln.count("**%s**" % lab) != 1:
                        errors.append(f"sect{sid} R1 rename: bold side diverges for {lab!r}")
                        continue
                    lines[i] = ln.replace("[%s]" % lab, "[%s]" % newlab, 1).replace(
                        "**%s**" % lab, "**%s**" % newlab, 1)
                    changed = True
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
    return patched


def main():
    errors = []
    patches = {k: v for k, v in PATCHES.items() if v}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 27 first (then enrich_p1)")
    if res is None:
        return 1
    patched, skipped = res
    _missing = report_missing(patches, set(patched) | set(skipped), errors)
    if _missing:
        errors.append("p2: sections not in draft: %s" % (_missing,))
    print(f"p2: patched={sorted(patched)} skipped={sorted(skipped)}")
    sp, ss = split_pass(errors)
    print(f"p2-split: patched={sp} skipped={ss}")
    _rn = _r1_rename_pass(errors)
    print(f"p2-r1rename: patched={sorted(_rn)}")
    _tables = {}
    for _fname in CHUNKS:
        _text = read_text(FULL / _fname)
        _head, _spans = split_knots(_text)
        for _sid, _s, _e in _spans:
            _tables[_sid] = _text[_s:_e]
    for _sid, _need in _FRAG_CHECKS:
        if _need not in _tables.get(_sid, ""):
            errors.append(f"sect{_sid} P2 gate missing ({_need})")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p2: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (predecessor pattern): in-pipeline p2 sees the
    # P5-owned TODOs; a standalone rerun after later phases sees fewer.
    _deferred = {"immunity": 4, "temp-mods": 3, "evade-deferred": 1}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"P2 TODO remaining {dict(sorted(counts.items()))} (want only deferred immunity4/temp-mods3/evade-deferred1, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())