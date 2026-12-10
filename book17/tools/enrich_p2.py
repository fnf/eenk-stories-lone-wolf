#!/usr/bin/env python3
"""P2 gates+bulk enrichment for Book 17 draft (idempotent, stdlib only).

Clears all 143 TODO instances (mech-item94/mech-gold3/mech-meal3/
nav-mech6/evade-deferred6/1-link-other31) + extras (sect16 restore-3
mech debt from P1, sect309 Sabito possession gate tied to the sect13
consume, undead-foe flags for the Dessi reader) + readability split
sect1 (1 cut). B17 census deltas vs the B16 P2 clone (source-verified,
see decisions.log p2-*): meals are sparse (exactly 3 forced sects
270/298/314, all Grand-Huntmastery-exempt; 17 other food/hunger sects
are narrative-only, no meal gain/give/list sects); gold has exactly 1
real transaction sect (63 erase-all-gold + lose 2 Backpack), sects
150/214 gold words are flavour (FP); Lune is frontmatter-only (0 sect
hits, no conversion coded); 0 weapon/bow/arrow take sects (list sects
73/152 hold Backpack items only, so no offer call sites at P2);
Dessi Stone permanent weapon modification coded at sect220 (toggle +
undead-foe reader in the combat clones, sect214 single-double guard).
No new combat calls and no new RNT knots (P1 locks 52/52/32 held).
Bow-strict firing gates/spends landed at P4; meal variants/
heal upgrades and wizards landed at P3; formal discipline-gate audit
landed at P5 (only B16-P2-style legs inside TODO/nav sects are gated
here, visibility-only with open declinable fallbacks kept). R3 adds
survivor prints for the 35 draft-coded fixed END losses (SURVIVOR_LOSS).
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + divert targets + TODOs).

Requires book17/rules.ink P2 extensions (multi-slot pack_used, item
toggles, b17_offer_weapon/bow, b17_require_meal, b17_pay_gold,
b17_lose_one_pack_item, b17_lose_n_pack_items, b17_lose_all_but_pack,
b17_lose_one_weapon) before inklecate. Bare **bold**; fix_bold_cond
guards later.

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
BOOK17 = HERE.parent
FULL = BOOK17 / "build" / "full"
CHUNKS = book_paths(BOOK17).chunks

MARKER = "// P2:"
SPLIT_MARKER = "// P2: split long"

GH_SL = "b17_has_gm(GrandHuntmastery) == 1 and b17_is_sun_lord() == 1"
GH_ST = "b17_has_gm(GrandHuntmastery) == 1 and b17_is_sun_thane() == 1"
KS_G = "b17_has_gm(KaiSurge) == 1 and b17_is_guardian() == 1"
KA_SK = "b17_has_gm(KaiAlchemy) == 1 and b17_is_sun_knight() == 1"
KS = "b17_has_gm(KaiSurge) == 1"
BOW = "b17_bow_held() == 1"

T_ITEM = "// TODO(mech-item)\n"
T_GOLD = "// TODO(mech-gold)\n"
T_MEAL = "// TODO(mech-meal)\n"
T_LINK = "// TODO(1-link-other)\n"
T_NAV = "// TODO(nav-mech)\n"
T_EVADE = "// TODO(evade-deferred)\n"


def _meal_code(sid):
    t = "ate%d" % sid
    return ("~ temp %s = b17_require_meal()\n" % t
            + "{ %s == 2:\n" % t
            + "    {\"\"}**Hunted a meal (Grand Huntmastery).**\n"
            + "}\n"
            + "{ %s == 1:\n" % t
            + "    {\"\"}**Ate 1 Meal. Meals: {meals}.**\n"
            + "}\n"
            + "{ %s == 0:\n" % t
            + "    {\"\"}**Starved. Lost {b17_last_starve} END. (END: {lw_end})**\n"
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
            + "    **Left the " + label + ".**\n"
            + "-\n")


def _tl_special(var, label):
    return ("+ { " + var + " == 0 } [Take " + label + ".] **Take " + label + ".**\n"
            + "    ~ " + var + " = 1\n"
            + "    **Took " + label + " (Special).**\n"
            + "+ [Leave the " + label + ".] **Leave the " + label + ".**\n"
            + "    **Left the " + label + ".**\n"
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
    return "-> b17_lose_n_pack_items(%d) ->\n" % n


def _lose_all_but(keep):
    return "-> b17_lose_all_but_pack(%d) ->\n" % keep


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


def _pay_all_gold(sid):
    return ("~ temp paid%d = b17_pay_gold(gold)\n" % sid
            + "{ paid%d > 0:\n" % sid
            + "    {\"\"}**Lost {paid%d} Gold Crowns (all carried). Gold: {gold}.**\n" % sid
            + "}\n"
            + "{ paid%d == 0:\n" % sid
            + "    {\"\"}**No Gold Crowns to lose. Gold: {gold}.**\n"
            + "}\n")


def _undead_foe():
    return ("regex", r"(-> combat)", "~ b17_undead_foe = 1\n\\1")


def _fp(text):
    return "// P2: FP no txn (%s)\n" % text


PATCHES = {
    1: [("str", T_ITEM,
         "// P2: Platinum Amulet possession gate 166 coded below (282 open, declinable)\n"),
        _gate(166, "b17_has_platinum_amulet == 1")],
    3: [("str", T_ITEM,
         _fp("GrandHuntmastery-or-GrandPathsmanship +3 RNT coded P1; only ->72/308 kept"))],
    4: [("str", T_ITEM,
         "// P2: -2 kept as coded (plain lock choices 322/299 kept open)\n")],
    6: [("str", T_ITEM,
         "// P2: Bow possession gate 287 coded below (64 open, declinable; bow-strict firing is a later bow phase)\n"),
        _gate(287, BOW)],
    8: [("str", T_ITEM,
         "// P2: -10 kept as coded; Bow possession gate 287 + KaiSurge gate 96 coded below (64 open, declinable)\n"),
        _gate(287, BOW), _gate(96, KS)],
    13: [("str", T_ITEM,
          "// P2: Sabito consumed coded below (Backpack toggle cleared; possession gated at sect309)\n"
          + _erase_pack("b17_has_sabito", "Sabito"))],
    15: [("str", T_NAV,
          "// P2: Rope possession gate 323 coded below (210 open, declinable)\n"),
         _gate(323, "b17_has_rope == 1")],
    16: [_hdr(16, "+3 END restore coded below (single ->289 kept; P1 mech-allow debt)"),
         ("str", "~ end_section_healing(0)\n",
          "~ end_section_healing(0)\n"
          + "// P2: +3 END restore coded basic (P3 actual-delta upgrade)\n"
          + _restore(3))],
    18: [("str", T_ITEM,
          _fp("plain RNT coded P1 (<=4->332 else->224); ship-provision words flavour only"))],
    24: [("str", T_EVADE,
          "// P2: evade-deferred resolved as pre-combat branch (no in-sect combat; evade ->98 kept open, fight legs route to P1-coded combats downstream); -8 kept as coded; Bow possession gate 244 coded below (115 open, declinable)\n"),
         _gate(244, BOW)],
    25: [("str", T_LINK,
          "// P2: -10 kept as coded (single ->306 kept)\n")],
    30: [("str", T_ITEM,
          _fp("hawser/rope words are scenery; plain divert ->207 kept"))],
    33: [("str", T_ITEM,
          _fp("plain divert ->200 kept"))],
    34: [("str", T_ITEM,
          _fp("left/right plain choice 106/292 kept open"))],
    36: [("str", T_ITEM,
          _fp("END-band RNT mods coded P1; no item txn"))],
    44: [("str", T_ITEM,
          "// P2: -3 kept as coded (plain choices 253/197 kept open)\n")],
    45: [("str", T_ITEM + T_LINK,
          "// P2: FP no txn (threshold combat + margin from sect123 coded P1; win ->168 kept)\n")],
    46: [("str", T_LINK,
          "// P2: -2 END spell cost coded below (was prose-only in draft; single ->174 kept)\n"
          + _loss(2))],
    47: [("str", T_ITEM,
          "// P2: -3 kept as coded (single ->12 kept)\n")],
    48: [("str", T_ITEM,
          _fp("plain divert ->78 kept; weapons words flavour only"))],
    52: [("str", T_ITEM,
          "// P2: -10 kept as coded; Bow possession gate 287 + KaiSurge gate 96 coded below (64 open, declinable)\n"),
         _gate(287, BOW), _gate(96, KS)],
    62: [("str", T_ITEM,
          _fp("END-band RNT mods coded P1; no item txn"))],
    58: [("str", "+ [Assimilance.] **Assimilance.** -> sect208\n",
          "// P2: Onyx Key optional take coded below as Special choice (non-diverting; Assimilance choices kept) [R1: optional take was missing at P2]\n"
          + _tl_special("b17_has_onyx_key", "Onyx Key")
          + "+ [Assimilance.] **Assimilance.** -> sect208\n")],
    63: [("str", T_GOLD + T_ITEM,
          "// P2: erase all Gold Crowns + lose first 2 Backpack items coded below (deterministic lose order; choices 204/34 kept open)\n"
          + _pay_all_gold(63) + _lose_n(2))],
    66: [("str", T_ITEM,
          "// P2: -6 kept as coded (single ->195 kept)\n")],
    68: [("str", T_ITEM + T_LINK,
          "// P2: lose all Backpack items except spaces 4/5/6 coded as lose-down-to-3-slots (exact kept list positions inexpressible with unordered toggles; single ->304 kept)\n"
          + _lose_all_but(3))],
    69: [("str", T_LINK,
          _fp("numbered riddle divert coded P1 (Answer 10 ->10, else ->139); no txn"))],
    73: [("str", T_ITEM,
          "// P2: hold list takes Stone Bowl/Crystal Tiara/Coil of Oiled Rope coded below as sequential Backpack choices (keep-any list, B16 pattern; single ->271 kept)\n"
          + _tl_pack("b17_has_stone_bowl", "Stone Bowl")
          + _tl_pack("b17_has_crystal_tiara", "Crystal Tiara")
          + _tl_pack("b17_has_coil_rope", "Coil of Oiled Rope"))],
    74: [("str", T_LINK,
          "// P2: -2 kept as coded (pre-combat loss; combat coded P1, win ->327 kept)\n")],
    81: [("str", T_LINK,
          _fp("combat coded P1; no item txn"))],
    83: [("str", T_ITEM,
          _fp("plain divert ->248 kept; provision word is ship arrangement flavour"))],
    84: [("str", T_ITEM,
          _fp("plain divert ->8 kept"))],
    85: [("str", T_EVADE,
          "// P2: evade-deferred resolved as pre-combat branch (no in-sect combat; stand ->58 / evade ->247 kept open, downstream combat coded P1)\n")],
    86: [("str", T_ITEM,
          "// P2: Onyx Key recorded as Special coded (forced take before the P1 RNT roll; max-Special discard not modelled)\n"
          + _forced_special("b17_has_onyx_key", "Onyx Key"))],
    87: [("str", T_LINK,
          "// P2: -2 kept as coded (single ->36 kept)\n")],
    88: [("str", T_ITEM + T_LINK,
          "// P2: Green Gem optional take coded below as Special choice (single ->329 kept)\n"
          + _tl_special("b17_has_green_gem", "Green Gem"))],
    93: [("str", T_ITEM,
          "// P2: -1 kept as coded (single ->108 kept)\n")],
    98: [("str", T_NAV,
          "// P2: Green Gem possession gate 349 coded below (237 open, declinable)\n"),
         _gate(349, "b17_has_green_gem == 1")],
    103: [("str", T_ITEM,
          "// P2: Onyx Key erased coded below (used on the lock); Bow possession gate 287 coded below (64 open, declinable)\n"
          + _erase_special("b17_has_onyx_key", "Onyx Key")),
         _gate(287, BOW)],
    106: [("str", T_ITEM,
          "// P2: GrandHuntmastery+SunLord gate 313 coded below (127 open, declinable)\n"),
         _gate(313, GH_SL)],
    112: [("str", T_LINK,
          "// P2: -2 END spell cost coded below (was prose-only in draft; single ->174 kept)\n"
          + _loss(2))],
    120: [("str", T_ITEM,
          "// P2: Bow possession gate 287 coded below (64 open, declinable; bow-strict firing is a later bow phase)\n"),
         _gate(287, BOW)],
    123: [("str", T_ITEM,
          _fp("loud RNT margin note for sect45 coded P1 (b17_tagazin_margin); no item/gold txn"))],
    126: [("str", T_LINK,
          "// P2: -3 kept as coded (fall; single ->36 kept)\n")],
    128: [("str", T_ITEM,
          "// P2: Power Spike recorded as Special coded (forced take; discard-in-favour at full Special cap not modelled, B16 precedent; single ->200 kept)\n"
          + _forced_special("b17_has_power_spike", "Power Spike"))],
    137: [("str", T_ITEM,
          "// P2: FP no txn beyond P1 coding (two-handed gate + SunLord temp exemption coded P1 via b17_twohand_gate/delta137; combat win ->82 kept)\n")],
    138: [("str", T_ITEM + T_LINK,
          "// P2: lose all Backpack items except spaces 4/6 coded as lose-down-to-2-slots (exact kept list positions inexpressible with unordered toggles; single ->304 kept)\n"
          + _lose_all_but(2))],
    141: [("str", T_ITEM,
          "// P2: Telegnosis gate 286 coded below (226 open, declinable); crystal weapons are scenery here, explicitly not taken\n"),
         _gate(286, "b17_has_gm(Telegnosis) == 1")],
    144: [("str", T_LINK,
          "// P2: -4 kept as coded (single ->302 kept)\n")],
    150: [("str", T_GOLD,
          "// P2: FP no gold txn (gold word is a skin-colour simile, no amount); previous-adventure Plane leg 205/227 left open (completed-books state deferred, B16 sect93 precedent)\n")],
    152: [("str", T_ITEM,
          "// P2: chamber list takes Small Sack/Stone Bowl/Spyglass/Iron Key/Coil of Oiled Rope coded below as sequential Backpack choices (keep-any list, B16 pattern); GrandHuntmastery+SunLord gate 9 coded below (122 open, declinable)\n"
          + _tl_pack("b17_has_small_sack", "Small Sack")
          + _tl_pack("b17_has_stone_bowl", "Stone Bowl")
          + _tl_pack("b17_has_spyglass", "Spyglass")
          + _tl_pack("b17_has_iron_key", "Iron Key")
          + _tl_pack("b17_has_coil_rope", "Coil of Oiled Rope")),
         _gate(9, GH_SL)],
    155: [("str", T_LINK,
          "// P2: restore END lost so far coded as basic full restore (P3 actual-delta upgrade; single ->345 kept)\n"
          + _restore_full())],
    158: [("str", T_ITEM,
          "// P2: -2 kept as coded; FP no item txn (panel/door/lockplate scenery; choices 322/299 kept open)\n")],
    165: [("str", T_ITEM,
          "// P2: GrandHuntmastery+SunLord gate 9 coded below (122 open, declinable)\n"),
         _gate(9, GH_SL)],
    169: [("str", T_ITEM + T_LINK,
          "// P2: lose 2 Backpack items coded deterministic lose-two (spaces 4/6 inexpressible with unordered toggles; single ->304 kept)\n"
          + _lose_n(2))],
    171: [("str", T_ITEM,
          "// P2: erase-all coded below (all hand weapons + Backpack incl. Meals + per-book Special toggles, Platinum Amulet kept; toolkit special LIST retained, see decisions.log; R2 sp171 counts Quiver (cleared below) and prints name it); KaiAlchemy gate 112 + MagiMagic gate 46 coded below (148 open, declinable)\n"
          + "~ temp nw171 = LIST_COUNT(weapons)\n"
          + "~ temp pk171 = pack_used()\n"
          + "~ temp sp171 = b17_has_onyx_key + b17_has_green_gem + b17_has_power_spike + b17_has_korlinium + b17_has_dessi + b17_has_quiver\n"
          + "~ weapons = ()\n"
          + "~ pack = ()\n"
          + "~ laumspur = 0\n"
          + "~ meals = 0\n"
          + "~ b17_has_rope = 0\n"
          + "~ b17_has_sabito = 0\n"
          + "~ b17_has_stone_bowl = 0\n"
          + "~ b17_has_crystal_tiara = 0\n"
          + "~ b17_has_coil_rope = 0\n"
          + "~ b17_has_small_sack = 0\n"
          + "~ b17_has_spyglass = 0\n"
          + "~ b17_has_iron_key = 0\n"
          + "~ b17_has_quiver = 0\n"
          + "~ b17_has_onyx_key = 0\n"
          + "~ b17_has_green_gem = 0\n"
          + "~ b17_has_power_spike = 0\n"
          + "~ b17_has_korlinium = 0\n"
          + "~ b17_has_dessi = 0\n"
          + "{ nw171 > 0:\n"
          + "    {\"\"}**Erased {nw171} hand weapons. Weapons: {weapons}.**\n"
          + "}\n"
          + "{ nw171 == 0:\n"
          + "    {\"\"}**No hand weapons to erase. Weapons: {weapons}.**\n"
          + "}\n"
          + "{ pk171 > 0 or sp171 > 0:\n"
          + "    {\"\"}**Lost Backpack items, Special Items and Quiver (Platinum Amulet kept). Pack: {pack_used()}.**\n"
          + "}\n"
          + "{ pk171 == 0 and sp171 == 0:\n"
          + "    {\"\"}**No Backpack items, Special Items or Quiver to lose (Platinum Amulet kept).**\n"
          + "}\n"),
         _gate(112, "b17_has_gm(KaiAlchemy) == 1"),
         _gate(46, "b17_has_gm(MagiMagic) == 1")],
    173: [("str", T_ITEM,
          _fp("terminal death ending kept (Sommerswerd/Deathstaff named in scene only)"))],
    174: [("str", T_ITEM,
          "// P2: FP no txn (bare-hands 243 / mind-Disciplines 336 legs kept open; the mind leg reads the retained set every Grand Master holds, so no discipline gate is coded)\n")],
    179: [("str", T_LINK,
          _fp("plain transit ->338 kept"))],
    180: [("str", T_ITEM + T_NAV,
          "// P2: Onyx Key possession gate 307 + KaiAlchemy-or-GrandNexus gate 86 coded below (268 open incl. not-wish leg, declinable)\n"),
         _gate(307, "b17_has_onyx_key == 1"),
         _gate(86, "b17_has_gm(KaiAlchemy) == 1 or b17_has_gm(GrandNexus) == 1")],
    184: [("str", T_ITEM,
          "// P2: -5 kept as coded; erase 3 Backpack items of own choosing coded as deterministic lose-three (single ->146 kept)\n"
          + _lose_n(3))],
    185: [("str", T_ITEM,
          _fp("GrandHuntmastery-or-GrandPathsmanship +3 RNT coded P1; helm is foe-held, no player take"))],
    192: [("str", T_ITEM,
          "// P2: Onyx Key erased coded below (used on the lock); KaiAlchemy gate 136 coded below (climb 297 / run 211 legs kept open)\n"
          + _erase_special("b17_has_onyx_key", "Onyx Key")),
         _gate(136, "b17_has_gm(KaiAlchemy) == 1")],
    193: [("str", T_ITEM,
          _fp("plain transit ->250 kept"))],
    194: [("str", T_ITEM,
          "// P2: Korlinium Scabbard recorded as Special coded (forced take handed over; single ->22 kept)\n"
          + _forced_special("b17_has_korlinium", "Korlinium Scabbard"))],
    199: [("str", T_NAV,
          "// P2: Onyx Key possession gate 192 coded below (71 open, declinable)\n"),
         _gate(192, "b17_has_onyx_key == 1")],
    200: [("str", T_ITEM,
          _fp("plain divert ->90 kept"))],
    201: [("str", T_ITEM,
          _fp("rank-mod RNT coded P1; no item txn"))],
    204: [("str", T_ITEM + T_LINK,
          "// P2: Onyx Key optional take coded below as Special choice (single ->34 kept)\n"
          + _tl_special("b17_has_onyx_key", "Onyx Key"))],
    211: [("str", T_LINK,
          "// P2: -10 kept as coded (single ->315 kept)\n")],
    213: [("str", T_ITEM + T_LINK,
          _fp("numbered riddle divert coded P1 (Answer 20 ->20, else ->199); no txn"))],
    214: [("str", T_GOLD,
          _fp("gold words are flame/spark colour only, no amount or payment (undead-double combat coded P1; win ->290 kept)"))],
    216: [("str", T_LINK,
          _fp("threshold combat coded P1; no txn"))],
    218: [("str", T_ITEM,
          _fp("GrandHuntmastery-or-GrandPathsmanship +3 RNT coded P1; helm is foe-held"))],
    220: [("str", T_ITEM + T_LINK,
          "// P2: Dessi Stone fitted into weapon coded below (permanent toggle; double damage vs undead foes via the P2 combat reader + undead-foe flags; single ->22 kept)\n"
          + "{ b17_has_dessi == 0:\n"
          + "    ~ b17_has_dessi = 1\n"
          + "    {\"\"}**Recorded Dessi Stone in your Weapon (double damage against undead).**\n"
          + "}\n")],
    222: [("str", T_ITEM,
          "// P2: FP no txn (bare-hands 243 / mind-Disciplines 336 legs kept open; retained-set leg, no discipline gate coded, cf. sect174)\n")],
    225: [("str", T_ITEM + T_NAV,
          "// P2: Rope possession gate 246 coded below (344 open, declinable)\n"),
         _gate(246, "b17_has_rope == 1")],
    226: [("str", T_ITEM,
          _fp("crystal sword examined and replaced, explicitly not taken; single ->7 kept"))],
    229: [("str", T_EVADE,
          "// P2: evade-deferred resolved as pre-combat branch (evade ->259 / fight ->145 kept open; the sect145 combat evade-after-6 rule is coded P1 inside sect145)\n")],
    232: [("str", T_LINK,
          "// P2: -5 kept as coded (single ->36 kept)\n")],
    234: [("str", T_ITEM + T_EVADE,
          "// P2: Kai-surge footnote cost -1 END coded below (fn14); evade-deferred resolved as pre-combat branch (evade ->256 / fight ->35 kept open; sect35 combat rules coded P1)\n"
          + _loss(1))],
    236: [("str", T_EVADE,
          "// P2: evade-deferred resolved as pre-combat branch (fight ->260 / evade ->163 kept open; sect260 combat coded P1)\n")],
    245: [("str", T_ITEM + T_LINK,
          "// P2: -5 kept as coded (single ->330 kept)\n")],
    246: [("str", T_ITEM,
          _fp("Rope used with no erase instruction (Rope retained); GH+2 RNT coded P1"))],
    250: [("str", T_ITEM,
          _fp("plain divert ->162 kept"))],
    252: [("str", T_ITEM,
          _fp("plain divert ->200 kept"))],
    253: [("str", T_ITEM,
          "// P2: GrandHuntmastery+SunThane gate 312 coded below (184 open, declinable)\n"),
         _gate(312, GH_ST)],
    255: [("str", T_LINK,
          "// P2: -2 kept as coded (single ->302 kept)\n")],
    258: [("str", T_ITEM,
          "// P2: FP no txn (bare-hands 243 / mind-Disciplines 336 legs kept open; retained-set leg, cf. sect174)\n")],
    262: [("str", T_ITEM,
          "// P2: FP no txn (rod explicitly not taken; bare-hands 243 / mind-Disciplines 336 legs kept open, cf. sect174)\n")],
    265: [("str", T_ITEM,
          "// P2: -10 kept as coded; Bow possession gate 287 + KaiSurge gate 96 coded below (64 open, declinable)\n"),
         _gate(287, BOW), _gate(96, KS)],
    266: [("str", T_ITEM,
          "// P2: GrandPathsmanship gate 202 coded below (107 open, declinable)\n"),
         _gate(202, "b17_has_gm(GrandPathsmanship) == 1")],
    268: [("str", T_ITEM,
          "// P2: Onyx Key recorded as Special coded (forced take before the P1 RNT roll; max-Special discard not modelled)\n"
          + _forced_special("b17_has_onyx_key", "Onyx Key"))],
    269: [("str", T_ITEM,
          _fp("terminal death ending kept"))],
    270: [("str", T_MEAL + T_ITEM + T_LINK,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b17_require_meal; P3 upgrades variants; single ->335 kept)\n"
          + _meal_code(270))],
    272: [("str", T_ITEM,
          "// P2: KaiAlchemy+SunKnight gate 230 coded below (3 open, declinable)\n"),
         _gate(230, KA_SK)],
    276: [("str", T_LINK,
          "// P2: -1 kept as coded (single ->36 kept)\n")],
    280: [("str", T_ITEM,
          "// P2: -1 kept as coded (single ->12 kept)\n")],
    281: [("str", T_ITEM,
          _fp("combat coded P1 (Arrow fired/shattered in narrative with no erase instruction, no arrow spend coded); Somm-win routing coded P1")),
         _undead_foe()],
    282: [("str", T_ITEM,
          "// P2: Platinum Amulet recorded as Special coded (forced take; max-Special discard exempt per source; single ->57 kept)\n"
          + _forced_special("b17_has_platinum_amulet", "Platinum Amulet"))],
    283: [("str", T_EVADE,
          "// P2: evade-deferred resolved as pre-combat branch (evade ->98 kept open; fight legs route to P1-coded combats downstream); Bow possession gate 244 coded below (115 open, declinable)\n"),
         _gate(244, BOW)],
    285: [("str", T_ITEM,
          "// P2: Rope erased coded below before the combat (explicit Backpack erase in source; combat coded P1, win ->67 kept)\n"
          + _erase_pack("b17_has_rope", "Rope"))],
    287: [("str", T_ITEM,
          _fp("combat coded P1 (Arrow fired/shattered in narrative with no erase instruction, no arrow spend coded); Somm/win-rounds routing coded P1")),
         _undead_foe()],
    289: [("str", T_ITEM,
          _fp("south/west plain choices 165/266 kept open"))],
    290: [("str", T_ITEM,
          _fp("plain divert ->196 kept"))],
    295: [("str", T_ITEM,
          _fp("plain divert ->78 kept"))],
    298: [("str", T_MEAL,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b17_require_meal; P3 upgrades variants; single ->320 kept)\n"
          + _meal_code(298))],
    299: [("str", T_ITEM,
          _fp("plain divert ->8 kept"))],
    300: [("str", T_ITEM,
          "// P2: KaiScreen+SunThane gate 223 + KaiScreen-below-SunThane gate 131 coded below (no-Discipline leg 24 open, declinable)\n"),
         _gate(223, "b17_has_gm(KaiScreen) == 1 and b17_is_sun_thane() == 1"),
         _gate(131, "b17_has_gm(KaiScreen) == 1 and b17_is_sun_thane() == 0")],
    301: [("str", T_ITEM,
          _fp("GrandHuntmastery-or-GrandPathsmanship +3 RNT coded P1"))],
    306: [("str", T_ITEM,
          "// P2: FP no txn (bare-hands 243 / mind-Disciplines 336 legs kept open; retained-set leg, cf. sect174)\n")],
    307: [("str", T_LINK,
          "// P2: FP no txn beyond Onyx Key retention (key use/possession wired at sects86/204/268 takes + sects180/199 gates; single ->120 kept)\n")],
    309: [_hdr(309, "Sabito possession gate 13 coded below (274 open, declinable; sect13 consumes the Sabito)"),
         _gate(13, "b17_has_sabito == 1")],
    312: [("str", T_ITEM,
          "// P2: erase 2 Backpack items of own choosing coded as deterministic lose-two (single ->146 kept)\n"
          + _lose_n(2))],
    314: [("str", T_MEAL,
          "// P2: meal structure GrandHuntmastery-exempt basic coded below (b17_require_meal; P3 upgrades variants; single ->153 kept)\n"
          + _meal_code(314))],
    316: [("str", T_ITEM,
          _fp("terminal death ending kept"))],
    320: [("str", T_ITEM,
          _fp("left/right plain choices 106/292 kept open"))],
    322: [("str", T_ITEM + T_LINK,
          _fp("numbered riddle divert coded P1 (Answer 100 ->100, else ->84); no txn"))],
    323: [("str", T_ITEM,
          _fp("Rope lasso with no erase instruction (Rope retained); GH+1 RNT coded P1"))],
    325: [("str", T_ITEM + T_LINK,
          "// P2: -2 kept as coded (single ->330 kept)\n")],
    326: [("str", T_LINK,
          "// P2: -2 kept as coded (single ->62 kept)\n")],
    330: [("str", T_ITEM + T_NAV,
          "// P2: Bow possession gate 281 + KaiSurge+GrandGuardian gate 234 coded below (60 open, declinable; bow-strict firing is a later bow phase)\n"),
         _gate(281, BOW), _gate(234, KS_G)],
    331: [("str", T_ITEM,
          "// P2: -3 kept as coded (single ->108 kept)\n")],
    334: [("str", T_ITEM,
          _fp("crystal sword examined and replaced, explicitly not taken; single ->7 kept"))],
    338: [("str", T_ITEM,
          _fp("south/west plain choices 165/266 kept open"))],
    341: [("str", T_LINK,
          _fp("threshold combat coded P1; no txn"))],
    343: [("str", T_ITEM,
          "// P2: GrandHuntmastery+SunLord gate 9 coded below (122 open, declinable)\n"),
         _gate(9, GH_SL)],
    349: [("str", T_ITEM,
          "// P2: previous-adventure Isle-of-Ghosts leg 311 left open (completed-books state deferred, B16 sect93 precedent; Green Gem possession itself is sect98-gated); Not leg 80 kept open\n")],
}

# P2: Dessi undead-foe flags at undead combat sects coded P1 (maintext
# undead census intersect the 52 combat list; sect214 excluded - its
# unconditional fn13 double is P1-coded and the Dessi reader guards
# against stacking). Flag line inserted before the combat call.
UNDEAD_FOE_SECTS = [23, 31, 35, 42, 50, 89, 96, 110, 121, 125, 130, 132,
                    167, 239, 242, 243, 260, 264, 275, 277, 279, 288, 310, 336]
for _sid in UNDEAD_FOE_SECTS:
    PATCHES.setdefault(_sid, []).extend([
        _hdr(_sid, "undead foe flag for the Dessi reader coded below (combat coded P1; no effect without the sect220 Dessi Stone)"),
        _undead_foe()])

# R3: survivor prints for draft-coded fixed END losses (B16 R1 pattern;
# amounts unchanged; print block mirrors the _loss shape at sects46/112/234).
SURVIVOR_LOSS = {4: 2, 8: 10, 11: 2, 24: 8, 25: 10, 44: 3, 47: 3, 49: 3,
                 52: 10, 66: 6, 87: 2, 93: 1, 126: 3, 136: 3, 143: 4,
                 144: 4, 158: 2, 184: 5, 187: 4, 203: 2, 211: 10, 231: 5,
                 232: 5, 245: 5, 255: 2, 265: 10, 276: 1, 280: 1, 281: 2,
                 291: 2, 297: 5, 325: 2, 326: 2, 331: 3, 342: 2}
for _sid, _n in SURVIVOR_LOSS.items():
    _anchor = ("~ lw_end = lw_end - %d\n" % _n + "~ check_death()\n"
               + "{lw_dead:\n    -> game_over\n}\n")
    _block = ("{lw_dead == 0:\n"
              + "    {\"\"}**Lost %d ENDURANCE. (END: {lw_end})**\n" % _n
              + "}\n")
    PATCHES.setdefault(_sid, []).append(
        ("regex", re.escape(_anchor),
         _anchor + "// P2: survivor print (R3; amount as drafted)\n" + _block))

def split_pass(errors):
    """Split sect1 into pages (cut block per sid)."""
    targets = {1: (5,)}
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
                              draft_hint="run draft.py --book 17 first (then enrich_p1)")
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
    for _sid, _need in ((270, "b17_require_meal()"), (298, "b17_require_meal()"),
                        (314, "b17_require_meal()"),
                        (220, "b17_has_dessi = 1"), (63, "b17_pay_gold(gold)"),
                        (63, "b17_lose_n_pack_items(2)"),
                        (16, "~ lw_end = lw_end + 3"),
                        (1, "split long"), (1, "b17_has_platinum_amulet == 1"),
                        (15, "b17_has_rope == 1"), (98, "b17_has_green_gem == 1"),
                        (180, "b17_has_onyx_key == 1"), (199, "b17_has_onyx_key == 1"),
                        (225, "b17_has_rope == 1"),
                        (86, "b17_has_onyx_key = 1"), (268, "b17_has_onyx_key = 1"),
                        (58, "[Take Onyx Key.]"), (204, "[Take Onyx Key.]"),
                        (103, "b17_has_onyx_key = 0"), (192, "b17_has_onyx_key = 0"),
                        (88, "[Take Green Gem.]"),
                        (282, "b17_has_platinum_amulet = 1"),
                        (128, "b17_has_power_spike = 1"),
                        (194, "b17_has_korlinium = 1"),
                        (73, "b17_has_stone_bowl = 1"), (152, "b17_has_iron_key = 1"),
                        (13, "b17_has_sabito = 0"), (309, "b17_has_sabito == 1"),
                        (285, "b17_has_rope = 0"),
                        (68, "b17_lose_all_but_pack(3)"), (138, "b17_lose_all_but_pack(2)"),
                        (169, "b17_lose_n_pack_items(2)"), (312, "b17_lose_n_pack_items(2)"),
                        (184, "b17_lose_n_pack_items(3)"),
                        (171, "~ weapons = ()"), (171, "b17_has_gm(KaiAlchemy) == 1"),
                        (171, "b17_has_gm(MagiMagic) == 1"),
                        (155, "~ lw_end = lw_end_max"),
                        (46, "~ lw_end = lw_end - 2"), (234, "~ lw_end = lw_end - 1"),
                        (106, "b17_is_sun_lord()"), (152, "b17_is_sun_lord()"),
                        (165, "b17_is_sun_lord()"), (343, "b17_is_sun_lord()"),
                        (253, "b17_is_sun_thane()"), (300, "b17_is_sun_thane()"),
                        (300, "b17_is_sun_thane() == 0"),
                        (272, "b17_is_sun_knight()"),
                        (330, "b17_has_gm(KaiSurge) == 1"),
                        (330, "b17_bow_held() == 1"),
                        (141, "b17_has_gm(Telegnosis) == 1"),
                        (266, "b17_has_gm(GrandPathsmanship) == 1"),
                        (23, "~ b17_undead_foe = 1"), (50, "~ b17_undead_foe = 1"),
                        (281, "~ b17_undead_foe = 1"), (287, "~ b17_undead_foe = 1")):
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
