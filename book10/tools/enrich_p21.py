#!/usr/bin/env python3
"""P21 R6 review fixes for Book 10 (idempotent).

- 54 Vashna counts weapon-like (was Sword/MagicSpear only; Bow banned
  kept; Tutelary+WM -2 via engine kept).
- 304 Vashna counts 1-hand via rules (comment only).
- 340 END -4 first (paper order; was after loses/halve).
- Rules (manual, not here): b10_has_1h + WM Dagger + effective_cs
  Vashna armed/force/gate (was ignored rare).

Section numbers, stat numbers and Ink code templates only. No prose.
Idempotent: knots containing `// P21:` skip explicit ops. Fail-loud exit 1.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK10 = HERE.parent
FULL = BOOK10 / "build" / "full"
CHUNKS = book_paths(BOOK10).chunks

MARKER = "// P21:"

PATCHES = {
    # 54: Vashna counts weapon-like.
    54: [("str",
          "{ has_sommerswerd() == 0 and special ? MagicSpear == 0:\n",
          "// P21: Vashna counts weapon-like (was Sword/MagicSpear only)\n"
          "{ has_sommerswerd() == 0 and special ? MagicSpear == 0 and b10_has_vashna == 0:\n")],
    # 304: Vashna now counted via rules (comment only, gate unchanged).
    304: [("str",
          "// P20: Sommerswerd allowed 1-hand (removed no_sword); 1-hand gate (Vashna ignored rare)\n",
          "// P20: Sommerswerd allowed 1-hand (removed no_sword); 1-hand gate (Vashna ignored rare)\n"
          "// P21: Vashna counts 1-hand via rules (was ignored)\n")],
}


def _fix_340_order():
    """Move 340 END -4 before pack loses (paper order)."""
    errs = []
    sid = 340
    for fname in CHUNKS:
        fp = FULL / fname
        txt = read_text(fp)
        head, spans = split_knots(txt)
        knots = {s: txt[a:b] for s, a, b in spans}
        if sid not in knots:
            continue
        k = knots[sid]
        if MARKER in k:
            continue
        # Pre-fix_bold shape (bare **; P21 runs before fix_bold_cond).
        end_block = ("~ lw_end = lw_end - 4\n"
                     "~ check_death()\n"
                     "{lw_dead:\n"
                     "    -> game_over\n"
                     "}\n"
                     "// P9: loud END value (flavor kept)\n"
                     "**Lost 4 END. (END: {lw_end})**\n")
        if k.count(end_block) != 1:
            errs.append(f"sect340 END -4 block {k.count(end_block)}x want 1x")
            continue
        pack_anchor = "~ temp r340a = b10_remove_one_pack_item()\n"
        if k.count(pack_anchor) != 1:
            errs.append("sect340 pack anchor r340a missing")
            continue
        # Fix stale P2 comment (-4 now first, not below).
        p2_old = "// P2: lose 4 Backpack (order-simplified) + lose 1 Special (player choice, Sommerswerd exempt) + halve pouch (-4 kept below)\n"
        p2_new = "// P2: lose 4 Backpack (order-simplified) + lose 1 Special (player choice, Sommerswerd exempt) + halve pouch (-4 kept below)\n// P21: END -4 first (paper order; was after loses)\n"
        if k.count(p2_old) != 1:
            errs.append("sect340 P2 comment 0/2x want 1x")
            continue
        k = k.replace(p2_old, p2_new, 1)
        # Remove END block from current (post-halve) position.
        nk = k.replace(end_block, "", 1)
        # Insert before pack loses (marker already above).
        nk = nk.replace(pack_anchor, end_block + pack_anchor, 1)
        if MARKER not in nk:
            errs.append("sect340: patched but no P21 marker (bug)")
            continue
        knots[sid] = nk
        out = [head]
        for s, _a, _b in spans:
            out.append(knots[s])
        write_text(fp, "".join(out))
    return errs


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=0,
                              no_marker_msg="sect{sid}: patched but no P21 marker (bug)",
                              draft_hint="run draft.py --book 10 first")
    if res is None:
        return 1
    patched, skipped = res
    errors.extend(_fix_340_order())
    # Re-read for verifies.
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # 54 Vashna gate.
    k54 = tables.get(54, "")
    if "and b10_has_vashna == 0" not in k54:
        errors.append("sect54 Vashna gate missing")
    if "has_sommerswerd() == 0 and special ? MagicSpear == 0 and b10_has_vashna == 0" not in k54:
        errors.append("sect54 Special+Vashna gate missing")
    if "b10_force_unarmed = 1" not in k54:
        errors.append("sect54 force_unarmed missing (P21 must preserve)")
    if "~ temp delta54 = -3" not in k54:
        errors.append("sect54 delta -3 missing (P21 must preserve)")
    # 304 Vashna comment.
    k304 = tables.get(304, "")
    if "// P21: Vashna counts 1-hand via rules" not in k304:
        errors.append("sect304 P21 Vashna comment missing")
    if "b10_has_1h() == 0" not in k304:
        errors.append("sect304 1-hand gate missing (P21 must preserve)")
    # 340 END first.
    k340 = tables.get(340, "")
    if "// P21: END -4 first" not in k340:
        errors.append("sect340 P21 END-first marker missing")
    # Order: END block must precede r340a.
    i_end = k340.find("~ lw_end = lw_end - 4")
    i_pack = k340.find("~ temp r340a = b10_remove_one_pack_item()")
    if i_end < 0 or i_pack < 0 or i_end > i_pack:
        errors.append("sect340 END -4 not before pack loses (want first)")
    if "INT(gold / 2)" not in k340:
        errors.append("sect340 INT halve missing (P21 must preserve)")
    if "-> sect294" not in k340:
        errors.append("sect340 divert 294 missing (P21 must preserve)")
    if "lose_top340" not in k340 or "lose_done340" not in k340:
        errors.append("sect340 paging labels missing (P21 must preserve)")
    # Rules checks (Vashna model present).
    rules = read_text(BOOK10 / "rules.ink")
    if "Vashna counts 1-hand" not in rules or "b10_has_vashna == 1" not in rules:
        errors.append("rules.ink Vashna 1-hand missing")
    if "Vashna counts Dagger for WM" not in rules:
        errors.append("rules.ink Vashna WM missing")
    if "Vashna armed (cancel toolkit -4" not in rules:
        errors.append("rules.ink Vashna armed compensation missing")
    if "special ? MagicSpear or b10_has_vashna == 1" not in rules:
        errors.append("rules.ink Vashna force condition missing")
    if "(LIST_COUNT(weapons) == 0 and b10_has_vashna == 0) or b10_force_unarmed" not in rules:
        errors.append("rules.ink Vashna WM-gate missing")
    seen = set(patched) | set(skipped)
    # 340 handled by custom fn; include in seen for missing check.
    if "// P21: END -4 first" in tables.get(340, ""):
        seen.add(340)
    if "// P21: Vashna counts 1-hand via rules" in tables.get(304, ""):
        seen.add(304)
    report_missing({54: True, 304: True, 340: True}, seen, errors)
    print(f"p21: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p21: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
