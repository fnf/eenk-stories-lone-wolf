#!/usr/bin/env python3
"""P8 review-fix enrichment for Book 4 draft (idempotent, stdlib only).

7 knots: label fixes (21/297/165) + DVal lost print (22) + backpack
gain parity (2/84/167). Section numbers, stat numbers and Ink code
templates only. Match patterns avoid prose (Ink code context + divert
targets + P2/P5/P7 markers). Emitted Ink uses bare **bold** (guarded by
tools/fix_bold_cond.py later in the pipeline).

Idempotent: knots already containing `// P8:` skip explicit ops.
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

MARKER = "// P8:"

# Each op: ("str"|"regex", old, new) exact-once (P2-style: gates +
# divert targets + markers only, labels via captures). New carries `// P8:`.
PATCHES = {
    2: [("str",
          "{ has_backpack == 0:\n"
          "    ~ has_backpack = 1\n"
          "}\n"
          "-> take_gold(12) ->",
          "{ has_backpack == 0:\n"
          "    ~ has_backpack = 1\n"
          "    // P8: loud backpack gain (parity with sect12)\n"
          "    **Gained Backpack.**\n"
          "}\n"
          "-> take_gold(12) ->")],
    21: [("str",
          "+ [It west.]",
          "// P8: label fix (source typo 'wish to it west', match east leg)\n"
          "+ [Follow it west.]"),
         ("str",
          "**It west.**",
          "**Follow it west.**")],
    22: [("str",
          "{ weapons ? Sword == 0:\n"
          "    ~ b4_has_dval_sword = 0\n"
          "}\n"
          "// P7: loud result",
          "// P8: DVal lost print (weapon fallback may clear flag)\n"
          "{ b4_has_dval_sword == 1 and weapons ? Sword == 0:\n"
          "    ~ b4_has_dval_sword = 0\n"
          "    **Lost D'Val Sword.**\n"
          "}\n"
          "// P7: loud result")],
    84: [("str",
          "// P5: forced take (source place-in-pocket; grant backpack if missing, no swap)\n"
          "{ has_backpack == 0:\n"
          "    ~ has_backpack = 1\n"
          "}",
          "// P5: forced take (source place-in-pocket; grant backpack if missing, no swap)\n"
          "{ has_backpack == 0:\n"
          "    ~ has_backpack = 1\n"
          "    // P8: loud backpack gain (parity with sect12)\n"
          "    **Gained Backpack.**\n"
          "}")],
    165: [("str",
           "+ [Now eat a Meal from your Backpack or lose 3 ENDURANCE points.]",
           "// P8: label fix (core-action, mechanics stay in body/logic)\n"
           "+ [Decline the food.]"),
          ("str",
           "**Now eat a Meal from your Backpack or lose 3 ENDURANCE points.**",
           "**Decline the food.**")],
    167: [("str",
           "~ b4_gain_backpack()\n"
           "-> take_meals(1) ->",
           "~ b4_gain_backpack()\n"
           "// P8: loud backpack gain (parity with sect12)\n"
           "**Gained Backpack.**\n"
           "-> take_meals(1) ->")],
    297: [("str",
           "+ [To the east.]",
           "// P8: label fix (symmetric with upstream-west leg, drop comma)\n"
           "+ [Try to cross the river downstream to the east.]"),
          ("str",
           "**To the east.**",
           "**Try to cross the river downstream to the east.**")],
}


def main():
    errors = []
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P8 marker (bug)",
                              draft_hint="run draft.py --book 04 first")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: quirk verifications (re-read after passes).
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    k = tables.get(21, "")
    if "Follow it west." not in k:
        errors.append("sect21 fixed label missing")
    if "[It west.]" in k:
        errors.append("sect21 old label remains")
    k = tables.get(297, "")
    if "Try to cross the river downstream to the east." not in k:
        errors.append("sect297 fixed label missing")
    # Old east label is substring of new west? Check exact old bracket.
    if "+ [To the east.]" in k:
        errors.append("sect297 old label remains")
    k = tables.get(165, "")
    if "[Decline the food.]" not in k:
        errors.append("sect165 fixed label missing")
    if "Now eat a Meal from your Backpack" in k:
        errors.append("sect165 old label remains")
    if "require_meal(0)" not in k:
        errors.append("sect165 meal logic lost")
    k = tables.get(22, "")
    if "Lost D'Val Sword" not in k:
        errors.append("sect22 DVal lost print missing")
    k = tables.get(2, "")
    if "Gained Backpack" not in k:
        errors.append("sect2 backpack print missing")
    k = tables.get(84, "")
    if "Gained Backpack" not in k:
        errors.append("sect84 backpack print missing")
    k = tables.get(167, "")
    if "Gained Backpack" not in k:
        errors.append("sect167 backpack print missing")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p8: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p8: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
