#!/usr/bin/env python3
"""P15 RNT presentation verify (20/20) + loud sweep for Book 9.

Presentation-only verify (B8-P15 parity): 20 RNT stakes via code
thresholds/diverts (numbers only, no prose) + silent-boring vs
loud-interesting + END/arrow loud.

Silent-boring 17 (pure range + turn-to, no You-pick, silent comment,
divert only): 8/38/91/92/95/99/137/141/215/216/229/230/231/286/300/
314/347. Loud-interesting 3 (You-pick kept + outcome loud): 72 cost
(0=10+2, Lost roll END), 201 steal (roll201->b9_stolen_roll, Stolen
loud, order-simplified deferred), 239 dagger-throw (You-pick +
threshold branches). State changes stay loud (72 cost, 91 halve,
arrow erases), navigation silent.

Arrow knots 8 (0-safe + Fired loud): 12/22/99/171/183/184/216/229
(P1/P2/P9/P14 owned; P15 verifies, no auto-patch).

Global loud sweep: every lw_end/gold/meals/Lune change has value
feedback within range; every Special/pack take/consume/drop/steal
loud; labels <=85, no sect numbers, distinct per knot.

Danger 5 + notices 3 preserved (P5/P9).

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
BOOK09 = HERE.parent
FULL = BOOK09 / "build" / "full"
CHUNKS = book_paths(BOOK09).chunks

MARKER = "// P15:"

PATCHES = {}

RNT_EXPECT = {
    8: (["roll <= 3"], [36, 119, 260]),
    38: (["roll <= 4"], [317, 138]),
    72: ([], [312]),
    91: (["roll <= 4"], [73, 246]),
    92: (["roll <= 4"], [293, 257]),
    95: (["roll <= 3", "roll <= 8"], [125, 309, 238]),
    99: (["roll <= 6"], [70, 198]),
    137: (["roll <= 3"], [182, 236]),
    141: (["roll <= 3", "roll <= 7"], [4, 289, 114]),
    201: ([], [62, 334]),
    215: (["roll <= 6"], [287, 117]),
    216: (["roll <= 7"], [9, 310]),
    229: (["roll <= 5"], [330, 107]),
    230: (["roll <= 6"], [89, 297]),
    231: (["roll <= 1", "roll <= 6"], [195, 332, 81]),
    239: (["roll <= 4"], [20, 350]),
    286: (["roll <= 5"], [112, 270]),
    300: (["roll <= 4"], [58, 137]),
    314: (["roll314 <= 3"], [183, 244, 293, 257]),
    347: (["roll <= 6"], [36, 260, 119]),
}

BORING17 = [8, 38, 91, 92, 95, 99, 137, 141, 215, 216, 229, 230, 231,
            286, 300, 314, 347]
LOUD3 = [72, 201, 239]
ARROW8 = (12, 22, 99, 171, 183, 184, 216, 229)


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P15 marker (bug)",
                              draft_hint="run draft.py --book 09 first")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # RNT verify: 20 knots, 1 roll + thresholds/diverts + END audit.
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
        if sid == 72 and n_end != 1:
            errors.append(f"sect72 lw_end changes {n_end} (want 1x cost roll)")
        elif sid != 72 and n_end != 0:
            errors.append(f"sect{sid} unexpected lw_end change (want 0x, pure nav)")
    # Loud-interesting 3 (You-pick kept, no silent marker).
    for sid in LOUD3:
        k = tables.get(sid, "")
        if "You pick" not in k:
            errors.append(f"sect{sid} You-pick loud missing (interesting should be loud)")
        elif k.count("You pick") != 1:
            errors.append(f"sect{sid} You-pick count {k.count('You pick')} (want 1x)")
        if "// silent RNT" in k:
            errors.append(f"sect{sid} unexpected silent (interesting should be loud)")
    if "Lost {roll} END" not in tables.get(72, ""):
        errors.append("sect72 loud Lost {roll} END missing")
    if "b9_stolen_roll" not in tables.get(201, ""):
        errors.append("sect201 b9_stolen_roll missing")
    if "Stolen:" not in tables.get(201, ""):
        errors.append("sect201 Stolen loud missing")
    # Silent-boring 17 (no You-pick, silent marker).
    for sid in BORING17:
        k = tables.get(sid, "")
        if "You pick" in k:
            errors.append(f"sect{sid} unexpected You pick (boring should be silent)")
        if "// silent RNT" not in k:
            errors.append(f"sect{sid} silent missing (boring should be silent)")
    # Arrow knots verify (0-safe + Fired loud).
    for sid in ARROW8:
        k = tables.get(sid, "")
        if "b9_use_arrow()" not in k:
            errors.append(f"sect{sid} arrow erase missing b9_use_arrow()")
        if "Fired " not in k or "Arrows: {b9_arrows}" not in k:
            errors.append(f"sect{sid} arrow loud missing Fired/Arrows")
    # Global loud sweep: every END loss has value feedback nearby.
    for sid, k in sorted(tables.items()):
        for m in re.finditer(r"~ lw_end = lw_end - ([^\n]+)", k):
            after = k[m.end():m.end() + 500]
            if not re.search(r"Lost |-\d+ END|No Meal", after[:400]):
                errors.append(f"sect{sid} END loss silent ({m.group(0).strip()})")
    # Gold/meal/Lune changes loud.
    for sid, k in sorted(tables.items()):
        for m in re.finditer(r"~ (gold|meals|b9_lune)\s*=\s*[^\n]+", k):
            stmt = m.group(0)
            if re.search(r"=\s*(gold|meals|b9_lune)\b", stmt):
                continue  # pure restore (vet back-nav), loud at stepper
            after = k[m.end():m.end() + 500]
            if not re.search(r"Gold|Meal|Lune|Crown|Foraged|Sustained|Ate |Bought|Paid|Dropped|Gave|Discarded|Stolen|Took ", after[:400]):
                errors.append(f"sect{sid} econ change silent ({stmt.strip()})")
    # Takes/consumes loud (Special/pack VAR flips outside stash/wizard).
    for sid, k in sorted(tables.items()):
        for m in re.finditer(r"~ (b9_has_\w+|b9_\w+|special|pack|weapons)\s*([+\-]?=)[^\n]*", k):
            stmt = m.group(0)
            if any(x in stmt for x in ("b9_stolen_roll", "b9_seen_token",
                                       "b9_knows_", "b9_stashed_", "b9_stripped")):
                continue  # silent flags by design (tokens/stash)
            after = k[m.end():m.end() + 2000]
            if not re.search(r"\*\*|-> (sect|prize|shop|drop|meal|cont)", after[:1800]):
                errors.append(f"sect{sid} state change maybe-silent ({stmt.strip()[:60]})")
                break
    # Danger preserved (5 legs) + notices (210/307/324).
    for sid, tgt in ((55, 211), (108, 340), (272, 340), (278, 44), (288, 211)):
        if sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
            errors.append(f"sect{sid} danger suffix ->sect{tgt} missing (P15 must preserve)")
    for sid, frag in ((210, "without a Psychic Ring or the Dagger of Vashna"),
                      (307, "without the Sommerswerd"),
                      (324, "without the Sommerswerd")):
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
    print(f"p15: explicit patched={sorted(patched)} skipped={sorted(skipped)} verified=20/20 RNT loud3/3 silent17/17")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p15: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
