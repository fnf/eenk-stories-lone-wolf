#!/usr/bin/env python3
"""P1 combat/RNT/puzzle enrichment for Book 20 draft (idempotent, stdlib only).

Re-derived for B20 from B20 source maintext (Dec 10; see decisions.log
p1-*). Method mirrors book19 enrich_p1 (verified-plain combat markers,
silent RNT roll+mods+branch replacements, loud pick stanzas, B17/B19
numbered-divert riddle pattern); every sect number/stat/target below
is B20-censused from Materials XHTML maintext, never copied from B19.

Census (maintext method, reproduced at P1):
- Combat 26 sects, all p.combat-labelled CS/END in source and all
  already draft combat() calls with identical stats (26/26):
  [24,30,32,46,64,69,74,92,93,94,121,147,185,193,197,211,212,226,
  234,254,282,299,304,310,318,345]. 23 coded plain marker-verified +
  3 Skarn-Ska combat_temp (sects64/185 +2, sect211 +3, possession-
  conditional on b20_has_skarn_ska; setter at P2 sect307 take).
- Sommerswerd USER-LOCKED ruling (decisions.log p1-somm): +4 CS in
  ALL combats while wielded, stacking toolkit +8, coded once in
  b20_effective_cs (book20/rules.ink) -- NOT per-sect temps. This
  supersedes B19's footnote-only (Plane of Darkness) deferral.
- RNT 44 sects by source maintext text-set == draft roll census:
  8 draft silent-auto [42,62,149,162,205,240,273,333] (7 mod-spliced
  + sect273 verified plain), 27 hand-silent bands, 7 loud (144
  single-divert banded loss; 15/83 pick-loss pre-choice; 229 parity
  loss pre-choice; 48/281/303 Platinum restore x2 pre-choice), and
  2 DEFERRED to P2 untouched [129,151] (pick band chooses backpack-
  item/gold drain = P2 items/gold machinery; draft roll+print and
  TODO(hand-rnt)/mech-gold/mech-item kept, see p1-rnt). Coded 42/44.
- Puzzles 3 sects: sect239 Answer10->10 (half the K\u00fcnae Ring runic
  20; sect10 footnote) with ->172 kept; sects297/338 Answer57->57
  (total 6 Nza'pok Amulet + 20 Kunae Ring + 31 Scarab = sect57,
  sect57 footnote) with ->game_over kept (source has no outgoing
  link: incorrect/cannot = doomed-eternity prose, draft terminal).
  Item-possession sum gate + sect57 erases are P2; diverts coded
  plain here per B19 puzzle precedent. orphan_allow removed ([]).

Deferred at P1 (TODO markers preserved verbatim; decisions.log
p1-deferred): psychic immunity families (except-Kai-blast/Kai-ray
x11 [24,46,64,74,185,193,226,234,299,304,345], except-Kai-ray-only
x3 [30,94,197], all-psychic x4 [32,147,254,310], plus non-combat
sect45 immunity TODO) -> P5; Animal Mastery +2 and
other player temp mods (Blue Diamond +3 sects64/185, blade +2
sect193, +3 sect299, sword-bonus sentences sects254/310) -> P5;
undead/psychic double sects121/212/318, ignore-rounds sect282,
threshold-stop sects64(->344)/185(->70) -> P5; deterministic prose
END losses/restores around combats/RNT (sects24 -3, 181 -2, 212 -2,
304 -1, 48 Deliverance +20 prose, 138 -4, 167 Kai-blast -4) -> P2
coded-loss sweep (138/167 carry qa_config mech_untodoed_allow P2
debt, B19 P1 precedent); evade-deferred sects115/334 + all other
TODO categories -> P2.Sect64 evade_rounds=3 coded here (source
"after the first three rounds"; B19 sect311 evade4 form), P5 confirm.

Requires book20/rules.ink helpers cloned at P0+verified and the P1
additions in this pass (b20_has_gm, b20_gm_count, b20_gwm_bow,
b20_has_skarn_ska, combat_temp clone, lw_end/check_death/roll_rnt
from toolkit). Emitted Ink uses bare or guarded **bold**;
tools/fix_bold_cond.py guards it later in the pipeline.

Idempotent: knots already containing a `// P1:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK20 = HERE.parent
FULL = BOOK20 / "build" / "full"
CHUNKS = book_paths(BOOK20).chunks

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

def _gm(disc, amt):
    return "{ b20_has_gm(%s) == 1:\n    ~ roll = roll + %d\n}\n" % (disc, amt)

def _dual(d1, d2, amt):
    """Both-disciplines RNT mod (single possess-X-and-Y-add-N sentence)."""
    return ("{ b20_has_gm(%s) == 1 and b20_has_gm(%s) == 1:\n"
            "    ~ roll = roll + %d\n}\n" % (d1, d2, amt))

def _or2(d1, d2, amt):
    """Either-discipline RNT mod (single possess-X-or-Y-add-N sentence)."""
    return ("{ b20_has_gm(%s) == 1 or b20_has_gm(%s) == 1:\n"
            "    ~ roll = roll + %d\n}\n" % (d1, d2, amt))

def _rank_above(sid, base):
    """+1 per GM-discipline level above base rank count (Grand Guardian=5 form, B18/B19 precedent)."""
    return ("~ temp gc%d = b20_gm_count()\n{ gc%d > %d:\n    ~ roll = roll + gc%d - %d\n}\n"
            % (sid, sid, base, sid, base))

def _end_le(n, amt):
    return "{ lw_end <= %d:\n    ~ roll = roll - %d\n}\n" % (n, amt)

def _end_ge(n, amt):
    return "{ lw_end >= %d:\n    ~ roll = roll + %d\n}\n" % (n, amt)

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
    (24,  "Haemodyls", 49, 45, 0, 0, 19, "AnimalMastery+2 temp deferred P5 TODO kept; pre-combat -3 prose deferred P2"),
    (30,  "Avagnids", 48, 40, 0, 0, 316, "psi-immune-except-Kai-ray-only deferred P5 TODO kept; AnimalMastery+2 temp deferred P5"),
    (32,  "Chaos-mutants", 45, 37, 0, 0, 129, "psi-immune-all deferred P5 TODO kept"),
    (46,  "Haemodyls", 49, 42, 0, 0, 19, "psi-immune-except deferred P5 TODO kept; AnimalMastery+2 temp deferred P5"),
    (69,  "Nemagog swarm", 40, 32, 0, 0, 28, ""),
    (74,  "Ghazoul", 50, 38, 0, 0, 36, "psi-immune-except deferred P5 TODO kept"),
    (92,  "Nemagog swarm", 36, 30, 0, 0, 28, ""),
    (93,  "Lavas sentry", 45, 45, 0, 0, 119, ""),
    (94,  "Avagnids", 50, 40, 0, 0, 316, "psi-immune-except-Kai-ray-only deferred P5 TODO kept; AnimalMastery+2 temp deferred P5"),
    (121, "Kekataag the Avenger", 60, 58, 0, 0, 29, "undead double-inflicted-loss sentence deferred P5 (marker note; no draft TODO)"),
    (147, "Zantaz", 52, 50, 0, 0, 186, "psi-immune-all deferred P5 TODO kept"),
    (193, "Haemodyls", 47, 47, 0, 0, 19, "magical-blade+2 + AnimalMastery+2 temps deferred P5 TODO kept; psi-immune-except deferred P5"),
    (197, "Avagnids", 48, 40, 0, 0, 316, "psi-immune-except-Kai-ray-only deferred P5 TODO kept; AnimalMastery+2 temp deferred P5"),
    (212, "Muntaag swarm", 47, 40, 0, 0, 285, "psychic-susceptible double-bonuses deferred P5 (marker note; no draft TODO); pre-combat -2 prose deferred P2"),
    (226, "Haemodyls", 49, 47, 0, 0, 19, "psi-immune-except deferred P5 TODO kept; AnimalMastery+2 temp deferred P5"),
    (234, "Ghazoul", 50, 40, 0, 0, 36, "psi-immune-except deferred P5 TODO kept"),
    (254, "Zantaz", 52, 52, 0, 0, 186, "psi-immune-all deferred P5 TODO kept; magical-sword-bonus sentence deferred P5"),
    (282, "Kekataag the Avenger", 60, 58, 0, 0, 29, "ignore-END-losses-first-2-rounds sentence deferred P5 (marker note; no draft TODO)"),
    (299, "Haemodyls", 47, 47, 0, 0, 19, "CS+3 + AnimalMastery+2 temps deferred P5 TODO kept; psi-immune-except deferred P5"),
    (304, "Haemodyls", 49, 47, 0, 0, 19, "psi-immune-except deferred P5 TODO kept; AnimalMastery+2 temp deferred P5; pre-combat -1 prose + mech-item TODO kept P2"),
    (310, "Zantaz", 50, 46, 0, 0, 186, "psi-immune-all deferred P5 TODO kept; magical-sword-bonus sentence deferred P5"),
    (318, "Muntaag swarm", 47, 40, 0, 0, 285, "psychic-susceptible double-bonuses deferred P5 (marker note; no draft TODO)"),
    (345, "Haemodyls", 49, 47, 0, 0, 19, "psi-immune-except deferred P5 TODO kept; AnimalMastery+2 temp deferred P5"),
]

PATCHES = {}

for (sid, name, cs, end, ev, evr, win, note) in COMBAT:
    call = '-> combat("%s", %d, %d, %d, %d, 0) ->\n' % (name, cs, end, ev, evr)
    cmt = "// P1: verified combat CS%d END%d (win->%d)%s\n" % (
        cs, end, win, ("; " + note) if note else "")
    PATCHES[sid] = [('str', call, cmt + call)]

# Skarn-Ska possession-conditional whole-combat deltas (combat_temp, B18
# sects98/344 form). Possession VAR b20_has_skarn_ska has 0 setters at P1
# (take coded at P2, sect307->50); deltas are inert until then. Sects64/185
# keep TODO(temp-mods) for the deferred Blue Diamond +3 (and threshold-stop
# clone) at P5; sect211's temp-mods TODO is consumed (Skarn is its sole temp).
PATCHES[64] = [('str', '-> combat("Huan\u2019zhor the Dragonlord", 56, 60, 1, 0, 0) ->\n',
                '// P1: Skarn-Ska +2 whole if possessed (temp delta; b20_has_skarn_ska setter P2 sect307) + evade3 verified ("after first three rounds", evade->155; B19 sect311 form, P5 confirm) (win/threshold-stop->344, threshold clone deferred P5; Blue Diamond+3 + psi-immune-except-Kai-blast/Kai-ray TODOs kept P5)\n'
                '~ temp delta64 = 0\n{ b20_has_skarn_ska == 1:\n    ~ delta64 = 2\n}\n'
                '-> combat_temp("Huan\u2019zhor the Dragonlord", 56, 60, 1, 3, 0, delta64, 99) ->\n')]
PATCHES[185] = [('str', '-> combat("Huan\u2019zhor the Dragonlord", 56, 60, 0, 0, 0) ->\n',
                 '// P1: Skarn-Ska +2 whole if possessed (temp delta; b20_has_skarn_ska setter P2 sect307) (win/threshold-stop->70, threshold clone deferred P5; Blue Diamond+3 + psi-immune-except-Kai-blast/Kai-ray + 1-link-other TODOs kept P5/P2)\n'
                 '~ temp delta185 = 0\n{ b20_has_skarn_ska == 1:\n    ~ delta185 = 2\n}\n'
                 '-> combat_temp("Huan\u2019zhor the Dragonlord", 56, 60, 0, 0, 0, delta185, 99) ->\n')]
PATCHES[211] = [('str', '// TODO(temp-mods)\n-> combat("Kekataag the Avenger", 60, 58, 0, 0, 0) ->\n',
                 '// P1: Skarn-Ska +3 whole if possessed (temp delta; b20_has_skarn_ska setter P2 sect307) (win->29; temp-mods TODO consumed, fully coded here)\n'
                 '~ temp delta211 = 0\n{ b20_has_skarn_ska == 1:\n    ~ delta211 = 3\n}\n'
                 '-> combat_temp("Kekataag the Avenger", 60, 58, 0, 0, 0, delta211, 99) ->\n')]

# Hand-silent RNT bands: sid -> (comment mods text, body)
def _band(sid, comment, body, dests):
    PATCHES[sid] = [('regex', _bands_regex(dests),
                     "// P1: %s (boring silent)\n" % comment + body)]

_band(6, "KaiAlchemy+2 END>=15+1 END<=8-1 <=3->346 else->12",
      _rnt2(_gm("KaiAlchemy", 2) + _end_ge(15, 1) + _end_le(8, 1), 3, 346, 12), [346, 12])
_band(9, "Assimilance+1 GrandHuntmastery+1 END<=10-2 <=4->241 else->196",
      _rnt2(_gm("Assimilance", 1) + _gm("GrandHuntmastery", 1) + _end_le(10, 2), 4, 241, 196), [241, 196])
_band(17, "GrandPathsmanship+2 <=5->93 else->235",
      _rnt2(_gm("GrandPathsmanship", 2), 5, 93, 235), [93, 235])
_band(37, "END>=16+1 END<=10-1 <=3->262 else->338",
      _rnt2(_end_ge(16, 1) + _end_le(10, 1), 3, 262, 338), [262, 338])
_band(43, "Assimilance+2 <=4->312 else->277",
      _rnt2(_gm("Assimilance", 2), 4, 312, 277), [312, 277])
_band(51, "GWM-with-Bow+5 <=7->175 else->203",
      _rnt2("{ b20_gwm_bow() == 1:\n    ~ roll = roll + 5\n}\n", 7, 175, 203), [175, 203])
_band(57, "Assimilance+2 GrandHuntmastery-or-GrandPathsmanship+1 rank-above-GrandGuardian+1/level <=3->189 else->116",
      _rnt2(_gm("Assimilance", 2) + _or2("GrandHuntmastery", "GrandPathsmanship", 1) + _rank_above(57, 5), 3, 189, 116), [189, 116])
_band(66, "Assimilance+3 GrandHuntmastery+2 END<=10-1 <=6->25 else->95",
      _rnt2(_gm("Assimilance", 3) + _gm("GrandHuntmastery", 2) + _end_le(10, 1), 6, 25, 95), [25, 95])
_band(130, "GrandHuntmastery+1 <=4->15 else->328",
      _rnt2(_gm("GrandHuntmastery", 1), 4, 15, 328), [15, 328])
_band(133, "END>=16+1 END<=10-1 <=2->262 else->338",
      _rnt2(_end_ge(16, 1) + _end_le(10, 1), 2, 262, 338), [262, 338])
_band(161, "Assimilance+1 GrandHuntmastery+1 <=4->136 else->340",
      _rnt2(_gm("Assimilance", 1) + _gm("GrandHuntmastery", 1), 4, 136, 340), [136, 340])
_band(166, "GrandPathsmanship+2 <=3->231 else->217",
      _rnt2(_gm("GrandPathsmanship", 2), 3, 231, 217), [231, 217])
_band(173, "GrandHuntmastery-or-Assimilance+1 <=5->83 else->39",
      _rnt2(_or2("GrandHuntmastery", "Assimilance", 1), 5, 83, 39), [83, 39])
_band(178, "KaiSurge-and-GrandNexus+3 <=5->323 else->191",
      _rnt2(_dual("KaiSurge", "GrandNexus", 3), 5, 323, 191), [323, 191])
_band(181, "GrandPathsmanship+1 GrandHuntmastery+1(add-another) <=2->342 <=7->117 else->221 (pre-pick -2 END prose deferred P2; R4: GH mod restored, missed at P1)",
      _rnt3(_gm("GrandPathsmanship", 1) + _gm("GrandHuntmastery", 1), 2, 7, 342, 117, 221), [342, 117, 221])
_band(184, "Assimilance+2 <=4->206 else->154",
      _rnt2(_gm("Assimilance", 2), 4, 206, 154), [206, 154])
_band(208, "END>=20+1 SunThane-or-higher-rank+1 <=6->169 else->87 (R4: rank mod restored, missed at P1)",
      _rnt2(_end_ge(20, 1) + "{ b20_is_sun_thane() == 1:\n    ~ roll = roll + 1\n}\n", 6, 169, 87), [169, 87])
_band(247, "rank-above-GrandGuardian+1/level <=6->167 else->236",
      _rnt2(_rank_above(247, 5), 6, 167, 236), [167, 236])
_band(250, "Telegnosis+3 <=4->77 else->327",
      _rnt2(_gm("Telegnosis", 3), 4, 77, 327), [77, 327])
_band(264, "Assimilance+3 GrandHuntmastery+2 END<=10-1 <=6->25 else->95",
      _rnt2(_gm("Assimilance", 3) + _gm("GrandHuntmastery", 2) + _end_le(10, 1), 6, 25, 95), [25, 95])
_band(271, "GWM-with-Bow+5 <=7->291 else->222",
      _rnt2("{ b20_gwm_bow() == 1:\n    ~ roll = roll + 5\n}\n", 7, 291, 222), [291, 222])
_band(300, "KaiAlchemy-or-MagiMagic+3 Assimilance+2 GrandHuntmastery-or-GrandPathsmanship+1 <=4->233 <=7->110 else->322",
      _rnt3(_or2("KaiAlchemy", "MagiMagic", 3) + _gm("Assimilance", 2) + _or2("GrandHuntmastery", "GrandPathsmanship", 1), 4, 7, 233, 110, 322), [233, 110, 322])
_band(306, "GrandHuntmastery-or-Assimilance+1 <=5->83 else->39",
      _rnt2(_or2("GrandHuntmastery", "Assimilance", 1), 5, 83, 39), [83, 39])
_band(308, "GrandPathsmanship+2 <=4->93 else->235",
      _rnt2(_gm("GrandPathsmanship", 2), 4, 93, 235), [93, 235])
_band(317, "Assimilance+3 GrandHuntmastery+2 END<=10-1 <=6->25 else->95",
      _rnt2(_gm("Assimilance", 3) + _gm("GrandHuntmastery", 2) + _end_le(10, 1), 6, 25, 95), [25, 95])
_band(324, "Assimilance+1 GrandNexus+2 END<=9-2 <=3->168 else->81",
      _rnt2(_gm("Assimilance", 1) + _gm("GrandNexus", 2) + _end_le(9, 2), 3, 168, 81), [168, 81])
_band(335, "KaiScreen+2 rank-above-SunKnight+1/level <=2->292 <=7->34 else->152 (R4: per-level mod restored, missed at P1)",
      _rnt3(_gm("KaiScreen", 2) + _rank_above(335, 6), 2, 7, 292, 34, 152), [292, 34, 152])

# Draft silent-auto RNTs: verified-plain marker (sect273) + mod splices.
def _silent(sid, comment):
    PATCHES[sid] = [('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
                     '// P1: %s (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()' % comment)]

def _splice(sid, comment, thr, mods):
    PATCHES[sid] = [('str', '~ temp roll = roll_rnt()\n// silent RNT (boring turn-to, no stakes text)\n{roll <= %d:' % thr,
                     '// P1: %s (boring silent)\n~ temp roll = roll_rnt()\n' % comment + mods
                     + '// silent RNT (boring turn-to, no stakes text)\n{roll <= %d:' % thr)]

_silent(273, "verified plain <=4->58 else->153")
_splice(42, "END<=10-1 END>=20+1 <=4->148 else->14", 4, _end_le(10, 1) + _end_ge(20, 1))
_splice(62, "END<=10-1 END>=20+1 <=2->45 else->114", 2, _end_le(10, 1) + _end_ge(20, 1))
_splice(149, "END<=10-1 END>=20+1 <=3->284 else->31", 3, _end_le(10, 1) + _end_ge(20, 1))
_splice(162, "END<=15-2 <=4->94 else->120", 4, _end_le(15, 2))
_splice(205, "END<=10-1 END>=20+1 <=2->305 else->102", 2, _end_le(10, 1) + _end_ge(20, 1))
_splice(240, "END<=12-2 <=4->94 else->120", 4, _end_le(12, 2))
_splice(333, "END<=12-1 GrandPathsmanship+2 <=3->55 else->2", 3, _end_le(12, 1) + _gm("GrandPathsmanship", 2))

# Loud pick-as-loss single-divert (sect144 banded).
PATCHES[144] = [('str', '// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect86\n',
                '// P1: pick 0-4 lost4 / 5-9 lost5 (loud) ->86\n'
                '~ temp pick144 = roll_rnt()\n{"\"}**You pick {pick144}.**\n'
                '~ temp loss144 = 5\n{ pick144 <= 4:\n    ~ loss144 = 4\n}\n'
                + _loud_loss_lines(144) + '-> sect86\n')]

# Loud pick-as-loss before uncoded choice legs (gates/names are P2/P5 scope;
# B19 sects17/284 form). Sects15/83: Deliverance reduces the loss by 1
# (possession-coded, floored at 0 per B19 sect17 R1 form).
def _pick_loss_prechoice(sid, comment, mod_lines):
    PATCHES[sid] = [('str', '// TODO(hand-rnt)\n',
                     '// P1: %s (loud) before choice legs\n' % comment
                     + '~ temp pick%d = roll_rnt()\n' % sid
                     + '{"\"}**You pick {pick%d}.**\n' % sid
                     + '{ pick%d == 0:\n    ~ pick%d = 10\n}\n' % (sid, sid)
                     + mod_lines
                     + '~ temp loss%d = pick%d\n' % (sid, sid)
                     + '{ loss%d < 0:\n    ~ loss%d = 0\n}\n' % (sid, sid)
                     + '~ lw_end = lw_end - loss%d\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n' % sid
                     + '{loss%d > 0:\n    {"\"}**Lost {loss%d} END. (END: {lw_end})**\n}\n' % (sid, sid))]

_pick_loss_prechoice(15, "pick(0=10) Deliverance-1 END lost",
                     "{ b20_has_gm(Deliverance) == 1:\n    ~ pick15 = pick15 - 1\n}\n")
_pick_loss_prechoice(83, "pick(0=10) Deliverance-1 END lost",
                     "{ b20_has_gm(Deliverance) == 1:\n    ~ pick83 = pick83 - 1\n}\n")

# Sect229 parity loss (B18 sect128 form: explicit even list).
PATCHES[229] = [('str', '// TODO(hand-rnt)\n',
                 '// P1: pick odd lost3 / even(0,2,4,6,8) lost5 (loud) before choice legs\n'
                 '~ temp pick229 = roll_rnt()\n{"\"}**You pick {pick229}.**\n'
                 '~ temp loss229 = 3\n{ pick229 == 0 or pick229 == 2 or pick229 == 4 or pick229 == 6 or pick229 == 8:\n    ~ loss229 = 5\n}\n'
                 + _loud_loss_lines(229))]

# Platinum Amulet restores (sects48/281/303 identical source form):
# pick(0=10), doubled, restored capped at lw_end_max, loud. Amulet
# possession is an entry-leg condition coded at P2 (in-book-only);
# sect48's separate Deliverance +20 prose restore deferred P2.
def _platinum_restore(sid, note):
    PATCHES[sid] = [('str', '// TODO(hand-rnt)\n',
                     '// P1: Platinum restore pick(0=10)x2 capped lw_end_max (loud) before choice legs (%s)\n' % note
                     + '~ temp pick%d = roll_rnt()\n' % sid
                     + '{"\"}**You pick {pick%d}.**\n' % sid
                     + '{ pick%d == 0:\n    ~ pick%d = 10\n}\n' % (sid, sid)
                     + '~ temp gain%d = pick%d + pick%d\n~ lw_end = lw_end + gain%d\n' % (sid, sid, sid, sid)
                     + '{ lw_end > lw_end_max:\n    ~ lw_end = lw_end_max\n}\n'
                     + '{"\"}**Restored END to {lw_end}.**\n')]

_platinum_restore(48, "amulet entry gate P2; Deliverance +20 prose restore deferred P2")
_platinum_restore(281, "amulet entry gate P2")
_platinum_restore(303, "amulet entry gate P2")

# Numbered-entry puzzle diverts (B17/B19 riddle pattern): correct-answer
# choice added, incorrect-or-cannot choice keeps the draft wrong leg.
def _puzzle(sid, answer, wrong):
    PATCHES[sid] = [('regex', r'// TODO\(1-link-other\)\n[^\n]*\n-> sect%d\n' % wrong,
                     '// P1: numbered divert coded: Answer %d correct (answer-sect footnote), Incorrect-or-cannot ->%d kept\n'
                     '+ [Answer %d.] **Answer %d.** -> sect%d\n'
                     '+ [Incorrect or cannot answer.] **Incorrect or cannot answer.** -> sect%d\n'
                     % (answer, wrong, answer, answer, answer, wrong))]

_puzzle(239, 10, 172)

# Sects297/338: source has NO outgoing link (draft terminal -> game_over
# is the doomed-eternity incorrect/cannot leg). Correct leg ->57 is the
# item-number total (6+20+31); possession sum gate + sect57 erases P2.
def _sum_puzzle(sid):
    PATCHES[sid] = [('str', '// TODO(mech-item)\n-> game_over\n',
                     '// P1: numbered divert coded: Answer 57 correct (total 6+20+31, sect57 footnote; item-possession sum gate + sect57 erases deferred P2), Incorrect-or-cannot ->game_over kept (source doomed-eternity leg)\n'
                     '// TODO(mech-item)\n'
                     '+ [Answer 57.] **Answer 57.** -> sect57\n'
                     '+ [Incorrect or cannot answer.] **Incorrect or cannot answer.** -> game_over\n')]

_sum_puzzle(297)
_sum_puzzle(338)

def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 20 first")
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
