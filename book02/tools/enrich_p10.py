#!/usr/bin/env python3
"""P10 death warnings for Book 2 draft (idempotent, stdlib only).

Minimal approved: label suffix (Danger!) + entry notices, zero new diverts.
- 117/233 free ->292 (direct death leaf): danger suffix on choice label
- 346 broke ->205 (->213 funnel): danger suffix on choice label
- 52 ->234 + 134 ->304 forced spear deaths: entry notice when !MagicSpear
- 39 no-ticket ->156 (->213 funnel): entry notice when !Ticket

No book sentences embedded. Match patterns use code context only
(divert targets + Ink code lines scoped per-knot). Warning texts below
are new generic P10 notices, not book copy.

Workflow:
    python tools/enrich_p9.py
    python tools/enrich_p10.py
    <inklecate> build/full/book02_full.ink

Idempotent: skips knots with // P10-DONE:. Fails loudly (exit 1)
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


MARKER = "// P10-DONE:"
DANGER = "(Danger!)"

# New generic warnings (not book prose).
WARN_SPEAR = "**Danger! Without a Magic Spear this road leads to death.**"
WARN_TICKET = "**Danger! Without a Ticket this road leads toward death.**"

# + {cond}[Label] **Label** -> sect292/205 (P8 bold format)
CHOICE_RE = danger_choice_re("(292|205)")  # shared pattern (P8 bold format)




def main():
    data = load_chunks(FULL, CHUNKS)
    errors = []
    danger_patched = 0
    notices_added = 0

    # Phase A: danger suffix on 117/233 ->292 and 346 ->205.
    for sid in (117, 233, 346):
        fn, s, e = get_knot_span(data, CHUNKS, sid)
        if fn is None:
            errors.append(f"sect{sid} missing")
            continue
        knot = data[fn][s:e]
        if MARKER in knot and DANGER in knot:
            print(f"sect{sid} P10 danger present, skip")
            continue
        m = CHOICE_RE.search(knot)
        if not m:
            # Already patched but marker missing? Check danger present.
            if DANGER in knot:
                print(f"sect{sid} danger present (no marker), skip")
                continue
            errors.append(f"sect{sid} missing choice ->292/205")
            continue
        prefix, lab1, lab2, tgt = m.group(1), m.group(2), m.group(3), m.group(4)
        # lab1 and lab2 should match (P8 bold); use lab1.
        new_label = add_danger(lab1)
        if len(new_label) > 85:
            errors.append(f"sect{sid} danger label exceeds 85")
            continue
        marker_line = f"// P10-DONE: danger suffix (->sect{tgt} death)\n"
        old_line = m.group(0)
        new_line = danger_choice_line(prefix, new_label, tgt)
        # Insert marker above choice (idempotent via MARKER check).
        if MARKER in knot:
            # Marker exists but danger missing (partial): just fix label.
            knot = knot.replace(old_line, new_line, 1)
        else:
            knot = knot.replace(old_line, marker_line + new_line, 1)
        data[fn] = data[fn][:s] + knot + data[fn][e:]
        danger_patched += 1

    # Phase B: entry notices (text-only, 0 divert change).
    # 52: forced spear gate have->338 else->234. Insert before ->234 in else.
    fn, s, e = get_knot_span(data, CHUNKS, 52)
    if fn is None:
        errors.append("sect52 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect52 P10 present, skip")
        else:
            anchor = "- else:\n    -> sect234"
            if anchor not in knot:
                errors.append("sect52 missing else->234 anchor")
            else:
                insert = (
                    "- else:\n"
                    "    // P10-DONE: spear death warning (text-only, 0 divert)\n"
                    "    { not (special ? MagicSpear):\n"
                    f"        {WARN_SPEAR}\n"
                    "    }\n"
                    "    -> sect234"
                )
                knot = knot.replace(anchor, insert, 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                notices_added += 1

    # 134: forced spear gate have->38 else->304.
    fn, s, e = get_knot_span(data, CHUNKS, 134)
    if fn is None:
        errors.append("sect134 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect134 P10 present, skip")
        else:
            anchor = "- else:\n    -> sect304"
            if anchor not in knot:
                errors.append("sect134 missing else->304 anchor")
            else:
                insert = (
                    "- else:\n"
                    "    // P10-DONE: spear death warning (text-only, 0 divert)\n"
                    "    { not (special ? MagicSpear):\n"
                    f"        {WARN_SPEAR}\n"
                    "    }\n"
                    "    -> sect304"
                )
                knot = knot.replace(anchor, insert, 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                notices_added += 1

    # 39: Ticket gate (choice, not forced). Entry notice before choices.
    fn, s, e = get_knot_span(data, CHUNKS, 39)
    if fn is None:
        errors.append("sect39 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect39 P10 present, skip")
        else:
            anchor = "\n+ {special ? Ticket}"
            if anchor not in knot:
                errors.append("sect39 missing Ticket-choice anchor")
            else:
                insert = (
                    "\n// P10-DONE: ticket funnel warning (text-only, 0 divert)\n"
                    "{ not (special ? Ticket):\n"
                    f"    {WARN_TICKET}\n"
                    "}\n"
                    "+ {special ? Ticket}"
                )
                knot = knot.replace(anchor, insert, 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                notices_added += 1

    if errors:
        for er in errors:
            print(f"ERROR: {er}", file=sys.stderr)
        return 1
    save_chunks(FULL, data)
    print(f"P10 done: danger_patched={danger_patched} notices_added={notices_added}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
