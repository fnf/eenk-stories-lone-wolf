#!/usr/bin/env python3
"""P11 death warnings for Book 2 draft (idempotent, stdlib only).

7/270 spike review (sect200 assassin-guess):
- sect200 ->7 (Dorier) + ->270 (Ganon): CS28/END30 R1+2 immune, near-0% at
  mid-nosword (Monte Carlo ALLOW). Add danger suffix to both choices,
  zero new diverts (P10 danger pattern).

No book sentences embedded. Match patterns use code context only
(divert targets + Ink code lines scoped per-knot). Warning suffix is
generic P10 DANGER, not book copy.

Workflow:
    python tools/enrich_p10.py
    python tools/enrich_p11.py
    <inklecate> build/full/book02_full.ink

Idempotent: skips knots with // P11-DONE:. Fails loudly (exit 1)
if expected pattern missing.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import load_chunks, save_chunks, get_knot_span, DEFAULT_CHUNKS as CHUNKS
from lw_ops import add_danger, danger_choice_line, danger_choice_re

HERE = Path(__file__).resolve().parent
BOOK02 = HERE.parent
FULL = BOOK02 / "build" / "full"


MARKER = "// P11-DONE:"
DANGER = "(Danger!)"

# + {cond}[Label] **Label** -> sect7/270 (P8 bold format, exact target)
CHOICE7_RE = danger_choice_re(7)  # shared pattern
CHOICE270_RE = danger_choice_re(270)  # shared pattern




def main():
    data = load_chunks(FULL, CHUNKS)
    errors = []
    patched = 0

    fn, s, e = get_knot_span(data, CHUNKS, 200)
    if fn is None:
        print("ERROR: sect200 missing", file=sys.stderr)
        return 1
    knot = data[fn][s:e]
    if MARKER in knot and knot.count(DANGER) >= 2:
        print("sect200 P11 danger present, skip")
        return 0

    # Patch ->7
    m7 = CHOICE7_RE.search(knot)
    if not m7:
        if DANGER in knot and "-> sect7" in knot:
            print("sect200 ->7 danger present (no marker), continue to 270")
        else:
            errors.append("sect200 missing choice ->sect7")
    else:
        prefix, lab1, lab2, = m7.group(1), m7.group(2), m7.group(3)
        new_label = add_danger(lab1)
        if len(new_label) > 85:
            errors.append("sect200 ->7 danger label exceeds 85")
        else:
            old_line = m7.group(0)
            new_line = danger_choice_line(prefix, new_label, 7)
            knot = knot.replace(old_line, new_line, 1)
            patched += 1

    # Patch ->270 (re-search after 7 patch)
    m270 = CHOICE270_RE.search(knot)
    if not m270:
        if DANGER in knot and "-> sect270" in knot:
            print("sect200 ->270 danger present (no marker), skip")
        else:
            errors.append("sect200 missing choice ->sect270")
    else:
        prefix, lab1 = m270.group(1), m270.group(2)
        new_label = add_danger(lab1)
        if len(new_label) > 85:
            errors.append("sect200 ->270 danger label exceeds 85")
        else:
            old_line = m270.group(0)
            new_line = danger_choice_line(prefix, new_label, 270)
            knot = knot.replace(old_line, new_line, 1)
            patched += 1

    if errors:
        for er in errors:
            print(f"ERROR: {er}", file=sys.stderr)
        return 1

    if MARKER not in knot:
        # Insert marker above first patched choice (idempotent via MARKER check)
        # Find first danger line and prepend marker
        lines = knot.splitlines(keepends=True)
        out = []
        inserted = False
        for ln in lines:
            if not inserted and DANGER in ln and "-> sect" in ln:
                out.append(f"{MARKER} danger suffix (->sect7/270 spike, 0 divert)\n")
                inserted = True
            out.append(ln)
        if not inserted:
            # Tolerant marker insert: after CHECKPOINT (pre-migration) or after
            # header/healing (post @autocheckpoint). Idempotent via MARKER check.
            _ml = f"{MARKER} danger suffix (->sect7/270 spike, 0 divert)\n"
            if MARKER not in knot:
                if "# CHECKPOINT\n" in knot:
                    knot = knot.replace("# CHECKPOINT\n", "# CHECKPOINT\n" + _ml, 1)
                elif "~ end_section_healing(0)\n" in knot:
                    knot = knot.replace("~ end_section_healing(0)\n", "~ end_section_healing(0)\n" + _ml, 1)
                else:
                    knot = knot.replace("=== sect200 ===\n", "=== sect200 ===\n" + _ml, 1)
        else:
            knot = "".join(out)

    data[fn] = data[fn][:s] + knot + data[fn][e:]
    save_chunks(FULL, data)
    print(f"P11 done: patched={patched} (sect200 ->7/270)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
