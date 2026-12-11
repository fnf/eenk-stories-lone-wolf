#!/usr/bin/env python3
"""P1 puzzle-divert enrichment for Book 23 draft (idempotent, stdlib only).

Re-derived for B23 from B23 source maintext/footnotes (Dec 11; see
decisions.log p1-*). Method mirrors book22 enrich_p1 numbered-divert
pattern (B17/B19/B20/B21/B22 precedent); every sect number/stat/target
below is B23-censused from Materials XHTML maintext, never copied
from B22. B22-specific P1 coding (and any B21 sect251-style footnote
leg) is NOT carried over: a full B23 footnote-href scan found only
the three answer confirmations plus two narrative cross-references
(see census below), no missing-link analogue. B22-final combat/RNT
coding (temp/immunity/evade families, RNT bands) is likewise NOT
carried over: B23 rules.ink is still the labelled B22-clone
placeholder until the P2 mechanics rewrite, so RNT/combat-mod coding
against the clone helpers would encode placeholder discipline names
and the B22 single-pouch economy (B23 ruling B is a Lune-unit pouch,
decisions p0-rulings). P1 scope here is therefore the
graph-completing puzzle transforms only (parent P1 scope, B22
pattern); combat/RNT census is locked numerically in qa_config for
the later coding passes.

Census (maintext method, reproduced at P1; ingest/draft cross-checked):
- Combat 17 sects, all p.combat-labelled CS/END in source and all
  already draft combat() calls with identical stats (17/17):
  [10,25,34,60,83,103,107,128,159,203,216,217,244,254,275,284,301];
  CS24-54 / END20-50. Ingest substring signal counts 108 sects for
  "combat" (full-text keyword, not p.combat); the 17 p.combat draft
  calls are the census. Temp/immunity/evade modifier coding deferred
  (draft TODOs preserved verbatim).
- RNT 40 sects == ingest rnt-signal list == source random.htm-link /
  maintext pick-a-number set: 17 draft roll_rnt knots
  [20,98,106,117,122,124,179,189,201,235,238,239,289,313,314,315,330]
  union 28 hand-rnt TODO knots [28,40,51,66,70,72,76,100,102,109,112,
  114,117,119,122,175,182,197,199,204,206,209,210,239,290,314,326,330]
  (overlap x5 [117,122,239,314,330] carry both a draft roll and a
  hand-rnt TODO; 12 roll-only + 23 hand-only + 5 overlap = 40). This
  reconciles the P0 draft observation "RNT knots 17" (roll_rnt()
  calls only, qa_full expect-rnt) with the 40-sect source census:
  the other 23 hand-only sects have no roll_rnt() call until band
  coding. Band/mod coding deferred pending the new-rules wizard
  rewrite at P2 (B22 P1 pattern); no B23 entry sect is reached via
  an RNT partition coded at P1 (entries are reached by ordinary
  maintext legs, verified at census).
- Puzzles 3 sects, numbered-entry pattern (B22 _puzzle form;
  source numbered.htm virtual table via p.puzzle in each entry:
  "turn to the section which is the same as your answer"):
  sect113 (three-digit tumbler; wrong/decline leg ->203 kept) ->
  Answer240 -> sect240 (sect240 footnote confirms correct answer
  for sect113) -> sect150 -> sect169;
  sect178 (two-digit cylinder; wrong/decline leg ->258 kept) ->
  Answer75 -> sect75 (sect75 footnote confirms correct answer for
  sect178) -> sect198 -> sects23/188/232;
  sect306 (three-digit tumbler; wrong/decline leg ->275 kept) ->
  Answer211 -> sect211 (sect211 footnote confirms correct answer
  for sect306) -> sect169. The sect306 third clue digit (additional
  discs on reaching Superior rank, value 1) is a printed clue, NOT
  a gate: no rank/disc precondition is coded on the correct leg at
  P1 (or later; the leg is an ordinary answer entry). Each entry
  sect carries // TODO(1-link-other) over its single wrong leg in
  draft (sects113/178 also carry an unrelated mech TODO above it,
  preserved); the correct legs grant/consume nothing at P1
  (dest-sect consequences -- confiscation recovery at sect211,
  scroll record at sect75 -- are dest prose, mechanics P2).
  Pre-P1 unreachable [23,75,150,188,198,211,232,240] all resolve
  via these diverts; orphan_allow removed (post-P1 indegree-0 [1]).
- Footnote missing links: NONE in B23 (full-book footnote-href
  scan: sect240->113, sect75->178, sect211->306 are the answer
  confirmations -- NOT diverts, not coded, cf. B22 sects80/120
  precedent; sect320->256/111 and sect323->170 are narrative
  cross-references in footnotes, NOT legs, not coded; ingest edges
  527 = 521 maintext choice edges + these 6 footnote hrefs). No
  sect251-style analogue exists.
- Images (draft-observed at P1, for the P4 media census): 20 ill
  placements / 20 distinct ill1-20 in draft (sects10/34/46/60/83/90/
  100/139/148/165/177/203/220/254/256/282/295/300/310/342, no small*
  placements in draft; source small-image placements are a P4
  census item, see decisions p1-deferred).

Deferred at P1 (TODO markers preserved verbatim; decisions.log
p1-deferred): all RNT band/mod coding -> P2; all combat
temp/immunity/evade coding -> P2 basics / P5 specials; Sentinel
rank gates + discipline/item/bow gates audit -> P2 (non-TODO gate
audit -> P5); confiscation asterisk family, three-currency
Lune-unit pouch, takes/erases, meals, deterministic losses/restores
-> P2; variable veteran wizard + curing cap -> P3; media56
placement -> P4. Mech_untodoed deterministic prose sects
9/57/124/223 (allow-listed in qa_config at P1, B22 precedent) +
sect57 mech_nodigit overlap -> P2; everything else -> per-phase.

Idempotent: knots already containing a `// P1:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK23 = HERE.parent
FULL = BOOK23 / "build" / "full"
CHUNKS = book_paths(BOOK23).chunks

MARKER = "// P1:"

PATCHES = {}

# Numbered-entry puzzle diverts (B17/B19/B20/B21/B22 riddle pattern):
# correct-answer choice added, incorrect-or-cannot choice keeps the
# draft wrong leg.
def _puzzle(sid, answer, wrong):
    PATCHES[sid] = [('regex', r'// TODO\(1-link-other\)\n[^\n]*\n-> sect%d\n' % wrong,
                     '// P1: numbered divert coded: Answer %d correct (answer-sect footnote), Incorrect-or-cannot ->%d kept\n'
                     '+ [Answer %d.] **Answer %d.** -> sect%d\n'
                     '+ [Incorrect or cannot answer.] **Incorrect or cannot answer.** -> sect%d\n'
                     % (answer, wrong, answer, answer, answer, wrong))]

_puzzle(113, 240, 203)
_puzzle(178, 75, 258)
_puzzle(306, 211, 275)

def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 23 first")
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
