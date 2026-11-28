#!/usr/bin/env python3
"""P3 gate enrichment for Book 1 draft (idempotent, stdlib only).

Applies hand-verified navigation/mechanics gates on top of the auto-draft:
item/key conditional choices, gold pay-gate deduct, END-threshold and
lose-check verification. Mandatory discipline auto-diverts (52/128/162/
242/272/303) verified correct as drafted - log only, no code change.
This script contains only section numbers, stat numbers and Ink code
templates. No book sentences are embedded. Match patterns avoid prose
(regex captures preserve generated labels without embedding them).

Workflow (draft is regenerable, enrich passes are deterministic):
    python tools/draft_book01.py
    python tools/enrich_p2.py
    python tools/enrich_p3.py
    <inklecate> build/full/book01_full.ink

Idempotent: knots already containing a `// P3:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import assert_single_inbound_scan, explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK01 = HERE.parent
FULL = BOOK01 / "build" / "full"


MARKER = "// P3:"
# P7: single-inbound guard for deduct-at-entry (262 from 12).



# Each op: ("str", old, new) exact-once, or ("regex", pattern, repl) once.
# New text carries a `// P3:` marker comment (mechanics note, no prose).
# Regex ops capture generated labels via group instead of embedding prose.
PATCHES = {
    9: [("regex",
           r"// TODO\(nav-mech\)\n\+ ([^\n]*?-> sect236)",
           r"// P3: item gate pack ? VordakGem 236/292 verified"
           r"\n+ {pack ? VordakGem} \1")],
    12: [("str",
           "// TODO(mech-gold)\n// TODO(nav-mech)",
           "// P3: gold>=10 gate + deduct at 262 same-txn verified")],
    23: [("regex",
           r"// TODO\(nav-mech\)\n\+ ([^\n]*?-> sect326)",
           r"// P3: item gate pack ? GoldenKey 326/151/337 verified"
           r"\n+ {pack ? GoldenKey} \1")],
    78: [("str",
           "// TODO(nav-mech)",
           "// P3: plain 3-choice 132/12/220 verified (offer needs no gate; enforced at 12)")],
    173: [("regex",
            r"// TODO\(nav-mech\)\n\+ ([^\n]*?-> sect158)",
            r"// P3: item gate pack ? SilverKey 158/259 verified"
            r"\n+ {pack ? SilverKey} \1")],
    203: [("str",
            "// TODO(nav-mech)",
            "// P3: -10 then lw_end>=10 ->80 else 344 with death-first verified")],
    227: [("str",
            "// TODO(nav-mech)",
            "// P3: start_end/lost split 271/348 verified")],
    247: [("str",
            "// TODO(nav-mech)",
            "// P3: plain 2-choice 159/220 verified (pack gate optional P4 polish)")],
    262: [("str",
            "// TODO(mech-gold)",
            "// P3: deduct pay-10 from 12 (single-inbound, same-txn)\n"
            "~ add_gold(-10)")],
    276: [("str",
            "// TODO(nav-mech)",
            "// P3: -1 then 213 verified")],
    343: [("str",
            "// TODO(nav-mech)",
            "// P3: -2 then 213 verified")],
}


def main():
    errors = []
    patched, skipped = [], []
    # P7: fail-loud if deduct-at-entry target gains extra inbound.
    assert_single_inbound_scan(FULL, CHUNKS, 262, 12, errors)
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P3 marker (bug)",
                              draft_hint="run draft_book01.py first")
    if res is None:
        return 1
    patched, skipped = res
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p3: patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p3: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
