#!/usr/bin/env python3
"""P9 death warnings + drop feedback for Book 3 draft (idempotent, stdlib only).

- Danger suffix on 7 free-choice ->death-terminal (18/27/69/81/108/130/207)
- Entry notices 170/328 (!Sword ->175) + 139 (!Laumspur ->239) + 100/330 (both-roads)
- Drop prints 196/116/157 if silent-erase
- 350 split-if-needed (>40 wrapped else verified-no-split)
- TODO 0 verify

No book sentences embedded. Match patterns use code context only
(section numbers + regex + divert targets + mech funcs).
Warning/prints below are new generic P9 notices, not book copy.

Workflow:
    python tools/draft_book03.py --force
    python tools/p2_toolkit_patch.py
    python tools/enrich_p2.py
    python tools/p3_toolkit_patch.py
    python tools/enrich_p3.py
    python tools/p4_toolkit_patch.py
    python tools/enrich_p4.py
    python tools/p5_toolkit_patch.py
    python tools/enrich_p5.py
    python tools/p6_toolkit_patch.py
    python tools/enrich_p6.py
    python tools/p7_toolkit_patch.py
    python tools/enrich_p7.py
    python tools/p8_toolkit_patch.py
    python tools/enrich_p8.py
    python tools/p9_toolkit_patch.py
    python tools/enrich_p9.py
    <inklecate> build/full/book03_full.ink

Idempotent: skips knots with // P9:. Fails loudly (exit 1)
if expected pattern missing.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import load_chunks, save_chunks, get_knot_span, read_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import add_danger, danger_choice_line, danger_choice_re

HERE = Path(__file__).resolve().parent
BOOK03 = HERE.parent
FULL = BOOK03 / "build" / "full"


MARKER = "// P9:"
DANGER = "(Danger!)"
TODO_RE = re.compile(r"//\s*TODO\(([^)]+)\)")

# New generic warnings/prints (not book prose).
WARN_SWORD = "**Danger! Without the Sommerswerd this road leads to death.**"
WARN_LAUMSPUR = "**Danger! Without a Laumspur Potion this road leads to death.**"
WARN_BOTH = "**Danger! Every road from here leads to death.**"
DROP_WEAPONS = "**Dropped all Weapons.**"
DROP_DOOM = "**Dropped Glowing Crystal and Laumspur Potion.**"
DROP_GALLOW = "**Dropped Gallowbrush Potion.**"

# Free-choice ->death-terminal (audited: skip RNT/combat/forced/gated-only).
DANGER_MAP = {
    18: 95,
    27: 205,
    69: 198,
    81: 198,
    108: 198,
    130: 198,
    207: 253,
}




def main():
    for fn in CHUNKS:
        if not (FULL / fn).exists():
            print(f"ERROR: missing {FULL / fn}", file=sys.stderr)
            return 1
    data = load_chunks(FULL, CHUNKS)
    errors = []
    danger_patched = 0
    notices_added = 0
    drops_added = 0

    # Phase A: danger suffix.
    for sid, tgt in sorted(DANGER_MAP.items()):
        fn, s, e = get_knot_span(data, CHUNKS, sid)
        if fn is None:
            errors.append(f"sect{sid} missing")
            continue
        knot = data[fn][s:e]
        if MARKER in knot and DANGER in knot:
            print(f"sect{sid} P9 danger present, skip")
            continue
        if DANGER in knot and MARKER in knot:
            print(f"sect{sid} danger present, skip")
            continue
        # Choice ->tgt (indent + optional cond + [Label] **Label**).
        pat = danger_choice_re(tgt, indented=True)  # shared pattern
        m = pat.search(knot)
        if not m:
            if DANGER in knot:
                print(f"sect{sid} danger present (no marker), skip")
                continue
            errors.append(f"sect{sid} missing choice ->sect{tgt}")
            continue
        prefix, lab1, lab2, = m.group(1), m.group(2), m.group(3)
        new_label = add_danger(lab1)
        if len(new_label) > 85:
            errors.append(f"sect{sid} danger label exceeds 85")
            continue
        # Preserve indent for marker (108 evaded is indented).
        indent = re.match(r"^\s*", m.group(0)).group(0)
        # Indent is inside prefix; extract leading ws.
        marker_line = f"{indent}// P9: danger suffix (->sect{tgt} death)\n"
        old_line = m.group(0)
        new_line = danger_choice_line(prefix, new_label, tgt)
        if MARKER in knot:
            knot = knot.replace(old_line, new_line, 1)
        else:
            knot = knot.replace(old_line, marker_line + new_line, 1)
        data[fn] = data[fn][:s] + knot + data[fn][e:]
        danger_patched += 1

    # Phase B: entry notices Sword 170/328 ->175.
    for sid in (170, 328):
        fn, s, e = get_knot_span(data, CHUNKS, sid)
        if fn is None:
            errors.append(f"sect{sid} missing")
            continue
        knot = data[fn][s:e]
        if MARKER in knot:
            print(f"sect{sid} P9 present, skip")
            continue
        anchor = "- else:\n    -> sect175"
        if anchor not in knot:
            errors.append(f"sect{sid} missing else->175 anchor")
            continue
        # Build inner bold with {""} prefix (inklecate v1.1.1 nested-choice parse).
        inner = '        {""}' + WARN_SWORD + "\n"
        insert = (
            "- else:\n"
            "    // P9: entry notice (!Sword ->sect175 text-only 0 divert)\n"
            "    { has_sommerswerd() == 0:\n"
            + inner +
            "    }\n"
            "    -> sect175"
        )
        knot = knot.replace(anchor, insert, 1)
        data[fn] = data[fn][:s] + knot + data[fn][e:]
        notices_added += 1

    # Phase C: entry Laumspur 139 ->239.
    fn, s, e = get_knot_span(data, CHUNKS, 139)
    if fn is None:
        errors.append("sect139 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect139 P9 present, skip")
        else:
            anchor = "- else:\n    -> sect239"
            if anchor not in knot:
                errors.append("sect139 missing else->239 anchor")
            else:
                inner = '        {""}' + WARN_LAUMSPUR + "\n"
                insert = (
                    "- else:\n"
                    "    // P9: entry notice (!Laumspur ->sect239 text-only 0 divert)\n"
                    "    { pack ? LaumspurPotion == 0:\n"
                    + inner +
                    "    }\n"
                    "    -> sect239"
                )
                knot = knot.replace(anchor, insert, 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                notices_added += 1

    # Phase D: both-roads 100/330 (unconditional, col0 bare bold).
    for sid in (100, 330):
        fn, s, e = get_knot_span(data, CHUNKS, sid)
        if fn is None:
            errors.append(f"sect{sid} missing")
            continue
        knot = data[fn][s:e]
        if MARKER in knot:
            print(f"sect{sid} P9 present, skip")
            continue
        m = re.search(r"^\s*\+ .*?-> sect\d+", knot, re.M)
        if not m:
            errors.append(f"sect{sid} missing first choice anchor")
            continue
        old_line = m.group(0)
        insert = (
            "// P9: both-roads warning (text-only 0 divert)\n"
            + WARN_BOTH + "\n"
            + old_line
        )
        knot = knot.replace(old_line, insert, 1)
        data[fn] = data[fn][:s] + knot + data[fn][e:]
        notices_added += 1

    # Phase E: drops if silent.
    # 196: weapons clear + rib clear + END loss.
    fn, s, e = get_knot_span(data, CHUNKS, 196)
    if fn is None:
        errors.append("sect196 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect196 P9 present, skip")
        else:
            anchor = "~ weapons = ()\n~ bone_rib_plus = 0\n~ lw_end = lw_end - 2\n~ check_death()"
            if anchor not in knot:
                errors.append("sect196 missing disarm anchor")
            else:
                repl = (
                    "~ weapons = ()\n~ bone_rib_plus = 0\n~ lw_end = lw_end - 2\n"
                    "// P9: drop feedback\n"
                    + DROP_WEAPONS + "\n"
                    "~ check_death()"
                )
                knot = knot.replace(anchor, repl, 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                drops_added += 1
    # 116: Doomstone + Red vial.
    fn, s, e = get_knot_span(data, CHUNKS, 116)
    if fn is None:
        errors.append("sect116 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect116 P9 present, skip")
        else:
            anchor = "    ~ pack -= LaumspurPotion\n}\n"
            if anchor not in knot:
                errors.append("sect116 missing vial anchor")
            else:
                repl = anchor + "// P9: drop feedback\n" + DROP_DOOM + "\n"
                knot = knot.replace(anchor, repl, 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                drops_added += 1
    # 157: Gallowbrush erase.
    fn, s, e = get_knot_span(data, CHUNKS, 157)
    if fn is None:
        errors.append("sect157 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect157 P9 present, skip")
        else:
            anchor = "~ pack -= GallowbrushPotion\n"
            if anchor not in knot:
                errors.append("sect157 missing gallow anchor")
            else:
                repl = anchor + "// P9: drop feedback\n" + DROP_GALLOW + "\n"
                knot = knot.replace(anchor, repl, 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                drops_added += 1

    # Phase F: 350 split-if-needed (>40 wrapped else verified-no-split).
    fn, s, e = get_knot_span(data, CHUNKS, 350)
    if fn is None:
        errors.append("sect350 missing")
    else:
        knot = data[fn][s:e]
        if "P9: split long victory" in knot:
            print("sect350 split present, skip")
        else:
            lines = knot.splitlines()
            chars = 0
            for ln in lines:
                st = ln.strip()
                if not st:
                    continue
                if st.startswith(("~", "{", "}", "-", "+", "#", "/", "->")):
                    continue
                chars += len(st) + 1
            wrapped = chars / 60.0
            if wrapped > 40:
                # Structural split after 2nd prose (no prose embed).
                klines = knot.splitlines(keepends=True)
                def is_code(stripped):
                    if not stripped:
                        return True
                    return stripped.startswith(("~", "{", "}", "-", "+", "#", "/", "->", "==="))
                heal_idx = None
                for i, ln in enumerate(klines):
                    if ln.strip() == "~ end_section_healing(0)":
                        heal_idx = i
                        break
                if heal_idx is None:
                    errors.append("sect350 missing healing anchor")
                else:
                    prose_idxs = []
                    for i in range(heal_idx+1, len(klines)):
                        if not is_code(klines[i].strip()):
                            prose_idxs.append(i)
                            if len(prose_idxs) >= 2:
                                break
                    if len(prose_idxs) < 2:
                        errors.append("sect350 missing prose for split")
                    else:
                        insert = (
                            "// P9: split long victory (preserves END)\n"
                            "+ [Continue.] **Continue.**<br> -> cont350\n"
                            "- (cont350)\n"
                        )
                        klines.insert(prose_idxs[1]+1, insert)
                        new_knot = "".join(klines)
                        if "-> END" not in new_knot:
                            errors.append("sect350 split broke END")
                        else:
                            data[fn] = data[fn][:s] + new_knot + data[fn][e:]
                            print(f"sect350 split: wrapped={wrapped:.1f} -> paged")
            else:
                print(f"sect350 wrapped={wrapped:.1f} verified-no-split")

    if errors:
        for er in errors:
            print(f"ERROR: {er}", file=sys.stderr)
        return 1
    # TODO 0 verify (P9 adds no TODOs).
    save_chunks(FULL, data)
    total_todo = 0
    for fn in CHUNKS:
        txt = read_text(FULL / fn)
        total_todo += len(TODO_RE.findall(txt))
    print(f"P9 done: danger_patched={danger_patched} notices_added={notices_added} drops_added={drops_added} TODO={total_todo}")
    if total_todo != 0:
        print(f"ERROR: TODO {total_todo} != 0 (P9 expects 0)", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
