#!/usr/bin/env python3
"""P1 puzzle-divert enrichment for Book 24 draft (idempotent, stdlib only).

Re-derived for B24 from B24 source maintext/footnotes (Dec 11; see
decisions.log p1-*). Method mirrors book23 enrich_p1 numbered-divert
pattern (B17/B19/B20/B21/B22/B23 precedent); every sect number/stat/
target below is B24-censused from Materials XHTML maintext, never
copied from B23. B23-specific P1 coding (sects113/178/306 puzzles,
sects320/323 narrative footnote cross-refs) is NOT carried over: a
full B24 footnote scan found its own three answer confirmations
plus four cf.-174 narrative cross-references (see census below), no
B23 sect251-style missing-link analogue. B23-final combat/RNT
coding (Karvas temps, immunity families, Lune pouch) is likewise
NOT carried over: B24 rules.ink is still the labelled B23-clone
placeholder until the P2 mechanics rewrite, so RNT/combat-mod
coding against the clone helpers would encode placeholder/veteran
economy that ruling B (Gold Crowns cap50, NOT B23 Lune-unit pouch,
decisions p0-rulings) supersedes. P1 scope here is therefore the
graph-completing puzzle transforms only (parent P1 scope, B23
pattern); combat/RNT census is locked numerically in qa_config
for the later coding passes. rules.ink is unchanged at P1 (B23
precedent: puzzle diverts are draft-chunk transforms, no rules
helpers needed; mechanics rewrite is P2-owned).

Census (maintext method, reproduced at P1; ingest/draft
cross-checked):
- Combat 36 sects, all p.combat-labelled CS/END in source and all
  already draft combat() calls with identical sects/stats (36/36):
  [4,9,24,29,31,52,53,68,73,75,80,84,92,101,126,136,138,154,160,
  161,182,185,196,206,211,217,223,245,264,265,277,282,299,304,312,
  317]; CS19-58 / END18-46. Ingest substring signal counts 94 sects
  for "combat" (full-text keyword, not p.combat); the 36 p.combat
  draft calls are the census. Temp/immunity/evade modifier coding
  deferred (draft TODOs preserved verbatim).
- RNT 38 sects == ingest rnt-signal list == source random.htm-link /
  maintext pick-a-number set: 20 draft roll_rnt knots
  [20,33,62,106,117,124,155,180,201,222,234,249,272,283,288,295,
  313,315,318,328] union 19 hand-rnt TODO knots
  [3,16,62,94,105,107,119,135,145,178,197,228,252,258,294,320,321,
  339,343] (overlap x1 sect62 carries both a draft roll and a
  hand-rnt TODO; 19 roll-only + 18 hand-only + 1 overlap = 38).
  This reconciles the draft observation "RNT knots 20" (roll_rnt()
  calls only, qa_full expect-rnt) with the 38-sect source census:
  the other 18 hand-only sects have no roll_rnt() call until band
  coding. Band/mod coding deferred pending the new-rules rewrite
  at P2 (B23 P1 pattern); no B24 puzzle-entry sect is reached via
  an RNT partition coded at P1 (entries are reached by ordinary
  maintext legs: sect319 hub -> sects297/148, sect158 via its
  maintext predecessors, verified at census).
- Puzzles: hub + 3 numbered entries. Hub sect319 (combination
  lock, dials on far side; draft legs already present ungated:
  Grand-Nexus choice ->297 / Do-not-possess ->148; possession
  gating is P2-owned per B23 rank-gate precedent, hub untouched
  at P1). Numbered-entry pattern (B23 _puzzle form; source
  numbered.htm virtual table via maintext "turn to the section
  which is the same as your answer"):
  sect297 (third-dial puzzle: New Order Grand Masters incl.
  yourself x Grand Master Disciplines at Kai Grand Guardian
  rank; wrong/decline leg ->248 kept) -> Answer40 -> sect40
  (footnotz fn5: sect40 is the correct answer to the lock in
  sect297; sect1 counts yourself + four fellow Grand Masters
  = 5, puzzle author's Guardian count 8, 5x8=40) -> sects87/
  195/327/169/271/31;
  sect148 (three-dial puzzle: gate guards at Duadon x Guardian
  disciplines x bridges intact at Quarlen; wrong/decline leg
  ->248 kept) -> Answer280 -> sect280 (footnotz fn11: sect280
  is the correct answer to the lock in sect148; sects23/141
  "two gate guards" = 2, Guardian count 8, sect1 bridges at
  Quarlen all destroyed = 0 intact, 280) -> sects87/195/327/
  169/271/31 (sects40/280 near-duplicate Rune Hall openings,
  identical maintext exits, verified);
  sect158 (three-dial puzzle: Kai name prefix True x suffix
  Hawk x Kai Weapons permitted to carry; wrong/decline leg
  ->26 kept) -> Answer221 -> sect221 (footnotz fn9: sect221
  is the correct answer to the lock in sect158; kainame.htm
  True=2 / Hawk=2, one Kai Weapon permitted, 221) -> sects
  349/256.
  Digit-derivation note: the Guardian-discipline digit 8 in
  sects297/148 is the puzzle author's count (B21-B23 ladder);
  literal B24 ladder extrapolation (Defender inserted, ruling
  A) gives Guardian=9 (5x9=45 / 290). Footnote destinations
  40/280 are print-fixed regardless and are what is coded;
  the flavour inconsistency is recorded in decisions.log
  p1-puzzles, not "corrected". Each entry sect carries
  // TODO(1-link-other) over its single wrong leg in draft;
  the correct legs grant/consume nothing at P1 (dest-sect
  consequences -- potion/Ghilev tray legs at sects40/280,
  vial takes at sect221 -- are dest prose, mechanics P2).
  Pre-P1 unreachable-from-1 = 99 sects (draft BFS 251/350)
  all resolve via these diverts (post-P1 BFS 350/350);
  orphan_allow removed (post-P1 indegree-0 [1]).
- Footnote missing links: NONE in B24 (full-book footnote-href
  scan: footnotz fn5 sect40->297 / fn9 sect221->158 / fn11
  sect280->148 are the answer confirmations -- NOT diverts,
  not coded, cf. B23 sects240/75/211 precedent; the 7
  ingest-only footnote-area hrefs are those 3 confirmations
  in their entry sect files (40->297/280->148/221->158) plus
  4 narrative cf. sect174 cross-references (174->149 in
  footnotz fn8; 275->174 fn10; 306->174 fn13; 321->174 fn14,
  the "impossible to reach" errata notes) -- NOT legs, not
  coded; ingest edges 551 = 544 maintext choice edges + these
  7 footnote-area hrefs). No B21-sect251/B23-style analogue.
- Images (draft-observed at P1, for the P4 media census): 20 ill
  placements / 20 distinct ill1-20 in draft (source ill sects
  12/34/44/50/80/115/120/143/156/178/199/214/223/228/260/277/
  299/314/326/338, no small* placements in draft; source
  small-image placement scan = 26 placements / 12 distinct
  small1-12 = total 46 placements, P4-owned).

Deferred at P1 (TODO markers preserved verbatim; decisions.log
p1-deferred): all RNT band/mod coding -> P2; all combat
temp/immunity/evade coding -> P2 basics / P5 specials; hub319
Grand-Nexus possession gate + rank gates x15 + discipline/item/
bow gates audit -> P2 (non-TODO gate audit -> P5); GC pays/shop
sect237, takes (potions/Ghilev/laumspur/vials), meals,
deterministic losses/restores -> P2; 4-path veteran wizard
(New5/1-comp6/2-comp7/3-comp8-Defender, GWM 1-4) + GC cap50
pouch + curing cap -> P3; media46 placement + danger320/321
routing -> P4 (danger RNT branch coding P2/P4 per decisions);
Kai Weapon named triggers / Zorkaan vial shapes / GuardDog
unarmed-zero-2 / single-round sect80 / win-rounds -> P5.
Mech_untodoed deterministic prose sects (see qa_config header)
allow-listed at P1, B23 precedent -> P2; everything else ->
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
BOOK24 = HERE.parent
FULL = BOOK24 / "build" / "full"
CHUNKS = book_paths(BOOK24).chunks

MARKER = "// P1:"

PATCHES = {}

# Numbered-entry puzzle diverts (B17/B19/B20/B21/B22/B23 riddle
# pattern): correct-answer choice added, incorrect-or-cannot choice
# keeps the draft wrong leg.
def _puzzle(sid, answer, wrong):
    PATCHES[sid] = [('regex', r'// TODO\(1-link-other\)\n[^\n]*\n-> sect%d\n' % wrong,
                     '// P1: numbered divert coded: Answer %d correct (answer-sect footnote), Incorrect-or-cannot ->%d kept\n'
                     '+ [Answer %d.] **Answer %d.** -> sect%d\n'
                     '+ [Incorrect or cannot answer.] **Incorrect or cannot answer.** -> sect%d\n'
                     % (answer, wrong, answer, answer, answer, wrong))]

_puzzle(297, 40, 248)
_puzzle(148, 280, 248)
# R3(B24): sect148's three questions live in a source <ol> (draft captures
# <p> only) -- print them after the colon so the answer instruction
# below does not dangle (R3 audit: sect148 LIVE).
PATCHES[148].append(
    ("str", "equivalent to the answers to the following three questions:",
     "equivalent to the answers to the following three questions:\n"
     "// P1: three questions printed below (R3(B24) source <ol> restore; draft captures <p> only)\n"
     "How many gate guards did you encounter when you first arrived at Duadon? How many Grand Master Disciplines are achieved upon reaching the rank of Kai Grand Guardian? How many bridges still remained intact at Quarlen when the New Order Kai entered the town?"))
_puzzle(158, 221, 26)

def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 24 first")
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
