#!/usr/bin/env python3
"""P8 sections fix for Book 3 (idempotent, stdlib only).

Bold-cond fix (pipeline step, must re-run after draft+p2..p7):
- Prepend {""} to ALL ** lines at line start in sections_*.ink (inklecate v1.1.1
  parses bare ** as Ink * choice: indented inside {...} => ERROR,
  column-0 => silent phantom flg-18 choice).
  Harmless inside "+" choice bodies (still compiles, output identical).
  Idempotent: skips lines already containing {""}**.
  Safe: sections use "+" for all choices (0 "*" choices), so every
  ** at line start is bold text, never a nested choice.
- Adds // P8: marker to patched knots (wipe-guard + audit).
- Verifies TODO 0 (P8 is toolkit+fixup only, no new mechanics).

No book sentences embedded. Match patterns are code-only
(indent + ** prefix, no prose).

Workflow:
    python tools/draft_book03.py --force
    python tools/p2_toolkit_patch.py
    python tools/enrich_p2.py
    ... (p3..p7) ...
    python tools/p8_toolkit_patch.py
    python tools/enrich_p8.py
    <inklecate> build/full/book03_full.ink

Idempotent: 2nd run reports 0 new fixes.
Fails loudly (exit 1) on missing files or TODO != 0.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import read_text, write_text

HERE = Path(__file__).resolve().parent
BOOK03 = HERE.parent
FULL = BOOK03 / "build" / "full"

CHUNKS = [
    "sections_001_120.ink",
    "sections_121_240.ink",
    "sections_241_350.ink",
]

KNOT_RE = re.compile(r"^=== sect(\d+) ===\s*$")
MARKER = "// P8:"
MARKER_LINE = "// P8: bold-cond fix ({''} prefix, inklecate v1.1.1 nested-choice parse)\n"
TODO_RE = re.compile(r"//\s*TODO\(([^)]+)\)")
INDENT_BOLD_RE = re.compile(r"^([ \t]*)\*\*")


def main():
    for fn in CHUNKS:
        if not (FULL / fn).exists():
            print(f"ERROR: missing {FULL / fn}", file=sys.stderr)
            return 1

    new_fixed = 0
    new_marked = []

    for fn in CHUNKS:
        p = FULL / fn
        lines = read_text(p).splitlines(keepends=True)

        # Pass 1: fixup indented ** (track which knots changed).
        cur_sid = None
        fixed_sids = set()
        for i, ln in enumerate(lines):
            m = KNOT_RE.match(ln.strip())
            if m:
                cur_sid = int(m.group(1))
                continue
            if INDENT_BOLD_RE.match(ln) and '{""}**' not in ln:
                indent = INDENT_BOLD_RE.match(ln).group(1)
                lines[i] = indent + '{""}' + ln[len(indent):]
                new_fixed += 1
                if cur_sid is not None:
                    fixed_sids.add(cur_sid)

        # Pass 2: ensure marker in each fixed knot (tolerant: after CHECKPOINT
        # pre-migration or header/healing post @autocheckpoint).
        # Re-scan for knot boundaries.
        knot_starts = {}  # sid -> line index of header
        for i, ln in enumerate(lines):
            m = KNOT_RE.match(ln.strip())
            if m:
                knot_starts[int(m.group(1))] = i
        # For each fixed sid, check if marker present in knot; if not, insert.
        # Process sids in reverse order (higher line numbers first) to keep indices valid.
        ordered = sorted(knot_starts.items(), key=lambda kv: kv[1], reverse=True)
        # Build sid -> end index (next start or EOF).
        starts_sorted = sorted(knot_starts.items(), key=lambda kv: kv[1])
        sid_end = {}
        for idx, (sid, s) in enumerate(starts_sorted):
            e = starts_sorted[idx + 1][1] if idx + 1 < len(starts_sorted) else len(lines)
            sid_end[sid] = e
        for sid in fixed_sids:
            if sid not in knot_starts:
                continue
            s = knot_starts[sid]
            e = sid_end[sid]
            knot_txt = "".join(lines[s:e])
            if MARKER in knot_txt:
                continue
            # Tolerant marker insert: after CHECKPOINT (pre-migration) or after
            # header/healing (post @autocheckpoint). Idempotent via MARKER check above.
            inserted = False
            for j in range(s, e):
                if lines[j].strip() == "# CHECKPOINT":
                    lines.insert(j + 1, MARKER_LINE)
                    inserted = True
                    break
            if not inserted:
                # Post-migration: after entry healing(0) if at header+1, else
                # after header. Entry-only: never mid-knot healing (combat
                # knots break P11 multi-line anchors, e.g. sect158).
                if s + 1 < e and lines[s + 1].strip() == "~ end_section_healing(0)":
                    lines.insert(s + 2, MARKER_LINE)
                else:
                    lines.insert(s + 1, MARKER_LINE)
            new_marked.append(sid)
            # Indices after insertion shift; but we process in reverse order,
            # and fixed_sids loop is not ordered... Rebuild indices each time
            # is safest. Since few knots, just rebuild.
            knot_starts = {}
            for i2, ln2 in enumerate(lines):
                m2 = KNOT_RE.match(ln2.strip())
                if m2:
                    knot_starts[int(m2.group(1))] = i2
            starts_sorted = sorted(knot_starts.items(), key=lambda kv: kv[1])
            sid_end = {}
            for idx2, (sid2, s2) in enumerate(starts_sorted):
                e2 = starts_sorted[idx2 + 1][1] if idx2 + 1 < len(starts_sorted) else len(lines)
                sid_end[sid2] = e2

        write_text(p, "".join(lines))

    # Report totals.
    total_cond = 0
    total_marked = 0
    total_todo = 0
    for fn in CHUNKS:
        txt = read_text(FULL / fn)
        total_cond += txt.count('{""}**')
        total_marked += txt.count(MARKER)
        total_todo += len(TODO_RE.findall(txt))

    print(f"P8 done: new_fixed={new_fixed} new_marked={sorted(new_marked)} "
          f"cond_total={total_cond} markers={total_marked} TODO={total_todo}")
    if total_todo != 0:
        print(f"ERROR: TODO {total_todo} != 0 (P8 expects 0)", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
