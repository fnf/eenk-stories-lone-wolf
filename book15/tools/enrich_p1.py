#!/usr/bin/env python3
"""P1 combat/RNT enrichment for Book 15 draft (idempotent, stdlib only).

Combat + RNT mechanics per draft structure (verified vs sect raw for
thresholds/modifiers and vs GM frontmatter for discipline numbers:
Grand Weaponmastery +5 replacing retained Weaponmastery +3, Kai-surge
+8/-1 END>6 exclusive with Psi-surge/Mindblast, Deliverance +20 at
END<=8 once-per-book, retained Psi-surge +4/-2 and Mindblast +2;
rank ladder Defender=4/Guardian=5/SunKnight=6; Sun-Knight-gated
RNT mods sects59/289 use b15_is_sun_knight() since WIZ).
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (regex for generated labels, Ink code context,
divert targets and TODO comments) exactly like the Book 14 pass.

Requires book15/rules.ink P1 extensions (combat/temp/win_branch clones,
b15_effective_cs, b15_has_gm/b15_has_retained, b15_gwm_bow,
b15_is_guardian) before inklecate. Emitted Ink uses bare or guarded
**bold**; tools/fix_bold_cond.py guards it later.

Deferred at P1, since coded (decisions.log): sect193 Rope+1 (P2
item VAR), sect238 weapon-class cumulative mod (P2 precedence proxy,
no weapon-in-hand state), sect270 GWM-Bow +5 (P9), sects121/297
Sun-Knight Kai-alchemy combat buff election (WIZ offer_b15_strength
tunnel in rules.ink), sect323 amulet take/bonus (P2; bonus wired R2 at missile picks sects81/86/345), sect59 Guardian+1 branch (R2; latent, GM count fixed 4/6 in both wizards).

Idempotent: knots already containing a `// P1:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK15 = HERE.parent
FULL = BOOK15 / "build" / "full"
CHUNKS = book_paths(BOOK15).chunks

MARKER = "// P1:"

PATCHES = {
    6: [
        ("str", '// TODO(temp-mods)\n-> combat("Tunnel Stalker", 38, 40, 0, 0, 0) ->',
         '// P1: temp +3 whole (win->91)\n-> combat_temp("Tunnel Stalker", 38, 40, 0, 0, 0, 3, 99) ->'),
    ],
    7: [
        ("str", '-> combat("Ciquali", 32, 28, 0, 0, 0) ->',
         "// P1: verified plain (win->148)\n-> combat(\"Ciquali\", 32, 28, 0, 0, 0) ->"),
    ],
    31: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect246\n\\+ \\[[^\\n]*?-> sect87\n\\+ \\[[^\\n]*?-> sect165\n",
         "// P1: AnimalMastery+3 Guardian+1 <=3->246 <=7->87 else->165 (boring silent)\n~ temp roll = roll_rnt()\n{ b15_has_gm(AnimalMastery) == 1:\n    ~ roll = roll + 3\n}\n{ b15_is_guardian() == 1:\n    ~ roll = roll + 1\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 3:\n    -> sect246\n- roll <= 7:\n    -> sect87\n- else:\n    -> sect165\n}\n"),
    ],
    32: [
        ("str", '-> combat("Wild Akataz Pack", 38, 50, 0, 0, 0) ->',
         "// P1: psychic double (win->286)\n~ b15_psychic_double = 1\n-> combat(\"Wild Akataz Pack\", 38, 50, 0, 0, 0) ->"),
    ],
    35: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect153\n\\+ \\[[^\\n]*?-> sect28\n",
         "// P1: GrandHuntmastery+3 <=4->153 else->28 (boring silent)\n~ temp roll = roll_rnt()\n{ b15_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect153\n- else:\n    -> sect28\n}\n"),
    ],
    44: [
        ("str", '-> combat("3 Gorodons", 46, 60, 0, 0, 0) ->',
         "// P1: win<=6->264 else abort->155 win_branch max6 (win->264/155)\n-> combat_win_branch(\"3 Gorodons\", 46, 60, 0, 6) ->"),
        ("regex", "\\{\\n- combat_result == \\\"dead\\\":\\n\\s*-> game_over\\n\\}\n\\+ \\[[^\\n]*?-> sect264\n\\+ \\[[^\\n]*?-> sect155\n",
         "{\n- combat_result == \"dead\":\n    -> game_over\n}\n{ combat_result == \"win\" and b15_win_rounds <= 6:\n    -> sect264\n- else:\n    -> sect155\n}\n"),
    ],
    50: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect116\n\\+ \\[[^\\n]*?-> sect259\n",
         "// P1: Assimilance+3 <=4->116 else->259 (boring silent)\n~ temp roll = roll_rnt()\n{ b15_has_gm(Assimilance) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect116\n- else:\n    -> sect259\n}\n"),
    ],
    54: [
        ("str", '-> combat("Zagganozod Captain", 36, 38, 0, 0, 0) ->',
         "// P1: verified plain (win->341)\n-> combat(\"Zagganozod Captain\", 36, 38, 0, 0, 0) ->"),
    ],
    56: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=4->117 else->298 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    57: [
        ("str", '-> combat("Tukodak Guards", 38, 34, 0, 0, 0) ->',
         "// P1: verified plain (win->12)\n-> combat(\"Tukodak Guards\", 38, 34, 0, 0, 0) ->"),
    ],
    59: [
        ("str", "~ temp roll = roll_rnt()\n// silent RNT (boring turn-to, no stakes text)",
         "~ temp roll = roll_rnt()\n{ b15_is_sun_knight() == 1:\n    ~ roll = roll + 2\n}\n{ b15_is_guardian() == 1 and b15_is_sun_knight() == 0:\n    ~ roll = roll + 1\n}\n// P1: SunKnight+2/Guardian+1 non-cum (WIZ tiers; Guardian branch R2, latent at count==5) <=5->268 else->151 (boring silent)\n// silent RNT (boring turn-to, no stakes text)"),
    ],
    63: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect82\n\\+ \\[[^\\n]*?-> sect348\n",
         "// P1: END>=12+2 <=2->82 else->348 (boring silent)\n~ temp roll = roll_rnt()\n{ lw_end >= 12:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 2:\n    -> sect82\n- else:\n    -> sect348\n}\n"),
    ],
    66: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect128\n\\+ \\[[^\\n]*?-> sect75\n\\+ \\[[^\\n]*?-> sect179\n",
         "// P1: GrandHuntmastery+Guardian+2 <=3->128 <=6->75 else->179 (boring silent)\n~ temp roll = roll_rnt()\n{ b15_has_gm(GrandHuntmastery) == 1 and b15_is_guardian() == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 3:\n    -> sect128\n- roll <= 6:\n    -> sect75\n- else:\n    -> sect179\n}\n"),
    ],
    70: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect132\n\\+ \\[[^\\n]*?-> sect205\n\\+ \\[[^\\n]*?-> sect92\n",
         "// P1: GrandPathsmanship+2 <=2->132 <=6->205 else->92 (boring silent)\n~ temp roll = roll_rnt()\n{ b15_has_gm(GrandPathsmanship) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 2:\n    -> sect132\n- roll <= 6:\n    -> sect205\n- else:\n    -> sect92\n}\n"),
    ],
    71: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=6->21 else->267 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    75: [
        ("str", '-> combat("Warlord Magnaarn (with Nyras Sceptre)", 50, 36, 0, 0, 0) ->',
         "// P1: pre-2 + verified plain (win->350)\n~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\"\"}**Lost 2 END. (END: {lw_end})**\n-> combat(\"Warlord Magnaarn (with Nyras Sceptre)\", 50, 36, 0, 0, 0) ->"),
    ],
    76: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain, no bow mod stated <=4->174 else->258 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    81: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect226\n\\+ \\[[^\\n]*?-> sect199\n",
         "// P1: GrandPathsmanship+2 Jadin+1-missile <=4->226 else->199 (boring silent)\n~ temp roll = roll_rnt()\n~ roll = roll + b15_missile_rnt_bonus()\n{ b15_has_gm(GrandPathsmanship) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect226\n- else:\n    -> sect199\n}\n"),
    ],
    84: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=4->279 else->51 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    86: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect29\n\\+ \\[[^\\n]*?-> sect287\n",
         "// P1: END>=20+2 Jadin+1-missile <=4->29 else->287 (boring silent)\n~ temp roll = roll_rnt()\n~ roll = roll + b15_missile_rnt_bonus()\n{ lw_end >= 20:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect29\n- else:\n    -> sect287\n}\n"),
    ],
    93: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: Jadin+1-missile verified plain (enemy bolts aimed at you and Prarg; raw0 score1 rescues death-branch 291->13, raw3 score4 avoids ->171) <=0->291 <=3->13 else->171 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()\n~ roll = roll + b15_missile_rnt_bonus()"),
    ],
    102: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect218\n\\+ \\[[^\\n]*?-> sect119\n",
         "// P1: rank-above-Superior +1/level (count-2) <=5->218 else->119 (boring silent)\n~ temp roll = roll_rnt()\n~ temp gc102 = b15_gm_count()\n{ gc102 > 2:\n    ~ roll = roll + gc102 - 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect218\n- else:\n    -> sect119\n}\n"),
    ],
    105: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect21\n\\+ \\[[^\\n]*?-> sect267\n",
         "// P1: parity even->267 odd->21 (boring silent)\n~ temp roll = roll_rnt()\n// silent RNT (boring turn-to, no stakes text)\n{ roll % 2 == 0:\n    -> sect267\n- else:\n    -> sect21\n}\n"),
    ],
    111: [
        ("str", '-> combat("Ciquali", 30, 27, 0, 0, 0) ->',
         "// P1: verified plain (win->349)\n-> combat(\"Ciquali\", 30, 27, 0, 0, 0) ->"),
    ],
    113: [
        ("str", '-> combat("Death Knight", 33, 34, 0, 0, 0) ->',
         "// P1: verified plain (win->191)\n-> combat(\"Death Knight\", 33, 34, 0, 0, 0) ->"),
    ],
    115: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: Jadin+1-missile verified plain (musket shot aimed at you; normal-missile class per amulet etc.) <=2->288 <=6->145 else->342 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()\n~ roll = roll + b15_missile_rnt_bonus()"),
    ],
    116: [
        ("str", '-> combat("Drakkarim Escorts", 30, 32, 0, 0, 0) ->',
         "// P1: verified plain (win->245)\n-> combat(\"Drakkarim Escorts\", 30, 32, 0, 0, 0) ->"),
    ],
    121: [
        ("str", '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Mawtaw", 43, 50, 0, 0, 1) ->',
         "// P1: MB+Psi immune, Kai-surge +1, SunKnight Kai-alchemy Strength election (+5 CS/+5 END duration, -5 END min1 after combat; win->24)\n~ b15_psi_immune = 1\n~ b15_kai_bonus = 1\n-> offer_b15_strength ->\n-> combat(\"Mawtaw\", 43, 50, 0, 0, 1) ->\n{ b15_str_active == 1 and lw_dead == 0:\n    ~ temp str_before121 = lw_end\n    ~ lw_end_max = lw_end_max - 5\n    ~ lw_end = lw_end - 5\n    { lw_end < 1:\n        ~ lw_end = 1\n    }\n    { lw_end > lw_end_max:\n        ~ lw_end = lw_end_max\n    }\n    {\"\"}**Strength ends (-{str_before121 - lw_end} END). (END: {lw_end}/{lw_end_max})**\n}\n~ b15_str_active = 0\n"),
    ],
    122: [
        ("str", '-> combat("Tunnel Stalker", 43, 48, 0, 0, 0) ->',
         "// P1: verified plain (win->330)\n-> combat(\"Tunnel Stalker\", 43, 48, 0, 0, 0) ->"),
    ],
    131: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=4->216 else->46 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    142: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=2->206 <=6->337 else->164 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    147: [
        ("str", "// TODO(hand-rnt)\n+ [Use it.] **Use it.** -> sect241\n",
         "// P1: pick = END lost (0=10), then bow choice (loud pick+loss; bow gate P9)\n~ temp pick147 = roll_rnt()\n{ pick147 == 0:\n    ~ pick147 = 10\n}\n{\"\"}**You pick {pick147}.**\n~ lw_end = lw_end - pick147\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\"\"}**Lost {pick147} END. (END: {lw_end})**\n+ [Use it.] **Use it.** -> sect241\n"),
    ],
    154: [
        ("str", '-> combat("Lencian Crusader", 34, 36, 0, 0, 0) ->',
         "// P1: verified plain (win->272)\n-> combat(\"Lencian Crusader\", 34, 36, 0, 0, 0) ->"),
    ],
    160: [
        ("regex", "// TODO\\(mech-item\\)\n// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect153\n\\+ \\[[^\\n]*?-> sect28\n",
         "// TODO(mech-item)\n// P1: GrandHuntmastery+3 <=5->153 else->28 (boring silent)\n~ temp roll = roll_rnt()\n{ b15_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect153\n- else:\n    -> sect28\n}\n"),
    ],
    163: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect242\n\\+ \\[[^\\n]*?-> sect99\n",
         "// P1: KaiSurge+4 <=6->242 else->99 (boring silent)\n~ temp roll = roll_rnt()\n{ b15_has_gm(KaiSurge) == 1:\n    ~ roll = roll + 4\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 6:\n    -> sect242\n- else:\n    -> sect99\n}\n"),
    ],
    178: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect237\n\\+ \\[[^\\n]*?-> sect58\n",
         "// P1: GrandHuntmastery+1 <=4->237 else->58 (boring silent)\n~ temp roll = roll_rnt()\n{ b15_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 1\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect237\n- else:\n    -> sect58\n}\n"),
    ],
    179: [
        ("str", '-> combat("Warlord Magnaarn (with Nyras Sceptre)", 50, 36, 0, 0, 0) ->',
         "// P1: verified plain (win->350)\n-> combat(\"Warlord Magnaarn (with Nyras Sceptre)\", 50, 36, 0, 0, 0) ->"),
    ],
    188: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=4->73 else->293 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    193: [
        ("regex", "// TODO\\(mech-item\\)\n// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect210\n\\+ \\[[^\\n]*?-> sect114\n",
         "// TODO(mech-item)\n// P1: GrandHuntmastery+2 Guardian+1 Rope+1 deferred P2 <=6->210 else->114 (boring silent)\n~ temp roll = roll_rnt()\n{ b15_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n{ b15_is_guardian() == 1:\n    ~ roll = roll + 1\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 6:\n    -> sect210\n- else:\n    -> sect114\n}\n"),
    ],
    198: [
        ("str", '-> combat("Drakkarim Sergeant", 32, 29, 0, 0, 0) ->',
         "// P1: ignore END loss round 1 (win->53)\n~ b15_ignore_first_lloss = 1\n-> combat(\"Drakkarim Sergeant\", 32, 29, 0, 0, 0) ->"),
    ],
    206: [
        ("str", '-> combat("Drakkarim Trench-troopers", 29, 30, 0, 0, 0) ->',
         "// P1: pre-4 + verified plain (win->4)\n~ lw_end = lw_end - 4\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\"\"}**Lost 4 END. (END: {lw_end})**\n-> combat(\"Drakkarim Trench-troopers\", 29, 30, 0, 0, 0) ->"),
    ],
    207: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect147\n\\+ \\[[^\\n]*?-> sect255\n",
         "// P1: END>=20+1 <=7->147 else->255 (boring silent)\n~ temp roll = roll_rnt()\n{ lw_end >= 20:\n    ~ roll = roll + 1\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 7:\n    -> sect147\n- else:\n    -> sect255\n}\n"),
    ],
    208: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect81\n\\+ \\[[^\\n]*?-> sect275\n",
         "// P1: GrandPathsmanship+3 <=4->81 else->275 (boring silent)\n~ temp roll = roll_rnt()\n{ b15_has_gm(GrandPathsmanship) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect81\n- else:\n    -> sect275\n}\n"),
    ],
    218: [
        ("str", '-> combat("Tunnel Stalker", 43, 48, 0, 0, 0) ->',
         "// P1: verified plain (win->162)\n-> combat(\"Tunnel Stalker\", 43, 48, 0, 0, 0) ->"),
    ],
    224: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect210\n\\+ \\[[^\\n]*?-> sect98\n",
         "// P1: GrandHuntmastery+2 Guardian+1 <=4->210 else->98 (boring silent)\n~ temp roll = roll_rnt()\n{ b15_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n{ b15_is_guardian() == 1:\n    ~ roll = roll + 1\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect210\n- else:\n    -> sect98\n}\n"),
    ],
    228: [
        ("str", '-> combat("Ciquali Chieftain", 34, 32, 0, 0, 0) ->',
         "// P1: verified plain (win->185)\n-> combat(\"Ciquali Chieftain\", 34, 32, 0, 0, 0) ->"),
    ],
    232: [
        ("str", '-> combat("Drakkarim Sergeant", 30, 29, 0, 0, 0) ->',
         "// P1: ignore END loss round 1 (win->53)\n~ b15_ignore_first_lloss = 1\n-> combat(\"Drakkarim Sergeant\", 30, 29, 0, 0, 0) ->"),
    ],
    238: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect139\n\\+ \\[[^\\n]*?-> sect3\n",
         "// P1: weapon-class mod deferred (no weapon-in-hand state at P1; P2/P9) <=4->139 else->3 (boring silent)\n~ temp roll = roll_rnt()\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect139\n- else:\n    -> sect3\n}\n"),
    ],
    244: [
        ("str", '// TODO(temp-mods)\n-> combat("Drakkarim Lancer", 30, 35, 0, 0, 0) ->',
         "// P1: temp -10 first 2 rounds (win->195)\n-> combat_temp(\"Drakkarim Lancer\", 30, 35, 0, 0, 0, -10, 2) ->"),
    ],
    248: [
        ("str", '-> combat("2 Zagganozod Lancers", 37, 45, 0, 0, 0) ->',
         "// P1: verified plain (win->95)\n-> combat(\"2 Zagganozod Lancers\", 37, 45, 0, 0, 0) ->"),
    ],
    249: [
        ("str", '// TODO(temp-mods)\n-> combat("Nad-jaguz", 46, 46, 0, 0, 0) ->',
         "// P1: AnimalMastery temp +2 whole (win->219)\n~ temp delta249 = 0\n{ b15_has_gm(AnimalMastery) == 1:\n    ~ delta249 = 2\n}\n-> combat_temp(\"Nad-jaguz\", 46, 46, 0, 0, 0, delta249, 99) ->"),
    ],
    250: [
        ("str", '-> combat("Wild Akataz Pack", 40, 55, 0, 0, 0) ->',
         "// P1: pre-2 + psychic double (win->176)\n~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\"\"}**Lost 2 END. (END: {lw_end})**\n~ b15_psychic_double = 1\n-> combat(\"Wild Akataz Pack\", 40, 55, 0, 0, 0) ->"),
    ],
    253: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect244\n\\+ \\[[^\\n]*?-> sect49\n\\+ \\[[^\\n]*?-> sect172\n",
         "// P1: GrandHuntmastery+3 <=3->244 <=8->49 else->172 (boring silent)\n~ temp roll = roll_rnt()\n{ b15_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 3:\n    -> sect244\n- roll <= 8:\n    -> sect49\n- else:\n    -> sect172\n}\n"),
    ],
    254: [
        ("str", '-> combat("Death Knights", 38, 40, 0, 0, 0) ->',
         "// P1: timed win<=3->35 else->160 win_branch (win->35/160)\n-> combat_win_branch(\"Death Knights\", 38, 40, 0, 99) ->"),
        ("regex", "\\{\\n- combat_result == \\\"dead\\\":\\n\\s*-> game_over\\n\\}\n\\+ \\[[^\\n]*?-> sect35\n\\+ \\[[^\\n]*?-> sect160\n",
         "{\n- combat_result == \"dead\":\n    -> game_over\n}\n{ b15_win_rounds <= 3:\n    -> sect35\n- else:\n    -> sect160\n}\n"),
    ],
    268: [
        ("str", '-> combat("Tukodak Guards", 38, 34, 0, 0, 0) ->',
         "// P1: verified plain (win->311)\n-> combat(\"Tukodak Guards\", 38, 34, 0, 0, 0) ->"),
    ],
    270: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect183\n\\+ \\[[^\\n]*?-> sect201\n",
         "// P1: GWM-Bow+5 deferred P9 <=5->183 else->201 (boring silent)\n~ temp roll = roll_rnt()\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect183\n- else:\n    -> sect201\n}\n"),
    ],
    272: [
        ("str", '-> combat("3 Tukodak Guardians (in battle-frenzy)", 44, 44, 0, 0, 0) ->',
         "// P1: verified plain (win->125)\n-> combat(\"3 Tukodak Guardians (in battle-frenzy)\", 44, 44, 0, 0, 0) ->"),
    ],
    281: [
        ("str", '// TODO(immunity)\n-> combat("Antah Wasps", 40, 30, 0, 0, 0) ->',
         "// P1: immune-all-psychic (win->120)\n~ b15_psi_immune = 1\n~ b15_kai_immune = 1\n-> combat(\"Antah Wasps\", 40, 30, 0, 0, 0) ->"),
    ],
    283: [
        ("str", '-> combat("Tarhdemon (polymorphed Nadziran)", 42, 42, 0, 0, 0) ->',
         "// P1: verified plain (win->66)\n-> combat(\"Tarhdemon (polymorphed Nadziran)\", 42, 42, 0, 0, 0) ->"),
    ],
    285: [
        ("str", '-> combat("Tunnel Stalker", 43, 48, 0, 0, 0) ->',
         "// P1: verified plain (win->91)\n-> combat(\"Tunnel Stalker\", 43, 48, 0, 0, 0) ->"),
    ],
    289: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect209\n\\+ \\[[^\\n]*?-> sect133\n\\+ \\[[^\\n]*?-> sect62\n",
         "// P1: GrandWeaponmastery+SunKnight+3 (WIZ: true Sun Knight tier) <=3->209 <=8->133 else->62 (boring silent)\n~ temp roll = roll_rnt()\n{ b15_has_gm(GrandWeaponmastery) == 1 and b15_is_sun_knight() == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 3:\n    -> sect209\n- roll <= 8:\n    -> sect133\n- else:\n    -> sect62\n}\n"),
    ],
    297: [
        ("str", '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Mawtaw", 38, 50, 0, 0, 1) ->',
         "// P1: MB+Psi immune, Kai-surge +1, SunKnight Kai-alchemy Strength election (+5 CS/+5 END duration, -5 END min1 after combat; win->24)\n~ b15_psi_immune = 1\n~ b15_kai_bonus = 1\n-> offer_b15_strength ->\n-> combat(\"Mawtaw\", 38, 50, 0, 0, 1) ->\n{ b15_str_active == 1 and lw_dead == 0:\n    ~ temp str_before297 = lw_end\n    ~ lw_end_max = lw_end_max - 5\n    ~ lw_end = lw_end - 5\n    { lw_end < 1:\n        ~ lw_end = 1\n    }\n    { lw_end > lw_end_max:\n        ~ lw_end = lw_end_max\n    }\n    {\"\"}**Strength ends (-{str_before297 - lw_end} END). (END: {lw_end}/{lw_end_max})**\n}\n~ b15_str_active = 0\n"),
    ],
    305: [
        ("str", '// TODO(temp-mods)\n-> combat("Armoury Guards", 32, 40, 0, 0, 0) ->',
         "// P1: unless GrandPathsmanship temp -3 round1 (win->166)\n~ temp delta305 = -3\n{ b15_has_gm(GrandPathsmanship) == 1:\n    ~ delta305 = 0\n}\n-> combat_temp(\"Armoury Guards\", 32, 40, 0, 0, 0, delta305, 1) ->"),
    ],
    317: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect249\n\\+ \\[[^\\n]*?-> sect67\n\\+ \\[[^\\n]*?-> sect74\n",
         "// P1: GrandHuntmastery+Guardian+1 Assimilance+2 <=3->249 <=6->67 else->74 (boring silent)\n~ temp roll = roll_rnt()\n{ b15_has_gm(GrandHuntmastery) == 1 and b15_is_guardian() == 1:\n    ~ roll = roll + 1\n}\n{ b15_has_gm(Assimilance) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 3:\n    -> sect249\n- roll <= 6:\n    -> sect67\n- else:\n    -> sect74\n}\n"),
    ],
    318: [
        ("str", '-> combat("Tunnel Stalker", 43, 48, 0, 0, 0) ->',
         "// P1: verified plain (win->162)\n-> combat(\"Tunnel Stalker\", 43, 48, 0, 0, 0) ->"),
    ],
    323: [
        ("str", '// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n',
         "// P1: no pick in sect (item-effect mention only; take + missile-avoidance bonus deferred P2)\n"),
    ],
    326: [
        ("str", '-> combat("Gartoth", 43, 50, 0, 0, 0) ->',
         "// P1: verified plain (win->243)\n-> combat(\"Gartoth\", 43, 50, 0, 0, 0) ->"),
    ],
    335: [
        ("str", '// TODO(temp-mods)\n-> combat("Tunnel Stalker", 44, 49, 0, 0, 0) ->',
         "// P1: temp -3 round1 (win->330)\n-> combat_temp(\"Tunnel Stalker\", 44, 49, 0, 0, 0, -3, 1) ->"),
    ],
    336: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect153\n\\+ \\[[^\\n]*?-> sect28\n",
         "// P1: GrandHuntmastery+3 <=4->153 else->28 (boring silent)\n~ temp roll = roll_rnt()\n{ b15_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect153\n- else:\n    -> sect28\n}\n"),
    ],
    345: [
        ("regex", "// TODO\\(hand-rnt\\)\n\\+ \\[[^\\n]*?-> sect269\n\\+ \\[[^\\n]*?-> sect77\n",
         "// P1: GrandHuntmastery+2 Jadin+1-missile <=4->269 else->77 (boring silent)\n~ temp roll = roll_rnt()\n~ roll = roll + b15_missile_rnt_bonus()\n{ b15_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect269\n- else:\n    -> sect77\n}\n"),
    ],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 15 first")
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
