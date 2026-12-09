#!/usr/bin/env python3
"""P5 danger/notices for Book 13 (idempotent).

Danger: 3 free-choice death legs / 3 knots (0 divert, B12-P5 code-state
parity): ungated choice -> pure death terminal sect30 (twin family
12/70/268 ->30) with an ungated live sibling choice (12->162/256,
70/268->162).
Terminals 10 verified: 9 pure death (30/42/46/99/134/166/232/294/321:
0 choices, 0 sect diverts, game_over only) + sect350 victory (-> END).
Death-only closure (full-graph scan): the 9 death terminals only -- 0
coded death intermediates, 0 choice legs to non-terminal death-only
knots, 0 self-loop/stay 2-cycles into death-only sets.
Skips logged: gated-coded have-trap legs to pure death terminals 0
(GATED_SKIP empty; gated choice legs 78 total (R2 recount post-P9/P10),
all live targets, P10-owned gate audit -- none targets a death-only
knot) + forced/non-choice RNT branches to pure death terminals 8
(116/46, 176/232, 182/134, 220/42, 241/321, 245/166, 248/294, 303/99;
all choice-free knots with live branches retained) + RNT/combat
branches to non-pure terminals (P1 tallies held: combat51/RNT35) +
END-loss non-terminal recoverable (P3 coded) + victory 1 (350 single).
Notices: 0 coded. No knot matches the B11-234 coded pattern (pure-death
leg + all safe siblings item-gated, single required item) in current
code state, and no knot with choices lacks an ungated live choice.
Candidates checked: 12/70/268 (ungated live siblings 162/256 coded as
danger instead of notices), forced-RNT knots 116/176/182/220/241/245/
248/303 (0 choice legs).
Readability: verify PASS (P2 splits 1/260/286/309 kept).

Section numbers, stat numbers and Ink code templates only. Match patterns
avoid prose (Ink code context + divert targets + P1/P2/P3 markers).
Emitted Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Requires book13/rules.ink post-P3 + wizards (no P5 rules change;
danger/notices section-side only).

Idempotent: knots already containing `// P5:` skip explicit ops; danger
pass skips legs already containing the danger tag.
Fails loudly (exit 1) if any expected pattern is missing, if the
terminal census drifts, or if any gated/forced death leg appears
outside the logged maps.

"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import (explicit_split_pass, report_missing, todo_counts,
                    add_danger, danger_choice_line, danger_choice_re)

HERE = Path(__file__).resolve().parent
BOOK13 = HERE.parent
FULL = BOOK13 / "build" / "full"
CHUNKS = book_paths(BOOK13).chunks

MARKER = "// P5:"

# Bespoke danger map: sid -> death-terminal divert target(s). 3 free-choice
# legs / 3 knots (B12-P5 parity; gated/forced/RNT/combat/victory skips above).
DANGER_MAP = {12: 30, 70: 30, 268: 30}

# Pure death terminals (game_over only) + the single victory terminal.
DEATH_TERMS = [30, 42, 46, 99, 134, 166, 232, 294, 321]
VICTORY_TERM = 350

# Coded-gated have-trap legs to pure death terminals: verified UNmarked.
# Census at P5: 0 (kept empty for parity; scan below fails loud if one appears).
GATED_SKIP = {}

# Forced/non-choice RNT branches to pure death terminals (skipped, unmarked).
FORCED_DEATH = [(116, 46), (176, 232), (182, 134), (220, 42),
                (241, 321), (245, 166), (248, 294), (303, 99)]

# Each op: ("str"|"regex", old, new) exact-once. New carries `// P5:`.
# 0 notices coded at P5 (see docstring triage); empty by verdict, kept for parity.
PATCHES = {}


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B12-P5 shape)."""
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
                              draft_hint="run draft.py --book 13 first")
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
    # Gated have-trap skips verified unmarked (B12 parity; map empty at P5).
    for sid, tgt in GATED_SKIP.items():
        if sid in tables and re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
            errors.append(f"sect{sid} gated skip leg ->sect{tgt} wrongly danger-marked")
    # Terminal census verify: 9 pure death (game_over only) + 350 victory.
    for sid in DEATH_TERMS:
        k = tables.get(sid, "")
        if (not re.search(r"->\s*game_over", k)
                or re.search(r"->\s*sect\d+", k)
                or re.search(r"(?m)^\s*\+ ", k)):
            errors.append(f"sect{sid} pure-death terminal structure changed")
    k350 = tables.get(VICTORY_TERM, "")
    if (not re.search(r"->\s*END\b", k350)
            or re.search(r"->\s*game_over", k350)
            or re.search(r"->\s*sect\d+", k350)
            or re.search(r"(?m)^\s*\+ ", k350)):
        errors.append("sect350 victory terminal structure changed")
    # Census scan (line-based; comment lines excluded): every divert to a
    # pure death terminal must be a logged danger leg (choice, ungated),
    # a logged forced RNT branch (non-choice), or nothing else.
    want_choice = {(sid, t) for sid, tr in DANGER_MAP.items()
                   for t in (tr if isinstance(tr, list) else [tr])}
    want_forced = set(FORCED_DEATH)
    got_choice, got_forced = set(), set()
    for sid, k in tables.items():
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("//"):
                continue
            for m in re.finditer(r"->\s*sect(\d+)", s):
                t = int(m.group(1))
                if t not in DEATH_TERMS:
                    continue
                if s.startswith("+ "):
                    got_choice.add((sid, t))
                    if re.match(r"\+\s*\{", s):
                        errors.append(f"sect{sid} gated choice leg ->sect{t} (census drift, P10-owned)")
                else:
                    got_forced.add((sid, t))
    if got_choice != want_choice:
        errors.append(f"death choice-leg census drift: got {sorted(got_choice)} want {sorted(want_choice)}")
    if got_forced != want_forced:
        errors.append(f"forced death-leg census drift: got {sorted(got_forced)} want {sorted(want_forced)}")
    # No-divert-change audit: danger sids keep original fan-out.
    expect_divs = {12: [30, 162, 256], 70: [30, 162], 268: [30, 162]}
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
