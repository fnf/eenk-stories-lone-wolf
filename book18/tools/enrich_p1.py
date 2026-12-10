#!/usr/bin/env python3
"""P1 combat/RNT enrichment for Book 18 draft (idempotent, stdlib only).

Combat + RNT mechanics per draft structure (verified vs B18 sect raw for
thresholds/modifiers and vs GM frontmatter for discipline numbers:
Grand Weaponmastery +5 replacing retained Weaponmastery +3, GWM-with-Bow
RNT +5, Kai-surge +8/-1 END>6 exclusive with Psi-surge/Mindblast,
Deliverance +20 at END<=8 once-per-book, retained Psi-surge +4/-2 and
Mindblast +2; rank ladder Defender=4/Guardian=5/SunKnight=6/SunLord=7/
SunThane=8/GrandThane=9).
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (regex for generated labels, Ink code context,
divert targets and TODO comments) exactly like the Book 17 pass.

Requires book18/rules.ink P1 extensions (combat/temp/win_branch/
capped/threshold clones, b18_effective_cs, b18_has_gm/b18_has_retained,
b18_gwm_bow, b18_is_sun_knight/b18_is_sun_lord/b18_is_sun_thane,
B18 sect-local flags) before inklecate. Emitted Ink uses bare or
guarded **bold**; tools/fix_bold_cond.py guards it later.

B18 deltas vs the Book 17 pass (decisions.log p1-*): Sommerswerd is
barred NOWHERE (no b18_somm_barred setters; instead a conditional
Sommerswerd +4 CS whole-combat temp at sects98/344 stacking on the
toolkit +8); psychic immunity except Kai-surge/Kai-blast at sects
9/73/98/144/172/216/239/304/306 (b18_psi_immune, no kai_immune
setters); no two-handed gate and no undead-double setters; Jewelled
Mace +3 CS whole-combat temp iff possessed at sects39/253; player
-4 CS whole-combat temp at sect278; sect303 is a 1-round capped
fight branched on recorded END losses (new combat_capped clone);
sect33 branches on win <=3 rounds; GWM-Bow RNT modifier exists at
sect297 (b18_gwm_bow, 1 call site; Book 17 census had 0). No riddle
numbered diverts in B18 (0-hook; sect344 footnote ->98 creates no
new edge, sect98 already reachable).

Deferred at P1 (decisions.log): gates/takes/meals/gold/nav and
readability splits are P2 scope (remaining TODO markers preserved);
Grand Thane wizard tier (9 disciplines/GWM7) is P3 scope (rank
helpers only here, no Grand Thane helper yet); bow entry
gates/spends are a later bow phase. All landed: gates/takes at P2,
Grand Thane wizard tier + helper at P3, bow gates/spends at P4 [R3 hygiene].

Idempotent: knots already containing a `// P1:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK18 = HERE.parent
FULL = BOOK18 / "build" / "full"
CHUNKS = book_paths(BOOK18).chunks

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

def _preloss(n):
    """Pre-combat END loss stanza (death-guarded, loud print)."""
    return ("~ lw_end = lw_end - %d\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n"
            "{\"\"}**Lost %d END. (END: {lw_end})**\n" % (n, n))

def _gm(disc, amt):
    return "{ b18_has_gm(%s) == 1:\n    ~ roll = roll + %d\n}\n" % (disc, amt)

def _rank5(sid):
    """+1 per GM-discipline level above Kai Grand Guardian (5)."""
    return ("~ temp gc%d = b18_gm_count()\n{ gc%d > 5:\n    ~ roll = roll + gc%d - 5\n}\n"
            % (sid, sid, sid))

# Telegnosis+SunLord-or-higher +2, GrandHuntmastery +2, AnimalMastery +1
# (identical mod sentence x3 at sects41/93/159).
T410 = ("{ b18_has_gm(Telegnosis) == 1 and b18_is_sun_lord() == 1:\n    ~ roll = roll + 2\n}\n"
        + _gm("GrandHuntmastery", 2) + _gm("AnimalMastery", 1))

PATCHES = {
    9: [('str', '// TODO(immunity)\n// TODO(mech-item)\n-> combat("Prince Lutha (with Ring of Power)", 54, 39, 0, 0, 0) ->\n',
         '// TODO(mech-item)\n// P1: immune except Kai-surge/Kai-blast (win->89)\n~ b18_psi_immune = 1\n-> combat("Prince Lutha (with Ring of Power)", 54, 39, 0, 0, 0) ->\n')],
    10: [('str', '// TODO(mech-item)\n// TODO(hand-rnt)\n+ [If your total score is now 2 or less.] **If your total score is now 2 or less.** -> sect258\n+ [If it is 3 or more.] **If it is 3 or more.** -> sect134\n',
          '// TODO(mech-item)\n// P1: GrandHuntmastery+3 GrandNexus+2 GrandPathsmanship+1 END<=11-1 <=2->258 else->134 (boring silent)\n'
          + _rnt2(_gm("GrandHuntmastery", 3) + _gm("GrandNexus", 2) + _gm("GrandPathsmanship", 1)
                  + "{ lw_end <= 11:\n    ~ roll = roll - 1\n}\n", 2, 258, 134))],
    16: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect278\n\+ \[[^\n]*?-> sect183\n\+ \[[^\n]*?-> sect107\n',
          '// P1: verified plain <=1->278 <=6->183 else->107 (boring silent)\n' + _rnt3("", 1, 6, 278, 183, 107))],
    19: [('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// P1: verified plain <=6->81 else->229 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()')],
    22: [('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// P1: verified plain <=3->310 else->105 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()')],
    26: [('str', '-> combat("Bargee (master thief)", 36, 25, 0, 0, 0) ->\n',
          '// P1: verified plain (win->199)\n-> combat("Bargee (master thief)", 36, 25, 0, 0, 0) ->\n')],
    33: [('str', '-> combat("Eldenoran Horse-scouts", 34, 38, 0, 0, 0) ->\n',
          '// P1: verified plain; win rounds split (win<=3->85 else->160)\n-> combat("Eldenoran Horse-scouts", 34, 38, 0, 0, 0) ->\n'),
         ('str', '+ [Win and the combat lasts three rounds or less.] **Win and the combat lasts three rounds or less.** -> sect85\n+ [Win and the combat lasts four rounds or more.] **Win and the combat lasts four rounds or more.** -> sect160\n',
          '{ b18_win_rounds <= 3:\n    -> sect85\n- else:\n    -> sect160\n}\n')],
    39: [('str', '// TODO(temp-mods)\n-> combat("Ghost of Roark", 48, 30, 0, 0, 0) ->\n',
          '// P1: Jewelled Mace +3 whole if possessed (win->146)\n~ temp delta39 = 0\n{ b18_has_jewelled_mace == 1:\n    ~ delta39 = 3\n}\n-> combat_temp("Ghost of Roark", 48, 30, 0, 0, 0, delta39, 99) ->\n')],
    41: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect21\n\+ \[[^\n]*?-> sect230\n',
          '// P1: Telegnosis+SunLord+2 GrandHuntmastery+2 AnimalMastery+1 <=2->21 else->230 (boring silent)\n' + _rnt2(T410, 2, 21, 230))],
    50: [('str', '// TODO(evade-rounds)\n-> combat("Duadon guardsmen", 42, 42, 1, 4, 0) ->\n',
          '// P1: verified plain evade4 (win->290 evade->335)\n-> combat("Duadon guardsmen", 42, 42, 1, 4, 0) ->\n')],
    52: [('str', '-> combat("Castle Guardsmen (impostors)", 48, 48, 0, 0, 0) ->\n',
          '// P1: pre-4 END (healing transmitted to injured foot) verified plain (win->93)\n' + _preloss(4)
          + '-> combat("Castle Guardsmen (impostors)", 48, 48, 0, 0, 0) ->\n')],
    57: [('str', '-> combat("Eldenoran Assault Troops", 39, 42, 0, 0, 0) ->\n',
          '// P1: verified plain (win->324)\n-> combat("Eldenoran Assault Troops", 39, 42, 0, 0, 0) ->\n')],
    58: [('str', '-> combat("Lavas", 49, 45, 0, 0, 0) ->\n',
          '// P1: verified plain (win->49)\n-> combat("Lavas", 49, 45, 0, 0, 0) ->\n')],
    63: [('str', '// TODO(evade-rounds)\n-> combat("Eldenoran Brigands", 46, 41, 1, 4, 0) ->\n',
          '// P1: verified plain evade4 (win->109 evade->182)\n-> combat("Eldenoran Brigands", 46, 41, 1, 4, 0) ->\n')],
    65: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect53\n\+ \[[^\n]*?-> sect298\n',
          '// P1: Assimilance+2 GrandPathsmanship+1 <=3->53 else->298 (boring silent)\n'
          + _rnt2(_gm("Assimilance", 2) + _gm("GrandPathsmanship", 1), 3, 53, 298))],
    70: [('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// P1: verified plain <=5->163 else->125 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()')],
    72: [('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// P1: verified plain <=4->219 else->301 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()')],
    73: [('str', '// TODO(immunity)\n-> combat("Eldenoran War-dogs (in blood-frenzy)", 42, 47, 0, 0, 0) ->\n',
          '// P1: immune except Kai-surge/Kai-blast (win->295)\n~ b18_psi_immune = 1\n-> combat("Eldenoran War-dogs (in blood-frenzy)", 42, 47, 0, 0, 0) ->\n')],
    93: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect21\n\+ \[[^\n]*?-> sect230\n',
          '// P1: Telegnosis+SunLord+2 GrandHuntmastery+2 AnimalMastery+1 <=2->21 else->230 (boring silent)\n' + _rnt2(T410, 2, 21, 230))],
    98: [('str', '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Vaxagore", 56, 52, 0, 0, 0) ->\n',
          '// P1: restore all END lost so far + immune except Kai-surge/Kai-blast + Sommerswerd Plane-of-Darkness +4 whole if possessed (stacks toolkit +8) (win->288)\n'
          '~ lw_end = lw_end_max\n{""}**Restored END to {lw_end}.**\n~ b18_psi_immune = 1\n~ temp delta98 = 0\n{ has_sommerswerd() == 1:\n    ~ delta98 = 4\n}\n-> combat_temp("Vaxagore", 56, 52, 0, 0, 0, delta98, 99) ->\n')],
    101: [('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
           '// P1: verified plain <=4->219 else->301 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()')],
    107: [('str', '-> combat("Eldenoran Ambushers", 38, 42, 0, 0, 0) ->\n',
           '// P1: verified plain (win->285)\n-> combat("Eldenoran Ambushers", 38, 42, 0, 0, 0) ->\n')],
    127: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect272\n\+ \[[^\n]*?-> sect29\n\+ \[[^\n]*?-> sect141\n',
           '// P1: rank-above-GrandGuardian +1/level <=5->272 <=8->29 else->141 (boring silent)\n' + _rnt3(_rank5(127), 5, 8, 272, 29, 141))],
    128: [('str', '// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect193\n',
           '// P1: pick even(0,2,4,6,8) lost10 odd lost6 (loud) ->193\n~ temp pick128 = roll_rnt()\n{""}**You pick {pick128}.**\n~ temp loss128 = 6\n{ pick128 == 0 or pick128 == 2 or pick128 == 4 or pick128 == 6 or pick128 == 8:\n    ~ loss128 = 10\n}\n~ lw_end = lw_end - loss128\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{""}**Lost {loss128} END. (END: {lw_end})**\n-> sect193\n')],
    137: [('str', '-> combat("Castle Guardsmen (impostors)", 48, 48, 0, 0, 0) ->\n',
           '// P1: pre-12 END (fall) then pre-further-4 END (healing transmitted) verified plain (win->93)\n' + _preloss(12) + _preloss(4)
           + '-> combat("Castle Guardsmen (impostors)", 48, 48, 0, 0, 0) ->\n')],
    141: [('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
           '// P1: verified plain <=4->139 else->233 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()')],
    143: [('str', '// TODO(mech-item)\n// TODO(hand-rnt)\n+ [If your total score is now 3 or less.] **If your total score is now 3 or less.** -> sect223\n+ [If it is 4 or more.] **If it is 4 or more.** -> sect329\n',
           '// TODO(mech-item)\n// P1: Rope+2 GrandHuntmastery+1 <=3->223 else->329 (boring silent)\n'
           + _rnt2("{ b18_has_rope == 1:\n    ~ roll = roll + 2\n}\n" + _gm("GrandHuntmastery", 1), 3, 223, 329))],
    144: [('str', '// TODO(immunity)\n-> combat("Hounds of Vikkak", 50, 50, 0, 0, 0) ->\n',
           '// P1: immune except Kai-surge/Kai-blast (win->45)\n~ b18_psi_immune = 1\n-> combat("Hounds of Vikkak", 50, 50, 0, 0, 0) ->\n')],
    153: [('str', '~ temp roll = roll_rnt()\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 2:',
           '// P1: END<=12 -1, END>=13 +1 <=2->34 else->213 (boring silent)\n~ temp roll = roll_rnt()\n{ lw_end <= 12:\n    ~ roll = roll - 1\n}\n{ lw_end >= 13:\n    ~ roll = roll + 1\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 2:')],
    155: [('str', '-> combat("Thieves of Varetta", 36, 40, 0, 0, 0) ->\n',
           '// P1: verified plain (win->222)\n-> combat("Thieves of Varetta", 36, 40, 0, 0, 0) ->\n')],
    159: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect21\n\+ \[[^\n]*?-> sect230\n',
           '// P1: Telegnosis+SunLord+2 GrandHuntmastery+2 AnimalMastery+1 <=2->21 else->230 (boring silent)\n' + _rnt2(T410, 2, 21, 230))],
    160: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect224\n\+ \[[^\n]*?-> sect14\n',
           '// P1: Assimilance+3 GrandHuntmastery+1 <=4->224 else->14 (boring silent)\n'
           + _rnt2(_gm("Assimilance", 3) + _gm("GrandHuntmastery", 1), 4, 224, 14))],
    162: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect117\n\+ \[[^\n]*?-> sect6\n',
           '// P1: rank-above-GrandGuardian +1/level <=3->117 else->6 (boring silent)\n' + _rnt2(_rank5(162), 3, 117, 6))],
    163: [('str', '// TODO(hand-rnt)\n+ [If your total is now 4 or less.] **If your total is now 4 or less.** -> sect65\n+ [If it is 5 or more.] **If it is 5 or more.** -> sect116\n',
           '// P1: Sabito-or-KaiAlchemy+3 (both +6 total) GrandNexus+1 <=4->65 else->116 (boring silent)\n'
           + _rnt2("{ b18_has_sabito == 1 or b18_has_gm(KaiAlchemy) == 1:\n    ~ roll = roll + 3\n}\n{ b18_has_sabito == 1 and b18_has_gm(KaiAlchemy) == 1:\n    ~ roll = roll + 3\n}\n" + _gm("GrandNexus", 1), 4, 65, 116))],
    165: [('str', '-> combat("Lavas", 48, 46, 0, 0, 0) ->\n',
           '// P1: verified plain (win->282)\n-> combat("Lavas", 48, 46, 0, 0, 0) ->\n')],
    167: [('str', '-> combat("Eldenoran Thug (drunk)", 30, 30, 0, 0, 0) ->\n',
           '// P1: verified plain (win->333)\n-> combat("Eldenoran Thug (drunk)", 30, 30, 0, 0, 0) ->\n')],
    172: [('str', '// TODO(immunity)\n// TODO(mech-item)\n-> combat("Prince Lutha (with Ring of Power)", 54, 39, 0, 0, 0) ->\n',
           '// TODO(mech-item)\n// P1: pre-3 END (psychic wave) + immune except Kai-surge/Kai-blast (win->89)\n' + _preloss(3)
           + '~ b18_psi_immune = 1\n-> combat("Prince Lutha (with Ring of Power)", 54, 39, 0, 0, 0) ->\n')],
    178: [('str', '-> combat("Lavas", 48, 46, 0, 0, 0) ->\n',
           '// P1: verified plain (win->49)\n-> combat("Lavas", 48, 46, 0, 0, 0) ->\n')],
    183: [('str', '-> combat("Eldenoran Ambushers", 38, 42, 0, 0, 0) ->\n',
           '// P1: pre-2 END (landing) verified plain (win->285)\n' + _preloss(2)
           + '-> combat("Eldenoran Ambushers", 38, 42, 0, 0, 0) ->\n')],
    192: [('str', '-> combat("Lavas", 48, 46, 0, 0, 0) ->\n',
           '// P1: verified plain (win->282)\n-> combat("Lavas", 48, 46, 0, 0, 0) ->\n')],
    195: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect179\n\+ \[[^\n]*?-> sect214\n\+ \[[^\n]*?-> sect266\n',
           '// P1: rank-above-GrandGuardian +1/level <=4->179 <=8->214 else->266 (boring silent)\n' + _rnt3(_rank5(195), 4, 8, 179, 214, 266))],
    207: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect248\n\+ \[[^\n]*?-> sect197\n',
           '// P1: KaiScreen+3 <=5->248 else->197 (boring silent)\n' + _rnt2(_gm("KaiScreen", 3), 5, 248, 197))],
    216: [('str', '// TODO(immunity)\n-> combat("Eldenoran war-dogs (in blood-frenzy)", 42, 47, 0, 0, 0) ->\n',
           '// P1: immune except Kai-surge/Kai-blast (win->295)\n~ b18_psi_immune = 1\n-> combat("Eldenoran war-dogs (in blood-frenzy)", 42, 47, 0, 0, 0) ->\n')],
    239: [('str', '// TODO(immunity)\n-> combat("Vaxagore", 52, 50, 0, 0, 0) ->\n',
           '// P1: immune except Kai-surge/Kai-blast (win->288)\n~ b18_psi_immune = 1\n-> combat("Vaxagore", 52, 50, 0, 0, 0) ->\n')],
    248: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect332\n\+ \[[^\n]*?-> sect27\n',
           '// P1: Assimilance+1 <=4->332 else->27 (boring silent)\n' + _rnt2(_gm("Assimilance", 1), 4, 332, 27))],
    252: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect312\n\+ \[[^\n]*?-> sect286\n',
           '// P1: rank-above-GrandGuardian +1/level <=7->312 else->286 (boring silent)\n' + _rnt2(_rank5(252), 7, 312, 286))],
    253: [('str', '// TODO(temp-mods)\n-> combat("Ghost of Roark", 48, 30, 0, 0, 0) ->\n',
           '// P1: pre-5 END (psychic shock) + Jewelled Mace +3 whole if possessed (win->146)\n' + _preloss(5)
           + '~ temp delta253 = 0\n{ b18_has_jewelled_mace == 1:\n    ~ delta253 = 3\n}\n-> combat_temp("Ghost of Roark", 48, 30, 0, 0, 0, delta253, 99) ->\n')],
    269: [('str', '-> combat("Castle Guardsmen (impostors)", 48, 48, 0, 0, 0) ->\n',
           '// P1: pre-3 END (healing transmitted to injured foot) verified plain (win->159)\n' + _preloss(3)
           + '-> combat("Castle Guardsmen (impostors)", 48, 48, 0, 0, 0) ->\n')],
    273: [('str', '-> combat("Castle Guardsmen (impostors)", 48, 48, 0, 0, 0) ->\n',
           '// P1: pre-3 END (healing transmitted to injured foot) verified plain (win->93)\n' + _preloss(3)
           + '-> combat("Castle Guardsmen (impostors)", 48, 48, 0, 0, 0) ->\n')],
    278: [('str', '// TODO(temp-mods)\n-> combat("Eldenoran Ambushers", 38, 42, 0, 0, 0) ->\n',
           '// P1: pre-4 END (fall) + temp -4 CS whole (fall) (win->285)\n' + _preloss(4)
           + '-> combat_temp("Eldenoran Ambushers", 38, 42, 0, 0, 0, -4, 99) ->\n')],
    281: [('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
           '// P1: verified plain <=3->7 else->68 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()')],
    291: [('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
           '// P1: verified plain <=4->139 else->233 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()')],
    296: [('str', '// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect43\n',
           '// P1: pick(0=10)=END lost (loud) ->43 [R3: raw pick printed before the 0=10 remap]\n~ temp pick296 = roll_rnt()\n{""}**You pick {pick296}.**\n{ pick296 == 0:\n    ~ pick296 = 10\n}\n~ lw_end = lw_end - pick296\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{""}**Lost {pick296} END. (END: {lw_end})**\n-> sect43\n')],
    297: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect242\n\+ \[[^\n]*?-> sect173\n\+ \[[^\n]*?-> sect102\n',
           '// P1: GWM-with-Bow+5 GrandNexus+2 Telegnosis+1 <=7->242 <=9->173 else->102 (boring silent) [R1 fix: source band is 8-9, was coded <=8]\n'
           + _rnt3("{ b18_gwm_bow() == 1:\n    ~ roll = roll + 5\n}\n" + _gm("GrandNexus", 2) + _gm("Telegnosis", 1), 7, 9, 242, 173, 102))],
    303: [('str', '-> combat("Lavas", 45, 45, 0, 0, 0) ->\n',
           '// P1: capped 1 round, branch on recorded END losses (LW loss>foe loss->263 else->226)\n-> combat_capped("Lavas", 45, 45, 0, 0, 0, 1) ->\n'),
          ('str', '+ [If in this single round of combat you lose more ENDURANCE points than your enemy.] **If in this single round of combat you lose more ENDURANCE points than your enemy.** -> sect263\n+ [If the loss is identical.] **If the loss is identical.** -> sect226\n',
           '{ b18_capped_lw_loss > b18_capped_foe_loss:\n    -> sect263\n- else:\n    -> sect226\n}\n')],
    304: [('str', '// TODO(immunity)\n-> combat("Hounds of Vikkak", 45, 40, 0, 0, 0) ->\n',
           '// P1: immune except Kai-surge/Kai-blast (win->347)\n~ b18_psi_immune = 1\n-> combat("Hounds of Vikkak", 45, 40, 0, 0, 0) ->\n')],
    306: [('str', '// TODO(immunity)\n// TODO(mech-item)\n-> combat("Prince Lutha (with Ring of Power)", 54, 39, 0, 0, 0) ->\n',
           '// TODO(mech-item)\n// P1: immune except Kai-surge/Kai-blast (win->89)\n~ b18_psi_immune = 1\n-> combat("Prince Lutha (with Ring of Power)", 54, 39, 0, 0, 0) ->\n')],
    311: [('str', '-> combat("Eldenoran Thug (drunk)", 34, 34, 0, 0, 0) ->\n',
           '// P1: verified plain (win->333)\n-> combat("Eldenoran Thug (drunk)", 34, 34, 0, 0, 0) ->\n')],
    314: [('str', '-> combat("Lavas Sky Patrol", 55, 50, 0, 0, 0) ->\n',
           '// P1: verified plain (win->346)\n-> combat("Lavas Sky Patrol", 55, 50, 0, 0, 0) ->\n')],
    322: [('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
           '// P1: verified plain <=3->115 else->32 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()')],
    325: [('str', '// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect193\n',
           '// P1: pick even(0,2,4,6,8) lost5 odd lost3 (loud) ->193\n~ temp pick325 = roll_rnt()\n{""}**You pick {pick325}.**\n~ temp loss325 = 3\n{ pick325 == 0 or pick325 == 2 or pick325 == 4 or pick325 == 6 or pick325 == 8:\n    ~ loss325 = 5\n}\n~ lw_end = lw_end - loss325\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{""}**Lost {loss325} END. (END: {lw_end})**\n-> sect193\n')],
    328: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect314\n\+ \[[^\n]*?-> sect51\n',
           '// P1: Assimilance+2 GrandHuntmastery+1 <=3->314 else->51 (boring silent)\n'
           + _rnt2(_gm("Assimilance", 2) + _gm("GrandHuntmastery", 1), 3, 314, 51))],
    334: [('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
           '// P1: verified plain <=8->76 else->265 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()')],
    336: [('str', '// TODO(evade-rounds)\n-> combat("Eldenoran brigands", 50, 45, 1, 4, 0) ->\n',
           '// P1: verified plain evade4 (win->109 evade->182)\n-> combat("Eldenoran brigands", 50, 45, 1, 4, 0) ->\n')],
    341: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect73\n\+ \[[^\n]*?-> sect12\n',
           '// P1: GrandPathsmanship+2 GrandHuntmastery+1 <=4->73 else->12 (boring silent)\n'
           + _rnt2(_gm("GrandPathsmanship", 2) + _gm("GrandHuntmastery", 1), 4, 73, 12))],
    343: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect218\n\+ \[[^\n]*?-> sect87\n\+ \[[^\n]*?-> sect119\n',
           '// P1: Assimilance+3 GrandHuntmastery+2 KaiAlchemy+1 <=2->218 <=6->87 else->119 (boring silent)\n'
           + _rnt3(_gm("Assimilance", 3) + _gm("GrandHuntmastery", 2) + _gm("KaiAlchemy", 1), 2, 6, 218, 87, 119))],
    344: [('str', '-> combat("Lavas", 50, 45, 0, 0, 0) ->\n',
           '// P1: footnote sect98 cross-ref: Sommerswerd +4 whole if possessed (stacks toolkit +8) (win->145)\n~ temp delta344 = 0\n{ has_sommerswerd() == 1:\n    ~ delta344 = 4\n}\n-> combat_temp("Lavas", 50, 45, 0, 0, 0, delta344, 99) ->\n')],
}

def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 18 first")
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
