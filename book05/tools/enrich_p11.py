#!/usr/bin/env python3
"""P11 Issue #3 follow-up RNT loud feedback for Book 5 (idempotent, stdlib only).

Sections: 23 pre-1 loud, 372 pre-1 loud, 127 branch -1 loud. Presentation-only:
adds generic bold END feedback after silent state changes (P10 162/63/264
pattern, 0 sect diverts, no logic change). Bare ** intentional (guarded by
tools/fix_bold_cond.py later).

Audit (400 sections, Materials counts only): Materials RNT 34 matches
qa_config expected_rnt_list 34 + build roll_rnt 34 calls across 33 knots +
357 combat_rnt_trap = 34 knots. Draft OK 11 (56/198/205/222/229/247/275/305/
323/336/381) pure thresholds, no END loss; P1 hand 22 + 357 trap + 162 cost.
Shared draft.py fix (RNT+LOSE loud + 3-roll stakes verbatim) is no-op for
Book 5 (no draft RNT+LOSE, no 3-roll; 360 double-RNT bespoke loud intact).

Section numbers, stat numbers and Ink code templates only. Match patterns
avoid prose (Ink code context + divert targets + P1 markers).

Idempotent: knots already containing `// P11:` skip explicit ops.
Fails loudly (exit 1) if any expected pattern is missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths, split_knots, read_text
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK05 = HERE.parent
FULL = BOOK05 / "build" / "full"
CHUNKS = book_paths(BOOK05).chunks

MARKER = "// P11:"

PATCHES = {
    23: [("str",
          "// P1: pre-1 + one-arm-3 + Hunt+2 stack <=-1->77 <=6->192 else->114 (boring silent)\n~ lw_end = lw_end - 1\n~ check_death()\n{lw_dead:\n    -> game_over\n}",
          "// P1: pre-1 + one-arm-3 + Hunt+2 stack <=-1->77 <=6->192 else->114 (boring silent)\n// P11: pre-1 loud (0 divert, before death-check)\n~ lw_end = lw_end - 1\n**Lost 1 END (now {lw_end}/{lw_end_max}).**\n~ check_death()\n{lw_dead:\n    -> game_over\n}")],
    372: [("str",
          "// P1: pre-1 + MoM->269 + RNT Aspirant+2 <=3->366 else->277 (boring silent)\n~ lw_end = lw_end - 1\n~ check_death()\n{lw_dead:\n    -> game_over\n}",
          "// P1: pre-1 + MoM->269 + RNT Aspirant+2 <=3->366 else->277 (boring silent)\n// P11: pre-1 loud (0 divert, before death-check)\n~ lw_end = lw_end - 1\n**Lost 1 END (now {lw_end}/{lw_end_max}).**\n~ check_death()\n{lw_dead:\n    -> game_over\n}")],
    127: [("str",
          "    -> sect159\n- else:\n    ~ lw_end = lw_end - 1\n    ~ check_death()",
          "    -> sect159\n- else:\n    ~ lw_end = lw_end - 1\n    // P11: branch -1 loud (0 divert, before death-check)\n    **Lost 1 END (now {lw_end}/{lw_end_max}).**\n    ~ check_death()")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P11 marker (bug)",
                              draft_hint="run draft.py --book 05 first")
    if res is None:
        return 1
    patched, skipped = res
    # Verification gates (presence, not full semantics).
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    checks = [
        (23, "Lost 1 END", "23 pre-1 loud"),
        (372, "Lost 1 END", "372 pre-1 loud"),
        (127, "Lost 1 END", "127 branch loud"),
        (23, "// P11: pre-1 loud", "23 marker"),
        (372, "// P11: pre-1 loud", "372 marker"),
        (127, "// P11: branch -1 loud", "127 marker"),
    ]
    for sid, sub, msg in checks:
        if sub not in tables.get(sid, ""):
            errors.append(f"sect{sid} {msg} missing ({sub!r})")
    # Diverts preserved (no logic change).
    for sid, tgts in ((23, (77, 192, 114)), (372, (366, 277)), (127, (159, 93))):
        k = tables.get(sid, "")
        for t in tgts:
            if f"-> sect{t}" not in k:
                errors.append(f"sect{sid} divert ->sect{t} missing")
    # Silent-boring RNT (Dec 4): boring 29 silent, interesting 4 loud + 357 trap.
    # Boring = pure range + turn-to (draft.is_boring_rnt_choice); single_cost
    # never silent (162); gated keeps gates, plain silent (180/224/239/282/372).
    # Code anchors only, no prose re-add, idempotent.
    rnt_boring = [11, 15, 23, 48, 49, 56, 118, 125, 146, 152, 180, 198,
                  205, 222, 224, 229, 239, 242, 247, 275, 282, 301, 305,
                  323, 325, 336, 372, 381, 392]
    rnt_loud = [127, 162, 312, 360]
    for sid in rnt_boring:
        k = tables.get(sid, "")
        if "roll_rnt()" not in k:
            errors.append(f"sect{sid} roll_rnt() missing")
        if "// silent RNT (boring turn-to, no stakes text)" not in k and "// silent RNT plain branches (boring turn-to, no stakes text)" not in k:
            errors.append(f"sect{sid} boring silent missing")
        if "You pick" in k:
            errors.append(f"sect{sid} unexpected You pick (boring should be silent)")
    for sid in rnt_loud:
        k = tables.get(sid, "")
        if "roll_rnt()" not in k and "roll1" not in k:
            errors.append(f"sect{sid} roll_rnt() missing")
        if "You pick" not in k:
            errors.append(f"sect{sid} You pick loud missing")
    if "combat_rnt_trap" not in tables.get(357, ""):
        errors.append("sect357 combat_rnt_trap missing")
    # No new CHECKPOINT, no TODO(hand-rnt) introduced.
    for sid in (23, 127, 372):
        k = tables.get(sid, "")
        if "# CHECKPOINT" in k or "#CHECKPOINT" in k:
            errors.append(f"sect{sid} unexpected CHECKPOINT")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"enrich_p11: patched={sorted(set(patched))} skipped={sorted(set(skipped))}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"enrich_p11: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
