#!/usr/bin/env python3
"""P1 combat/RNT enrichment for Book 17 draft (idempotent, stdlib only).

Combat + RNT mechanics per draft structure (verified vs sect raw for
thresholds/modifiers and vs GM frontmatter for discipline numbers:
Grand Weaponmastery +5 replacing retained Weaponmastery +3, Kai-surge
+8/-1 END>6 exclusive with Psi-surge/Mindblast, Deliverance +20 at
END<=8 once-per-book, retained Psi-surge +4/-2 and Mindblast +2;
rank ladder Defender=4/Guardian=5/SunKnight=6/SunLord=7/SunThane=8).
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (regex for generated labels, Ink code context,
divert targets and TODO comments) exactly like the Book 16 pass.

Requires book17/rules.ink P1 extensions (combat/temp/win_branch/threshold
clones, b17_effective_cs, b17_has_gm/b17_has_retained, b17_gwm_bow,
b17_is_sun_knight/b17_is_sun_lord/b17_is_sun_thane, B17 sect-local flags)
before inklecate. Emitted Ink uses bare or guarded **bold**;
tools/fix_bold_cond.py guards it later.

Deferred at P1 (decisions.log): sects23/50/239/242 Sommerswerd-barred
footnote + sect275 hard bar coded here as +8 suppression (no wielded-
weapon state); two-handed gate sects67/137 coded here with the setter flag (bonus
interpretation rewritten at R1: qualified GWM+SunKnight+ normal bonus
incl two-handed; unqualified bonus only via a held 1H weapon); sect214
undead double coded here unconditional (fn13), other undead sects
(Kajarda 96/125/287 declarations) carry no double sentence and are NOT
doubled (sects110/167 Sommerswerd-vs-undead reminder double coded at R2); sect220 Dessi-stone double-vs-undead coded at P2 (item state; R3
no-stack guard vs the sects110/167 Somm double), Sun Thane tier attack
mechanics deferred WIZ/P10 and finally ruled entry-gates-only at P5
(enemy-side Kai-surge/Kai-blast scope flags coded here, 0 attack
hooks), gold/item payments coded at P2, bow entry gates coded at P4
(B16 P9 method; B17 RNT census has 0 GWM-Bow modifier sects).

Idempotent: knots already containing a `// P1:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK17 = HERE.parent
FULL = BOOK17 / "build" / "full"
CHUNKS = book_paths(BOOK17).chunks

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

def _mod(cond):
    return "{\n" % () + cond + "\n}\n"

GH3 = "{ b17_has_gm(GrandHuntmastery) == 1 or b17_has_gm(GrandPathsmanship) == 1:\n    ~ roll = roll + 3\n}\n"
GH2_GN2 = ("{ b17_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n"
           "{ b17_has_gm(GrandNexus) == 1:\n    ~ roll = roll + 2\n}\n")

PATCHES = {
    3: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect72\n\+ \[[^\n]*?-> sect308\n',
         '// P1: GrandHuntmastery-or-GrandPathsmanship +3 <=4->72 else->308 (boring silent)\n'
         + _rnt2(GH3, 4, 72, 308))],
    18: [('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// P1: verified plain <=4->332 else->224 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()')],
    19: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect65\n\+ \[[^\n]*?-> sect143\n',
          '// P1: rank-above-SunKnight +1/level <=7->65 else->143 (boring silent)\n'
          '~ temp roll = roll_rnt()\n~ temp gc19 = b17_gm_count()\n{ gc19 > 6:\n    ~ roll = roll + gc19 - 6\n}\n'
          '// silent RNT (boring turn-to, no stakes text)\n{roll <= 7:\n    -> sect65\n- else:\n    -> sect143\n}\n')],
    21: [('str', '// TODO(temp-mods)\n// TODO(evade-rounds)\n-> combat("Ixian Gybia", 45, 58, 1, 4, 0) ->\n',
          '// P1: temp -4 whole (win->68 evade->138)\n-> combat_temp("Ixian Gybia", 45, 58, 1, 4, 0, -4, 99) ->\n')],
    23: [('str', '-> combat("Ixian Undead", 46, 55, 0, 0, 0) ->\n',
          '// P1: Sommerswerd barred (fn7 Banedon clause, suppress +8) (win->152)\n~ b17_somm_barred = 1\n-> combat("Ixian Undead", 46, 55, 0, 0, 0) ->\n')],
    27: [('str', '-> combat("Suggaz", 40, 44, 0, 0, 0) ->\n',
          '// P1: verified plain (win->67)\n-> combat("Suggaz", 40, 44, 0, 0, 0) ->\n')],
    31: [('str', '-> combat("Undead Drakkarim Search Party", 40, 40, 0, 0, 0) ->\n',
          '// P1: sensitive to psychic attack - double psychic bonuses (win->324)\n~ b17_psychic_double = 1\n-> combat("Undead Drakkarim Search Party", 40, 40, 0, 0, 0) ->\n')],
    35: [('str', '// TODO(immunity)\n// TODO(evade-rounds)\n+ [Evade this combat after four rounds.] **Evade this combat after four rounds.** -> sect41\n+ [Win the fight and you used the Sommerswerd.] **Win the fight and you used the Sommerswerd.** -> sect173\n+ [Win the fight without using the Sommerswerd.] **Win the fight without using the Sommerswerd.** -> sect293\n',
          '// P1: immune MB+Psi+Kai-surge (Kai-blast excepted by omission) evade4->41; win+Sommerswerd->173 win-without->293 (evade-form draft, no combat call; R2 immune_mb=1)\n~ b17_psi_immune = 1\n~ b17_kai_immune = 1\n-> combat("3 Cabalah", 53, 54, 1, 4, 1) ->\n~ end_section_healing(1)\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\n- combat_result == "dead":\n    -> game_over\n- combat_result == "evaded":\n    -> sect41\n}\n{ has_sommerswerd() == 1:\n    -> sect173\n}\n-> sect293\n')],
    36: [('str', '~ temp roll = roll_rnt()\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 3:',
          '// P1: END<=14 -1, END>=24 +1 <=3->316 else->193 (boring silent)\n~ temp roll = roll_rnt()\n{ lw_end <= 14:\n    ~ roll = roll - 1\n}\n{ lw_end >= 24:\n    ~ roll = roll + 1\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 3:')],
    38: [('str', '-> combat("Lavas", 52, 52, 0, 0, 0) ->\n',
          '// P1: verified plain (win->105)\n-> combat("Lavas", 52, 52, 0, 0, 0) ->\n')],
    42: [('str', '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Ixian Undead", 41, 46, 0, 0, 0) ->\n',
          '// P1: immune except Kai-surge/Kai-blast + temp -5 whole (win->109)\n~ b17_psi_immune = 1\n-> combat_temp("Ixian Undead", 41, 46, 0, 0, 0, -5, 99) ->\n')],
    43: [('str', '// TODO(immunity)\n-> combat("Dentaag", 51, 38, 0, 0, 0) ->\n',
          '// P1: immune except Kai-surge/Kai-blast (win->149)\n~ b17_psi_immune = 1\n-> combat("Dentaag", 51, 38, 0, 0, 0) ->\n')],
    45: [('str', '// TODO(immunity)\n// TODO(mech-item)\n// TODO(1-link-other)\n-> combat("Demonlord Tagazin", 55, 60, 0, 0, 0) ->\n',
          '// TODO(mech-item)\n// TODO(1-link-other)\n// P1: enemy END -margin (sect123 noted total) + immune except Kai-surge/Kai-blast + forced stop at END<=25 (win/stop->168)\n~ b17_psi_immune = 1\n-> combat_threshold("Demonlord Tagazin", 55, 60 - b17_tagazin_margin, 0, 0, 0, 25) ->\n')],
    50: [('str', '// TODO(temp-mods)\n-> combat("Ixian Undead", 42, 50, 0, 0, 0) ->\n',
          '// P1: pre-4 END + Sommerswerd barred (fn8 Banedon clause) + temp -8 whole (win->103)\n~ lw_end = lw_end - 4\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{""}**Lost 4 END. (END: {lw_end})**\n~ b17_somm_barred = 1\n-> combat_temp("Ixian Undead", 42, 50, 0, 0, 0, -8, 99) ->\n')],
    51: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect144\n\+ \[[^\n]*?-> sect255\n\+ \[[^\n]*?-> sect97\n',
          '// P1: GrandHuntmastery+3 <=5->144 <=8->255 else->97 (boring silent)\n'
          + _rnt3("{ b17_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 3\n}\n", 5, 8, 144, 255, 97))],
    53: [('str', '// TODO(immunity)\n-> combat("Demonlord Tagazin (injured)", 45, 45, 0, 0, 0) ->\n',
          '// P1: immune except Kai-surge/Kai-blast + combat capped 2 rounds (win_branch timeout->218, kill->252)\n~ b17_psi_immune = 1\n-> combat_win_branch("Demonlord Tagazin (injured)", 45, 45, 0, 2, 0, 0) ->\n'),
         ('str', '+ [If Tagazin is killed outright during either of these rounds.] **If Tagazin is killed outright during either of these rounds.** -> sect252\n+ [Continue.] **Continue.** -> sect218\n',
          '{\n- combat_result == "win":\n    -> sect252\n- else:\n    -> sect218\n}\n')],
    56: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect99\n\+ \[[^\n]*?-> sect231\n\+ \[[^\n]*?-> sect104\n',
          '// P1: GrandHuntmastery+2 GrandNexus another+2 <=5->99 <=9->231 else->104 (boring silent)\n'
          + _rnt3(GH2_GN2, 5, 9, 99, 231, 104))],
    60: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect319\n\+ \[[^\n]*?-> sect187\n\+ \[[^\n]*?-> sect91\n',
          '// P1: GrandHuntmastery+2 <=3->319 <=7->187 else->91 (boring silent)\n'
          + _rnt3("{ b17_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n", 3, 7, 319, 187, 91))],
    62: [('str', '~ temp roll = roll_rnt()\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 3:',
          '// P1: END<=10 -1, END>=20 +1 <=3->316 else->193 (boring silent)\n~ temp roll = roll_rnt()\n{ lw_end <= 10:\n    ~ roll = roll - 1\n}\n{ lw_end >= 20:\n    ~ roll = roll + 1\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 3:')],
    67: [('str', '// TODO(temp-mods)\n-> combat("Chaos-horde", 46, 46, 0, 0, 0) ->\n',
          '// P1: two-handed weapons barred unless GWM+SunKnight+ (R1 bonus form: qualified normal incl 2H, unqualified 1H-only) + temp -4 whole unless SunLord (win->82)\n~ b17_twohand_gate = 1\n~ temp delta67 = -4\n{ b17_is_sun_lord() == 1:\n    ~ delta67 = 0\n}\n-> combat_temp("Chaos-horde", 46, 46, 0, 0, 0, delta67, 99) ->\n')],
    69: [('str', '-> sect139\n',
          '// P1: numbered divert coded: Answer 10 correct (fn4 sect10/fn9 sect69), Incorrect-or-cannot ->139 kept\n+ [Answer 10.] **Answer 10.** -> sect10\n+ [Incorrect or cannot answer.] **Incorrect or cannot answer.** -> sect139\n')],
    74: [('str', '-> combat("Bulkhead Door", 40, 50, 0, 0, 0) ->\n',
          '// P1: pre-2 END (fatigue) verified plain door combat (win->327)\n~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{""}**Lost 2 END. (END: {lw_end})**\n-> combat("Bulkhead Door", 40, 50, 0, 0, 0) ->\n')],
    75: [('str', '// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect183\n',
          '// P1: pick(0=10)=END lost, doubled unless Deliverance possessed (loud) ->183\n// R1: raw pick printed BEFORE doubling (P0-P6 printed doubled total as pick); weapon disintegrates coded (source delete-this-Weapon, was missing)\n~ temp pick75 = roll_rnt()\n{ pick75 == 0:\n    ~ pick75 = 10\n}\n{""}**You pick {pick75}.**\n{ b17_has_gm(Deliverance) == 0:\n    ~ pick75 = pick75 * 2\n}\n~ lw_end = lw_end - pick75\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{""}**Lost {pick75} END. (END: {lw_end})**\n-> b17_lose_one_weapon ->\n-> sect183\n')],
    77: [('str', '// TODO(immunity)\n-> combat("Deathlord Ixiataaga (with Deathstaff—uncharged)", 60, 39, 0, 0, 0) ->\n',
          '// P1: immune except Kai-surge/Kai-blast (win->290)\n// R1: Deathlord established undead at sect214 fn13 -> Dessi foe flag here too; Power Spike is a magical Dagger (source sentence) -> spike_dagger iff held (+ b17_somm_barred = 1 same condition at R3: spike-fight election, Somm +8 suppressed; B16 sect345 shape)\n~ b17_psi_immune = 1\n~ b17_undead_foe = 1\n{ b17_has_power_spike == 1:\n    ~ b17_spike_dagger = 1\n    ~ b17_somm_barred = 1\n}\n-> combat("Deathlord Ixiataaga (with Deathstaff—uncharged)", 60, 39, 0, 0, 0) ->\n')],
    81: [('str', '-> combat("Bulkhead Door", 30, 40, 0, 0, 0) ->\n',
          '// P1: verified plain door combat (win->327)\n-> combat("Bulkhead Door", 30, 40, 0, 0, 0) ->\n')],
    86: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect50\n\+ \[[^\n]*?-> sect6\n',
          '// P1: verified plain <=1->50 else->6 (boring silent)\n' + _rnt2("", 1, 50, 6))],
    89: [('str', '-> combat("Ixian Mhagani", 40, 60, 1, 0, 0) ->\n',
          '// P1: verified plain evade3 (draft evade-rounds 0 corrected per source after-third-round) (win->16 evade->56)\n-> combat("Ixian Mhagani", 40, 60, 1, 3, 0) ->\n')],
    96: [('str', '// TODO(immunity)\n-> combat("3 Kajarda", 48, 42, 0, 0, 0) ->\n',
          '// P1: immune except Kai-surge/Kai-blast + Kai-surge costs 2 END (weakened state); Somm-used->238 precedence over rounds (win<=6->32 else->213)\n~ b17_psi_immune = 1\n~ b17_kai_cost = 2\n-> combat("3 Kajarda", 48, 42, 0, 0, 0) ->\n'),
         ('str', '+ [Used the Sommerswerd.] **Used the Sommerswerd.** -> sect238\n+ [Win this combat in six rounds or less.] **Win this combat in six rounds or less.** -> sect32\n+ [Win the fight in seven rounds or more.] **Win the fight in seven rounds or more.** -> sect213\n',
          '{ has_sommerswerd() == 1:\n    -> sect238\n}\n{ b17_win_rounds <= 6:\n    -> sect32\n- else:\n    -> sect213\n}\n')],
    110: [('str', '-> combat("Ixian Mhagani", 38, 60, 1, 0, 0) ->\n',
          '// P1: ignore player losses first 2 rounds + Sommerswerd-vs-undead bonuses via toolkit evade3 corrected (win->16 evade->56)\n// R2: undead double enemy-END-loss vs Sommerswerd coded (source reminder sentence; B02/B13 precedent; clone reader gated on has_sommerswerd)\n~ b17_ignore_rounds = 2\n{ special ? Sommerswerd:\n    ~ double_eloss = 1\n}\n-> combat("Ixian Mhagani", 38, 60, 1, 3, 0) ->\n')],
    111: [('str', '// TODO(immunity)\n-> combat("Chaos-horde", 43, 46, 0, 0, 0) ->\n',
          '// P1: immune except Kai-surge/Kai-blast (win->263)\n~ b17_psi_immune = 1\n-> combat("Chaos-horde", 43, 46, 0, 0, 0) ->\n')],
    113: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect178\n\+ \[[^\n]*?-> sect47\n\+ \[[^\n]*?-> sect280\n',
           '// P1: rank-above-Guardian +1/level <=2->178 <=6->47 else->280 (boring silent)\n'
           '~ temp roll = roll_rnt()\n~ temp gc113 = b17_gm_count()\n{ gc113 > 5:\n    ~ roll = roll + gc113 - 5\n}\n'
           '// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 2:\n    -> sect178\n- roll <= 6:\n    -> sect47\n- else:\n    -> sect280\n}\n')],
    121: [('str', '// TODO(immunity)\n-> combat("Ziog", 50, 44, 0, 0, 0) ->\n',
           '// P1: immune except Kai-surge/Kai-blast (win->228)\n~ b17_psi_immune = 1\n-> combat("Ziog", 50, 44, 0, 0, 0) ->\n')],
    123: [('str', '// TODO(mech-item)\n// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect45\n',
           '// TODO(mech-item)\n// P1: pick(0=1) doubled=margin noted for sect45 Tagazin END reduction (loud; unit_loop_skip) ->45\n// R2: raw pick printed BEFORE doubling (sect75 R1 pattern; was doubled total mislabelled as pick)\n~ temp pick123 = roll_rnt()\n{ pick123 == 0:\n    ~ pick123 = 1\n}\n{""}**You pick {pick123}.**\n~ pick123 = pick123 * 2\n~ b17_tagazin_margin = pick123\n{""}**Margin noted: {b17_tagazin_margin}.**\n-> sect45\n')],
    124: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect102\n\+ \[[^\n]*?-> sect85\n',
           '// P1: GrandHuntmastery-or-GrandPathsmanship +1, both +3 total <=6->102 else->85 (boring silent)\n'
           + _rnt2("{ b17_has_gm(GrandHuntmastery) == 1 or b17_has_gm(GrandPathsmanship) == 1:\n    ~ roll = roll + 1\n}\n{ b17_has_gm(GrandHuntmastery) == 1 and b17_has_gm(GrandPathsmanship) == 1:\n    ~ roll = roll + 2\n}\n", 6, 102, 85))],
    125: [('str', '// TODO(immunity)\n-> combat("3 Kajarda", 48, 42, 0, 0, 0) ->\n',
           '// P1: immune except Kai-surge/Kai-blast; win rounds split (win<=6->32 else->213)\n~ b17_psi_immune = 1\n-> combat("3 Kajarda", 48, 42, 0, 0, 0) ->\n'),
          ('str', '+ [Win this combat in six rounds or less.] **Win this combat in six rounds or less.** -> sect32\n+ [Win the fight in seven rounds or more.] **Win the fight in seven rounds or more.** -> sect213\n',
           '{ b17_win_rounds <= 6:\n    -> sect32\n- else:\n    -> sect213\n}\n')],
    130: [('str', '// TODO(immunity)\n// TODO(evade-rounds)\n-> combat("3 Cabalah", 53, 54, 1, 4, 1) ->\n',
           '// P1: immune MB+Psi+Kai-surge (Kai-blast excepted by omission) evade4 (win->293 evade->41)\n~ b17_psi_immune = 1\n~ b17_kai_immune = 1\n-> combat("3 Cabalah", 53, 54, 1, 4, 1) ->\n')],
    131: [('str', '// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect283\n',
           '// P1: pick(0=10)=END lost (loud) ->283\n~ temp pick131 = roll_rnt()\n{ pick131 == 0:\n    ~ pick131 = 10\n}\n{""}**You pick {pick131}.**\n~ lw_end = lw_end - pick131\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{""}**Lost {pick131} END. (END: {lw_end})**\n-> sect283\n')],
    132: [('str', '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Ixian Undead", 41, 46, 0, 0, 0) ->\n',
           '// P1: pre-3 END + immune except Kai-surge/Kai-blast + temp -5 whole (icy water) (win->109)\n~ lw_end = lw_end - 3\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{""}**Lost 3 END. (END: {lw_end})**\n~ b17_psi_immune = 1\n-> combat_temp("Ixian Undead", 41, 46, 0, 0, 0, -5, 99) ->\n')],
    137: [('str', '// TODO(temp-mods)\n// TODO(mech-item)\n-> combat("Chaos-horde", 46, 46, 0, 0, 0) ->\n',
           '// TODO(mech-item)\n// P1: two-handed weapons barred unless GWM+SunKnight+ (R1 bonus form: qualified normal incl 2H, unqualified 1H-only) + temp -4 whole unless SunLord (win->82)\n~ b17_twohand_gate = 1\n~ temp delta137 = -4\n{ b17_is_sun_lord() == 1:\n    ~ delta137 = 0\n}\n-> combat_temp("Chaos-horde", 46, 46, 0, 0, 0, delta137, 99) ->\n')],
    142: [('str', '// TODO(immunity)\n-> combat("Demonlord Tagazin (with Power Helm)", 55, 48, 0, 0, 0) ->\n',
           '// P1: immune except Kai-surge/Kai-blast (win->40)\n~ b17_psi_immune = 1\n-> combat("Demonlord Tagazin (with Power Helm)", 55, 48, 0, 0, 0) ->\n')],
    145: [('str', '// TODO(immunity)\n// TODO(evade-rounds)\n-> combat("Chaos-horde", 48, 50, 1, 6, 0) ->\n',
           '// P1: immune except Kai-surge/Kai-blast evade6 (win->190 evade->235)\n~ b17_psi_immune = 1\n-> combat("Chaos-horde", 48, 50, 1, 6, 0) ->\n')],
    148: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect342\n\+ \[[^\n]*?-> sect258\n',
           '// P1: rank-above-Guardian +1/level <=4->342 else->258 (boring silent)\n'
           '~ temp roll = roll_rnt()\n~ temp gc148 = b17_gm_count()\n{ gc148 > 5:\n    ~ roll = roll + gc148 - 5\n}\n'
           '// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect342\n- else:\n    -> sect258\n}\n')],
    154: [('str', '// TODO(immunity)\n-> combat("Chaos-horde", 37, 45, 0, 0, 0) ->\n',
           '// P1: immune except Kai-surge/Kai-blast (win->318)\n~ b17_psi_immune = 1\n-> combat("Chaos-horde", 37, 45, 0, 0, 0) ->\n')],
    167: [('str', '// TODO(immunity)\n-> combat("3 Cabalah", 50, 54, 0, 0, 1) ->\n',
           '// P1: immune MB+Psi+Kai-surge (Kai-blast excepted by omission) + ignore player losses first 2 rounds (win->173)\n// R2: undead double enemy-END-loss vs Sommerswerd coded (source reminder sentence; B02/B13 precedent)\n~ b17_psi_immune = 1\n~ b17_kai_immune = 1\n~ b17_ignore_rounds = 2\n{ special ? Sommerswerd:\n    ~ double_eloss = 1\n}\n-> combat("3 Cabalah", 50, 54, 0, 0, 1) ->\n')],
    175: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect328\n\+ \[[^\n]*?-> sect203\n',
           '// P1: rank-above-Guardian +1/level <=7->328 else->203 (boring silent)\n'
           '~ temp roll = roll_rnt()\n~ temp gc175 = b17_gm_count()\n{ gc175 > 5:\n    ~ roll = roll + gc175 - 5\n}\n'
           '// silent RNT (boring turn-to, no stakes text)\n{roll <= 7:\n    -> sect328\n- else:\n    -> sect203\n}\n')],
    176: [('str', '~ temp roll = roll_rnt()\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:',
           '// P1: END<=15 -2, END>=36 +1 <=5->111 else->154 (boring silent)\n~ temp roll = roll_rnt()\n{ lw_end <= 15:\n    ~ roll = roll - 2\n}\n{ lw_end >= 36:\n    ~ roll = roll + 1\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:')],
    182: [('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
           '// P1: verified plain <=4->212 else->66 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()')],
    185: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect257\n\+ \[[^\n]*?-> sect142\n',
           '// P1: GrandHuntmastery-or-GrandPathsmanship +3 <=4->257 else->142 (boring silent)\n' + _rnt2(GH3, 4, 257, 142))],
    188: [('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt() + 1\n',
           '// P1: GrandPathsmanship+1 (draft unconditional +1 gated) <=1->134 else->172 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()\n{ b17_has_gm(GrandPathsmanship) == 1:\n    ~ roll = roll + 1\n}\n'),
          ('str', '-> sect172\n}\n// TODO(hand-rnt)\n', '-> sect172\n}\n')],
    189: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect182\n\+ \[[^\n]*?-> sect11\n\+ \[[^\n]*?-> sect284\n',
           '// P1: GrandHuntmastery+3 <=4->182 <=8->11 else->284 (boring silent)\n'
           + _rnt3("{ b17_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 3\n}\n", 4, 8, 182, 11, 284))],
    197: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect99\n\+ \[[^\n]*?-> sect231\n\+ \[[^\n]*?-> sect104\n',
           '// P1: GrandHuntmastery+2 GrandNexus another+2 <=4->99 <=8->231 else->104 (boring silent)\n'
           + _rnt3(GH2_GN2, 4, 8, 99, 231, 104))],
    201: [('str', '~ temp roll = roll_rnt()\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:',
           '// P1: GrandHuntmastery +1/level above Defender <=5->132 else->317 (boring silent)\n~ temp roll = roll_rnt()\n~ temp gc201 = b17_gm_count()\n{ b17_has_gm(GrandHuntmastery) == 1 and gc201 > 4:\n    ~ roll = roll + gc201 - 4\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:')],
    206: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect99\n\+ \[[^\n]*?-> sect231\n\+ \[[^\n]*?-> sect104\n',
           '// P1: GrandHuntmastery+2 GrandNexus another+2 <=5->99 <=9->231 else->104 (boring silent)\n'
           + _rnt3(GH2_GN2, 5, 9, 99, 231, 104))],
    210: [('str', '-> combat("Suggaz", 44, 44, 0, 0, 0) ->\n',
           '// P1: verified plain (win->67)\n-> combat("Suggaz", 44, 44, 0, 0, 0) ->\n')],
    213: [('str', '-> sect199\n',
           '// P1: numbered divert coded: Answer 20 correct (fn5 sect20/fn12 sect213), Incorrect-or-cannot ->199 kept\n+ [Answer 20.] **Answer 20.** -> sect20\n+ [Incorrect or cannot answer.] **Incorrect or cannot answer.** -> sect199\n')],
    214: [('str', '// TODO(immunity)\n// TODO(mech-gold)\n-> combat("Deathlord Ixiataaga (with Deathstaff—uncharged)", 60, 39, 0, 0, 0) ->\n',
           '// TODO(mech-gold)\n// P1: immune except Kai-surge/Kai-blast + undead double inflicted END loss unconditional (fn13) (win->290)\n~ b17_psi_immune = 1\n~ b17_undead_double = 1\n-> combat("Deathlord Ixiataaga (with Deathstaff—uncharged)", 60, 39, 0, 0, 0) ->\n')],
    216: [('str', '// TODO(immunity)\n// TODO(1-link-other)\n-> combat("Demonlord Tagazin", 54, 60, 0, 0, 0) ->\n',
           '// TODO(1-link-other)\n// P1: immune except Kai-surge/Kai-blast + forced stop at END<=25 (win/stop->168)\n~ b17_psi_immune = 1\n-> combat_threshold("Demonlord Tagazin", 54, 60, 0, 0, 0, 25) ->\n')],
    218: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect257\n\+ \[[^\n]*?-> sect142\n',
           '// P1: GrandHuntmastery-or-GrandPathsmanship +3 <=4->257 else->142 (boring silent)\n' + _rnt2(GH3, 4, 257, 142))],
    230: [('str', '// TODO(immunity)\n-> combat("Demonlord Tagazin (injured)", 45, 45, 0, 0, 0) ->\n',
           '// P1: immune except Kai-surge/Kai-blast + combat capped 1 round (win_branch timeout->301, kill->33)\n~ b17_psi_immune = 1\n-> combat_win_branch("Demonlord Tagazin (injured)", 45, 45, 0, 1, 0, 0) ->\n'),
          ('str', '+ [If Tagazin is killed outright during this single round of combat.] **If Tagazin is killed outright during this single round of combat.** -> sect33\n+ [If he is not.] **If he is not.** -> sect301\n',
           '{\n- combat_result == "win":\n    -> sect33\n- else:\n    -> sect301\n}\n')],
    237: [('str', '// TODO(immunity)\n-> combat("Dentaag", 51, 38, 0, 0, 0) ->\n',
           '// P1: immune except Kai-surge/Kai-blast (win->149)\n~ b17_psi_immune = 1\n-> combat("Dentaag", 51, 38, 0, 0, 0) ->\n')],
    239: [('str', '-> combat("Ixian Undead", 46, 55, 0, 0, 0) ->\n',
           '// P1: Sommerswerd barred (fn15 Banedon clause, suppress +8) + footnote-declared no-path orphan (win->152)\n~ b17_somm_barred = 1\n-> combat("Ixian Undead", 46, 55, 0, 0, 0) ->\n')],
    242: [('str', '-> combat("Ixian Undead", 46, 55, 0, 0, 0) ->\n',
           '// P1: Sommerswerd barred (fn16 Banedon clause, suppress +8) cannot-evade (win->152)\n~ b17_somm_barred = 1\n-> combat("Ixian Undead", 46, 55, 0, 0, 0) ->\n')],
    243: [('str', '-> combat("Drakkarim Undead", 34, 42, 0, 0, 0) ->\n',
           '// P1: forced unarmed whole combat (appropriate adjustments = weapon bonuses suppressed) (win->63)\n~ b17_unarmed_rounds = 99\n-> combat("Drakkarim Undead", 34, 42, 0, 0, 0) ->\n')],
    246: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect5\n\+ \[[^\n]*?-> sect126\n\+ \[[^\n]*?-> sect276\n',
           '// P1: GrandHuntmastery+2 ==0->5 <=2->126 else->276 (boring silent)\n'
           + _rnt3("{ b17_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n", 0, 2, 5, 126, 276))],
    260: [('str', '// TODO(immunity)\n-> combat("Drakkarim Marines (undead)", 42, 42, 0, 0, 0) ->\n',
           '// P1: immune except Kai-surge/Kai-blast; win rounds split (win<=5->37 else->124)\n~ b17_psi_immune = 1\n-> combat("Drakkarim Marines (undead)", 42, 42, 0, 0, 0) ->\n'),
          ('str', '+ [Win the combat in five rounds or less.] **Win the combat in five rounds or less.** -> sect37\n+ [Win the combat in six rounds or longer.] **Win the combat in six rounds or longer.** -> sect124\n',
           '{ b17_win_rounds <= 5:\n    -> sect37\n- else:\n    -> sect124\n}\n')],
    264: [('str', '// TODO(immunity)\n-> combat("Cabalah", 47, 45, 0, 0, 1) ->\n',
           '// P1: immune MB+Psi+Kai-surge (Kai-blast excepted by omission) evade3 (draft stay/escape choices coded as combat evade) (win->209 evade->76)\n~ b17_psi_immune = 1\n~ b17_kai_immune = 1\n-> combat("Cabalah", 47, 45, 1, 3, 1) ->\n'),
          ('str', '+ [Escape from this creature after three rounds of combat.] **Escape from this creature after three rounds of combat.** -> sect76\n+ [Stay and win the fight.] **Stay and win the fight.** -> sect209\n',
           '{ combat_result == "evaded":\n    -> sect76\n}\n-> sect209\n')],
    268: [('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
           '// P1: verified plain <=6->50 else->6 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()')],
    274: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect116\n\+ \[[^\n]*?-> sect157\n',
           '// P1: Assimilance-or-GrandHuntmastery-or-GrandPathsmanship +2 (single if any) <=5->116 else->157 (boring silent)\n'
           + _rnt2("{ b17_has_gm(Assimilance) == 1 or b17_has_gm(GrandHuntmastery) == 1 or b17_has_gm(GrandPathsmanship) == 1:\n    ~ roll = roll + 2\n}\n", 5, 116, 157))],
    275: [('str', '-> combat("Ixian Mhagani", 40, 60, 1, 0, 0) ->\n',
           '// P1: Sommerswerd barred maintext (hand removed, suppress +8) evade4 corrected (win->16 evade->56)\n~ b17_somm_barred = 1\n-> combat("Ixian Mhagani", 40, 60, 1, 4, 0) ->\n')],
    277: [('str', '// TODO(immunity)\n-> combat("Ziog", 48, 42, 0, 0, 0) ->\n',
           '// P1: immune except Kai-surge/Kai-blast (win->70)\n~ b17_psi_immune = 1\n-> combat("Ziog", 48, 42, 0, 0, 0) ->\n')],
    278: [('str', '// TODO(immunity)\n// TODO(evade-rounds)\n-> combat("Chaos Horde", 48, 50, 1, 6, 0) ->\n',
           '// P1: immune except Kai-surge/Kai-blast evade6 (win->190 evade->235)\n~ b17_psi_immune = 1\n-> combat("Chaos Horde", 48, 50, 1, 6, 0) ->\n')],
    279: [('str', '-> combat("Undead Drakkarim Search Party (in psychic shock)", 20, 40, 0, 0, 0) ->\n',
           '// P1: sensitive to psychic attack - double psychic bonuses (win->79)\n~ b17_psychic_double = 1\n-> combat("Undead Drakkarim Search Party (in psychic shock)", 20, 40, 0, 0, 0) ->\n')],
    281: [('str', '// TODO(immunity)\n// TODO(mech-item)\n// TODO(evade-rounds)\n',
           '// TODO(mech-item)\n// P1: immune MB+Psi+Kai-surge (Kai-blast excepted by omission) evade4->41; win+Sommerswerd->173 win-without->293 (evade-form draft; pre-2 arrow-bolt loss kept as drafted; R2 immune_mb=1)\n~ b17_psi_immune = 1\n~ b17_kai_immune = 1\n'),
          ('str', '+ [Evade this combat after four rounds.] **Evade this combat after four rounds.** -> sect41\n+ [Win the fight and you used the Sommerswerd.] **Win the fight and you used the Sommerswerd.** -> sect173\n+ [Win the fight without using the Sommerswerd.] **Win the fight without using the Sommerswerd.** -> sect293\n',
           '-> combat("3 Cabalah", 53, 54, 1, 4, 1) ->\n~ end_section_healing(1)\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\n- combat_result == "dead":\n    -> game_over\n- combat_result == "evaded":\n    -> sect41\n}\n{ has_sommerswerd() == 1:\n    -> sect173\n}\n-> sect293\n')],
    285: [('str', '// TODO(mech-item)\n-> combat("Suggaz", 40, 44, 0, 0, 0) ->\n',
           '// TODO(mech-item)\n// P1: verified plain (win->67)\n-> combat("Suggaz", 40, 44, 0, 0, 0) ->\n')],
    287: [('str', '// TODO(immunity)\n// TODO(mech-item)\n-> combat("3 Kajarda", 48, 42, 0, 0, 0) ->\n',
           '// TODO(mech-item)\n// P1: immune except Kai-surge/Kai-blast; Somm-used->238 precedence over rounds (win<=6->32 else->213)\n~ b17_psi_immune = 1\n-> combat("3 Kajarda", 48, 42, 0, 0, 0) ->\n'),
          ('str', '+ [Used the Sommerswerd.] **Used the Sommerswerd.** -> sect238\n+ [Win this combat in six rounds or less.] **Win this combat in six rounds or less.** -> sect32\n+ [Win the fight in seven rounds or more.] **Win the fight in seven rounds or more.** -> sect213\n',
           '{ has_sommerswerd() == 1:\n    -> sect238\n}\n{ b17_win_rounds <= 6:\n    -> sect32\n- else:\n    -> sect213\n}\n')],
    288: [('str', '// TODO(immunity)\n-> combat("Ziog (damaged)", 39, 32, 0, 0, 0) ->\n',
           '// P1: immune except Kai-surge/Kai-blast (win->159)\n~ b17_psi_immune = 1\n-> combat("Ziog (damaged)", 39, 32, 0, 0, 0) ->\n')],
    296: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect55\n\+ \[[^\n]*?-> sect331\n\+ \[[^\n]*?-> sect93\n',
           '// P1: GrandHuntmastery+1 GrandPathsmanship+1 GrandNexus-as-well+1 (independent increments) <=2->55 <=6->331 else->93 (boring silent)\n'
           + _rnt3("{ b17_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 1\n}\n{ b17_has_gm(GrandPathsmanship) == 1:\n    ~ roll = roll + 1\n}\n{ b17_has_gm(GrandNexus) == 1:\n    ~ roll = roll + 1\n}\n", 2, 6, 55, 331, 93))],
    301: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect257\n\+ \[[^\n]*?-> sect142\n',
           '// P1: GrandHuntmastery-or-GrandPathsmanship +3 <=4->257 else->142 (boring silent)\n' + _rnt2(GH3, 4, 257, 142))],
    308: [('str', '// TODO(immunity)\n-> combat("Demonlord Tagazin (with Power Helm)", 55, 48, 0, 0, 0) ->\n',
           '// P1: immune except Kai-surge/Kai-blast (win->40)\n~ b17_psi_immune = 1\n-> combat("Demonlord Tagazin (with Power Helm)", 55, 48, 0, 0, 0) ->\n')],
    310: [('str', '// TODO(immunity)\n// TODO(evade-rounds)\n-> combat("Ixian Undead", 43, 52, 1, 3, 0) ->\n',
           '// P1: immune except Kai-surge/Kai-blast evade3 (win->48 evade->295)\n~ b17_psi_immune = 1\n-> combat("Ixian Undead", 43, 52, 1, 3, 0) ->\n')],
    323: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect285\n\+ \[[^\n]*?-> sect137\n',
           '// P1: GrandHuntmastery+1 <=3->285 else->137 (boring silent)\n'
           + _rnt2("{ b17_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 1\n}\n", 3, 285, 137))],
    322: [('str', '-> sect84\n',
           '// P1: numbered divert coded: Answer 100 correct (fn10 sect100/fn18 sect322), Incorrect-or-cannot ->84 kept\n+ [Answer 100.] **Answer 100.** -> sect100\n+ [Incorrect or cannot answer.] **Incorrect or cannot answer.** -> sect84\n')],
    336: [('str', '-> combat("Drakkarim Undead", 34, 42, 0, 0, 0) ->\n',
           '// P1: forced unarmed whole combat (appropriate adjustments = weapon bonuses suppressed) (win->63)\n~ b17_unarmed_rounds = 99\n-> combat("Drakkarim Undead", 34, 42, 0, 0, 0) ->\n')],
    337: [('str', '-> combat("Suggaz", 40, 44, 0, 0, 0) ->\n',
           '// P1: verified plain (win->67)\n-> combat("Suggaz", 40, 44, 0, 0, 0) ->\n')],
    341: [('str', '// TODO(immunity)\n// TODO(1-link-other)\n-> combat("Demonlord Tagazin", 55, 60, 0, 0, 0) ->\n',
           '// TODO(1-link-other)\n// P1: immune except Kai-surge/Kai-blast + forced stop at END<=25 (win/stop->168)\n~ b17_psi_immune = 1\n-> combat_threshold("Demonlord Tagazin", 55, 60, 0, 0, 0, 25) ->\n')],
    344: [('regex', r'// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect269\n\+ \[[^\n]*?-> sect232\n\+ \[[^\n]*?-> sect87\n',
           '// P1: GrandHuntmastery+2 <=1->269 <=6->232 else->87 (boring silent)\n'
           + _rnt3("{ b17_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n", 1, 6, 269, 232, 87))],
    347: [('str', '-> combat("Lavas", 49, 52, 0, 0, 0) ->\n',
           '// P1: verified plain (win->105)\n-> combat("Lavas", 49, 52, 0, 0, 0) ->\n')],
}

def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 17 first")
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
