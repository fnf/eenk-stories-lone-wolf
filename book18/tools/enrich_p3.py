#!/usr/bin/env python3
"""P3 wizards validation + meal/restore print upgrades for Book 18 draft
(idempotent, stdlib only).

Re-derived for B18 from B18 source (Dec 10; see decisions.log p3-*).
B17 P3 method mirrored (meal hunted prints loud, explicit restores to
actual-delta capped dead-guarded prints, fail-loud rules census of the
wizard block); every sect number/amount below is B18-censused, never
copied from B17. The wizard block itself is rules.ink-side (landed at
P0 as a bounded clone, re-derived at P3 -- see decisions.log wiz-*);
this pass patches only the 20 meal/restore sects and fail-loud
validates the rules-side census (Grand Thane 9/GWM 7 quotas, undo
slots 9/7, CS/END 30-39/40-49 steppers, kit Quarterstaff-in, GT helper
call sites, carry-over steps, laumspur tunnels).

Meals (B18 census p2-meals, held at P3): exactly 13 forced GH-exempt
sects 14/43/83/85/92/110/161/174/191/229/241/244/260, all coded P2 via
b18_require_meal with the identical raw Grand Huntmastery-exempt
template; hunted print upgraded loud here (B17 P3 form). 0 plain
forced-eat sects, 0 meal-gain sects are require_meal (109/202/270 are
add_meals_partial gains, coded P2, untouched), 0 give-food sects.
Explicit restores coded basic at P1/P2, upgraded here to actual-delta
capped dead-guarded prints (B17 P3 form): +3 sects 19/59 (restore
after meal, no Meal eaten) + 103 (sleep, after the room pay); full
sects 51/210/346 (restore-all-lost); sect98 full restore coded at P1
gets the actual-delta print only (pre-combat form and following
psi-immune/combat lines kept; print upgrade only).
Healer censuses (frontmatter + 350 sects, Dec 10):
- Laumspur: equipmnt kit item (+4 END after combat, 1 dose) + sect277
  in-book gain coded at P2. Grant/drink/offer machinery already sits
  in rules.ink from the P0 clone (New kit pick + Vet backpack step +
  drink_b18_laumspur + b18_offer_laumspur tunnelled from the combat
  clones' win exits x6 incl. combat_capped + threshold break-off);
  validated here, not added or re-tunnelled at P3.
- Alether: 0 hits frontmatter + all 350 sects -> no machinery cloned.
- Wine: word-boundary 0 sects + 0 frontmatter -> no machinery.
- Curing tick: R1 coded (generic_curing_pass below; was NOT coded at
  P3, decisions.log p3-curing explicit non-coding superseded at R1
  per B17 r1-curing precedent: retained RetCuring is granted to every
  hero and the +1/section non-combat tick is the series-standard
  Curing effect; toolkit end_section_healing stays inert because it
  reads the empty toolkit disciplines list). Every healing(0) knot
  gets b18_curing_tick(0) after it x316; combat knots use healing(1)
  x34 and stay untouched, disjoint.
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + P1/P2 markers + divert calls).

Requires book18/rules.ink P3 wizard block (b18_wiz_reset incl.
b18_tagazin_margin + undo9/gwm_undo7 slots, choose_path/
veteran_character/new_character_new, drink_b18_laumspur/
b18_offer_laumspur, vet_sp_platinum/vet_sp_silverseal +
vet_pack_oede/vet_pack_matho carry-over steps) before inklecate.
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
BOOK18 = HERE.parent
FULL = BOOK18 / "build" / "full"
CHUNKS = book_paths(BOOK18).chunks
RULES = BOOK18 / "rules.ink"

MARKER = "// P3:"

# Meal census: 13 forced GH-exempt sects (p2-meals, identical template).
MEAL_GH = [14, 43, 83, 85, 92, 110, 161, 174, 191, 229, 241, 244, 260]

# Explicit restores coded basic at P1/P2, upgraded here.
RESTORE3_MARKER = "// P2: +3 END restore coded basic (P3 actual-delta upgrade)\n"
FULL_MARKER = ("// P2: restore all lost END coded basic full "
               "(P3 actual-delta upgrade)\n")
SECT98_P1_LINE = ("// P1: restore all END lost so far + immune except "
                  "Kai-surge/Kai-blast + Sommerswerd Plane-of-Darkness +4 "
                  "whole if possessed (stacks toolkit +8) (win->288)\n")
PAID103_LINE = '{""}**Paid {paid103} Gold Crowns. Gold: {gold}.**\n'


def _meal_gh_p3(sid):
    hunted_old = '    {""}**Hunted a meal (Grand Huntmastery).**\n'
    hunted_new = '    {""}**Hunted a meal (Grand Huntmastery). (END: {lw_end})**\n'
    old_temp = "~ temp ate%d = b18_require_meal()\n" % sid
    new_temp = ("// P3: meal Grand Huntmastery hunt-first loud END "
                "(raw template; plain 0, GHGN 0; B18 P3 upgrade, exits kept)\n"
                + old_temp)
    return [("str", old_temp, new_temp), ("str", hunted_old, hunted_new)]


def _restore_p3_block(sid, n):
    return ("{lw_dead == 0:\n"
            "    ~ temp r18%d = lw_end\n"
            "    ~ lw_end = lw_end + %d\n"
            "    { lw_end > lw_end_max:\n"
            "        ~ lw_end = lw_end_max\n"
            "    }\n"
            "    { lw_end > r18%d:\n"
            '        {""}**Restored {lw_end - r18%d} END. (END: {lw_end})**\n'
            "    }\n"
            "    { lw_end == r18%d:\n"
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


def _restore3_p3(sid):
    new = (RESTORE3_MARKER
           + "// P3: explicit restore +3 END loud capped dead-guarded "
             "(actual-delta print; no Meal eaten)\n"
           + _restore_p3_block(sid, 3))
    return [("str", RESTORE3_MARKER + _restore_old_block(3), new)]


def _restore103_p3():
    new = (PAID103_LINE
           + "// P3: explicit restore +3 END loud capped dead-guarded "
             "(actual-delta print; sleep restore after room pay)\n"
           + _restore_p3_block(103, 3))
    return [("str", PAID103_LINE + _restore_old_block(3), new)]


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
            "    ~ temp r18%d = lw_end\n"
            "    ~ lw_end = lw_end_max\n"
            "    { lw_end_max > r18%d:\n"
            '        {""}**Restored {lw_end_max - r18%d} ENDURANCE to '
            'original level. (END: {lw_end})**\n'
            "    }\n"
            "    { lw_end_max == r18%d:\n"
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


def _sect98_p3():
    old = (SECT98_P1_LINE
           + "~ lw_end = lw_end_max\n"
           + '{""}**Restored END to {lw_end}.**\n')
    new = (SECT98_P1_LINE
           + "// P3: explicit full restore actual-delta print (P1 "
             "restore-to-max kept; print upgrade only)\n"
           + "~ temp r1898 = lw_end\n"
           + "~ lw_end = lw_end_max\n"
           + "{ lw_end_max > r1898:\n"
           + '    {""}**Restored {lw_end_max - r1898} ENDURANCE to '
             'original level. (END: {lw_end})**\n'
           + "}\n"
           + "{ lw_end_max == r1898:\n"
           + '    {""}**Already at full END. (END: {lw_end})**\n'
           + "}\n")
    return [("str", old, new)]


PATCHES = {}
for sid in MEAL_GH:
    PATCHES[sid] = _meal_gh_p3(sid)
for sid in (19, 59):
    PATCHES[sid] = _restore3_p3(sid)
PATCHES[103] = _restore103_p3()
for sid in (51, 210, 346):
    PATCHES[sid] = _full_p3(sid)
PATCHES[98] = _sect98_p3()


def generic_curing_pass(errors):
    # R1: Curing +1 per non-combat section (B17 r1-curing pattern).
    # Every end_section_healing(0) knot gets b18_curing_tick(0) after
    # it; combat knots use healing(1) and are disjoint (asserted).
    # Idempotent: knots already carrying the tick are skipped.
    gen_curing = []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        for sid, _s, _e in spans:
            k = knots[sid]
            if "~ end_section_healing(0)" in k and "b18_curing_tick" not in k:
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
                    "~ end_section_healing(0)\n// P3: Curing +1/section non-combat\n~ b18_curing_tick(0)", 1)
                gen_curing.append(sid)
        out = [head]
        for sid, _s, _e in spans:
            out.append(knots[sid])
        new_text = "".join(out)
        if new_text != text:
            write_text(p, new_text)
    print(f"p3: generic Curing knots count={len(gen_curing)}")
    return gen_curing


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P3 marker (bug)",
                              draft_hint="run draft.py --book 18 first (then enrich_p1, enrich_p2)")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    report_missing(PATCHES, set(patched) | set(skipped), errors)
    gen_curing = generic_curing_pass(errors)
    _allk = "".join(read_text(FULL / f) for f in CHUNKS)
    _ntick = _allk.count("~ b18_curing_tick(0)")
    if _ntick != 316:
        errors.append(f"curing ticks {_ntick}x (want 316 healing(0) knots)")
    print(f"p3: curing total ticks={_ntick} (want 316)")
    print(f"p3: patched={sorted(patched)} skipped={sorted(skipped)}")
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b18_is_grand_thane", "{ LIST_COUNT(grand_master) >= 9:",
                 "function b18_require_meal", "function b18_curing_tick",
                 "function drink_b18_laumspur",
                 "=== b18_offer_laumspur ===", "function b18_wiz_reset",
                 "=== veteran_character ===", "=== new_character_new ===",
                 "=== choose_path ===", "~ b18_tagazin_margin = 0",
                 # Veteran Grand Thane quotas (fixed-n=5, any-9 / GWM 7)
                 "choose 9 Grand Master Disciplines",
                 "{9 - LIST_COUNT(grand_master)}", "Picked 9:",
                 "b18_gm_can_undo(9)", "VAR b18_undo9 = ()",
                 "{ LIST_COUNT(b18_gwm) >= 7:", "choose 7 weapons",
                 "{7 - LIST_COUNT(b18_gwm)}", "Grand Weaponmastery 7:",
                 "b18_gwm_can_undo(7)", "VAR b18_gwm_undo7 = ()",
                 "~ b18_undo9 = d", "~ b18_gwm_undo7 = w",
                 "~ grand_master -= b18_undo9", "~ b18_gwm -= b18_gwm_undo7",
                 "(30-39)", "(40-49)",
                 # New quotas held (4-of-12 / GWM 2 / kit 4-of-9)
                 "{ LIST_COUNT(grand_master) >= 4:", "b18_gm_can_undo(4)",
                 "{ LIST_COUNT(b18_gwm) >= 2:", "b18_gwm_can_undo(2)",
                 "kit_picks >= 4", "~ add_weapon(Quarterstaff)",
                 "roll_rnt() + 25", "roll_rnt() + 30", "roll_rnt() + 20",
                 # Carry-over: gamerulz-10 chain + P2-deferred additions
                 "~ b18_has_sabito = 1", "~ b18_has_oede = 1",
                 "~ b18_has_matho_potion = 1",
                 "~ b18_has_platinum_amulet = 1",
                 "~ b18_has_silver_seal = 1",
                 "- (vet_sp_platinum)", "- (vet_sp_silverseal)",
                 "- (vet_pack_oede)", "- (vet_pack_matho)",
                 "{ b18_has_silver_bow == 1:",
                 "LIST_COUNT(weapons) + b18_has_bow + b18_has_silver_bow"):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 wizard block first")
    if rules.count("~ pack_cap = 10") < 2:
        errors.append("rules.ink pack_cap=10 sites <2 (want dispatcher + wiz_reset, both paths pre-offer)")
    if rules.count("Rank Grand Thane") != 4:
        errors.append(f"rules.ink Rank Grand Thane prints {rules.count('Rank Grand Thane')}x (want 4 veteran prints)")
    if rules.count("-> b18_offer_laumspur ->") != 6:
        errors.append(f"rules.ink laumspur win-exit offers {rules.count('-> b18_offer_laumspur ->')}x (want 6: 5 win exits incl. capped + threshold break-off)")
    for banned in ("Rank Sun Thane", "(29-38)", "(38-47)",
                   "choose 8 Grand Master", "choose 6 weapons",
                   "{8 - LIST_COUNT(grand_master)}",
                   "{6 - LIST_COUNT(b18_gwm)}", "Picked 8:",
                   "Grand Weaponmastery 6:", "{ LIST_COUNT(b18_gwm) >= 6:",
                   "offer_b18_alether", "b18_has_alether",
                   "offer_b18_wine", "drink_b18_wine",
                   "function b18_require_meal_plain",
                   "function b18_require_meal_ghgn"):
        if banned in rules:
            errors.append(f"rules.ink has {banned} (want none: clone residue / 0-census healers / 0 plain+GHGN meal sects)")
    # New-path kit slice: Quarterstaff in, Broadsword out (whole chain).
    _new_slice = rules[rules.find("=== new_character_new ==="):]
    if "~ add_weapon(Broadsword)" in _new_slice:
        errors.append("rules.ink new_character_new still adds Broadsword (want Quarterstaff kit, Broadsword out)")
    if "~ add_weapon(Quarterstaff)" not in _new_slice:
        errors.append("rules.ink new_character_new missing Quarterstaff kit pick")
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    meal_knots = sorted(s for s, k in tables.items() if "b18_require_meal()" in k)
    if meal_knots != MEAL_GH:
        errors.append(f"forced-meal knots {meal_knots} (want {MEAL_GH})")
    for sid in MEAL_GH:
        k = tables.get(sid, "")
        loud = "**Hunted a meal (Grand Huntmastery). (END: {lw_end})**"
        plain = "**Hunted a meal (Grand Huntmastery).**"
        for need in ("b18_require_meal()", "ate%d == 2" % sid, loud,
                     "Ate 1 Meal. Meals: {meals}.",
                     "Starved. Lost {b18_last_starve} END. (END: {lw_end})",
                     "// P3: meal Grand Huntmastery hunt-first"):
            if need not in k:
                errors.append(f"sect{sid} P3 meal pattern missing ({need})")
        if k.count(loud) != 1 or plain in k:
            errors.append(f"sect{sid} hunted prints loud={k.count(loud)} plain-present={plain in k} (want loud x1 only)")
    for sid in (19, 59, 103):
        k = tables.get(sid, "")
        for need in ("~ lw_end = lw_end + 3",
                     "Restored {lw_end - r18%d} END." % sid,
                     "Already at full END. (END: {lw_end})",
                     "// P3: explicit restore +3 END loud capped dead-guarded"):
            if need not in k:
                errors.append(f"sect{sid} P3 restore pattern missing ({need})")
        if "Restored 3 ENDURANCE." in k:
            errors.append(f"sect{sid} P2 basic restore print remains (want actual-delta only)")
    for sid in (51, 210, 346):
        k = tables.get(sid, "")
        for need in ("~ lw_end = lw_end_max",
                     "Restored {lw_end_max - r18%d} ENDURANCE to original level." % sid,
                     "Already at full END. (END: {lw_end})",
                     "// P3: explicit full restore loud capped dead-guarded"):
            if need not in k:
                errors.append(f"sect{sid} P3 restore pattern missing ({need})")
        if "**Restored ENDURANCE to original level.**" in k:
            errors.append(f"sect{sid} P2 basic restore print remains (want actual-delta only)")
    k98 = tables.get(98, "")
    for need in ("~ lw_end = lw_end_max",
                 "Restored {lw_end_max - r1898} ENDURANCE to original level.",
                 "Already at full END. (END: {lw_end})",
                 "// P3: explicit full restore actual-delta print",
                 "~ b18_psi_immune = 1",
                 'combat_temp("Vaxagore", 56, 52, 0, 0, 0, delta98, 99)'):
        if need not in k98:
            errors.append(f"sect98 P3 restore pattern missing ({need})")
    if "**Restored END to {lw_end}.**" in k98:
        errors.append("sect98 P1 restore print remains (want actual-delta only)")
    # GT helper live: the P2 gate sects must call it (Veteran 9 makes them fire).
    for sid in (108, 233, 300):
        if "b18_is_grand_thane()" not in tables.get(sid, ""):
            errors.append(f"sect{sid} missing b18_is_grand_thane() gate (want live P2 gate)")
    # Curing tick wired at R1 (B17 r1-curing mirror; supersedes the P3
    # explicit non-coding).
    _h0 = sum(k.count("~ end_section_healing(0)") for k in tables.values())
    _h1 = sum(k.count("~ end_section_healing(1)") for k in tables.values())
    print(f"p3: healing(0)={_h0} healing(1)={_h1} (want 316/34, disjoint)")
    if (_h0, _h1) != (316, 34):
        errors.append(f"healing census {_h0}/{_h1} (want 316/34)")
    for sid, k in tables.items():
        _want_tick = 1 if "~ end_section_healing(0)" in k else 0
        if k.count("~ b18_curing_tick(0)") != _want_tick:
            errors.append(f"sect{sid} curing ticks {k.count('~ b18_curing_tick(0)')}x (want {_want_tick}x: healing(0) knots only, R1)")
        if ("~ end_section_healing(0)" in k and "~ end_section_healing(1)" in k):
            errors.append(f"sect{sid} has both healing(0) and healing(1) (want disjoint)")
        if "b18_offer_laumspur" in k or "drink_b18_laumspur" in k:
            errors.append(f"sect{sid} has Laumspur knot offer (want none: wiring is combat win exits in rules.ink)")
        if "offer_b18_alether" in k or "offer_b18_wine" in k:
            errors.append(f"sect{sid} has 0-census healer offer (want none)")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p3: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if sum(counts.values()) != 0:
        errors.append(f"P3 TODO remaining {sum(counts.values())} (want 0, P2 held)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
