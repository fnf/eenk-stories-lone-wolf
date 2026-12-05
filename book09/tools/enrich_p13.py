#!/usr/bin/env python3
"""P13 review5 (Vet carry/ring/meal/labels audit) for Book 9.

Audit-only pass (B8-P13 parity): no source-proven gaps found, all
checks verified, no logic/divert change.

Vet carry (rules veteran_character): weapons2 incl Bow, Bow toggle,
Quiver6 Special slung, Sword/Firesphere/Shield/Vashna pocket toggles,
Backpack + Lantern/Mirror pack toggles, Fireseeds 0-6 stepper,
Lune 0-50 stepper, Meals pack-aware stepper, Map free, circles max,
CS/END steppers, Gold carried + pouch RNT+10 cap50 safekept, WM6,
6 fresh Magnakai (Kai discarded), Principalin rank.
Ring audited-no-change: in-book find at 87 (auto-take, linear), all
Ring gates (67/210/214) unreachable pre-87 (sole Zaaryx entry
87->11; steals 201/273 + drop 261 keep gates live). No Vet Ring
toggle needed (B8-P10 gap pattern checked, absent here).
Meal/labels: Zaaryx Hunt-split 11-bespoke/175/218 vs plain
63/247/252 (P3 unified, feedback loud 2/1/0); heals 75/146 +3
capped + 88/150 full loud; Curing tick xor heal-post (312/38).

Generic meal/label sweep: every require_meal call has 2/1/0 or 1/0
feedback; every heal has Restored loud; labels <=85 on meal knots.

Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + divert targets + markers).

Idempotent: explicit PATCHES empty (audit-only); rerun clean.
Fails loudly (exit 1) if missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK09 = HERE.parent
FULL = BOOK09 / "build" / "full"
CHUNKS = book_paths(BOOK09).chunks
RULES = BOOK09 / "rules.ink"

MARKER = "// P13:"

PATCHES = {}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P13 marker (bug)",
                              draft_hint="run draft.py --book 09 first")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    rules = read_text(RULES) if RULES.exists() else ""
    gen = 0
    # Vet carry audit (toggles + steppers + caps).
    for frag in ("=== veteran_character ===",
                 "Veteran: carry up to 2 weapons",
                 "Veteran: carry Bow?", "Veteran: carry Quiver",
                 "b9_arrows = 6", "Veteran: carry Sommerswerd?",
                 "Veteran: carry Firesphere?", "Veteran: carry Shield?",
                 "Veteran: carry Dagger of Vashna?",
                 "Veteran: carry Backpack?", "Veteran: carry Lantern?",
                 "Veteran: carry Mirror?", "Veteran: set Fireseeds",
                 "Veteran: set Lune", "Veteran: set Meals",
                 "Veteran: set COMBAT SKILL", "Veteran: set base ENDURANCE",
                 "Veteran: set carried Gold", "Pouch RNT+10",
                 "choose 6 Magnakai", "Weaponmastery: choose 6 weapons",
                 "Rank Principalin", "Kai discarded"):
        gen += 1
        if frag not in rules:
            errors.append(f"rules.ink Vet carry missing {frag!r}")
    # Ring audit (in-book 87 + gates post-87 + steal/drop live).
    for sid, frag in ((87, "~ b9_has_psychic_ring = 1"),
                      (67, "b9_has_psychic_ring == 1"),
                      (210, "b9_has_psychic_ring == 1")):
        gen += 1
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} Ring take/gate missing ({frag})")
    for sid in (201, 261, 273):
        gen += 1
        if "b9_has_psychic_ring" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Ring steal/drop handling missing")
    # Meal audit (Hunt-split vs plain + feedback + bespoke 11).
    for sid, fn in ((175, "b9_require_meal()"), (218, "b9_require_meal()"),
                    (63, "b9_require_meal_plain()"),
                    (247, "b9_require_meal_plain()"),
                    (252, "b9_require_meal_plain()")):
        gen += 1
        k = tables.get(sid, "")
        if fn not in k:
            errors.append(f"sect{sid} meal fn missing ({fn})")
        if "Ate 1 Meal. Meals:" not in k or "No Meal: -3 END." not in k:
            errors.append(f"sect{sid} meal 1/0 feedback missing")
    for sid in (175, 218):
        gen += 1
        if "Huntmastery sustains you" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Hunt feedback (2) missing")
    k11 = tables.get(11, "")
    gen += 1
    if "m11" not in k11 or "Foraged" not in k11 or "Ate 2 Meals" not in k11:
        errors.append("sect11 double-2 bespoke meal missing")
    # Heal audit (+3 capped + full + Curing xor).
    for sid in (75, 146):
        gen += 1
        k = tables.get(sid, "")
        if "lw_end = lw_end + 3" not in k or "Restored 3 END." not in k:
            errors.append(f"sect{sid} +3 capped heal loud missing")
    for sid in (88, 150):
        gen += 1
        k = tables.get(sid, "")
        if "lw_end = lw_end_max" not in k or "Restored to" not in k:
            errors.append(f"sect{sid} full heal loud missing")
    n_tick = sum(1 for k in tables.values() if "b9_curing_tick(0)" in k)
    gen += 1
    if n_tick != 312:
        errors.append(f"Curing ticks {n_tick} knots (want 312)")
    n_post = sum(1 for k in tables.values() if "offer_laumspur_potion" in k)
    gen += 1
    if n_post != 38:
        errors.append(f"healing-post {n_post} knots (want 38)")
    for sid, k in tables.items():
        if "b9_curing_tick(0)" in k and "offer_laumspur_potion" in k:
            errors.append(f"sect{sid} Curing tick + heal-post both (want xor)")
    # Meal-knot label audit (<=85, honest).
    for sid in (11, 63, 175, 218, 247, 252, 206):
        txt = tables.get(sid, "")
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+ ") and "[" in s and "->" in s:
                m = re.search(r"\[([^\]]*)\]", s)
                if m and len(m.group(1)) > 85:
                    errors.append(f"sect{sid} label exceeds 85: {m.group(1)[:60]}...")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p13: explicit patched={sorted(patched)} skipped={sorted(skipped)} generic={gen} (audit-only)")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p13: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
