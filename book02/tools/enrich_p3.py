#!/usr/bin/env python3
"""P3 gate enrichment for Book 2 draft (idempotent, stdlib only).

Applies hand-verified navigation/mechanics gates on top of the auto-draft:
Ticket/Pendant item gates, gold pay-gate deduct (fare 20 single-inbound,
toll 1 stitch multi-inbound), END-restore + single-divert verification.
This script contains only section numbers, stat numbers and Ink code
templates. No book sentences are embedded. Match patterns avoid prose
(regex captures preserve generated labels without embedding them).

Workflow (draft is regenerable, enrich passes are deterministic):
    python tools/draft_book02.py --force
    python tools/enrich_p2.py
    python tools/enrich_p3.py
    <inklecate> build/full/book02_full.ink

Idempotent: knots already containing a `// P3:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.

Requires toolkit.ink P3 (Ticket in SpecialGear) before inklecate.
Gold/item TODOs for 39/144/329 left to P4 (FP triage + transfers).

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK02 = HERE.parent
FULL = BOOK02 / "build" / "full"


MARKER = "// P3:"
DIVERT_RE = re.compile(r"->\s*sect(\d+)")


def assert_single_inbound(target, expect_src, errors):
    srcs = []
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _, spans = split_knots(text)
        for sid, s, e in spans:
            knot = text[s:e]
            if f"-> sect{target}" not in knot:
                continue
            # exclude self-knot (deduct stitch self-divert, e.g. pay195)
            divs = [int(m.group(1)) for m in DIVERT_RE.finditer(knot)]
            if target in divs and sid != target:
                # for 10: only count choice diverts from 136 (RNT branches out of 10 ignored)
                # sid is source knot, target is divert target; collect source
                srcs.append(sid)
    # dedup preserving? want exactly [expect_src]
    if sorted(srcs) != [expect_src]:
        errors.append(f"sect{target} single-inbound want [{expect_src}] got {sorted(srcs)}")


# Each op: ("str", old, new) exact-once, or ("regex", pattern, repl) once.
# New text carries a `// P3:` marker comment (mechanics note, no prose).
# Regex ops capture generated labels via group instead of embedding prose.
PATCHES = {
    10: [("str",
           "=== sect10 ===\n# CHECKPOINT\n~ end_section_healing(0)\n",
           "=== sect10 ===\n# CHECKPOINT\n~ end_section_healing(0)\n"
           "// P3: deduct fare-20 from 136 single-inbound same-txn\n"
           "~ add_gold(-20)\n")],
    27: [("str",
           "// TODO(1-link-other)",
           "// P3: restore 2 END capped ->312 verified\n"
           "~ lw_end = lw_end + 2\n"
           "{ lw_end > lw_end_max:\n"
           "    ~ lw_end = lw_end_max\n"
           "}")],
    39: [("regex",
           r"// TODO\(nav-mech\)\n\+ ([^\n]*?-> sect346)",
           r"// P3: item gate special ? Ticket 346/156 verified"
           r"\n+ {special ? Ticket} \1")],
    70: [("regex",
           r"// TODO\(nav-mech\)\n\+ ([^\n]*?-> sect219)",
           r"// P3: item gate special ? Pendant 219/44 verified"
           r"\n+ {special ? Pendant} \1")],
    136: [("regex",
            r"// TODO\(mech-gold\)\n// TODO\(nav-mech\)\n\+ ([^\n]*?-> sect10)",
            r"// P3: gold>=20 gate + deduct at 10 same-txn verified"
            r"\n+ {gold >= 20} \1")],
    144: [("str",
            "// TODO(1-link-other)",
            "// P3: single divert 349 verified (gold/item to P4)")],
    195: [("regex",
            r"// TODO\(mech-gold\)\n// TODO\(nav-mech\)\n\+ ([^\n]*?)-> sect249\n\+ ([^\n]*?-> sect50)",
            r"// P3: toll-1 gate + deduct via stitch (249 multi-inbound)"
            r"\n+ {gold >= 1} \1-> pay195"
            r"\n+ \2"
            r"\n- (pay195)"
            r"\n~ add_gold(-1)"
            r"\n-> sect249")],
    273: [("str",
            "// TODO(1-link-other)",
            "// P3: flavor single 160 verified")],
    306: [("str",
            "// TODO(1-link-other)",
            "// P3: win-single 35 verified (knockout P2)")],
    328: [("regex",
            r"// TODO\(nav-mech\)\n\+ ([^\n]*?-> sect113)",
            r"// P3: item gate special ? Pendant 113 + Tracking 204 verified"
            r"\n+ {special ? Pendant} \1")],
    329: [("str",
            "// TODO(1-link-other)",
            "// P3: single divert 197 verified (gold to P4)")],
}


def main():
    errors = []
    patched, skipped = [], []
    # Fail-loud if deduct-at-entry target gains extra inbound.
    assert_single_inbound(10, 136, errors)
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P3 marker (bug)",
                              draft_hint="run draft_book02.py first")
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
