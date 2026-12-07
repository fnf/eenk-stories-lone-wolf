#!/usr/bin/env python3
"""P15 RNT presentation verify (27/27) + loud sweep for Book 10.

Presentation-only verify (B9-P15 parity): 27 RNT stakes via code
thresholds/diverts (numbers only, no prose) + silent-boring vs
loud-interesting + END/arrow loud.

Silent-boring 23 (pure range + turn-to, no You-pick, silent comment,
divert only): 11/16/27/44/48/66/70/94/96/103/108/128/144/194/212/
224/234/235/267/284/293/330/332 (94 Solaris auto + Invis+2 mix_skip,
boring turn-to like B9 8/347). Loud-interesting 4 (stakes loud):
166/203/281 cost (You-pick + Lost roll END), 218 Bullseyes loop
(Stakes/Staked/Won loud, 6 rolls, tie-push, double-0 auto-win).
(P1 miscount 22/5 corrected: 94 silent boring, not loud.)
State changes stay loud (166/203/281 costs, 218 stakes, arrow
erases), navigation silent.

Arrow knots 14 (0-safe + Fired loud): 16/44/66/284 RNT (P1) +
36/70/76/96/109/119/131/147/293 single (P9) + 344 2-shot (P9).
(P1/P9 owned; P15 verifies, no auto-patch.)

Global loud sweep: every lw_end/gold/meals/Lune change has value
feedback within range; every Special/pack take/consume/drop/steal
loud; labels <=85, no sect numbers, distinct per knot.

Danger 7 + notices 3 preserved (P5/P9).

Idempotent: explicit PATCHES empty (verify-only); rerun clean.
Fails loudly (exit 1) if missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK10 = HERE.parent
FULL = BOOK10 / "build" / "full"
CHUNKS = book_paths(BOOK10).chunks

MARKER = "// P15:"

PATCHES = {}

RNT_EXPECT = {
    11: (["roll <= 3"], [310, 229]),
    16: (["roll <= 2", "roll <= 5"], [264, 121, 319]),
    27: (["roll <= 3"], [54, 15]),
    44: (["roll <= 2", "roll <= 5"], [264, 121, 319]),
    48: (["roll <= 4"], [304, 289]),
    66: (["roll <= 2", "roll <= 5"], [264, 121, 319]),
    70: (["roll <= 2", "roll <= 7"], [336, 349, 195]),
    94: (["roll <= 6"], [13, 107, 338]),
    96: (["roll <= 7"], [9, 272]),
    103: (["roll <= 6"], [154, 215]),
    108: (["roll <= 1", "roll <= 6"], [91, 283, 153]),
    128: (["roll <= 6"], [95, 233]),
    144: (["roll <= 4"], [59, 259]),
    166: ([], [186]),
    194: (["roll <= 6"], [67, 335]),
    203: ([], [190]),
    212: (["roll <= 4"], [221, 32]),
    218: ([], [29]),
    224: (["roll <= 6"], [265, 43]),
    234: (["roll <= 6"], [312, 178]),
    235: (["roll <= 5"], [182, 279]),
    267: (["roll <= 4"], [208, 33]),
    281: ([], [156]),
    284: (["roll <= 4"], [236, 183]),
    293: (["roll <= 7"], [149, 164]),
    330: (["roll <= 1", "roll <= 7"], [243, 99, 184]),
    332: (["roll <= 6"], [348, 47]),
}

BORING23 = [11, 16, 27, 44, 48, 66, 70, 94, 96, 103, 108, 128, 144,
            194, 212, 224, 234, 235, 267, 284, 293, 330, 332]
LOUD4 = [166, 203, 218, 281]
ARROW14 = (16, 44, 66, 284, 36, 70, 76, 96, 109, 119, 131, 147, 293, 344)


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P15 marker (bug)",
                              draft_hint="run draft.py --book 10 first")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # RNT verify: 27 knots, roll counts + thresholds/diverts + END audit.
    for sid, (thrs, divs) in sorted(RNT_EXPECT.items()):
        if sid not in tables:
            errors.append(f"sect{sid} missing (want RNT)")
            continue
        k = tables[sid]
        want_rolls = 6 if sid == 218 else 1
        if k.count("roll_rnt()") != want_rolls:
            errors.append(f"sect{sid} roll_rnt count {k.count('roll_rnt()')} (want {want_rolls}x)")
        for t in thrs:
            if t not in k:
                errors.append(f"sect{sid} threshold missing '{t}'")
        for d in divs:
            if f"-> sect{d}" not in k:
                errors.append(f"sect{sid} divert {d} missing (no-divert rule)")
        n_end = k.count("~ lw_end = lw_end -")
        if sid in (166, 203, 281) and n_end != 1:
            errors.append(f"sect{sid} lw_end changes {n_end} (want 1x cost roll)")
        elif sid not in (166, 203, 281) and n_end != 0:
            errors.append(f"sect{sid} unexpected lw_end change (want 0x, pure nav/loop)")
    # Loud-interesting: 166/203/281 You-pick + Lost roll; 218 stakes loud.
    for sid in (166, 203, 281):
        k = tables.get(sid, "")
        if "You pick" not in k:
            errors.append(f"sect{sid} You-pick loud missing (interesting should be loud)")
        elif k.count("You pick") != 1:
            errors.append(f"sect{sid} You-pick count {k.count('You pick')} (want 1x)")
        if "// silent RNT" in k:
            errors.append(f"sect{sid} unexpected silent (interesting should be loud)")
        if "Lost {roll} END" not in k:
            errors.append(f"sect{sid} loud Lost {{roll}} END missing")
    k218 = tables.get(218, "")
    if "Stakes:" not in k218 or "Staked" not in k218:
        errors.append("sect218 stakes loud missing")
    if "Double zero! Automatic win" not in k218:
        errors.append("sect218 double-0 auto-win missing")
    # Silent-boring 23 (no You-pick, silent marker).
    for sid in BORING23:
        k = tables.get(sid, "")
        if "You pick" in k:
            errors.append(f"sect{sid} unexpected You pick (boring should be silent)")
        if "// silent RNT" not in k:
            errors.append(f"sect{sid} silent missing (boring should be silent)")
    # Arrow knots verify (0-safe + Fired loud).
    for sid in ARROW14:
        k = tables.get(sid, "")
        if "b10_use_arrow()" not in k:
            errors.append(f"sect{sid} arrow erase missing b10_use_arrow()")
        if sid == 344:
            if "Fired 2 Arrows" not in k or "Fired Arrows" not in k:
                errors.append("sect344 2-shot honest loud missing")
        elif "Fired 1 Arrow. Arrows:" not in k:
            errors.append(f"sect{sid} arrow loud missing Fired 1 Arrow")
    # Global loud sweep: every END loss has value feedback nearby.
    for sid, k in sorted(tables.items()):
        for m in re.finditer(r"~ lw_end = lw_end - ([^\n]+)", k):
            after = k[m.end():m.end() + 500]
            if not re.search(r"Lost |-3 END|No Meal", after[:400]):
                errors.append(f"sect{sid} END loss silent ({m.group(0).strip()})")
    # Gold/meal/Lune/Kika changes loud.
    for sid, k in sorted(tables.items()):
        for m in re.finditer(r"~ (gold|meals|b10_lune|b10_kika)\s*=\s*[^\n]+", k):
            stmt = m.group(0)
            if re.search(r"=\s*(gold|meals|b10_lune|b10_kika)\b", stmt):
                continue  # pure restore (vet back-nav), loud at stepper
            after = k[m.end():m.end() + 500]
            if not re.search(r"Gold|Meal|Lune|Kika|Crown|Foraged|Sustained|Ate |Bought|Paid|Dropped|Gave|Discarded|Stolen|Took |Staked|won \+24|tie, stake|lost stake", after[:400]):
                errors.append(f"sect{sid} econ change silent ({stmt.strip()})")
    # Takes/consumes loud (Special/pack VAR flips outside stash/wizard).
    for sid, k in sorted(tables.items()):
        for m in re.finditer(r"~ (b10_has_\w+|b10_\w+|special|pack|weapons)\s*([+\-]?=)[^\n]*", k):
            stmt = m.group(0)
            if any(x in stmt for x in ("b10_stolen_roll", "b10_seen_token",
                                       "b10_knows_", "b10_stashed_", "b10_stripped",
                                       "b10_win_rounds", "b10_psi_immune",
                                       "b10_unarmed_rounds", "b10_no_shield",
                                       "b10_no_sword", "b10_stornlands",
                                       "b10_alether_active", "double_eloss")):
                continue  # silent flags by design (tokens/combat/stash/routes)
            after = k[m.end():m.end() + 2000]
            if not re.search(r"\*\*|-> (sect|prize|shop|drop|meal|cont)", after[:1800]):
                errors.append(f"sect{sid} state change maybe-silent ({stmt.strip()[:60]})")
                break
    # Danger preserved (7 legs) + notices (71/228/256).
    for sid, tgt in ((114, 189), (190, 63), (190, 347), (221, 207),
                     (246, 343), (316, 63), (316, 347)):
        if sid in tables and f"-> sect{tgt}" not in tables[sid]:
            errors.append(f"sect{sid} danger divert {tgt} missing (P15 must preserve)")
    for sid in (114, 190, 221, 246, 316):
        if "(Danger!)" not in tables.get(sid, ""):
            errors.append(f"sect{sid} danger suffix missing (P15 must preserve)")
    for sid, frag in ((71, "without the Sommerswerd or a Bullwhip"),
                      (228, "without the Sommerswerd or a Bullwhip"),
                      (256, "without a Bullwhip, Firesphere, Torch and Tinderbox, or Lantern")):
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} notice missing '{frag}'")
    # Global label audit (<=85, no sect numbers, distinct per knot).
    for sid, txt in sorted(tables.items()):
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
    report_missing(PATCHES, seen, errors)
    print(f"p15: explicit patched={sorted(patched)} skipped={sorted(skipped)} verified=27/27 RNT loud4/4 silent23/23")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p15: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
