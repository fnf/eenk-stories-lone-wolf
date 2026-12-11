#!/usr/bin/env python3
"""P14 review6 (timed/caps/evade + 172 honest) for Book 10 (idempotent).

Explicit fix: 172 halve-END honest (raw halves ENDURANCE losses
sustained, Jarel draws half attacks; P1 coded halve-CS via lw_cs/2,
reversing difficulty harder-vs-easier; no engine halve flag exists
and engine/ frozen, so remove CS-halve to plain combat + note; MC
ALLOW15 172 midlow re-verified post-fix).

Timed audit (no softlock, or-less fast per link targets):
- 28 win<=4->169 else->309 + Hunt-3 save (first-1 approx whole,
  documented P1; win_branch has no temp+R1 combined fn).
- 41 win<=3->326 else->10, 126 win<=4->11 else->321,
  180 win<=2->316 else->261 + immune, 187 win<=4->202 else->234,
  245 win<=4->169 else->309 +2 save, 336 win<=4->202 else->234 +
  unarmed-R1, 349 win<=4->202 else->234 (all win_branch, no temp).
Capped audit: 0 capped in 43 (no still-fighting/free-rounds; rules
provide capped for pattern, unused).
Evade caps: immediate (81/132/216 ev0) vs after-N (113 after-3,
118 after-2) verified vs P1 wiring; evade diverts preserved.
Temp audit: 6 temp (54 -3 whole + WM-Bow -2, 118 +2 Animal whole,
168 +2 whole, 251 +2 R1, 288 +2 whole, 304 -3 whole + noshield/
nosword) verified vs P1 wiring.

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
BOOK10 = HERE.parent
FULL = BOOK10 / "build" / "full"
CHUNKS = book_paths(BOOK10).chunks
RULES = BOOK10 / "rules.ink"

MARKER = "// P14:"

PATCHES = {
    172: [("str",
           "// P1: halve CS whole (win->217)\n"
           "~ temp saved172 = lw_cs\n"
           "~ lw_cs = lw_cs / 2\n",
           "// P1: halve CS whole (win->217)\n"
           "// P14: halve-END honest (raw halves END losses, Jarel draws half; no engine halve flag, P1 CS-halve reversed difficulty, removed to plain)\n"),
          ("str",
           "~ lw_cs = saved172\n-> sect217",
           "-> sect217")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P14 marker (bug)",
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
    # Explicit verify.
    k172 = tables.get(172, "")
    if "halve-END honest" not in k172:
        errors.append("sect172 honest note missing")
    if "saved172" in k172:
        errors.append("sect172 saved172 remains (want removed to plain)")
    if "-> sect217" not in k172:
        errors.append("sect172 divert 217 missing (no-divert rule)")
    if '-> combat("Gorodon", 29, 36, 0, 0, 0) ->' not in k172:
        errors.append("sect172 plain combat missing")
    # Timed verify (win_branch + <=N/else + diverts).
    for sid, le, fast, slow in ((28, 4, 169, 309), (41, 3, 326, 10),
                                (126, 4, 11, 321), (180, 2, 316, 261),
                                (187, 4, 202, 234), (245, 4, 169, 309),
                                (336, 4, 202, 234), (349, 4, 202, 234)):
        k = tables.get(sid, "")
        if "combat_win_branch" not in k:
            errors.append(f"sect{sid} timed win_branch missing")
        if f"b10_win_rounds <= {le}" not in k:
            errors.append(f"sect{sid} timed <={le} branch missing")
        if f"-> sect{fast}" not in k or f"-> sect{slow}" not in k:
            errors.append(f"sect{sid} timed diverts {fast}/{slow} missing")
    # 245 save/restore preserved (Dec 11: 28 is win_branch_temp R1, no save).
    if "combat_win_branch_temp(" not in tables.get(28, "") or "saved28" in tables.get(28, ""):
        errors.append("sect28 win_branch_temp R1 missing / saved28 remains")
    for sid, var in ((245, "saved245"),):
        k = tables.get(sid, "")
        if f"~ temp {var} = lw_cs" not in k or k.count(f"~ lw_cs = {var}") != 3:
            errors.append(f"sect{sid} save/restore {var} missing (want 3x)")
    # Capped verify (0 in B10).
    for sid, k in sorted(tables.items()):
        if "combat_capped(" in k:
            errors.append(f"sect{sid} unexpected capped (want 0 in B10)")
    # Evade caps spot-verify (immediate vs after-N + diverts).
    for sid, frag, divs in ((81, '"Akataz Pack", 28, 45, 1, 0, 0', (340, 268)),
                            (113, '"Baron Shinzar (with Ogg-kor-kaggaz)", 40, 50, 1, 3, 1', (229, 300)),
                            (118, '"Partisan Horsemen", 28, 32, 1, 2, 0', (39, 239)),
                            (132, '"Partisans", 24, 36, 1, 0, 0', (23, 170)),
                            (216, '"Partisans", 24, 36, 1, 0, 0', (23, 170))):
        k = tables.get(sid, "")
        if frag not in k:
            errors.append(f"sect{sid} evade args missing ({frag[:40]}...)")
        for d in divs:
            if f"-> sect{d}" not in k:
                errors.append(f"sect{sid} evade divert {d} missing")
    # Temp spot-verify (7 temp deltas + rounds; Dec 11 +28 win_branch_temp).
    for sid, frag in ((28, "delta28 = -3"), (54, "delta54 = -3"), (118, "delta118"),
                      (168, "delta168 = 2"), (251, "delta251 = 2"),
                      (288, "delta288 = 2"), (304, "delta304 = -3")):
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} temp {frag} missing")
    if ", delta251, 1) ->" not in tables.get(251, ""):
        errors.append("sect251 temp R1 rounds missing (want 1)")
    # Combat-cap rules audit (evade max rounds + win_rounds tracking).
    rules = read_text(RULES) if RULES.exists() else ""
    for frag in ("b10_win_rounds", "evade_rounds", "max_rounds",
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
