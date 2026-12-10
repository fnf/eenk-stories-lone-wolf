#!/usr/bin/env python3
"""P1 combat/RNT/puzzle enrichment for Book 19 draft (idempotent, stdlib only).

Re-derived for B19 from B19 source maintext (Dec 10; see decisions.log
p1-*). B18 P1 method mirrored (verified-plain combat markers, silent
RNT roll+mods+branch replacements, loud pick-as-loss stanzas, B17
numbered-divert riddle pattern); every sect number/stat/target below
is B19-censused, never copied from B18. Generic helpers (roll_rnt
branch shapes, combat marker insertion) carry over; all B18 sect
hardcoding (temp/psi-immune/capped/win-rounds/preloss sect sets) was
removed -- see deferred list below.

Census (maintext method, reproduced at P1):
- Combat 32 sects, all p.combat-labelled CS/END in source and all
  already draft combat() calls with identical stats (32/32). Enemy-
  count-prefixed labels exist at sects111/162 (2 Cryopedeans),
  193 (6 Avarosi), 213 (2 Knoarcs): draft parsing already handles
  them (name string carries the count, CS/END are the last two
  integers); P1 verification here compares draft call stats to the
  source-labelled values, never a naive 2-integer parse.
- RNT 46 sects by source text-set = draft silent-auto 10 + hand 35
  + sect72 (see below). RNT-link sects 45 + sect72 = 46: sect72's
  text asks for a Random Number pick but its only non-nav link in
  source goes to the Action Chart page, so link-counting alone
  misses it. Full-text signal 46 == text-set 46 reconciled this way.
  Partition: 39 silent-band (29 hand + 10 draft-auto), 5 loud
  pick-as-loss single-divert (45, 65, 72, 228, 286), 2 loud
  pick-as-loss then choice legs (17, 284). sect72 coded HERE at P1
  (B18 loud sects296-class coding; B17/B18 P1 coded loud RNTs at P1),
  not deferred: P6 owns only the final audit lock on it.
- Puzzles 6 sects [18, 177, 210, 251, 252, 320]: numbered-entry
  diverts coded (B17 riddle pattern): correct-answer choice ->
  [23, 130, 10, 64, 60, 23], incorrect-or-cannot choice keeps the
  draft wrong-guess divert. Answer sects' own footnotes declare
  them correct for exactly these puzzle sects (verified at P1).

Deferred at P1 (TODO markers preserved verbatim for later passes;
decisions.log p1-deferred): psychic immunity x16 in 2 families
(except Kai-surge/Kai-blast x10 [2,27,168,169,181,188,213,265,306,
311]; all-psychic x6 [14,44,127,141,299,322]) -> P5 distinct-family
coding (no b19_psi_immune setters at P1); player CS temp mods
sect237 (-5) / sect276 (-4 unless GWM+Grand Crown) -> P5;
Sommerswerd +4 Plane-of-Darkness footnote sects3/162/201 -> P5;
cannot-evade sect193 (draft allow_evade=0 already matches) -> P5
confirm; uncoded deterministic END losses around combats/RNT
(sects2/27/188/265/283/329) -> P2 coded-loss sweep; all other
TODO categories (mech-*/nav/evade-deferred/1-link-other outside
puzzle+sect72) -> P2. (All deferred items landed P2/P5; R1 numeric
sweep additionally coded capped sects75/116/340, win_branch
sects217/241, ignore-rounds sect194, sect265 loss, sect17 clamp.)

Requires book19/rules.ink helpers already cloned at P0+verified
(b19_has_gm, b19_gm_count, b19_gwm_bow, lw_end/check_death/
roll_rnt from toolkit). No rules.ink change at P1. Emitted Ink
uses bare or guarded **bold**; tools/fix_bold_cond.py guards it
later in the pipeline.

Idempotent: knots already containing a `// P1:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK19 = HERE.parent
FULL = BOOK19 / "build" / "full"
CHUNKS = book_paths(BOOK19).chunks

MARKER = "// P1:"

def _rnt2(cond_lines, t1, low, high):
    """Hand-rnt 2-way replacement body (mods + silent branch)."""
    return ("~ temp roll = roll_rnt()\n" + cond_lines
            + "// silent RNT (boring turn-to, no stakes text)\n"
            + "{roll <= %d:\n    -> sect%d\n- else:\n    -> sect%d\n}\n" % (t1, low, high))

def _rnt3(cond_lines, t1, t2, a, b, c):
    """Hand-rnt 3-way replacement body (mods + silent branch)."""
    return ("~ temp roll = roll_rnt()\n" + cond_lines
            + "// silent RNT (boring turn-to, no stakes text)\n"
            + "{\n- roll <= %d:\n    -> sect%d\n- roll <= %d:\n    -> sect%d\n- else:\n    -> sect%d\n}\n"
            % (t1, a, t2, b, c))

def _rnt4(cond_lines, t1, t2, t3, a, b, c, d):
    """Hand-rnt 4-way replacement body (mods + silent branch)."""
    return ("~ temp roll = roll_rnt()\n" + cond_lines
            + "// silent RNT (boring turn-to, no stakes text)\n"
            + "{\n- roll <= %d:\n    -> sect%d\n- roll <= %d:\n    -> sect%d\n- roll <= %d:\n    -> sect%d\n- else:\n    -> sect%d\n}\n"
            % (t1, a, t2, b, t3, c, d))

def _gm(disc, amt):
    return "{ b19_has_gm(%s) == 1:\n    ~ roll = roll + %d\n}\n" % (disc, amt)

def _dual(d1, d2, amt):
    """Both-disciplines RNT mod (single additive sentence in source)."""
    return ("{ b19_has_gm(%s) == 1 and b19_has_gm(%s) == 1:\n"
            "    ~ roll = roll + %d\n}\n" % (d1, d2, amt))

def _rank_above(sid, base):
    """+1 per GM-discipline level above base rank count (GUARDIAN=5, SUNKNIGHT=6)."""
    return ("~ temp gc%d = b19_gm_count()\n{ gc%d > %d:\n    ~ roll = roll + gc%d - %d\n}\n"
            % (sid, sid, base, sid, base))

def _end_le(n, amt):
    return "{ lw_end <= %d:\n    ~ roll = roll - %d\n}\n" % (n, amt)

def _loud_loss_lines(sid):
    """Shared tail of loud pick-as-loss stanzas (deduct/death/print)."""
    return ("~ lw_end = lw_end - loss%d\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n"
            "{\"\"}**Lost {loss%d} END. (END: {lw_end})**\n" % (sid, sid))

def _bands_regex(dests):
    """Anchor regex for hand-rnt band choice legs to dests (exact-once per knot)."""
    pat = r'// TODO\(hand-rnt\)\n'
    for d in dests:
        pat += r'\+ \[[^\n]*?-> sect%d\n' % d
    return pat

# (sid, enemy label, CS, END, allow_evade, evade_rounds, win dest, deferred note or "")
COMBAT = [
    (2,   "Ukara (chained)", 44, 45, 0, 0, 348, "psi-immune-except deferred P5 TODO kept"),
    (3,   "Crypt Spawn Horde", 55, 40, 0, 0, 350, "Somm+4 footnote deferred P5"),
    (14,  "Mech-wulf", 40, 36, 0, 0, 5, "psi-immune-all deferred P5 TODO kept"),
    (27,  "Rahjaz", 48, 41, 0, 0, 249, "psi-immune-except deferred P5 TODO kept"),
    (44,  "Mech-wulf", 44, 40, 0, 0, 5, "psi-immune-all deferred P5 TODO kept"),
    (75,  "Golasyx", 49, 45, 0, 0, 221, "R1: capped 1-round override below (was plain+self-report)"),
    (111, "2 Cryopedeans", 38, 32, 0, 0, 350, "count-prefix label verified"),
    (116, "Golasyx", 49, 45, 0, 0, 192, "R1: capped 1-round override below (was plain+self-report)"),
    (123, "Crypt Spawn Horde", 50, 36, 0, 0, 350, ""),
    (127, "Mech-wulf", 50, 45, 0, 0, 5, "psi-immune-all deferred P5 TODO kept"),
    (141, "Caq", 32, 20, 0, 0, 328, "psi-immune-all deferred P5 TODO kept"),
    (147, "Crypt Spawn Horde", 50, 36, 0, 0, 111, ""),
    (162, "2 Cryopedeans", 38, 32, 0, 0, 350, "count-prefix label verified; Somm+4 footnote deferred P5"),
    (168, "Kataka", 42, 40, 0, 0, 333, "psi-immune-except deferred P5 TODO kept"),
    (169, "Ukara (chained)", 44, 45, 0, 0, 348, "psi-immune-except deferred P5 TODO kept"),
    (181, "Meghanic", 48, 48, 0, 0, 338, "psi-immune-except deferred P5 TODO kept"),
    (188, "Rahjaz", 48, 41, 0, 0, 249, "psi-immune-except deferred P5 TODO kept"),
    (193, "6 Avarosi", 44, 48, 0, 0, 325, "count-prefix label verified; cannot-evade P5 confirm (allow=0 already)"),
    (194, "Ekmakon", 40, 25, 0, 0, 9, "R1: ignore-rounds-2 setter override below"),
    (201, "Cryopedeans", 45, 40, 0, 0, 350, "Somm+4 footnote deferred P5"),
    (213, "2 Knoarcs", 48, 41, 0, 0, 129, "count-prefix label verified; psi-immune-except deferred P5 TODO kept"),
    (217, "Bangrol", 34, 30, 0, 0, 19, "R1: win_branch max3 override below (was plain+self-report)"),
    (237, "Ekmakon", 40, 25, 0, 0, 9, "player temp -5 CS deferred P5 TODO kept"),
    (241, "Bangrol", 34, 30, 0, 0, 19, "R1: win_branch max2 override below (was plain+self-report)"),
    (265, "Meghanic", 48, 48, 0, 0, 338, "psi-immune-except deferred P5 TODO kept"),
    (276, "Manoyd (with power gloves)", 40, 40, 0, 0, 289, "player temp -4 CS unless GWM+GrandCrown deferred P5 TODO kept"),
    (283, "Temple Portal", 50, 50, 0, 0, 157, ""),
    (299, "Mech-wulf", 38, 35, 0, 0, 5, "psi-immune-all deferred P5 TODO kept"),
    (306, "Rahjaz", 48, 41, 0, 0, 249, "psi-immune-except deferred P5 TODO kept"),
    (311, "Solyx", 45, 40, 1, 4, 186, "verified evade4 (evade->144); psi-immune-except deferred P5 TODO kept"),
    (322, "Mech-wulf", 50, 45, 0, 0, 5, "psi-immune-all deferred P5 TODO kept"),
    (340, "Golasyx", 49, 45, 0, 0, 221, "R1: capped 1-round override below (was plain+self-report)"),
]

PATCHES = {}

for (sid, name, cs, end, ev, evr, win, note) in COMBAT:
    call = '-> combat("%s", %d, %d, %d, %d, 0) ->\n' % (name, cs, end, ev, evr)
    cmt = "// P1: verified combat CS%d END%d (win->%d)%s\n" % (
        cs, end, win, ("; " + note) if note else "")
    PATCHES[sid] = [('str', call, cmt + call)]

# R1 (numeric sweep): round-limited combats were coded plain at P1 with
# self-report choices (player picks the outcome). Source forms are
# mechanical: sects75/116/340 one round only, branch on recorded END
# losses (combat_capped, B18 sect303 precedent); sects217/241 win in
# <=3/<=2 rounds else stop (combat_win_branch, B17 precedent). The
# choice legs are replaced by coded branches (divert targets unchanged).
def _capped(sid, win_tgt, lose_tgt):
    PATCHES[sid] = [
        ('str', '-> combat("Golasyx", 49, 45, 0, 0, 0) ->\n',
         '// P1: capped 1 round, branch on recorded END losses '
         '(LW loss>foe loss->%d else->%d) [R1 fix: source one-round form]\n'
         '-> combat_capped("Golasyx", 49, 45, 0, 0, 0, 1) ->\n'
         % (lose_tgt, win_tgt)),
        ('str',
         '+ [Inflict an equal or greater ENDURANCE loss.] '
         '**Inflict an equal or greater ENDURANCE loss.** -> sect%d\n'
         '+ [Sustain a greater ENDURANCE loss than your enemy.] '
         '**Sustain a greater ENDURANCE loss than your enemy.** -> sect%d\n'
         % (win_tgt, lose_tgt),
         '{ b19_capped_lw_loss > b19_capped_foe_loss:\n'
         '    -> sect%d\n'
         '- else:\n'
         '    -> sect%d\n'
         '}\n' % (lose_tgt, win_tgt))]

_capped(75, 163, 221)
_capped(116, 38, 192)
_capped(340, 163, 221)

def _win_branch(sid, max_rounds, win_tgt, stop_tgt):
    PATCHES[sid] = [
        ('str', '-> combat("Bangrol", 34, 30, 0, 0, 0) ->\n',
         '// P1: timed win in <=%d rounds (win_branch timeout->%d, '
         'kill->%d) [R1 fix: source round-limit form]\n'
         '-> combat_win_branch("Bangrol", 34, 30, 0, %d, 0, 0) ->\n'
         % (max_rounds, stop_tgt, win_tgt, max_rounds)),
        ('regex',
         r'\+ \[[^\n]*?-> sect%d\n\+ \[[^\n]*?-> sect%d\n'
         % (win_tgt, stop_tgt),
         '{\n'
         '- combat_result == "win":\n'
         '    -> sect%d\n'
         '- else:\n'
         '    -> sect%d\n'
         '}\n' % (win_tgt, stop_tgt))]

_win_branch(217, 3, 142, 19)
_win_branch(241, 2, 142, 19)

# R1: sect194 source sentence ignores player END losses in the first
# two rounds (reader existed in every clone, no setter was coded).
PATCHES[194] = [('str', '-> combat("Ekmakon", 40, 25, 0, 0, 0) ->\n',
                 '// P1: ignore player END losses first 2 rounds '
                 '(win->9) [R1 fix: source ignore sentence uncoded]\n'
                 '~ b19_ignore_rounds = 2\n'
                 '-> combat("Ekmakon", 40, 25, 0, 0, 0) ->\n')]

_BLADED69 = ("{ weapons ? Sword or weapons ? Broadsword or weapons ? Axe or weapons ? Dagger:\n"
             "    ~ roll = roll + 3\n}\n")

# Hand-silent RNT bands: sid -> (comment mods text, body)
def _band(sid, comment, body, dests):
    PATCHES[sid] = [('regex', _bands_regex(dests),
                     "// P1: %s (boring silent)\n" % comment + body)]

_band(26, "Assimilance+4 <=5->179 else->245",
      _rnt2(_gm("Assimilance", 4), 5, 179, 245), [179, 245])
_band(43, "END>20+1 <=8->36 else->327",
      _rnt2("{ lw_end > 20:\n    ~ roll = roll + 1\n}\n", 8, 36, 327), [36, 327])
_band(48, "GrandHuntmastery+1 GrandPathsmanship+2 END<=12-1 <=3->158 else->257",
      _rnt2(_gm("GrandHuntmastery", 1) + _gm("GrandPathsmanship", 2) + _end_le(12, 1), 3, 158, 257), [158, 257])
_band(69, "bladed-weapon+3 <=4->65 else->228",
      _rnt2(_BLADED69, 4, 65, 228), [65, 228])
_band(71, "GrandPathsmanship+3 <=5->312 else->6",
      _rnt2(_gm("GrandPathsmanship", 3), 5, 312, 6), [312, 6])
_band(79, "GrandPathsmanship+3 END<=12-2 <=2->301 else->185",
      _rnt2(_gm("GrandPathsmanship", 3) + _end_le(12, 2), 2, 301, 185), [301, 185])
_band(83, "GrandHuntmastery+2 END<=10-2 <=3->155 <=7->102 else->248",
      _rnt3(_gm("GrandHuntmastery", 2) + _end_le(10, 2), 3, 7, 155, 102, 248), [155, 102, 248])
_band(87, "GWM-with-Bow+5 <=4->322 <=9->44 else->299",
      _rnt3("{ b19_gwm_bow() == 1:\n    ~ roll = roll + 5\n}\n", 4, 9, 322, 44, 299), [322, 44, 299])
_band(94, "GrandHuntmastery+2 <=6->11 else->266",
      _rnt2(_gm("GrandHuntmastery", 2), 6, 11, 266), [11, 266])
_band(105, "Assimilance-and-GrandHuntmastery+2 <=8->97 else->180",
      _rnt2(_dual("Assimilance", "GrandHuntmastery", 2), 8, 97, 180), [97, 180])
_band(114, "Assimilance-and-GrandPathsmanship+3 <=5->108 else->191",
      _rnt2(_dual("Assimilance", "GrandPathsmanship", 3), 5, 108, 191), [108, 191])
_band(119, "plain raw-pick <=7->92 else->268",
      _rnt2("", 7, 92, 268), [92, 268])
_band(120, "GrandHuntmastery+2 rank-above-SunKnight+1/level <=3->222 <=6->321 <=9->205 else->59",
      _rnt4(_gm("GrandHuntmastery", 2) + _rank_above(120, 6), 3, 6, 9, 222, 321, 205, 59), [222, 321, 205, 59])
_band(122, "rank-above-GrandGuardian+1/level capped+5 <=3->16 <=9->96 else->315",
      _rnt3(_rank_above(122, 5) + "{ gc122 > 10:\n    ~ roll = roll - gc122 + 10\n}\n", 3, 9, 16, 96, 315), [16, 96, 315])
_band(139, "rank-above-GrandGuardian+1/level <=7->241 else->307",
      _rnt2(_rank_above(139, 5), 7, 241, 307), [241, 307])
_band(146, "Assimilance+1 <=6->75 else->244",
      _rnt2(_gm("Assimilance", 1), 6, 75, 244), [75, 244])
_band(176, "rank-above-GrandGuardian+1/level <=4->291 else->166",
      _rnt2(_rank_above(176, 5), 4, 291, 166), [291, 166])
_band(184, "Assimilance-and-GrandHuntmastery+2 <=5->313 else->236",
      _rnt2(_dual("Assimilance", "GrandHuntmastery", 2), 5, 313, 236), [313, 236])
_band(208, "rank-above-GrandGuardian+1/level <=6->175 else->32",
      _rnt2(_rank_above(208, 5), 6, 175, 32), [175, 32])
_band(212, "rank-above-GrandGuardian+1/level <=3->291 else->166",
      _rnt2(_rank_above(212, 5), 3, 291, 166), [291, 166])
_band(214, "GrandPathsmanship-and-Assimilance+2 <=4->295 else->22",
      _rnt2(_dual("GrandPathsmanship", "Assimilance", 2), 4, 295, 22), [295, 22])
_band(226, "END>=20+1 END<=10-1 <=2->89 else->346",
      _rnt2("{ lw_end >= 20:\n    ~ roll = roll + 1\n}\n" + _end_le(10, 1), 2, 89, 346), [89, 346])
_band(231, "Assimilance+3 <=2->126 else->54",
      _rnt2(_gm("Assimilance", 3), 2, 126, 54), [126, 54])
_band(232, "GrandHuntmastery+3 <=0->8 <=6->15 else->86",
      _rnt3(_gm("GrandHuntmastery", 3), 0, 6, 8, 15, 86), [8, 15, 86])
_band(294, "GrandHuntmastery+2 <=4->284 else->117",
      _rnt2(_gm("GrandHuntmastery", 2), 4, 284, 117), [284, 117])
_band(313, "GrandHuntmastery-and-Assimilance+2 <=3->197 else->253",
      _rnt2(_dual("GrandHuntmastery", "Assimilance", 2), 3, 197, 253), [197, 253])
_band(314, "Assimilance+3 <=4->193 else->24",
      _rnt2(_gm("Assimilance", 3), 4, 193, 24), [193, 24])
_band(324, "GrandPathsmanship-and-GrandHuntmastery+2 <=4->145 else->52",
      _rnt2(_dual("GrandPathsmanship", "GrandHuntmastery", 2), 4, 145, 52), [145, 52])
_band(329, "Assimilance+1 <=3->340 else->84",
      _rnt2(_gm("Assimilance", 1), 3, 340, 84), [340, 84])

# Draft silent-auto RNTs: verified-plain marker patches (sect156 mod splice).
def _silent(sid, comment):
    PATCHES[sid] = [('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
                     '// P1: %s (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()' % comment)]

_silent(25, "verified plain <=7->2 else->169")
_silent(28, "verified plain <=3->211 else->53")
_silent(41, "verified plain <=4->223 else->99")
_silent(50, "verified plain <=4->104 else->216")
_silent(98, "verified plain <=4->273 else->67")
_silent(173, "verified plain <=4->211 else->53")
_silent(190, "verified plain <=3->335 <=6->278 else->218")
_silent(256, "verified plain <=4->211 else->53")
_silent(280, "verified plain <=4->273 else->67")
PATCHES[156] = [('str', '~ temp roll = roll_rnt()\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 0:',
                 '// P1: END<=12-2 <=0->93 else->63 (boring silent)\n~ temp roll = roll_rnt()\n'
                 + _end_le(12, 2)
                 + '// silent RNT (boring turn-to, no stakes text)\n{roll <= 0:')]

# Loud pick-as-loss stanzas (single-divert).
PATCHES[45] = [('str', '// TODO(hand-rnt)\n~ temp roll = roll_rnt() + 5\n**You pick {roll}.**\n-> sect203\n',
                '// P1: pick(0=10)+5 END lost (loud) ->203 [raw pick printed before remap]\n'
                '~ temp pick45 = roll_rnt()\n{""}**You pick {pick45}.**\n'
                '{ pick45 == 0:\n    ~ pick45 = 10\n}\n'
                '~ temp loss45 = pick45 + 5\n' + _loud_loss_lines(45) + '-> sect203\n')]
PATCHES[65] = [('str', '// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect316\n',
                '// P1: pick 0-4 lost2 / 5-9 lost4 (loud) ->316\n'
                '~ temp pick65 = roll_rnt()\n{""}**You pick {pick65}.**\n'
                '~ temp loss65 = 2\n{ pick65 >= 5:\n    ~ loss65 = 4\n}\n'
                + _loud_loss_lines(65) + '-> sect316\n')]
PATCHES[228] = [('str', '// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect316\n',
                 '// P1: pick 0-4 lost1 / 5-9 lost2 (loud) ->316\n'
                 '~ temp pick228 = roll_rnt()\n{""}**You pick {pick228}.**\n'
                 '~ temp loss228 = 1\n{ pick228 >= 5:\n    ~ loss228 = 2\n}\n'
                 + _loud_loss_lines(228) + '-> sect316\n')]
PATCHES[286] = [('str', '// TODO(hand-rnt)\n~ temp roll = roll_rnt() + 2\n**You pick {roll}.**\n-> sect154\n',
                 '// P1: pick(0=10)+2 END lost (loud) ->154 [raw pick printed before remap]\n'
                 '~ temp pick286 = roll_rnt()\n{""}**You pick {pick286}.**\n'
                 '{ pick286 == 0:\n    ~ pick286 = 10\n}\n'
                 '~ temp loss286 = pick286 + 2\n' + _loud_loss_lines(286) + '-> sect154\n')]
# sect72: RNT text-set member missed by link-count (source pick sentence,
# sole link is the Action Chart page) -- coded at P1 like B18 loud .
PATCHES[72] = [('str', '// TODO(1-link-other)\n',
                '// P1: pick(0=10)+5 END lost (loud) ->13 [RNT by text: pick sentence present, link-count=action-chart only]\n'
                '~ temp pick72 = roll_rnt()\n{""}**You pick {pick72}.**\n'
                '{ pick72 == 0:\n    ~ pick72 = 10\n}\n'
                '~ temp loss72 = pick72 + 5\n' + _loud_loss_lines(72))]
# Loud pick-as-loss before uncoded choice legs (choice gates are P2/P5 scope).
PATCHES[17] = [('str', '// TODO(hand-rnt)\n',
                '// P1: pick(0=10) GrandNexus-2 END lost (loud) before choice legs (gates deferred P2/P5)\n'
                '~ temp pick17 = roll_rnt()\n{""}**You pick {pick17}.**\n'
                '{ pick17 == 0:\n    ~ pick17 = 10\n}\n'
                '{ b19_has_gm(GrandNexus) == 1:\n    ~ pick17 = pick17 - 2\n}\n'
                '~ temp loss17 = pick17\n'
                # R1 fix: raw 1 with GrandNexus gives loss -1 (deducting
                # it would heal past the cap); floor at 0, print only >0.
                '{ loss17 < 0:\n    ~ loss17 = 0\n}\n'
                '~ lw_end = lw_end - loss17\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n'
                '{loss17 > 0:\n    {""}**Lost {loss17} END. (END: {lw_end})**\n}\n')]
PATCHES[284] = [('str', '// TODO(hand-rnt)\n',
                 '// P1: pick(0=10) END lost (loud) before choice legs (gates deferred P2/P5)\n'
                 '~ temp pick284 = roll_rnt()\n{""}**You pick {pick284}.**\n'
                 '{ pick284 == 0:\n    ~ pick284 = 10\n}\n'
                 '~ temp loss284 = pick284\n' + _loud_loss_lines(284))]

# Numbered-entry puzzle diverts (B17 riddle pattern): correct-answer
# choice added, incorrect-or-cannot choice keeps draft divert.
def _puzzle(sid, answer, wrong):
    PATCHES[sid] = [('regex', r'// TODO\(1-link-other\)\n[^\n]*\n-> sect%d\n' % wrong,
                     '// P1: numbered divert coded: Answer %d correct (answer-sect footnote), Incorrect-or-cannot ->%d kept\n'
                     '+ [Answer %d.] **Answer %d.** -> sect%d\n'
                     '+ [Incorrect or cannot answer.] **Incorrect or cannot answer.** -> sect%d\n'
                     % (answer, wrong, answer, answer, answer, wrong))]

_puzzle(18, 23, 242)
_puzzle(177, 130, 269)
_puzzle(210, 10, 134)
_puzzle(251, 64, 283)
_puzzle(252, 60, 303)
_puzzle(320, 23, 213)

def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 19 first")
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
