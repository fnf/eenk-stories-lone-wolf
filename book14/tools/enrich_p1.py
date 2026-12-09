#!/usr/bin/env python3
"""P1 combat/RNT enrichment for Book 14 draft (idempotent, stdlib only).

Combat + RNT mechanics per draft structure (verified vs sect raw for
thresholds/modifiers and vs GM frontmatter for discipline numbers:
Grand Weaponmastery +5 replacing retained Weaponmastery +3, Kai-surge
+8/-1 END>6 exclusive with Psi-surge/Mindblast, Deliverance +20 at
END<=8 once-per-book, retained Psi-surge +4/-2 and Mindblast +2).
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (regex for generated labels, Ink code context,
divert targets and TODO comments) exactly like the Book 13 pass.

Requires book14/rules.ink P1 extensions (combat/temp/win_branch/
threshold clones, b14_effective_cs, b14_has_gm/b14_has_retained,
b14_gwm_bow, b14_is_guardian) before inklecate. Emitted Ink uses bare
or guarded **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots already containing a `// P1:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK14 = HERE.parent
FULL = BOOK14 / "build" / "full"
CHUNKS = book_paths(BOOK14).chunks

MARKER = "// P1:"

PATCHES = {
    5: [
        ("str", '-> combat("Drakkarim Veterans", 30, 35, 0, 0, 0) ->',
         "// P1: verified plain (win->340)\n-> combat(\"Drakkarim Veterans\", 30, 35, 0, 0, 0) ->"),
    ],
    14: [
        ("str", '// TODO(immunity)\n-> combat("Korozon", 52, 45, 0, 0, 0) ->',
         "// P1: immune-all-psychic (win->78)\n~ b14_psi_immune = 1\n~ b14_kai_immune = 1\n-> combat(\"Korozon\", 52, 45, 0, 0, 0) ->"),
    ],
    19: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect60\n\\+ \\[[^\\n]*?-> sect202\n",
         "// P1: KaiScreen+2 <=2->60 else->202 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(KaiScreen) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 2:\n    -> sect60\n- else:\n    -> sect202\n}\n"),
    ],
    26: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect239\n\\+ \\[[^\\n]*?-> sect98\n",
         "// P1: KaiAlchemy-or-Assimilance+2 <=5->239 else->98 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(KaiAlchemy) == 1 or b14_has_gm(Assimilance) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect239\n- else:\n    -> sect98\n}\n"),
    ],
    35: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect32\n\\+ \\[[^\\n]*?-> sect51\n",
         "// P1: GrandHuntmastery+2 <=5->32 else->51 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect32\n- else:\n    -> sect51\n}\n"),
    ],
    36: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect27\n\\+ \\[[^\\n]*?-> sect262\n",
         "// P1: GrandHuntmastery+Guardian+3 <=4->27 else->262 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandHuntmastery) == 1 and b14_is_guardian() == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect27\n- else:\n    -> sect262\n}\n"),
    ],
    39: [
        ("str", '-> combat("Vodok", 44, 52, 0, 0, 0) ->',
         "// P1: verified plain (win->150)\n-> combat(\"Vodok\", 44, 52, 0, 0, 0) ->"),
    ],
    43: [
        ("str", "// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect100",
         "// P1: pick-1 clamp0 = END lost (single->100, loud pick+loss; R2)\n~ temp roll = roll_rnt() - 1\n{ roll < 0:\n    ~ roll = 0\n}\n**You pick {roll}.**\n{ roll > 0:\n    ~ lw_end = lw_end - roll\n    ~ check_death()\n    {lw_dead:\n        -> game_over\n    }\n    {\"\"}**Lost {roll} END. (END: {lw_end})**\n}\n-> sect100"),
    ],
    49: [
        ("str", "// TODO(hand-rnt)\n~ temp roll = roll_rnt() + 3\n**You pick {roll}.**\n-> sect172",
         "// P1: pick+3 = END lost (single->172, loud pick+loss; R2)\n~ temp roll = roll_rnt() + 3\n**You pick {roll}.**\n~ lw_end = lw_end - roll\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\"\"}**Lost {roll} END. (END: {lw_end})**\n-> sect172"),
    ],
    53: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect289\n\\+ \\[[^\\n]*?-> sect41\n\\+ \\[[^\\n]*?-> sect348\n",
         "// P1: GrandHuntmastery+2 <=3->289 <=9->41 else->348 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 3:\n    -> sect289\n- roll <= 9:\n    -> sect41\n- else:\n    -> sect348\n}\n"),
    ],
    58: [
        ("str", '-> combat("3 Vordak (in psychic shock)", 28, 38, 0, 0, 0) ->',
         "// P1: verified plain, shock stats as drafted (win->260)\n-> combat(\"3 Vordak (in psychic shock)\", 28, 38, 0, 0, 0) ->"),
    ],
    62: [
        ("str", '-> combat("2 Xaghash", 52, 60, 0, 0, 0) ->',
         "// P1: Somm power doubled +16 total: temp +8 extra whole if Somm (win->276)\n~ temp delta62 = 0\n{ has_sommerswerd() == 1:\n    ~ delta62 = 8\n}\n-> combat_temp(\"2 Xaghash\", 52, 60, 0, 0, 0, delta62, 99) ->"),
    ],
    67: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect32\n\\+ \\[[^\\n]*?-> sect51\n",
         "// P1: GrandHuntmastery+2 <=5->32 else->51 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect32\n- else:\n    -> sect51\n}\n"),
    ],
    68: [
        ("str", "// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect100",
         "// P1: pick-1 clamp0 = END lost (single->100, loud pick+loss; R2)\n~ temp roll = roll_rnt() - 1\n{ roll < 0:\n    ~ roll = 0\n}\n**You pick {roll}.**\n{ roll > 0:\n    ~ lw_end = lw_end - roll\n    ~ check_death()\n    {lw_dead:\n        -> game_over\n    }\n    {\"\"}**Lost {roll} END. (END: {lw_end})**\n}\n-> sect100"),
    ],
    72: [
        ("str", '-> combat("Ligan (with Ziranakag)", 44, 32, 0, 0, 0) ->',
         "// P1: verified plain (win->298)\n-> combat(\"Ligan (with Ziranakag)\", 44, 32, 0, 0, 0) ->"),
    ],
    73: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect251\n\\+ \\[[^\\n]*?-> sect231\n",
         "// P1: GWM-Bow+5 <=8->251 else->231 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_gwm_bow() == 1 and fired73 == 1:\n    ~ roll = roll + 5\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 8:\n    -> sect251\n- else:\n    -> sect231\n}\n"),
    ],
    74: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect178\n\\+ \\[[^\\n]*?-> sect28\n\\+ \\[[^\\n]*?-> sect344\n",
         "// P1: Guardian+1, pick0 counts 10, <=2->178 <=5->28 else->344 (boring silent)\n~ temp pick74 = roll_rnt()\n{ pick74 == 0:\n    ~ pick74 = 10\n}\n~ temp roll = pick74\n{ b14_is_guardian() == 1:\n    ~ roll = roll + 1\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 2:\n    -> sect178\n- roll <= 5:\n    -> sect28\n- else:\n    -> sect344\n}\n"),
    ],
    75: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect161\n\\+ \\[[^\\n]*?-> sect302\n",
         "// P1: GrandHuntmastery+1 GrandPathsmanship+2 Telegnosis+3 <=3->161 else->302 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 1\n}\n{ b14_has_gm(GrandPathsmanship) == 1:\n    ~ roll = roll + 2\n}\n{ b14_has_gm(Telegnosis) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 3:\n    -> sect161\n- else:\n    -> sect302\n}\n"),
    ],
    89: [
        ("str", '-> combat("Gnagusk", 41, 45, 0, 0, 0) ->',
         "// P1: verified plain (win->247)\n-> combat(\"Gnagusk\", 41, 45, 0, 0, 0) ->"),
    ],
    92: [
        ("str", '-> combat("Drakkarim Handlers", 35, 39, 0, 0, 0) ->',
         "// P1: verified plain (win->40)\n-> combat(\"Drakkarim Handlers\", 35, 39, 0, 0, 0) ->"),
    ],
    95: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect27\n\\+ \\[[^\\n]*?-> sect262\n",
         "// P1: GrandHuntmastery+Guardian+3 <=4->27 else->262 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandHuntmastery) == 1 and b14_is_guardian() == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect27\n- else:\n    -> sect262\n}\n"),
    ],
    97: [
        ("regex", "// TODO\\(mech-item\\)\n// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect216\n\\+ \\[[^\\n]*?-> sect259\n",
         "// TODO(mech-item)\n// P1: GrandHuntmastery+3 <=4->216 else->259 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect216\n- else:\n    -> sect259\n}\n"),
    ],
    99: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect334\n\\+ \\[[^\\n]*?-> sect135\n",
         "// P1: GrandPathsmanship+3 <=4->334 else->135 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandPathsmanship) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect334\n- else:\n    -> sect135\n}\n"),
    ],
    102: [
        ("str", '// TODO(mech-item)\n-> combat("Gnagusk", 41, 45, 0, 0, 0) ->',
         "// TODO(mech-item)\n// P1: verified plain combat, item deferred (win->247)\n-> combat(\"Gnagusk\", 41, 45, 0, 0, 0) ->"),
    ],
    115: [
        ("str", "// TODO(mech-meal)\n// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect100",
         "// TODO(mech-meal)\n// P1: pick-1 clamp0 = END lost (single->100, loud pick+loss; R2)\n~ temp roll = roll_rnt() - 1\n{ roll < 0:\n    ~ roll = 0\n}\n**You pick {roll}.**\n{ roll > 0:\n    ~ lw_end = lw_end - roll\n    ~ check_death()\n    {lw_dead:\n        -> game_over\n    }\n    {\"\"}**Lost {roll} END. (END: {lw_end})**\n}\n-> sect100"),
    ],
    118: [
        ("str", '-> combat("Vordak", 22, 28, 0, 0, 0) ->',
         "// P1: timed <=3->79 else->284 win_branch (win->79/284)\n-> combat_win_branch(\"Vordak\", 22, 28, 0, 99) ->"),
        ("regex", "\\{\\n- combat_result == \\\"dead\\\":\\n\\s*-> game_over\\n\\}\\n\\+ \\[[^\\n]*?-> sect79\n\\+ \\[[^\\n]*?-> sect284\n",
         "{\n- combat_result == \"dead\":\n    -> game_over\n}\n{ b14_win_rounds <= 3:\n    -> sect79\n- else:\n    -> sect284\n}\n"),
    ],
    122: [
        ("str", '-> combat("Gnagusk", 41, 45, 0, 0, 0) ->',
         "// P1: pre-3 + verified plain (win->325)\n~ lw_end = lw_end - 3\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\"\"}**Lost 3 END. (END: {lw_end})**\n-> combat(\"Gnagusk\", 41, 45, 0, 0, 0) ->"),
    ],
    126: [
        ("str", '// TODO(immunity)\n// TODO(evade-rounds)\n-> combat("Plaak", 39, 20, 1, 3, 0) ->',
         "// P1: immune-all-psychic + evade-after-3 verified (ev->138 win->285)\n~ b14_psi_immune = 1\n~ b14_kai_immune = 1\n-> combat(\"Plaak\", 39, 20, 1, 3, 0) ->"),
    ],
    128: [
        ("str", '-> combat("Zavaghar", 52, 60, 0, 0, 0) ->',
         "// P1: END<12 abort during combat ->105 (R1 flag; win exit ->248 kept)\n~ b14_abort_below12 = 1\n-> combat(\"Zavaghar\", 52, 60, 0, 0, 0) ->"),
        ("regex", "\\{\\n- combat_result == \\\"dead\\\":\\n\\s*-> game_over\\n\\}\\n\\+ \\[[^\\n]*?-> sect105\n\\+ \\[[^\\n]*?-> sect248\n",
         "{\n- combat_result == \"dead\":\n    -> game_over\n}\n{ lw_end < 12:\n    -> sect105\n- else:\n    -> sect248\n}\n"),
    ],
    129: [
        ("str", '-> combat("Vordak & Giak patrol", 37, 40, 0, 0, 0) ->',
         "// P1: verified plain (win->79)\n-> combat(\"Vordak & Giak patrol\", 37, 40, 0, 0, 0) ->"),
    ],
    132: [
        ("str", '-> combat("Drakkarim Veterans", 30, 35, 0, 0, 0) ->',
         "// P1: verified plain (win->340)\n-> combat(\"Drakkarim Veterans\", 30, 35, 0, 0, 0) ->"),
    ],
    135: [
        ("str", '-> combat("Akataz (wounded)", 20, 22, 0, 0, 0) ->',
         "// P1: psychic double + timed <=4->13 else->264 win_branch (win->13/264)\n~ b14_psychic_double = 1\n-> combat_win_branch(\"Akataz (wounded)\", 20, 22, 0, 99) ->"),
        ("regex", "\\{\\n- combat_result == \\\"dead\\\":\\n\\s*-> game_over\\n\\}\\n\\+ \\[[^\\n]*?-> sect13\n\\+ \\[[^\\n]*?-> sect264\n",
         "{\n- combat_result == \"dead\":\n    -> game_over\n}\n{ b14_win_rounds <= 4:\n    -> sect13\n- else:\n    -> sect264\n}\n"),
    ],
    136: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect16\n\\+ \\[[^\\n]*?-> sect249\n",
         "// P1: END>=20+2 END<10-2 GrandHuntmastery+1 <=3->16 else->249 (boring silent)\n~ temp roll = roll_rnt()\n{ lw_end >= 20:\n    ~ roll = roll + 2\n}\n{ lw_end < 10:\n    ~ roll = roll - 2\n}\n{ b14_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 1\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 3:\n    -> sect16\n- else:\n    -> sect249\n}\n"),
    ],
    144: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect32\n\\+ \\[[^\\n]*?-> sect51\n",
         "// P1: GrandHuntmastery+2 <=5->32 else->51 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect32\n- else:\n    -> sect51\n}\n"),
    ],
    147: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=0->275 <=3->283 else->36 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    151: [
        ("str", '-> combat("Drakkarim", 26, 35, 0, 0, 0) ->',
         "// P1: verified plain (win->340)\n-> combat(\"Drakkarim\", 26, 35, 0, 0, 0) ->"),
    ],
    162: [
        ("str", '-> combat("Drakkarim", 26, 35, 0, 0, 0) ->',
         "// P1: verified plain (win->340)\n-> combat(\"Drakkarim\", 26, 35, 0, 0, 0) ->"),
    ],
    164: [
        ("regex", "// TODO\\(mech-item\\)\n// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect253\n\\+ \\[[^\\n]*?-> sect198\n\\+ \\[[^\\n]*?-> sect63\n",
         "// TODO(mech-item)\n// P1: Rope+1 GrandHuntmastery+2 <=3->253 <=6->198 else->63 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_rope == 1:\n    ~ roll = roll + 1\n}\n{ b14_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 3:\n    -> sect253\n- roll <= 6:\n    -> sect198\n- else:\n    -> sect63\n}\n"),
    ],
    168: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect27\n\\+ \\[[^\\n]*?-> sect262\n",
         "// P1: GrandHuntmastery+Guardian+3 <=4->27 else->262 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandHuntmastery) == 1 and b14_is_guardian() == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect27\n- else:\n    -> sect262\n}\n"),
    ],
    169: [
        ("str", '-> combat("Nadziran (in dragon guise, with flame-sword)", 46, 40, 0, 0, 0) ->',
         "// P1: flat -2/round unless KaiScreen (win->76)\n~ b14_flat_lloss = 0\n{ b14_has_gm(KaiScreen) == 0:\n    ~ b14_flat_lloss = 2\n}\n-> combat(\"Nadziran (in dragon guise, with flame-sword)\", 46, 40, 0, 0, 0) ->"),
    ],
    170: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect210\n\\+ \\[[^\\n]*?-> sect256\n",
         "// P1: GrandHuntmastery+2 <=3->210 else->256 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 3:\n    -> sect210\n- else:\n    -> sect256\n}\n"),
    ],
    177: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect113\n\\+ \\[[^\\n]*?-> sect42\n",
         "// P1: parity even->113 odd->42 (boring silent)\n~ temp roll = roll_rnt()\n// silent RNT (boring turn-to, no stakes text)\n{ roll % 2 == 0:\n    -> sect113\n- else:\n    -> sect42\n}\n"),
    ],
    182: [
        ("str", '// TODO(temp-mods)\n-> combat("Drakkarim", 34, 36, 0, 0, 0) ->',
         "// P1: temp -3 whole (win->321)\n-> combat_temp(\"Drakkarim\", 34, 36, 0, 0, 0, -3, 99) ->"),
    ],
    189: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect317\n\\+ \\[[^\\n]*?-> sect58\n",
         "// P1: KaiScreen+3 <=6->317 else->58 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(KaiScreen) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 6:\n    -> sect317\n- else:\n    -> sect58\n}\n"),
    ],
    195: [
        ("str", '// TODO(mech-item)\n-> combat("Giant Doomwolf", 39, 49, 0, 0, 0) ->',
         "// TODO(mech-item)\n// P1: timed <=3->295 else->206 win_branch (win->295/206)\n-> combat_win_branch(\"Giant Doomwolf\", 39, 49, 0, 99) ->"),
        ("regex", "\\{\\n- combat_result == \\\"dead\\\":\\n\\s*-> game_over\\n\\}\\n\\+ \\[[^\\n]*?-> sect295\n\\+ \\[[^\\n]*?-> sect206\n",
         "{\n- combat_result == \"dead\":\n    -> game_over\n}\n{ b14_win_rounds <= 3:\n    -> sect295\n- else:\n    -> sect206\n}\n"),
    ],
    197: [
        ("str", '-> combat("Vodok", 44, 52, 0, 0, 0) ->',
         "// P1: verified plain (win->150)\n-> combat(\"Vodok\", 44, 52, 0, 0, 0) ->"),
    ],
    205: [
        ("str", '-> combat("Drakkarim", 26, 35, 0, 0, 0) ->',
         "// P1: verified plain (win->340)\n-> combat(\"Drakkarim\", 26, 35, 0, 0, 0) ->"),
    ],
    206: [
        ("str", '-> combat("Drakkarim Guards", 32, 40, 0, 0, 0) ->',
         "// P1: verified plain (win->67)\n-> combat(\"Drakkarim Guards\", 32, 40, 0, 0, 0) ->"),
    ],
    210: [
        ("str", '-> combat("4 Drakkarim", 37, 41, 0, 0, 0) ->',
         "// P1: verified plain (win->119)\n-> combat(\"4 Drakkarim\", 37, 41, 0, 0, 0) ->"),
    ],
    211: [
        ("str", '-> combat("Nadziran (in dragon guise, with flame-sword)", 46, 40, 0, 0, 0) ->',
         "// P1: flat -2/round unless KaiScreen (win->76)\n~ b14_flat_lloss = 0\n{ b14_has_gm(KaiScreen) == 0:\n    ~ b14_flat_lloss = 2\n}\n-> combat(\"Nadziran (in dragon guise, with flame-sword)\", 46, 40, 0, 0, 0) ->"),
    ],
    212: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect311\n\\+ \\[[^\\n]*?-> sect151\n",
         "// P1: END>=15+2 <=4->311 else->151 (boring silent)\n~ temp roll = roll_rnt()\n{ lw_end >= 15:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect311\n- else:\n    -> sect151\n}\n"),
    ],
    219: [
        ("str", '-> combat("3 Vordaks", 40, 42, 0, 0, 0) ->',
         "// P1: verified plain (win->260)\n-> combat(\"3 Vordaks\", 40, 42, 0, 0, 0) ->"),
    ],
    221: [
        ("str", '-> combat("Gnagusk", 41, 45, 0, 0, 0) ->',
         "// P1: verified plain (win->247)\n-> combat(\"Gnagusk\", 41, 45, 0, 0, 0) ->"),
    ],
    222: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect33\n\\+ \\[[^\\n]*?-> sect166\n",
         "// P1: GrandHuntmastery+3 <=5->33 else->166 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect33\n- else:\n    -> sect166\n}\n"),
    ],
    227: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect91\n\\+ \\[[^\\n]*?-> sect158\n",
         "// P1: GWM-Bow+5 <=6->91 else->158 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_gwm_bow() == 1 and fired227 == 1:\n    ~ roll = roll + 5\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 6:\n    -> sect91\n- else:\n    -> sect158\n}\n"),
    ],
    229: [
        ("str", '// TODO(immunity)\n// TODO(mech-item)\n-> combat("Ashradon", 42, 40, 0, 0, 1) ->',
         "// TODO(mech-item)\n// P1: MB+Psi immune, Kai-surge halved (win->101)\n~ b14_psi_immune = 1\n~ b14_kai_half = 1\n-> combat(\"Ashradon\", 42, 40, 0, 0, 1) ->"),
    ],
    232: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect183\n\\+ \\[[^\\n]*?-> sect112\n",
         "// P1: parity even->183 odd->112 (boring silent)\n~ temp roll = roll_rnt()\n// silent RNT (boring turn-to, no stakes text)\n{ roll % 2 == 0:\n    -> sect183\n- else:\n    -> sect112\n}\n"),
    ],
    238: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect187\n\\+ \\[[^\\n]*?-> sect342\n\\+ \\[[^\\n]*?-> sect9\n",
         "// P1: GrandHuntmastery+2 <=3->187 <=8->342 else->9 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 3:\n    -> sect187\n- roll <= 8:\n    -> sect342\n- else:\n    -> sect9\n}\n"),
    ],
    245: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=4->131 else->143 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    248: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=8->66 else->341 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    252: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect92\n\\+ \\[[^\\n]*?-> sect109\n",
         "// P1: GrandHuntmastery+2 <=4->92 else->109 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect92\n- else:\n    -> sect109\n}\n"),
    ],
    254: [
        ("str", "// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect100",
         "// P1: pick-1 clamp0 = END lost (single->100, loud pick+loss; R2)\n~ temp roll = roll_rnt() - 1\n{ roll < 0:\n    ~ roll = 0\n}\n**You pick {roll}.**\n{ roll > 0:\n    ~ lw_end = lw_end - roll\n    ~ check_death()\n    {lw_dead:\n        -> game_over\n    }\n    {\"\"}**Lost {roll} END. (END: {lw_end})**\n}\n-> sect100"),
    ],
    263: [
        ("str", '-> combat("2 Xaghash", 52, 60, 0, 0, 0) ->',
         "// P1: Somm power doubled +16 total: temp +8 extra whole if Somm (win->276)\n~ temp delta263 = 0\n{ has_sommerswerd() == 1:\n    ~ delta263 = 8\n}\n-> combat_temp(\"2 Xaghash\", 52, 60, 0, 0, 0, delta263, 99) ->"),
    ],
    268: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=4->347 else->175 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    269: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect71\n\\+ \\[[^\\n]*?-> sect236\n\\+ \\[[^\\n]*?-> sect316\n",
         "// P1: GrandPathsmanship+3 <=1->71 <=6->236 else->316 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandPathsmanship) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 1:\n    -> sect71\n- roll <= 6:\n    -> sect236\n- else:\n    -> sect316\n}\n"),
    ],
    274: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect299\n\\+ \\[[^\\n]*?-> sect122\n",
         "// P1: END>=20+1 END<=19-1 <=3->299 else->122 (boring silent)\n~ temp roll = roll_rnt()\n{ lw_end >= 20:\n    ~ roll = roll + 1\n}\n{ lw_end <= 19:\n    ~ roll = roll - 1\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 3:\n    -> sect299\n- else:\n    -> sect122\n}\n"),
    ],
    277: [
        ("regex", "// TODO\\(mech-item\\)\n// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect253\n\\+ \\[[^\\n]*?-> sect198\n\\+ \\[[^\\n]*?-> sect63\n",
         "// TODO(mech-item)\n// P1: Rope+1 GrandHuntmastery+2 <=3->253 <=6->198 else->63 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_rope == 1:\n    ~ roll = roll + 1\n}\n{ b14_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 3:\n    -> sect253\n- roll <= 6:\n    -> sect198\n- else:\n    -> sect63\n}\n"),
    ],
    279: [
        ("str", '-> combat("3 Kaag Kraan", 45, 60, 0, 0, 0) ->',
         "// P1: Guardian+KaiSurge psychic double (win->190)\n~ b14_guardian_double = 1\n-> combat(\"3 Kaag Kraan\", 45, 60, 0, 0, 0) ->"),
    ],
    280: [
        ("str", '-> combat("Drakkarim Veterans", 30, 35, 0, 0, 0) ->',
         "// P1: verified plain (win->340)\n-> combat(\"Drakkarim Veterans\", 30, 35, 0, 0, 0) ->"),
    ],
    281: [
        ("str", '-> combat("Ice Dragon (polymorphed Nadziran)", 48, 52, 0, 0, 0) ->',
         "// P1: verified plain (win->50)\n-> combat(\"Ice Dragon (polymorphed Nadziran)\", 48, 52, 0, 0, 0) ->"),
    ],
    283: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect27\n\\+ \\[[^\\n]*?-> sect262\n",
         "// P1: pre-3 + GrandHuntmastery+Guardian+3 <=4->27 else->262 (boring silent)\n~ lw_end = lw_end - 3\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\"\"}**Lost 3 END. (END: {lw_end})**\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandHuntmastery) == 1 and b14_is_guardian() == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect27\n- else:\n    -> sect262\n}\n"),
    ],
    284: [
        ("str", "// TODO(hand-rnt)\n",
         "// P1: pick+1 = END lost then player choice (loud pick+loss; R2)\n~ temp roll = roll_rnt() + 1\n{\"\"}**You pick {roll}.**\n~ lw_end = lw_end - roll\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\"\"}**Lost {roll} END. (END: {lw_end})**\n"),
    ],
    286: [
        ("str", '-> combat("Akataz", 24, 25, 0, 0, 0) ->',
         "// P1: psychic double + timed <=4->13 else->264 win_branch (win->13/264)\n~ b14_psychic_double = 1\n-> combat_win_branch(\"Akataz\", 24, 25, 0, 99) ->"),
        ("regex", "\\{\\n- combat_result == \\\"dead\\\":\\n\\s*-> game_over\\n\\}\\n\\+ \\[[^\\n]*?-> sect13\n\\+ \\[[^\\n]*?-> sect264\n",
         "{\n- combat_result == \"dead\":\n    -> game_over\n}\n{ b14_win_rounds <= 4:\n    -> sect13\n- else:\n    -> sect264\n}\n"),
    ],
    287: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect103\n\\+ \\[[^\\n]*?-> sect323\n",
         "// P1: GrandHuntmastery+3 <=6->103 else->323 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 6:\n    -> sect103\n- else:\n    -> sect323\n}\n"),
    ],
    288: [
        ("str", '// TODO(mech-item)\n-> combat("Drakkarim Death Knights", 42, 37, 0, 0, 0) ->',
         "// TODO(mech-item)\n// P1: pre-10 + verified plain (win->230)\n~ lw_end = lw_end - 10\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\"\"}**Lost 10 END. (END: {lw_end})**\n-> combat(\"Drakkarim Death Knights\", 42, 37, 0, 0, 0) ->"),
    ],
    291: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=4->257 else->111 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    292: [
        ("str", '-> combat("Drakkarim", 26, 35, 0, 0, 0) ->',
         "// P1: pre-4 + verified plain (win->340)\n~ lw_end = lw_end - 4\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\"\"}**Lost 4 END. (END: {lw_end})**\n-> combat(\"Drakkarim\", 26, 35, 0, 0, 0) ->"),
    ],
    295: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect32\n\\+ \\[[^\\n]*?-> sect51\n",
         "// P1: GrandHuntmastery+2 <=5->32 else->51 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect32\n- else:\n    -> sect51\n}\n"),
    ],
    299: [
        ("str", '-> combat("Gnagusk", 41, 45, 0, 0, 0) ->',
         "// P1: pre-3+5 + verified plain (win->325)\n~ lw_end = lw_end - 8\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\"\"}**Lost 8 END. (END: {lw_end})**\n-> combat(\"Gnagusk\", 41, 45, 0, 0, 0) ->"),
    ],
    303: [
        ("str", '-> combat("3 Kaag Kraan", 45, 60, 0, 0, 0) ->',
         "// P1: Guardian+KaiSurge psychic double (win->190)\n~ b14_guardian_double = 1\n-> combat(\"3 Kaag Kraan\", 45, 60, 0, 0, 0) ->"),
    ],
    312: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect289\n\\+ \\[[^\\n]*?-> sect41\n\\+ \\[[^\\n]*?-> sect348\n",
         "// P1: GrandHuntmastery+2 <=3->289 <=7->41 else->348 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 3:\n    -> sect289\n- roll <= 7:\n    -> sect41\n- else:\n    -> sect348\n}\n"),
    ],
    318: [
        ("str", '-> combat("3 Egorghs", 37, 42, 0, 0, 0) ->',
         "// P1: psychic double (win->261)\n~ b14_psychic_double = 1\n-> combat(\"3 Egorghs\", 37, 42, 0, 0, 0) ->"),
    ],
    329: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect32\n\\+ \\[[^\\n]*?-> sect51\n",
         "// P1: GrandHuntmastery+2 <=5->32 else->51 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect32\n- else:\n    -> sect51\n}\n"),
    ],
    330: [
        ("str", '-> combat("Drakkarim", 26, 35, 0, 0, 0) ->',
         "// P1: verified plain (win->340)\n-> combat(\"Drakkarim\", 26, 35, 0, 0, 0) ->"),
    ],
    332: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect32\n\\+ \\[[^\\n]*?-> sect51\n",
         "// P1: GrandHuntmastery+2 <=5->32 else->51 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect32\n- else:\n    -> sect51\n}\n"),
    ],
    334: [
        ("str", '-> combat("Akataz", 24, 25, 0, 0, 0) ->',
         "// P1: psychic double + timed <=4->13 else->264 win_branch (win->13/264)\n~ b14_psychic_double = 1\n-> combat_win_branch(\"Akataz\", 24, 25, 0, 99) ->"),
        ("regex", "\\{\\n- combat_result == \\\"dead\\\":\\n\\s*-> game_over\\n\\}\\n\\+ \\[[^\\n]*?-> sect13\n\\+ \\[[^\\n]*?-> sect264\n",
         "{\n- combat_result == \"dead\":\n    -> game_over\n}\n{ b14_win_rounds <= 4:\n    -> sect13\n- else:\n    -> sect264\n}\n"),
    ],
    335: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect102\n\\+ \\[[^\\n]*?-> sect221\n\\+ \\[[^\\n]*?-> sect34\n",
         "// P1: GWM-Bow+5 <=5->102 <=11->221 else->34 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_gwm_bow() == 1 and fired335 == 1:\n    ~ roll = roll + 5\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 5:\n    -> sect102\n- roll <= 11:\n    -> sect221\n- else:\n    -> sect34\n}\n"),
    ],
    338: [
        ("regex", "// TODO\\(mech-item\\)\n// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect97\n\\+ \\[[^\\n]*?-> sect259\n",
         "// TODO(mech-item)\n// P1: GrandHuntmastery+3 <=5->97 else->259 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect97\n- else:\n    -> sect259\n}\n"),
    ],
    345: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect17\n\\+ \\[[^\\n]*?-> sect305\n",
         "// P1: GWM-Bow+5 <=6->17 else->305 (boring silent)\n~ temp roll = roll_rnt()\n{ b14_gwm_bow() == 1 and fired345 == 1:\n    ~ roll = roll + 5\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 6:\n    -> sect17\n- else:\n    -> sect305\n}\n"),
    ],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 14 first")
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
