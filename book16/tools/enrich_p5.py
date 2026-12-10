#!/usr/bin/env python3
"""P5 danger/notices for Book 16 (idempotent).

Danger: 1 free-choice death leg / 1 knot (0 divert): ungated choice ->
pure death terminal (235->141).
235->141 note: safe sibling 110 is ungated live; the death leg is
declinable-ungated and stays coded as-is (B15 sect209 precedent,
judgment call logged in decisions.log p5-danger).
Terminals 8 verified: 7 pure death (43/96/134/141/160/313/322: 0 choices,
0 sect diverts, game_over only) + sect350 victory (-> END).
Death-only closure (full-graph scan): the 7 death terminals only -- 0
coded death intermediates, 0 choice legs to non-terminal death-only
knots, 0 all-choice-to-death knots, 0 self-loop/2-cycle traps into the
death set (self-loops 0).
Skips logged: gated-coded legs to pure death terminals 0 (gated choice
legs 37 total at P5 stage, all live targets or take legs with no divert,
P10-owned gate audit -- none targets a death-only knot) + forced/
non-choice RNT branches to pure death terminals 10 (37/134, 74/43,
86/96, 143/322, 150/322, 177/134, 186/96, 237/96, 246/313, 331/160; all
choice-free knots with live branches retained except sect246, whose
2 branches are 313 death + 350 victory) + forced RNT branch to the
victory terminal 1 (246/350) + victory 350 single + RNT/combat
branches to non-pure terminals (P1 tallies held: combat36/RNT37).
Notices: 0 coded (B13/B15 precedent: no candidate passes the
single-item test, none invented). Candidates checked: 235 (ungated
pure-death leg 141 + ungated live sibling 110 -> danger coded
instead), forced-RNT knots 37/74/86/143/150/177/186/237/246/331 (0
choice legs, live RNT branches retained; sect246 branches to death +
victory only).
Readability: verify PASS (P2 split sect105 kept).

Section numbers, stat numbers and Ink code templates only. Match patterns
avoid prose (Ink code context + divert targets + P1/P2/P3 markers).
Emitted Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Requires book16/rules.ink post-P3 + wizards (no P5 rules change;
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
BOOK16 = HERE.parent
FULL = BOOK16 / "build" / "full"
CHUNKS = book_paths(BOOK16).chunks

MARKER = "// P5:"

# Bespoke danger map: sid -> death-terminal divert target(s). 1 free-choice
# leg / 1 knot (ungated; gated/forced/RNT/combat/victory skips above;
# 0 notice legs at P5, B13/B15 precedent).
DANGER_MAP = {235: 141}

# Pure death terminals (game_over only) + the single victory terminal.
DEATH_TERMS = [43, 96, 134, 141, 160, 313, 322]
VICTORY_TERM = 350

# Coded-gated legs to pure death terminals: verified UNmarked.
# Census at P5: 0 (scan below fails loud if one appears).
GATED_SKIP = {}

# Forced/non-choice RNT branches to pure death terminals (skipped, unmarked).
FORCED_DEATH = [(37, 134), (74, 43), (86, 96), (143, 322), (150, 322),
                (177, 134), (186, 96), (237, 96), (246, 313), (331, 160)]

# Notice legs (ungated pure-death choice, sole safe sibling gated by a
# single possession/item gate): none at P5 (candidates in docstring all
# fail the single-item test; B13/B15 0-notice precedent, none invented).
NOTICE_MAP = {}

# Each op: ("str"|"regex", old, new) exact-once. New carries `// P5:`.
# 0 notices coded at P5, so no explicit ops (danger pass below only).
PATCHES = {}


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B15-P5 shape)."""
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


def _sect_divs(knot):
    divs = []
    for ln in knot.splitlines():
        s = ln.strip()
        if s.startswith("//"):
            continue
        divs += [int(m.group(1)) for m in re.finditer(r"->\s*sect(\d+)", s)]
    return divs


