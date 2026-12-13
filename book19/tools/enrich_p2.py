#!/usr/bin/env python3
"""P2 gates+bulk enrichment for Book 19 draft (idempotent, stdlib only).

Re-derived for B19 from B19 source maintext (Dec 10; see decisions.log
p2-*). B18 P2 method mirrored (TODO->comment/code at the TODO anchor,
visibility gates with open fallback kept, deterministic own-choice losses,
basic meal shape); every sect number/amount below is B19-censused, never
copied from B18. B18-only mechanisms with no B19 counterpart are dropped
wholesale: gold payments/loot/shop (B19 maintext has ZERO Gold Crown
transactions -- the 9 mech-gold TODOs are all gold-word false positives),
alternate-currency conversions (0 such sects in B19), confiscations (0 in B19).
Clears the P2-owned TODO categories after P1 (mech-item50/mech-gold9/
mech-meal7/nav-mech4/1-link-other32/evade-deferred3) to 0, leaving only
the P4/P5-deferred categories immunity16/temp-mods2/evade-rounds1 = 19
(all landed P4/P5, TODO 0 final).
Meals: exactly 5 forced GH-exempt sects (12/21/239/268/339) coded via
b19_require_meal (basic shape; P3 upgrades prints); 2 meal-gain sects
(27/188 fruits for 3 Meals, add_meals_partial take).
Platinum Amulet: gate sect1 ->195 coded; normal-play forced record sect302;
narrative mentions sects45/122/280/337 carry no gate (verified wording).
Veteran toggle retained in rules wizard offer (approved ruling; P3 owns
the wizard instantiation). Armoury sect149 rack coded in source order
(Short Sword maps to the Sword token, offered once); Naphtha Bomb gate
sect82 ->288 coded, erased on use sect288. Iron Disc chain coded
(takes 5/129/274/333, gates 95/199, erase 261) as a P2-created item gate
chain, same rationale as Platinum/Naphtha.
Deterministic losses/restores (P1-deferred sweep + bookwide census):
losses sects2(-4)/27(-1)/54(-4 Teleport)/99(-3 Curing)/126(further -4
Teleport)/188(-1)/198(-4 Teleport)/233(-1)/245(-4 Teleport)/265(-3)/
283(-3)/293(-5 spell)/329(-4 Teleport spell); conditional sect279
(-5 unless Grand Nexus, draft unconditional corrected); restores sect30
(all lost)/104(+4)/216(+8); Sommerswerd sect341 (+3 if possessed,
gate itself deferred P5). Survivor prints added for the 38 draft-coded
fixed losses (sect279 excluded, its print is inside the conditional).
Discipline/item gates coded in TODO sects only (B18 partition): sects
1/9/37/55/82/90/95/103/107/112/134/144/199 (+header sects82/95/199);
Sommerswerd legs deferred P5, Bow legs deferred P4, formal gate audit
of non-TODO sects deferred P5 (all landed P4/P5). Sect304 duel (dynamic enemy END, Bronze
Disc -4) deferred P5 as a bespoke combat-temp (landed P5 combat_duel; R2 wb_end clamp); no new combat/RNT knots
added (P1 locks 32/32/46 held). Readability splits: sects80/112/238/
251/300/323, all // P2: split long (B18 P2 owned splits).
Requires book19/rules.ink P2(B19) additions (new toggles wired into
pack_used/lose-one/reset/special-count + b19_is_grand_crown helper).
Bare **bold**; fix_bold_cond guards later.
Label honesty renames (12 complements on newly gated legs) are coded
in place below where the draft complement did not name the gate item.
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
BOOK19 = HERE.parent
FULL = BOOK19 / "build" / "full"
CHUNKS = book_paths(BOOK19).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"

MAGI_GT = "b19_has_gm(MagiMagic) == 1 and b19_is_grand_thane() == 1"
GP_GC = "b19_has_gm(GrandPathsmanship) == 1 and b19_is_grand_crown() == 1"
KA = "b19_has_gm(KaiAlchemy) == 1"
AM = "b19_has_gm(AnimalMastery) == 1"
KS = "b19_has_gm(KaiScreen) == 1"
MAGI = "b19_has_gm(MagiMagic) == 1"
GWM_SL_BLADED = ("b19_has_gm(GrandWeaponmastery) == 1 and b19_is_sun_lord() == 1 "
                 "and (weapons ? Sword or weapons ? Broadsword or weapons ? Axe or weapons ? Dagger)")
BLADED_SP = ("(weapons ? Sword or weapons ? Broadsword or weapons ? Axe or weapons ? Dagger "
             "or special ? Sommerswerd or b19_has_helshezag == 1 or b19_has_vashna == 1)")

T_ITEM = "// TODO(mech-item)\n"
T_GOLD = "// TODO(mech-gold)\n"
T_MEAL = "// TODO(mech-meal)\n"
T_LINK = "// TODO(1-link-other)\n"
T_NAV = "// TODO(nav-mech)\n"
T_EVADE = "// TODO(evade-deferred)\n"

# Deterministic Special-loss pool (sect321): least-critical-first order
# documented in decisions p2-losses; toolkit special LIST excluded.
# R3: +6 Vet carry-over toggles at tail (counted by b19_special_count;
# a sole-Vet-Special holder previously got a false no-Special print).
SPECIAL_POOL = [
    ("b19_has_black_clasp", "Black Clasp", ""),
    ("b19_has_gold_cup", "Gold Cup", ""),
    ("b19_has_ruby_ring", "Ruby Ring", ""),
    ("b19_has_bronze_disc", "Bronze Disc", ""),
    ("b19_has_iron_disc", "Iron Disc", ""),
    ("b19_has_wolfs_bane_amulet", "Wolf's Bane's Amulet", ""),
    ("b19_has_platinum_amulet", "Platinum Amulet", ""),
    ("b19_has_quiver", "Quiver", "    ~ b19_arrows = 0\n"),
    ("b19_has_korlinium", "Korlinium Scabbard", ""),
    ("b19_has_vashna", "Dagger of Vashna", ""),
    ("b19_has_helshezag", "Helshezag", ""),
    ("b19_has_silver_bracers", "Silver Bracers", ""),
    ("b19_has_jewelled_mace", "Jewelled Mace", ""),
    ("b19_has_kagonite", "Kagonite Chainmail", ""),
]


def _meal_code(sid):
    t = "ate%d" % sid
    return ("~ temp %s = b19_require_meal()\n" % t
            + "{ %s == 2:\n" % t
            + "    {\"\"}**Hunted a meal (Grand Huntmastery).**\n"
            + "}\n"
            + "{ %s == 1:\n" % t
            + "    {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ %s == 0:\n" % t
            + "    {\"\"}**Starved. Lost {b19_last_starve} END. (END: {lw_end})**\n"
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
    return "-> b19_lose_n_pack_items(%d) ->\n" % n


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


# R5/tunnel-sweep (book19): exit branches in _meal_partial_take,
# _arrows_take and _laumspur_take formerly ended ->-> (bare tunnel
# return) in sect knots entered by normal divert --
# inkcpp_cl pops an empty frame stack and crashes (B21 R2/B29 R5 class).
# Exit branches now fall through their "-" gather to the continuation
# below (next take/leave gather or sect divert). No affected sect is
# tunnel-called and no stitch sits below these gathers, so plain
# fallthrough is safe. p6 locks chunk ->-> count == 0. Legit
# rules.ink tunnels untouched.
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


def _arrows_add_lines(sid, n, indent):
    return (indent + "~ temp qa%d = 6 - b19_arrows\n" % sid
            + indent + "{ qa%d < 0:\n" % sid
            + indent + "    ~ qa%d = 0\n" % sid
            + indent + "}\n"
            + indent + "{ qa%d > %d:\n" % (sid, n)
            + indent + "    ~ qa%d = %d\n" % (sid, n)
            + indent + "}\n"
            + indent + "~ b19_arrows = b19_arrows + qa%d\n" % sid)


def _arrows_take(sid, n):
    return ("+ [Take up to %d Arrows.] **Take up to %d Arrows.** ->\n" % (n, n)
            + _arrows_add_lines(sid, n, "    ")
            + "    { qa%d > 0:\n" % sid
            + "        **Took {qa%d} Arrows. Arrows: {b19_arrows}.**\n" % sid
            + "    }\n"
            + "    { qa%d == 0:\n" % sid
            + "        **Arrows full (cap 6). Arrows: {b19_arrows}.**\n"
            + "    }\n"
            + "+ [Leave the Arrows.] **Leave the Arrows.** ->\n"
            + "-\n")


def _ingot_take():
    return ("+ { has_backpack == 1 and pack_used() + 2 <= pack_cap and b19_has_platinum_ingot == 0 } [Take Platinum Ingot.] **Take Platinum Ingot.**\n"
            + "    ~ b19_has_platinum_ingot = 1\n"
            + "    **Took Platinum Ingot (Backpack, 2 spaces). Pack: {pack_used()}.**\n"
            + "+ [Leave the Platinum Ingot.] **Leave the Platinum Ingot.**\n"
            + "    { b19_has_platinum_ingot == 1:\n"
            + "        **Left the found Platinum Ingot. (Already carrying one - kept.)**\n"
            + "    }\n"
            + "    { b19_has_platinum_ingot == 0:\n"
            + "        **Left the Platinum Ingot.**\n"
            + "    }\n"
            + "-\n")


def _offer(w):
    return "-> b19_offer_weapon(%s) ->\n" % w


def _laumspur_take(sid, n):
    return ("+ [Take up to %d Potions of Laumspur.] **Take up to %d Potions of Laumspur.** ->\n" % (n, n)
            + "    ~ temp gl%d = add_laumspur(%d)\n" % (sid, n)
            + "    { gl%d > 0:\n" % sid
            + "        **Took {gl%d} Laumspur. Laumspur: {laumspur}.**\n" % sid
            + "    }\n"
            + "    { gl%d == 0:\n" % sid
            + "        **No room for Laumspur.**\n"
            + "    }\n"
            + "+ [Leave the Laumspur.] **Leave the Laumspur.** ->\n"
            + "-\n")


def _lose_one_special(sid):
    t = "sl%d" % sid
    out = "~ temp %s = 0\n" % t
    for var, label, extra in SPECIAL_POOL:
        cond = "%s == 0 and %s == 1" % (t, var)
        out += ("{ " + cond + ":\n"
                + "    ~ " + var + " = 0\n" + extra
                + "    ~ " + t + " = 1\n"
                + "    {\"\"}**Lost " + label + " (Special).**\n"
                + "}\n")
    out += ("{ " + t + " == 0:\n"
            + "    {\"\"}**No Special Items to lose.**\n"
            + "}\n")
    return out


def _fp(text):
    return "// P2: FP no txn (%s)\n" % text


def _armoury149():
    # Source rack order: Broadsword/Sword/Axe/Warhammer/Short Sword/Mace/
    # Spear/Arrows(6)/Quiver/Naphtha Bomb. Short Sword maps to the Sword
    # token (toolkit Armory has no ShortSword), offered once.
    return (_offer("Broadsword") + _offer("Sword") + _offer("Axe")
            + _offer("Warhammer") + _offer("Mace") + _offer("Spear")
            + _arrows_take(149, 6)
            + _tl_special("b19_has_quiver", "Quiver")
            + _tl_pack("b19_has_naphtha_bomb", "Naphtha Bomb"))


def _weapon_destroyed154():
    # Source conditional on the wielded weapon (no wielded state in the
    # engine): B16 wielded-class proxy pattern -- Bow class first (plain
    # Bow, then Silver Bow; both Weapon slots, not Specials), else
    # deterministic first-held normal LIST weapon (Armory tokens incl.
    # BoneSword), else survives loud (R2: silver+BoneSword pool fix).
    out = "~ temp wd154 = 0\n"
    out += ("{ b19_has_bow == 1:\n"
            + "    ~ b19_has_bow = 0\n"
            + "    ~ wd154 = 1\n"
            + "    {\"\"}**Bow destroyed.**\n"
            + "}\n")
    out += ("{ wd154 == 0 and b19_has_silver_bow == 1:\n"
            + "    ~ b19_has_silver_bow = 0\n"
            + "    ~ wd154 = 1\n"
            + "    {\"\"}**Silver Bow destroyed.**\n"
            + "}\n")
    for tok in ("Sword", "Broadsword", "Axe", "Dagger", "Spear", "Mace", "Warhammer", "Quarterstaff", "BoneSword"):
        out += ("{ wd154 == 0 and weapons ? " + tok + ":\n"
                + "    ~ weapons -= " + tok + "\n"
                + "    ~ wd154 = 1\n"
                + "    {\"\"}**" + tok + " destroyed. Weapons: {weapons}.**\n"
                + "}\n")
    # R3: fallthrough splits -- survives print only when a Special weapon
    # is held (Sommerswerd/Helshezag/Vashna); no-weapon-held states get a
    # neutral line (the old print presupposed a held weapon).
    out += ("{ wd154 == 0 and (special ? Sommerswerd or b19_has_helshezag == 1 or b19_has_vashna == 1):\n"
            + "    {\"\"}**Your wielded weapon survives the blast. Weapons: {weapons}.**\n"
            + "}\n")
    out += ("{ wd154 == 0 and not (special ? Sommerswerd) and b19_has_helshezag == 0 and b19_has_vashna == 0:\n"
            + "    {\"\"}**You held no weapon when the blast struck, so no weapon is destroyed. Weapons: {weapons}.**\n"
            + "}\n")
    return out


PATCHES = {
    1: [("str", T_ITEM,
         "// P2: Platinum Amulet possession gate 195 coded below (302 open, declinable; normal-play record at sect302)\n"),
        _gate(195, "b19_has_platinum_amulet == 1")],
    2: [("str", '-> combat("Ukara (chained)", 44, 45, 0, 0, 0) ->\n',
         "// P2: -4 END coded loss (combat-adjacent, prose-only in draft; death-guarded before combat; immunity TODO above kept for P5)\n"
         + _loss(4) + '-> combat("Ukara (chained)", 44, 45, 0, 0, 0) ->\n')],
    4: [("str", T_LINK,
         _fp("draft -4 END already coded and kept (survivor print below); single ->230 kept"))],
    5: [("str", T_ITEM + T_LINK,
         "// P2: Iron Disc optional take coded below as Special choice (source: if you wish to retrieve, record as Special Item; single ->83 kept)\n"
         + _tl_special("b19_has_iron_disc", "Iron Disc"))],
    9: [("str", T_ITEM,
         "// P2: Backpack loss coded below as deterministic lose-one (source: erase top-of-list Backpack Item -- exact list position inexpressible with unordered toggles, B17/B18 precedent); MagiMagic+GrandThane gate 81 + KaiAlchemy gate 319 coded below (Bow leg 106 kept open -- bow-strict firing is P4; 20 open, declinable)\n"
         + _lose_n(1)),
        _gate(81, MAGI_GT),
        _gate(319, KA)],
    10: [("str", T_LINK,
         _fp("puzzle-answer arrival, no item txn; single ->83 kept"))],
    11: [("str", T_LINK,
         _fp("draft -4 END already coded and kept (survivor print below); single ->309 kept"))],
    12: [("str", T_MEAL + T_LINK,
         "// P2: meal structure GrandHuntmastery-exempt basic coded below (b19_require_meal; P3 upgrades variants; single ->220 kept)\n"
         + _meal_code(12))],
    18: [("str", T_ITEM,
         _fp("numbered puzzle sect coded P1 (Answer 23/Incorrect choices kept); gemstone squares are scenery, no item txn"))],
    21: [("str", T_MEAL,
         "// P2: meal structure GrandHuntmastery-exempt basic coded below (b19_require_meal; P3 upgrades variants; single ->31 kept; smashed spears/armour are salvage scenery, no take)\n"
         + _meal_code(21))],
    24: [("str", T_LINK,
         _fp("camouflage travel narrative, no txn; single ->50 kept"))],
    27: [("str", "// TODO(mech-meal)\n// P1: verified combat CS48 END41 (win->249); psi-immune-except deferred P5 TODO kept\n",
         "// P2: -1 END coded loss + fruits for up to 3 Meals partial take coded below before combat (death-guarded; immunity TODO above kept for P5)\n"
         + _loss(1) + _meal_partial_take(27, 3)
         + "// P1: verified combat CS48 END41 (win->249); psi-immune-except deferred P5 TODO kept\n")],
    30: [_hdr(30, "restore-all-lost END coded below (prayer surge, prose-only in draft; choices 128/262 kept open)"),
         ("str", "~ end_section_healing(0)\n",
          "~ end_section_healing(0)\n"
          + "// P2: restore all lost END coded basic full (P3 actual-delta upgrade)\n" + _restore_full())],
    34: [("str", T_GOLD,
         _fp("armour glints like slime-dulled gold, no amount/txn; draft -4 END already coded and kept (survivor print below); single ->255 kept"))],
    35: [("str", T_GOLD + T_ITEM,
         "// P2: FP no gold txn (urns/caskets embellished with traces of gold, no amount); previous-adventure history legs 182/206 kept open ungated (completed-books state deferred, B18 precedent)\n")],
    37: [("str", T_NAV,
         "// P2: KaiAlchemy gate 233 + GrandWeaponmastery/SunLord/bladed-Weapon gate 187 coded below (Sommerswerd leg 118 kept open ungated -- Somm gates are P5; 69 open, declinable)\n"),
        _gate(233, KA),
        _gate(187, GWM_SL_BLADED)],
    50: [("str", T_GOLD,
         _fp("doors inlaid with gold marquetry, no amount/txn; RNT bands coded P1"))],
    54: [("str", T_ITEM + T_LINK,
         "// P2: -4 END Teleport spell cost coded below (prose-only in draft, death-guarded; single ->50 kept)\n"
         + _loss(4))],
    55: [("str", T_ITEM,
         "// P2: MagiMagic+GrandThane gate 234 coded below (25 open, declinable)\n"),
        _gate(234, MAGI_GT)],
    66: [("str", T_ITEM,
         _fp("Steel Hand's rope/backpack are NPC scenery; single ->160 kept"))],
    78: [("str", T_GOLD,
         "// P2: FP no gold txn (urns/caskets embellished with traces of gold, no amount); history legs 182/206 kept open ungated, cf. sect35\n")],
    82: [_hdr(82, "Naphtha Bomb possession gate 288 coded below (320 open, declinable); draft -2 END already coded (survivor print below)"),
        _gate(288, "b19_has_naphtha_bomb == 1")],
    90: [("str", T_ITEM,
         "// P2: hide takes coded below (Dagger weapon offer + 2 Arrows capped take, source: if you wish to take one or more of these); GrandPathsmanship+GrandCrown gate 246 coded below (77 open, declinable)\n"
         + _offer("Dagger") + _arrows_take(90, 2)),
        _gate(246, GP_GC)],
    92: [("str", T_ITEM,
         _fp("Steel Hand/Blazer rope use is NPC scenery, no player rope take/erase; single ->160 kept"))],
    95: [_hdr(95, "Iron Disc possession gate 159 coded below (143 open, declinable)"),
        _gate(159, "b19_has_iron_disc == 1")],
    97: [("str", T_LINK,
         _fp("draft -4 END already coded and kept (survivor print below); single ->70 kept"))],
    98: [("str", T_ITEM,
         "// P2: Wolf's Bane's Amulet forced record coded below as Special (source imperative record; discard-another-in-favour at the Special cap 12 not modelled, B18 precedent; RNT bands coded P1 kept)\n"
         + _forced_special("b19_has_wolfs_bane_amulet", "Wolf's Bane's Amulet"))],
    99: [("str", T_ITEM,
         "// P2: Ruby Ring optional take coded below as Special choice (explicit record instruction) + -3 END Curing cost coded below (prose-only in draft, death-guarded; single ->35 kept)\n"
         + _loss(3) + _tl_special("b19_has_ruby_ring", "Ruby Ring"))],
    103: [("str", T_NAV,
         "// P2: bladed Weapon/Special gate 332 + KaiAlchemy gate 279 + MagiMagic gate 57 coded below (4 open, declinable)\n"),
        _gate(332, BLADED_SP),
        _gate(279, KA),
        _gate(57, MAGI)],
    104: [_hdr(104, "+4 END restore coded below (prayer response, prose-only in draft; single ->240 kept)"),
         ("str", "~ end_section_healing(0)\n",
          "~ end_section_healing(0)\n"
          + "// P2: +4 END restore coded basic (P3 actual-delta upgrade)\n" + _restore(4))],
    107: [("str", T_GOLD,
         "// P2: FP no gold txn (burnished-gold glint; Gold Cup has no record instruction and no downstream use, no-hook); AnimalMastery gate 139 coded below (217 open, declinable)\n"),
        _gate(139, AM)],
    112: [("str", T_ITEM,
         "// P2: KaiScreen gate 183 coded below (34 open, declinable); Moonstone taking is Naar's champion scenery, no player item txn\n"),
        _gate(183, KS)],
    117: [("str", T_EVADE,
         "// P2: evade-deferred resolved as pre-combat branch (no in-sect combat; attack ->141 combat coded P1 / evade ->91 kept open)\n")],
    119: [("str", T_ITEM,
         _fp("RNT bands coded P1; Steel Hand's rope climb is NPC scenery, no Rope erase/take for the player"))],
    126: [("str", T_ITEM + T_LINK,
         "// P2: further -4 END Teleport spell cost coded below after the draft -2 (prose-only second loss, death-guarded; single ->50 kept)\n"),
        ("str", "~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n",
         "~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n" + _loss(4))],
    129: [("str", T_ITEM,
         "// P2: Iron Disc optional keep coded below as Special choice (explicit record instruction; the Dagger/Sword/Black Potion search finds carry no record instruction, no-hook; single ->115 kept)\n"
         + _tl_special("b19_has_iron_disc", "Iron Disc"))],
    132: [("str", T_EVADE,
         "// P2: evade-deferred resolved as pre-combat branch (no in-sect combat; fight ->201 / evade-by-Shadow-Gate ->162 kept open, downstream combats coded P1)\n")],
    134: [("str", T_NAV,
         "// P2: KaiAlchemy gate 14 coded below (Bow leg 87 kept open -- bow-strict firing is P4; 127 open, declinable)\n"),
        _gate(14, KA)],
    144: [("str", T_NAV,
         "// P2: bladed Weapon/Special gate 332 + KaiAlchemy gate 279 + MagiMagic gate 57 coded below (4 open, declinable; duplicate plant-wall legs of sect103)\n"),
        _gate(332, BLADED_SP),
        _gate(279, KA),
        _gate(57, MAGI)],
    149: [("str", T_LINK,
         "// P2: armoury rack takes coded below in source order as sequential choices (Broadsword/Sword/Axe/Warhammer/Mace/Spear weapon offers -- Short Sword maps to the Sword token, offered once -- / Arrows(6) capped take / Quiver Special take / Naphtha Bomb Backpack take; keep-any per source list; single ->260 kept)\n"
         + _armoury149())],
    154: [("str", T_ITEM,
         "// P2: wielded-weapon destroyed coded below as deterministic proxy (source conditional on the weapon held when passing through the wall, no wielded state in the engine: Bow class first (plain Bow, then Silver Bow), else first-held normal LIST weapon in Sword/Broadsword/Axe/Dagger/Spear/Mace/Warhammer/Quarterstaff/BoneSword order, else Special/none survives loud -- B16 wielded-proxy precedent (R2: silver+BoneSword pool)); Ruby Ring optional take coded below as Special choice (explicit record instruction; single ->35 kept)\n"
         + _weapon_destroyed154() + _tl_special("b19_has_ruby_ring", "Ruby Ring"))],
    155: [("str", T_LINK,
         _fp("draft -10 END already coded and kept (survivor print below); single ->56 kept"))],
    159: [("str", T_ITEM + T_LINK,
         "// P2: Platinum Ingot optional take coded below as Backpack choice occupying 2 spaces (source weight sentence; single ->330 kept; Iron Disc retained through the chamber, no erase here)\n"
         + _ingot_take())],
    160: [("str", T_GOLD,
         "// P2: FP no gold txn (urns/caskets embellished with traces of gold, no amount); history legs 182/206 kept open ungated, cf. sect35\n")],
    161: [("str", T_ITEM,
         _fp("rope-and-peg/Nexus tunnel narrative is NPC scenery, no player item txn; single ->344 kept"))],
    166: [("str", T_LINK,
         _fp("draft -1 END already coded and kept (survivor print below); single ->37 kept"))],
    182: [("str", T_ITEM,
         "// P2: Laumspur leaves take coded below (food for 3 Potions of Laumspur, partial take with room prints; single ->80 kept)\n"
         + _laumspur_take(182, 3))],
    183: [("str", T_GOLD,
         _fp("battle-armour glimmers like slime-dulled gold, no amount/txn; single ->255 kept"))],
    187: [("str", T_ITEM,
         _fp("fiery weapon-edge narrative uses the held weapon, no erase/take stated; single ->316 kept"))],
    188: [("str", "// TODO(mech-meal)\n// P1: verified combat CS48 END41 (win->249); psi-immune-except deferred P5 TODO kept\n",
         "// P2: -1 END coded loss + fruits for up to 3 Meals partial take coded below before combat (death-guarded; immunity TODO above kept for P5)\n"
         + _loss(1) + _meal_partial_take(188, 3)
         + "// P1: verified combat CS48 END41 (win->249); psi-immune-except deferred P5 TODO kept\n")],
    189: [("str", T_ITEM,
         _fp("Steel Hand's rope crossing is NPC scenery (duplicate route of sects66/92/247), no player Rope txn; single ->160 kept"))],
    197: [("str", T_LINK,
         _fp("draft -4 END already coded and kept (survivor print below); single ->70 kept"))],
    198: [("str", T_ITEM + T_LINK,
         "// P2: -4 END Teleport spell cost coded below (prose-only in draft, death-guarded; single ->50 kept)\n"
         + _loss(4))],
    199: [_hdr(199, "Iron Disc possession gate 261 coded below (210 open, declinable)"),
        _gate(261, "b19_has_iron_disc == 1")],
    204: [("str", T_LINK,
         _fp("fireball-heat crossing narrative states no END amount or item txn in source; single ->50 kept"))],
    205: [("str", T_ITEM + T_LINK,
         "// P2: Backpack loss coded below as deterministic lose-one (source: delete the third recorded Backpack Item -- exact list position inexpressible with unordered toggles, B17/B18 precedent; draft -4 END kept, survivor print below; single ->174 kept)\n"
         + _lose_n(1))],
    206: [("str", T_ITEM,
         "// P2: Laumspur leaves take coded below (food for 3 Potions of Laumspur, partial take with room prints; single ->80 kept)\n"
         + _laumspur_take(206, 3))],
    207: [("str", T_ITEM,
         "// P2: Bronze Disc forced take coded below as Special (source: you must keep this Bronze Disc, record as Special; discard-one-non-weapon-Special-in-favour at the cap 12 not modelled, B18 precedent; single ->308 kept)\n"
         + _forced_special("b19_has_bronze_disc", "Bronze Disc"))],
    210: [("str", T_ITEM,
         _fp("numbered puzzle sect coded P1 (Answer 10/Incorrect choices kept); lock squares are scenery, no item txn"))],
    216: [_hdr(216, "+8 END restore coded below (prayer response, prose-only in draft; single ->240 kept)"),
         ("str", "~ end_section_healing(0)\n",
          "~ end_section_healing(0)\n"
          + "// P2: +8 END restore coded basic (P3 actual-delta upgrade)\n" + _restore(8))],
    233: [_hdr(233, "-1 END coded loss below (net-slashing fatigue cost, prose-only in draft; single ->316 kept)"),
         ("str", "~ end_section_healing(0)\n",
          "~ end_section_healing(0)\n"
          + "// P2: -1 END coded basic (death-guarded)\n" + _loss(1))],
    239: [("str", T_MEAL + T_ITEM + T_LINK,
         "// P2: meal structure GrandHuntmastery-exempt basic coded below (b19_require_meal; P3 upgrades variants; temple-approach narrative is no item txn; single ->251 kept)\n"
         + _meal_code(239))],
    245: [("str", T_ITEM + T_LINK,
         "// P2: -4 END Teleport spell cost coded below (prose-only in draft, death-guarded; single ->50 kept)\n"
         + _loss(4))],
    247: [("str", T_ITEM,
         _fp("Steel Hand rope-climb suggestion legs 119/189 kept open; rope is the NPC's, no player item txn"))],
    249: [("str", T_ITEM + T_LINK,
         "// P2: Black Clasp optional take coded below as Special choice (explicit record instruction, tunic pocket; single ->120 kept)\n"
         + _tl_special("b19_has_black_clasp", "Black Clasp"))],
    251: [("str", T_ITEM,
         _fp("numbered puzzle sect coded P1 (Answer 64/Incorrect choices kept); portal squares/weapon-ready stance are scenery, no item txn"))],
    259: [("str", T_ITEM + T_LINK,
         _fp("draft -6 END already coded and kept (survivor print below; adjust-your-Action-Chart sentence is that END loss, no item txn); single ->37 kept"))],
    261: [("str", T_ITEM + T_LINK,
         "// P2: Iron Disc erased coded below (explicit erase instruction, left behind in the escape; guarded; single ->83 kept)\n"
         + _erase_special("b19_has_iron_disc", "Iron Disc"))],
    264: [("str", T_EVADE,
         "// P2: evade-deferred resolved as pre-combat branch (no in-sect combat; defend ->135 / evade ->214 kept open, downstream combats coded P1)\n")],
    # R1 fix: -3 END prose sentence before combat censused at P2
    # (header/decisions) but no op was coded; knot had only the
    # P5-deferred immunity TODO at P2 stage, so it gained no patch.
    265: [("str", '-> combat("Meghanic", 48, 48, 0, 0, 0) ->\n',
         "// P2: -3 END coded loss (combat-adjacent, prose-only in draft; death-guarded before combat; immunity TODO above kept for P5) [R1 fix: op was missing]\n"
         + _loss(3) + '-> combat("Meghanic", 48, 48, 0, 0, 0) ->\n')],
    268: [("str", T_MEAL + T_ITEM,
         "// P2: meal structure GrandHuntmastery-exempt basic coded below (b19_require_meal; P3 upgrades variants; fallen-rope/abyss narrative is NPC scenery, no player item txn; single ->160 kept)\n"
         + _meal_code(268))],
    271: [("str", T_GOLD + T_ITEM + T_LINK,
         "// P2: Gold Cup optional take coded below as Special choice (explicit record instruction; gold TODO is the cup material, no Gold Crown amount/txn; single ->12 kept)\n"
         + _tl_special("b19_has_gold_cup", "Gold Cup"))],
    274: [("str", T_ITEM + T_LINK,
         "// P2: Iron Disc optional keep coded below as Special choice (explicit record instruction; single ->71 kept)\n"
         + _tl_special("b19_has_iron_disc", "Iron Disc"))],
    279: [("str", T_LINK,
         "// P2: -5 END conditional loss corrected below (source: unless Grand Nexus possessed -- draft unconditional -5 replaced by the conditional form with its survivor print inside; single ->230 kept)\n"),
        ("str", "~ lw_end = lw_end - 5\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n",
         "{ b19_has_gm(GrandNexus) == 0:\n    ~ lw_end = lw_end - 5\n}\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{ b19_has_gm(GrandNexus) == 0 and lw_dead == 0:\n    {\"\"}**Lost 5 ENDURANCE. (END: {lw_end})**\n}\n")],
    283: [("str", T_LINK,
         "// P2: -3 END coded loss below (storm exposure while dismantling the lock, prose-only in draft; death-guarded before combat; combat coded P1 kept)\n"
         + _loss(3))],
    286: [("str", T_ITEM,
         _fp("weapon-through-the-wall/disintegration narrative with the RNT loss coded P1; the weapon is retrieved again on the sect154 route, no erase coded here"))],
    288: [("str", T_ITEM,
         "// P2: Naphtha Bomb erased coded below (consumed on use against the cauldron; guarded; single ->115 kept)\n"
         + _erase_pack("b19_has_naphtha_bomb", "Naphtha Bomb"))],
    291: [("str", T_ITEM + T_LINK,
         _fp("draft -6 END already coded and kept (survivor print below; adjust-your-Action-Chart sentence is that END loss, no item txn); single ->37 kept"))],
    293: [("str", T_ITEM,
         "// P2: -5 END spell-drain cost coded below (prose-only in draft, death-guarded; single ->115 kept)\n"
         + _loss(5))],
    295: [("str", T_ITEM,
         _fp("draft -3 END already coded and kept (survivor print below; Backpack-piercing proboscis states no item loss in source); single ->305 kept"))],
    298: [("str", T_GOLD,
         "// P2: FP no gold txn (urns/caskets embellished with traces of gold, no amount); history legs 182/206 kept open ungated, cf. sect35\n")],
    302: [("str", T_ITEM + T_LINK,
         "// P2: Platinum Amulet forced record coded below as Special (source imperative record, worn; explicit no-discard-in-favour even at the cap, so no discard coded; single ->88 kept)\n"
         + _forced_special("b19_has_platinum_amulet", "Platinum Amulet"))],
    304: [("str", T_ITEM + T_LINK,
         "// P2: DEFERRED duel mechanics (bespoke duel combat with dynamic Wolf's Bane END = current END, -4 combat ratio and Bronze Disc -4 pre-combat reduction with the <=10 early exit to 151 -- a combat-temp/duel shape for P5; Bronze Disc take/pro possession coded at sect207 in this pass; no combat knot added at P2 so the P1 32/32 locks hold; drafted single ->151 kept as the duel-outcome placeholder)\n")],
    305: [("str", T_ITEM,
         "// P2: Backpack damage coded below as deterministic lose-three (source: erase three items of your choice -- own-choice list positions inexpressible with unordered toggles, B17/B18 precedent; single ->103 kept)\n"
         + _lose_n(3))],
    320: [("str", T_ITEM,
         _fp("numbered puzzle sect coded P1 (Answer 23/Incorrect choices kept); lock squares are scenery, no item txn"))],
    321: [("str", T_ITEM + T_LINK,
         "// P2: Special+Backpack losses coded below as deterministic first-held drains (source: lose 1 Special Item and 1 Backpack Item of your choice -- own-choice inexpressible; Backpack drain then Special pool drain, documented pool order in decisions; draft -8 END kept, survivor print below; single ->174 kept)\n"
         + _lose_n(1) + _lose_one_special(321))],
    329: [("str", T_ITEM,
         "// P2: -4 END Teleport spell cost coded below before the P1 RNT bands (prose-only in draft, death-guarded)\n"
         + _loss(4))],
    332: [("str", T_LINK,
         _fp("draft -2 END already coded and kept (survivor print below); single ->230 kept"))],
    333: [("str", T_ITEM,
         "// P2: Iron Disc optional keep coded below as Special choice (explicit record instruction; single ->71 kept)\n"
         + _tl_special("b19_has_iron_disc", "Iron Disc"))],
    339: [("str", T_MEAL,
         "// P2: meal structure GrandHuntmastery-exempt basic coded below (b19_require_meal; P3 upgrades variants; single ->285 kept)\n"
         + _meal_code(339))],
    341: [("str", T_LINK,
         "// P2: Sommerswerd +3 END restore coded below conditional on possessing the Sommerswerd (arrival sect100 gate itself deferred P5; single ->37 kept)\n"
         + "{ has_sommerswerd() == 1:\n    ~ lw_end = lw_end + 3\n}\n{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n}\n{ has_sommerswerd() == 1 and lw_dead == 0:\n    {\"\"}**Restored 3 ENDURANCE. (END: {lw_end})**\n}\n")],
    345: [("str", T_ITEM,
         "// P2: Ruby Ring optional take coded below as Special choice (explicit record instruction, same antechamber scene as sects99/154 on alternate routes; single ->35 kept)\n"
         + _tl_special("b19_has_ruby_ring", "Ruby Ring"))],
}

# Label honesty renames on newly gated legs: draft complements that did
# not name the gate item/discipline renamed to name what is declined.
# (sid, old label, new label, target sect) -- target disambiguates.
RENAMES = [
    (1, "Do not possess this Special Item.", "Do not possess a Platinum Amulet or choose not to use it.", 302),
    (82, "Do not possess this item.", "Do not possess a Naphtha Bomb or choose not to use it.", 320),
    (95, "Do not possess this Special Item.", "Do not possess an Iron Disc or choose not to use it.", 143),
    (199, "Do not possess this Special Item.", "Do not possess an Iron Disc or choose not to use it.", 210),
    (37, "Rank, Weapons, or this Special Item.", "No Sommerswerd/Kai-alchemy/Grand Weaponmastery (Sun Lord+, bladed), or decline all.", 69),
    (55, "Do not possess this Grand Master Discipline or have yet to attain this level of Kai.", "Do not possess Magi-magic as a Grand Thane or higher, or choose not to use it.", 25),
    (90, "Yet to attain this level of Kai Mastery.", "Do not possess Grand Pathsmanship as a Grand Crown, or choose not to use it.", 77),
    (103, "None of the above or choose not to use them.", "No bladed Weapon/Special Item, Kai-alchemy or Magi-magic, or decline all.", 4),
    (144, "None of the above or choose not to use them.", "No bladed Weapon/Special Item, Kai-alchemy or Magi-magic, or decline all.", 4),
    (107, "Do not possess this skill.", "Do not possess Animal Mastery or choose not to use it.", 217),
    (112, "Do not possess this Grand Master Discipline.", "Do not possess Kai-screen or choose not to use it.", 34),
    (134, "Choose not to use them.", "Do not have a Bow shot or Kai-alchemy, or choose not to use them.", 127),
]
for _sid, _old, _new, _tgt in RENAMES:
    _pat = r"\+ (\{[^}]*\} )?\[%s\] \*\*%s\*\* -> sect%d" % (
        re.escape(_old), re.escape(_old), _tgt)
    _repl = r"+ \1[%s] **%s** -> sect%d" % (_new, _new, _tgt)
    if _sid not in PATCHES:
        PATCHES[_sid] = [_hdr(_sid, "label honesty renames coded below (complements named)")]
    PATCHES[_sid].append(("regex", _pat, _repl))


# Survivor prints for draft-coded fixed END losses (amounts unchanged;
# print block mirrors the _loss shape). Sect279 is excluded -- its
# conditional replacement above carries the print inside the condition.
SURVIVOR_LOSS = {4: 4, 8: 6, 11: 4, 15: 3, 16: 5, 20: 1, 33: 1, 34: 4,
                 36: 3, 53: 2, 67: 4, 81: 1, 82: 2, 96: 3, 97: 4, 102: 5,
                 126: 2, 155: 10, 166: 1, 185: 2, 197: 4, 205: 4, 215: 3,
                 218: 3, 248: 2, 257: 4, 259: 6, 273: 2, 278: 2, 281: 5,
                 291: 6, 295: 3, 312: 5, 315: 1, 321: 8, 327: 1, 332: 2,
                 342: 5}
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
    """Split long sects into pages (cut block per sid, B18 P2 pattern)."""
    targets = {80: (3,), 112: (3,), 238: (5,), 251: (2,), 300: (6,), 323: (3,)}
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
PATCHES.setdefault(149, []).append(("str", "// TODO(mech-item)\n", "// P2: source list printed by shared draft Dec 11 (mech-item marker from list items; no new txn)\n"))

def main():
    errors = []
    patches = {k: v for k, v in PATCHES.items() if v}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft.py --book 19 first (then enrich_p1)")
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
    for _sid, _need in ((1, "b19_has_platinum_amulet == 1"),
                        (82, "b19_has_naphtha_bomb == 1"),
                        (95, "b19_has_iron_disc == 1"),
                        (199, "b19_has_iron_disc == 1"),
                        (149, "b19_offer_weapon(Warhammer)"),
                        (149, "b19_offer_weapon(Broadsword)"),
                        (149, "b19_has_naphtha_bomb = 1"),
                        (288, "b19_has_naphtha_bomb = 0"),
                        (302, "b19_has_platinum_amulet = 1"),
                        (98, "b19_has_wolfs_bane_amulet = 1"),
                        (207, "b19_has_bronze_disc = 1"),
                        (261, "b19_has_iron_disc = 0"),
                        (159, "b19_has_platinum_ingot = 1"),
                        (90, "b19_is_grand_crown()"),
                        (37, "b19_is_sun_lord()"),
                        (12, "b19_require_meal()"),
                        (182, "add_laumspur(3)"),
                        (30, "lw_end = lw_end_max"),
                        (104, "lw_end = lw_end + 4"),
                        (216, "lw_end = lw_end + 8"),
                        (233, "lw_end = lw_end - 1"),
                        (2, "lw_end = lw_end - 4"),
                        (329, "lw_end = lw_end - 4"),
                        (27, "add_meals_partial(3)"),
                        (321, "b19_lose_n_pack_items(1)"),
                        (305, "b19_lose_n_pack_items(3)"),
                        (279, "GrandNexus) == 0"),
                        (341, "has_sommerswerd() == 1"),
                        (80, "split long"), (112, "split long"),
                        (238, "split long"), (251, "split long"),
                        (300, "split long"), (323, "split long")):
        if _need not in _tables.get(_sid, ""):
            errors.append(f"sect{_sid} P2 gate missing ({_need})")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p2: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (cf. enrich_p3 R1): in-pipeline p2 sees the 19
    # P5/P6-deferred; a final-chunk standalone rerun sees 0.
    _deferred = {"immunity": 16, "temp-mods": 2, "evade-rounds": 1}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"P2 TODO remaining {dict(sorted(counts.items()))} (want only P5/P6-deferred immunity16/temp2/evade1, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
