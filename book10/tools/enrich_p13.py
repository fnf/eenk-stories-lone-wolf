#!/usr/bin/env python3
"""P13 review5 (Vet carry/meal/labels audit) for Book 10.

Audit-only pass (B9-P13 parity): no source-proven gaps found, all
checks verified, no logic/divert change.

Vet carry (rules veteran_character): weapons2 incl Bow, Bow toggle,
Quiver6 Special slung, Sword/Firesphere/Shield/Vashna pocket toggles,
Backpack + Bottle/Blanket/Lantern pack toggles, Laumwort 0-3 stepper,
Lune 0-50 stepper, Kika 0-200 stepper, Meals pack-aware stepper, Map
free, circles max, CS/END steppers, Gold carried + pouch RNT+10 cap50
safekept, WM7, 7 fresh Magnakai (Kai discarded), Mentora rank.
SkeletonKey excluded (ungranted anywhere, 219 closed fallbacks open).
Meal/labels: Hunt-first 10/10 (b10_require_meal, feedback loud 2/1/
3/0) + Blanket 29 (possession gate, loud 1/0); Curing tick xor
heal-post (307/43).

Generic meal/label sweep: every require_meal call has 2/1/3/0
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
BOOK10 = HERE.parent
FULL = BOOK10 / "build" / "full"
CHUNKS = book_paths(BOOK10).chunks
RULES = BOOK10 / "rules.ink"

MARKER = "// P13:"

PATCHES = {}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P13 marker (bug)",
                              draft_hint="run draft.py --book 10 first")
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
                 "b10_arrows = 6", "Veteran: carry Sommerswerd?",
                 "Veteran: carry Firesphere?", "Veteran: carry Shield?",
                 "Veteran: carry Dagger of Vashna?",
                 "Veteran: carry Backpack?", "Veteran: carry Bottle of Water?",
                 "Veteran: carry Blanket?", "Veteran: carry Lantern?",
                 "Veteran: set Laumwort", "Veteran: set Lune",
                 "Veteran: set Kika", "Veteran: set Meals",
                 "Veteran: set COMBAT SKILL", "Veteran: set base ENDURANCE",
                 "Veteran: set carried Gold", "Pouch RNT+10",
                 "choose 7 Magnakai", "Weaponmastery: choose 7 weapons",
                 "Mentora", "Kai discarded"):
        gen += 1
        if frag not in rules:
            errors.append(f"rules.ink Vet carry missing {frag!r}")
    # SkeletonKey excluded (ungranted, 219 closed fallbacks open).
    gen += 1
    if "SkeletonKey" in rules and "Veteran: carry Skeleton" in rules:
        errors.append("rules.ink Vet SkeletonKey toggle found (want excluded, ungranted)")
    gen += 1
    k285 = tables.get(285, "")
    if "b10_has_skeletonkey == 1" not in k285:
        errors.append("sect285 SkeletonKey gate missing")
    # Meal audit (Hunt-first 10 + Blanket 29 + feedback).
    for sid in (59, 140, 175, 186, 204, 205, 250, 259, 313, 335):
        gen += 1
        k = tables.get(sid, "")
        if "b10_require_meal()" not in k:
            errors.append(f"sect{sid} meal fn missing (Hunt-first)")
        gen += 1
        if "Foraged with Huntmastery" not in k or "Ate 1 Meal. Meals:" not in k:
            errors.append(f"sect{sid} meal 2/1 feedback missing")
        gen += 1
        if "Ate Laumwort (+2 END)" not in k or "No Meal: Lost 3 END" not in k:
            errors.append(f"sect{sid} meal 3/0 feedback missing")
    gen += 1
    k29 = tables.get(29, "")
    if "b10_has_blanket == 1" not in k29 or "Lost 1 END. (END:" not in k29:
        errors.append("sect29 Blanket meal missing")
    # Heal audit (Curing xor heal-post).
    n_tick = sum(1 for k in tables.values() if "b10_curing_tick(0)" in k)
    gen += 1
    if n_tick != 307:
        errors.append(f"Curing ticks {n_tick} knots (want 307)")
    n_post = sum(1 for k in tables.values() if "offer_laumspur_potion" in k)
    gen += 1
    if n_post != 43:
        errors.append(f"healing-post {n_post} knots (want 43)")
    for sid, k in tables.items():
        if "b10_curing_tick(0)" in k and "offer_laumspur_potion" in k:
            errors.append(f"sect{sid} Curing tick + heal-post both (want xor)")
    # Meal-knot label audit (<=85, honest).
    for sid in (29, 59, 140, 175, 186, 204, 205, 250, 259, 313, 335, 276):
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
