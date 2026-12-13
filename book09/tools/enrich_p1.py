#!/usr/bin/env python3
"""P1 combat/RNT enrichment for Book 9 draft (idempotent, stdlib only).

Combat + RNT mechanics per draft prose (verified vs sect raw for
thresholds/modifiers). Section numbers, stat numbers and Ink code
templates only. Match patterns avoid prose (regex for generated
labels, Ink code context + divert targets + TODO comments).

Requires book09/rules.ink P1 extensions (combat/capped/surprise/temp/
win_branch, b9_effective_cs, b9_has_disc, Bow/psi/circle/flags,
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
BOOK09 = HERE.parent
FULL = BOOK09 / "build" / "full"
CHUNKS = book_paths(BOOK09).chunks

MARKER = "// P1:"

PATCHES = {
    3: [("str",
          '-> combat("Strongroom Guard", 13, 22, 0, 0, 0) ->',
          '// P1: timed win<=3->117 else->276 (win_branch, =3 fast)\n'
          '-> combat_win_branch("Strongroom Guard", 13, 22, 0, 99) ->'),
        ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect117\n\+ \[[^\n]*?-> sect276\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '}\n'
          '{ b9_win_rounds <= 3:\n'
          '    -> sect117\n'
          '- else:\n'
          '    -> sect276\n'
          '}\n')],
    10: [("str",
          '// TODO(immunity)\n-> combat("Zakhan Kimah", 30, 38, 0, 0, 1) ->',
          '// P1: immune-both (win->350)\n'
          '~ b9_psi_immune = 1\n'
          '-> combat("Zakhan Kimah", 30, 38, 0, 0, 1) ->')],
    32: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Roctopus", 18, 18, 0, 0, 1) ->',
          '// P1: -2 whole + immune-both (win->139)\n'
          '~ b9_psi_immune = 1\n'
          '~ temp delta32 = -2\n'
          '-> combat_temp("Roctopus", 18, 18, 0, 0, 1, delta32, 99) ->')],
    36: [("str",
          '-> combat("Drunken Mercenary", 15, 26, 1, 0, 0) ->',
          '// P1: ev-immediate verified (ev->328 win->170)\n'
          '-> combat("Drunken Mercenary", 15, 26, 1, 0, 0) ->')],
    46: [("str",
          '// TODO(immunity)\n// TODO(mech-item)\n-> combat("Crocaryx", 12, 38, 0, 0, 1) ->',
          '// TODO(mech-item)\n'
          '// P1: MB-only + surprise free2 (win->241)\n'
          '-> combat_surprise("Crocaryx", 12, 38, 0, 0, 1, 2) ->')],
    82: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Anarian Sky-snake", 23, 28, 0, 0, 1) ->',
          '// P1: -2 unless Hunt + venomx2 + immune-both + capped4 (win->247 timeout->151)\n'
          '~ b9_saved82 = lw_cs\n'
          '{ b9_has_disc(Huntmastery) == 0:\n'
          '    ~ lw_cs = lw_cs - 2\n'
          '}\n'
          '~ b9_venom_mult = 2\n'
          '~ b9_psi_immune = 1\n'
          '-> combat_capped("Anarian Sky-snake", 23, 28, 0, 0, 1, 4) ->'),
        ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect247\n\+ \[[^\n]*?-> sect151\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    ~ lw_cs = b9_saved82\n'
          '    -> game_over\n'
          '- combat_result == "timeout":\n'
          '    ~ lw_cs = b9_saved82\n'
          '    -> sect151\n'
          '}\n'
          '~ lw_cs = b9_saved82\n'
          '-> sect247\n')],
    85: [("str",
          '// TODO(temp-mods)\n-> combat("Anarian Rangers", 32, 38, 0, 0, 0) ->',
          '// P1: Animal+2 whole (win->176)\n'
          '~ temp delta85 = 0\n'
          '{ b9_has_disc(AnimalControl):\n'
          '    ~ delta85 = 2\n'
          '}\n'
          '-> combat_temp("Anarian Rangers", 32, 38, 0, 0, 0, delta85, 99) ->')],
    86: [("str",
          '-> combat("Drunken Mercenary", 15, 26, 1, 0, 0) ->',
          '// P1: ev-immediate verified (ev->328 win->170)\n'
          '-> combat("Drunken Mercenary", 15, 26, 1, 0, 0) ->')],
    97: [("str",
          '// TODO(temp-mods)\n-> combat("Zaaryx Ghoul", 19, 27, 0, 0, 0) ->',
          '// P1: -3 unless Hunt + double (win->338)\n'
          '~ temp delta97 = -3\n'
          '{ b9_has_disc(Huntmastery):\n'
          '    ~ delta97 = 0\n'
          '}\n'
          '~ double_eloss = 1\n'
          '-> combat_temp("Zaaryx Ghoul", 19, 27, 0, 0, 0, delta97, 99) ->')],
    98: [("str",
          '// TODO(evade-rounds)\n-> combat("Deldenian Mercenaries", 26, 34, 1, 1, 0) ->',
          '// P1: ev-after-1 verified (ev->223 win->174)\n'
          '-> combat("Deldenian Mercenaries", 26, 34, 1, 1, 0) ->')],
    104: [("str",
          '// TODO(temp-mods)\n-> combat("Ghoul", 18, 29, 0, 0, 0) ->',
          '// P1: -3 unless Hunt/Div + double + timed <=3->228 else->322 (win_branch save)\n'
          '~ b9_saved104 = lw_cs\n'
          '{ b9_has_disc(Huntmastery) == 0 and b9_has_disc(Divination) == 0:\n'
          '    ~ lw_cs = lw_cs - 3\n'
          '}\n'
          '~ double_eloss = 1\n'
          '-> combat_win_branch("Ghoul", 18, 29, 0, 99) ->'),
        ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect228\n\+ \[[^\n]*?-> sect322\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    ~ lw_cs = b9_saved104\n'
          '    -> game_over\n'
          '- combat_result == "timeout":\n'
          '    ~ lw_cs = b9_saved104\n'
          '    -> sect322\n'
          '}\n'
          '~ lw_cs = b9_saved104\n'
          '{ b9_win_rounds <= 3:\n'
          '    -> sect228\n'
          '- else:\n'
          '    -> sect322\n'
          '}\n')],
    116: [("str",
          '// TODO(immunity)\n-> combat("Crocaryx", 12, 38, 0, 0, 1) ->',
          '// P1: MB-only + surprise free2 (win->241)\n'
          '-> combat_surprise("Crocaryx", 12, 38, 0, 0, 1, 2) ->')],
    119: [("str",
          '-> combat("Drunken Mercenaries", 18, 30, 1, 0, 0) ->',
          '// P1: pre-3 + ev-immediate (ev->49 win->170)\n'
          '~ lw_end = lw_end - 3\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '-> combat("Drunken Mercenaries", 18, 30, 1, 0, 0) ->')],
    127: [("str",
          '// TODO(mech-gold)\n// TODO(evade-rounds)\n-> combat("Deldenian Mercenaries", 26, 34, 1, 1, 0) ->',
          '// TODO(mech-gold)\n'
          '// P1: ev-after-1 verified (ev->223 win->174)\n'
          '-> combat("Deldenian Mercenaries", 26, 34, 1, 1, 0) ->')],
    128: [("str",
          '// TODO(immunity)\n-> combat("Zakhan Kimah", 39, 46, 0, 0, 1) ->',
          '// P1: immune-both (win->350)\n'
          '~ b9_psi_immune = 1\n'
          '-> combat("Zakhan Kimah", 39, 46, 0, 0, 1) ->')],
    129: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Cave Leekhon", 27, 38, 0, 0, 1) ->',
          '// P1: -2 unless Animal + MB-only (win->169)\n'
          '~ temp delta129 = -2\n'
          '{ b9_has_disc(AnimalControl):\n'
          '    ~ delta129 = 0\n'
          '}\n'
          '-> combat_temp("Cave Leekhon", 27, 38, 0, 0, 1, delta129, 99) ->')],
    148: [("str",
          '// TODO(temp-mods)\n-> combat("6 Doomwolves and Giak Riders", 38, 56, 0, 0, 0) ->',
          '// P1: -2 R1-2 (win->66)\n'
          '~ temp delta148 = -2\n'
          '-> combat_temp("6 Doomwolves and Giak Riders", 38, 56, 0, 0, 0, delta148, 2) ->')],
    166: [("str",
          '// TODO(temp-mods)\n-> combat("Psi-ghoul", 20, 30, 0, 0, 0) ->',
          '// P1: Screen+2 + double (win->87)\n'
          '~ temp delta166 = 0\n'
          '{ b9_has_disc(PsiScreen):\n'
          '    ~ delta166 = 2\n'
          '}\n'
          '~ double_eloss = 1\n'
          '-> combat_temp("Psi-ghoul", 20, 30, 0, 0, 0, delta166, 99) ->')],
    182: [("str",
          '// TODO(temp-mods)\n-> combat("Senate Guards", 28, 32, 0, 0, 0) ->',
          '// P1: pre-3 + unarmed R1-4 + noshield R1-4 (win->90)\n'
          '~ lw_end = lw_end - 3\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '~ b9_unarmed_rounds = 4\n'
          '~ b9_no_shield_rounds = 4\n'
          '-> combat("Senate Guards", 28, 32, 0, 0, 0) ->')],
    188: [("str",
          '// TODO(mech-item)\n-> combat("Zakhan Kimah", 29, 38, 0, 0, 0) ->',
          '// TODO(mech-item)\n'
          '// P1: verified no-immune (win->350)\n'
          '-> combat("Zakhan Kimah", 29, 38, 0, 0, 0) ->')],
    191: [("str",
          '// TODO(temp-mods)\n-> combat("Psi-ghoul", 20, 30, 0, 0, 0) ->',
          '// P1: pre-6 + -4 whole + double (win->87)\n'
          '~ lw_end = lw_end - 6\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '~ temp delta191 = -4\n'
          '~ double_eloss = 1\n'
          '-> combat_temp("Psi-ghoul", 20, 30, 0, 0, 0, delta191, 99) ->')],
    214: [("str",
          '// TODO(mech-item)\n-> combat("Zadragon", 43, 58, 0, 0, 0) ->',
          '// TODO(mech-item)\n'
          '// P1: ring +8 whole (win->93)\n'
          '~ temp delta214 = 8\n'
          '-> combat_temp("Zadragon", 43, 58, 0, 0, 0, delta214, 99) ->')],
    217: [("str",
          '-> combat("Pickpocket", 17, 25, 1, 0, 0) ->',
          '// P1: ev-immediate verified (ev->334 win->155)\n'
          '-> combat("Pickpocket", 17, 25, 1, 0, 0) ->')],
    220: [("str",
          '// TODO(immunity)\n// TODO(mech-item)\n-> combat("Drakkarim Assault-troopers", 30, 42, 0, 0, 1) ->',
          '// TODO(mech-item)\n'
          '// P1: MB-only verified (win->30)\n'
          '-> combat("Drakkarim Assault-troopers", 30, 42, 0, 0, 1) ->')],
    238: [("str",
          '// TODO(temp-mods)\n// TODO(mech-item)\n-> combat("Sergeant and Guard", 20, 32, 0, 0, 0) ->',
          '// TODO(mech-item)\n'
          '// P1: Sogh+2 all 3 (win->177)\n'
          '~ temp delta238 = 2\n'
          '-> combat_temp("Sergeant and Guard", 20, 32, 0, 0, 0, delta238, 99) ->'),
        ("str",
          '-> combat("Tower Guards 3 and 4", 18, 32, 0, 0, 0) ->',
          '// P1: 2nd +2\n'
          '-> combat_temp("Tower Guards 3 and 4", 18, 32, 0, 0, 0, delta238, 99) ->'),
        ("str",
          '-> combat("Tower Guards 5 and 6", 17, 29, 0, 0, 0) ->',
          '// P1: 3rd +2\n'
          '-> combat_temp("Tower Guards 5 and 6", 17, 29, 0, 0, 0, delta238, 99) ->')],
    244: [("str",
          '// TODO(temp-mods)\n-> combat("Doomwolf", 18, 26, 0, 0, 0) ->',
          '// P1: Animal+2 + timed <=3->306 else->148 (win_branch save)\n'
          '~ b9_saved244 = lw_cs\n'
          '{ b9_has_disc(AnimalControl):\n'
          '    ~ lw_cs = lw_cs + 2\n'
          '}\n'
          '-> combat_win_branch("Doomwolf", 18, 26, 0, 99) ->'),
        ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect306\n\+ \[[^\n]*?-> sect148\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    ~ lw_cs = b9_saved244\n'
          '    -> game_over\n'
          '- combat_result == "timeout":\n'
          '    ~ lw_cs = b9_saved244\n'
          '    -> sect148\n'
          '}\n'
          '~ lw_cs = b9_saved244\n'
          '{ b9_win_rounds <= 3:\n'
          '    -> sect306\n'
          '- else:\n'
          '    -> sect148\n'
          '}\n')],
    249: [("str",
          '// TODO(immunity)\n-> combat("Gourgaz", 23, 34, 0, 0, 1) ->',
          '// P1: MB-only verified (win->303)\n'
          '-> combat("Gourgaz", 23, 34, 0, 0, 1) ->')],
    254: [("str",
          '-> combat("Ghoul Pack", 24, 35, 0, 0, 0) ->',
          '// P1: double verified (win->147)\n'
          '~ double_eloss = 1\n'
          '-> combat("Ghoul Pack", 24, 35, 0, 0, 0) ->')],
    260: [("str",
          '-> combat("Drunken Mercenary", 15, 26, 1, 0, 0) ->',
          '// P1: ev-immediate verified (ev->328 win->170)\n'
          '-> combat("Drunken Mercenary", 15, 26, 1, 0, 0) ->')],
    277: [("str",
          '// TODO(immunity)\n-> combat("Zadragon", 43, 58, 0, 0, 1) ->',
          '// P1: MB-only verified (win->93)\n'
          '-> combat("Zadragon", 43, 58, 0, 0, 1) ->')],
    285: [("str",
          '-> combat("Giak Scouts", 15, 20, 0, 0, 0) ->',
          '// P1: surprise free2 (win->21)\n'
          '-> combat_surprise("Giak Scouts", 15, 20, 0, 0, 0, 2) ->')],
    301: [("str",
          '-> combat("Psi-ghoul", 20, 30, 0, 0, 0) ->',
          '// P1: double verified (win->87)\n'
          '~ double_eloss = 1\n'
          '-> combat("Psi-ghoul", 20, 30, 0, 0, 0) ->')],
    308: [("str",
          '// TODO(evade-rounds)\n-> combat("Deldenian Mercenaries", 26, 34, 1, 1, 0) ->',
          '// P1: ev-after-1 verified (ev->223 win->174)\n'
          '-> combat("Deldenian Mercenaries", 26, 34, 1, 1, 0) ->')],
    309: [("str",
          '// TODO(temp-mods)\n-> combat("Tower Guards 1 and 2", 17, 29, 0, 0, 0) ->',
          '// P1: pre-8 + Sogh+2 from 2nd (win->177)\n'
          '~ lw_end = lw_end - 8\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '~ temp delta309 = 2\n'
          '-> combat("Tower Guards 1 and 2", 17, 29, 0, 0, 0) ->'),
        ("str",
          '-> combat("Tower Guards 3 and 4", 18, 32, 0, 0, 0) ->',
          '// P1: 2nd +2\n'
          '-> combat_temp("Tower Guards 3 and 4", 18, 32, 0, 0, 0, delta309, 99) ->'),
        ("str",
          '-> combat("Tower Guard and Sergeant", 20, 32, 0, 0, 0) ->',
          '// P1: 3rd +2\n'
          '-> combat_temp("Tower Guard and Sergeant", 20, 32, 0, 0, 0, delta309, 99) ->')],
    316: [("str",
          '-> combat("Gatehouse Guards", 20, 26, 0, 0, 0) ->',
          '// P1: unarmed whole (win->259)\n'
          '~ b9_force_unarmed = 1\n'
          '-> combat("Gatehouse Guards", 20, 26, 0, 0, 0) ->')],
    322: [("str",
          '-> combat("Ghoul Pack", 24, 35, 0, 0, 0) ->',
          '// P1: double verified (win->147)\n'
          '~ double_eloss = 1\n'
          '-> combat("Ghoul Pack", 24, 35, 0, 0, 0) ->')],
    327: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Roctopus", 18, 18, 0, 0, 1) ->',
          '// P1: -4 whole + immune-both (win->139)\n'
          '~ b9_psi_immune = 1\n'
          '~ temp delta327 = -4\n'
          '-> combat_temp("Roctopus", 18, 18, 0, 0, 1, delta327, 99) ->')],
    336: [("str",
          '// TODO(immunity)\n-> combat("Zadragon", 43, 58, 0, 0, 1) ->',
          '// P1: MB-only verified (win->93)\n'
          '-> combat("Zadragon", 43, 58, 0, 0, 1) ->')],
    8: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect36\n\+ \[[^\n]*?-> sect119\n\+ \[[^\n]*?-> sect260\n",
          '// P1: Hunt->36 else roll 0-3->119 else->260 (boring silent)\n'
          '{ b9_has_disc(Huntmastery):\n'
          '    -> sect36\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 3:\n'
          '    -> sect119\n'
          '- else:\n'
          '    -> sect260\n'
          '}\n')],
    38: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect317\n\+ \[[^\n]*?-> sect138\n",
          '// P1: Div/Hunt+3 max+3 <=4->317 else->138 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b9_has_disc(Divination) or b9_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 4:\n'
          '    -> sect317\n'
          '- else:\n'
          '    -> sect138\n'
          '}\n')],
    72: [("str",
          '// TODO(hand-rnt)\n~ temp roll = roll_rnt() + 2\n**You pick {roll}.**\n-> sect312',
          '// P1: cost 0=10+2 END loss (single->312)\n'
          '~ temp roll = roll_rnt()\n'
          '{ roll == 0:\n'
          '    ~ roll = 10\n'
          '}\n'
          '~ roll = roll + 2\n'
          '**You pick {roll}.**\n'
          '~ lw_end = lw_end - roll\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '**Lost {roll} END. (END: {lw_end})**\n'
          '-> sect312')],
    91: [("regex",
          r"// TODO\(mech-item\)\n// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect73\n\+ \[[^\n]*?-> sect246\n",
          '// TODO(mech-item)\n'
          '// P1: Nexus+4 <=4->73 else->246 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b9_has_disc(Nexus):\n'
          '    ~ roll = roll + 4\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 4:\n'
          '    -> sect73\n'
          '- else:\n'
          '    -> sect246\n'
          '}\n')],
    95: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect125\n\+ \[[^\n]*?-> sect309\n\+ \[[^\n]*?-> sect238\n",
          '// P1: Hunt+2 Solaris+3 <=3->125 4-8->309 else->238 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b9_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '{ b9_has_solaris() == 1:\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{\n'
          '- roll <= 3:\n'
          '    -> sect125\n'
          '- roll <= 8:\n'
          '    -> sect309\n'
          '- else:\n'
          '    -> sect238\n'
          '}\n')],
    99: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect70\n\+ \[[^\n]*?-> sect198\n",
          '// P1: WM-Bow+3 + arrow 0-safe <=6->70 else->198 (boring silent)\n'
          '~ temp fired99 = b9_use_arrow()\n'
          '{ fired99 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b9_arrows}.**\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '{ b9_has_disc(Weaponmastery) and b9_wm ? WMBow:\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 6:\n'
          '    -> sect70\n'
          '- else:\n'
          '    -> sect198\n'
          '}\n')],
    137: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect182\n\+ \[[^\n]*?-> sect236\n",
          '// P1: Hunt+1 Fire+2 <=3->182 else->236 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b9_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 1\n'
          '}\n'
          '{ b9_has_fire() == 1:\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 3:\n'
          '    -> sect182\n'
          '- else:\n'
          '    -> sect236\n'
          '}\n')],
    141: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect4\n\+ \[[^\n]*?-> sect289\n\+ \[[^\n]*?-> sect114\n",
          '// P1: Nexus+4 <=3->4 4-7->289 else->114 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b9_has_disc(Nexus):\n'
          '    ~ roll = roll + 4\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{\n'
          '- roll <= 3:\n'
          '    -> sect4\n'
          '- roll <= 7:\n'
          '    -> sect289\n'
          '- else:\n'
          '    -> sect114\n'
          '}\n')],
    201: [("str",
          '// TODO(mech-item)\n// TODO(hand-rnt)\n',
          '// TODO(mech-item)\n'
          '// P1: steal roll 0-4 first-Special else second-Special (loud, item P2)\n'
          '~ temp roll201 = roll_rnt()\n'
          '~ b9_stolen_roll = roll201\n'
          '**You pick {roll201}.**\n')],
    215: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect287\n\+ \[[^\n]*?-> sect117\n",
          '// P1: WM-Dagger+4 <=6->287 else->117 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b9_has_disc(Weaponmastery) and b9_wm ? WMDagger:\n'
          '    ~ roll = roll + 4\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 6:\n'
          '    -> sect287\n'
          '- else:\n'
          '    -> sect117\n'
          '}\n')],
    216: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect9\n\+ \[[^\n]*?-> sect310\n",
          '// P1: WM-Bow+3 Hunt+1 + arrow 0-safe <=7->9 else->310 (boring silent)\n'
          '~ temp fired216 = b9_use_arrow()\n'
          '{ fired216 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b9_arrows}.**\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '{ b9_has_disc(Weaponmastery) and b9_wm ? WMBow:\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '{ b9_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 1\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 7:\n'
          '    -> sect9\n'
          '- else:\n'
          '    -> sect310\n'
          '}\n')],
    229: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect330\n\+ \[[^\n]*?-> sect107\n",
          '// P1: Div+3 + arrow 0-safe <=5->330 else->107 (boring silent)\n'
          '~ temp fired229 = b9_use_arrow()\n'
          '{ fired229 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b9_arrows}.**\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '{ b9_has_disc(Divination):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 5:\n'
          '    -> sect330\n'
          '- else:\n'
          '    -> sect107\n'
          '}\n')],
    230: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect89\n\+ \[[^\n]*?-> sect297\n",
          '// P1: Hunt+3 <=6->89 else->297 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b9_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 6:\n'
          '    -> sect89\n'
          '- else:\n'
          '    -> sect297\n'
          '}\n')],
    231: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect195\n\+ \[[^\n]*?-> sect332\n\+ \[[^\n]*?-> sect81\n",
          '// P1: Hunt/Nexus+3 max+3 <=1->195 2-6->332 else->81 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b9_has_disc(Huntmastery) or b9_has_disc(Nexus):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{\n'
          '- roll <= 1:\n'
          '    -> sect195\n'
          '- roll <= 6:\n'
          '    -> sect332\n'
          '- else:\n'
          '    -> sect81\n'
          '}\n')],
    239: [("regex",
          r"// TODO\(mech-item\)\n// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect20\n\+ \[[^\n]*?-> sect350\n",
          '// TODO(mech-item)\n'
          '// P1: WM-Dagger+3 Fire+1 <=4->20 else->350 (loud interesting)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b9_has_disc(Weaponmastery) and b9_wm ? WMDagger:\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '{ b9_has_fire() == 1:\n'
          '    ~ roll = roll + 1\n'
          '}\n'
          '**You pick {roll}.**\n'
          '{roll <= 4:\n'
          '    -> sect20\n'
          '- else:\n'
          '    -> sect350\n'
          '}\n')],
    286: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect112\n\+ \[[^\n]*?-> sect270\n",
          '// P1: Solaris+4 <=5->112 else->270 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b9_has_solaris() == 1:\n'
          '    ~ roll = roll + 4\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 5:\n'
          '    -> sect112\n'
          '- else:\n'
          '    -> sect270\n'
          '}\n')],
    314: [("str",
          '// TODO(hand-rnt)\n',
          '// P1: bow-gated 183 + fight 244 + escape roll 0-3->293 else->257 (boring silent)\n'
          '~ temp roll314 = roll_rnt()\n'
          '// silent RNT (boring turn-to, no stakes text)\n'),
        ("regex",
          r"\+ (\[[^\n]*?-> sect183\n)",
          r"+ {b9_bow_held() == 1} \1"),
        ("regex",
          r"\+ (\[[^\n]*?-> sect293\n)",
          r"+ {roll314 <= 3} \1"),
        ("regex",
          r"\+ (\[[^\n]*?-> sect257\n)",
          r"+ {roll314 > 3} \1")],
    347: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect36\n\+ \[[^\n]*?-> sect260\n\+ \[[^\n]*?-> sect119\n",
          '// P1: Div/Hunt->36 else roll 0-6->260 else->119 (boring silent)\n'
          '{ b9_has_disc(Divination) or b9_has_disc(Huntmastery):\n'
          '    -> sect36\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 6:\n'
          '    -> sect260\n'
          '- else:\n'
          '    -> sect119\n'
          '}\n')],
    92: [("str",
          '~ temp roll = roll_rnt()\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect293',
          '// P1: verified plain <=4->293 else->257 (boring silent)\n'
          '~ temp roll = roll_rnt()\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect293')],
    300: [("str",
          '// TODO(mech-item)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
          '// TODO(mech-item)\n'
          '// P1: verified plain <=4->58 else->137 (boring silent)\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '~ temp roll = roll_rnt()')],
    22: [("str",
          '// TODO(evade-deferred)\n',
          '// P1: arrow 0-safe + evade104/fight71 verified\n'
          '~ temp fired22 = b9_use_arrow()\n'
          '{ fired22 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b9_arrows}.**\n'
          '}\n')],
    338: [("str",
          '// TODO(evade-deferred)\n',
          '// P1: bow-gated 22 + evade104/fight254\n'),
        ("regex",
          r"\+ (\[[^\n]*?-> sect22\n)",
          r"+ {b9_bow_held() == 1} \1")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 09 first")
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
