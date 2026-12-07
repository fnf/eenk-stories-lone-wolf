#!/usr/bin/env python3
"""P22 R7 review fixes for Book 10 (idempotent).

- 200 Stornlands honesty both-open (was in-book flag gate b10_stornlands==1
  ->104; source labels identical to 306 + cross-book previous-adventure
  memory, Danarg 80/219/328/142 parity; bypass 50->89->200 forced 263).
- 65/222 flag sets removed (were 1/0 for 200 gate; VAR kept for save compat).
- 306 comment fix (flag set downstream removed).
- 140 Hunt+Principalin label rank-inclusive (was discipline-only 39c;
  reuse P10 sect4 template 80c, rank parity 4/18/19/263/266).
- 206 Path+Tutelary label rank-inclusive (was discipline-only 40c;
  reuse P10 sect4 template 78c).

Section numbers, stat numbers and Ink code templates only. No prose.
Idempotent: knots containing `// P22:` skip explicit ops. Fail-loud exit 1.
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

MARKER = "// P22:"

PATCHES = {
    # 200: honesty both-open (remove flag gate).
    200: [("str",
           "// P2: Stornlands-flag gate 104 (flag from 65/222; 263 open, declinable)\n",
           "// P2: Stornlands-flag gate 104 (flag from 65/222; 263 open, declinable)\n"
           "// P22: honesty both-open (cross-book previous-adventure, Danarg parity; flag removed)\n"),
          ("regex",
           r"\+ \{b10_stornlands == 1\} (\[[^\n]*?-> sect104\n)",
           r"+ \1")],
    # 65: flag set removed.
    65: [("str",
          "// P2: Stornlands route flag set (306 honesty branch yes)\n"
          "~ b10_stornlands = 1\n"
          "-> sect89",
          "// P2: Stornlands route flag set (306 honesty branch yes)\n"
          "// P22: flag removed (cross-book honesty, no in-book memory; VAR kept for save compat)\n"
          "-> sect89")],
    # 222: flag clear removed.
    222: [("str",
           "// P2: Stornlands route flag cleared (306 honesty branch no)\n"
           "~ b10_stornlands = 0\n"
           "-> sect89",
           "// P2: Stornlands route flag cleared (306 honesty branch no)\n"
           "// P22: flag removed (cross-book honesty, no in-book memory; VAR kept for save compat)\n"
           "-> sect89")],
    # 306: comment fix (flag downstream removed).
    306: [("str",
           "// P2: Stornlands memory honesty (65/222 both open; flag set downstream)\n",
           "// P2: Stornlands memory honesty (65/222 both open; flag set downstream)\n"
           "// P22: honesty kept (cross-book, no flag; 65/222 sets removed, Danarg parity)\n")],
    # 140: Hunt+Principalin rank label (reuse P10 sect4 template).
    140: [("regex",
           r"\+ \{b10_has_disc\(Huntmastery\) and b10_is_principalin\(\) == 1\} \[[^\]]*\] \*\*[^\*]*\*\* -> sect12",
           "// P22: Hunt+Principalin rank label (was discipline-only)\n"
           "+ {b10_has_disc(Huntmastery) and b10_is_principalin() == 1} [The Magnakai Discipline of Huntmastery and have reached the rank of Principalin.] **The Magnakai Discipline of Huntmastery and have reached the rank of Principalin.** -> sect12")],
    # 206: Path+Tutelary rank label (reuse P10 sect4 template).
    206: [("regex",
           r"\+ \{b10_has_disc\(Pathsmanship\) and b10_is_tutelary\(\) == 1\} \[[^\]]*\] \*\*[^\*]*\*\* -> sect225",
           "// P22: Path+Tutelary rank label (was discipline-only)\n"
           "+ {b10_has_disc(Pathsmanship) and b10_is_tutelary() == 1} [The Magnakai Discipline of Pathsmanship and have reached the rank of Tutelary.] **The Magnakai Discipline of Pathsmanship and have reached the rank of Tutelary.** -> sect225")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=0,
                              no_marker_msg="sect{sid}: patched but no P22 marker (bug)",
                              draft_hint="run draft.py --book 10 first")
    if res is None:
        return 1
    patched, skipped = res
    # Re-read for verifies.
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # 200 honesty.
    k200 = tables.get(200, "")
    if "// P22: honesty both-open" not in k200:
        errors.append("sect200 P22 honesty marker missing")
    if "b10_stornlands" in k200:
        errors.append("sect200 Stornlands flag remains (want removed)")
    if "-> sect104" not in k200 or "-> sect263" not in k200:
        errors.append("sect200 diverts 104/263 missing (P22 must preserve)")
    # 65/222 flag removed.
    for sid in (65, 222):
        k = tables.get(sid, "")
        if "// P22: flag removed" not in k:
            errors.append(f"sect{sid} P22 flag-removed marker missing")
        if "b10_stornlands" in k:
            errors.append(f"sect{sid} Stornlands flag remains (want removed)")
        if "-> sect89" not in k:
            errors.append(f"sect{sid} divert 89 missing (P22 must preserve)")
    # 306 comment.
    k306 = tables.get(306, "")
    if "// P22: honesty kept" not in k306:
        errors.append("sect306 P22 honesty marker missing")
    if "-> sect65" not in k306 or "-> sect222" not in k306:
        errors.append("sect306 diverts 65/222 missing (P22 must preserve)")
    # 140 rank label.
    k140 = tables.get(140, "")
    if "// P22: Hunt+Principalin rank label" not in k140:
        errors.append("sect140 P22 rank-label marker missing")
    if "{b10_has_disc(Huntmastery) and b10_is_principalin() == 1}" not in k140:
        errors.append("sect140 Hunt+Principalin gate missing (P22 must preserve)")
    if "have reached the rank of Principalin" not in k140:
        errors.append("sect140 Principalin rank word missing")
    if "-> sect12" not in k140:
        errors.append("sect140 divert 12 missing (P22 must preserve)")
    # 206 rank label.
    k206 = tables.get(206, "")
    if "// P22: Path+Tutelary rank label" not in k206:
        errors.append("sect206 P22 rank-label marker missing")
    if "{b10_has_disc(Pathsmanship) and b10_is_tutelary() == 1}" not in k206:
        errors.append("sect206 Path+Tutelary gate missing (P22 must preserve)")
    if "have reached the rank of Tutelary" not in k206:
        errors.append("sect206 Tutelary rank word missing")
    if "-> sect225" not in k206:
        errors.append("sect206 divert 225 missing (P22 must preserve)")
    # Label audits (<=85, distinct, no digits for these 2).
    for sid in (140, 206):
        k = tables.get(sid, "")
        labs = re.findall(r"\[([^\]]*)\]", k)
        for lab in labs:
            if len(lab) > 85:
                errors.append(f"sect{sid} label exceeds 85: {lab[:60]}...")
            if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", lab):
                errors.append(f"sect{sid} label has digits: {lab[:60]}")
        # nav labels distinct (choice lines only)
        navs = re.findall(r"\+.*?\[([^\]]*)\]", k)
        if len(navs) != len(set(navs)):
            errors.append(f"sect{sid} duplicate nav labels: {navs}")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p22: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p22: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
