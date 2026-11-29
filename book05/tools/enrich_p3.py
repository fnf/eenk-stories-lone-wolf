#!/usr/bin/env python3
"""P3 Alether/heal/meal enrichment for Book 5 draft (idempotent, stdlib only).

7 explicit knots (4/91/168/330/361 win-or-timeout, 20 win/timeout/evaded
half-restore ordering, 135 win half-restore ordering) plus 3 generic
sweeps: offer_alether before every combat call (all 9 B5 verbs, 39 knots /
39 blocks), healing-post win-only (32 knots), meal-after offer_laumspur_potion
(2 knots: 137 w1, 320 w0). Section numbers, stat numbers and Ink code
templates only. Match patterns avoid prose (Ink code context + divert
targets + P1/P2 markers). Emitted Ink uses bare **bold** (none emitted
here; rules.ink prints guarded by tools/fix_bold_cond.py later).

Requires book05/rules.ink P1/P2 (b5_effective_cs Alether-2 fix, drink/offer
Alether, drink/offer LaumspurPotion, offer Larnuma/Rendalim/Oede) before
inklecate. No rules change in P3 (all offers already exist).

Heal-post suite (weakest-first): Larnuma +2, Healing +4, Laumspur Potion +4,
Rendalim +6, Oede +10. Healing is dead in B5 (0 takes, harmless no-op) kept
for B4 parity + Veteran carryover future. Larnuma/Rendalim/Oede would be
dead without P3 (shops sell, never offered). Oede quest risk accepted
(321 gate + 270 flee alternative, Keep option safe).

Idempotent: knots already containing `// P3:` skip explicit ops;
generic passes skip knots containing respective offers.
Fails loudly (exit 1) if any expected pattern is missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import (explicit_split_pass, report_missing, sweep_healing_posts,
                    sweep_meal_offers, sweep_offer_before_combat, todo_counts)

HERE = Path(__file__).resolve().parent
BOOK05 = HERE.parent
FULL = BOOK05 / "build" / "full"
CHUNKS = book_paths(BOOK05).chunks
RULES = BOOK05 / "rules.ink"

MARKER = "// P3:"

# B5 combat verbs: sweep_offer_before_combat takes bare suffixes (it
# prepends "-> "), sweep_healing_posts takes divert prefixes.
OFFER_VERBS_B5 = ("combat_capped_parry(", "combat_capped_2evade(",
                  "combat_capped(", "combat_temp(", "combat_surprise(",
                  "combat_double(", "combat_rnt_trap(", "combat_oneround(",
                  "combat(")
HEAL_VERBS_B5 = tuple("-> " + v for v in OFFER_VERBS_B5)

ALETHER_OFFER = "-> offer_alether ->"
ALETHER_MARKER = "// P3: offer Alether pre-combat"
MEAL_MARKER = "// P3: offer laumspur after meal"
MEAL_OFFER = "-> offer_laumspur_potion ->"

# Weakest-first: Larnuma +2, Healing +4, Laumspur +4, Rendalim +6, Oede +10.
HEALING_GATED_P3 = (
    "~ end_section_healing(1)\n"
    "// P3: offer healing+laumspur+larnuma+rendalim+oede post-combat (win-only)\n"
    '{combat_result == "win" and lw_dead == 0:\n'
    "-> offer_b5_larnuma ->\n"
    "-> offer_healing_potion ->\n"
    "-> offer_laumspur_potion ->\n"
    "-> offer_b5_rendalim ->\n"
    "-> offer_b5_oede ->\n"
    "}"
)

HEALING_GATED_TIMEOUT_P3 = (
    "~ end_section_healing(1)\n"
    "// P3: heal-post win-or-timeout (both alive-continue, enemy dead or interrupted)\n"
    '{((combat_result == "win" or combat_result == "timeout") and lw_dead == 0):\n'
    "-> offer_b5_larnuma ->\n"
    "-> offer_healing_potion ->\n"
    "-> offer_laumspur_potion ->\n"
    "-> offer_b5_rendalim ->\n"
    "-> offer_b5_oede ->\n"
    "}"
)

# Explicit heal excludes from the generic win-only sweep: 4/91/168/330/361
# need win-or-timeout (both alive-continue), 20/135 need half-restore-first
# ordering (potion before half-restore would waste: restore caps at entry).
HEAL_EXCLUDE = (4, 20, 91, 135, 168, 330, 361)
MEAL_EXCLUDE = ()

# Each op: ("str", old, new) exact-once. New text carries `// P3:`.
PATCHES = {
    4: [("str",
          '-> combat_capped_parry("Palace Gaoler", 14, 21, 0, 0, 0, 4) ->\n~ end_section_healing(1)',
          '-> combat_capped_parry("Palace Gaoler", 14, 21, 0, 0, 0, 4) ->\n' + HEALING_GATED_TIMEOUT_P3)],
    91: [("str",
           '~ lw_cs = lw_cs - 4\n-> combat_capped("Palace Gaoler", 14, 21, 0, 0, 0, 4) ->\n~ lw_cs = lw_cs + 4\n~ end_section_healing(1)',
           '~ lw_cs = lw_cs - 4\n-> combat_capped("Palace Gaoler", 14, 21, 0, 0, 0, 4) ->\n~ lw_cs = lw_cs + 4\n' + HEALING_GATED_TIMEOUT_P3)],
    168: [("str",
            '-> combat_capped("Vestibule Guard", 15, 23, 0, 0, 0, 3) ->\n~ end_section_healing(1)',
            '-> combat_capped("Vestibule Guard", 15, 23, 0, 0, 0, 3) ->\n' + HEALING_GATED_TIMEOUT_P3)],
    330: [("str",
            '-> combat_capped("Drakkar", 18, 23, 0, 0, 0, 2) ->\n~ end_section_healing(1)',
            '-> combat_capped("Drakkar", 18, 23, 0, 0, 0, 2) ->\n' + HEALING_GATED_TIMEOUT_P3)],
    361: [("str",
            '-> combat_capped("Drakkar", 18, 25, 0, 0, 0, 3) ->\n~ end_section_healing(1)',
            '-> combat_capped("Drakkar", 18, 25, 0, 0, 0, 3) ->\n' + HEALING_GATED_TIMEOUT_P3)],
    20: [("str",
           '{\n- combat_result == "dead":\n    -> sect161\n- combat_result == "win":\n    ~ b5_restore_half()\n    -> sect125\n- combat_result == "timeout":\n    -> sect82\n- combat_result == "evaded":\n    ~ b5_restore_half()\n    { b5_evade_target == 1:\n        -> sect142\n    }\n    -> sect176\n}',
           '{\n- combat_result == "dead":\n    -> sect161\n- combat_result == "win":\n    ~ b5_restore_half()\n    // P3: heal-post win (half-restore first, then potions)\n    -> offer_b5_larnuma ->\n    -> offer_healing_potion ->\n    -> offer_laumspur_potion ->\n    -> offer_b5_rendalim ->\n    -> offer_b5_oede ->\n    -> sect125\n- combat_result == "timeout":\n    // P3: heal-post timeout (potion only, no half-restore per fn1 win-or-evade)\n    -> offer_b5_larnuma ->\n    -> offer_healing_potion ->\n    -> offer_laumspur_potion ->\n    -> offer_b5_rendalim ->\n    -> offer_b5_oede ->\n    -> sect82\n- combat_result == "evaded":\n    ~ b5_restore_half()\n    { b5_evade_target == 1:\n        -> sect142\n    }\n    -> sect176\n}')],
    135: [("str",
            '{\n- combat_result == "dead":\n    -> sect161\n- combat_result == "win":\n    ~ b5_restore_half()\n    -> sect130\n}\n-> sect130',
            '{\n- combat_result == "dead":\n    -> sect161\n- combat_result == "win":\n    ~ b5_restore_half()\n    // P3: heal-post win (half-restore first, then potions)\n    -> offer_b5_larnuma ->\n    -> offer_healing_potion ->\n    -> offer_laumspur_potion ->\n    -> offer_b5_rendalim ->\n    -> offer_b5_oede ->\n    -> sect130\n}\n-> sect130')],
}


def generic_pass(errors, run_label):
    """Run the Alether + meal + healing generic sweeps over all chunks."""
    gen_alether, gen_meal, gen_heal = [], [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        gen_alether.extend(sweep_offer_before_combat(
            knots, spans, ALETHER_OFFER, ALETHER_MARKER, OFFER_VERBS_B5))
        gen_meal.extend(sweep_meal_offers(
            knots, spans, exclude=MEAL_EXCLUDE, marker_comment=MEAL_MARKER,
            offer_line=MEAL_OFFER))
        gen_heal.extend(sweep_healing_posts(
            knots, spans, gated=HEALING_GATED_P3, verbs=HEAL_VERBS_B5,
            exclude=HEAL_EXCLUDE, errors=errors, err_label="healing-post"))
        out = [head]
        for sid, _s, _e in spans:
            out.append(knots[sid])
        new_text = "".join(out)
        if new_text != text:
            write_text(p, new_text)
    print(f"p3: generic Alether knots={sorted(gen_alether)} count={len(gen_alether)}")
    print(f"p3: generic meal-after knots={sorted(gen_meal)} count={len(gen_meal)}")
    print(f"p3: generic healing-post knots={sorted(gen_heal)} count={len(gen_heal)}")
    return gen_alether, gen_meal, gen_heal


def main():
    errors = []
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P3 marker (bug)",
                              draft_hint="run draft.py --book 05 first")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: rules.ink P3 requirements (fail loudly before inklecate).
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b5_effective_cs", "function drink_alether",
                 "=== offer_alether ===", "function drink_laumspur_potion",
                 "=== offer_laumspur_potion ===", "=== offer_b5_larnuma ===",
                 "=== offer_b5_rendalim ===", "=== offer_b5_oede ==="):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P1/P2 rules patch first")
    if "alether_active" not in rules:
        errors.append("rules.ink b5_effective_cs missing Alether fix; apply P2 first")
    # Phase C: generic sweeps (Alether all verbs, meal-after, healing win-only).
    gen_alether, gen_meal, gen_heal = generic_pass(errors, "p3")
    # Phase D: quirk verifications (re-read after sweeps).
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    for sid in (4, 91, 168, 330, 361):
        if sid in tables and 'combat_result == "timeout"' not in tables[sid]:
            errors.append(f"sect{sid} win-or-timeout gate missing")
    if 20 in tables:
        k20 = tables[20]
        # Win leg: half-restore before potion; timeout leg: potion, no half-restore.
        if k20.count("offer_laumspur_potion ->") != 2:
            errors.append("sect20 want 2 potion legs (win + timeout, evaded none)")
        win_idx = k20.find('- combat_result == "win"')
        if win_idx >= 0:
            win_leg = k20[win_idx:win_idx+800]
            if win_leg.find("b5_restore_half()") > win_leg.find("offer_b5_larnuma"):
                errors.append("sect20 win leg potion before half-restore (want restore-first)")
        timeout_idx = k20.find('- combat_result == "timeout"')
        if timeout_idx >= 0:
            # Isolate timeout leg only (until next leg, else spill into evaded).
            ev_start = k20.find('- combat_result == "evaded"', timeout_idx)
            timeout_leg = k20[timeout_idx:ev_start if ev_start > timeout_idx else timeout_idx+800]
            if "b5_restore_half()" in timeout_leg:
                errors.append("sect20 timeout leg has half-restore (want potion-only)")
        ev_idx = k20.find('- combat_result == "evaded"')
        if ev_idx >= 0:
            ev_leg = k20[ev_idx:ev_idx+800]
            if "offer_b5_larnuma" in ev_leg or "offer_laumspur_potion" in ev_leg:
                errors.append("sect20 evaded leg has potion (want half-restore-only)")
    if 135 in tables:
        k135 = tables[135]
        if k135.count("offer_laumspur_potion ->") != 1:
            errors.append("sect135 want 1 potion leg (win only)")
        win_idx = k135.find('- combat_result == "win"')
        if win_idx >= 0:
            win_leg = k135[win_idx:win_idx+800]
            if win_leg.find("b5_restore_half()") > win_leg.find("offer_b5_larnuma"):
                errors.append("sect135 win leg potion before half-restore (want restore-first)")
    # 355 generic win-only: verify no timeout in heal gate (timeout divert kept).
    if 355 in tables:
        k355 = tables[355]
        heal_idx = k355.find("heal-post")
        if heal_idx >= 0:
            heal_gate = k355[heal_idx:heal_idx+600]
            if '"timeout"' in heal_gate:
                errors.append("sect355 heal gate includes timeout (want win-only)")
    for sid in (137, 320):
        if sid in tables and MEAL_OFFER not in tables[sid]:
            errors.append(f"sect{sid} meal-after offer missing")
    # Alether before combat (not before RNT bypass): 162 bypass diverts first.
    if 162 in tables:
        k162 = tables[162]
        if ALETHER_OFFER in k162:
            bypass_idx = k162.find("has_one_arm()")
            alether_idx = k162.find(ALETHER_OFFER)
            combat_idx = k162.find("-> combat(")
            if not (bypass_idx < alether_idx < combat_idx):
                errors.append("sect162 Alether misordered (want bypass->Alether->combat)")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p3: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p3: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
