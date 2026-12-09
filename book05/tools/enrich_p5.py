#!/usr/bin/env python3
"""P5 Sword-gate + danger + warnings + readability enrichment for Book 5 (idempotent).

4 Sword binary gates (212/264/289/333, B4-P2/P6 mandatory-exclusive pattern) +
4 danger suffixes (163/204/311/335 free-choice -> death) + 2 entry notices
(357 trap, 355 timeout-death) + 264 Mindshield pre-damage fix + readability
Continue-split (1/200, B2-350 pattern). Section numbers, stat numbers and Ink
code templates only. Match patterns avoid prose (Ink code context + divert
targets + P1/P2/P3 markers). Emitted Ink uses bare **bold** (guarded by
tools/fix_bold_cond.py later).

No rules change (has_sommerswerd() engine + b5_erase/restore already P2).

Idempotent: knots already containing `// P5:` skip explicit ops; danger
pass skips knots already containing the danger tag; split skips knots
already containing the split marker.
Fails loudly (exit 1) if any expected pattern is missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). CHUNKS book-driven from book.json.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import (explicit_split_pass, report_missing, todo_counts,
                    add_danger, danger_choice_line, danger_choice_re,
                    DANGER_TAG as DANGER)

HERE = Path(__file__).resolve().parent
BOOK05 = HERE.parent
FULL = BOOK05 / "build" / "full"
CHUNKS = book_paths(BOOK05).chunks

MARKER = "// P5:"
SPLIT_MARKER = "// P5: split long"

# Bespoke danger map: sid -> death-terminal divert target.
DANGER_MAP = {163: 18, 204: 390, 311: 230, 335: 390}

# Warnings (mechanics wording only, not book prose; B4-P5/P6 parity).
WARN_SWORD = "**Warning: without the Sommerswerd this fight is far deadlier.**"
WARN_TRAP = "**Warning: a fall here ends the fight even if you are winning.**"
WARN_TIMEOUT = "**Warning: if this fight lasts too long, you die.**"

# Each op: ("str"|"regex", old, new) exact-once. New carries `// P5:`.
PATCHES = {
    212: [("regex",
           r"\+ \[([^\n]*?-> sect349\n)\+ \[([^\n]*?-> sect355\n)",
           "// P5: entry notice (!Sword, 0 divert)\n"
           "{ has_sommerswerd() == 0:\n"
           "    " + WARN_SWORD + "\n"
           "}\n"
           "// P5: Sommerswerd ->349 else ->355 (mandatory exclusive)\n"
           "+ {has_sommerswerd() == 1} [\\1"
           "+ {has_sommerswerd() == 0} [\\2")],
    264: [("str",
           "~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n+ [The Sommerswerd.]",
           "// P5: Mindshield negates pre-2 (source unless-MS)\n"
           "{ not has_disc(Mindshield):\n"
           "    ~ lw_end = lw_end - 2\n"
           "    ~ check_death()\n"
           "    {lw_dead:\n"
           "        -> game_over\n"
           "    }\n"
           "}\n"
           "+ [The Sommerswerd.]"),
          ("regex",
           r"\+ \[([^\n]*?-> sect315\n)\+ \[([^\n]*?-> sect299\n)",
           "// P5: entry notice (!Sword, 0 divert)\n"
           "{ has_sommerswerd() == 0:\n"
           "    " + WARN_SWORD + "\n"
           "}\n"
           "// P5: Sommerswerd ->315 else ->299 (mandatory exclusive)\n"
           "+ {has_sommerswerd() == 1} [\\1"
           "+ {has_sommerswerd() == 0} [\\2")],
    289: [("regex",
           r"\+ \[([^\n]*?-> sect311\n)\+ \[([^\n]*?-> sect219\n)",
           "// P5: entry notice (!Sword, 0 divert)\n"
           "{ has_sommerswerd() == 0:\n"
           "    " + WARN_SWORD + "\n"
           "}\n"
           "// P5: Sommerswerd ->311 else ->219 (mandatory exclusive)\n"
           "+ {has_sommerswerd() == 1} [\\1"
           "+ {has_sommerswerd() == 0} [\\2")],
    333: [("regex",
           r"\+ \[([^\n]*?-> sect258\n)\+ \[([^\n]*?-> sect348\n)",
           "// P5: entry notice (!Sword, 0 divert)\n"
           "{ has_sommerswerd() == 0:\n"
           "    " + WARN_SWORD + "\n"
           "}\n"
           "// P5: Sommerswerd ->258 else ->348 (mandatory exclusive)\n"
           "+ {has_sommerswerd() == 1} [\\1"
           "+ {has_sommerswerd() == 0} [\\2")],
    357: [("str",
           "~ lw_cs = lw_cs - 2\n// P3: offer Alether pre-combat",
           "~ lw_cs = lw_cs - 2\n"
           "// P5: trap notice (RNT1 fall ends fight even on win; 0 divert)\n"
           + WARN_TRAP + "\n"
           "// P3: offer Alether pre-combat")],
    355: [("str",
           "}\n// P3: offer Alether pre-combat\n-> offer_alether ->\n-> combat_capped(\"Vordak\"",
           "}\n"
           "// P5: timeout-death notice (win<=4 else 304 death; 0 divert)\n"
           + WARN_TIMEOUT + "\n"
           "// P3: offer Alether pre-combat\n-> offer_alether ->\n-> combat_capped(\"Vordak\"")],
}


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B4-P5 shape)."""
    patched, skipped = [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, tgt in sorted(DANGER_MAP.items()):
            if sid not in knots:
                continue
            knot = knots[sid]
            if MARKER in knot and DANGER in knot:
                skipped.append(sid)
                continue
            if DANGER in knot:
                skipped.append(sid)
                continue
            pat = danger_choice_re(tgt)
            m = pat.search(knot)
            if not m:
                errors.append(f"sect{sid} missing choice ->sect{tgt}")
                continue
            prefix, lab1 = m.group(1), m.group(2)
            new_label = add_danger(lab1)
            if len(new_label) > 85:
                errors.append(f"sect{sid} danger label exceeds 85")
                continue
            marker_line = f"// P5: danger suffix (->sect{tgt} death)\n"
            old_line = m.group(0)
            new_line = danger_choice_line(prefix, new_label, tgt)
            knots[sid] = knot.replace(old_line, marker_line + new_line, 1)
            patched.append(sid)
            dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(p, "".join(out))
    return patched, skipped


def split_pass(errors):
    """Continue-split sect1 (after 4th prose) + sect200 (after 8th prose)."""
    targets = {1: 4, 200: 8}
    patched, skipped = [], []

    def is_code(stripped):
        if not stripped:
            return True
        return stripped.startswith(("~", "{", "}", "-", "+", "#", "/", "->", "==="))

    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, nprose in targets.items():
            if sid not in knots:
                continue
            knot = knots[sid]
            if SPLIT_MARKER in knot:
                skipped.append(sid)
                continue
            lines = knot.splitlines(keepends=True)
            heal_idx = None
            for i, ln in enumerate(lines):
                if ln.strip() == "~ end_section_healing(0)":
                    heal_idx = i
                    break
            if heal_idx is None:
                errors.append(f"sect{sid} missing healing anchor for split")
                continue
            prose_idxs = []
            for i in range(heal_idx + 1, len(lines)):
                if not is_code(lines[i].strip()):
                    prose_idxs.append(i)
                    if len(prose_idxs) >= nprose:
                        break
            if len(prose_idxs) < nprose:
                errors.append(f"sect{sid} missing prose for split (want {nprose})")
                continue
            cont = f"cont{sid}"
            insert = (f"{SPLIT_MARKER} (Continue paging, 0 sect diverts)\n"
                      f"+ [Continue.] **Continue.**<br> -> {cont}\n"
                      f"- ({cont})\n")
            lines.insert(prose_idxs[nprose - 1] + 1, insert)
            new_knot = "".join(lines)
            # Sanity: original diverts preserved.
            if sid == 1 and not all(f"-> sect{t}" in new_knot for t in (36, 104, 176)):
                errors.append("sect1 split broke diverts 36/104/176")
                continue
            if sid == 200 and "-> sect201" not in new_knot:
                errors.append("sect200 split broke divert 201")
                continue
            if sid == 200 and "b5_bleed_tick()" not in new_knot:
                errors.append("sect200 split broke bleed tick")
                continue
            knots[sid] = new_knot
            patched.append(sid)
            dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(p, "".join(out))
    return patched, skipped


def main():
    errors = []
    # Phase A: explicit PATCHES.
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P5 marker (bug)",
                              draft_hint="run draft.py --book 05 first")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: danger suffixes.
    d_patched, d_skipped = danger_pass(errors)
    # Phase C: readability splits.
    s_patched, s_skipped = split_pass(errors)
    # Phase D: verifications (re-read after passes).
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    for sid, a, b in ((212, 349, 355), (264, 315, 299), (289, 311, 219), (333, 258, 348)):
        k = tables.get(sid, "")
        if "has_sommerswerd() == 1" not in k or "has_sommerswerd() == 0" not in k:
            errors.append(f"sect{sid} Sword binary gate missing")
        if WARN_SWORD not in k:
            errors.append(f"sect{sid} entry notice missing")
        if f"-> sect{a}" not in k or f"-> sect{b}" not in k:
            errors.append(f"sect{sid} divert targets {a}/{b} missing")
    if 264 in tables and "{ not has_disc(Mindshield):" not in tables[264]:
        errors.append("sect264 Mindshield pre-2 fix missing")
    if 357 in tables and WARN_TRAP not in tables[357]:
        errors.append("sect357 trap notice missing")
    if 355 in tables and WARN_TIMEOUT not in tables[355]:
        errors.append("sect355 timeout notice missing")
    for sid, tgt in DANGER_MAP.items():
        if sid in tables and DANGER not in tables[sid]:
            errors.append(f"sect{sid} danger suffix missing")
        if sid in tables and f"-> sect{tgt}" not in tables[sid]:
            errors.append(f"sect{sid} danger divert {tgt} missing")
    for sid in (1, 200):
        if sid in tables and SPLIT_MARKER not in tables[sid]:
            errors.append(f"sect{sid} readability split missing")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p5: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p5: danger patched={sorted(d_patched)} skipped={sorted(d_skipped)}")
    print(f"p5: split patched={sorted(s_patched)} skipped={sorted(s_skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p5: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(main())
