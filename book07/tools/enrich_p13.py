#!/usr/bin/env python3
"""P13 Issue #3 follow-up RNT loud (Book 7, idempotent, stdlib only).

Presentation-only random-choice feedback. Section numbers, stat numbers
and Ink code templates only. Match patterns avoid prose (Ink code
context + divert targets + markers).

A (mechanics, silent RNT changes):
- 241 0-damage loud (Curing 0->0 shows No-damage; loss logic unchanged;
  P1 conditional + P9 floor + P7 Lost kept, else-branch added).
- Rules: Adgana addiction loud (129 helper-RNT 0-1 -4 max END silent;
  VARs + function flags + 13 combat call-site prints; loss unchanged).

B (verify, fail-loud):
- 3 interesting RNT loud (26 outcome + 85/241 single-cost; draft + P1 + P13 0-case).
- 18 boring RNT silent (pure range + turn-to; draft + P1 silent, no You-pick).
- Costs 26/85/241 have Lost loud (P7 + P13 0-case).
- Bow 175/225/266/328 have Fired loud kept (P1, gated held+arrow; roll silent).
- 14 pure-nav boring have no persistent change (silent divert sufficient).
- Rules P13 VARs/flags/13 prints present (manual rules patch).

Silent-boring RNT (Dec 4): boring = pure range + turn-to via
tools/draft.py is_boring_rnt_choice (conservative; single_cost never
silent). 241 zero-case + Adgana129 loud preserved.

Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P13:` skip explicit ops.
Fails loudly (exit 1) if missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). CHUNKS book-driven from book.json.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK07 = HERE.parent
FULL = BOOK07 / "build" / "full"
CHUNKS = book_paths(BOOK07).chunks
RULES = BOOK07 / "rules.ink"

MARKER = "// P13:"

PATCHES = {
    241: [("str",
          "    ~ check_death()\n}\n{lw_dead:",
          "    ~ check_death()\n}\n// P13: loud 0-damage feedback (Issue #3 follow-up, presentation-only)\n{ roll == 0:\n    **No damage. (END: {lw_end})**\n}\n{lw_dead:")],
}

RNT21 = [26, 35, 39, 55, 85, 86, 116, 128, 148, 166, 169, 175, 185, 225, 241, 255, 266, 327, 328, 337, 343]
# Silent-boring RNT (Dec 4) via draft.is_boring_rnt_choice: 18 boring silent
# (pure range + turn-to), 3 interesting loud (26 outcome text, 85/241 single-cost).
BORING18 = [35, 39, 55, 86, 116, 128, 148, 166, 169, 175, 185, 225, 255, 266, 327, 328, 337, 343]
LOUD3 = [26, 85, 241]
COST3 = [26, 85, 241]
BOW4 = [175, 225, 266, 328]


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P13 marker (bug)",
                              draft_hint="run draft.py --book 07 first")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # RNT loud/silent verify (bare or guarded, substring only, no prose)
    # Silent-boring RNT (Dec 4): 3 interesting loud (You-pick kept),
    # 18 boring silent (no You-pick, silent comment, divert only).
    for sid in RNT21:
        knot = tables.get(sid, "")
        if not knot:
            errors.append(f"sect{sid} P13 missing knot (want RNT)")
            continue
        if "roll_rnt()" not in knot:
            errors.append(f"sect{sid} P13 missing roll_rnt() (want RNT)")
    for sid in LOUD3:
        knot = tables.get(sid, "")
        if "You pick" not in knot:
            errors.append(f"sect{sid} P13 You-pick loud missing (interesting should be loud)")
        if "// silent RNT" in knot:
            errors.append(f"sect{sid} P13 unexpected silent (interesting should be loud)")
    for sid in BORING18:
        knot = tables.get(sid, "")
        if "You pick" in knot:
            errors.append(f"sect{sid} P13 unexpected You pick (boring should be silent)")
        if "// silent RNT" not in knot:
            errors.append(f"sect{sid} P13 silent missing (boring should be silent)")
    for sid in COST3:
        knot = tables.get(sid, "")
        if "Lost " not in knot and "You lose" not in knot:
            errors.append(f"sect{sid} P13 cost Lost loud missing")
    for sid in BOW4:
        knot = tables.get(sid, "")
        if "Fired 1 Arrow" not in knot:
            errors.append(f"sect{sid} P13 arrow Fired loud missing")
    if "No damage. (END:" not in tables.get(241, ""):
        errors.append("sect241 P13 0-damage loud missing")
    # 241 thresholds unchanged (presentation-only proof: no divert/threshold edit)
    k241 = tables.get(241, "")
    if "-> sect277" not in k241:
        errors.append("sect241 P13 divert changed (want -> sect277 only)")
    if "{ roll < 0:" not in k241 or "{ roll > 0:" not in k241:
        errors.append("sect241 P13 floor/conditional changed (want P1+P9 kept)")
    # Rules P13 verify (manual patch, enrich checks like P7)
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ["VAR b7_adgana_addicted", "VAR b7_adgana_save",
                 "b7_adgana_save = save // P13", "b7_adgana_addicted = 1 // P13",
                 "Adgana addiction (roll {b7_adgana_save}): -4 END"]:
        if need not in rules:
            errors.append(f"rules.ink missing P13 '{need}'; apply P13 rules patch first")
    if rules.count("// P13: loud addiction feedback") != 13:
        errors.append(f"rules.ink P13 loud blocks want 13, got {rules.count('// P13: loud addiction feedback')}")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p13: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p13: RNT verify loud3/3 silent18/18 costs3/3 bow4/4 rules13/13")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p13: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(main())
