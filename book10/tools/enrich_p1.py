#!/usr/bin/env python3
"""P1 combat/RNT enrichment for Book 10 draft (idempotent, stdlib only).

Combat + RNT mechanics per draft structure (verified vs sect raw for
thresholds/modifiers). Section numbers, stat numbers and Ink code
templates only. Match patterns avoid prose (regex for generated
labels, Ink code context + divert targets + TODO comments).

Requires book10/rules.ink P1 extensions (combat/capped/surprise/temp/
win_branch, b10_effective_cs, b10_has_disc, Bow/psi/circle/flags,
venom/unarmed/steal) before inklecate. Emitted Ink uses bare **bold**;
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
BOOK10 = HERE.parent
FULL = BOOK10 / "build" / "full"
CHUNKS = book_paths(BOOK10).chunks

MARKER = "// P1:"

PATCHES = {
    2: [("str",
          '-> combat("Drakkarim Garrison", 26, 39, 0, 0, 0) ->',
          '// P1: verified plain (win->332)\n'
          '-> combat("Drakkarim Garrison", 26, 39, 0, 0, 0) ->')],
    23: [("str",
          '-> combat("Partisan Horseman", 17, 24, 0, 0, 0) ->',
          '// P1: verified plain + bow-noop arrow-flavor (win->239)\n'
          '-> combat("Partisan Horseman", 17, 24, 0, 0, 0) ->')],
    28: [("str",
          '// TODO(temp-mods)\n-> combat("Ciquali", 29, 36, 0, 0, 0) ->',
          '// P1: -3 unless Hunt + timed <=4->169 else->309 (win_branch save, first-1 approx whole)\n'
          '~ temp saved28 = lw_cs\n'
          '{ b10_has_disc(Huntmastery) == 0:\n'
          '    ~ lw_cs = lw_cs - 3\n'
          '}\n'
          '-> combat_win_branch("Ciquali", 29, 36, 0, 99) ->'),
        ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect169\n\+ \[[^\n]*?-> sect309\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    ~ lw_cs = saved28\n'
          '    -> game_over\n'
          '- combat_result == "timeout":\n'
          '    ~ lw_cs = saved28\n'
          '    -> sect309\n'
          '}\n'
          '~ lw_cs = saved28\n'
          '{ b10_win_rounds <= 4:\n'
          '    -> sect169\n'
          '- else:\n'
          '    -> sect309\n'
          '}\n')],
    33: [("str",
          '-> combat("Halgar", 24, 30, 0, 0, 0) ->',
          '// P1: verified plain + bow-noop cannot-use (win->145)\n'
          '-> combat("Halgar", 24, 30, 0, 0, 0) ->')],
    41: [("str",
          '-> combat("Roark", 18, 20, 0, 0, 0) ->',
          '// P1: timed win<=3->326 else->10 (win_branch)\n'
          '-> combat_win_branch("Roark", 18, 20, 0, 99) ->'),
        ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect326\n\+ \[[^\n]*?-> sect10\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '}\n'
          '{ b10_win_rounds <= 3:\n'
          '    -> sect326\n'
          '- else:\n'
          '    -> sect10\n'
          '}\n')],
    54: [("str",
          '// TODO(temp-mods)\n-> combat("Lapillibore", 16, 50, 0, 0, 0) ->',
          '// P1: -3 whole + WM-Bow -2 + unarmed-std + bow-noop (win->237)\n'
          '~ temp delta54 = -3\n'
          '{ b10_has_disc(Weaponmastery) and b10_wm ? WMBow:\n'
          '    ~ delta54 = -2\n'
          '}\n'
          '-> combat_temp("Lapillibore", 16, 50, 0, 0, 0, delta54, 99) ->')],
    76: [("str",
          '// TODO(immunity)\n-> combat("Bhakish", 21, 25, 0, 0, 1) ->',
          '// P1: immune-both (win->34)\n'
          '~ b10_psi_immune = 1\n'
          '-> combat("Bhakish", 21, 25, 0, 0, 1) ->')],
    81: [("str",
          '-> combat("Akataz Pack", 28, 45, 1, 0, 0) ->',
          '// P1: double + ev-immediate (ev->340 win->268)\n'
          '~ double_eloss = 1\n'
          '-> combat("Akataz Pack", 28, 45, 1, 0, 0) ->')],
    109: [("str",
          '-> combat("Élite Death Knights", 38, 45, 0, 0, 0) ->',
          '// P1: verified plain + bow-noop arrow-flavor (win->162)\n'
          '-> combat("Élite Death Knights", 38, 45, 0, 0, 0) ->')],
    113: [("str",
          '// TODO(immunity)\n// TODO(mech-gold)\n// TODO(evade-rounds)\n-> combat("Baron Shinzar (with Ogg-kor-kaggaz)", 40, 50, 1, 3, 1) ->',
          '// TODO(mech-gold)\n'
          '// P1: immune-both + ev-after-3 + sword-noop (ev->229 win->300)\n'
          '~ b10_psi_immune = 1\n'
          '-> combat("Baron Shinzar (with Ogg-kor-kaggaz)", 40, 50, 1, 3, 1) ->')],
    115: [("str",
          '-> combat("Drakkarim", 22, 32, 0, 0, 0) ->',
          '// P1: verified plain (win->297)\n'
          '-> combat("Drakkarim", 22, 32, 0, 0, 0) ->')],
    118: [("str",
          '// TODO(temp-mods)\n// TODO(evade-rounds)\n-> combat("Partisan Horsemen", 28, 32, 1, 2, 0) ->',
          '// P1: Animal+2 whole + ev-after-2 (ev->39 win->239)\n'
          '~ temp delta118 = 0\n'
          '{ b10_has_disc(AnimalControl):\n'
          '    ~ delta118 = 2\n'
          '}\n'
          '-> combat_temp("Partisan Horsemen", 28, 32, 1, 2, 0, delta118, 99) ->')],
    119: [("str",
          '-> combat("Krorn", 20, 33, 0, 0, 0) ->',
          '// P1: verified plain + bow-noop arrow-flavor (win->84)\n'
          '-> combat("Krorn", 20, 33, 0, 0, 0) ->')],
    126: [("str",
          '-> combat("Krorn Pack", 23, 60, 0, 0, 0) ->',
          '// P1: timed win<=4->11 else->321 + bow-noop (win_branch)\n'
          '-> combat_win_branch("Krorn Pack", 23, 60, 0, 99) ->'),
        ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect11\n\+ \[[^\n]*?-> sect321\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '}\n'
          '{ b10_win_rounds <= 4:\n'
          '    -> sect11\n'
          '- else:\n'
          '    -> sect321\n'
          '}\n')],
    132: [("str",
          '-> combat("Partisans", 24, 36, 1, 0, 0) ->',
          '// P1: ev-immediate verified (ev->23 win->170)\n'
          '-> combat("Partisans", 24, 36, 1, 0, 0) ->')],
    133: [("str",
          '// TODO(immunity)\n-> combat("Cener Ghosts", 32, 40, 0, 0, 1) ->',
          '// P1: immune-both + double (win->156)\n'
          '~ b10_psi_immune = 1\n'
          '~ double_eloss = 1\n'
          '-> combat("Cener Ghosts", 32, 40, 0, 0, 1) ->')],
    143: [("str",
          '-> combat("Ziran", 25, 33, 0, 0, 0) ->',
          '// P1: verified plain (win->56)\n'
          '-> combat("Ziran", 25, 33, 0, 0, 0) ->')],
    148: [("str",
          '// TODO(immunity)\n-> combat("Death Knight", 24, 40, 0, 0, 1) ->',
          '// P1: immune-both + shield/bow-noop (win->206)\n'
          '~ b10_psi_immune = 1\n'
          '-> combat("Death Knight", 24, 40, 0, 0, 1) ->')],
    168: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Cener Ghosts", 24, 40, 0, 0, 1) ->',
          '// P1: +2 whole + immune-both (win->156)\n'
          '~ b10_psi_immune = 1\n'
          '~ temp delta168 = 2\n'
          '-> combat_temp("Cener Ghosts", 24, 40, 0, 0, 1, delta168, 99) ->')],
    170: [("str",
          '-> combat("Partisan Horseman", 17, 24, 0, 0, 0) ->',
          '// P1: verified plain + bow-noop arrow-flavor (win->239)\n'
          '-> combat("Partisan Horseman", 17, 24, 0, 0, 0) ->')],
    172: [("str",
          '-> combat("Gorodon", 29, 36, 0, 0, 0) ->',
          '// P1: halve CS whole (win->217)\n'
          '~ temp saved172 = lw_cs\n'
          '~ lw_cs = lw_cs / 2\n'
          '-> combat("Gorodon", 29, 36, 0, 0, 0) ->'),
        ("str",
          '-> sect217',
          '~ lw_cs = saved172\n-> sect217')],
    180: [("str",
          '// TODO(immunity)\n-> combat("Death Knight", 24, 38, 0, 0, 1) ->',
          '// P1: timed win<=2->316 else->261 + immune-both (win_branch)\n'
          '~ b10_psi_immune = 1\n'
          '-> combat_win_branch("Death Knight", 24, 38, 1, 99) ->'),
        ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect316\n\+ \[[^\n]*?-> sect261\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '}\n'
          '{ b10_win_rounds <= 2:\n'
          '    -> sect316\n'
          '- else:\n'
          '    -> sect261\n'
          '}\n')],
    187: [("str",
          '-> combat("Taintor Wolf", 27, 49, 0, 0, 0) ->',
          '// P1: timed win<=4->202 else->234 (win_branch)\n'
          '-> combat_win_branch("Taintor Wolf", 27, 49, 0, 99) ->'),
        ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect202\n\+ \[[^\n]*?-> sect234\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '}\n'
          '{ b10_win_rounds <= 4:\n'
          '    -> sect202\n'
          '- else:\n'
          '    -> sect234\n'
          '}\n')],
    208: [("str",
          '-> combat("Halgar", 24, 30, 0, 0, 0) ->',
          '// P1: pre-2 + bow-noop cannot-use (win->145)\n'
          '~ lw_end = lw_end - 2\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '-> combat("Halgar", 24, 30, 0, 0, 0) ->')],
    211: [("str",
          '// TODO(immunity)\n-> combat("Hammerlander", 24, 31, 0, 0, 1) ->',
          '// P1: immune-both + shield-noop (win->87)\n'
          '~ b10_psi_immune = 1\n'
          '-> combat("Hammerlander", 24, 31, 0, 0, 1) ->')],
    216: [("str",
          '// TODO(mech-item)\n-> combat("Partisans", 24, 36, 1, 0, 0) ->',
          '// TODO(mech-item)\n'
          '// P1: ev-immediate verified (ev->23 win->170)\n'
          '-> combat("Partisans", 24, 36, 1, 0, 0) ->')],
    245: [("str",
          '// TODO(temp-mods)\n-> combat("Ciquali", 21, 36, 0, 0, 0) ->',
          '// P1: +2 whole + timed <=4->169 else->309 (win_branch save)\n'
          '~ temp saved245 = lw_cs\n'
          '~ lw_cs = lw_cs + 2\n'
          '-> combat_win_branch("Ciquali", 21, 36, 0, 99) ->'),
        ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect169\n\+ \[[^\n]*?-> sect309\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    ~ lw_cs = saved245\n'
          '    -> game_over\n'
          '- combat_result == "timeout":\n'
          '    ~ lw_cs = saved245\n'
          '    -> sect309\n'
          '}\n'
          '~ lw_cs = saved245\n'
          '{ b10_win_rounds <= 4:\n'
          '    -> sect169\n'
          '- else:\n'
          '    -> sect309\n'
          '}\n')],
    251: [("str",
          '// TODO(temp-mods)\n-> combat("Zagganozod", 24, 35, 0, 0, 0) ->',
          '// P1: +2 R1 + bow-noop loose-flavor (win->271)\n'
          '~ temp delta251 = 2\n'
          '-> combat_temp("Zagganozod", 24, 35, 0, 0, 0, delta251, 1) ->')],
    252: [("str",
          '// TODO(immunity)\n-> combat("Ziran (with Powerstave)", 40, 50, 0, 0, 1) ->',
          '// P1: immune-both + sword-noop (win->305)\n'
          '~ b10_psi_immune = 1\n'
          '-> combat("Ziran (with Powerstave)", 40, 50, 0, 0, 1) ->')],
    254: [("str",
          '-> combat("Akataz", 27, 43, 0, 0, 0) ->',
          '// P1: pre-6 + double (win->220)\n'
          '~ lw_end = lw_end - 6\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '~ double_eloss = 1\n'
          '-> combat("Akataz", 27, 43, 0, 0, 0) ->')],
    274: [("str",
          '-> combat("Pirsian Swordsman 1", 18, 31, 0, 0, 0) ->',
          '// P1: sequential 1/2 (win->68)\n'
          '-> combat("Pirsian Swordsman 1", 18, 31, 0, 0, 0) ->'),
        ("str",
          '-> combat("Pirsian Swordsman 2", 17, 29, 0, 0, 0) ->',
          '// P1: sequential 2/2\n'
          '-> combat("Pirsian Swordsman 2", 17, 29, 0, 0, 0) ->')],
    286: [("str",
          '// TODO(immunity)\n// TODO(1-link-other)\n-> combat("Demonlord Tagazin", 45, 65, 0, 0, 1) ->',
          '// TODO(1-link-other)\n'
          '// P1: immune-both (win->20)\n'
          '~ b10_psi_immune = 1\n'
          '-> combat("Demonlord Tagazin", 45, 65, 0, 0, 1) ->')],
    288: [("str",
          '// TODO(temp-mods)\n-> combat("Hammerlanders", 29, 40, 0, 0, 0) ->',
          '// P1: +2 whole (win->44)\n'
          '~ temp delta288 = 2\n'
          '-> combat_temp("Hammerlanders", 29, 40, 0, 0, 0, delta288, 99) ->')],
    304: [("str",
          '// TODO(temp-mods)\n-> combat("Lapillibore", 16, 50, 0, 0, 0) ->',
          '// P1: -3 whole + no-shield + no-sword + bow-noop (win->72)\n'
          '~ b10_no_shield = 1\n'
          '~ b10_no_sword = 1\n'
          '~ temp delta304 = -3\n'
          '-> combat_temp("Lapillibore", 16, 50, 0, 0, 0, delta304, 99) ->')],
    311: [("str",
          '// TODO(immunity)\n-> combat("Bhakish", 21, 28, 0, 0, 1) ->',
          '// P1: immune-both (win->34)\n'
          '~ b10_psi_immune = 1\n'
          '-> combat("Bhakish", 21, 28, 0, 0, 1) ->')],
    312: [("str",
          '-> combat("Taintor Wolf (wounded)", 21, 36, 0, 0, 0) ->',
          '// P1: verified plain (win->178)\n'
          '-> combat("Taintor Wolf (wounded)", 21, 36, 0, 0, 0) ->')],
    315: [("str",
          '-> combat("Krorn", 23, 35, 0, 0, 0) ->',
          '// P1: verified plain + bow-noop (win->84)\n'
          '-> combat("Krorn", 23, 35, 0, 0, 0) ->')],
    318: [("str",
          '-> combat("Drakkarim Garrison", 26, 39, 0, 0, 0) ->',
          '// P1: verified plain (win->332)\n'
          '-> combat("Drakkarim Garrison", 26, 39, 0, 0, 0) ->')],
    320: [("str",
          '-> combat("Élite Death Knights", 42, 48, 0, 0, 0) ->',
          '// P1: verified plain (win->162)\n'
          '-> combat("Élite Death Knights", 42, 48, 0, 0, 0) ->')],
    336: [("str",
          '-> combat("Taintor Wolf", 26, 46, 0, 0, 0) ->',
          '// P1: timed win<=4->202 else->234 + unarmed R1 + bow-noop (win_branch)\n'
          '~ b10_unarmed_rounds = 1\n'
          '-> combat_win_branch("Taintor Wolf", 26, 46, 0, 99) ->'),
        ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect202\n\+ \[[^\n]*?-> sect234\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '}\n'
          '{ b10_win_rounds <= 4:\n'
          '    -> sect202\n'
          '- else:\n'
          '    -> sect234\n'
          '}\n')],
    344: [("str",
          '-> combat("Zagganozod", 20, 32, 0, 0, 0) ->',
          '// P1: verified plain + bow-noop + evade-noop (win->271)\n'
          '-> combat("Zagganozod", 20, 32, 0, 0, 0) ->')],
    348: [("str",
          '-> combat("Drakkarim Assault-captain", 31, 35, 0, 0, 0) ->',
          '// P1: verified plain (win->177)\n'
          '-> combat("Drakkarim Assault-captain", 31, 35, 0, 0, 0) ->')],
    349: [("str",
          '// TODO(mech-item)\n-> combat("Taintor Wolf", 25, 42, 0, 0, 0) ->',
          '// TODO(mech-item)\n'
          '// P1: timed win<=4->202 else->234 + bow-noop (win_branch)\n'
          '-> combat_win_branch("Taintor Wolf", 25, 42, 0, 99) ->'),
        ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect202\n\+ \[[^\n]*?-> sect234\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '}\n'
          '{ b10_win_rounds <= 4:\n'
          '    -> sect202\n'
          '- else:\n'
          '    -> sect234\n'
          '}\n')],
    11: [("regex",
          r"// TODO\(mech-item\)\n// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect310\n\+ \[[^\n]*?-> sect229\n",
          '// TODO(mech-item)\n'
          '// P1: Hunt+2 <=3->310 else->229 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b10_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 3:\n'
          '    -> sect310\n'
          '- else:\n'
          '    -> sect229\n'
          '}\n')],
    16: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect264\n\+ \[[^\n]*?-> sect121\n\+ \[[^\n]*?-> sect319\n",
          '// P1: Hunt+3 + arrow 0-safe <=2->264 <=5->121 else->319 (boring silent)\n'
          '~ temp fired16 = b10_use_arrow()\n'
          '{ fired16 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b10_arrows}.**\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '{ b10_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{\n'
          '- roll <= 2:\n'
          '    -> sect264\n'
          '- roll <= 5:\n'
          '    -> sect121\n'
          '- else:\n'
          '    -> sect319\n'
          '}\n')],
    27: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect54\n\+ \[[^\n]*?-> sect15\n",
          '// P1: Hunt+3 <=3->54 else->15 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b10_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 3:\n'
          '    -> sect54\n'
          '- else:\n'
          '    -> sect15\n'
          '}\n')],
    44: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect264\n\+ \[[^\n]*?-> sect121\n\+ \[[^\n]*?-> sect319\n",
          '// P1: Hunt+3 + arrow 0-safe <=2->264 <=5->121 else->319 (boring silent)\n'
          '~ temp fired44 = b10_use_arrow()\n'
          '{ fired44 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b10_arrows}.**\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '{ b10_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{\n'
          '- roll <= 2:\n'
          '    -> sect264\n'
          '- roll <= 5:\n'
          '    -> sect121\n'
          '- else:\n'
          '    -> sect319\n'
          '}\n')],
    48: [("str",
          '// TODO(mech-item)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// TODO(mech-item)\n'
          '// P1: verified plain <=4->304 else->289 (boring silent)\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '~ temp roll = roll_rnt()')],
    66: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect264\n\+ \[[^\n]*?-> sect121\n\+ \[[^\n]*?-> sect319\n",
          '// P1: Hunt+3 + arrow 0-safe <=2->264 <=5->121 else->319 (boring silent)\n'
          '~ temp fired66 = b10_use_arrow()\n'
          '{ fired66 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b10_arrows}.**\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '{ b10_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{\n'
          '- roll <= 2:\n'
          '    -> sect264\n'
          '- roll <= 5:\n'
          '    -> sect121\n'
          '- else:\n'
          '    -> sect319\n'
          '}\n')],
    70: [("str",
          '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// P1: verified plain <=2->336 <=7->349 else->195 (boring silent)\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '~ temp roll = roll_rnt()')],
    94: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect13\n\+ \[[^\n]*?-> sect107\n\+ \[[^\n]*?-> sect338\n",
          '// P1: Solaris->13 else Invis+2 <=6->107 else->338 (boring silent, mix_skip)\n'
          '{ b10_has_solaris() == 1:\n'
          '    -> sect13\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '{ b10_has_disc(Invisibility):\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 6:\n'
          '    -> sect107\n'
          '- else:\n'
          '    -> sect338\n'
          '}\n')],
    96: [("str",
          '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// P1: verified plain <=7->9 else->272 (boring silent)\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '~ temp roll = roll_rnt()')],
    103: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect154\n\+ \[[^\n]*?-> sect215\n",
          '// P1: Hunt+3 <=6->154 else->215 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b10_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 6:\n'
          '    -> sect154\n'
          '- else:\n'
          '    -> sect215\n'
          '}\n')],
    108: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect91\n\+ \[[^\n]*?-> sect283\n\+ \[[^\n]*?-> sect153\n",
          '// P1: Animal/Hunt+3 <=1->91 <=6->283 else->153 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b10_has_disc(AnimalControl) or b10_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{\n'
          '- roll <= 1:\n'
          '    -> sect91\n'
          '- roll <= 6:\n'
          '    -> sect283\n'
          '- else:\n'
          '    -> sect153\n'
          '}\n')],
    128: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect95\n\+ \[[^\n]*?-> sect233\n",
          '// P1: +1 base + Hunt+2 <=6->95 else->233 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '~ roll = roll + 1\n'
          '{ b10_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 6:\n'
          '    -> sect95\n'
          '- else:\n'
          '    -> sect233\n'
          '}\n')],
    144: [("str",
          '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// P1: verified plain <=4->59 else->259 (boring silent)\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '~ temp roll = roll_rnt()')],
    166: [("str",
          '// TODO(mech-item)\n// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect186',
          '// TODO(mech-item)\n'
          '// P1: cost 0=10 Hunt-2 END loss (single->186, loud)\n'
          '~ temp roll = roll_rnt()\n'
          '{ roll == 0:\n'
          '    ~ roll = 10\n'
          '}\n'
          '{ b10_has_disc(Huntmastery):\n'
          '    ~ roll = roll - 2\n'
          '    { roll < 0:\n'
          '        ~ roll = 0\n'
          '    }\n'
          '}\n'
          '**You pick {roll}.**\n'
          '~ lw_end = lw_end - roll\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '**Lost {roll} END. (END: {lw_end})**\n'
          '-> sect186')],
    194: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect67\n\+ \[[^\n]*?-> sect335\n",
          '// P1: Solaris+3 <=6->67 else->335 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b10_has_solaris() == 1:\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 6:\n'
          '    -> sect67\n'
          '- else:\n'
          '    -> sect335\n'
          '}\n')],
    203: [("str",
          '// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect190',
          '// P1: cost Curing-3 END loss (single->190, loud)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b10_has_disc(Curing):\n'
          '    ~ roll = roll - 3\n'
          '    { roll < 0:\n'
          '        ~ roll = 0\n'
          '    }\n'
          '}\n'
          '**You pick {roll}.**\n'
          '~ lw_end = lw_end - roll\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '**Lost {roll} END. (END: {lw_end})**\n'
          '-> sect190')],
    212: [("str",
          '// TODO(mech-item)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// TODO(mech-item)\n'
          '// P1: verified plain <=4->221 else->32 (boring silent)\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '~ temp roll = roll_rnt()')],
    218: [("str",
          '// TODO(mech-gold)\n// TODO(mech-item)\n// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect29',
          '// TODO(mech-gold)\n// TODO(mech-item)\n'
          '// P1: roll kept loud, gold/item P2 (single->29)\n'
          '~ temp roll = roll_rnt()\n'
          '**You pick {roll}.**\n'
          '-> sect29')],
    224: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect265\n\+ \[[^\n]*?-> sect43\n",
          '// P1: Hunt+2 <=6->265 else->43 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b10_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 6:\n'
          '    -> sect265\n'
          '- else:\n'
          '    -> sect43\n'
          '}\n')],
    234: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect312\n\+ \[[^\n]*?-> sect178\n",
          '// P1: Fire+5 <=6->312 else->178 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b10_has_fire() == 1:\n'
          '    ~ roll = roll + 5\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 6:\n'
          '    -> sect312\n'
          '- else:\n'
          '    -> sect178\n'
          '}\n')],
    235: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect182\n\+ \[[^\n]*?-> sect279\n",
          '// P1: Hunt+1 Solaris+2 <=5->182 else->279 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b10_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 1\n'
          '}\n'
          '{ b10_has_solaris() == 1:\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 5:\n'
          '    -> sect182\n'
          '- else:\n'
          '    -> sect279\n'
          '}\n')],
    267: [("regex",
          r"// TODO\(mech-item\)\n// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect208\n\+ \[[^\n]*?-> sect33\n",
          '// TODO(mech-item)\n'
          '// P1: Hunt+3 <=4->208 else->33 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b10_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 4:\n'
          '    -> sect208\n'
          '- else:\n'
          '    -> sect33\n'
          '}\n')],
    281: [("str",
          '// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect156',
          '// P1: cost 0=10 END loss (single->156, loud)\n'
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
          '-> sect156')],
    284: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect236\n\+ \[[^\n]*?-> sect183\n",
          '// P1: Animal/Hunt+3 + arrow 0-safe <=4->236 else->183 (boring silent)\n'
          '~ temp fired284 = b10_use_arrow()\n'
          '{ fired284 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b10_arrows}.**\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '{ b10_has_disc(AnimalControl) or b10_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 4:\n'
          '    -> sect236\n'
          '- else:\n'
          '    -> sect183\n'
          '}\n')],
    293: [("str",
          '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// P1: verified plain <=7->149 else->164 (boring silent)\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '~ temp roll = roll_rnt()')],
    330: [("regex",
          r"// TODO\(mech-item\)\n// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect243\n\+ \[[^\n]*?-> sect99\n\+ \[[^\n]*?-> sect184\n",
          '// TODO(mech-item)\n'
          '// P1: Hunt+2 Solaris+2 <=1->243 <=7->99 else->184 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b10_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '{ b10_has_solaris() == 1:\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{\n'
          '- roll <= 1:\n'
          '    -> sect243\n'
          '- roll <= 7:\n'
          '    -> sect99\n'
          '- else:\n'
          '    -> sect184\n'
          '}\n')],
    332: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect348\n\+ \[[^\n]*?-> sect47\n",
          '// P1: Solaris+3 <=6->348 else->47 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b10_has_solaris() == 1:\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 6:\n'
          '    -> sect348\n'
          '- else:\n'
          '    -> sect47\n'
          '}\n')],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 10 first")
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
