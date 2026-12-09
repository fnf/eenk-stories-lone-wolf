#!/usr/bin/env python3
"""P1 combat/RNT enrichment for Book 13 draft (idempotent, stdlib only).

Combat + RNT mechanics per draft structure (verified vs sect raw for
thresholds/modifiers and vs GM frontmatter for discipline numbers:
Grand Weaponmastery +5 replacing retained Weaponmastery +3, Kai-surge
+8/-1 END>6 exclusive with Psi-surge/Mindblast, Deliverance +20 at
END<=8 once-per-book, retained Psi-surge +4/-2 and Mindblast +2/+4).
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (regex for generated labels, Ink code context,
divert targets and TODO comments).

Requires book13/rules.ink P1 extensions (combat/temp/win_branch/
threshold clones, b13_effective_cs, b13_has_gm/b13_has_retained,
b13_gwm_bow) before inklecate. Emitted Ink uses bare or guarded
**bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots already containing a `// P1:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK13 = HERE.parent
FULL = BOOK13 / "build" / "full"
CHUNKS = book_paths(BOOK13).chunks

MARKER = "// P1:"

PATCHES = {
    3: [
        ("str", "-> combat(\"Fat Vazhag\", 18, 28, 0, 0, 0) ->",
         "// P1: pre-2 + verified plain (win->121)\n~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\"\"}**Lost 2 END. (END: {lw_end})**\n-> combat(\"Fat Vazhag\", 18, 28, 0, 0, 0) ->"),
    ],
    9: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect181\n\\+ \\[[^\\n]*?-> sect59\n",
         "// P1: Assimilance+3 <=5->181 else->59 (boring silent)\n~ temp roll = roll_rnt()\n{ b13_has_gm(Assimilance) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect181\n- else:\n    -> sect59\n}\n"),
    ],
    11: [
        ("str", "-> combat(\"Ruel War-dogs\", 36, 22, 0, 0, 0) ->",
         "// P1: verified plain (win->323)\n-> combat(\"Ruel War-dogs\", 36, 22, 0, 0, 0) ->"),
    ],
    14: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect192\n\\+ \\[[^\\n]*?-> sect346\n",
         "// P1: GrandHuntmastery+3 <=5->192 else->346 (boring silent)\n~ temp roll = roll_rnt()\n{ b13_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect192\n- else:\n    -> sect346\n}\n"),
    ],
    25: [
        ("str", "-> combat(\"Vazhag pack\", 34, 44, 0, 0, 0) ->",
         "// P1: verified plain (win->72)\n-> combat(\"Vazhag pack\", 34, 44, 0, 0, 0) ->"),
    ],
    27: [
        ("str", "-> combat(\"Drakkar\", 32, 30, 0, 0, 0) ->",
         "// P1: unarmed R1-3 (win->255; R2 loud)\n~ b13_unarmed_rounds = 3\n{\"\"}**No weapon use for the first 3 rounds.**\n-> combat(\"Drakkar\", 32, 30, 0, 0, 0) ->"),
    ],
    29: [
        ("regex", "// TODO\\(mech-item\\)\n// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect231\n\\+ \\[[^\\n]*?-> sect293\n\\+ \\[[^\\n]*?-> sect278\n",
         "// TODO(mech-item)\n// P1: GrandHuntmastery+4 <=2->231 <=6->293 else->278 (boring silent)\n~ temp roll = roll_rnt()\n{ b13_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 4\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 2:\n    -> sect231\n- roll <= 6:\n    -> sect293\n- else:\n    -> sect278\n}\n"),
    ],
    31: [
        ("str", "// TODO(immunity)\n-> combat(\"Pit Agarashi (wounded) & Vazhag\", 30, 40, 0, 0, 1) ->",
         "// P1: MB+Psi immune, Kai-surge allowed (win->297)\n~ b13_psi_immune = 1\n-> combat(\"Pit Agarashi (wounded) & Vazhag\", 30, 40, 0, 0, 1) ->"),
    ],
    36: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=4->229 else->302 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    38: [
        ("str", "-> combat(\"3 Ruel Giganite\", 50, 80, 1, 0, 0) ->",
         "// P1: threshold-evade foeEND<=36 (ev->13 win->286)\n-> combat_threshold(\"3 Ruel Giganite\", 50, 80, 1, 0, 0, 36) ->"),
    ],
    45: [
        ("str", "// TODO(immunity)\n-> combat(\"Pit Agarashi\", 34, 38, 0, 0, 1) ->",
         "// P1: MB+Psi immune, Kai-surge allowed (win->110)\n~ b13_psi_immune = 1\n-> combat(\"Pit Agarashi\", 34, 38, 0, 0, 1) ->"),
    ],
    47: [
        ("str", "// TODO(temp-mods)\n// TODO(immunity)\n-> combat(\"Plaghatar\", 35, 30, 0, 0, 0) ->",
         "// P1: non-edged -4 whole + immune-all-psychic (win->129)\n~ b13_psi_immune = 1\n~ b13_kai_immune = 1\n~ temp delta47 = 0\n{ weapons ? Mace or weapons ? Quarterstaff or weapons ? Warhammer:\n    ~ delta47 = -4\n}\n-> combat_temp(\"Plaghatar\", 35, 30, 0, 0, 0, delta47, 99) ->"),
    ],
    52: [
        ("str", "// TODO(hand-rnt)\n~ temp roll = roll_rnt() + 1\n**You pick {roll}.**\n-> sect246",
         "// P1: cost roll+1 END loss (single->246, loud; R2 raw pick shown)\n~ temp pick52 = roll_rnt()\n~ temp roll = pick52 + 1\n{\"\"}**You pick {pick52} (+1).**\n~ lw_end = lw_end - roll\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\"\"}**Lost {roll} END. (END: {lw_end})**\n-> sect246"),
    ],
    54: [
        ("str", "-> combat(\"Brother Croumah (with Power Rod)\", 40, 30, 0, 0, 0) ->",
         "// P1: verified plain (win->101)\n-> combat(\"Brother Croumah (with Power Rod)\", 40, 30, 0, 0, 0) ->"),
    ],
    55: [
        ("str", "-> combat(\"Fat Vazhag\", 18, 28, 0, 0, 0) ->",
         "// P1: verified plain (win->121)\n-> combat(\"Fat Vazhag\", 18, 28, 0, 0, 0) ->"),
    ],
    56: [
        ("str", "// TODO(immunity)\n-> combat(\"Stragnah\", 36, 39, 0, 0, 0) ->",
         "// P1: immune-all-psychic (win->327)\n~ b13_psi_immune = 1\n~ b13_kai_immune = 1\n-> combat(\"Stragnah\", 36, 39, 0, 0, 0) ->"),
    ],
    59: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect192\n\\+ \\[[^\\n]*?-> sect346\n",
         "// P1: GrandHuntmastery+3 <=5->192 else->346 (boring silent)\n~ temp roll = roll_rnt()\n{ b13_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect192\n- else:\n    -> sect346\n}\n"),
    ],
    68: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect223\n\\+ \\[[^\\n]*?-> sect331\n",
         "// P1: KaiScreen+2 <=4->223 else->331 (boring silent)\n~ temp roll = roll_rnt()\n{ b13_has_gm(KaiScreen) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect223\n- else:\n    -> sect331\n}\n"),
    ],
    74: [
        ("str", "-> combat(\"Vazhag\", 26, 30, 0, 0, 0) ->",
         "// P1: verified plain (win->142)\n-> combat(\"Vazhag\", 26, 30, 0, 0, 0) ->"),
    ],
    78: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect186\n\\+ \\[[^\\n]*?-> sect196\n",
         "// P1: Assimilance+3 <=5->186 else->196 (boring silent)\n~ temp roll = roll_rnt()\n{ b13_has_gm(Assimilance) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect186\n- else:\n    -> sect196\n}\n"),
    ],
    80: [
        ("str", "-> combat(\"2 Ruel Giganite\", 38, 60, 1, 0, 0) ->",
         "// P1: threshold-evade foeEND<=36 (ev->13 win->286)\n-> combat_threshold(\"2 Ruel Giganite\", 38, 60, 1, 0, 0, 36) ->"),
    ],
    81: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: Somm+4 Spear/Broadsword+2 Quarterstaff/Dagger-2 <=4->275 else->248 (boring silent); R3 specials count (Somm=Broadsword, MagicSpear=Spear)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()\n{ has_sommerswerd() == 1:\n    ~ roll = roll + 4\n}\n{ weapons ? Spear or weapons ? Broadsword or special ? MagicSpear or has_sommerswerd() == 1:\n    ~ roll = roll + 2\n}\n{ weapons ? Quarterstaff or weapons ? Dagger:\n    ~ roll = roll - 2\n}"),
    ],
    82: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect192\n\\+ \\[[^\\n]*?-> sect346\n",
         "// P1: GrandHuntmastery+3 <=5->192 else->346 (boring silent)\n~ temp roll = roll_rnt()\n{ b13_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect192\n- else:\n    -> sect346\n}\n"),
    ],
    86: [
        ("str", "// TODO(temp-mods)\n-> combat(\"Acolytes of Vashna (One with Medallion of Protection)\", 36, 50, 0, 0, 0) ->",
         "// P1: temp -4 whole (win->305)\n-> combat_temp(\"Acolytes of Vashna (One with Medallion of Protection)\", 36, 50, 0, 0, 0, -4, 99) ->"),
    ],
    90: [
        ("str", "-> combat(\"Vazhag pack\", 34, 44, 0, 0, 0) ->",
         "// P1: verified plain (win->149)\n-> combat(\"Vazhag pack\", 34, 44, 0, 0, 0) ->"),
    ],
    91: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect281\n\\+ \\[[^\\n]*?-> sect184\n",
         "// P1: END>=20+2 KaiSurge+3 <=7->281 else->184 (boring silent)\n~ temp roll = roll_rnt()\n{ lw_end >= 20:\n    ~ roll = roll + 2\n}\n{ b13_has_gm(KaiSurge) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 7:\n    -> sect281\n- else:\n    -> sect184\n}\n"),
    ],
    100: [
        ("str", "-> combat(\"Ruel War-dogs\", 36, 22, 0, 0, 0) ->",
         "// P1: timed <=5->254 else->37 win_branch (win->254/37)\n-> combat_win_branch(\"Ruel War-dogs\", 36, 22, 0, 99) ->"),
        ("regex", "\\{\\n- combat_result == \\\"dead\\\":\\n\\s*-> game_over\\n\\}\n\\+ \\[[^\\n]*?-> sect254\n\\+ \\[[^\\n]*?-> sect37\n",
         "{\n- combat_result == \"dead\":\n    -> game_over\n}\n{ b13_win_rounds <= 5:\n    -> sect254\n- else:\n    -> sect37\n}\n"),
    ],
    104: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect167\n\\+ \\[[^\\n]*?-> sect235\n",
         "// P1: GWM-Bow+3 (sect number) <=5->167 else->235 (boring silent)\n~ temp roll = roll_rnt()\n{ b13_gwm_bow() == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect167\n- else:\n    -> sect235\n}\n"),
    ],
    107: [
        ("str", "-> combat(\"Cener Druid\", 20, 26, 0, 0, 0) ->",
         "// P1: verified plain (win->4)\n-> combat(\"Cener Druid\", 20, 26, 0, 0, 0) ->"),
    ],
    114: [
        ("str", "-> combat(\"Defender\", 30, 30, 0, 0, 0) ->",
         "// P1: verified plain (win->5)\n-> combat(\"Defender\", 30, 30, 0, 0, 0) ->"),
    ],
    116: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: KaiScreen+3 GrandNexus+1 END>=20+1 END<=19-1 <=4->46 <=7->269 else->143 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()\n{ b13_has_gm(KaiScreen) == 1:\n    ~ roll = roll + 3\n}\n{ b13_has_gm(GrandNexus) == 1:\n    ~ roll = roll + 1\n}\n{ lw_end >= 20:\n    ~ roll = roll + 1\n}\n{ lw_end <= 19:\n    ~ roll = roll - 1\n}"),
    ],
    120: [
        ("str", "// TODO(immunity)\n-> combat(\"Degradon\", 49, 36, 0, 0, 1) ->",
         "// P1: MB+Psi immune, Kai-surge allowed (win->296)\n~ b13_psi_immune = 1\n-> combat(\"Degradon\", 49, 36, 0, 0, 1) ->"),
    ],
    124: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect213\n\\+ \\[[^\\n]*?-> sect164\n",
         "// P1: flat+3 <=4->213 else->164 (boring silent)\n~ temp roll = roll_rnt() + 3\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect213\n- else:\n    -> sect164\n}\n"),
    ],
    125: [
        ("str", "// TODO(evade-rounds)\n-> combat(\"Exterminus\", 50, 50, 1, 4, 0) ->",
         "// P1: evade-after-4 verified (ev->2 win->320)\n-> combat(\"Exterminus\", 50, 50, 1, 4, 0) ->"),
    ],
    130: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=4->183 else->312 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    131: [
        ("str", "// TODO(temp-mods)\n-> combat(\"Plague Agarashi (Undead/magically animated)\", 46, 36, 0, 0, 0) ->",
         "// P1: pre-6 + temp -3 whole + Somm double-eloss (win->18)\n~ lw_end = lw_end - 6\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\"\"}**Lost 6 END. (END: {lw_end})**\n~ double_eloss = 1\n-> combat_temp(\"Plague Agarashi (Undead/magically animated)\", 46, 36, 0, 0, 0, -3, 99) ->"),
    ],
    137: [
        ("str", "-> combat(\"Acolyte of Vashna (With Medallion of Protection)\", 25, 40, 0, 0, 0) ->",
         "// P1: verified plain (win->29)\n-> combat(\"Acolyte of Vashna (With Medallion of Protection)\", 25, 40, 0, 0, 0) ->"),
    ],
    144: [
        ("str", "-> combat(\"Cener Druid (prone)\", 20, 28, 0, 0, 0) ->",
         "// P1: verified plain (win->60)\n-> combat(\"Cener Druid (prone)\", 20, 28, 0, 0, 0) ->"),
    ],
    147: [
        ("str", "// TODO(mech-item)\n-> combat(\"Vazhag Lancer\", 32, 20, 0, 0, 0) ->",
         "// TODO(mech-item)\n// P1: verified plain combat, item deferred P2 (win->113)\n-> combat(\"Vazhag Lancer\", 32, 20, 0, 0, 0) ->"),
    ],
    149: [
        ("str", "-> combat(\"Cener Druid\", 28, 28, 0, 0, 0) ->",
         "// P1: verified plain (win->53)\n-> combat(\"Cener Druid\", 28, 28, 0, 0, 0) ->"),
    ],
    151: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect70\n\\+ \\[[^\\n]*?-> sect175\n",
         "// P1: KaiAlchemy+KaiSurge+3 <=4->70 else->175 (boring silent)\n~ temp roll = roll_rnt()\n{ b13_has_gm(KaiAlchemy) == 1 and b13_has_gm(KaiSurge) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect70\n- else:\n    -> sect175\n}\n"),
    ],
    156: [
        ("str", "// TODO(immunity)\n-> combat(\"High Priest\", 47, 30, 0, 0, 1) ->",
         "// P1: MB+Psi immune, Kai-surge allowed (win->340)\n~ b13_psi_immune = 1\n-> combat(\"High Priest\", 47, 30, 0, 0, 1) ->"),
    ],
    157: [
        ("str", "// TODO(immunity)\n-> combat(\"Pit Agarashi\", 34, 38, 0, 0, 1) ->",
         "// P1: MB+Psi immune, Kai-surge allowed (win->297)\n~ b13_psi_immune = 1\n-> combat(\"Pit Agarashi\", 34, 38, 0, 0, 1) ->"),
    ],
    161: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=3->191 else->105 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    167: [
        ("str", "-> combat(\"Vazhag pack\", 34, 44, 0, 0, 0) ->",
         "// P1: verified plain (win->303)\n-> combat(\"Vazhag pack\", 34, 44, 0, 0, 0) ->"),
    ],
    174: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect3\n\\+ \\[[^\\n]*?-> sect263\n",
         "// P1: END>20+2 <=3->3 else->263 (boring silent)\n~ temp roll = roll_rnt()\n{ lw_end > 20:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 3:\n    -> sect3\n- else:\n    -> sect263\n}\n"),
    ],
    176: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect232\n\\+ \\[[^\\n]*?-> sect317\n",
         "// P1: GWM-Bow+3 (sect number) <=5->232 else->317 (boring silent)\n~ temp roll = roll_rnt()\n{ b13_gwm_bow() == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect232\n- else:\n    -> sect317\n}\n"),
    ],
    182: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect134\n\\+ \\[[^\\n]*?-> sect350\n",
         "// P1: GrandHuntmastery+Assimilance+3 <=3->134 else->350 (boring silent)\n~ temp roll = roll_rnt()\n{ b13_has_gm(GrandHuntmastery) == 1 and b13_has_gm(Assimilance) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 3:\n    -> sect134\n- else:\n    -> sect350\n}\n"),
    ],
    185: [
        ("str", "-> combat(\"Cener Druid (prone)\", 20, 28, 0, 0, 0) ->",
         "// P1: pre-2 + verified plain (win->349)\n~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\"\"}**Lost 2 END. (END: {lw_end})**\n-> combat(\"Cener Druid (prone)\", 20, 28, 0, 0, 0) ->"),
    ],
    186: [
        ("str", "// TODO(immunity)\n-> combat(\"Degradon\", 49, 36, 0, 0, 1) ->",
         "// P1: MB+Psi immune, Kai-surge allowed (win->40)\n~ b13_psi_immune = 1\n-> combat(\"Degradon\", 49, 36, 0, 0, 1) ->"),
    ],
    202: [
        ("str", "// TODO(immunity)\n-> combat(\"Stragnah\", 36, 39, 0, 0, 0) ->",
         "// P1: immune-all-psychic (win->327)\n~ b13_psi_immune = 1\n~ b13_kai_immune = 1\n-> combat(\"Stragnah\", 36, 39, 0, 0, 0) ->"),
    ],
    212: [
        ("str", "// TODO(immunity)\n-> combat(\"High Priest\", 47, 30, 0, 0, 1) ->",
         "// P1: MB+Psi immune, Kai-surge allowed (win->340)\n~ b13_psi_immune = 1\n-> combat(\"High Priest\", 47, 30, 0, 0, 1) ->"),
    ],
    216: [
        ("str", "-> combat(\"Ruel War-dogs\", 36, 22, 0, 0, 0) ->",
         "// P1: verified plain (win->323)\n-> combat(\"Ruel War-dogs\", 36, 22, 0, 0, 0) ->"),
    ],
    220: [
        ("regex", "// TODO\\(mech-item\\)\n// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect42\n\\+ \\[[^\\n]*?-> sect267\n\\+ \\[[^\\n]*?-> sect71\n",
         "// TODO(mech-item)\n// P1: GrandHuntmastery+2 END>=28+1 <=2->42 <=6->267 else->71 (boring silent)\n~ temp roll = roll_rnt()\n{ b13_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n{ lw_end >= 28:\n    ~ roll = roll + 1\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 2:\n    -> sect42\n- roll <= 6:\n    -> sect267\n- else:\n    -> sect71\n}\n"),
    ],
    221: [
        ("str", "// TODO(temp-mods)\n// TODO(mech-item)\n-> combat(\"Plague Hound (wounded)\", 32, 36, 0, 0, 0) ->",
         "// TODO(mech-item)\n// P1: temp -3 whole unless KaiScreen + timed <=4->64 else->114 (win->64/114)\n~ temp delta221 = 0\n{ b13_has_gm(KaiScreen) == 0:\n    ~ delta221 = -3\n}\n-> combat_temp(\"Plague Hound (wounded)\", 32, 36, 0, 0, 0, delta221, 99) ->"),
        ("regex", "\\{\\n- combat_result == \\\"dead\\\":\\n\\s*-> game_over\\n\\}\n\\+ \\[[^\\n]*?-> sect64\n\\+ \\[[^\\n]*?-> sect114\n",
         "{\n- combat_result == \"dead\":\n    -> game_over\n}\n{ b13_win_rounds <= 4:\n    -> sect64\n- else:\n    -> sect114\n}\n"),
    ],
    225: [
        ("str", "-> combat(\"Vazhag\", 23, 23, 0, 0, 0) ->",
         "// P1: verified plain (win->142)\n-> combat(\"Vazhag\", 23, 23, 0, 0, 0) ->"),
    ],
    226: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect328\n\\+ \\[[^\\n]*?-> sect141\n",
         "// P1: END>=25+2 END<=15-2 <=3->328 else->141 (boring silent)\n~ temp roll = roll_rnt()\n{ lw_end >= 25:\n    ~ roll = roll + 2\n}\n{ lw_end <= 15:\n    ~ roll = roll - 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 3:\n    -> sect328\n- else:\n    -> sect141\n}\n"),
    ],
    237: [
        ("str", "-> combat(\"Cener Druid\", 28, 28, 0, 0, 0) ->",
         "// P1: verified plain (win->53)\n-> combat(\"Cener Druid\", 28, 28, 0, 0, 0) ->"),
    ],
    241: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect321\n\\+ \\[[^\\n]*?-> sect147\n",
         "// P1: GrandHuntmastery+2 END>=25+1 <=3->321 else->147 (boring silent)\n~ temp roll = roll_rnt()\n{ b13_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n{ lw_end >= 25:\n    ~ roll = roll + 1\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 3:\n    -> sect321\n- else:\n    -> sect147\n}\n"),
    ],
    243: [
        ("str", "// TODO(temp-mods)\n// TODO(immunity)\n-> combat(\"Pit Agarashi\", 34, 38, 0, 0, 1) ->",
         "// P1: pre-4 + temp -6 whole -3 if Broadsword/Spear/Quarterstaff + MB+Psi immune (win->24); R3 specials count (Somm=Broadsword, MagicSpear=Spear)\n~ lw_end = lw_end - 4\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\"\"}**Lost 4 END. (END: {lw_end})**\n~ b13_psi_immune = 1\n~ temp delta243 = -6\n{ weapons ? Broadsword or weapons ? Spear or weapons ? Quarterstaff or special ? MagicSpear or has_sommerswerd() == 1:\n    ~ delta243 = delta243 - 3\n}\n-> combat_temp(\"Pit Agarashi\", 34, 38, 0, 0, 1, delta243, 99) ->"),
    ],
    245: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect166\n\\+ \\[[^\\n]*?-> sect73\n",
         "// P1: KaiAlchemy/MagiMagic+3 (both+7) END>16+1 <=6->166 else->73 (boring silent)\n~ temp roll = roll_rnt()\n{ b13_has_gm(KaiAlchemy) == 1 or b13_has_gm(MagiMagic) == 1:\n    ~ roll = roll + 3\n}\n{ b13_has_gm(KaiAlchemy) == 1 and b13_has_gm(MagiMagic) == 1:\n    ~ roll = roll + 4\n}\n{ lw_end > 16:\n    ~ roll = roll + 1\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 6:\n    -> sect166\n- else:\n    -> sect73\n}\n"),
    ],
    248: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=1->294 <=5->191 else->105 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    251: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect69\n\\+ \\[[^\\n]*?-> sect197\n",
         "// P1: GrandHuntmastery+4 <=6->69 else->197 (boring silent)\n~ temp roll = roll_rnt()\n{ b13_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 4\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 6:\n    -> sect69\n- else:\n    -> sect197\n}\n"),
    ],
    258: [
        ("str", "-> combat(\"Vazhag pack\", 32, 40, 0, 0, 0) ->",
         "// P1: verified plain (win->288)\n-> combat(\"Vazhag pack\", 32, 40, 0, 0, 0) ->"),
    ],
    262: [
        ("str", "-> combat(\"Vazhag patrol\", 40, 40, 0, 0, 0) ->",
         "// P1: verified plain no-evade (win->83)\n-> combat(\"Vazhag patrol\", 40, 40, 0, 0, 0) ->"),
    ],
    263: [
        ("str", "-> combat(\"Fat Vazhag\", 18, 28, 0, 0, 0) ->",
         "// P1: verified plain (win->121)\n-> combat(\"Fat Vazhag\", 18, 28, 0, 0, 0) ->"),
    ],
    270: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect169\n\\+ \\[[^\\n]*?-> sect14\n",
         "// P1: Assimilance+2 <=4->169 else->14 (boring silent)\n~ temp roll = roll_rnt()\n{ b13_has_gm(Assimilance) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect169\n- else:\n    -> sect14\n}\n"),
    ],
    272: [
        ("str", "// TODO(temp-mods)\n-> combat(\"Cener Druid\", 23, 27, 0, 0, 0) ->",
         "// P1: pre-5 + temp -20 R1 only (win->4)\n~ lw_end = lw_end - 5\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\"\"}**Lost 5 END. (END: {lw_end})**\n-> combat_temp(\"Cener Druid\", 23, 27, 0, 0, 0, -20, 1) ->"),
    ],
    275: [
        ("str", "-> combat(\"Vazhag archer\", 22, 21, 0, 0, 0) ->",
         "// P1: verified plain (win->161)\n-> combat(\"Vazhag archer\", 22, 21, 0, 0, 0) ->"),
    ],
    283: [
        ("str", "-> combat(\"Vazhag lancer\", 32, 20, 0, 0, 0) ->",
         "// P1: verified plain (win->113)\n-> combat(\"Vazhag lancer\", 32, 20, 0, 0, 0) ->"),
    ],
    291: [
        ("str", "// TODO(temp-mods)\n// TODO(immunity)\n-> combat(\"Stragnah\", 36, 39, 0, 0, 0) ->",
         "// P1: temp -3 R1-2 + immune-all-psychic (win->327)\n~ b13_psi_immune = 1\n~ b13_kai_immune = 1\n-> combat_temp(\"Stragnah\", 36, 39, 0, 0, 0, -3, 2) ->"),
    ],
    295: [
        ("str", "// TODO(temp-mods)\n// TODO(immunity)\n// TODO(evade-rounds)\n-> combat(\"Dholdaarg\", 43, 56, 1, 6, 1) ->",
         "// P1: temp -5 whole -3 if Broadsword/Spear/Quarterstaff + MB-only immune + evade-after-6 (ev->63 win->219); R3 specials count (Somm=Broadsword, MagicSpear=Spear)\n~ temp delta295 = -5\n{ weapons ? Broadsword or weapons ? Spear or weapons ? Quarterstaff or special ? MagicSpear or has_sommerswerd() == 1:\n    ~ delta295 = delta295 - 3\n}\n-> combat_temp(\"Dholdaarg\", 43, 56, 1, 6, 1, delta295, 99) ->"),
    ],
    301: [
        ("str", "// TODO(temp-mods)\n-> combat(\"Pechdrazil\", 40, 26, 0, 0, 0) ->",
         "// P1: Kai-surge +10 instead of 8 if used (win->20; R3 print gated post-dose-tunnel in p3)\n~ b13_kai_bonus = 10\n-> combat(\"Pechdrazil\", 40, 26, 0, 0, 0) ->"),
    ],
    302: [
        ("str", "-> combat(\"Vazhag patrol\", 40, 40, 0, 0, 0) ->",
         "// P1: verified plain no-evade (win->83)\n-> combat(\"Vazhag patrol\", 40, 40, 0, 0, 0) ->"),
    ],
    303: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect99\n\\+ \\[[^\\n]*?-> sect250\n",
         "// P1: GWM-Bow+3 (sect number) <=4->99 else->250 (boring silent)\n~ temp roll = roll_rnt()\n{ b13_gwm_bow() == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect99\n- else:\n    -> sect250\n}\n"),
    ],
    305: [
        ("regex", "// TODO\\(mech-item\\)\n// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect231\n\\+ \\[[^\\n]*?-> sect293\n\\+ \\[[^\\n]*?-> sect278\n",
         "// TODO(mech-item)\n// P1: GrandHuntmastery+4 <=2->231 <=6->293 else->278 (boring silent)\n~ temp roll = roll_rnt()\n{ b13_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 4\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 2:\n    -> sect231\n- roll <= 6:\n    -> sect293\n- else:\n    -> sect278\n}\n"),
    ],
    307: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect328\n\\+ \\[[^\\n]*?-> sect141\n",
         "// P1: END>=25+2 END<=15-2 <=3->328 else->141 (boring silent)\n~ temp roll = roll_rnt()\n{ lw_end >= 25:\n    ~ roll = roll + 2\n}\n{ lw_end <= 15:\n    ~ roll = roll - 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 3:\n    -> sect328\n- else:\n    -> sect141\n}\n"),
    ],
    313: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect192\n\\+ \\[[^\\n]*?-> sect346\n",
         "// P1: GrandHuntmastery+3 <=5->192 else->346 (boring silent)\n~ temp roll = roll_rnt()\n{ b13_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect192\n- else:\n    -> sect346\n}\n"),
    ],
    315: [
        ("str", "-> combat(\"Vazhag pack\", 34, 44, 0, 0, 0) ->",
         "// P1: verified plain (win->172)\n-> combat(\"Vazhag pack\", 34, 44, 0, 0, 0) ->"),
    ],
    319: [
        ("regex", "// TODO\\(mech-item\\)\n// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect276\n\\+ \\[[^\\n]*?-> sect139\n",
         "// TODO(mech-item)\n// P1: Assimilance+GrandPathsmanship+3 <=5->276 else->139 (boring silent)\n~ temp roll = roll_rnt()\n{ b13_has_gm(Assimilance) == 1 and b13_has_gm(GrandPathsmanship) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect276\n- else:\n    -> sect139\n}\n"),
    ],
    325: [
        ("str", "// TODO(temp-mods)\n-> combat(\"Plague Hound\", 36, 34, 0, 0, 0) ->",
         "// P1: temp -3 whole unless KaiScreen + timed <=4->64 else->114 (win->64/114)\n~ temp delta325 = 0\n{ b13_has_gm(KaiScreen) == 0:\n    ~ delta325 = -3\n}\n-> combat_temp(\"Plague Hound\", 36, 34, 0, 0, 0, delta325, 99) ->"),
        ("regex", "\\{\\n- combat_result == \\\"dead\\\":\\n\\s*-> game_over\\n\\}\n\\+ \\[[^\\n]*?-> sect64\n\\+ \\[[^\\n]*?-> sect114\n",
         "{\n- combat_result == \"dead\":\n    -> game_over\n}\n{ b13_win_rounds <= 4:\n    -> sect64\n- else:\n    -> sect114\n}\n"),
    ],
    330: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=3->274 else->252 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    331: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect192\n\\+ \\[[^\\n]*?-> sect346\n",
         "// P1: GrandHuntmastery+3 <=5->192 else->346 (boring silent)\n~ temp roll = roll_rnt()\n{ b13_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect192\n- else:\n    -> sect346\n}\n"),
    ],
    336: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=4->133 else->243 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    339: [
        ("str", "// TODO(temp-mods)\n// TODO(immunity)\n-> combat(\"Plaghatar\", 24, 30, 0, 0, 0) ->",
         "// P1: non-edged -4 whole + immune-all-psychic (win->129)\n~ b13_psi_immune = 1\n~ b13_kai_immune = 1\n~ temp delta339 = 0\n{ weapons ? Mace or weapons ? Quarterstaff or weapons ? Warhammer:\n    ~ delta339 = -4\n}\n-> combat_temp(\"Plaghatar\", 24, 30, 0, 0, 0, delta339, 99) ->"),
    ],
    345: [
        ("str", "-> combat(\"Acolyte of Vashna (with Medallion of Protection)\", 25, 40, 0, 0, 0) ->",
         "// P1: verified plain (win->29)\n-> combat(\"Acolyte of Vashna (with Medallion of Protection)\", 25, 40, 0, 0, 0) ->"),
    ],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 13 first")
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
