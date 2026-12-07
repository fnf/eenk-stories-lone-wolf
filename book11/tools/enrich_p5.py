#!/usr/bin/env python3
"""P5 danger/notices for Book 11 (idempotent).

Danger: 3 free-choice death suffixes (0 divert, B10-P5 parity):
67/98 + 132/98 surrender twins, 126/236 stay-vs-advance.
Skips logged: RNT 6 (39/328 + 189/104 + 198/214 + 316/214 + 243/57
+ 244/239) + gated 7 (234/11 Laumspur item -> notice; 14/99 + 88/99
+ 125/99 + 65/324 Curing+Mentora disc x4; 40/111 Swords Special open
P5; 294/46 Bow trap) + combat 5 (threshold 22/97/206/274 + timed 201,
none death) + victory 1 (120/350 single-exit) + END-loss free 12+
skipped non-terminal recoverable (163/234 -6 chain + 229/242 + 330/242
+ 342/242 -4 + 235/118 -5 + 70/217 + 279/217 -3 + 141/60 -2 + 266/332
+ 292/138 + gated Psi/light/disc legs) + puzzles 25/315 skipped
(spoil: 25 3x-10 + 315 3x chains) + missable takes honest Take/Leave
or gated (177 Rod via 260 light, 267 armoury, 261 Flask), none danger.
Notices: 234 Laumspur (0 divert, unconditional, B10-71/228/256 parity).
Readability: verify PASS (P2 split sect58 kept).

Section numbers, stat numbers and Ink code templates only. Match patterns
avoid prose (Ink code context + divert targets + P1/P2/P3 markers).
Emitted Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Requires book11/rules.ink P3 (no P5 rules change; danger/notices
section-side only).

Idempotent: knots already containing `// P5:` skip explicit ops; danger
pass skips legs already containing the danger tag.
Fails loudly (exit 1) if any expected pattern is missing.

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
BOOK11 = HERE.parent
FULL = BOOK11 / "build" / "full"
CHUNKS = book_paths(BOOK11).chunks

MARKER = "// P5:"

# Bespoke danger map: sid -> death-terminal divert target(s). 3 free-choice
# legs (B10-P5 parity + twins; gated/RNT/combat/victory/END-loss/puzzle
# skips logged above).
DANGER_MAP = {67: 98, 126: 236, 132: 98}

# Warnings (mechanics wording only, not book prose; B10 parity).
WARN_LAUMSPUR = "**Warning: without Laumspur you die.**"

# Each op: ("str"|"regex", old, new) exact-once. New carries `// P5:`.
PATCHES = {
    234: [("str",
           "+ {pack ? LaumspurPotion} [Laumwort, or Oede herb.] **Laumwort, or Oede herb.** -> sect277",
           "// P5: entry notice (Laumspur required, 0 divert)\n"
           + WARN_LAUMSPUR + "\n"
           + "+ {pack ? LaumspurPotion} [Laumwort, or Oede herb.] **Laumwort, or Oede herb.** -> sect277")],
}


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B10-P5 shape)."""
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
                              draft_hint="run draft.py --book 11 first")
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
    if WARN_LAUMSPUR not in tables.get(234, ""):
        errors.append("sect234 entry notice missing")
    if "-> sect277" not in tables.get(234, "") or "-> sect11" not in tables.get(234, ""):
        errors.append("sect234 divert targets 277/11 missing")
    # Danger verify (per-leg, divert preserved).
    for sid, tgt_raw in DANGER_MAP.items():
        tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
        for tgt in tgts:
            if sid in tables and f"-> sect{tgt}" not in tables[sid]:
                errors.append(f"sect{sid} danger divert {tgt} missing")
            elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
                errors.append(f"sect{sid} danger suffix ->sect{tgt} missing")
    # No-divert-change audit: danger+notice sids keep original fan-out.
    expect_divs = {67: [347, 184, 98], 126: [61, 313, 236],
                   132: [347, 184, 98], 234: [277, 11]}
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
        has_split = ('// P2: split long' in txt)  # R3: P2 only (P5 never emits split; template parity removed)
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
