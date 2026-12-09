#!/usr/bin/env python3
"""P5 danger/notices for Book 12 (idempotent).

Danger: 16 free-choice death legs / 15 knots (0 divert, B11-P5 code-state
parity): ungated choice -> pure death terminal (21 terminals verified:
20 death with no choices/no sect divs/game_over only + sect350 victory)
with an ungated live sibling choice. Twin family sect208 (pure death
terminal, no combat/RNT/choices in target): ungated legs 25/56/176/190/
193 ->208 marked; coded-gated Somm legs 67/83/104/170/291/342 ->208
skipped have-trap (B11-294 parity). BlackCube: ungated 54/141 ->40
marked; gated 95->40 skipped have-trap. Disc-conditional raw pairs
code-open at P5 (120/38 Curing, 121/331 Nexus, 210/345 Divination,
233/73 Curing, 252/132 Huntmastery): death legs marked in current code
state, safe-leg gating deferred P9/P10 (keep-open review). Hub/plain
legs 176->340, 306->3, 320->19, 344->277 marked.
Skips logged (R1 tally fix): gated have-trap 8 (67/83/104/170/291/342 Somm + 95
BlackCube + 76/69 Explosive) + forced 12 (35/277 + 195/318 + 275/318 combat branches,
291/199 timed-win branch, 96/72 + 206/62 + 255/90 + 155/341 + 253/122
+ 290/122 + 334/122 RNT, 126/250 capture
forced) + RNT/combat branches to non-pure terminals (P1 tallies held:
combat65/RNT40) + END-loss non-terminal recoverable (P3 loud18) +
victory 1 (350 single) + self-loop/stay 2-cycles 0 (full-graph scan).
Notices: 0 coded. No knot matches the B11-234 coded pattern (ungated
pure-death leg + all safe siblings item-gated, single required item)
in current code state. Candidates checked: 145 (forced RNT, no choice
leg), 93 Gnallia (single forced), 61 Kika stake (gated stepper, safe
265/225, no death leg), 314/126 bribe-capture (forced 250 downstream,
no choice leg at 126), 176/306 item hubs (code-open safes, danger legs
coded instead).
Readability: verify PASS (P2 splits 94/166 kept).

Section numbers, stat numbers and Ink code templates only. Match patterns
avoid prose (Ink code context + divert targets + P1/P2/P3 markers).
Emitted Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Requires book12/rules.ink P5 Archmaster imprvdsc (danger/notices
section-side only; rules change is Archmaster psi/curing only).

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
                    add_danger, danger_choice_line, danger_choice_re)

HERE = Path(__file__).resolve().parent
BOOK12 = HERE.parent
FULL = BOOK12 / "build" / "full"
CHUNKS = book_paths(BOOK12).chunks

MARKER = "// P5:"

# Bespoke danger map: sid -> death-terminal divert target(s). 16 free-choice
# legs / 15 knots (B11-P5 parity; gated/RNT/combat/victory/forced skips above).
DANGER_MAP = {25: 208, 54: 40, 56: 208, 120: 38, 121: 331, 141: 40,
              176: [208, 340], 190: 208, 193: 208, 210: 345, 233: 73,
              252: 132, 306: 3, 320: 19, 344: 277}

# Coded-gated have-trap legs to pure death terminals: verified UNmarked.
GATED_SKIP = {67: 208, 76: 69, 83: 208, 95: 40, 104: 208, 170: 208, 291: 208, 342: 208}

# Each op: ("str"|"regex", old, new) exact-once. New carries `// P5:`.
# 0 notices coded at P5 (see docstring triage); empty by verdict, kept for parity.
PATCHES = {}


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B11-P5 shape)."""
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
    # Phase A: explicit PATCHES (notices; 0 coded at P5 by triage verdict).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P5 marker (bug)",
                              draft_hint="run draft.py --book 12 first")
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
    # Danger verify (per-leg, divert preserved).
    for sid, tgt_raw in DANGER_MAP.items():
        tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
        for tgt in tgts:
            if sid in tables and f"-> sect{tgt}" not in tables[sid]:
                errors.append(f"sect{sid} danger divert {tgt} missing")
            elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
                errors.append(f"sect{sid} danger suffix ->sect{tgt} missing")
    # Gated have-trap skips verified unmarked (B11-294 parity).
    for sid, tgt in GATED_SKIP.items():
        if sid in tables and re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
            errors.append(f"sect{sid} gated skip leg ->sect{tgt} wrongly danger-marked")
    # Sect208 terminal verify (pure death: game_over, no sect divert/choice).
    k208 = tables.get(208, "")
    if "game_over" not in k208 or re.search(r"->\s*sect\d+", k208) or re.search(r"(?m)^\+ ", k208):
        errors.append("sect208 pure-death terminal structure changed")
    # No-divert-change audit: danger sids keep original fan-out.
    expect_divs = {25: [208, 15], 54: [40, 320], 56: [208, 15],
                   120: [13, 38], 121: [220, 331], 141: [40, 320],
                   176: [208, 230, 238, 340], 190: [208, 289],
                   193: [208, 289], 210: [31, 345, 223], 233: [136, 73],
                   252: [30, 132], 306: [214, 88, 3], 320: [138, 19],
                   344: [35, 277]}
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
        has_split = ('// P2: split long' in txt)  # P5 never emits split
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
    report_missing(PATCHES, seen, errors)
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
