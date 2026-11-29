#!/usr/bin/env python3
"""P6 content-fix enrichment for Book 4 draft (idempotent, stdlib only).

2 explicit knots: Sword binary gate (296) + torch decrement fix (22).
Section numbers, stat numbers and Ink code templates only. Match patterns
avoid prose (Ink code context + divert targets + P2/P5 markers). Emitted
Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later in the
pipeline).

Idempotent: knots already containing `// P6:` skip explicit ops.
Fails loudly (exit 1) if any expected pattern is missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK04 = HERE.parent
FULL = BOOK04 / "build" / "full"

MARKER = "// P6:"

# New generic warning (not book prose; mechanics wording only, P5 parity).
WARN_SWORD = "**Warning: without the Sommerswerd this fight is far deadlier.**"

# Each op: ("str"|"regex", old, new) exact-once (P2-style: gates +
# divert targets + markers only, labels via captures). New carries `// P6:`.
PATCHES = {
    296: [("regex",
           r"\+ \[([^\n]*?-> sect122\n)\+ \[([^\n]*?-> sect274\n)",
           "// P6: entry notice (!Sword, 0 divert)\n"
           "{ has_sommerswerd() == 0:\n"
           "    " + WARN_SWORD + "\n"
           "}\n"
           "// P6: Sommerswerd ->122 else ->274 (mandatory exclusive)\n"
           "+ {has_sommerswerd() == 1} [\\1"
           "+ {has_sommerswerd() == 0} [\\2")],
    22: [("str",
          "~ temp dropped22 = remove_one_backpack_item_or_meal()\n"
          "// P5: mirror sync (Torch count + DVal Sword clear on loss)\n"
          "{ pack ? Torch == 0:\n"
          "    ~ b4_torch_count = 0\n"
          "}\n"
          "{ weapons ? Sword == 0:\n"
          "    ~ b4_has_dval_sword = 0\n"
          "}",
          "// P6: before-capture (Torch pooled?)\n"
          "~ temp had_torch22 = 0\n"
          "{ pack ? Torch:\n"
          "    ~ had_torch22 = 1\n"
          "}\n"
          "~ temp dropped22 = remove_one_backpack_item_or_meal()\n"
          "// P6: decrement 1 spare if Torch pooled, re-mirror if left\n"
          "{ had_torch22 == 1 and b4_torch_count > 0 and not (pack ? Torch):\n"
          "    ~ b4_torch_count = b4_torch_count - 1\n"
          "    { b4_torch_count < 0:\n"
          "        ~ b4_torch_count = 0\n"
          "    }\n"
          "    { b4_torch_count > 0:\n"
          "        ~ pack += Torch\n"
          "    }\n"
          "}\n"
          "{ weapons ? Sword == 0:\n"
          "    ~ b4_has_dval_sword = 0\n"
          "}")],
}


def main():
    errors = []
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P6 marker (bug)",
                              draft_hint="run draft.py --book 04 first")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: quirk verifications (re-read after pass).
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    k = tables.get(296, "")
    if "has_sommerswerd() == 1" not in k or "has_sommerswerd() == 0" not in k:
        errors.append("sect296 Sword binary gate missing")
    if WARN_SWORD not in k:
        errors.append("sect296 entry notice missing")
    if "-> sect122" not in k or "-> sect274" not in k:
        errors.append("sect296 divert targets 122/274 missing")
    k = tables.get(22, "")
    if "~ temp had_torch22 = 0" not in k:
        errors.append("sect22 before-capture had_torch22 missing")
    if "~ b4_torch_count = b4_torch_count - 1" not in k:
        errors.append("sect22 torch decrement missing")
    if "~ pack += Torch" not in k:
        errors.append("sect22 torch re-mirror missing")
    if "~ b4_has_dval_sword = 0" not in k:
        errors.append("sect22 DVal sync missing")
    if "{ pack ? Torch == 0:" in k:
        errors.append("sect22 old P5 zero-block remains (want decrement)")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p6: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p6: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
