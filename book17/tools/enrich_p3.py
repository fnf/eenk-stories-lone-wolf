#!/usr/bin/env python3
"""P3 meal/restore upgrades for Book 17 draft (idempotent, stdlib only).

B17 P3 scope (decisions.log p2-deferred): meal-heal upgrades + wizards.
The wizard block itself is rules.ink-side (B16 WIZ pattern, landed at
P3 in B17); this pass upgrades the 5 P2-basic sects and validates the
rules-side census (fail-loud if the P3 wizard block is missing).

Meal census (B17, collapsed vs B16's 24): exactly 3 forced-meal sects
270/298/314, all with the identical raw Grand Huntmastery-exempt
template ("unless you possess the Discipline of Grand Huntmastery, you
must eat a Meal or lose 3 ENDURANCE points", verified in source at all
3 sects) coded P2 via b17_require_meal; hunted print upgraded loud
here (B16 P3 form). 0 plain forced-eat sects, 0 Grand Nexus+meal
same-sentence sects, 0 meal-gain / give-food / list-take sects (P2
census held), so no other meal variant is cloned. 17 narrative-only
food/hunger sects stay prose (P2 census).
Explicit restores coded basic at P2, upgraded here to actual-delta
capped dead-guarded prints (B16 P3 form): sect16 +3, sect155 full
restore-to-original-level. Sect155's Kai Exorcism prose is Sun Thane
tier themed, but the P2 unconditional coding is held at P3 (formal
tier gate audit is P5; no election hook added here).
Healer censuses (frontmatter + 350 sects, Dec 10):
- Laumspur: 0 sects in all 350 sect files; frontmatter equipmnt lists
  it as a kit-list item (2 statements: +4 END after combat, 1 dose)
  -> grant coded in the P3 wizards (New kit pick + Vet backpack step)
  with drink_b17_laumspur (+4) + b17_offer_laumspur tunnelled from the
  combat clones' Victory exits in rules.ink (B16 WIZ form); threshold
  break-off exit tunnelled at R1 (x5 calls). No sect-knot laumspur offers.
- Alether: 0 hits frontmatter + all 350 sects -> no machinery cloned.
- Wine: 0 sects + 0 frontmatter -> no machinery (no B17 wine toggle).
- Sabito: sects13/309 only (P2 coded consume/gate); Vet carry-over
  grant in the P3 wizard backpack chain (0 in-book gains, P2 ruling).
- Curing tick: R1 coded (generic_curing_pass below; was NOT coded at
  P3, decisions.log p3-curing explicit non-coding superseded at R1
  per B15/B16 precedent: retained RetCuring reads nowhere otherwise,
  toolkit tick inert here). healing(0) 298 / healing(1) 52 knots.
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + P2 markers + divert targets).

Requires book17/rules.ink P3 wizard block (b17_wiz_reset incl.
b17_tagazin_margin reset, choose_path/veteran_character/
new_character_new, drink_b17_laumspur/b17_offer_laumspur) before
inklecate. Bare **bold**; fix_bold_cond guards later.

Idempotent: knots with `// P3:` skip explicit. Fails loudly (exit 1)
if pattern missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK17 = HERE.parent
FULL = BOOK17 / "build" / "full"
CHUNKS = book_paths(BOOK17).chunks
RULES = BOOK17 / "rules.ink"

MARKER = "// P3:"

# Meal census: forced GH 3 (identical raw template at all 3 sects).
MEAL_GH_NOTES = {
    270: "single ->335 kept",
    298: "single ->320 kept",
    314: "single ->153 kept",
}

# Explicit restores coded basic at P2, upgraded here.
RESTORE16_MARKER = "// P2: +3 END restore coded basic (P3 actual-delta upgrade)\n"
RESTORE16_NOTE = "single ->289 kept"
FULL155_MARKER = ("// P2: restore END lost so far coded as basic full restore "
                  "(P3 actual-delta upgrade; single ->345 kept)\n")
FULL155_NOTE = "single ->345 kept (Kai Exorcism prose; unconditional coding held, tier gate is P5)"


def _meal_gh_p3(sid, note):
    hunted_old = '    {""}**Hunted a meal (Grand Huntmastery).**\n'
    hunted_new = '    {""}**Hunted a meal (Grand Huntmastery). (END: {lw_end})**\n'
    old_temp = "~ temp ate%d = b17_require_meal()\n" % sid
    new_temp = ("// P3: meal Grand Huntmastery hunt-first loud END (raw template; plain 0, GHGN 0; %s)\n" % note
                + old_temp)
    return [("str", old_temp, new_temp), ("str", hunted_old, hunted_new)]


def _restore_p3_block(sid, n):
    return ("{lw_dead == 0:\n"
            "    ~ temp r17%d = lw_end\n"
            "    ~ lw_end = lw_end + %d\n"
            "    { lw_end > lw_end_max:\n"
            "        ~ lw_end = lw_end_max\n"
            "    }\n"
            "    { lw_end > r17%d:\n"
            '        {""}**Restored {lw_end - r17%d} END. (END: {lw_end})**\n'
            "    }\n"
            "    { lw_end == r17%d:\n"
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


def _restore16_p3():
    new = (RESTORE16_MARKER
           + "// P3: explicit restore +3 END loud capped dead-guarded (unconditional; actual-delta print; %s)\n"
           % RESTORE16_NOTE
           + _restore_p3_block(16, 3))
    return ("str", RESTORE16_MARKER + _restore_old_block(3), new)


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
            "    ~ temp r17%d = lw_end\n"
            "    ~ lw_end = lw_end_max\n"
            "    { lw_end_max > r17%d:\n"
            '        {""}**Restored {lw_end_max - r17%d} ENDURANCE to original level. (END: {lw_end})**\n'
            "    }\n"
            "    { lw_end_max == r17%d:\n"
            '        {""}**Already at full END. (END: {lw_end})**\n'
            "    }\n"
            "}\n"
            "{lw_dead:\n"
            "    -> game_over\n"
            "}\n") % (sid, sid, sid, sid)

def _full155_p3():
    new = (FULL155_MARKER
           + "// P3: explicit full restore loud capped dead-guarded (actual-delta print; %s)\n"
           % FULL155_NOTE
           + _full_p3_block(155))
    return ("str", FULL155_MARKER + _full_old_block(), new)


PATCHES = {}
for sid, note in MEAL_GH_NOTES.items():
    PATCHES[sid] = _meal_gh_p3(sid, note)
PATCHES[16] = [_restore16_p3()]
PATCHES[155] = [_full155_p3()]


def generic_curing_pass(errors):
    # R1: Curing +1 per non-combat section (B16 p3 pattern). Every
    # end_section_healing(0) knot gets b17_curing_tick(0) after it; combat
    # knots use healing(1) and are disjoint (asserted). Idempotent.
    gen_curing = []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        for sid, _s, _e in spans:
            k = knots[sid]
            if "~ end_section_healing(0)" in k and "b17_curing_tick" not in k:
                n = k.count("~ end_section_healing(0)")
                if n != 1:
                    errors.append(f"sect{sid} curing-tick found {n}x (want 1x)")
                    continue
                if "-> combat(" in k or "combat_temp(" in k or "combat_win_branch(" in k or "combat_threshold(" in k:
                    errors.append(f"sect{sid} curing-tick skipped: combat knot with healing(0)")
                    continue
                knots[sid] = k.replace(
                    "~ end_section_healing(0)",
                    "~ end_section_healing(0)\n// P3: Curing +1/section non-combat\n~ b17_curing_tick(0)", 1)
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
                              draft_hint="run draft.py --book 17 first (then enrich_p1, enrich_p2)")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    report_missing(PATCHES, set(patched) | set(skipped), errors)
    gen_curing = generic_curing_pass(errors)
    _allk = "".join(read_text(FULL / f) for f in CHUNKS)
    _ntick = _allk.count("~ b17_curing_tick(0)")
    if _ntick != 298:
        errors.append(f"curing ticks {_ntick}x (want 298 healing(0) knots)")
    print(f"p3: curing total ticks={_ntick} (want 298)")
    print(f"p3: patched={sorted(patched)} skipped={sorted(skipped)}")
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b17_require_meal", "function b17_curing_tick", "function drink_b17_laumspur",
                 "=== b17_offer_laumspur ===", "function b17_wiz_reset",
                 "=== veteran_character ===", "=== new_character_new ===",
                 "=== choose_path ===", "~ b17_tagazin_margin = 0",
                 "{ LIST_COUNT(grand_master) >= 8:", "{ LIST_COUNT(grand_master) >= 4:",
                 "kit_picks >= 4", "{ LIST_COUNT(b17_gwm) >= 6:",
                 "{ LIST_COUNT(b17_gwm) >= 2:", "(29-38)", "(38-47)",
                 "roll_rnt() + 25", "roll_rnt() + 30", "roll_rnt() + 20",
                 "~ add_weapon(Broadsword)", "~ b17_has_sabito = 1",
                 "{ b17_has_silver_bow == 1:",
                 "LIST_COUNT(weapons) + b17_has_bow + b17_has_silver_bow"):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 wizard block first")
    if rules.count("~ pack_cap = 10") < 2:
        errors.append("rules.ink pack_cap=10 sites <2 (want dispatcher + wiz_reset, both paths pre-offer)")
    if rules.count("-> b17_offer_laumspur ->") != 5:
        errors.append(f"rules.ink laumspur win-exit offers {rules.count('-> b17_offer_laumspur ->')}x (want 5 win exits: 4 Victory + threshold break-off, R1)")
    for banned in ("offer_b17_alether", "b17_bonus_alether", "b17_has_alether",
                   "offer_b17_wine", "drink_b17_wine",
                   "function b17_require_meal_plain", "function b17_require_meal_ghgn"):
        if banned in rules:
            errors.append(f"rules.ink has {banned} (want none: 0-census healers / 0 plain+GHGN meal sects)")
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    meal_knots = sorted(s for s, k in tables.items() if "b17_require_meal()" in k)
    if meal_knots != [270, 298, 314]:
        errors.append(f"forced-meal knots {meal_knots} (want [270, 298, 314])")
    for sid in MEAL_GH_NOTES:
        k = tables.get(sid, "")
        loud = "**Hunted a meal (Grand Huntmastery). (END: {lw_end})**"
        plain = "**Hunted a meal (Grand Huntmastery).**"
        for need in ("b17_require_meal()", "ate%d == 2" % sid, loud,
                     "Ate 1 Meal. Meals: {meals}.",
                     "Starved. Lost {b17_last_starve} END. (END: {lw_end})",
                     "// P3: meal Grand Huntmastery hunt-first"):
            if need not in k:
                errors.append(f"sect{sid} P3 meal pattern missing ({need})")
        if k.count(loud) != 1 or plain in k:
            errors.append(f"sect{sid} hunted prints loud={k.count(loud)} plain-present={plain in k} (want loud x1 only)")
    k16 = tables.get(16, "")
    for need in ("~ lw_end = lw_end + 3", "Restored {lw_end - r1716} END.",
                 "// P3: explicit restore +3 END loud capped dead-guarded"):
        if need not in k16:
            errors.append(f"sect16 P3 restore pattern missing ({need})")
    if "Restored 3 ENDURANCE." in k16:
        errors.append("sect16 P2 basic restore print remains (want actual-delta only)")
    k155 = tables.get(155, "")
    for need in ("~ lw_end = lw_end_max",
                 "Restored {lw_end_max - r17155} ENDURANCE to original level.",
                 "// P3: explicit full restore loud capped dead-guarded"):
        if need not in k155:
            errors.append(f"sect155 P3 restore pattern missing ({need})")
    if "**Restored ENDURANCE to original level.**" in k155:
        errors.append("sect155 P2 basic restore print remains (want actual-delta only)")
    for sid, k in tables.items():
        if "b17_offer_laumspur" in k or "drink_b17_laumspur" in k:
            errors.append(f"sect{sid} has Laumspur knot offer (want none: wiring is combat Victory exits in rules.ink)")
        if "offer_b17_alether" in k or "offer_b17_wine" in k:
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
