#!/usr/bin/env python3
"""P14 review6 (timed/caps tightening) for Book 9 (idempotent).

Explicit fix: 184 2-shot loud-honest (0-safe net; 237 >=2 gate
guarantees both in practice, else-branch keeps feedback true).

Timed audit (no softlock, =3 fast per 104/244 precedent):
- 3 win<=3->117 else->276 (win_branch, no temp).
- 104 -3 unless Hunt/Div + double + win<=3->228 else->322
  (save/restore all exits incl timeout->322).
- 244 Animal+2 + win<=3->306 else->148 (save/restore all exits
  incl timeout->148).
Capped audit: 82 -2 unless Hunt + venomx2 + immune-both + max4
(win->247 timeout->151, save/restore all exits).
Evade caps: immediate (36/86/119/...) vs after-N (98 after-1)
verified vs P1 wiring; evade diverts preserved.

Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + divert targets + markers).
Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P14:` skip explicit ops.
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

MARKER = "// P14:"

PATCHES = {
    184: [("str",
           "~ temp f184b = b9_use_arrow()\n"
           "**Fired 2 Arrows. Arrows: {b9_arrows}.**\n"
           "-> sect241",
           "~ temp f184b = b9_use_arrow()\n"
           "// P14: loud-honest 2-shot (0-safe net)\n"
           "{ f184a == 1 and f184b == 1:\n"
           "    **Fired 2 Arrows. Arrows: {b9_arrows}.**\n"
           "}\n"
           "{ f184a == 0 or f184b == 0:\n"
           "    **Fired Arrows. Arrows: {b9_arrows}.**\n"
           "}\n"
           "-> sect241")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P14 marker (bug)",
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
    # Explicit verify.
    k184 = tables.get(184, "")
    if "f184a == 1 and f184b == 1" not in k184:
        errors.append("sect184 2-shot honest loud missing")
    if "-> sect241" not in k184:
        errors.append("sect184 divert 241 missing (no-divert rule)")
    if "b9_arrows >= 2" not in tables.get(237, ""):
        errors.append("sect237 >=2 arrow gate missing (->184 needs 2)")
    # Timed verify (win_branch + <=3/else + =3 fast + revert).
    for sid, fast, slow in ((3, 117, 276), (104, 228, 322), (244, 306, 148)):
        k = tables.get(sid, "")
        if "combat_win_branch(" not in k:
            errors.append(f"sect{sid} timed win_branch missing")
        if "b9_win_rounds <= 3" not in k:
            errors.append(f"sect{sid} timed <=3 branch missing (=3 fast)")
        if f"-> sect{fast}" not in k or f"-> sect{slow}" not in k:
            errors.append(f"sect{sid} timed diverts {fast}/{slow} missing")
    # Capped verify (82 max4 + timeout/win + revert).
    k82 = tables.get(82, "")
    if "combat_capped(" not in k82 or ", 4) ->" not in k82:
        errors.append("sect82 capped max4 missing")
    if "-> sect247" not in k82 or "-> sect151" not in k82:
        errors.append("sect82 win/timeout diverts 247/151 missing")
    if k82.count("~ lw_cs = b9_saved82") != 3:
        errors.append("sect82 revert count != 3x (dead/timeout/fallthrough)")
    # Evade caps spot-verify (immediate vs after-N + diverts).
    for sid, frag, divs in ((98, ", 1, 1, 0)", (223, 174)),
                            (36, ", 1, 0, 0)", (328, 170)),
                            (119, ", 1, 0, 0)", (49, 170))):
        k = tables.get(sid, "")
        if frag not in k:
            errors.append(f"sect{sid} evade args missing ({frag})")
        for d in divs:
            if f"-> sect{d}" not in k:
                errors.append(f"sect{sid} evade divert {d} missing")
    # Combat-cap rules audit (evade max rounds + win_rounds tracking).
    rules = read_text(RULES) if RULES.exists() else ""
    for frag in ("b9_win_rounds", "evade_rounds", "max_rounds",
                 "combat_win_branch", "combat_capped"):
        if frag not in rules:
            errors.append(f"rules.ink timed/capped missing {frag!r}")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p14: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p14: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
