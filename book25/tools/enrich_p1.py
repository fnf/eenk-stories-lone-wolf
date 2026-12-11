#!/usr/bin/env python3
"""P1 puzzle-divert enrichment for Book 25 draft (idempotent, stdlib only).

Re-derived for B25 from B25 source maintext/footnotes (Dec 11; see
decisions.log p1-*). Method mirrors book24 enrich_p1 numbered-divert
pattern (B17/B19/B20/B21/B22/B23/B24 precedent): a `_puzzle(sid,
answer, wrong)` helper registers one regex PATCH per entry sect
replacing the draft `// TODO(1-link-other)` wrong leg with an
Answer choice to the answer sect plus an Incorrect-or-cannot choice
keeping the draft wrong leg, applied via lw_ops explicit_split_pass.
Every sect number/target below is B25-censused from Materials XHTML
maintext + footnotz.htm, never copied from B24. B24-specific P1
coding (sects297/148/158 puzzles, sect148 <ol> restore, sect319 hub
note) is NOT carried over: B25 has its own seven combination-lock
entries converging on three answer sects (see census below), no hub
sect, and all seven entry questions are already captured in draft
<ol>-free <p> prose (verified per entry). B24-final combat/RNT
coding is likewise NOT carried over: B25 rules.ink is still the
labelled B24-clone placeholder until the P2 mechanics rewrite, so
RNT/combat-mod coding against the clone helpers would encode
placeholder economy that ruling B (Gold Crowns only, pouch with no
shops, decisions p0-rulings) supersedes. P1 scope here is therefore
the graph-completing puzzle transforms only (parent P1 scope, B24
pattern); combat/RNT census is locked numerically in qa_config for
the later coding passes. rules.ink is unchanged at P1 (B24
precedent: puzzle diverts are draft-chunk transforms, no rules
helpers needed; mechanics rewrite is P2-owned).

Census (maintext method, reproduced at P1; ingest/draft
cross-checked):
- Combat 39 sects, all p.combat-labelled CS/END in source and all
  already draft combat() calls with identical sects/stats (39/39):
  [2,4,17,25,31,64,68,70,76,78,84,90,94,97,119,127,140,172,180,183,
  184,187,190,195,207,213,216,221,222,237,250,265,268,277,279,311,
  312,324,343]; CS25-55 / END20-58. Ingest substring signal counts
  119 sects for "combat" (full-text keyword, not p.combat); the 39
  p.combat draft calls are the census. Temp/immunity/evade modifier
  coding deferred (draft TODOs preserved verbatim).
- RNT 44 sects == ingest rnt-signal list == source random.htm-link /
  maintext pick-a-number set: 16 draft roll_rnt knots
  [13,16,32,73,102,117,128,134,151,156,158,178,258,291,303,308]
  union 30 hand-rnt TODO knots
  [21,34,47,57,89,92,108,111,118,128,142,144,148,151,161,173,198,
  208,228,235,241,261,264,272,273,318,320,329,334,346] (overlap x2
  sects128/151 carry both a draft roll and a hand-rnt TODO; 14
  roll-only + 28 hand-only + 2 overlap = 44). This reconciles the
  draft observation "RNT knots 16" (roll_rnt() calls only, qa_full
  expect-rnt) with the 44-sect source census: the other 28 hand-only
  sects have no roll_rnt() call until band coding. Band/mod coding
  deferred pending the new-rules rewrite at P2 (B24 P1 pattern);
  puzzle entries are reached by ordinary maintext legs (verified
  at census; sect261's RNT partition is draft-open until P2 and is
  not a puzzle entry).
- Puzzles: 7 combination-lock entries -> 3 answer sects, no hub.
  Numbered-entry pattern (B24 _puzzle form; source maintext "turn
  to the section which is the same as your answer", answer sect
  footnote confirms):
  sect219 (equation: 24 divided by 8, multiplied by 7, less 9 =
  12; its only maintext choice is the wrong leg ->261, kept) ->
  Answer12 -> sect12 (sect12 in-text footnote fn5 / footnotz fn5:
  "correct answer to the combination lock in Section 219") ->
  sect6;
  sects39/256/293/348 (identical question x4: Cloud-dancer distance
  Kai Monastery -> Shezar Hills, sect282 charts "a thousand miles
  away", divided by the 50 miles on foot Shezar Hills -> Gazad
  Helkona = 20; wrong leg ->195 kept) -> Answer20 -> sect20
  (sect20 in-text footnote fn6 / footnotz fn6: "correct answer to
  the combination lock in Sections 39, 256, 293, and 348") ->
  sects58/205/326/111 (discipline/rank legs draft-open, gating
  P2-owned);
  sects11/300 (A=1..Z=26 total for "GAZAD HELKONA" = 7+1+26+1+4+
  8+5+12+11+15+14+1 = 105; wrong leg ->183 kept) -> Answer105 ->
  sect105 (sect105 in-text footnote fn10 / footnotz fn10: "correct
  answer to the combination lock in Sections 11 and 300") ->
  sect74. Sect105 was already reachable pre-P1 (via sect266); the
  two new legs are additive.
  Each entry sect carries // TODO(1-link-other) over its single
  wrong leg in draft; the correct legs grant/consume nothing at
  P1 (dest-sect consequences -- Gnallia Meals at sect12, the
  discipline legs at sect20 -- are dest prose, mechanics P2).
  Pre-P1 unreachable-from-1 = 12 sects (draft BFS 338/350:
  [12,20,28,38,58,111,205,211,244,268,326,343]; indegree-0
  [1,12,20,38]); all resolve via these diverts except sect38
  (post-P1 BFS 349/350, unreachable [38]; post-P1 indegree-0
  [1,38]). Sect38 stays in orphan_allow: its own footnote
  (sect38 fn7 / footnotz fn7) states "This section is unreachable
  and superfluous since it is equivalent to Section 301" -- NOT
  diverted/coded at P1, documented unreachable per P0.
- Footnote missing links: NONE in B25 (full footnotz fn1-18 scan:
  fn5 sect12->219 / fn6 sect20->39,256,293,348 / fn10
  sect105->11,300 are the answer confirmations -- NOT diverts,
  not coded, cf. B24 precedent; fn7 sect38->301 is the unreachable
  note -- NOT a leg, not coded; fn1-4/8-9/11-18 are rules/item/
  generic-confirmation notes with no sect legs. Ingest edges
  567 = 559 maintext sect diverts (draft `-> sectN` count) + 8
  footnote-area hrefs (7 confirmations + sect38->301), reconciled
  at P1.) No B21-sect251/B23-sect251-style analogue.
- Images (draft-observed at P1, for the P4 media census): 20 ill
  placements / 20 distinct ill1-20 in draft (source ill sects
  2/20/34/60/70/84/90/105/119/150/180/183/196/232/250/264/299/306/
  325/350, no small* placements in draft; source small-image
  figure scan = 27 placements / 12 distinct small1-12 = total 47
  placements, P4-owned).

Deferred at P1 (TODO markers preserved verbatim; decisions.log
p1-deferred): all RNT band/mod coding -> P2; all combat
temp/immunity/evade coding -> P2 basics / P5 specials; discipline/
item/bow/rank gate audit (incl. ungated dest legs at sect20) ->
P2 (non-TODO gate audit -> P5); GC pays/takes (incl. Gnallia Meals
at sect12), meals, deterministic losses/restores -> P2; veteran
ladder (ruling A censused at P2/P3) + GC pouch (ruling B cap
censused at P2) + curing cap -> P3; media47 placement + danger
routing -> P4; Kai Weapon named triggers (ruling C) / combat
specials -> P5. Mech_untodoed deterministic prose sects (see
qa_config header) allow-listed at P1, B24 precedent -> P2;
everything else -> per-phase.

Idempotent: knots already containing a `// P1:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK25 = HERE.parent
FULL = BOOK25 / "build" / "full"
CHUNKS = book_paths(BOOK25).chunks

MARKER = "// P1:"

PATCHES = {}

# Numbered-entry puzzle diverts (B17/B19/B20/B21/B22/B23/B24 riddle
# pattern): correct-answer choice added, incorrect-or-cannot choice
# keeps the draft wrong leg.
def _puzzle(sid, answer, wrong):
    PATCHES[sid] = [('regex', r'// TODO\(1-link-other\)\n[^\n]*\n-> sect%d\n' % wrong,
                     '// P1: numbered divert coded: Answer %d correct (answer-sect footnote), Incorrect-or-cannot ->%d kept\n'
                     '+ [Answer %d.] **Answer %d.** -> sect%d\n'
                     '+ [Incorrect or cannot answer.] **Incorrect or cannot answer.** -> sect%d\n'
                     % (answer, wrong, answer, answer, answer, wrong))]

_puzzle(219, 12, 261)
_puzzle(39, 20, 195)
_puzzle(256, 20, 195)
_puzzle(293, 20, 195)
_puzzle(348, 20, 195)
_puzzle(11, 105, 183)
_puzzle(300, 105, 183)

def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 25 first")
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