def main():
    errors = []
    # Phase A: explicit PATCHES (notices; 0 coded at P5, B13/B15 precedent).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P5 marker (bug)",
                              draft_hint="run draft.py --book 16 first")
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
    # Notices verify (0 coded: notice map empty, no leg danger-marked
    # as a notice; danger-mapped legs are the only death choice legs).
    for sid, tgt in NOTICE_MAP.items():
        if re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables.get(sid, "")):
            errors.append(f"sect{sid} notice leg ->sect{tgt} wrongly danger-marked")
    # Danger verify (per-leg, divert preserved).
    for sid, tgt_raw in DANGER_MAP.items():
        tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
        for tgt in tgts:
            if sid in tables and f"-> sect{tgt}" not in tables[sid]:
                errors.append(f"sect{sid} danger divert {tgt} missing")
            elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
                errors.append(f"sect{sid} danger suffix ->sect{tgt} missing")
    # Gated have-trap skips verified unmarked (map empty at P5).
    for sid, tgt in GATED_SKIP.items():
        if sid in tables and re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
            errors.append(f"sect{sid} gated skip leg ->sect{tgt} wrongly danger-marked")
    # Terminal census verify: 7 pure death (game_over only) + 350 victory.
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
    # No other no-divert terminals (8 terminals total held).
    for sid, k in tables.items():
        if sid in DEATH_TERMS or sid == VICTORY_TERM:
            continue
        if not _sect_divs(k):
            errors.append(f"sect{sid} unexpected no-divert knot (terminal census drift)")
    # Census scan (line-based; comment lines excluded): every divert to a
    # pure death terminal must be a logged danger leg (choice, ungated),
    # a logged notice leg (choice, ungated), a logged forced RNT
    # branch (non-choice), or nothing else. Gated choice legs -> death 0.
    want_choice = {(sid, t) for sid, tr in DANGER_MAP.items()
                   for t in (tr if isinstance(tr, list) else [tr])}
    want_choice |= set(NOTICE_MAP.items())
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
    # Death-only closure scan: no non-terminal knot whose sect exits all
    # land in the pure-death set (iterative), no choice-only-to-death
    # knot, no self-loop/2-cycle trap into the death set.
    death_set = set(DEATH_TERMS)
    closure = set(death_set)
    changed = True
    while changed:
        changed = False
        for sid, k in tables.items():
            if sid in closure or sid == VICTORY_TERM:
                continue
            divs = _sect_divs(k)
            if divs and all(d in closure for d in divs):
                closure.add(sid)
                changed = True
    if closure != death_set:
        errors.append(f"death-only closure drift: extra {sorted(closure - death_set)}")
    for sid, k in tables.items():
        if sid in death_set or sid == VICTORY_TERM:
            continue
        ch_tgts = []
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+ "):
                ch_tgts += [int(m.group(1)) for m in re.finditer(r"->\s*sect(\d+)", s)]
        if ch_tgts and all(t in death_set for t in ch_tgts):
            errors.append(f"sect{sid} all-choice-to-death knot (census drift)")
    div_map = {sid: set(_sect_divs(k)) for sid, k in tables.items()}
    for sid, divs in div_map.items():
        if sid in death_set or sid == VICTORY_TERM:
            continue
        if divs and all(d in death_set or d == sid for d in divs) and sid in divs:
            errors.append(f"sect{sid} self-loop into death set (census drift)")
        for t in divs:
            if t in div_map and sid in div_map[t] and t != sid:
                both = divs | div_map[t]
                if both and all(d in death_set or d in (sid, t) for d in both):
                    errors.append(f"sect{sid}/sect{t} 2-cycle into death set (census drift)")
    # No-divert-change audit: danger sids keep original fan-out.
    expect_divs = {235: [110, 141]}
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
                    errors.append(f"sect{sid} label exceeds 85 (len {len(m.group(1))})")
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
