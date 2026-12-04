#!/usr/bin/env python3
"""P15 RNT presentation (Issue #3 follow-up) for Book 8 (idempotent, stdlib only).

Presentation-only: verifies 16 RNT stakes verbatim (ranges via code
thresholds, no prose) + silent-boring vs loud + END/arrow loud. Sweeps
loud for silent RNT state changes if missing (P9 normally provides;
P15 is safety net, no logic/divert change):

- sect18 pre-2 END loss -> Lost 2 END loud before roll (RNT boring silent).
- sect86 cost roll (0=10) -> Lost roll END loud after cost (interesting loud).
- Arrow RNTs 17/28/209/246/310 already Fired-1-Arrow loud via P1/P9;
  P15 verifies (fails loudly if missing, no auto-patch: arrow logic is
  P1/P9 owned; rolls boring silent, Fired kept).

Silent-boring RNT (Dec 4) via draft.is_boring_rnt_choice: 15 boring
silent (pure range + turn-to, no You-pick, silent comment, divert
only), 1 interesting loud (86 single-cost, You-pick kept). 18 pre-2 +
5 arrow Fired loud preserved (state changes stay loud, navigation
silent). No branch END loss in any RNT (verified). No hand_complex
3-roll chains in B8 (shared draft 3-roll stakes fix is no-op here;
verified via detect_flags).

Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + diverts + markers).

Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: loud sweep skips knots already containing the loud line
(bare or guarded form). Fails loudly (exit 1) if missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). CHUNKS book-driven from book.json.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK08 = HERE.parent
FULL = BOOK08 / "build" / "full"
CHUNKS = book_paths(BOOK08).chunks

MARKER = "// P15:"

PATCHES = {}

# Expected RNT code thresholds + diverts (numbers only, no prose).
# 86 is single-cost (no threshold, single divert 191).
RNT_EXPECT = {
    17: (["roll <= 7"], [6, 77]),
    18: (["roll <= 3"], [57, 234]),
    28: (["roll <= 4"], [38, 125]),
    45: (["roll <= 6"], [155, 167]),
    54: (["roll <= 2"], [134, 219]),
    77: (["roll <= 1"], [51, 43]),
    86: ([], [191]),
    102: (["roll <= 5"], [278, 150]),
    117: (["roll <= 4", "roll <= 8"], [154, 40, 251]),
    122: (["roll <= 5"], [115, 334]),
    176: (["roll <= 5"], [115, 334]),
    209: (["roll <= 6"], [162, 303]),
    246: (["roll <= 4", "roll <= 7"], [184, 4, 213]),
    284: (["roll <= 5"], [302, 119]),
    296: (["roll <= 4"], [69, 140]),
    310: (["roll <= 8"], [184, 213]),
}

# Silent-boring RNT (Dec 4) via draft.is_boring_rnt_choice: 15 boring
# silent (pure range + turn-to), 1 interesting loud (86 single-cost).
BORING15 = [17, 18, 28, 45, 54, 77, 102, 117, 122, 176, 209, 246, 284, 296, 310]
LOUD1 = [86]

ARROW_RNTS = (17, 28, 209, 246, 310)


def loud_sweep(errors):
    """Insert missing RNT loud lines (18/86 only; arrows verify-only)."""
    patched, skipped = [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        # 18 pre-2 loud (P9 normally provides; RNT boring silent, Lost kept).
        if 18 in knots:
            knot = knots[18]
            if "Lost 2 END. (END:" in knot:
                skipped.append(18)
            else:
                anchor = "}\n~ temp roll = roll_rnt()\n{ b8_has_disc(AnimalControl) or b8_has_disc(Huntmastery):"
                if knot.count(anchor) != 1:
                    errors.append("sect18 P15 loud anchor found Nx (want 1x)")
                else:
                    loud = ("}\n// P15: loud pre-cost -2 feedback (Issue #3 follow-up; P9 parity)\n"
                            "**Lost 2 END. (END: {lw_end})**\n"
                            "~ temp roll = roll_rnt()\n{ b8_has_disc(AnimalControl) or b8_has_disc(Huntmastery):")
                    knots[18] = knot.replace(anchor, loud, 1)
                    patched.append(18)
                    dirty = True
        # 86 cost-roll loud (P9 normally provides; interesting loud).
        if 86 in knots:
            knot = knots[86]
            if "Lost {roll} END" in knot:
                if 86 not in skipped:
                    skipped.append(86)
            else:
                anchor = "}\n-> sect191"
                if knot.count(anchor) != 1:
                    errors.append("sect86 P15 loud anchor found Nx (want 1x)")
                else:
                    loud = ("}\n// P15: loud cost-roll feedback (Issue #3 follow-up; P9 parity)\n"
                            "**Lost {roll} END. (END: {lw_end})**\n-> sect191")
                    knots[86] = knot.replace(anchor, loud, 1)
                    patched.append(86)
                    dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(p, "".join(out))
    return patched, skipped


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P15 marker (bug)",
                              draft_hint="run draft.py --book 08 first")
    if res is None:
        return 1
    patched, skipped = res
    loud_patched, loud_skipped = loud_sweep(errors)
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # RNT verify: 16 knots, 1 roll + thresholds/diverts + END audit.
    for sid, (thrs, divs) in sorted(RNT_EXPECT.items()):
        if sid not in tables:
            errors.append(f"sect{sid} missing (want RNT)")
            continue
        k = tables[sid]
        if k.count("roll_rnt()") != 1:
            errors.append(f"sect{sid} roll_rnt count {k.count('roll_rnt()')} (want 1x)")
        for t in thrs:
            if t not in k:
                errors.append(f"sect{sid} threshold missing '{t}'")
        for d in divs:
            if f"-> sect{d}" not in k:
                errors.append(f"sect{sid} divert {d} missing (no-divert rule)")
        n_end = k.count("~ lw_end = lw_end -")
        if sid == 18 and n_end != 1:
            errors.append(f"sect18 lw_end changes {n_end} (want 1x pre-2)")
        elif sid == 86 and n_end != 1:
            errors.append(f"sect86 lw_end changes {n_end} (want 1x cost roll)")
        elif sid not in (18, 86) and n_end != 0:
            errors.append(f"sect{sid} unexpected lw_end change (want 0x, pure nav)")
    # Silent-boring RNT (Dec 4): 1 interesting loud (You-pick kept),
    # 15 boring silent (no You-pick, silent comment, divert only).
    for sid in LOUD1:
        k = tables.get(sid, "")
        if "You pick" not in k:
            errors.append(f"sect{sid} You-pick loud missing (interesting should be loud)")
        elif k.count("You pick") != 1:
            errors.append(f"sect{sid} You-pick count {k.count('You pick')} (want 1x)")
        else:
            if k.find("roll_rnt()") > k.find("You pick"):
                errors.append(f"sect{sid} You-pick before roll (want after modifiers)")
        if "// silent RNT" in k:
            errors.append(f"sect{sid} unexpected silent (interesting should be loud)")
    for sid in BORING15:
        k = tables.get(sid, "")
        if "You pick" in k:
            errors.append(f"sect{sid} unexpected You pick (boring should be silent)")
        if "// silent RNT" not in k:
            errors.append(f"sect{sid} silent missing (boring should be silent)")
    # Loud verify: 18/86 END + 5 arrow RNTs (Fired kept, rolls silent).
    if "Lost 2 END. (END:" not in tables.get(18, ""):
        errors.append("sect18 loud Lost 2 END missing (P9/P15)")
    if "Lost {roll} END" not in tables.get(86, ""):
        errors.append("sect86 loud Lost {roll} END missing (P9/P15)")
    for sid in ARROW_RNTS:
        k = tables.get(sid, "")
        if "b8_use_arrow()" not in k:
            errors.append(f"sect{sid} arrow erase missing b8_use_arrow()")
        if "Fired 1 Arrow. Arrows:" not in k:
            errors.append(f"sect{sid} arrow loud missing Fired 1 Arrow")
    # Danger preserved (9 legs) + notices (211/258/283).
    for sid, tgt in ((31, 237), (132, 263), (142, 21), (211, 75), (216, 21), (258, 75), (283, 165), (337, 200), (344, 21)):
        if sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
            errors.append(f"sect{sid} danger suffix ->sect{tgt} missing (P15 must preserve)")
    for sid, frag in ((211, "hand weapons cannot harm"), (283, "calling to the dwarf is fatal"), (258, "hand weapons cannot harm the Helghast")):
        if sid in tables and frag not in tables[sid]:
            errors.append(f"sect{sid} notice missing '{frag}'")
    # Label audit for RNT sids (no new choices added; existing labels intact).
    for sid in sorted(RNT_EXPECT):
        txt = tables.get(sid, "")
        if not txt:
            continue
        labs = []
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+ ") and "[" in s and "->" in s:
                mm = re.search(r"\[([^\]]*)\]", s)
                if mm:
                    if mm.group(1) != "Continue.":
                        labs.append(mm.group(1))
                    if len(mm.group(1)) > 85:
                        errors.append(f"sect{sid} label exceeds 85: {mm.group(1)[:60]}...")
                    if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", mm.group(1)):
                        errors.append(f"sect{sid} label has digits: {mm.group(1)[:60]}")
        if len(labs) != len(set(labs)):
            errors.append(f"sect{sid} duplicate nav labels: {labs}")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p15: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p15: loud patched={sorted(loud_patched)} skipped={sorted(loud_skipped)} verified=16/16 RNT loud1/1 silent15/15")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p15: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(main())
