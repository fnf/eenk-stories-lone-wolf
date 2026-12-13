#!/usr/bin/env python3
"""P3 wizard validation + meal/RNT/Curing upgrades for Book 21 draft
(idempotent, stdlib only).

Re-derived for B21 from B21 source (Dec 10; see decisions.log p3-*/wiz-*).
B20 P3 method mirrored (meal hunted prints loud, fail-loud rules census
of the wizard block, generic Curing pass); every sect number/amount
below is B21-censused, never copied from B20. The wizard block itself
is rules.ink-side (re-derived at P3 from B21 frontmatter XHTML
gamerulz/discplnz/equipmnt/kainame/levels -- see decisions.log wiz-*);
this pass patches the 12 meal sects + the 15 deferred RNT sects and
fail-loud validates the rules-side census (Senior 5-of-16 quota, GWM 1,
kit 5-of-10 max-2-Weapons with Flute in/Broadsword out, Kai Weapon
1-of-10-or-RNT +5, NO Veteran/Sommerswerd/Platinum wizard steps,
capped Curing tick, full VAR reset audit).

Meals (B21 census p2-meals, held + re-censused at P3): exactly 12
forced GrandHuntmastery-exempt sects 23/99/104/109/137/185/188/213/
241/262/314/349 (source: eat a Meal or lose 3 ENDURANCE unless Grand
Huntmastery), all coded P2 via b21_require_meal with the identical raw
template (hunt -> eat 1 Meal -> starve -3, actual starve delta);
hunted print upgraded loud here (B19/B20 P3 form). Meal-gain sects
132/242/249/330/347 and the sect253 Meal-buy loop were coded at P2
(no print upgrade due). Re-census at P3: word-boundary Meal source
hits are the 12 forced sects + sect253 (buy) + sect347 (fruit gain)
only; no plain forced-eat or GH+GN variant sect exists to add.

RNT-15 (p2-rnt deferral, coded here): sects 46/51/98/126/136/156/170/
197/212/244/260/270/322/337/345, silent pick/roll shape matching the
B21 P2-coded RNT sects 55/91/157/283 (discipline/GWM-Bow/END-threshold
mods applied to the total, bands divert; no loud pick print -- the
draft RNT sects are silent too). Sect51/197 carry the source
spend-END choice (+1 per 1 END deducted, player-chosen amount) coded
as a deduct-choice loop with death guard. The mech-item TODOs on
sects126/212 are consumed here as FP (enemy bowman arrow-flight
narrative, no player item txn in either source text).

Curing (P3, supersedes the B20-clone uncapped tick in rules.ink):
discplnz Curing entry restores 1 END per section with no combat,
capped at 10 END per adventure. rules.ink b21_curing_tick(fought)
carries the b21_curing_used accumulator cap; this pass wires it on
every end_section_healing(0) knot (generic pass, B19/B20 mechanism).
Census on generated chunks: end_section_healing(0) 327 / (1) 23,
disjoint per knot, every knot has exactly one.

Healers otherwise: Laumspur is a kit item here (+4 END after combat,
1 dose; drink_b21_laumspur/offer machinery already in rules.ink,
tunnelled x2 from the plain+temp combat clones) -- validated, not
added. Alether drink hook stays P5 (p2-shops).

Wizard (rules.ink-side, re-derived at P3): CS RNT+25 / END RNT+30 /
Gold RNT+20 (max 29 at entry, under the 50 pouch cap enforced
adventure-side via add_gold), Kai name generate-or-
create stage (kainame Tables A/B), exactly 5 of 16 GM disciplines
(12 prior pool + Astrology/Herbmastery/Elementalism/Bardsmanship;
new-discipline gate toggles synced by b21_sync_new_discs), GWM
exactly 1 mastery (Senior), kit exactly 5 of 10 in equipmnt order
Quarterstaff/Bow/Quiver-6/Flute/Dagger/Sword/2 Meals/Rope/Laumspur/
Axe (Broadsword OUT, Flute IN vs B20; only two may be Weapons, Bow
counts via b21_wiz_weapons_total), Kai Weapon 1-of-10 or RNT-generate
(+5 CS base in b21_effective_cs, situational +6..+9 INERT per P0;
counts as Special in addition to 2 Weapons). Rank static Kai Grand
Master Senior (no derived tiers). NO Veteran path / carry-over /
Sommerswerd / Platinum wizard grants (series reset). Moonstone is
forced at sect1 (P2), never granted by the wizard.

Requires book21/rules.ink P3 wizard block (b21_wiz_reset incl.
b21_reset_gear + b21_sync_new_discs + capped b21_curing_tick,
new_character/new_character_new with name/kai stages) before
inklecate. Bare **bold**; fix_bold_cond guards later.

Idempotent: knots with `// P3:` skip explicit. Fails loudly (exit 1)
if pattern missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK21 = HERE.parent
FULL = BOOK21 / "build" / "full"
CHUNKS = book_paths(BOOK21).chunks
RULES = BOOK21 / "rules.ink"

MARKER = "// P3:"

# Meal census: 12 forced GH-exempt sects (p2-meals, identical template).
MEAL_GH = [23, 99, 104, 109, 137, 185, 188, 213, 241, 262, 314, 349]


def _meal_gh_p3(sid):
    hunted_old = '    {""}**Hunted a meal (Grand Huntmastery).**\n'
    hunted_new = '    {""}**Hunted a meal (Grand Huntmastery). (END: {lw_end})**\n'
    old_temp = "~ temp ate%d = b21_require_meal()\n" % sid
    new_temp = ("// P3: meal Grand Huntmastery hunt-first loud END "
                "(raw template; plain 0, GHGN 0; B21 P3 upgrade, exits kept)\n"
                + old_temp)
    return [("str", old_temp, new_temp), ("str", hunted_old, hunted_new)]


PATCHES = {}
for sid in MEAL_GH:
    PATCHES[sid] = _meal_gh_p3(sid)

# --- RNT-15 (p2-rnt deferral) -------------------------------------------------
# Silent pick/roll shape per B21 P2 sects55/91/157/283 (variable named
# roll<SID> so qa_full rnt_partition parses band thresholds -- B20 shape;
# P2 tot naming only ever fed 2-way bands, which partition vacuously):
# roll_rnt(), apply discipline/GWM-Bow/END-threshold mods, divert on bands.


def _bands(sid, var, bands):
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


def _mod_gm(sid, disc, amt):
    return ("{ b21_has_gm(%s) == 1:\n    ~ roll%d = roll%d + %d\n}\n"
            % (disc, sid, sid, amt))


def _mod_gwm_bow(sid):
    return ("{ b21_gwm_bow() == 1:\n    ~ roll%d = roll%d + 5\n}\n"
            % (sid, sid))


def _mod_end_ge(sid, n, amt):
    return ("{ lw_end >= %d:\n    ~ roll%d = roll%d + %d\n}\n"
            % (n, sid, sid, amt))


def _mod_end_le(sid, n, amt):
    return ("{ lw_end <= %d:\n    ~ roll%d = roll%d - %d\n}\n"
            % (n, sid, sid, amt))


def _bands_regex(sid, dests, mech_item=False):
    pat = ""
    if mech_item:
        pat += r"// TODO\(mech-item\)\n"
    pat += r"// TODO\(hand-rnt\)\n"
    for d in dests:
        pat += r"\+ \[[^\n]*?-> sect%d\n" % d
    return pat


def _rnt_patch(sid, comment, mods, bands, dests, mech_item=False):
    head = "// P3: RNT band coded (%s; silent shape per B21 P2 RNT sects)\n" % comment
    if mech_item:
        head += ("// P3: mech-item TODO consumed (FP: enemy bowman arrow-flight "
                 "narrative, no player item txn in source)\n")
    body = (head
            + "~ temp pick%d = roll_rnt()\n" % sid
            + "~ temp roll%d = pick%d\n" % (sid, sid)
            + mods
            + _bands(sid, "roll%d" % sid, bands))
    PATCHES[sid] = [("regex", _bands_regex(sid, dests, mech_item), body)]


def _spend_patch(sid, gh_amt, bands, dests):
    # Source spend choice: +1 per 1 END the player elects to deduct.
    # Coded as a deduct-choice loop (1/5/10 END, each death-guarded;
    # choices hidden when END cannot cover the deduction), Stop falls
    # through to the bands gather. GrandHuntmastery silent mod (sect51
    # +3) is applied to the initial total before the loop.
    mods = ""
    if gh_amt:
        mods = _mod_gm(sid, "GrandHuntmastery", gh_amt)
    head = ("// P3: RNT band coded (%sspend-END choice +1 per 1 END deducted, "
            "player-chosen via deduct loop below; silent shape per B21 P2 RNT sects)\n"
            % ("GrandHuntmastery+%d + " % gh_amt if gh_amt else ""))
    body = (head
            + "~ temp pick%d = roll_rnt()\n" % sid
            + "~ temp roll%d = pick%d\n" % (sid, sid)
            + mods
            + "- (spend%d)\n" % sid
            + '{""}**Score {roll%d}. Deduct ENDURANCE for +1 each? (END: {lw_end})**\n' % sid)
    for amt in (1, 5, 10):
        body += ("+ { lw_end > %d } [Deduct %d END (+%d).] **Deduct %d END (+%d).** ->\n"
                 % (amt, amt, amt, amt, amt))
        body += ("    ~ lw_end = lw_end - %d\n"
                 "    ~ roll%d = roll%d + %d\n"
                 "    ~ check_death()\n"
                 "    {lw_dead:\n"
                 "        -> game_over\n"
                 "    }\n"
                 '    {""}**Deducted %d END. Score {roll%d}. (END: {lw_end})**\n'
                 "    -> spend%d\n"
                 % (amt, sid, sid, amt, amt, sid, sid))
    body += ("+ [Stop deducting.] **Stop deducting.** -> bands%d\n" % sid
             + "- (bands%d)\n" % sid
             + _bands(sid, "roll%d" % sid, bands))
    PATCHES[sid] = [("regex", _bands_regex(sid, dests), body)]


# Bands verified Dec 10 against source Pick-a-number + mod sentences and
# draft choice legs (sects/targets only, decisions p3-rnt).
_rnt_patch(46, "Assimilance+3 <=4->135 else->4",
           _mod_gm(46, "Assimilance", 3),
           [(4, 135), (None, 4)], [135, 4])
_spend_patch(51, 3, [(1, 342), (7, 15), (None, 203)], [342, 15, 203])
_rnt_patch(98, "GrandHuntmastery+2-may END>=20+2-may END<=10-2 <=4->57 else->312",
           _mod_gm(98, "GrandHuntmastery", 2) + _mod_end_ge(98, 20, 2)
           + _mod_end_le(98, 10, 2),
           [(4, 57), (None, 312)], [57, 312])
_rnt_patch(126, "Assimilance+3 END<=20-2 <=2->238 <=6->84 else->284",
           _mod_gm(126, "Assimilance", 3) + _mod_end_le(126, 20, 2),
           [(2, 238), (6, 84), (None, 284)], [238, 84, 284], mech_item=True)
_rnt_patch(136, "GWM-Bow+5 END<=15-1 <=4->320 else->296",
           _mod_gwm_bow(136) + _mod_end_le(136, 15, 1),
           [(4, 320), (None, 296)], [320, 296])
_rnt_patch(156, "AnimalMastery+3 <=1->276 <=6->29 else->86",
           _mod_gm(156, "AnimalMastery", 3),
           [(1, 276), (6, 29), (None, 86)], [276, 29, 86])
_rnt_patch(170, "GWM-Bow+5 <=7->348 else->59",
           _mod_gwm_bow(170),
           [(7, 348), (None, 59)], [348, 59])
_spend_patch(197, 0, [(2, 70), (6, 246), (None, 305)], [70, 246, 305])
_rnt_patch(212, "Assimilance+3 END<=20-2 <=2->238 <=6->84 else->284",
           _mod_gm(212, "Assimilance", 3) + _mod_end_le(212, 20, 2),
           [(2, 238), (6, 84), (None, 284)], [238, 84, 284], mech_item=True)
_rnt_patch(244, "GWM-Bow+5 <=5->71 else->49",
           _mod_gwm_bow(244),
           [(5, 71), (None, 49)], [71, 49])
_rnt_patch(260, "GrandHuntmastery+1 END>=20+1 END<=15-1 <=3->120 <=6->43 else->60",
           _mod_gm(260, "GrandHuntmastery", 1) + _mod_end_ge(260, 20, 1)
           + _mod_end_le(260, 15, 1),
           [(3, 120), (6, 43), (None, 60)], [120, 43, 60])
_rnt_patch(270, "GrandHuntmastery+2 <=3->112 <=7->9 else->259",
           _mod_gm(270, "GrandHuntmastery", 2),
           [(3, 112), (7, 9), (None, 259)], [112, 9, 259])
_rnt_patch(322, "GWM-Bow+5 <=3->81 <=6->154 else->222",
           _mod_gwm_bow(322),
           [(3, 81), (6, 154), (None, 222)], [81, 154, 222])
_rnt_patch(337, "GrandPathsmanship+3 Telegnosis+1 <=2->32 <=4->196 <=7->256 else->111",
           _mod_gm(337, "GrandPathsmanship", 3) + _mod_gm(337, "Telegnosis", 1),
           [(2, 32), (4, 196), (7, 256), (None, 111)], [32, 196, 256, 111])
_rnt_patch(345, "GWM-Bow+5 END<=10-2 <=4->266 else->279",
           _mod_gwm_bow(345) + _mod_end_le(345, 10, 2),
           [(4, 266), (None, 279)], [266, 279])

RNT15 = [46, 51, 98, 126, 136, 156, 170, 197, 212, 244, 260, 270, 322, 337, 345]

# Parity-dead item toggles (0 B21 hits/gains/gates/setters in chunks or
# wizard; declared in rules for clone parity, reset in b21_reset_gear,
# NEVER set): B20 parity list re-censused for B21 -- spyglass/tinderbox/
# blanket/lantern EXCLUDED (live sect62 shop toggles at P2), rope/quiver/
# flute/hourglass etc LIVE (excluded). Silver Bow/Platinum/Skarn and the
# B20 carry-over toggles join the set (series reset, 0 B21 setters).
PARITY_DEAD = [
    "b21_has_sabito", "b21_has_stone_bowl", "b21_has_crystal_tiara",
    "b21_has_coil_rope", "b21_has_small_sack",
    "b21_has_iron_key", "b21_has_talisman_of_ishir",
    "b21_has_matho_potion", "b21_has_oede",
    "b21_has_boar_whip", "b21_has_hammer",
    "b21_has_mirror", "b21_has_tobacco",
    "b21_has_military_pass", "b21_has_map_palmyrion",
    "b21_has_flask_of_aquas", "b21_has_onyx_key", "b21_has_green_gem",
    "b21_has_power_spike", "b21_has_dessi", "b21_has_sun_crystal",
    "b21_has_silver_seal", "b21_has_helmet", "b21_has_breastplate",
    "b21_has_naphtha_bomb", "b21_has_platinum_ingot",
    "b21_has_iron_disc", "b21_has_bronze_disc", "b21_has_ruby_ring",
    "b21_has_gold_cup", "b21_has_black_clasp",
    "b21_has_wolfs_bane_amulet", "b21_has_silver_bow",
    "b21_has_platinum_amulet", "b21_has_skarn_ska", "b21_has_korlinium",
    "b21_has_vashna", "b21_has_helshezag", "b21_has_silver_bracers",
    "b21_has_jewelled_mace", "b21_has_kagonite",
    "b21_has_tome_of_darkness", "b21_has_kunae_ring",
    "b21_has_nzapok_amulet", "b21_has_scarab_wingless_dragon",
    "b21_has_blue_diamond", "b21_has_shamath_potion",
    "b21_has_muntaag_honey",
]


def generic_curing_pass(errors):
    # P3: Curing +1 per non-combat section, capped 10/adventure
    # (B19/B20 generic mechanism; B21 cap via b21_curing_used in the
    # tick fn). Every end_section_healing(0) knot gets
    # b21_curing_tick(0) after it; combat knots use healing(1) and are
    # disjoint (asserted in main). A combat call inside a healing(0)
    # knot FAILS LOUD instead (no duel analogue in B21).
    # Idempotent: knots already carrying the tick are skipped.
    gen_curing = []
    for fname in CHUNKS:
        pth = FULL / fname
        text = read_text(pth)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        for sid, _s, _e in spans:
            k = knots[sid]
            if "~ end_section_healing(0)" in k and "b21_curing_tick" not in k:
                n = k.count("~ end_section_healing(0)")
                if n != 1:
                    errors.append(f"sect{sid} curing-tick found {n}x (want 1x)")
                    continue
                if ("-> combat(" in k or "combat_temp(" in k
                        or "combat_win_branch(" in k
                        or "combat_capped(" in k or "combat_threshold(" in k):
                    errors.append(f"sect{sid} curing-tick skipped: combat knot with healing(0)")
                    continue
                knots[sid] = k.replace(
                    "~ end_section_healing(0)",
                    "~ end_section_healing(0)\n// P3: Curing +1/section non-combat (cap 10/adventure)\n~ b21_curing_tick(0)", 1)
                gen_curing.append(sid)
        out = [head]
        for sid, _s, _e in spans:
            out.append(knots[sid])
        new_text = "".join(out)
        if new_text != text:
            write_text(pth, new_text)
    print(f"p3: generic Curing knots count={len(gen_curing)}")
    return gen_curing


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P3 marker (bug)",
                              draft_hint="run draft.py --book 21 first (then enrich_p1, enrich_p2)")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    report_missing(PATCHES, set(patched) | set(skipped), errors)
    print(f"p3: patched={sorted(patched)} skipped={sorted(skipped)}")
    gen_curing = generic_curing_pass(errors)
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b21_require_meal", "function b21_curing_tick",
                 "{ b21_curing_used >= 10:", "~ b21_curing_used = b21_curing_used + 1",
                 "~ b21_curing_used = 0", "function drink_b21_laumspur",
                 "=== b21_offer_laumspur ===", "function b21_wiz_reset",
                 "function b21_reset_gear", "function b21_sync_new_discs",
                 "=== new_character_new ===", "~ b21_tagazin_margin = 0",
                 # Senior creation rolls (entry + reroll, assign-over)
                 "roll_rnt() + 25", "roll_rnt() + 30", "roll_rnt() + 20",
                 # 5-of-16 GM quota + new-discipline sync setters
                 "{ LIST_COUNT(grand_master) >= 5:", "Choose 5 Grand Master Disciplines",
                 "{5 - LIST_COUNT(grand_master)}", "Picked 5:",
                 "b21_gm_can_undo(5)", "b21_learn_gm(Astrology)",
                 "b21_learn_gm(Herbmastery)", "b21_learn_gm(Elementalism)",
                 "b21_learn_gm(Bardsmanship)", "~ b21_has_astrology = 1",
                 "~ b21_has_herbmastery = 1", "~ b21_has_elementalism = 1",
                 "~ b21_has_bardsmanship = 1",
                 # GWM Senior quota 1
                 "{ LIST_COUNT(b21_gwm) >= 1:", "choose 1 weapon (Senior mastery)",
                 "{1 - LIST_COUNT(b21_gwm)}", "Grand Weaponmastery 1:",
                 # Kit 5-of-10, max 2 Weapons
                 "kit_picks >= 5", "choose 5 items, only two of which may be Weapons",
                 "({5 - kit_picks} left)",
                 # Kai Weapon picker + random gen + CS modifier + Special count
                 "~ b21_kai_weapon = \"Spawnsmite\"", "~ b21_kai_weapon = \"Alema\"",
                 "~ b21_kai_weapon = \"Magnara\"", "~ b21_kai_weapon = \"Sunstrike\"",
                 "~ b21_kai_weapon = \"Kaistar\"", "~ b21_kai_weapon = \"Valiance\"",
                 "~ b21_kai_weapon = \"Ulnarias\"", "~ b21_kai_weapon = \"Raumas\"",
                 "~ b21_kai_weapon = \"Illuminatus\"", "~ b21_kai_weapon = \"Firefall\"",
                 "~ temp kai_rnt = roll_rnt()", "~ b21_kai_weapon_type = \"Broadsword\"",
                 "b21_kai_weapon != \"\" and b21_force_unarmed == 0",
                 # Kai name generate stage (kainame Tables A/B)
                 "~ b21_kai_name = \"Swift\"", "~ b21_kai_name = b21_kai_name + \"Blade\"",
                 "~ b21_kai_name = b21_kai_name + \"Shield\"",
                 # Wizard sync: flute (sect37 gate), bow, quiver/arrows
                 "~ b21_has_flute = 1", "~ b21_has_bow = 1",
                 "~ b21_has_quiver = 1", "~ b21_arrows = 6",
                 "~ b21_deliverance_used = 0"):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 wizard block first")
    if rules.count("~ pack_cap = 10") < 2:
        errors.append("rules.ink pack_cap=10 sites <2 (want new_character + wiz_reset, pre-offer)")
    if rules.count("Rank Kai Grand Master Senior") != 5:
        errors.append(f"rules.ink Rank Senior prints {rules.count('Rank Kai Grand Master Senior')}x (want 5)")
    if rules.count("-> b21_offer_laumspur ->") != 2:
        errors.append(f"rules.ink laumspur win-exit offers {rules.count('-> b21_offer_laumspur ->')}x (want 2: plain + temp combat clones)")
    if rules.count("roll_rnt() + 25") != 2 or rules.count("roll_rnt() + 30") != 2:
        errors.append("rules.ink CS/END rolls !=2 sites each (want entry + reroll only)")
    # R1 review asserts: Kai Weapon unarmed cancel + RetWM undo without
    # the Kai exclusion (one +4 cancel only; see rules comment), gold
    # rolls x2, new-disc sync sites x3 (pick entry pre-divert + review +
    # finish_kit), dead wm_pick undo gone (wm_review undo kept), full
    # GM16/GWM10 picker tokens, stale-GWM clears x3, kit weapon gates,
    # full Kai-name Tables A/B, toolkit Healing trap stays inert.
    if rules.count("roll_rnt() + 20") != 2:
        errors.append("rules.ink Gold rolls !=2 sites (want entry + reroll only)")
    if rules.count("~ b21_sync_new_discs()") != 3:
        errors.append("rules.ink b21_sync_new_discs calls !=3 (want pick entry + review + finish_kit)")
    _kaiq = chr(34) * 2
    _kai_cancel = ("{ b21_kai_weapon != " + _kaiq + " and b21_force_unarmed == 0 and "
                   "b21_has_retained(RetWeaponmastery) == 0 and suppress_unarmed == 0 and "
                   "LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:")
    if rules.count(_kai_cancel) != 1:
        errors.append("rules.ink Kai Weapon unarmed-penalty cancel want x1 (R1)")
    _retwm_old = ("{ b21_has_retained(RetWeaponmastery) == 1 and suppress_unarmed == 0 and "
                  "LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0 and "
                  "b21_kai_weapon == " + _kaiq + ":")
    if _retwm_old in rules:
        errors.append("rules.ink RetWM undo still excludes Kai holders (R1: drop the kai-empty term)")
    if rules.count("{ b21_has_retained(RetWeaponmastery) == 1 and suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:") != 1:
        errors.append("rules.ink RetWM undo block want x1 (R1)")
    if "+ { b21_gwm_can_undo(1) == 1 } [Undo last]" in rules:
        errors.append("rules.ink dead wm_pick Undo choice present (R1: can_undo(1) always 0 at quota 1)")
    if rules.count("+ [Undo last] **Undo last** -> b21_gwm_undo -> wm_pick") != 1:
        errors.append("rules.ink wm_review Undo choice want x1 (R1 kept)")
    for _tok in ("GrandWeaponmastery", "AnimalMastery", "Deliverance", "Assimilance",
                 "GrandHuntmastery", "GrandPathsmanship", "KaiSurge", "KaiScreen",
                 "GrandNexus", "Telegnosis", "MagiMagic", "KaiAlchemy", "Astrology",
                 "Herbmastery", "Elementalism", "Bardsmanship"):
        if rules.count("b21_learn_gm(%s)" % _tok) != 1:
            errors.append("rules.ink GM picker %s want exactly x1 b21_learn_gm (R1 completeness)" % _tok)
    for _tok in ("Axe", "Sword", "ShortSword", "Dagger", "Mace", "Quarterstaff",
                 "Spear", "Warhammer", "Broadsword", "Bow"):
        if rules.count("b21_gwm_learn(GWM_%s)" % _tok) != 1:
            errors.append("rules.ink GWM picker %s want exactly x1 b21_gwm_learn (R1 completeness)" % _tok)
    if rules.count("~ b21_gwm = ()") != 3:
        errors.append("rules.ink GWM clears !=3 (want wiz_reset + pick-loop stale clear + wm_check else)")
    if rules.count("b21_wiz_weapons_total() < 2") != 4:
        errors.append("rules.ink kit weapon-cap gates want x4 (Quarterstaff/Dagger/Sword/Axe; Bow via can_take_bow)")
    for _nm in ("Swift", "Sun", "True", "Bold", "Moon", "Sword", "Wise", "Storm", "Rune", "Brave"):
        if rules.count("~ b21_kai_name = " + chr(34) + _nm + chr(34)) != 1:
            errors.append("rules.ink Kai-name Table A %s want x1 (R1 completeness)" % _nm)
    for _nm in ("Blade", "Fire", "Hawk", "Heart", "Friend", "Star", "Dancer", "Helm", "Strider", "Shield"):
        if rules.count("b21_kai_name + " + chr(34) + _nm + chr(34)) != 1:
            errors.append("rules.ink Kai-name Table B %s want x1 (R1 completeness)" % _nm)
    if "disciplines += Healing" in rules or "b21_learn_gm(Healing)" in rules or "grand_master += Healing" in rules:
        errors.append("rules.ink Healing learn present (R1: toolkit healing would double-heal beside the capped tick)")
    # Series reset bans: no Veteran knot/path, no Somm/Platinum/Moonstone
    # wizard grants, no Broadsword kit grant (kai/GWM mentions stay).
    for banned in ("=== veteran_character ===", "=== choose_path ===",
                   "special += Sommerswerd", "~ add_weapon(Broadsword)",
                   "~ b21_has_platinum_amulet = 1", "~ b21_has_moonstone = 1",
                   "Rank Sun Prince", "Kai Grand Defender",
                   "(32-41)", "(44-53)", "choose 11 Grand Master",
                   "choose 4 Grand Master", "kit_picks >= 4",
                   "vet_sp_somm", "vet_pack_rope"):
        if banned in rules:
            errors.append(f"rules.ink has {banned} (want none: B20-clone Veteran/Defender residue or banned wizard grant)")
    for banned in ("offer_b21_alether",
                   "function b21_require_meal_plain",
                   "function b21_require_meal_ghgn"):
        if banned in rules:
            errors.append(f"rules.ink has {banned} (want none: P5 alether hook / 0 plain+GHGN meal sects)")
    # New-path kit slice: equipmnt order, Broadsword out / Flute in.
    _new_slice = rules[rules.find("=== new_character_new ==="):]
    for need in ("~ temp kit_ok_qs = add_weapon(Quarterstaff)", "~ b21_has_bow = 1",
                 "~ b21_has_quiver = 1", "~ b21_has_flute = 1",
                 "~ temp kit_ok_dg = add_weapon(Dagger)", "~ temp kit_ok_sw = add_weapon(Sword)",
                 "~ temp kit_ok_ml = add_meals(2)", "~ b21_has_rope = 1", "~ temp kit_ok_lm = add_laumspur(1)",
                 "~ temp kit_ok_ax = add_weapon(Axe)"):
        if need not in _new_slice:
            errors.append(f"rules.ink new_character_new missing kit pick {need}")
    _order = ["~ temp kit_ok_qs = add_weapon(Quarterstaff)", "~ b21_has_bow = 1",
              "~ b21_has_quiver = 1", "~ b21_has_flute = 1",
              "~ temp kit_ok_dg = add_weapon(Dagger)", "~ temp kit_ok_sw = add_weapon(Sword)",
              "~ temp kit_ok_ml = add_meals(2)", "~ b21_has_rope = 1", "~ temp kit_ok_lm = add_laumspur(1)",
              "~ temp kit_ok_ax = add_weapon(Axe)"]
    _pos = [_new_slice.find(x) for x in _order]
    if any(p < 0 for p in _pos) or _pos != sorted(_pos):
        errors.append("rules.ink kit order must follow equipmnt (Quarterstaff/Bow/Quiver/Flute/Dagger/Sword/2Meals/Rope/Laumspur/Axe)")
    # R3: kit picks increment only on add_* success -- assert the gate blocks
    # themselves (assignment needles alone would pass an unconditional bump),
    # plus the refusal prints; the dead GWM-undo helper stays deleted.
    for _tk in ("qs", "dg", "sw", "ml", "lm", "ax"):
        _frag = ("    { kit_ok_%s == 1:\n        ~ kit_picks = kit_picks + 1\n    }\n"
                 "    { kit_ok_%s != 1:\n" % (_tk, _tk))
        if _frag not in rules:
            errors.append(f"rules.ink kit_ok_{_tk} conditional-increment/refusal-print block missing")
    if "function b21_gwm_can_undo" in rules:
        errors.append("rules.ink b21_gwm_can_undo helper resurrected (R3 removed: zero callers since R1 wm_pick Undo removal)")
    # R3: sync placement -- pick-entry sync precedes the >=5 divert; the
    # finish_kit sync follows the gear reset that clears the new-disc toggles.
    _sync1 = rules.find("~ b21_sync_new_discs()")
    _div5 = rules.find("{ LIST_COUNT(grand_master) >= 5:", _sync1)
    if not (0 <= _sync1 < _div5 and _div5 - _sync1 < 200):
        errors.append("rules.ink first b21_sync_new_discs() call must precede the GM>=5 divert")
    _fin = rules[rules.find("- (finish_kit)"):rules.find("- (finish_kit)") + 2000]
    if not (0 <= _fin.find("b21_reset_gear()") < _fin.find("b21_sync_new_discs()")):
        errors.append("rules.ink finish_kit sync must follow b21_reset_gear()")
    # R3: new_character_new mixed-entry census (tunnel entry + Restart self only).
    if rules.count("-> new_character_new") != 2 or rules.count("-> new_character_new ->") != 1:
        errors.append(f"rules.ink new_character_new entry census {rules.count('-> new_character_new')} (want 2)")
    # 16-token GrandMaster LIST exact token sequence (12 prior pool + 4 new;
    # R2: set/sequence equality, not 6-token substring presence).
    _gm_line = rules[rules.find("LIST GrandMaster ="):rules.find("\n", rules.find("LIST GrandMaster ="))]
    _gm_toks = [x.strip() for x in _gm_line.split("=", 1)[1].split("//")[0].split(",") if x.strip()]
    _gm_want = ["GrandWeaponmastery", "AnimalMastery", "Deliverance", "Assimilance",
                "GrandHuntmastery", "GrandPathsmanship", "KaiSurge", "KaiScreen",
                "GrandNexus", "Telegnosis", "MagiMagic", "KaiAlchemy", "Astrology",
                "Herbmastery", "Elementalism", "Bardsmanship"]
    if _gm_toks != _gm_want:
        errors.append(f"rules.ink GrandMaster LIST {_gm_toks} (want exact 16 {_gm_want})")
    # Reset audit: every rules VAR b21_* / grand_master / retained is
    # assigned in b21_reset_gear/b21_wiz_reset/b21_sync_new_discs
    # (lw_cs/lw_end/gold are caller-set at wizard entry).
    _rg = rules[rules.find("=== function b21_reset_gear() ==="):rules.find("// ---------- WIZ: picker helpers")]
    _reset_vars = set(re.findall(r"VAR (\w+)", rules))
    # R2: value-exact reset audit -- at least one reset assignment per VAR
    # must carry the declared default value (was "~ VAR =" substring
    # presence, which a wrong-value assignment would pass). RHS values are
    # comment-stripped and whitespace-normalised on both sides.
    def _norm_rhs(s):
        return re.sub(r"\s+", " ", s.split("//")[0]).strip()
    _defaults = {}
    for _m in re.finditer(r"^VAR (\w+) = (.+)$", rules, re.M):
        _defaults[_m.group(1)] = _norm_rhs(_m.group(2))
    for _v in sorted(_reset_vars):
        if _v.startswith("b21_") or _v in ("grand_master", "retained"):
            _assigns = [_norm_rhs(a) for a in
                        re.findall(r"~ %s = (.+)$" % re.escape(_v), _rg, re.M)]
            if not _assigns:
                errors.append(f"rules.ink VAR {_v} not reset in b21_reset_gear/b21_wiz_reset (want full coverage)")
            elif _v in _defaults and _defaults[_v] not in _assigns:
                errors.append(f"rules.ink VAR {_v} reset value(s) {_assigns} != declared default {_defaults[_v]!r} (want value-exact reset)")
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    meal_knots = sorted(s for s, k in tables.items() if "b21_require_meal()" in k)
    if meal_knots != MEAL_GH:
        errors.append(f"forced-meal knots {meal_knots} (want {MEAL_GH})")
    for sid in MEAL_GH:
        k = tables.get(sid, "")
        loud = "**Hunted a meal (Grand Huntmastery). (END: {lw_end})**"
        plain = "**Hunted a meal (Grand Huntmastery).**"
        for need in ("b21_require_meal()", "ate%d == 2" % sid, loud,
                     "Ate 1 Meal. Meals: {meals}.",
                     "Starved. Lost {b21_last_starve} END. (END: {lw_end})",
                     "// P3: meal Grand Huntmastery hunt-first"):
            if need not in k:
                errors.append(f"sect{sid} P3 meal pattern missing ({need})")
        if plain in k and loud not in k:
            errors.append(f"sect{sid} P2 basic hunted print remains (want loud END print)")
    # RNT-15 coded: roll + P3 marker + TODOs consumed per sect.
    _rnt_need = {
        46: ("Assimilance", "roll46 <= 4", "roll46"),
        51: ("Deduct 1 END", "spend51", "bands51"),
        98: ("GrandHuntmastery", "roll98 <= 4", "roll98"),
        126: ("Assimilance", "roll126 <= 6", "roll126"),
        136: ("b21_gwm_bow()", "roll136 <= 4", "roll136"),
        156: ("AnimalMastery", "roll156 <= 6", "roll156"),
        170: ("b21_gwm_bow()", "roll170 <= 7", "roll170"),
        197: ("Deduct 1 END", "spend197", "bands197"),
        212: ("Assimilance", "roll212 <= 6", "roll212"),
        244: ("b21_gwm_bow()", "roll244 <= 5", "roll244"),
        260: ("GrandHuntmastery", "roll260 <= 6", "roll260"),
        270: ("GrandHuntmastery", "roll270 <= 7", "roll270"),
        322: ("b21_gwm_bow()", "roll322 <= 6", "roll322"),
        337: ("GrandPathsmanship", "Telegnosis", "roll337"),
        345: ("b21_gwm_bow()", "roll345 <= 4", "roll345"),
    }
    for sid in RNT15:
        k = tables.get(sid, "")
        for need in ("roll_rnt()", "// P3: RNT band coded") + _rnt_need[sid]:
            if need not in k:
                errors.append(f"sect{sid} P3 RNT pattern missing ({need})")
        if "// TODO(hand-rnt)" in k:
            errors.append(f"sect{sid} hand-rnt TODO remains (want coded at P3)")
    for sid in (126, 212):
        if "// TODO(mech-item)" in tables.get(sid, ""):
            errors.append(f"sect{sid} mech-item TODO remains (want FP-consumed at P3)")
    # Flute kit setter syncs the P2 sect37 Bardsmanship/instrument gate.
    if "b21_has_flute == 1" not in tables.get(37, ""):
        errors.append("sect37 missing flute gate term (want P2 gate synced by P3 kit Flute)")
    # Parity-dead toggles: never set in chunks or rules.
    _allk = "".join(tables.values())
    for var in PARITY_DEAD:
        if ("~ %s = 1" % var) in rules or ("~ %s = 1" % var) in _allk:
            errors.append(f"parity-dead toggle {var} is settable (want no setter in rules/chunks)")
    if "special += Sommerswerd" in _allk:
        errors.append("chunks grant Sommerswerd (want none: series reset, signal inert)")
    # Curing tick WIRED capped (discplnz): healing(0)/healing(1)
    # disjoint, tick x1 on every healing(0) knot, x0 on healing(1).
    _h0 = sum(k.count("~ end_section_healing(0)") for k in tables.values())
    _h1 = sum(k.count("~ end_section_healing(1)") for k in tables.values())
    _ntick = _allk.count("~ b21_curing_tick(0)")
    print(f"p3: healing(0)={_h0} healing(1)={_h1} curing-ticks={_ntick} (want 327/23/327 capped-10 wired)")
    if (_h0, _h1) != (327, 23):
        errors.append(f"healing census {_h0}/{_h1} (want 327/23)")
    if _ntick != 327:
        errors.append(f"curing ticks {_ntick}x (want 327, P3 capped wired)")
    for sid, k in tables.items():
        _want_tick = 1 if "~ end_section_healing(0)" in k else 0
        if k.count("~ b21_curing_tick(0)") != _want_tick:
            errors.append(f"sect{sid} curing ticks {k.count('~ b21_curing_tick(0)')}x (want {_want_tick}x: healing(0) knots only)")
        if ("~ end_section_healing(0)" in k and "~ end_section_healing(1)" in k):
            errors.append(f"sect{sid} has both healing(0) and healing(1) (want disjoint)")
        if "b21_offer_laumspur" in k or "drink_b21_laumspur" in k:
            errors.append(f"sect{sid} has Laumspur knot offer (want none: wiring is combat win exits in rules.ink)")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p3: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (B21 defers immunity/temp/evade-rounds to P5):
    # in-pipeline p3 sees the 20 deferred, a rerun sees the same 20
    # (P3-owned categories must be 0 either way).
    _deferred = {"immunity": 13, "temp-mods": 5, "evade-rounds": 2}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"TODO remaining {dict(sorted(counts.items()))} (want only P5-deferred immunity13/temp5/evade2, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
