#!/usr/bin/env python3
"""P14 review6 enrichment for Book 8 draft (idempotent, stdlib only).

Closes P14 3-way audit findings (H0 across audits; M+L fixes only):
Mechanics (Audit A):
- M1 sect13 timed total: cap first win_branch 99->6 (abort at 7, no extra
  END beyond 6; timeout via win_rounds+remaining; rules win_branch timeout).
- L2 sect269 Map comment: Dessi Map + Pass kept, TharroMap deletable.
Content (Audit B):
- M1 sect258 hand-weapon gate widen (Mace+Spear count; Bow excluded).
- L3/A-L1 sect316 swap only when cannot-afford (gold<30; rich pay-or-leave).
Docs (Audit C, separate): TOOLCHAIN B8 P13-stale, README gated51, tools-README
generic count, fuzz shorthand, loop11 pointer, converter timestamp.

Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink context + diverts + markers).

Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P14:` skip explicit ops. Fails loudly
(exit 1) if missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). CHUNKS book-driven from book.json.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK08 = HERE.parent
FULL = BOOK08 / "build" / "full"
CHUNKS = book_paths(BOOK08).chunks

MARKER = "// P14:"

PATCHES = {
    # A-M1 13 cap first 6 (total<=6 abort at 7; timeout via remaining)
    13: [("str",
          '-> combat_win_branch("Vordak 1", 22, 28, 1, 99) ->',
          '// P14: cap first 6 (total<=6 abort at 7; timeout via win_rounds+remaining; A-M1)\n-> combat_win_branch("Vordak 1", 22, 28, 1, 6) ->')],
    # B-M1 258 widen hand-weapon gate (Mace+Spear; Bow excluded)
    258: [("str",
           "+ {LIST_COUNT(weapons) > 0 or has_sommerswerd() == 1} [Attack the Helghast with another hand weapon (Danger!).] **Attack the Helghast with another hand weapon (Danger!).** -> sect75",
           "// P14: widen hand-weapon gate (Mace+Spear count; Bow excluded; B-M1)\n+ {LIST_COUNT(weapons) > 0 or has_sommerswerd() == 1 or b8_has_jewelled_mace == 1 or special ? MagicSpear} [Attack the Helghast with another hand weapon (Danger!).] **Attack the Helghast with another hand weapon (Danger!).** -> sect75")],
    # A-L2 269 Map comment clarification (Dessi kept, Tharro deletable)
    269: [("str",
           "// P13: Pass kept intentional, Map deletable (P11 comment fix; A-M6)",
           "// P13: Pass kept intentional, Map deletable (P11 comment fix; A-M6)\n// P14: Dessi Map + Pass kept (135/143/14 + nav; TharroMap deletable; A-L2)"),
          ("str",
           "// P13: branch on helper return (meals now removable); Pass kept, Map deletable (A-M2/M3)",
           "// P13: branch on helper return (meals now removable); Pass kept, Map deletable (A-M2/M3)\n// P14: Dessi Map kept (Special init), TharroMap in loss chain (A-L2)")],
    # A-L1/B-L3 316 swap only when cannot-afford (rich pay-or-leave)
    316: [("str",
           "+ {b8_has_grey_ring == 0} [Purchase the Ring but cannot afford 120 Lune.] **Purchase the Ring but cannot afford 120 Lune.** -> sect242",
           "// P14: swap only when cannot-afford (rich pay-or-leave; A-L1/B-L3)\n+ {b8_has_grey_ring == 0 and gold < 30} [Purchase the Ring but cannot afford 120 Lune.] **Purchase the Ring but cannot afford 120 Lune.** -> sect242")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P14 marker (bug)",
                              draft_hint="run draft.py --book 08 first")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    checks = {
        13: 'combat_win_branch("Vordak 1", 22, 28, 1, 6)',
        258: "b8_has_jewelled_mace == 1 or special ? MagicSpear",
        269: "Dessi Map + Pass kept",
        316: "b8_has_grey_ring == 0 and gold < 30",
    }
    for sid, frag in checks.items():
        if sid in tables and frag not in tables[sid]:
            errors.append(f"sect{sid} P14 verify missing '{frag}'")
    # Danger preserved (9 legs) + notices (211/258/283).
    for sid, tgt in ((31, 237), (132, 263), (142, 21), (211, 75), (216, 21), (258, 75), (283, 165), (337, 200), (344, 21)):
        if sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
            errors.append(f"sect{sid} danger suffix ->sect{tgt} missing (P14 must preserve)")
    for sid, frag in ((211, "hand weapons cannot harm"), (283, "calling to the dwarf is fatal"), (258, "hand weapons cannot harm the Helghast")):
        if sid in tables and frag not in tables[sid]:
            errors.append(f"sect{sid} notice missing '{frag}'")
    # No-divert-change audit for touched sids (new stitches internal only).
    expect_divs = {13: [79, 158], 258: [27, 75], 269: [135],
                   316: [139, 242, 204]}
    for sid, divs in expect_divs.items():
        k = tables.get(sid, "")
        for d in divs:
            if f"-> sect{d}" not in k:
                errors.append(f"sect{sid} divert {d} missing (no-divert rule)")
    for sid in sorted(set(patched) | set(PATCHES)):
        txt = tables.get(sid, "")
        if not txt:
            continue
        labs = []
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+ ") and "[" in s and "->" in s:
                mm = re.search(r"\[([^\]]*)\]", s)
                if mm:
                    if mm.group(1) != "Continue.":
                        labs.append(mm.group(1))
                    if len(mm.group(1)) > 85:
                        errors.append(f"sect{sid} label exceeds 85: {mm.group(1)[:60]}...")
                    if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", mm.group(1)):
                        errors.append(f"sect{sid} label has digits: {mm.group(1)[:60]}")
        if len(labs) != len(set(labs)):
            errors.append(f"sect{sid} duplicate nav labels: {labs}")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p14: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p14: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(main())
