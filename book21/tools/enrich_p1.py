#!/usr/bin/env python3
"""P1 puzzle-divert enrichment for Book 21 draft (idempotent, stdlib only).

Re-derived for B21 from B21 source maintext/footnotes (Dec 10; see
decisions.log p1-*). Method mirrors book20 enrich_p1 numbered-divert
riddle pattern (B17/B19/B20 precedent); every sect number/stat/target
below is B21-censused from Materials XHTML maintext, never copied
from B20. B20-specific P1 coding (combat verified markers, Skarn-Ska
combat_temp, GM-mod RNT splices/bands, loud pick-loss stanzas,
Platinum restores, Sommerswerd +4 site) is NOT carried over: B21 is
a series reset (new-only Senior Kai Grand Master, 5-of-16 pool, no
Sommerswerd/Platinum/Skarn carry-over) and rules.ink is still the
labelled B20-clone placeholder until the P2 mechanics rewrite, so
GM-dependent RNT/combat-mod coding against the clone helpers would
encode placeholder discipline names. P1 scope here is therefore the
graph-completing transforms only (parent P1 scope); combat/RNT
census is locked numerically in qa_config for the P2 coding pass.

Census (maintext method, reproduced at P1; ingest/draft cross-checked):
- Combat 23 sects, all p.combat-labelled CS/END in source and all
  already draft combat() calls with identical stats (23/23):
  [5,21,31,43,44,50,60,94,120,135,162,192,204,210,230,248,257,261,
  266,279,300,303,331]; CS33-44 / END35-40. Ingest substring signal
  counts 105 sects for "combat" (full-text keyword, not p.combat);
  the 23 p.combat draft calls are the census. Temp/immunity/evade
  modifier coding deferred P2/P5 (draft TODOs preserved verbatim).
- RNT 30 sects == investigation random.htm-link/maintext set:
  11 draft silent-auto rolls [42,138,144,173,216,263,280,292,297,
  308,325] + 19 hand-rnt TODO bands [46,51,55,91,98,126,136,156,
  157,170,197,212,244,260,270,283,322,337,345] (incl. GWM-Bow +5
  gate sects136/170/244/322/345). Band/mod coding deferred P2
  pending the new-rules wizard rewrite (see above).
- Puzzles 2 sects, numbered-entry pattern (B20 _puzzle form):
  sect40 riddle (wrong/decline leg ->241 kept) -> Answer23 ->
  sect23 (sect23 footnote confirms correct answer for sect40);
  sect174 sealed portal (wrong/decline leg ->39 kept) ->
  Answer125 -> sect125 (sect125 footnote confirms correct answer
  for sect174). Both entry sects carry // TODO(1-link-other) over
  their single wrong leg in draft; the correct leg also grants/
  consumes nothing at P1 (sect23 +10GC/forced-meal and sect125
  chamber consequences are dest-sect prose, mechanics P2).
  Pre-P1 unreachable [23,125,130,215,344] all resolve via these
  diverts (125 then reaches 215/130/344); orphan_allow removed.
- Footnote missing link 1 sect: sect251 ->321 (nothing-to-offer
  leg; sect251 footnote, draft missed it -- sect251 draft legs are
  ->182/277/103 only, sect321 was inbound from sect124 alone).
  Added as a plain fourth choice leg; offering Gold/Backpack/
  Special mechanics + TODO(nav-mech) deferred P2. This is the
  only non-puzzle P1 transform (verified in B21 source footnote;
  no other B20 P1 transform is needed at P1 -- sects23/125
  footnote backlinks to 40/174 are confirmations, NOT diverts,
  and are not coded, cf. ingest edges 535 = 532 maintext + these
  3 footnote hrefs).

Deferred at P1 (TODO markers preserved verbatim; decisions.log
p1-deferred): all combat temp/immunity/evade-rounds coding
(sects21/331 evade-rounds, sect295 evade-deferred, immunity x13,
temp-mods x5 draft TODOs) -> P2/P5; all RNT band/mod coding
(hand-rnt x19 + silent-auto mod verification x11) -> P2;
sect251 offering mechanics -> P2; everything else -> per-phase.

Idempotent: knots already containing a `// P1:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK21 = HERE.parent
FULL = BOOK21 / "build" / "full"
CHUNKS = book_paths(BOOK21).chunks

MARKER = "// P1:"

PATCHES = {}

# Numbered-entry puzzle diverts (B17/B19/B20 riddle pattern): correct-answer
# choice added, incorrect-or-cannot choice keeps the draft wrong leg.
def _puzzle(sid, answer, wrong):
    PATCHES[sid] = [('regex', r'// TODO\(1-link-other\)\n[^\n]*\n-> sect%d\n' % wrong,
                     '// P1: numbered divert coded: Answer %d correct (answer-sect footnote), Incorrect-or-cannot ->%d kept\n'
                     '+ [Answer %d.] **Answer %d.** -> sect%d\n'
                     '+ [Incorrect or cannot answer.] **Incorrect or cannot answer.** -> sect%d\n'
                     % (answer, wrong, answer, answer, answer, wrong))]

_puzzle(40, 23, 241)
_puzzle(174, 125, 39)

# Footnote missing link (verified B21-specific P1 fix): sect251 footnote
# gives a nothing-to-offer leg ->321 that draft (maintext choices only)
# missed. Plain fourth choice leg appended after the Special-Item leg;
# offering mechanics deferred P2 (TODO(nav-mech) kept).
PATCHES[251] = [
    ('str', '// TODO(nav-mech)\n',
     '// P1: footnote missing link coded: nothing-to-offer ->321 (sect251 footnote; Gold/Backpack/Special offering mechanics deferred P2)\n'
     '// TODO(nav-mech)\n'),
    ('str', '+ [Make an offering of a Special Item.] **Make an offering of a Special Item.** -> sect103\n',
     '+ [Make an offering of a Special Item.] **Make an offering of a Special Item.** -> sect103\n'
     '+ [Have nothing to offer.] **Have nothing to offer.** -> sect321\n'),
]

def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 21 first")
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
