#!/usr/bin/env python3
"""P3 wizards validation + meal/restore print upgrades for Book 19 draft
(idempotent, stdlib only).

Re-derived for B19 from B19 source (Dec 10; see decisions.log p3-*).
B18 P3 method mirrored (meal hunted prints loud, explicit restores to
actual-delta capped dead-guarded prints, fail-loud rules census of the
wizard block); every sect number/amount below is B19-censused, never
copied from B18. The wizard block itself is rules.ink-side (landed at
P0 as a bounded clone, re-derived at P3 -- see decisions.log wiz-*);
this pass patches only the 9 meal/restore sects and fail-loud
validates the rules-side census (Grand Crown 10/GWM 8 quotas, undo
slots 10/8, CS/END 31-40/42-51 steppers, kit Broadsword-in, GC helper
call site, carry-over steps, laumspur tunnels). Line-by-line audit vs
book18/tools/enrich_p3.py final: its generic_curing_pass is R1-coded
in B18 final (superseding the B18 P3 explicit non-coding, decisions
p3-curing -> r1-curing) and is NOT imported at B19 P3 (B17/B18 P3
partition held; see p3-curing below) -- the clone's 316/34 healing
hardcodes are B18 census, B19 is 318/32.

Meals (B19 census p2-meals, held at P3): exactly 7 genuine meal
transactions. 5 forced GH-exempt sects 12/21/239/268/339 (source:
eat a Meal or lose 3 ENDURANCE unless Grand Huntmastery), all coded
P2 via b19_require_meal with the identical raw template
(hunt -> eat 1 Meal -> starve -3, actual starve delta); hunted print
upgraded loud here (B18 P3 form). 2 meal-gain sects 27/188
(sufficient fruits for 3 Meals, optional add_meals_partial take
coded P2 before combat, untouched here; the P2 -1 END loss in those
sects is separate and death-guarded before the take). 0 plain
forced-eat sects, 0 meal sects are require_meal gains. The other 5
meal-signal sects 9/17/20/81/172 are NPC fruit-eating scenery
(eating / half-eaten fruit, no player Meal transaction) -- asserted
meal-code-free here.
Explicit restores coded basic at P2, upgraded here to actual-delta
capped dead-guarded prints (B18 P3 form): +4 sect104, +8 sect216,
full restore-all-lost sect30; sect341 +3 conditional on possessing
the Sommerswerd gets the actual-delta print only (conditional form
kept, B18 sect98 print-only precedent). P2 fixed losses keep their
P2 survivor prints (amounts exact, no cap interaction; B18 P3 did
not churn losses either).
Healer censuses (frontmatter + 350 sects, Dec 10):
- Laumspur: equipmnt kit item (+4 END after combat, 1 dose) + sects
  182/206 in-book gains coded at P2. Grant/drink/offer machinery sits
  in rules.ink (New kit pick + Vet backpack step + drink_b19_laumspur
  + b19_offer_laumspur tunnelled from the combat clones' win exits
  x9 incl. combat_capped + threshold break-off + duel exits (R1)); validated here, not
  added or re-tunnelled at P3.
- Alether: 0 hits frontmatter + all 350 sects -> no machinery cloned.
- Wine: word-boundary 0 sects + 0 frontmatter -> no machinery.
- Curing tick: R1 coded (generic_curing_pass below; supersedes the
  P3 explicit non-coding, decisions.log p3-curing ->
  r1-curing, B17/B18 r1-curing precedent). Every
  end_section_healing(0) knot gets b19_curing_tick(0) after it x317;
  combat knots use healing(1) and are disjoint (asserted). Census
  end_section_healing(0) 318 knots / (1) 32 knots: sect304 (duel,
  heal0-combat) is explicitly excluded from the tick (fought sect,
  like all 32 heal(1) combats; ticking before the duel snapshot
  would move both END scores) -- tick317, heal0 stays 318.
Wizard (rules.ink-side, re-derived at P3): New identical to B18
(CS RNT+25, END RNT+30, Gold RNT+20 pouch only, 4-of-12 GM, GWM 2,
kit 4-of-9 with Broadsword IN / Quarterstaff OUT per equipmnt);
Veteran FIXED n=6 instantiation (NO completed-books stepper):
Grand Crown any-10-of-12, CS 31-40 / END 42-51, GWM 8, undo slots
GM10/GWM8 (B18 n=5 quotas +1 each, stepper bounds +1 CS/+2 END).
Grand Crown helper b19_is_grand_crown() (gc>=10, created at P2) is
LIVE at P3 via the Veteran 10-pick (sect90 gate fires; New picks 4
never); section-level Grand Crown tier gates remain P5.
Parity disposition: B18 pack/special toggles with 0 B19 hits stay
declared parity-dead in rules (never set in chunks or wizard) --
the clone wizard offers for Sabito/Oede/Matho/Silver Seal (0 B19
hits/gains/gates/uses) are REMOVED at P3; gamerulz-10 carry-over
toggles stay wizard-settable by source list (B17/B18 precedent),
including inert ones with 0 B19 sect refs, plus the approved
Platinum Amulet Veteran toggle (P2 ruling). No Lune/Gold-spend
wizard logic (0 transactions in B19).
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + P2 markers + divert calls).

Requires book19/rules.ink P3 wizard block (b19_wiz_reset incl.
b19_tagazin_margin + undo10/gwm_undo8 slots, choose_path/
veteran_character/new_character_new, drink_b19_laumspur/
b19_offer_laumspur, vet_sp_platinum/vet_pack_rope/vet_pack_laumspur
carry-over steps) before inklecate.
Bare **bold**; fix_bold_cond guards later.

Idempotent: knots with `// P3:` skip explicit. Fails loudly (exit 1)
if pattern missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK19 = HERE.parent
FULL = BOOK19 / "build" / "full"
CHUNKS = book_paths(BOOK19).chunks
RULES = BOOK19 / "rules.ink"

MARKER = "// P3:"

# Meal census: 5 forced GH-exempt sects (p2-meals, identical template).
MEAL_GH = [12, 21, 239, 268, 339]
MEAL_GAINS = [27, 188]
MEAL_FP = [9, 17, 20, 81, 172]

FULL_MARKER = ("// P2: restore all lost END coded basic full "
               "(P3 actual-delta upgrade)\n")
SECT341_OLD = ("{ has_sommerswerd() == 1:\n"
               "    ~ lw_end = lw_end + 3\n"
               "}\n"
               "{ lw_end > lw_end_max:\n"
               "    ~ lw_end = lw_end_max\n"
               "}\n"
               "{ has_sommerswerd() == 1 and lw_dead == 0:\n"
               "    {\"\"}**Restored 3 ENDURANCE. (END: {lw_end})**\n"
               "}\n")


def _meal_gh_p3(sid):
    hunted_old = '    {""}**Hunted a meal (Grand Huntmastery).**\n'
    hunted_new = '    {""}**Hunted a meal (Grand Huntmastery). (END: {lw_end})**\n'
    old_temp = "~ temp ate%d = b19_require_meal()\n" % sid
    new_temp = ("// P3: meal Grand Huntmastery hunt-first loud END "
                "(raw template; plain 0, GHGN 0; B19 P3 upgrade, exits kept)\n"
                + old_temp)
    return [("str", old_temp, new_temp), ("str", hunted_old, hunted_new)]


def _restore_p3_block(sid, n):
    return ("{lw_dead == 0:\n"
            "    ~ temp r19%d = lw_end\n"
            "    ~ lw_end = lw_end + %d\n"
            "    { lw_end > lw_end_max:\n"
            "        ~ lw_end = lw_end_max\n"
            "    }\n"
            "    { lw_end > r19%d:\n"
            '        {""}**Restored {lw_end - r19%d} END. (END: {lw_end})**\n'
            "    }\n"
            "    { lw_end == r19%d:\n"
            '        {""}**Already at full END. (END: {lw_end})**\n'
            "    }\n"
            "}\n"
            "{lw_dead:\n"
            "    -> game_over\n"
            "}\n") % (sid, n, sid, sid, sid)


def _restore_old_block(n):
    return ("~ lw_end = lw_end + %d\n"
            "{ lw_end > lw_end_max:\n"
            "    ~ lw_end = lw_end_max\n"
            "}\n"
            "{lw_dead:\n"
            "    -> game_over\n"
            "}\n"
            "{lw_dead == 0:\n"
            '    {""}**Restored %d ENDURANCE. (END: {lw_end})**\n'
            "}\n") % (n, n)


def _restore_p3(sid, n):
    marker = "// P2: +%d END restore coded basic (P3 actual-delta upgrade)\n" % n
    new = (marker
           + "// P3: explicit restore +%d END loud capped dead-guarded "
             "(actual-delta print; no Meal eaten)\n" % n
           + _restore_p3_block(sid, n))
    return [("str", marker + _restore_old_block(n), new)]


def _full_old_block():
    return ("~ lw_end = lw_end_max\n"
            "{lw_dead:\n"
            "    -> game_over\n"
            "}\n"
            "{lw_dead == 0:\n"
            '    {""}**Restored ENDURANCE to original level. (END: {lw_end})**\n'
            "}\n")


def _full_p3_block(sid):
    return ("{lw_dead == 0:\n"
            "    ~ temp r19%d = lw_end\n"
            "    ~ lw_end = lw_end_max\n"
            "    { lw_end_max > r19%d:\n"
            '        {""}**Restored {lw_end_max - r19%d} ENDURANCE to '
            'original level. (END: {lw_end})**\n'
            "    }\n"
            "    { lw_end_max == r19%d:\n"
            '        {""}**Already at full END. (END: {lw_end})**\n'
            "    }\n"
            "}\n"
            "{lw_dead:\n"
            "    -> game_over\n"
            "}\n") % (sid, sid, sid, sid)


def _full_p3(sid):
    new = (FULL_MARKER
           + "// P3: explicit full restore loud capped dead-guarded "
             "(actual-delta print)\n"
           + _full_p3_block(sid))
    return [("str", FULL_MARKER + _full_old_block(), new)]


def _sect341_p3():
    new = ("// P3: Sommerswerd +3 END restore actual-delta print "
           "(conditional form kept; print upgrade only)\n"
           "~ temp r19341 = lw_end\n"
           "{ has_sommerswerd() == 1 and lw_dead == 0:\n"
           "    ~ lw_end = lw_end + 3\n"
           "}\n"
           "{ lw_end > lw_end_max:\n"
           "    ~ lw_end = lw_end_max\n"
           "}\n"
           "{ has_sommerswerd() == 1 and lw_dead == 0 and lw_end > r19341:\n"
           '    {""}**Restored {lw_end - r19341} ENDURANCE. (END: {lw_end})**\n'
           "}\n"
           "{ has_sommerswerd() == 1 and lw_dead == 0 and lw_end == r19341:\n"
           '    {""}**Already at full END. (END: {lw_end})**\n'
           "}\n"
           # R1 fix: dead-on-entry fell through to ->sect37 unguarded
           # (and +3 could resurrect); guard like sects30/104/216.
           "{lw_dead:\n"
           "    -> game_over\n"
           "}\n")
    return [("str", SECT341_OLD, new)]


PATCHES = {}
for sid in MEAL_GH:
    PATCHES[sid] = _meal_gh_p3(sid)
PATCHES[104] = _restore_p3(104, 4)
PATCHES[216] = _restore_p3(216, 8)
PATCHES[30] = _full_p3(30)
PATCHES[341] = _sect341_p3()


def generic_curing_pass(errors):
    # R1: Curing +1 per non-combat section (B17 r1-curing pattern).
    # Every end_section_healing(0) knot gets b19_curing_tick(0) after
    # it; combat knots use healing(1) and are disjoint (asserted).
    # Sect304 (duel, healing(0) but fought) excluded explicitly: all
    # 32 combat sects tick never; ticking 304 pre-duel would raise
    # both scores via the wb_end snapshot. Idempotent: knots already
    # carrying the tick are skipped.
    gen_curing = []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        for sid, _s, _e in spans:
            k = knots[sid]
            if "~ end_section_healing(0)" in k and "b19_curing_tick" not in k:
                n = k.count("~ end_section_healing(0)")
                if n != 1:
                    errors.append(f"sect{sid} curing-tick found {n}x (want 1x)")
                    continue
                if sid == 304:
                    # Duel coded at P5 (combat_duel shape asserted in
                    # enrich_p6); at P3 stage this knot is prose only.
                    continue
                if ("-> combat(" in k or "combat_temp(" in k
                        or "combat_win_branch(" in k
                        or "combat_capped(" in k or "combat_threshold(" in k):
                    errors.append(f"sect{sid} curing-tick skipped: combat knot with healing(0)")
                    continue
                knots[sid] = k.replace(
                    "~ end_section_healing(0)",
                    "~ end_section_healing(0)\n// P3: Curing +1/section non-combat\n~ b19_curing_tick(0)", 1)
                gen_curing.append(sid)
        out = [head]
        for sid, _s, _e in spans:
            out.append(knots[sid])
        new_text = "".join(out)
        if new_text != text:
            write_text(p, new_text)
    print(f"p3: generic Curing knots count={len(gen_curing)}")
    return gen_curing

# Parity-dead item toggles (0 B19 hits/gains/gates/uses): declared in
# rules for clone parity, NEVER set by any chunk or wizard step.
PARITY_DEAD = [
    "b19_has_sabito", "b19_has_stone_bowl", "b19_has_crystal_tiara",
    "b19_has_coil_rope", "b19_has_small_sack", "b19_has_spyglass",
    "b19_has_iron_key", "b19_has_talisman_of_ishir",
    "b19_has_matho_potion", "b19_has_oede", "b19_has_tinderbox",
    "b19_has_blanket", "b19_has_boar_whip", "b19_has_hammer",
    "b19_has_lantern", "b19_has_mirror", "b19_has_tobacco",
    "b19_has_military_pass", "b19_has_map_palmyrion",
    "b19_has_flask_of_aquas", "b19_has_onyx_key", "b19_has_green_gem",
    "b19_has_power_spike", "b19_has_dessi", "b19_has_sun_crystal",
    "b19_has_silver_seal", "b19_has_helmet", "b19_has_breastplate",
]


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P3 marker (bug)",
                              draft_hint="run draft.py --book 19 first (then enrich_p1, enrich_p2)")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    report_missing(PATCHES, set(patched) | set(skipped), errors)
    print(f"p3: patched={sorted(patched)} skipped={sorted(skipped)}")
    gen_curing = generic_curing_pass(errors)
    _allk0 = "".join(read_text(FULL / f) for f in CHUNKS)
    _ntick0 = _allk0.count("~ b19_curing_tick(0)")
    if _ntick0 != 317:
        errors.append(f"curing ticks {_ntick0}x (want 317 healing(0) knots excl. sect304 duel)")
    print(f"p3: curing total ticks={_ntick0} (want 317)")
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b19_is_grand_crown", "{ LIST_COUNT(grand_master) >= 10:",
                 "function b19_is_grand_thane", "{ LIST_COUNT(grand_master) >= 9:",
                 "function b19_require_meal", "function b19_curing_tick",
                 "function drink_b19_laumspur",
                 "=== b19_offer_laumspur ===", "function b19_wiz_reset",
                 "=== veteran_character ===", "=== new_character_new ===",
                 "=== choose_path ===", "~ b19_tagazin_margin = 0",
                 # Veteran Grand Crown quotas (fixed-n=6, any-10 / GWM 8)
                 "choose 10 Grand Master Disciplines",
                 "{10 - LIST_COUNT(grand_master)}", "Picked 10:", "Rank Grand Crown",
                 "b19_gm_can_undo(10)", "VAR b19_undo10 = ()",
                 "{ LIST_COUNT(b19_gwm) >= 8:", "choose 8 weapons",
                 "{8 - LIST_COUNT(b19_gwm)}", "Grand Weaponmastery 8:",
                 "b19_gwm_can_undo(8)", "VAR b19_gwm_undo8 = ()",
                 "~ b19_undo10 = d", "~ b19_gwm_undo8 = w",
                 "~ grand_master -= b19_undo10", "~ b19_gwm -= b19_gwm_undo8",
                 "(31-40)", "(42-51)",
                 # New quotas held (4-of-12 / GWM 2 / kit 4-of-9)
                 "{ LIST_COUNT(grand_master) >= 4:", "b19_gm_can_undo(4)",
                 "{ LIST_COUNT(b19_gwm) >= 2:", "b19_gwm_can_undo(2)",
                 "kit_picks >= 4",
                 "roll_rnt() + 25", "roll_rnt() + 30", "roll_rnt() + 20",
                 # Carry-over: gamerulz-10 chain + approved Platinum toggle
                 "~ b19_has_platinum_amulet = 1", "~ b19_has_vashna = 1",
                 "~ b19_has_helshezag = 1", "~ b19_has_silver_bow = 1",
                 "- (vet_sp_platinum)", "- (vet_pack_rope)",
                 "- (vet_pack_laumspur)",
                 "{ b19_has_silver_bow == 1:",
                 "LIST_COUNT(weapons) + b19_has_bow + b19_has_silver_bow"):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 wizard block first")
    if rules.count("~ pack_cap = 10") < 2:
        errors.append("rules.ink pack_cap=10 sites <2 (want dispatcher + wiz_reset, both paths pre-offer)")
    if rules.count("Rank Grand Crown") != 4:
        errors.append(f"rules.ink Rank Grand Crown prints {rules.count('Rank Grand Crown')}x (want 4 veteran prints)")
    if rules.count("-> b19_offer_laumspur ->") != 9:
        errors.append(f"rules.ink laumspur win-exit offers {rules.count('-> b19_offer_laumspur ->')}x (want 9: 6 clone win exits incl. capped + threshold break-off + 3 duel exits, R1)")
    # Veteran slice: old B18 quotas/steppers and removed offers banned.
    _vet_slice = rules[rules.find("=== veteran_character ==="):rules.find("=== new_character_new ===")]
    for banned in ("Rank Grand Thane", "(30-39)", "(40-49)",
                   "choose 9 Grand Master", "{9 - LIST_COUNT(grand_master)}",
                   "Picked 9:", "b19_gm_can_undo(9)",
                   "choose 7 weapons", "{7 - LIST_COUNT(b19_gwm)}",
                   "Grand Weaponmastery 7:", "{ LIST_COUNT(b19_gwm) >= 7:",
                   "b19_gwm_can_undo(7)", "vet_sp_silverseal",
                   "vet_pack_sabito", "vet_pack_oede", "vet_pack_matho",
                   "~ b19_has_silver_seal = 1", "~ b19_has_sabito = 1",
                   "~ b19_has_oede = 1", "~ b19_has_matho_potion = 1",
                   "~ lw_cs = 30\n", "~ lw_end_max = 40\n"):
        if banned in _vet_slice:
            errors.append(f"rules.ink veteran slice has {banned} (want none: B18 clone residue / removed parity offers)")
    for need in ("~ lw_cs = 31\n", "~ lw_end_max = 42\n", "~ lw_end = 42\n"):
        if need not in _vet_slice:
            errors.append(f"rules.ink veteran slice missing init {need} (want CS31/END42)")
    for banned in ("Rank Sun Thane", "Rank Grand Thane",
                   "offer_b19_alether", "b19_has_alether",
                   "offer_b19_wine", "drink_b19_wine",
                   "function b19_require_meal_plain",
                   "function b19_require_meal_ghgn"):
        if banned in rules:
            errors.append(f"rules.ink has {banned} (want none: clone residue / 0-census healers / 0 plain+GHGN meal sects)")
    # New-path kit slice: Broadsword in, Quarterstaff out (whole chain).
    _new_slice = rules[rules.find("=== new_character_new ==="):]
    if "~ add_weapon(Quarterstaff)" in _new_slice:
        errors.append("rules.ink new_character_new still adds Quarterstaff (want Broadsword kit, Quarterstaff out)")
    if "~ add_weapon(Broadsword)" not in _new_slice:
        errors.append("rules.ink new_character_new missing Broadsword kit pick")
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    meal_knots = sorted(s for s, k in tables.items() if "b19_require_meal()" in k)
    if meal_knots != MEAL_GH:
        errors.append(f"forced-meal knots {meal_knots} (want {MEAL_GH})")
    for sid in MEAL_GH:
        k = tables.get(sid, "")
        loud = "**Hunted a meal (Grand Huntmastery). (END: {lw_end})**"
        plain = "**Hunted a meal (Grand Huntmastery).**"
        for need in ("b19_require_meal()", "ate%d == 2" % sid, loud,
                     "Ate 1 Meal. Meals: {meals}.",
                     "Starved. Lost {b19_last_starve} END. (END: {lw_end})",
                     "// P3: meal Grand Huntmastery hunt-first"):
            if need not in k:
                errors.append(f"sect{sid} P3 meal pattern missing ({need})")
        if k.count(loud) != 1 or plain in k:
            errors.append(f"sect{sid} hunted prints loud={k.count(loud)} plain-present={plain in k} (want loud x1 only)")
    for sid in MEAL_GAINS:
        k = tables.get(sid, "")
        if k.count("add_meals_partial(3)") != 1 or "b19_require_meal()" in k:
            errors.append(f"sect{sid} meal-gain shape wrong (want add_meals_partial(3) x1, no require_meal)")
        if "Take up to 3 Meals." not in k:
            errors.append(f"sect{sid} meal-gain take label missing (fruits for 3 Meals)")
    for sid in MEAL_FP:
        k = tables.get(sid, "")
        for banned in ("b19_require_meal()", "add_meals_partial", "Ate 1 Meal"):
            if banned in k:
                errors.append(f"sect{sid} fruit FP has meal code {banned} (want none)")
    for sid, n in ((104, 4), (216, 8)):
        k = tables.get(sid, "")
        for need in ("~ lw_end = lw_end + %d" % n,
                     "Restored {lw_end - r19%d} END." % sid,
                     "Already at full END. (END: {lw_end})",
                     "// P3: explicit restore +%d END loud capped dead-guarded" % n):
            if need not in k:
                errors.append(f"sect{sid} P3 restore pattern missing ({need})")
        if ("Restored %d ENDURANCE." % n) in k:
            errors.append(f"sect{sid} P2 basic restore print remains (want actual-delta only)")
    k30 = tables.get(30, "")
    for need in ("~ lw_end = lw_end_max",
                 "Restored {lw_end_max - r1930} ENDURANCE to original level.",
                 "Already at full END. (END: {lw_end})",
                 "// P3: explicit full restore loud capped dead-guarded"):
        if need not in k30:
            errors.append(f"sect30 P3 restore pattern missing ({need})")
    if "**Restored ENDURANCE to original level.**" in k30:
        errors.append("sect30 P2 basic restore print remains (want actual-delta only)")
    k341 = tables.get(341, "")
    for need in ("{ has_sommerswerd() == 1 and lw_dead == 0:",
                 "~ lw_end = lw_end + 3",
                 "Restored {lw_end - r19341} ENDURANCE. (END: {lw_end})",
                 "Already at full END. (END: {lw_end})",
                 "// P3: Sommerswerd +3 END restore actual-delta print",
                 "{lw_dead:\n    -> game_over\n}"):
        if need not in k341:
            errors.append(f"sect341 P3 restore pattern missing ({need})")
    if "Restored 3 ENDURANCE." in k341:
        errors.append("sect341 P2 basic restore print remains (want actual-delta only)")
    # GC/GT helpers LIVE at P3: Veteran 10 picks satisfy both; the P2
    # gate call sites must be present (sect90 GC, sects9/55 GT).
    if "b19_is_grand_crown()" not in tables.get(90, ""):
        errors.append("sect90 missing b19_is_grand_crown() gate (want live P3 GC gate)")
    for sid in (9, 55):
        if "b19_is_grand_thane()" not in tables.get(sid, ""):
            errors.append(f"sect{sid} missing b19_is_grand_thane() gate (want live P2 gate, Veteran 10 also >=9)")
    # Parity-dead toggles: never set in chunks or rules (wizard offers
    # for Sabito/Oede/Matho/Silver Seal removed at P3; rest never offered).
    _allk = "".join(tables.values())
    for var in PARITY_DEAD:
        if ("~ %s = 1" % var) in rules or ("~ %s = 1" % var) in _allk:
            errors.append(f"parity-dead toggle {var} is settable (want no setter in rules/chunks)")
    if "vet_sp_silverseal" in rules or "vet_pack_sabito" in rules:
        errors.append("rules.ink has removed parity offer knot (want none)")
    # Curing tick wired at R1 (B17 r1-curing mirror; supersedes the P3
    # dormancy): healing(0) 318 / healing(1) 32 disjoint per knot,
    # tick x317 (sect304 duel excluded, see generic_curing_pass).
    _h0 = sum(k.count("~ end_section_healing(0)") for k in tables.values())
    _h1 = sum(k.count("~ end_section_healing(1)") for k in tables.values())
    _ntick = _allk.count("~ b19_curing_tick(0)")
    print(f"p3: healing(0)={_h0} healing(1)={_h1} curing-ticks={_ntick} (want 318/32/317)")
    if (_h0, _h1) != (318, 32):
        errors.append(f"healing census {_h0}/{_h1} (want 318/32)")
    if _ntick != 317:
        errors.append(f"curing ticks {_ntick}x (want 317, R1 wired excl. sect304)")
    for sid, k in tables.items():
        if ("~ end_section_healing(0)" in k and "~ end_section_healing(1)" in k):
            errors.append(f"sect{sid} has both healing(0) and healing(1) (want disjoint)")
        _want_tick = 1 if ("~ end_section_healing(0)" in k and sid != 304) else 0
        if k.count("~ b19_curing_tick(0)") != _want_tick:
            errors.append(f"sect{sid} curing ticks {k.count('~ b19_curing_tick(0)')}x (want {_want_tick}x: healing(0) knots only excl. sect304, R1)")
        if "b19_offer_laumspur" in k or "drink_b19_laumspur" in k:
            errors.append(f"sect{sid} has Laumspur knot offer (want none: wiring is combat win exits in rules.ink)")
        if "offer_b19_alether" in k or "offer_b19_wine" in k:
            errors.append(f"sect{sid} has 0-census healer offer (want none)")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p3: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (B19 defers immunity/temp/evade to P5/P6, unlike
    # B18 where P1 coded them): in-pipeline p3 sees the 19 deferred,
    # a final-chunk standalone rerun sees 0. No other categories ever.
    _deferred = {"immunity": 16, "temp-mods": 2, "evade-rounds": 1}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"TODO remaining {dict(sorted(counts.items()))} (want only P5/P6-deferred immunity16/temp2/evade1, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
