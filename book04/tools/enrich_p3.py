#!/usr/bin/env python3
"""P3 Alether/heal/meal enrichment for Book 4 draft (idempotent, stdlib only).

8 explicit knots (36/47/56 residual win-only, 193/260 win-or-timeout,
133 flawless flag-before-potions, 46/65 illusion no-heal markers) plus
3 generic sweeps: offer_alether before every combat call (all 8 B4 verbs,
45 knots / 58 blocks), healing-post win-only (37 knots), meal-after
offer_laumspur (13 knots). Section numbers, stat numbers and Ink code
templates only. Match patterns avoid prose (Ink code context + divert
targets + P1/P2 markers). Emitted Ink uses bare **bold** (none emitted
here; rules.ink prints guarded by tools/fix_bold_cond.py later).

Requires book04/rules.ink P3 (b4_effective_cs +2, drink/offer Alether,
drink/offer LaumspurPotion) before inklecate.

Idempotent: knots already containing `// P3:` skip explicit ops;
generic passes skip knots containing respective offers.
Fails loudly (exit 1) if any expected pattern is missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import (explicit_split_pass, report_missing, sweep_healing_posts,
                    sweep_meal_offers, sweep_offer_before_combat, todo_counts)

HERE = Path(__file__).resolve().parent
BOOK04 = HERE.parent
FULL = BOOK04 / "build" / "full"
RULES = BOOK04 / "rules.ink"

MARKER = "// P3:"

# B4 combat verbs: sweep_offer_before_combat takes bare suffixes (it
# prepends "-> "), sweep_healing_posts takes divert prefixes.
OFFER_VERBS_B4 = ("combat_capped_carry(", "combat_capped(", "combat_drain(",
                  "combat_surprise(", "combat_temp(", "combat_breath(",
                  "combat_oneround(", "combat(")
HEAL_VERBS_B4 = tuple("-> " + v for v in OFFER_VERBS_B4)

ALETHER_OFFER = "-> offer_alether ->"
ALETHER_MARKER = "// P3: offer Alether pre-combat"
MEAL_MARKER = "// P3: offer laumspur after meal"

HEALING_GATED_P3 = (
    "~ end_section_healing(1)\n"
    "// P3: offer healing+laumspur post-combat (win-only)\n"
    '{combat_result == "win" and lw_dead == 0:\n'
    "-> offer_healing_potion ->\n"
    "-> offer_laumspur_potion ->\n"
    "}"
)

# Explicit heal excludes from the generic win-only sweep: 36/47/56 need
# fast-leg + residual legs, 193/260 need win-or-timeout, 133 needs a
# pre-potion flawless flag, 46/65 ban potions (137/281/298 have no
# combat/meal/heal1 and are listed for audit only).
HEAL_EXCLUDE = (36, 46, 47, 56, 65, 133, 137, 193, 260, 281, 298)
MEAL_EXCLUDE = (137, 281, 298)

# Each op: ("str", old, new) exact-once. New text carries `// P3:`.
PATCHES = {
    36: [("str",
          '-> combat_capped_carry("Vassagonian Warhound", 17, 25, 0, 0, 0, 3) ->\n~ end_section_healing(1)',
          '-> combat_capped_carry("Vassagonian Warhound", 17, 25, 0, 0, 0, 3) ->\n~ end_section_healing(1)\n'
          '// P3: heal-post win-only (fast-kill leg)\n'
          '{combat_result == "win" and lw_dead == 0:\n-> offer_healing_potion ->\n-> offer_laumspur_potion ->\n}'),
         ("str",
          '-> combat("Vassagonian Warhound", 17, capped_foe_end, 0, 0, 0) ->\n~ end_section_healing(0)',
          '-> combat("Vassagonian Warhound", 17, capped_foe_end, 0, 0, 0) ->\n~ end_section_healing(0)\n'
          '// P3: heal-post residual win-only\n'
          '{combat_result == "win" and lw_dead == 0:\n-> offer_healing_potion ->\n-> offer_laumspur_potion ->\n}')],
    47: [("str",
          '-> combat_capped_carry("Giant Meresquid", 16, 37, 0, 0, 0, 5) ->\n~ end_section_healing(1)',
          '-> combat_capped_carry("Giant Meresquid", 16, 37, 0, 0, 0, 5) ->\n~ end_section_healing(1)\n'
          '// P3: heal-post win-only (fast-kill leg)\n'
          '{combat_result == "win" and lw_dead == 0:\n-> offer_healing_potion ->\n-> offer_laumspur_potion ->\n}'),
         ("str",
          '-> combat("Giant Meresquid", 16, capped_foe_end, 0, 0, 0) ->\n~ end_section_healing(0)',
          '-> combat("Giant Meresquid", 16, capped_foe_end, 0, 0, 0) ->\n~ end_section_healing(0)\n'
          '// P3: heal-post residual win-only\n'
          '{combat_result == "win" and lw_dead == 0:\n-> offer_healing_potion ->\n-> offer_laumspur_potion ->\n}')],
    56: [("str",
          '-> combat_capped_carry("Wounded Guard", 12, 18, 0, 0, 0, 3) ->\n~ end_section_healing(1)',
          '-> combat_capped_carry("Wounded Guard", 12, 18, 0, 0, 0, 3) ->\n~ end_section_healing(1)\n'
          '// P3: heal-post win-only (fast-kill leg)\n'
          '{combat_result == "win" and lw_dead == 0:\n-> offer_healing_potion ->\n-> offer_laumspur_potion ->\n}'),
         ("str",
          '-> combat("Wounded Guard", 12, capped_foe_end, 0, 0, 0) ->\n~ end_section_healing(0)',
          '-> combat("Wounded Guard", 12, capped_foe_end, 0, 0, 0) ->\n~ end_section_healing(0)\n'
          '// P3: heal-post residual win-only\n'
          '{combat_result == "win" and lw_dead == 0:\n-> offer_healing_potion ->\n-> offer_laumspur_potion ->\n}')],
    193: [("str",
           '-> combat_capped("Vassagonian Warhounds", 17, 30, 0, 0, 0, 2) ->\n~ end_section_healing(1)',
           '-> combat_capped("Vassagonian Warhounds", 17, 30, 0, 0, 0, 2) ->\n~ end_section_healing(1)\n'
           '// P3: heal-post win-or-timeout (survive-or-win)\n'
           '{combat_result == "win" or combat_result == "timeout":\n-> offer_healing_potion ->\n-> offer_laumspur_potion ->\n}')],
    260: [("str",
           '-> combat_capped("Vassagonian Warhounds", 18, 30, 0, 0, 0, 3) ->\n~ end_section_healing(1)',
           '-> combat_capped("Vassagonian Warhounds", 18, 30, 0, 0, 0, 3) ->\n~ end_section_healing(1)\n'
           '// P3: heal-post win-or-timeout (survive-or-win)\n'
           '{combat_result == "win" or combat_result == "timeout":\n-> offer_healing_potion ->\n-> offer_laumspur_potion ->\n}')],
    133: [("str",
           "~ end_section_healing(1)\n~ check_death()",
           "~ end_section_healing(1)\n"
           "// P3: lost133 capture pre-potion (flawless-or-17, discipline-inclusive per P2)\n"
           "~ temp lost133 = 0\n"
           "{lw_end < start_end:\n"
           "    ~ lost133 = 1\n"
           "}\n"
           "// P3: heal-post win-only (flagged above, potions cannot mask flawless)\n"
           '{combat_result == "win" and lw_dead == 0:\n-> offer_healing_potion ->\n-> offer_laumspur_potion ->\n}\n'
           "~ check_death()"),
          ("str",
           "~ temp lost = 0\n{lw_end < start_end:\n    ~ lost = 1\n}\n{lost == 1:\n    -> sect17\n- else:\n    -> sect265\n}",
           "// P3: route on pre-potion lost133 (flawless-or-17 preserved)\n"
           "{lost133 == 1:\n    -> sect17\n- else:\n    -> sect265\n}")],
    46: [("str",
          '-> combat("Tunnel Fiend", 20, 10, 0, 0, 0) ->\n~ end_section_healing(1)',
          '-> combat("Tunnel Fiend", 20, 10, 0, 0, 0) ->\n~ end_section_healing(1)\n'
          '// P3: no heal-post (illusion wounds no-restore, 281)')],
    65: [("str",
          '-> combat("Tunnel Fiends", 20, 10, 0, 0, 0) ->\n~ end_section_healing(1)',
          '-> combat("Tunnel Fiends", 20, 10, 0, 0, 0) ->\n~ end_section_healing(1)\n'
          '// P3: no heal-post (illusion wounds no-restore, 298)')],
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
            knots, spans, ALETHER_OFFER, ALETHER_MARKER, OFFER_VERBS_B4))
        gen_meal.extend(sweep_meal_offers(
            knots, spans, exclude=MEAL_EXCLUDE, marker_comment=MEAL_MARKER))
        gen_heal.extend(sweep_healing_posts(
            knots, spans, gated=HEALING_GATED_P3, verbs=HEAL_VERBS_B4,
            exclude=HEAL_EXCLUDE, errors=errors))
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
                              draft_hint="run draft.py --book 04 first")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: rules.ink P3 requirements (fail loudly before inklecate).
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b4_effective_cs", "function drink_alether",
                 "=== offer_alether ===", "function drink_laumspur_potion",
                 "=== offer_laumspur_potion ==="):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 rules patch first")
    if "b4_effective_cs(immune_mb)" not in rules:
        errors.append("rules.ink combats still call effective_cs; apply P3 +2 swap first")
    # Phase C: generic sweeps (Alether all verbs, meal-after, healing win-only).
    gen_alether, gen_meal, gen_heal = generic_pass(errors, "p3")
    # Phase D: quirk verifications (re-read after sweeps).
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    for sid in (46, 65):
        if sid in tables and "offer_healing_potion" in tables[sid]:
            errors.append(f"sect{sid} has heal-post (illusion no-restore)")
    for sid in (193, 260):
        if sid in tables and 'combat_result == "timeout"' not in tables[sid]:
            errors.append(f"sect{sid} win-or-timeout gate missing")
    if 133 in tables and "lost133" not in tables[133]:
        errors.append("sect133 lost133 flag missing")
    for sid in (36, 47, 56):
        if sid in tables and tables[sid].count("offer_laumspur_potion ->") != 2:
            errors.append(f"sect{sid} want 2 heal-post legs (fast + residual)")
    for sid in (194, 234):
        if sid in tables and ALETHER_OFFER in tables[sid]:
            k = tables[sid]
            if k.find("~ temp breath") > k.find(ALETHER_OFFER):
                errors.append(f"sect{sid} Alether before RNT (want RNT-first)")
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
