#!/usr/bin/env python3
"""P1 combat/RNT enrichment for Book 8 draft (idempotent, stdlib only).

Combat + RNT mechanics per draft prose (verified vs sect*.htm for
thresholds/modifiers). Section numbers, stat numbers and Ink code
templates only. Match patterns avoid prose (regex for generated
labels, Ink code context + divert targets + TODO comments).

Requires book08/rules.ink P1 extensions (combat/capped/surprise/temp/
win_branch/rnt_trap, b8_effective_cs, b8_has_disc, Bow/psi/circle/flags,
psi_mult/halve/ignore-first/unarmed-rounds) before inklecate. Emitted
Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots already containing a `// P1:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK08 = HERE.parent
FULL = BOOK08 / "build" / "full"
CHUNKS = book_paths(BOOK08).chunks

MARKER = "// P1:"

PATCHES = {
    8: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Vordaks", 28, 40, 0, 0, 1) ->',
          '// P1: -3 unless Animal + MB-only + undead double (win->202)\n'
          '~ temp delta8 = -3\n'
          '{ b8_has_disc(AnimalControl):\n'
          '    ~ delta8 = 0\n'
          '}\n'
          '~ double_eloss = 1\n'
          '-> combat_temp("Vordaks", 28, 40, 0, 0, 1, delta8, 99) ->')],
    13: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Vordak 1", 22, 28, 0, 0, 1) ->',
          '// P1: -2 unless Psi whole (lw_cs save) + MB-only + timed total<=6 (win->79 slow->158)\n'
          '~ temp saved13 = lw_cs\n'
          '{ b8_has_disc(PsiScreen) == 0:\n'
          '    ~ lw_cs = lw_cs - 2\n'
          '}\n'
          '-> combat_win_branch("Vordak 1", 22, 28, 1, 99) ->'),
         ("str",
          '-> combat("Vordak 2", 21, 26, 0, 0, 1) ->',
          '// P1: 2nd capped remaining (6-first)\n'
          '~ temp remaining13 = 6 - b8_win_rounds\n'
          '{ remaining13 <= 0:\n'
          '    ~ lw_cs = saved13\n'
          '    -> sect158\n'
          '}\n'
          '-> combat_capped("Vordak 2", 21, 26, 0, 0, 1, remaining13) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect79\n\+ \[[^\n]*?-> sect158\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    ~ lw_cs = saved13\n'
          '    -> game_over\n'
          '- combat_result == "timeout":\n'
          '    ~ lw_cs = saved13\n'
          '    -> sect158\n'
          '}\n'
          '~ lw_cs = saved13\n'
          '-> sect79\n')],
    17: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect6\n\+ \[[^\n]*?-> sect77\n",
          'If your total is now 0\u20137.\n'
          'If it is 8 or higher.\n'
          '// P1: Fire+Light+3 <=7->6 else->77\n'
          '~ temp roll = roll_rnt()\n'
          '{ b8_has_fire_light() == 1:\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '**You pick {roll}.**\n'
          '{roll <= 7:\n'
          '    -> sect6\n'
          '- else:\n'
          '    -> sect77\n'
          '}\n')],
    18: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect57\n\+ \[[^\n]*?-> sect234\n",
          'If your total is 0\u20133.\n'
          'If it is 4 or more.\n'
          '// P1: pre-2 + Animal/Hunt+3 + Primate+2 <=3->57 else->234\n'
          '~ lw_end = lw_end - 2\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '{ b8_has_disc(AnimalControl) or b8_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '{ b8_is_primate() == 1:\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '**You pick {roll}.**\n'
          '{roll <= 3:\n'
          '    -> sect57\n'
          '- else:\n'
          '    -> sect234\n'
          '}\n')],
    28: [("str",
          '~ temp roll = roll_rnt()\n**You pick {roll}.**\n{roll <= 4:',
          '// P1: verified plain <=4->38 else->125 + arrow 0-safe\n'
          '~ temp fired28 = b8_use_arrow()\n'
          '{ fired28 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b8_arrows}.**\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '**You pick {roll}.**\n'
          '{roll <= 4:')],
    30: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Gnaag Helghast", 34, 48, 0, 0, 1) ->',
          '// P1: Spirit+2 + drain2 unless Psi + MB-only + double (win->268)\n'
          '~ temp delta30 = 0\n'
          '{ b8_has_spirit() == 1:\n'
          '    ~ delta30 = 2\n'
          '}\n'
          '{ b8_has_disc(PsiScreen) == 0:\n'
          '    ~ b8_round_drain = 2\n'
          '}\n'
          '~ double_eloss = 1\n'
          '-> combat_temp("Gnaag Helghast", 34, 48, 0, 0, 1, delta30, 99) ->')],
    38: [("str",
          '// TODO(evade-rounds)\n-> combat("Ghagrim", 23, 38, 1, 3, 0) ->',
          '// P1: ev-after-3 verified (ev->309 win->9)\n'
          '-> combat("Ghagrim", 23, 38, 1, 3, 0) ->')],
    40: [("str",
          '-> combat("Bourn the Bowyer", 19, 24, 0, 0, 0) ->',
          '// P1: pre-2 (win->87)\n'
          '~ lw_end = lw_end - 2\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '-> combat("Bourn the Bowyer", 19, 24, 0, 0, 0) ->')],
    41: [("str",
          '// TODO(temp-mods)\n-> combat("Monks of the Sword", 22, 31, 0, 0, 0) ->',
          '// P1: Paido +5 whole (win->106)\n'
          '-> combat_temp("Monks of the Sword", 22, 31, 0, 0, 0, 5, 99) ->')],
    45: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect155\n\+ \[[^\n]*?-> sect167\n",
          'If your total is now 0\u20136.\n'
          'If your total is now 7 or more.\n'
          '// P1: Invis+3 <=6->155 else->167\n'
          '~ temp roll = roll_rnt()\n'
          '{ b8_has_disc(Invisibility):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '**You pick {roll}.**\n'
          '{roll <= 6:\n'
          '    -> sect155\n'
          '- else:\n'
          '    -> sect167\n'
          '}\n')],
    47: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Gnaag Helghast", 28, 40, 0, 0, 1) ->',
          '// P1: Spirit+2 + drain2 unless Psi + MB-only (win->195)\n'
          '~ temp delta47 = 0\n'
          '{ b8_has_spirit() == 1:\n'
          '    ~ delta47 = 2\n'
          '}\n'
          '{ b8_has_disc(PsiScreen) == 0:\n'
          '    ~ b8_round_drain = 2\n'
          '}\n'
          '-> combat_temp("Gnaag Helghast", 28, 40, 0, 0, 1, delta47, 99) ->')],
    52: [("str",
          '-> combat("Taan-spider", 18, 52, 0, 0, 0) ->',
          '// P1: venom x2 + psi triple (win->129)\n'
          '~ b8_venom_mult = 2\n'
          '~ b8_psi_mult = 3\n'
          '-> combat("Taan-spider", 18, 52, 0, 0, 0) ->')],
    54: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect134\n\+ \[[^\n]*?-> sect219\n",
          'If your total is now 0\u20132.\n'
          'If it is 3 or more.\n'
          '// P1: Hunt+Div+3 <=2->134 else->219\n'
          '~ temp roll = roll_rnt()\n'
          '{ b8_has_disc(Huntmastery) and b8_has_disc(Divination):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '**You pick {roll}.**\n'
          '{roll <= 2:\n'
          '    -> sect134\n'
          '- else:\n'
          '    -> sect219\n'
          '}\n')],
    74: [("str",
          '// TODO(temp-mods)\n// TODO(mech-item)\n// TODO(1-link-other)\n-> combat("Korkuna", 20, 36, 0, 0, 0) ->',
          '// TODO(mech-item)\n'
          '// TODO(1-link-other)\n'
          '// P1: psychic CS15 + no gear (win->254)\n'
          '~ temp saved74 = lw_cs\n'
          '~ lw_cs = 15\n'
          '~ b8_force_unarmed = 1\n'
          '~ b8_no_shield = 1\n'
          '~ b8_no_sword = 1\n'
          '-> combat("Korkuna", 20, 36, 0, 0, 0) ->'),
         ("str",
          '{\n- combat_result == "dead":\n    -> game_over\n}\n-> sect254',
          '{\n'
          '- combat_result == "dead":\n'
          '    ~ lw_cs = saved74\n'
          '    -> game_over\n'
          '}\n'
          '~ lw_cs = saved74\n'
          '-> sect254')],
    77: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect51\n\+ \[[^\n]*?-> sect43\n",
          'If your total is now 0\u20131.\n'
          'If it is 2 or more.\n'
          '// P1: Hunt+2 <=1->51 else->43\n'
          '~ temp roll = roll_rnt()\n'
          '{ b8_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '**You pick {roll}.**\n'
          '{roll <= 1:\n'
          '    -> sect51\n'
          '- else:\n'
          '    -> sect43\n'
          '}\n')],
    86: [("str",
          '// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect191',
          '// P1: cost roll 0=10 END loss (single->191)\n'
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
          '-> sect191')],
    88: [("str",
          '// TODO(temp-mods)\n// TODO(mech-item)\n-> combat("Drakkarim Horselords", 24, 30, 0, 0, 0) ->',
          '// TODO(mech-item)\n'
          '// P1: Animal+2 whole (win->144)\n'
          '~ temp delta88 = 0\n'
          '{ b8_has_disc(AnimalControl):\n'
          '    ~ delta88 = 2\n'
          '}\n'
          '-> combat_temp("Drakkarim Horselords", 24, 30, 0, 0, 0, delta88, 99) ->')],
    101: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Vordaks", 23, 30, 0, 0, 1) ->',
          '// P1: -3 unless Animal + MB-only (win->202)\n'
          '~ temp delta101 = -3\n'
          '{ b8_has_disc(AnimalControl):\n'
          '    ~ delta101 = 0\n'
          '}\n'
          '-> combat_temp("Vordaks", 23, 30, 0, 0, 1, delta101, 99) ->')],
    102: [("str",
          '~ temp roll = roll_rnt()\n**You pick {roll}.**\n{roll <= 5:',
          '// P1: verified plain <=5->278 else->150\n'
          '~ temp roll = roll_rnt()\n'
          '**You pick {roll}.**\n'
          '{roll <= 5:')],
    106: [("str",
          '// TODO(temp-mods)\n-> combat("Monks (on horseback)", 22, 29, 0, 0, 0) ->',
          '// P1: Animal+2 whole (win->247)\n'
          '~ temp delta106 = 0\n'
          '{ b8_has_disc(AnimalControl):\n'
          '    ~ delta106 = 2\n'
          '}\n'
          '-> combat_temp("Monks (on horseback)", 22, 29, 0, 0, 0, delta106, 99) ->')],
    110: [("str",
          '// TODO(immunity)\n// TODO(evade-rounds)\n-> combat("Monks of the Sword", 25, 45, 1, 3, 1) ->',
          '// P1: MB-only + ev-after-3 verified (ev->191 win->293)\n'
          '-> combat("Monks of the Sword", 25, 45, 1, 3, 1) ->')],
    117: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect154\n\+ \[[^\n]*?-> sect40\n\+ \[[^\n]*?-> sect251\n",
          'If your total score is now 0\u20134.\n'
          'If it is 5\u20138.\n'
          'If it is 9 or more.\n'
          '// P1: Hunt+3 Div+Primate+1 <=4->154 <=8->40 else->251\n'
          '~ temp roll = roll_rnt()\n'
          '{ b8_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '{ b8_has_disc(Divination) and b8_is_primate() == 1:\n'
          '    ~ roll = roll + 1\n'
          '}\n'
          '**You pick {roll}.**\n'
          '{\n'
          '- roll <= 4:\n'
          '    -> sect154\n'
          '- roll <= 8:\n'
          '    -> sect40\n'
          '- else:\n'
          '    -> sect251\n'
          '}\n')],
    122: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect115\n\+ \[[^\n]*?-> sect334\n",
          'If the total is 0\u20135.\n'
          'If it is 6 or more.\n'
          '// P1: Hunt+2 <=5->115 else->334\n'
          '~ temp roll = roll_rnt()\n'
          '{ b8_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '**You pick {roll}.**\n'
          '{roll <= 5:\n'
          '    -> sect115\n'
          '- else:\n'
          '    -> sect334\n'
          '}\n')],
    155: [("str",
          '-> combat("Silver Swamp Python", 20, 60, 0, 0, 0) ->',
          '// P1: venom x2 unless Curing+Primate, bow N/A (win->62)\n'
          '{ b8_has_disc(Curing) == 0 or b8_is_primate() == 0:\n'
          '    ~ b8_venom_mult = 2\n'
          '}\n'
          '-> combat("Silver Swamp Python", 20, 60, 0, 0, 0) ->')],
    159: [("str",
          '// TODO(immunity)\n-> combat("Kezoor", 28, 45, 0, 0, 1) ->',
          '// P1: pre-5 + immune-both + halve (win->46)\n'
          '~ lw_end = lw_end - 5\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '~ b8_psi_immune = 1\n'
          '~ b8_half_lloss = 1\n'
          '-> combat("Kezoor", 28, 45, 0, 0, 1) ->')],
    162: [("str",
          '// TODO(temp-mods)\n-> combat("Drakkarim Horselord", 22, 28, 0, 0, 0) ->',
          '// P1: Animal+2 whole (win->144)\n'
          '~ temp delta162 = 0\n'
          '{ b8_has_disc(AnimalControl):\n'
          '    ~ delta162 = 2\n'
          '}\n'
          '-> combat_temp("Drakkarim Horselord", 22, 28, 0, 0, 0, delta162, 99) ->')],
    164: [("str",
          '-> combat("Monks of the Sword", 22, 36, 0, 0, 0) ->',
          '// P1: verified (win->328)\n'
          '-> combat("Monks of the Sword", 22, 36, 0, 0, 0) ->')],
    169: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n// TODO(mech-item)\n-> combat("Vordak", 18, 26, 0, 0, 1) ->',
          '// TODO(mech-item)\n'
          '// P1: unarmed + -2 unless Psi + MB-only (win->337, weapon auto-recover)\n'
          '~ b8_force_unarmed = 1\n'
          '~ temp delta169 = -2\n'
          '{ b8_has_disc(PsiScreen):\n'
          '    ~ delta169 = 0\n'
          '}\n'
          '-> combat_temp("Vordak", 18, 26, 0, 0, 1, delta169, 99) ->')],
    176: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect115\n\+ \[[^\n]*?-> sect334\n",
          'If your total is now 0\u20135.\n'
          'If it is 6 or more.\n'
          '// P1: Hunt+3 <=5->115 else->334\n'
          '~ temp roll = roll_rnt()\n'
          '{ b8_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '**You pick {roll}.**\n'
          '{roll <= 5:\n'
          '    -> sect115\n'
          '- else:\n'
          '    -> sect334\n'
          '}\n')],
    183: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Gnaag Helghast", 34, 48, 0, 0, 1) ->',
          '// P1: ignore R1 eloss + Spirit+2 + drain2 unless Psi + MB-only (win->268)\n'
          '~ temp delta183 = 0\n'
          '{ b8_has_spirit() == 1:\n'
          '    ~ delta183 = 2\n'
          '}\n'
          '{ b8_has_disc(PsiScreen) == 0:\n'
          '    ~ b8_round_drain = 2\n'
          '}\n'
          '~ b8_ignore_first_eloss = 1\n'
          '-> combat_temp("Gnaag Helghast", 34, 48, 0, 0, 1, delta183, 99) ->')],
    199: [("str",
          '// TODO(immunity)\n-> combat("Kezoor", 26, 43, 0, 0, 1) ->',
          '// P1: immune-both + halve (win->46)\n'
          '~ b8_psi_immune = 1\n'
          '~ b8_half_lloss = 1\n'
          '-> combat("Kezoor", 26, 43, 0, 0, 1) ->')],
    205: [("str",
          '// TODO(evade-rounds)\n-> combat("Ghagrim", 23, 38, 1, 3, 0) ->',
          '// P1: ev-after-3 verified (ev->309 win->9)\n'
          '-> combat("Ghagrim", 23, 38, 1, 3, 0) ->')],
    209: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect162\n\+ \[[^\n]*?-> sect303\n",
          'If the total is now 0\u20136.\n'
          'If it is 7 or more.\n'
          '// P1: Animal+3 + arrow 0-safe <=6->162 else->303\n'
          '~ temp fired209 = b8_use_arrow()\n'
          '{ fired209 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b8_arrows}.**\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '{ b8_has_disc(AnimalControl):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '**You pick {roll}.**\n'
          '{roll <= 6:\n'
          '    -> sect162\n'
          '- else:\n'
          '    -> sect303\n'
          '}\n')],
    231: [("str",
          '-> combat("Monks of the Sword", 22, 36, 0, 0, 0) ->',
          '// P1: verified (win->328)\n'
          '-> combat("Monks of the Sword", 22, 36, 0, 0, 0) ->')],
    233: [("str",
          '-> combat("Rogue Miner", 17, 25, 0, 0, 0) ->',
          '// P1: verified (win->321)\n'
          '-> combat("Rogue Miner", 17, 25, 0, 0, 0) ->')],
    241: [("str",
          '-> combat("Hunting Dogs", 15, 25, 0, 0, 0) ->',
          '// P1: verified (win->247)\n'
          '-> combat("Hunting Dogs", 15, 25, 0, 0, 0) ->')],
    246: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect184\n\+ \[[^\n]*?-> sect4\n\+ \[[^\n]*?-> sect213\n",
          'If your total is now 0\u20134.\n'
          'If it is 5\u20137.\n'
          'If it is 8 or more.\n'
          '// P1: WM-Bow+3 + arrow 0-safe <=4->184 <=7->4 else->213\n'
          '~ temp fired246 = b8_use_arrow()\n'
          '{ fired246 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b8_arrows}.**\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '{ b8_has_disc(Weaponmastery) and b8_wm ? WMBow:\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '**You pick {roll}.**\n'
          '{\n'
          '- roll <= 4:\n'
          '    -> sect184\n'
          '- roll <= 7:\n'
          '    -> sect4\n'
          '- else:\n'
          '    -> sect213\n'
          '}\n')],
    251: [("str",
          '-> combat("Bourn the Bowyer", 19, 24, 0, 0, 0) ->',
          '// P1: ignore R1 lloss (win->87)\n'
          '~ b8_ignore_first_lloss = 1\n'
          '-> combat("Bourn the Bowyer", 19, 24, 0, 0, 0) ->')],
    252: [("str",
          '-> combat("Xlorg", 22, 30, 0, 0, 0) ->',
          '// P1: unarmed R1-2 (win->313)\n'
          '~ b8_unarmed_rounds = 2\n'
          '-> combat("Xlorg", 22, 30, 0, 0, 0) ->')],
    257: [("str",
          '// TODO(immunity)\n-> combat("Boran", 20, 29, 0, 0, 1) ->',
          '// P1: MB-only + capped2 (win->12 timeout->163)\n'
          '-> combat_capped("Boran", 20, 29, 0, 0, 1, 2) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect163\n\+ \[[^\n]*?-> sect12\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "timeout":\n'
          '    -> sect163\n'
          '}\n'
          '-> sect12\n')],
    265: [("str",
          '-> combat("Xlorg", 22, 30, 0, 0, 0) ->',
          '// P1: verified (win->313)\n'
          '-> combat("Xlorg", 22, 30, 0, 0, 0) ->')],
    284: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect302\n\+ \[[^\n]*?-> sect119\n",
          'If your total is now 5 or less.\n'
          'If it is now 6 or more.\n'
          '// P1: Primate+3 <=5->302 else->119\n'
          '~ temp roll = roll_rnt()\n'
          '{ b8_is_primate() == 1:\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '**You pick {roll}.**\n'
          '{roll <= 5:\n'
          '    -> sect302\n'
          '- else:\n'
          '    -> sect119\n'
          '}\n')],
    287: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Vordak 1", 22, 28, 0, 0, 1) ->',
          '// P1: -2 unless Psi whole + MB-only + double (seq x2 win->79)\n'
          '~ temp delta287 = -2\n'
          '{ b8_has_disc(PsiScreen):\n'
          '    ~ delta287 = 0\n'
          '}\n'
          '~ double_eloss = 1\n'
          '-> combat_temp("Vordak 1", 22, 28, 0, 0, 1, delta287, 99) ->'),
         ("str",
          '-> combat("Vordak 2", 21, 26, 0, 0, 1) ->',
          '// P1: sequential 2nd same delta\n'
          '-> combat_temp("Vordak 2", 21, 26, 0, 0, 1, delta287, 99) ->')],
    296: [("str",
          '~ temp roll = roll_rnt() + 3\n**You pick {roll}.**\n{roll <= 4:\n    -> sect69\n- else:\n    -> sect140\n}\n// TODO(hand-rnt)',
          '// P1: Hunt+Primate+3 <=4->69 else->140 (draft +3 unconditional fixed)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b8_has_disc(Huntmastery) and b8_is_primate() == 1:\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '**You pick {roll}.**\n'
          '{roll <= 4:\n'
          '    -> sect69\n'
          '- else:\n'
          '    -> sect140\n'
          '}')],
    298: [("str",
          '// TODO(temp-mods)\n-> combat("Rogue Miner", 17, 25, 0, 0, 0) ->',
          '// P1: -3 R1-2 unless Hunt (win->321)\n'
          '~ temp delta298 = -3\n'
          '{ b8_has_disc(Huntmastery):\n'
          '    ~ delta298 = 0\n'
          '}\n'
          '-> combat_temp("Rogue Miner", 17, 25, 0, 0, 0, delta298, 2) ->')],
    305: [("str",
          '-> combat("Hunting Dogs", 15, 25, 0, 0, 0) ->',
          '// P1: verified (win->247)\n'
          '-> combat("Hunting Dogs", 15, 25, 0, 0, 0) ->')],
    308: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Gnaag Helghast", 38, 48, 0, 0, 1) ->',
          '// P1: Spirit+2 + drain2 unless Psi + MB-only + double (win->195)\n'
          '~ temp delta308 = 0\n'
          '{ b8_has_spirit() == 1:\n'
          '    ~ delta308 = 2\n'
          '}\n'
          '{ b8_has_disc(PsiScreen) == 0:\n'
          '    ~ b8_round_drain = 2\n'
          '}\n'
          '~ double_eloss = 1\n'
          '-> combat_temp("Gnaag Helghast", 38, 48, 0, 0, 1, delta308, 99) ->')],
    310: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect184\n\+ \[[^\n]*?-> sect213\n",
          'If your total is now 0\u20138.\n'
          'If it is 9 or more.\n'
          '// P1: WM-Bow+3 + arrow 0-safe <=8->184 else->213\n'
          '~ temp fired310 = b8_use_arrow()\n'
          '{ fired310 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b8_arrows}.**\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '{ b8_has_disc(Weaponmastery) and b8_wm ? WMBow:\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '**You pick {roll}.**\n'
          '{roll <= 8:\n'
          '    -> sect184\n'
          '- else:\n'
          '    -> sect213\n'
          '}\n')],
    313: [("str",
          '// TODO(temp-mods)\n-> combat("Xlorg", 23, 32, 0, 0, 0) ->',
          '// P1: -4 whole unless Hunt (win->160)\n'
          '~ temp delta313 = -4\n'
          '{ b8_has_disc(Huntmastery):\n'
          '    ~ delta313 = 0\n'
          '}\n'
          '-> combat_temp("Xlorg", 23, 32, 0, 0, 0, delta313, 99) ->')],
    323: [("str",
          '// TODO(immunity)\n// TODO(evade-rounds)\n-> combat("Monks of the Sword", 24, 42, 1, 3, 1) ->',
          '// P1: unarmed R1-2 + MB-only + ev-after-3 (ev->191 win->293)\n'
          '~ b8_unarmed_rounds = 2\n'
          '-> combat("Monks of the Sword", 24, 42, 1, 3, 1) ->')],
    333: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Anapheg", 18, 50, 0, 0, 1) ->',
          '// P1: -2 unless Psi + MB-only (win->197)\n'
          '~ temp delta333 = -2\n'
          '{ b8_has_disc(PsiScreen):\n'
          '    ~ delta333 = 0\n'
          '}\n'
          '-> combat_temp("Anapheg", 18, 50, 0, 0, 1, delta333, 99) ->')],
    339: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n// TODO(evade-rounds)\n-> combat("Rahgu", 23, 33, 1, 3, 1) ->',
          '// P1: -8 unless Nexus+Primate + immune-both + ev-after-3 (ev->48 win->344)\n'
          '~ b8_psi_immune = 1\n'
          '~ temp delta339 = -8\n'
          '{ b8_has_disc(Nexus) and b8_is_primate() == 1:\n'
          '    ~ delta339 = 0\n'
          '}\n'
          '-> combat_temp("Rahgu", 23, 33, 1, 3, 1, delta339, 99) ->')],
    346: [("str",
          '// TODO(evade-rounds)\n-> combat("Ghagrim", 23, 38, 1, 3, 0) ->',
          '// P1: ev-after-3 verified (ev->309 win->9)\n'
          '-> combat("Ghagrim", 23, 38, 1, 3, 0) ->')],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 08 first")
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
