#!/usr/bin/env python3
"""P5 danger/notices for Book 9 (idempotent).

Danger: 5 free-choice death suffixes (0 divert, B8-P5 parity):
55/211 + 288/211 patrol-run (twins), 108/340 + 272/340 wagon-stay
(twins, 272 premonition text kept), 278/44 stand-and-fight.
Skips logged: RNT 6 (141/4,91/73,286/112,95/125,231/195,239/20) +
gated fallbacks 3 (210/20 Ring/Vashna, 307/152 + 324/152 Sword,
no agency if missing -> notices not danger, B8-forced6 parity) +
victory 4 (10/350,128/350,188/350,239/350 Zakhan wins).
Notices: 210 Ring/Vashna + 307 Sword + 324 Sword (0 divert,
unconditional, B8-211/283 parity). Readability: verify PASS
(P2 splits 1/146/300/350 kept).

Section numbers, stat numbers and Ink code templates only. Match patterns
avoid prose (Ink code context + divert targets + P1/P2/P3 markers).
Emitted Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Requires book09/rules.ink P4 (no P5 rules change; danger/notices
section-side only).

Idempotent: knots already containing `// P5:` skip explicit ops; danger
pass skips legs already containing the danger tag.
Fails loudly (exit 1) if any expected pattern is missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). CHUNKS book-driven from book.json.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import (explicit_split_pass, report_missing, todo_counts,
                    add_danger, danger_choice_line, danger_choice_re,
                    DANGER_TAG as DANGER)

HERE = Path(__file__).resolve().parent
BOOK09 = HERE.parent
FULL = BOOK09 / "build" / "full"
CHUNKS = book_paths(BOOK09).chunks

MARKER = "// P5:"

# Bespoke danger map: sid -> death-terminal divert target(s). 5 free-choice
# legs (B8-P5 parity + twins; gated/RNT/victory skips logged above).
DANGER_MAP = {55: 211, 108: 340, 272: 340, 278: 44, 288: 211}

# Warnings (mechanics wording only, not book prose; B8 parity).
WARN_RING210 = "**Warning: without a Psychic Ring or the Dagger of Vashna you die.**"
WARN_SWORD = "**Warning: without the Sommerswerd you die.**"

# Each op: ("str"|"regex", old, new) exact-once. New carries `// P5:`.
PATCHES = {
    210: [("str",
           "+ {b9_has_psychic_ring == 1} [A Psychic Ring.] **A Psychic Ring.** -> sect188",
           "// P5: entry notice (Ring/Vashna required, 0 divert)\n"
           + WARN_RING210 + "\n"
           "+ {b9_has_psychic_ring == 1} [A Psychic Ring.] **A Psychic Ring.** -> sect188")],
    307: [("str",
           "+ {has_sommerswerd() == 1} [The Sommerswerd.] **The Sommerswerd.** -> sect27",
           "// P5: entry notice (Sword required, 0 divert)\n"
           + WARN_SWORD + "\n"
           "+ {has_sommerswerd() == 1} [The Sommerswerd.] **The Sommerswerd.** -> sect27")],
    324: [("str",
           "+ {has_sommerswerd() == 1} [The Sommerswerd.] **The Sommerswerd.** -> sect295",
           "// P5: entry notice (Sword required, 0 divert)\n"
           + WARN_SWORD + "\n"
           "+ {has_sommerswerd() == 1} [The Sommerswerd.] **The Sommerswerd.** -> sect295")],
}


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B8-P5 shape)."""
    patched, skipped = [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, tgt_raw in sorted(DANGER_MAP.items()):
            tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
            if sid not in knots:
                continue
            knot = knots[sid]
            _all = True
            for _t in tgts:
                if not re.search(r"\+.*\(Danger!\).*-> sect%d" % _t, knot):
                    _all = False
                    break
            if _all:
                skipped.append(sid)
                continue
            ok = True
            for tgt in tgts:
                if re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, knot):
                    continue
                pat = danger_choice_re(tgt, indented=True)
                m = pat.search(knot)
                if not m:
                    errors.append(f"sect{sid} missing choice ->sect{tgt}")
                    ok = False
                    break
                prefix, lab1 = m.group(1), m.group(2)
                new_label = add_danger(lab1)
                if len(new_label) > 85:
                    errors.append(f"sect{sid} danger label exceeds 85")
                    ok = False
                    break
                marker_line = f"// P5: danger suffix (->sect{tgt} death)\n"
                old_line = m.group(0)
                new_line = danger_choice_line(prefix, new_label, tgt)
                knot = knot.replace(old_line, marker_line + new_line, 1)
            if not ok:
                continue
            knots[sid] = knot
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
    # Phase A: explicit PATCHES (notices).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P5 marker (bug)",
                              draft_hint="run draft.py --book 09 first")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: danger suffixes.
    d_patched, d_skipped = danger_pass(errors)
    # Phase C: verifications (re-read after passes).
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # Notices verify (0 divert: targets preserved).
    if WARN_RING210 not in tables.get(210, ""):
        errors.append("sect210 entry notice missing")
    if "-> sect188" not in tables.get(210, "") or "-> sect79" not in tables.get(210, "") or "-> sect20" not in tables.get(210, ""):
        errors.append("sect210 divert targets 188/79/20 missing")
    if WARN_SWORD not in tables.get(307, ""):
        errors.append("sect307 entry notice missing")
    if "-> sect27" not in tables.get(307, "") or "-> sect152" not in tables.get(307, ""):
        errors.append("sect307 divert targets 27/152 missing")
    if WARN_SWORD not in tables.get(324, ""):
        errors.append("sect324 entry notice missing")
    if "-> sect295" not in tables.get(324, "") or "-> sect152" not in tables.get(324, ""):
        errors.append("sect324 divert targets 295/152 missing")
    # Danger verify (per-leg, divert preserved).
    for sid, tgt_raw in DANGER_MAP.items():
        tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
        for tgt in tgts:
            if sid in tables and f"-> sect{tgt}" not in tables[sid]:
                errors.append(f"sect{sid} danger divert {tgt} missing")
            elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
                errors.append(f"sect{sid} danger suffix ->sect{tgt} missing")
    # No-divert-change audit: danger+notice sids keep original fan-out.
    expect_divs = {55: [192, 211], 108: [272, 230, 340], 272: [230, 340],
                   278: [44, 162], 288: [344, 211],
                   210: [188, 79, 20], 307: [27, 152], 324: [295, 152]}
    for sid, divs in expect_divs.items():
        k = tables.get(sid, "")
        for d in divs:
            if f"-> sect{d}" not in k:
                errors.append(f"sect{sid} divert {d} missing (no-divert rule)")
    # Label length audit (danger sids, choices only).
    for sid in DANGER_MAP:
        txt = tables.get(sid, "")
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+ ") and "[" in s and "->" in s:
                m = re.search(r"\[([^\]]*)\]", s)
                if m and len(m.group(1)) > 85:
                    errors.append(f"sect{sid} label exceeds 85: {m.group(1)[:60]}...")
    # Readability verify (no over-long; P2 splits kept, no new splits).
    long_knots = []
    for sid, txt in tables.items():
        lines = txt.splitlines()
        has_split = ('// P2: split long' in txt) or ('// P5: split long' in txt)
        if has_split:
            pages = []
            cur = 0
            for ln in lines:
                s = ln.strip()
                if s.startswith('+ [Continue'):
                    pages.append(cur)
                    cur = 0
                    continue
                if not s:
                    continue
                if s.startswith(('~', '{', '}', '-', '+', '#', '/', '->', '**')):
                    continue
                cur += len(s) + 1
            pages.append(cur)
            chars = max(pages) if pages else 0
            wrapped = chars / 60.0
        else:
            chars = 0
            for ln in lines:
                s = ln.strip()
                if not s:
                    continue
                if s.startswith(('~', '{', '}', '-', '+', '#', '/', '->', '**')):
                    continue
                chars += len(s) + 1
            wrapped = chars / 60.0
        if wrapped > 40:
            long_knots.append((sid, round(wrapped, 1)))
    if long_knots:
        errors.append(f"readability over-long (want none P5): {long_knots[:10]}")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p5: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p5: danger patched={sorted(d_patched)} skipped={sorted(d_skipped)}")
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
