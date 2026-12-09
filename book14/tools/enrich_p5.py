#!/usr/bin/env python3
"""P5 danger/notices for Book 14 (idempotent).

Danger: 2 free-choice death legs / 2 knots (0 divert, B13-P5 code-state
parity): ungated choice -> pure death terminal (85->153, 328->15).
85->153 note: safe siblings are discipline-gated at P2 (Assimilance+
Guardian, KaiAlchemy), death leg declinable-ungated, coded as-is.
Terminals 14 verified: 13 pure death (15/16/71/137/153/161/187/216/
253/275/289/311/341: 0 choices, 0 sect diverts, game_over only) +
sect350 victory (-> END).
Death-only closure (full-graph scan): the 13 death terminals only -- 0
coded death intermediates, 0 choice legs to non-terminal death-only
knots, 0 self-loop/stay 2-cycles into death-only sets (self-loops
sects2/8 are live).
Skips logged: gated-coded legs to pure death terminals 0 (gated choice
legs 23 total at P5 stage (superseded by P10 gates87), all live targets, P10-owned gate audit -- none targets
a death-only knot) + forced/non-choice RNT branches to pure death
terminals 12 (53/289, 75/161, 97/216, 136/16, 147/275, 164/253,
212/311, 238/187, 248/341, 269/71, 277/253, 312/289; all choice-free
knots with live branches retained) + RNT/combat branches to non-pure
terminals (P1 tallies held: combat41/RNT48) + END-loss non-terminal
recoverable (P2/P3 coded) + victory 1 (350 single) + notice leg
239/137 (coded as notice, not danger, below).
Notices: 1 coded. Sect239 matches the B11-234 coded pattern (ungated
pure-death leg 137 + sole safe sibling item-gated by single
possession gate Vashna/Helshezag ->61 at P5 stage (widened at P11 to
the full source 3-item OR group incl. Statuette of Slutar in
enrich_p10; the entry warning below names all three items from P11,
0 divert, B11/B9 parity). Candidates checked: 85 (safe siblings
gated by 2 distinct discipline gates, not single item -> danger
coded instead), 328 (ungated live siblings 134/241 -> danger coded
instead), forced-RNT knots 53/75/97/136/147/164/212/238/248/269/277/
312 (0 choice legs). Deviation from B13 P5: B13 had 0 notices and
every choice knot kept an ungated live choice; B14 sects85/239 lack
an ungated live choice (P2-coded gates) and sects69/108 are
gated-only by complementary END legs (both live, no death leg).
Readability: verify PASS (P2 split sect1 kept).

Section numbers, stat numbers and Ink code templates only. Match patterns
avoid prose (Ink code context + divert targets + P1/P2/P3 markers).
Emitted Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Requires book14/rules.ink post-P3 + wizards (no P5 rules change;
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
BOOK14 = HERE.parent
FULL = BOOK14 / "build" / "full"
CHUNKS = book_paths(BOOK14).chunks

MARKER = "// P5:"

# Bespoke danger map: sid -> death-terminal divert target(s). 2 free-choice
# legs / 2 knots (B13-P5 parity; gated/forced/RNT/combat/victory skips above;
# notice leg 239/137 excluded, B11-234 parity).
DANGER_MAP = {85: 153, 328: 15}

# Pure death terminals (game_over only) + the single victory terminal.
DEATH_TERMS = [15, 16, 71, 137, 153, 161, 187, 216, 253, 275, 289, 311, 341]
VICTORY_TERM = 350

# Coded-gated legs to pure death terminals: verified UNmarked.
# Census at P5: 0 (scan below fails loud if one appears).
GATED_SKIP = {}

# Forced/non-choice RNT branches to pure death terminals (skipped, unmarked).
FORCED_DEATH = [(53, 289), (75, 161), (97, 216), (136, 16),
                (147, 275), (164, 253), (212, 311), (238, 187),
                (248, 341), (269, 71), (277, 253), (312, 289)]

# Notice leg (ungated pure-death choice, sole safe sibling item-gated):
# coded as entry notice, NOT danger (B11-234/B9-210 parity).
NOTICE_MAP = {239: 137}
WARN_VASHNA = ("**Warning: without the Dagger of Vashna or Helshezag, "
               "or the Statuette of Slutar, you die.**")

# Each op: ("str"|"regex", old, new) exact-once. New carries `// P5:`.
PATCHES = {
    239: [("str",
           "+ {(b14_has_vashna == 1 or b14_has_helshezag == 1)} [The Dagger of Vashna, or Helshezag.] **The Dagger of Vashna, or Helshezag.** -> sect61",
           "// P5: entry notice (Vashna/Helshezag/Slutar required, 0 divert)\n"
           + WARN_VASHNA + "\n"
           + "+ {(b14_has_vashna == 1 or b14_has_helshezag == 1)} [The Dagger of Vashna, or Helshezag.] **The Dagger of Vashna, or Helshezag.** -> sect61")],
}


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (B13-P5 shape)."""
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
    # Phase A: explicit PATCHES (notices; 1 coded at P5, sect239).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P5 marker (bug)",
                              draft_hint="run draft.py --book 14 first")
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
    # Notices verify (0 divert: targets preserved; notice leg unmarked).
    if WARN_VASHNA not in tables.get(239, ""):
        errors.append("sect239 entry notice missing")
    if "-> sect61" not in tables.get(239, "") or "-> sect137" not in tables.get(239, ""):
        errors.append("sect239 divert targets 61/137 missing")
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
    # Terminal census verify: 13 pure death (game_over only) + 350 victory.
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
    # No other no-divert terminals (14 terminals total held).
    for sid, k in tables.items():
        if sid in DEATH_TERMS or sid == VICTORY_TERM:
            continue
        if not _sect_divs(k):
            errors.append(f"sect{sid} unexpected no-divert knot (terminal census drift)")
    # Census scan (line-based; comment lines excluded): every divert to a
    # pure death terminal must be a logged danger leg (choice, ungated),
    # the logged notice leg (choice, ungated), a logged forced RNT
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
    # No-divert-change audit: danger+notice sids keep original fan-out.
    expect_divs = {85: [324, 74, 153], 239: [61, 137], 328: [134, 241, 15]}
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
