#!/usr/bin/env python3
"""P13 review round for Book 3 draft (idempotent, stdlib only).

Review round 5 (0 divert, TODO 0):
- Sect299 MindOverMatter negates 2 END (source conditional, was unconditional
  overcharge for MoM builds).
- Sect84 BlueTriangle Special offer (source recordable, was silent drop
  bricks later Triangle availability for that path).
- Verified no-change: 150 Firesphere gated-choice kept (44-policy, not forced),
  24 Diamond keep (book silent, no downstream gate), 331 require_meal w0 kept
  (standard -3 rule), 12 vet pack-No partial+floor, 158 no post-potions,
  99/304 no Alether (170/328 single-in), 164 Sword-double / 200 no-double,
  137 partial +1, 83 one-time -2, 108 evaded split, 32 plain no-evade, 10 once-only.

No book sentences embedded. Match patterns use code context only
(section numbers + regex + divert targets + mech funcs).

Workflow:
    python tools/draft_book03.py --force
    python tools/p2_toolkit_patch.py
    python tools/enrich_p2.py
    ... (p3..p12)
    python tools/p13_toolkit_patch.py
    python tools/enrich_p13.py
    <inklecate> build/full/book03_full.ink

Idempotent: skips knots with // P13:. Fails loudly (exit 1)
if expected pattern missing.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import load_chunks, save_chunks, get_knot_span, inbound_map, DEFAULT_CHUNKS as CHUNKS

HERE = Path(__file__).resolve().parent
BOOK03 = HERE.parent
FULL = BOOK03 / "build" / "full"


MARKER = "// P13:"
TODO_RE = re.compile(r"//\s*TODO\(([^)]+)\)")


def main():
    for fn in CHUNKS:
        if not (FULL / fn).exists():
            print(f"ERROR: missing {FULL / fn}", file=sys.stderr)
            return 1
    data = load_chunks(FULL, CHUNKS)
    errors = []
    patched = 0

    # Phase A: 299 MoM gate.
    fn, s, e = get_knot_span(data, CHUNKS, 299)
    if fn is None:
        errors.append("sect299 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect299 P13 present, skip")
        else:
            old = ("~ lw_end = lw_end - 2\n"
                   "~ check_death()\n"
                   "{lw_dead:\n"
                   "    -> game_over\n"
                   "}")
            if old not in knot:
                errors.append("sect299 missing damage anchor")
            else:
                new = ("// P13: MoM negates 2 END (source conditional, was unconditional overcharge)\n"
                       "{ not has_disc(MindOverMatter):\n"
                       "    ~ lw_end = lw_end - 2\n"
                       "    ~ check_death()\n"
                       "}\n"
                       "{lw_dead:\n"
                       "    -> game_over\n"
                       "}")
                knot = knot.replace(old, new, 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                patched += 1

    # Phase B: 84 BlueTriangle offer.
    fn, s, e = get_knot_span(data, CHUNKS, 84)
    if fn is None:
        errors.append("sect84 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect84 P13 present, skip")
        else:
            old = "crash shut behind you.\n-> sect221"
            if old not in knot:
                errors.append("sect84 missing divert anchor")
            else:
                new = ("crash shut behind you.\n"
                       "// P13: BlueTriangle offer (source recordable Special, was silent drop)\n"
                       "-> offer_special(BlueTriangle) ->\n"
                       "-> sect221")
                knot = knot.replace(old, new, 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                patched += 1

    # Asserts: 84 offer count 1; 299 gate present.
    fn84, s84, e84 = get_knot_span(data, CHUNKS, 84)
    if fn84 is not None:
        n_offer = data[fn84][s84:e84].count("offer_special(BlueTriangle)")
        if n_offer != 1:
            errors.append(f"sect84 BlueTriangle offers want 1 got {n_offer}")
    fn299, s299, e299 = get_knot_span(data, CHUNKS, 299)
    if fn299 is not None:
        knot299 = data[fn299][s299:e299]
        if "not has_disc(MindOverMatter)" not in knot299:
            errors.append("sect299 MoM gate missing after patch")
        # ensure 2 free choices preserved
        if knot299.count("-> sect65") != 1 or knot299.count("-> sect306") != 1:
            errors.append("sect299 diverts changed (want 65+306)")

    # Inbound sanity (no divert changes).
    inbound = inbound_map(data)
    # 221 should still have 84 inbound (plus others, just check 84 present)
    if 84 not in inbound.get(221, []):
        errors.append(f"sect221 inbound missing 84 got {sorted(set(inbound.get(221, [])))}")

    # TODO audit (must stay 0).
    total_todo = 0
    for ffn in CHUNKS:
        total_todo += len(TODO_RE.findall(data[ffn]))

    if errors:
        for er in errors:
            print(f"ERROR: {er}", file=sys.stderr)
        return 1
    save_chunks(FULL, data)
    print(f"P13 done: patched={patched} TODO={total_todo}")
    if total_todo != 0:
        print(f"ERROR: TODO={total_todo} want 0", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
