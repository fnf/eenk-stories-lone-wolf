#!/usr/bin/env python3
"""P15 RNT loud-feedback for Book 2 (idempotent, stdlib only).

Issue #3 follow-up, presentation-only. Shared draft already covers
hand_complex verbatim + plain/single_cost/gated/5-way/modifier shapes
+ loud RNT END-loss branches (vacuous here: 0 Book02 RNT branches
carry LOSE_N). This pass adds loud feedback for silent RNT state
changes inside RNT knots only (0 divert/gate/stat changes):

- 7/270 R1 manual: foe-K / foe-loss / you-K / you-loss / victory
  prints (Book01 283 parity; engine combat() is loud per-round,
  P2 R1 was silent except Round-1 header).
- 31 physician +6: actual-delta gain print (cap-aware, P14 gold
  actual-delta parity; Backpack already loud via P14).
- 12 +2 SixthSense conditional: in-block bonus print (was silent
  except final total).
- 116 +5 unconditional: bonus print (was silent except total;
  take_gold actual-delta already loud).

Verified loud, no change (stakes verbatim + You-pick/Spin/take_*):
10 Ticket, 21/57/116/238/308 gold amounts, 22/45/81/99/105/114/
151/152/169/175/183/197/201/210/278/280/316 pure routers,
122 gated+RNT, 300 5-way, 238 Cartwheel loop (Spin + token),
308 Portholes loop. Vacuous/FP (0 RNT state): Shield 0,
MagicSpear 0, Seal 0 (31 Hammerdal FP), Orange 122 door FP,
Laumspur 0, Sommerswerd 31 mention (no RNT gate).

No book sentences embedded. Match patterns use code context only
(knot header + P2/P4/P9/P14 markers + Ink code lines scoped per-knot).
Bare ** intentional; tools/fix_bold_cond.py guards before compile.
Loop <=8 (0 new choices), 0 manual CHECKPOINT.

Workflow:
    python tools/enrich_p14.py
    python tools/enrich_p15.py
    python ../tools/fix_bold_cond.py --book 02
    <inklecate> build/full/book02_full.ink

Idempotent: skips knots with // P15-DONE:. Fails loudly (exit 1)
if expected pattern missing.

Wave 4 style: per-book ops over shared harness (tools/lw_common.py).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import load_chunks, save_chunks, get_knot_span, DEFAULT_CHUNKS as CHUNKS

HERE = Path(__file__).resolve().parent
BOOK02 = HERE.parent
FULL = BOOK02 / "build" / "full"

MARKER = "// P15-DONE:"


def _insert_marker(knot, sid, suffix):
    """Insert MARKER after healing/header. Idempotent no-op if present."""
    if MARKER in knot:
        return knot
    ml = MARKER + suffix + "\n"
    if "~ end_section_healing(0)\n" in knot:
        return knot.replace("~ end_section_healing(0)\n", "~ end_section_healing(0)\n" + ml, 1)
    return knot.replace(f"=== sect{sid} ===\n", f"=== sect{sid} ===\n" + ml, 1)


def _ensure(knot, anchor, insert, core, label, errors):
    """Insert `insert` after `anchor` once; skip if `core` present.

    `core` is a prose-free substring of the loud line (works for both
    bare and fix_bold_cond-guarded forms). Returns (knot, did_insert).
    Fails loudly (errors.append) if anchor count != 1 and core absent.
    """
    if core in knot:
        return knot, False
    if knot.count(anchor) != 1:
        errors.append(f"{label} anchor found {knot.count(anchor)}x (want 1x)")
        return knot, False
    return knot.replace(anchor, anchor + insert, 1), True


def patch_r1(sid, foe, data, errors, patched):
    fn, s, e = get_knot_span(data, CHUNKS, sid)
    if fn is None:
        errors.append(f"sect{sid} missing")
        return
    knot = data[fn][s:e]
    if MARKER in knot:
        print(f"sect{sid} P15 present, skip")
        return
    if "// P2: R1 +2 manual" not in knot:
        errors.append(f"sect{sid} missing P2 R1 (run enrich_p2 first)")
        return
    # Foe K (slain outright).
    a1 = f"    ~ foe_end_{sid} = 0\n"
    i1 = f"    **{foe} is slain outright!**\n"
    knot, _ = _ensure(knot, a1, i1, "is slain outright!", f"sect{sid} R1 foe-K", errors)
    if errors and errors[-1].startswith(f"sect{sid} R1 foe-K"):
        return
    # Foe loss.
    a2 = f"    ~ foe_end_{sid} = foe_end_{sid} - r1_eloss\n"
    i2 = f"    **{foe} loses {{r1_eloss}} END.**\n"
    knot, _ = _ensure(knot, a2, i2, "loses {r1_eloss} END", f"sect{sid} R1 foe-loss", errors)
    if errors and errors[-1].startswith(f"sect{sid} R1 foe-loss"):
        return
    # You K (mortal).
    a3 = "    ~ lw_end = 0\n    ~ check_death()\n- r1_lloss > 0:\n"
    # Fallback: plain anchor if shape differs (P14 label change keeps this).
    if knot.count(a3) != 1:
        a3 = "    ~ lw_end = 0\n"
        i3 = "    **The blow is mortal!**\n"
        # Require R1 context: must be inside r1_lloss block.
        if "- r1_lloss >= 999:" not in knot:
            errors.append(f"sect{sid} R1 you-K context missing")
            return
    else:
        i3 = None  # handled below (insert after first line of a3)
    if i3 is None:
        # a3 is 3-line block; insert after first line only.
        core3 = "The blow is mortal!"
        if core3 not in knot:
            old_first = "    ~ lw_end = 0\n"
            # Disambiguate: only one lw_end=0 in R1 knots (verified).
            if knot.count(old_first) != 1:
                errors.append(f"sect{sid} R1 you-K anchor found Nx (want 1x)")
                return
            knot = knot.replace(old_first, old_first + "    **The blow is mortal!**\n", 1)
    else:
        knot, _ = _ensure(knot, a3, i3, "The blow is mortal!", f"sect{sid} R1 you-K", errors)
        if errors and errors[-1].startswith(f"sect{sid} R1 you-K"):
            return
    # You loss.
    a4 = "    ~ lw_end = lw_end - r1_lloss\n"
    i4 = "    **You lose {r1_lloss} END.**\n"
    knot, _ = _ensure(knot, a4, i4, "You lose {r1_lloss} END", f"sect{sid} R1 you-loss", errors)
    if errors and errors[-1].startswith(f"sect{sid} R1 you-loss"):
        return
    # Victory (early-win branch).
    a5 = ('{ foe_end_%d <= 0 and lw_dead == 0:\n'
          '    ~ combat_result = "win"\n'
          '    ~ clear_potion()\n}') % sid
    if knot.count(a5) != 1:
        errors.append(f"sect{sid} R1 win anchor found Nx (want 1x)")
        return
    if f"Victory over {foe}!" not in knot:
        new5 = ('{ foe_end_%d <= 0 and lw_dead == 0:\n'
                '    ~ combat_result = "win"\n'
                '    ~ clear_potion()\n'
                '    **Victory over %s! (END left: {lw_end})**\n}') % (sid, foe)
        knot = knot.replace(a5, new5, 1)
    knot = _insert_marker(knot, sid, " R1 loud losses + victory (0 divert)")
    data[fn] = data[fn][:s] + knot + data[fn][e:]
    patched.append(sid)


def patch_31(data, errors, patched):
    sid = 31
    fn, s, e = get_knot_span(data, CHUNKS, sid)
    if fn is None:
        errors.append("sect31 missing")
        return
    knot = data[fn][s:e]
    if MARKER in knot:
        print("sect31 P15 present, skip")
        return
    if "// P4: physician +6 capped" not in knot:
        errors.append("sect31 missing P4 physician (run enrich_p4 first)")
        return
    # Temp snapshot before +6 (actual-delta, cap-aware).
    a1 = "~ lw_end = lw_end + 6\n"
    if "before31" not in knot:
        if knot.count(a1) != 1:
            errors.append("sect31 gain anchor found Nx (want 1x)")
            return
        knot = knot.replace(a1, "~ temp before31 = lw_end\n" + a1, 1)
    # Loud after cap block.
    a2 = "{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n}\n"
    i2 = "**You gain {lw_end - before31} END. (END: {lw_end})**\n"
    knot, _ = _ensure(knot, a2, i2, "You gain {lw_end - before31} END", "sect31 gain loud", errors)
    if errors and errors[-1].startswith("sect31 gain loud"):
        return
    knot = _insert_marker(knot, sid, " loud +6 gain actual-delta (0 divert)")
    data[fn] = data[fn][:s] + knot + data[fn][e:]
    patched.append(sid)


def patch_12(data, errors, patched):
    sid = 12
    fn, s, e = get_knot_span(data, CHUNKS, sid)
    if fn is None:
        errors.append("sect12 missing")
        return
    knot = data[fn][s:e]
    if MARKER in knot:
        print("sect12 P15 present, skip")
        return
    a = "{ has_disc(SixthSense):\n    ~ roll = roll + 2\n}\n"
    i = None  # insert inside block before closing brace
    core = "Sixth Sense +2."
    if core not in knot:
        if knot.count(a) != 1:
            errors.append("sect12 modifier anchor found Nx (want 1x)")
            return
        new = "{ has_disc(SixthSense):\n    ~ roll = roll + 2\n    **Sixth Sense +2.**\n}\n"
        knot = knot.replace(a, new, 1)
    knot = _insert_marker(knot, sid, " loud +2 modifier (0 divert)")
    data[fn] = data[fn][:s] + knot + data[fn][e:]
    patched.append(sid)


def patch_116(data, errors, patched):
    sid = 116
    fn, s, e = get_knot_span(data, CHUNKS, sid)
    if fn is None:
        errors.append("sect116 missing")
        return
    knot = data[fn][s:e]
    if MARKER in knot:
        print("sect116 P15 present, skip")
        return
    if "// P2: RNT+5 win5-14" not in knot:
        errors.append("sect116 missing P2 RNT+5 (run enrich_p2 first)")
        return
    a = "~ temp roll = roll_rnt() + 5\n"
    i = "**+5 bonus included.**\n"
    knot, _ = _ensure(knot, a, i, "+5 bonus included.", "sect116 bonus loud", errors)
    if errors and errors[-1].startswith("sect116 bonus loud"):
        return
    knot = _insert_marker(knot, sid, " loud +5 bonus (0 divert)")
    data[fn] = data[fn][:s] + knot + data[fn][e:]
    patched.append(sid)


def main():
    data = load_chunks(FULL, CHUNKS)
    errors = []
    patched = []

    patch_r1(7, "Dorier + Ganon", data, errors, patched)
    patch_r1(270, "Ganon + Dorier", data, errors, patched)
    patch_31(data, errors, patched)
    patch_12(data, errors, patched)
    patch_116(data, errors, patched)

    if errors:
        for er in errors:
            print(f"ERROR: {er}", file=sys.stderr)
        return 1
    save_chunks(FULL, data)
    print(f"P15 done: patched={patched}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
