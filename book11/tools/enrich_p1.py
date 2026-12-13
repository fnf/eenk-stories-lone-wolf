#!/usr/bin/env python3
"""P1 combat/RNT enrichment for Book 11 draft (idempotent, stdlib only).

Combat + RNT mechanics per draft structure (verified vs sect raw for
thresholds/modifiers). Section numbers, stat numbers and Ink code
templates only. Match patterns avoid prose (regex for generated
labels, Ink code context + divert targets + TODO comments).

Requires book11/rules.ink P1 extensions (combat/temp/win_branch/
threshold, b11_effective_cs, b11_has_disc, Bow/psi/circle/flags,
venom-add/unarmed/mind) before inklecate. Emitted Ink uses bare **bold**;
tools/fix_bold_cond.py guards it later.

Idempotent: knots already containing a `// P1:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK11 = HERE.parent
FULL = BOOK11 / "build" / "full"
CHUNKS = book_paths(BOOK11).chunks

MARKER = "// P1:"

PATCHES = {
    10: [("str",
          '// TODO(immunity)\n-> combat("Agtah Pack", 34, 40, 0, 0, 1) ->',
          '// P1: unarmed-2 MB-only (win->114)\n'
          '~ b11_unarmed_rounds = 2\n'
          '-> combat("Agtah Pack", 34, 40, 0, 0, 1) ->')],
    22: [("str",
          '-> combat("Scarlet Warrior", 29, 38, 0, 0, 0) ->',
          '// P1: threshold 20->306 auto->123\n'
          '-> combat_threshold("Scarlet Warrior", 29, 38, 0, 0, 0, 20) ->'),
        ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect306\n\+ \[[^\n]*?-> sect123\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "threshold":\n'
          '    -> sect306\n'
          '}\n'
          '-> sect123\n')],
    31: [("str",
          '-> combat("Khozinda", 32, 48, 0, 0, 0) ->',
          '// P1: verified plain (win->245)\n'
          '-> combat("Khozinda", 32, 48, 0, 0, 0) ->')],
    34: [("str",
          '-> combat("Octagtah", 12, 43, 0, 0, 0) ->',
          '// P1: venom +2 unless Curing+Mentora (win->133)\n'
          '~ b11_venom_add = 0\n'
          '{ b11_has_disc(Curing) == 0 or b11_is_mentora() == 0:\n'
          '    ~ b11_venom_add = 2\n'
          '}\n'
          '-> combat("Octagtah", 12, 43, 0, 0, 0) ->')],
    37: [("str",
          '// TODO(immunity)\n// TODO(evade-rounds)\n-> combat("Agtah Packleader", 27, 32, 1, 3, 1) ->',
          '// P1: ev-after-3 MB-only (ev->303 win->254)\n'
          '-> combat("Agtah Packleader", 27, 32, 1, 3, 1) ->')],
    41: [("str",
          '-> combat("Shadow Reavers (corporeal)", 34, 40, 0, 0, 0) ->',
          '// P1: verified plain no-evade (win->149)\n'
          '-> combat("Shadow Reavers (corporeal)", 34, 40, 0, 0, 0) ->')],
    68: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Agtah Scouts", 26, 21, 0, 0, 1) ->',
          '// P1: -3 R1-2 unless Hunt MB-only (win->101)\n'
          '~ temp delta68 = 0\n'
          '{ b11_has_disc(Huntmastery) == 0:\n'
          '    ~ delta68 = -3\n'
          '}\n'
          '-> combat_temp("Agtah Scouts", 26, 21, 0, 0, 1, delta68, 2) ->')],
    72: [("str",
          '// TODO(immunity)\n-> combat("Wounded Yoacor", 30, 37, 0, 0, 1) ->',
          '// P1: MB-only + bow-noop (win->56)\n'
          '-> combat("Wounded Yoacor", 30, 37, 0, 0, 1) ->')],
    77: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Agtah", 26, 38, 0, 0, 1) ->',
          '// P1: -3 R1-2 unless Hunt MB-only (win->201)\n'
          '~ temp delta77 = 0\n'
          '{ b11_has_disc(Huntmastery) == 0:\n'
          '    ~ delta77 = -3\n'
          '}\n'
          '-> combat_temp("Agtah", 26, 38, 0, 0, 1, delta77, 2) ->')],
    84: [("str",
          '-> combat("Villains of Sommerlund", 38, 46, 0, 0, 0) ->',
          '// P1: verified plain no-evade (win->120)\n'
          '-> combat("Villains of Sommerlund", 38, 46, 0, 0, 0) ->')],
    97: [("str",
          '-> combat("Scarlet Warrior", 27, 34, 0, 0, 0) ->',
          '// P1: threshold 20->306 auto->123\n'
          '-> combat_threshold("Scarlet Warrior", 27, 34, 0, 0, 0, 20) ->'),
        ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect306\n\+ \[[^\n]*?-> sect123\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "threshold":\n'
          '    -> sect306\n'
          '}\n'
          '-> sect123\n')],
    103: [("str",
          '// TODO(immunity)\n// TODO(evade-rounds)\n-> combat("Amphibian Agtah", 30, 56, 1, 3, 1) ->',
          '// P1: ev-after-3 MB-only (ev->298 win->71)\n'
          '-> combat("Amphibian Agtah", 30, 56, 1, 3, 1) ->')],
    105: [("str",
          '// TODO(mech-item)\n-> combat("Khozinda", 32, 48, 0, 0, 0) ->',
          '// TODO(mech-item)\n'
          '// P1: verified plain + bow-noop (win->245)\n'
          '-> combat("Khozinda", 32, 48, 0, 0, 0) ->')],
    108: [("str",
          '-> combat("Ookor", 21, 45, 0, 0, 0) ->',
          '// P1: verified plain + no-bow-noop (win->203)\n'
          '-> combat("Ookor", 21, 45, 0, 0, 0) ->')],
    120: [("str",
          '// TODO(immunity)\n// TODO(mech-item)\n-> combat("Vonotar the Traitor (with Power Ring)", 30, 21, 0, 0, 1) ->',
          '// TODO(mech-item)\n'
          '// P1: pre-5 + immune-both (win->350)\n'
          '~ lw_end = lw_end - 5\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '~ b11_psi_immune = 1\n'
          '-> combat("Vonotar the Traitor (with Power Ring)", 30, 21, 0, 0, 1) ->')],
    127: [("str",
          '// TODO(immunity)\n-> combat("Tazgar Worm", 22, 28, 0, 0, 1) ->',
          '// P1: MB-only + bow-noop (win->162)\n'
          '-> combat("Tazgar Worm", 22, 28, 0, 0, 1) ->')],
    128: [("str",
          '// TODO(immunity)\n-> combat("Agtah", 21, 27, 0, 0, 1) ->',
          '// P1: MB-only (win->289)\n'
          '-> combat("Agtah", 21, 27, 0, 0, 1) ->')],
    155: [("str",
          '// TODO(immunity)\n-> combat("Agtah", 21, 27, 0, 0, 1) ->',
          '// P1: MB-only (win->289)\n'
          '-> combat("Agtah", 21, 27, 0, 0, 1) ->')],
    187: [("str",
          '// TODO(immunity)\n// TODO(evade-rounds)\n-> combat("Chaos-rats", 26, 62, 1, 3, 1) ->',
          '// P1: ev-after-3 MB-only (ev->298 win->71)\n'
          '-> combat("Chaos-rats", 26, 62, 1, 3, 1) ->')],
    194: [("str",
          '-> combat("Ookor", 21, 45, 0, 0, 0) ->',
          '// P1: verified plain (win->203)\n'
          '-> combat("Ookor", 21, 45, 0, 0, 0) ->')],
    199: [("str",
          '// TODO(temp-mods)\n-> combat("Khozinda", 32, 48, 0, 0, 0) ->',
          '// P1: +3 whole (win->245)\n'
          '~ temp delta199 = 3\n'
          '-> combat_temp("Khozinda", 32, 48, 0, 0, 0, delta199, 99) ->')],
    201: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Agtah-hound", 20, 25, 0, 0, 1) ->',
          '// P1: pre-3 + no-shield + weapon-2 + timed <=3->254 else->37 (win_branch save)\n'
          '~ lw_end = lw_end - 3\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '~ b11_no_shield = 1\n'
          '~ b11_saved201 = lw_cs\n'
          '// R1: wielded-choice optimistic (penalized only if no clean melee/Somm) + R2 BoneSword clean\n'
          '~ temp has_pen201 = 0\n'
          '{ weapons ? Broadsword or weapons ? Quarterstaff or weapons ? Spear or b11_has_ironheart == 1:\n'
          '    ~ has_pen201 = 1\n'
          '}\n'
          '{ has_pen201 == 1 and not (weapons ? Sword) and not (weapons ? Dagger) and not (weapons ? Mace) and not (weapons ? Axe) and not (weapons ? Warhammer) and not (weapons ? BoneSword) and has_sommerswerd() == 0:\n'
          '    ~ lw_cs = lw_cs - 2\n'
          '}\n'
          '-> combat_win_branch("Agtah-hound", 20, 25, 1, 99) ->'),
        ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect254\n\+ \[[^\n]*?-> sect37\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    ~ lw_cs = b11_saved201\n'
          '    -> game_over\n'
          '- combat_result == "timeout":\n'
          '    ~ lw_cs = b11_saved201\n'
          '    -> sect37\n'
          '}\n'
          '~ lw_cs = b11_saved201\n'
          '{ b11_win_rounds <= 3:\n'
          '    -> sect254\n'
          '- else:\n'
          '    -> sect37\n'
          '}\n')],
    204: [("str",
          '// TODO(immunity)\n-> combat("Chaos-master (badly wounded)", 38, 54, 0, 0, 1) ->',
          '// P1: Ironheart +8 MB-only (win->302)\n'
          '~ temp delta204 = 0\n'
          '{ b11_has_ironheart == 1:\n'
          '    ~ delta204 = 8\n'
          '}\n'
          '-> combat_temp("Chaos-master (badly wounded)", 38, 54, 0, 0, 1, delta204, 99) ->')],
    206: [("str",
          '-> combat("Scarlet Warrior", 25, 30, 0, 0, 0) ->',
          '// P1: threshold 20->306 auto->123\n'
          '-> combat_threshold("Scarlet Warrior", 25, 30, 0, 0, 0, 20) ->'),
        ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect306\n\+ \[[^\n]*?-> sect123\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "threshold":\n'
          '    -> sect306\n'
          '}\n'
          '-> sect123\n')],
    220: [("str",
          '// TODO(immunity)\n-> combat("Tazgar Worm", 24, 34, 0, 0, 1) ->',
          '// P1: unarmed-1 MB-only (win->162)\n'
          '~ b11_unarmed_rounds = 1\n'
          '-> combat("Tazgar Worm", 24, 34, 0, 0, 1) ->')],
    225: [("str",
          '// TODO(immunity)\n-> combat("Yoacor", 30, 40, 0, 0, 1) ->',
          '// P1: MB-only (win->56)\n'
          '-> combat("Yoacor", 30, 40, 0, 0, 1) ->')],
    226: [("str",
          '// TODO(immunity)\n-> combat("Agtah", 25, 33, 0, 0, 1) ->',
          '// P1: MB-only (win->201)\n'
          '-> combat("Agtah", 25, 33, 0, 0, 1) ->')],
    227: [("str",
          '-> combat("Giant Guakor Lizard", 23, 42, 0, 0, 0) ->',
          '// P1: double psychic (win->265)\n'
          '~ b11_psychic_mult = 2\n'
          '-> combat("Giant Guakor Lizard", 23, 42, 0, 0, 0) ->')],
    240: [("str",
          '-> combat("Ookor", 21, 45, 0, 0, 0) ->',
          '// P1: verified plain (win->203)\n'
          '-> combat("Ookor", 21, 45, 0, 0, 0) ->')],
    256: [("str",
          '// TODO(temp-mods)\n-> combat("Ookor", 21, 43, 0, 0, 0) ->',
          '// P1: -2 R1 unless Hunt (win->203)\n'
          '~ temp delta256 = 0\n'
          '{ b11_has_disc(Huntmastery) == 0:\n'
          '    ~ delta256 = -2\n'
          '}\n'
          '-> combat_temp("Ookor", 21, 43, 0, 0, 0, delta256, 1) ->')],
    257: [("str",
          '// TODO(immunity)\n-> combat("Tazgar Worm", 24, 34, 0, 0, 1) ->',
          '// P1: MB-only (win->162)\n'
          '-> combat("Tazgar Worm", 24, 34, 0, 0, 1) ->')],
    259: [("str",
          '-> combat("Sandai Temple Guards", 28, 35, 0, 0, 0) ->',
          '// P1: verified plain (win->195)\n'
          '-> combat("Sandai Temple Guards", 28, 35, 0, 0, 0) ->')],
    270: [("str",
          '// TODO(temp-mods)\n// TODO(mech-item)\n-> combat("Shadow Reavers", 25, 40, 0, 0, 0) ->',
          '// TODO(mech-item)\n'
          '// P1: mind +over3+rings no-shield/sword (win->149)\n'
          '~ b11_mind_combat = 1\n'
          '~ b11_no_shield = 1\n'
          '~ b11_no_sword = 1\n'
          '~ suppress_unarmed = 1\n'
          '~ temp delta270 = LIST_COUNT(magnakai) - 3\n'
          '{ delta270 < 0:\n'
          '    ~ delta270 = 0\n'
          '}\n'
          '{ b11_has_psychic_ring == 1:\n'
          '    ~ delta270 = delta270 + 3\n'
          '}\n'
          '{ b11_has_grey_ring == 1:\n'
          '    ~ delta270 = delta270 + 3\n'
          '}\n'
          '-> combat_temp("Shadow Reavers", 25, 40, 0, 0, 0, delta270, 99) ->')],
    273: [("str",
          '// TODO(immunity)\n-> combat("Striped Agtah", 24, 35, 0, 0, 1) ->',
          '// P1: MB-only + no-bow-noop (win->201)\n'
          '-> combat("Striped Agtah", 24, 35, 0, 0, 1) ->')],
    274: [("str",
          '-> combat("Scarlet Warrior", 29, 38, 0, 0, 0) ->',
          '// P1: threshold 20->306 auto->123\n'
          '-> combat_threshold("Scarlet Warrior", 29, 38, 0, 0, 0, 20) ->'),
        ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect306\n\+ \[[^\n]*?-> sect123\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "threshold":\n'
          '    -> sect306\n'
          '}\n'
          '-> sect123\n')],
    298: [("str",
          '-> combat("Octagtah", 12, 43, 1, 0, 0) ->',
          '// P1: venom +2 unless Curing+Mentora + ev-immediate (ev->166 win->133)\n'
          '~ b11_venom_add = 0\n'
          '{ b11_has_disc(Curing) == 0 or b11_is_mentora() == 0:\n'
          '    ~ b11_venom_add = 2\n'
          '}\n'
          '-> combat("Octagtah", 12, 43, 1, 0, 0) ->')],
    319: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Agtah", 21, 31, 0, 0, 1) ->',
          '// P1: -3 R1-2 unless Hunt MB-only (win->201)\n'
          '~ temp delta319 = 0\n'
          '{ b11_has_disc(Huntmastery) == 0:\n'
          '    ~ delta319 = -3\n'
          '}\n'
          '-> combat_temp("Agtah", 21, 31, 0, 0, 1, delta319, 2) ->')],
    327: [("str",
          '// TODO(immunity)\n-> combat("Haagadar Sewer Snake", 25, 41, 0, 0, 1) ->',
          '// P1: MB-only (win->70)\n'
          '-> combat("Haagadar Sewer Snake", 25, 41, 0, 0, 1) ->')],
    329: [("str",
          '// TODO(immunity)\n-> combat("Zhengha", 35, 42, 0, 0, 1) ->',
          '// P1: MB-only (win->265)\n'
          '-> combat("Zhengha", 35, 42, 0, 0, 1) ->')],
    341: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Chaos-master (lightly wounded)", 44, 62, 0, 0, 1) ->',
          '// P1: Spirit +2 MB-only (win->47)\n'
          '~ temp delta341 = 0\n'
          '{ b11_has_spirit() == 1:\n'
          '    ~ delta341 = 2\n'
          '}\n'
          '-> combat_temp("Chaos-master (lightly wounded)", 44, 62, 0, 0, 1, delta341, 99) ->')],
    1: [("str",
          '// TODO(mech-item)\n// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect20',
          '// TODO(mech-item)\n'
          '// P1: cost 0=10 END loss (single->20, loud)\n'
          '~ temp roll = roll_rnt()\n'
          '{ roll == 0:\n'
          '    ~ roll = 10\n'
          '}\n'
          '**You pick {roll}.**\n'
          '~ lw_end = lw_end - roll\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '**Lost {roll} END. (END: {lw_end})**\n'
          '-> sect20')],
    5: [("str",
          '// TODO(mech-item)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// TODO(mech-item)\n'
          '// P1: verified plain <=6->202 else->318 (boring silent)\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '~ temp roll = roll_rnt()')],
    13: [("str",
          '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// P1: +disc <=8->271 else->199 (boring silent)\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '~ temp roll = roll_rnt()\n'
          '~ roll = roll + LIST_COUNT(magnakai)')],
    24: [("str",
          '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// P1: verified plain <=3->172 <=6->307 else->224 (boring silent)\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '~ temp roll = roll_rnt()')],
    39: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect191\n\+ \[[^\n]*?-> sect328\n",
          '// P1: Fire+2 <=2->328 else->191 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b11_has_fire() == 1:\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 2:\n'
          '    -> sect328\n'
          '- else:\n'
          '    -> sect191\n'
          '}\n')],
    60: [("str",
          '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// P1: pre-2 + verified plain <=2->73 <=6->179 else->338 (boring silent)\n'
          '~ lw_end = lw_end - 2\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '~ temp roll = roll_rnt()')],
    62: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect310\n\+ \[[^\n]*?-> sect49\n",
          '// P1: Nexus/Hunt+4 <=5->310 else->49 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b11_has_disc(Nexus) or b11_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 4\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 5:\n'
          '    -> sect310\n'
          '- else:\n'
          '    -> sect49\n'
          '}\n')],
    75: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect167\n\+ \[[^\n]*?-> sect142\n\+ \[[^\n]*?-> sect240\n",
          '// P1: Invis->167 else <=4->142 else->240 (boring silent, mix_skip)\n'
          '{ b11_has_disc(Invisibility):\n'
          '    -> sect167\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 4:\n'
          '    -> sect142\n'
          '- else:\n'
          '    -> sect240\n'
          '}\n')],
    76: [("str",
          '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// P1: bow +missile <=4->249 <=8->171 else->113 (boring silent)\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '~ temp fired76 = b11_use_arrow()\n'
          '{ fired76 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b11_arrows}.**\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '~ roll = roll + b11_missile_bonus()')],
    95: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect310\n\+ \[[^\n]*?-> sect49\n",
          '// P1: Nexus/Hunt+4 <=5->310 else->49 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b11_has_disc(Nexus) or b11_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 4\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 5:\n'
          '    -> sect310\n'
          '- else:\n'
          '    -> sect49\n'
          '}\n')],
    109: [("str",
          '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// P1: +over3 <=6->130 else->295 (boring silent)\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '~ temp roll = roll_rnt()\n'
          '~ temp over109 = LIST_COUNT(magnakai) - 3\n'
          '{ over109 > 0:\n'
          '    ~ roll = roll + over109\n'
          '}')],
    138: [("str",
          '// TODO(mech-meal)\n// TODO(mech-item)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// TODO(mech-meal)\n// TODO(mech-item)\n'
          '// P1: verified plain <=2->318 else->202 (boring silent)\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '~ temp roll = roll_rnt()')],
    151: [("str",
          '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// P1: bow +missile <=4->147 <=8->326 else->17 (boring silent)\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '~ temp fired151 = b11_use_arrow()\n'
          '{ fired151 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b11_arrows}.**\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '~ roll = roll + b11_missile_bonus()')],
    157: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect349\n\+ \[[^\n]*?-> sect230\n",
          '// P1: Invis+count <=8->349 else->230 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b11_has_disc(Invisibility):\n'
          '    ~ roll = roll + LIST_COUNT(magnakai)\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 8:\n'
          '    -> sect349\n'
          '- else:\n'
          '    -> sect230\n'
          '}\n')],
    189: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect104\n\+ \[[^\n]*?-> sect269\n\+ \[[^\n]*?-> sect342\n",
          '// P1: Hunt+over3 <=2->104 <=7->269 else->342 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b11_has_disc(Huntmastery):\n'
          '    ~ temp over189 = LIST_COUNT(magnakai) - 3\n'
          '    { over189 > 0:\n'
          '        ~ roll = roll + over189\n'
          '    }\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{\n'
          '- roll <= 2:\n'
          '    -> sect104\n'
          '- roll <= 7:\n'
          '    -> sect269\n'
          '- else:\n'
          '    -> sect342\n'
          '}\n')],
    192: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect65\n\+ \[[^\n]*?-> sect146\n\+ \[[^\n]*?-> sect304\n",
          '// P1: Hunt+over3 <=3->65 <=7->146 else->304 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b11_has_disc(Huntmastery):\n'
          '    ~ temp over192 = LIST_COUNT(magnakai) - 3\n'
          '    { over192 > 0:\n'
          '        ~ roll = roll + over192\n'
          '    }\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{\n'
          '- roll <= 3:\n'
          '    -> sect65\n'
          '- roll <= 7:\n'
          '    -> sect146\n'
          '- else:\n'
          '    -> sect304\n'
          '}\n')],
    193: [("str",
          '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// P1: bow +missile <=4->95 <=8->19 else->241 (boring silent)\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '~ temp fired193 = b11_use_arrow()\n'
          '{ fired193 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b11_arrows}.**\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '~ roll = roll + b11_missile_bonus()')],
    198: [("regex",
          r"// TODO\(mech-item\)\n// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect128\n\+ \[[^\n]*?-> sect214\n",
          '// TODO(mech-item)\n'
          '// P1: Animal+3 <=3->214 else->128 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b11_has_disc(AnimalControl):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 3:\n'
          '    -> sect214\n'
          '- else:\n'
          '    -> sect128\n'
          '}\n')],
    243: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect57\n\+ \[[^\n]*?-> sect110\n",
          '// P1: Solaris+3 <=3->57 else->110 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b11_has_solaris() == 1:\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 3:\n'
          '    -> sect57\n'
          '- else:\n'
          '    -> sect110\n'
          '}\n')],
    244: [("regex",
          r"// TODO\(mech-item\)\n// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect239\n\+ \[[^\n]*?-> sect279\n",
          '// TODO(mech-item)\n'
          '// P1: Rope+1 Hunt+Primate+3 <=4->239 else->279 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ pack ? Rope:\n'
          '    ~ roll = roll + 1\n'
          '}\n'
          '{ b11_has_disc(Huntmastery) and b11_is_primate() == 1:\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 4:\n'
          '    -> sect239\n'
          '- else:\n'
          '    -> sect279\n'
          '}\n')],
    276: [("str",
          '// TODO(mech-meal)\n// TODO(mech-item)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// TODO(mech-meal)\n// TODO(mech-item)\n'
          '// P1: verified plain <=2->318 else->202 (boring silent)\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '~ temp roll = roll_rnt()')],
    284: [("str",
          '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// P1: bow +missile <=4->220 <=8->127 else->21 (boring silent)\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '~ temp fired284 = b11_use_arrow()\n'
          '{ fired284 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b11_arrows}.**\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '~ roll = roll + b11_missile_bonus()')],
    299: [("str",
          '// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n{roll >= 4:\n    ~ lw_end = lw_end - 2\n    **You lose 2 END. (END: {lw_end})**\n    ~ check_death()\n    {lw_dead:\n        -> game_over\n    }\n}\n-> sect165',
          '// P1: cost Hunt-2 2/3/4 loss (single->165, loud)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b11_has_disc(Huntmastery):\n'
          '    ~ roll = roll - 2\n'
          '}\n'
          '**You pick {roll}.**\n'
          '{\n'
          '- roll <= 3:\n'
          '    ~ lw_end = lw_end - 2\n'
          '    **Lost 2 END. (END: {lw_end})**\n'
          '    ~ check_death()\n'
          '    {lw_dead:\n'
          '        -> game_over\n'
          '    }\n'
          '- roll <= 6:\n'
          '    ~ lw_end = lw_end - 3\n'
          '    **Lost 3 END. (END: {lw_end})**\n'
          '    ~ check_death()\n'
          '    {lw_dead:\n'
          '        -> game_over\n'
          '    }\n'
          '- else:\n'
          '    ~ lw_end = lw_end - 4\n'
          '    **Lost 4 END. (END: {lw_end})**\n'
          '    ~ check_death()\n'
          '    {lw_dead:\n'
          '        -> game_over\n'
          '    }\n'
          '}\n'
          '-> sect165')],
    312: [("str",
          '// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect106',
          '// P1: cost 0=10 END restore (single->106, loud)\n'
          '~ temp roll = roll_rnt()\n'
          '{ roll == 0:\n'
          '    ~ roll = 10\n'
          '}\n'
          '**You pick {roll}.**\n'
          '~ lw_end = lw_end + roll\n'
          '{ lw_end > lw_end_max:\n'
          '    ~ lw_end = lw_end_max\n'
          '}\n'
          '**Restored {roll} END. (END: {lw_end})**\n'
          '-> sect106')],
    316: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect128\n\+ \[[^\n]*?-> sect214\n",
          '// P1: Animal+3 <=3->214 else->128 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b11_has_disc(AnimalControl):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 3:\n'
          '    -> sect214\n'
          '- else:\n'
          '    -> sect128\n'
          '}\n')],
    322: [("str",
          '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// P1: bow +missile <=8->105 else->286 (boring silent)\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '~ temp fired322 = b11_use_arrow()\n'
          '{ fired322 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b11_arrows}.**\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '~ roll = roll + b11_missile_bonus()')],
    332: [("str",
          '// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n{roll >= 4:\n    ~ lw_end = lw_end - 1\n    **You lose 1 END. (END: {lw_end})**\n    ~ check_death()\n    {lw_dead:\n        -> game_over\n    }\n}\n-> sect165',
          '// P1: cost Hunt-2 1/2/3 loss (single->165, loud)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b11_has_disc(Huntmastery):\n'
          '    ~ roll = roll - 2\n'
          '}\n'
          '**You pick {roll}.**\n'
          '{\n'
          '- roll <= 3:\n'
          '    ~ lw_end = lw_end - 1\n'
          '    **Lost 1 END. (END: {lw_end})**\n'
          '    ~ check_death()\n'
          '    {lw_dead:\n'
          '        -> game_over\n'
          '    }\n'
          '- roll <= 6:\n'
          '    ~ lw_end = lw_end - 2\n'
          '    **Lost 2 END. (END: {lw_end})**\n'
          '    ~ check_death()\n'
          '    {lw_dead:\n'
          '        -> game_over\n'
          '    }\n'
          '- else:\n'
          '    ~ lw_end = lw_end - 3\n'
          '    **Lost 3 END. (END: {lw_end})**\n'
          '    ~ check_death()\n'
          '    {lw_dead:\n'
          '        -> game_over\n'
          '    }\n'
          '}\n'
          '-> sect165')],
    333: [("str",
          '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// P1: bow +missile <=4->45 <=8->263 else->287 (boring silent)\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '~ temp fired333 = b11_use_arrow()\n'
          '{ fired333 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b11_arrows}.**\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '~ roll = roll + b11_missile_bonus()')],
    349: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect310\n\+ \[[^\n]*?-> sect49\n",
          '// P1: Nexus/Hunt+4 <=5->310 else->49 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b11_has_disc(Nexus) or b11_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 4\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 5:\n'
          '    -> sect310\n'
          '- else:\n'
          '    -> sect49\n'
          '}\n')],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 11 first")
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
