#!/usr/bin/env python3
"""P1 puzzle-divert enrichment for Book 22 draft (idempotent, stdlib only).

Re-derived for B22 from B22 source maintext/footnotes (Dec 11; see
decisions.log p1-*). Method mirrors book21 enrich_p1 numbered-divert
riddle pattern (B17/B19/B20/B21 precedent); every sect number/stat/target
below is B22-censused from Materials XHTML maintext, never copied
from B21. B21-specific P1 coding (sect251 footnote leg) is NOT carried
over: a full B22 footnote-href scan found no missing-link analogue
(see census below). B21-final combat/RNT coding (temp/immunity/evade
families, RNT bands) is likewise NOT carried over: B22 rules.ink is
still the labelled B21-clone placeholder until the P2 mechanics
rewrite, so GM/carry-over-dependent RNT/combat-mod coding against the
clone helpers would encode placeholder discipline names. P1 scope
here is therefore the graph-completing puzzle transforms only
(parent P1 scope, B21 pattern); combat/RNT census is locked
numerically in qa_config for the later coding passes.

Census (maintext method, reproduced at P1; ingest/draft cross-checked):
- Combat 25 sects, all p.combat-labelled CS/END in source and all
  already draft combat() calls with identical stats (25/25):
  [11,19,67,74,86,89,96,105,106,110,122,131,154,166,169,176,207,208,
  222,224,233,245,269,270,340]; CS30-53 / END28-50. Ingest substring
  signal counts 97 sects for "combat" (full-text keyword, not
  p.combat); the 25 p.combat draft calls are the census.
  Temp/immunity/evade modifier coding deferred (draft TODOs
  preserved verbatim).
- RNT 38 sects == ingest rnt-signal list == source random.htm-link /
  maintext pick-a-number set: 19 draft roll_rnt knots [12,36,37,47,
  100,111,124,128,181,195,202,203,214,219,248,260,263,311,313] union
  24 hand-rnt TODO knots [8,12,37,40,55,63,85,91,128,129,130,142,
  189,202,227,229,237,274,294,305,311,312,314,337] (overlap x5
  [12,37,128,202,311] carry both a draft roll and a hand-rnt TODO;
  14 roll-only + 19 hand-only + 5 overlap = 38). This reconciles
  the P0 draft observation "RNT knots 19" (roll_rnt() calls only,
  qa_full RNT_RE) with the 38-sect source census: the other 19
  hand-only sects have no roll_rnt() call until band coding.
  Band/mod coding deferred pending the new-rules wizard rewrite
  (B21 P1 pattern). Sect214's draft silent partition (roll<=4 ->
  sect107, else -> sect2) already matches source (pick 0-4 ->
  107, 5-9 -> 2) and is left untouched at P1.
- Puzzles 2 sects, numbered-entry pattern (B21 _puzzle form;
  source numbered.htm virtual table: "turn to the section which
  is the same as your answer"): sect2 (Warriors of Nhang count;
  wrong/decline leg ->303 kept) -> Answer80 -> sect80 (sect80
  footnote confirms correct answer for sect2) -> sect15;
  sect107 (heads on the harbour gate of Suhn; wrong/decline leg
  ->158 kept) -> Answer120 -> sect120 (sect120 footnote confirms
  correct answer for sect107) -> sect15 -> sect350. Both entry
  sects are reached only via the sect214 RNT above. Both entry
  sects carry // TODO(1-link-other) over their single wrong leg
  in draft; the correct legs grant/consume nothing at P1 (sect15
  restore-to-original and finale consequences are dest-sect
  prose, mechanics P2). Pre-P1 unreachable [15,80,120,350] all
  resolve via these diverts (80/120 then reach 15, 15 reaches
  350); orphan_allow removed.
- Footnote missing links: NONE in B22 (full-book scan: the only
  footnote sect-hrefs are sect80->2 and sect120->107, the answer
  confirmations -- NOT diverts, not coded, cf. B21 sects23/125
  precedent; ingest edges 531 = 529 maintext choice edges + these
  2 footnote hrefs). No B21-sect251 analogue exists.

Deferred at P1 (TODO markers preserved verbatim; decisions.log
p1-deferred): all combat temp/immunity/evade coding (immunity
x7 sects19/67/74/122/166/169/224, temp-mods x6
sects19/67/74/122/169/224, evade-deferred x4 sects32/112/266/307,
plus any non-TODO special-combat families) -> P2/P5; all RNT
band/mod coding (hand-rnt x24 knots + silent-auto verification
x19 roll knots) -> P2; mech_untodoed deterministic prose sects
138/153/220/267 (allow-listed in qa_config at P1, B21 precedent)
+ sect15/267 mech_nodigit restores -> P2; everything else ->
per-phase.

Idempotent: knots already containing a `// P1:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK22 = HERE.parent
FULL = BOOK22 / "build" / "full"
CHUNKS = book_paths(BOOK22).chunks

MARKER = "// P1:"

PATCHES = {}

# Numbered-entry puzzle diverts (B17/B19/B20/B21 riddle pattern):
# correct-answer choice added, incorrect-or-cannot choice keeps the
# draft wrong leg.
def _puzzle(sid, answer, wrong):
    PATCHES[sid] = [('regex', r'// TODO\(1-link-other\)\n[^\n]*\n-> sect%d\n' % wrong,
                     '// P1: numbered divert coded: Answer %d correct (answer-sect footnote), Incorrect-or-cannot ->%d kept\n'
                     '+ [Answer %d.] **Answer %d.** -> sect%d\n'
                     '+ [Incorrect or cannot answer.] **Incorrect or cannot answer.** -> sect%d\n'
                     % (answer, wrong, answer, answer, answer, wrong))]

_puzzle(2, 80, 303)
_puzzle(107, 120, 158)

def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 22 first")
    if res is None:
        return 1
    patched, skipped = res
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p1: patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p1: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
