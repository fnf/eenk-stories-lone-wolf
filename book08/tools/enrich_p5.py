#!/usr/bin/env python3
"""P5 danger/notices for Book 8 (idempotent).

Danger: 9 free-choice death suffixes (0 divert, B7-P5 parity):
31/237 mist-herbs, 132/263 pool-hand, 142/21 + 216/21 + 344/21
quicksand (216/344 twins, Div 142 gated-open deferred P5-review),
211/75 + 258/75 Helghast hand-weapon (258 gated-have + wish),
283/165 dwarf call, 337/200 crystals-vs-Paido.
Skips logged: RNT 6 (18/57,54/134,77/51,117/154,296/69,28-overlap none)
+ combat timed 13/158 + forced fallbacks 6 (190/222,261/121,268/281,
288/322,315/223,317/295 Curing/healing/Psi gates, no agency) +
victory 267/350. Notices: 211 Helghast + 283 dwarf (0 divert,
unconditional, B7-282 parity). Readability: verify PASS (P2 splits kept).

Section numbers, stat numbers and Ink code templates only. Match patterns
avoid prose (Ink code context + divert targets + P1/P2/P3 markers).
Emitted Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Requires book08/rules.ink P4 (no P5 rules change; danger/notices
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
BOOK08 = HERE.parent
FULL = BOOK08 / "build" / "full"
CHUNKS = book_paths(BOOK08).chunks

MARKER = "// P5:"

# Bespoke danger map: sid -> death-terminal divert target(s). 9 free-choice
# legs (B7-P5 parity + twins; forced/RNT/combat/victory skips logged above).
DANGER_MAP = {31: 237, 132: 263, 142: 21, 211: 75, 216: 21, 258: 75,
              283: 165, 337: 200, 344: 21}

# Warnings (mechanics wording only, not book prose; B7 parity).
WARN_HELGHAST211 = "**Warning: hand weapons cannot harm the Helghast.**"
WARN_DWARF283 = "**Warning: calling to the dwarf is fatal.**"

# Each op: ("str"|"regex", old, new) exact-once. New carries `// P5:`.
PATCHES = {
    211: [("str",
           "+ [Attack the Helghast with a hand weapon.] **Attack the Helghast with a hand weapon.** -> sect75",
           "// P5: entry notice (Helghast immune, 0 divert)\n"
           + WARN_HELGHAST211 + "\n"
           "+ [Attack the Helghast with a hand weapon.] **Attack the Helghast with a hand weapon.** -> sect75")],
    283: [("str",
           "+ [Call to him.] **Call to him.** -> sect165",
           "// P5: entry notice (dwarf fatal, 0 divert)\n"
           + WARN_DWARF283 + "\n"
           "+ [Call to him.] **Call to him.** -> sect165")],
}


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B7-P5 shape)."""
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
                              draft_hint="run draft.py --book 08 first")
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
    if WARN_HELGHAST211 not in tables.get(211, ""):
        errors.append("sect211 entry notice missing")
    if "-> sect75" not in tables.get(211, "") or "-> sect47" not in tables.get(211, ""):
        errors.append("sect211 divert targets 75/47 missing")
    if WARN_DWARF283 not in tables.get(283, ""):
        errors.append("sect283 entry notice missing")
    if "-> sect165" not in tables.get(283, "") or "-> sect152" not in tables.get(283, ""):
        errors.append("sect283 divert targets 165/152 missing")
    # Danger verify (per-leg, divert preserved).
    for sid, tgt_raw in DANGER_MAP.items():
        tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
        for tgt in tgts:
            if sid in tables and f"-> sect{tgt}" not in tables[sid]:
                errors.append(f"sect{sid} danger divert {tgt} missing")
            elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
                errors.append(f"sect{sid} danger suffix ->sect{tgt} missing")
    # No-divert-change audit: danger sids keep original fan-out.
    expect_divs = {31: [237, 91], 132: [263, 83, 15], 142: [175, 21],
                   211: [75, 47], 216: [142, 21, 175], 258: [27, 75],
                   283: [165, 152], 337: [50, 200], 344: [21, 175, 142]}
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
