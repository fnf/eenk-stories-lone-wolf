#!/usr/bin/env python3
"""P1 combat/RNT enrichment for Book 12 draft (idempotent, stdlib only).

Combat + RNT mechanics per draft structure (verified vs sect raw for
thresholds/modifiers). Section numbers, stat numbers and Ink code
templates only. Match patterns avoid prose (regex for generated
labels, Ink code context + divert targets + TODO comments).

Requires book12/rules.ink P1 extensions (combat/temp/win_branch,
b12_effective_cs, b12_has_disc, Bow/psi/circle/rank helpers,
venom-add/flat/ignore/no-damage/permanent-loss flags, Helshezag/Vashna)
before inklecate. Emitted Ink uses bare **bold**;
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
BOOK12 = HERE.parent
FULL = BOOK12 / "build" / "full"
CHUNKS = book_paths(BOOK12).chunks

MARKER = "// P1:"

PATCHES = {
    1: [
        ("str", "// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect94",
         "// P1: cost 0=10 loss (single->94, loud)\n~ temp roll = roll_rnt()\n{ roll == 0:\n    ~ roll = 10\n}\n**You pick {roll}.**\n~ lw_end = lw_end - roll\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n**Lost {roll} END. (END: {lw_end})**\n-> sect94"),
    ],
    2: [
        ("str", "-> combat(\"Egorgh\", 22, 27, 0, 0, 0) ->",
         "// P1: psychic x2 (win->153)\n~ b12_psychic_mult = 2\n-> combat(\"Egorgh\", 22, 27, 0, 0, 0) ->"),
    ],
    4: [
        ("str", "// TODO(immunity)\n// TODO(evade-rounds)\n-> combat(\"Drakkarim Marine\", 19, 23, 1, 2, 1) ->",
         "// P1: MB-only ev-after-2 (ev->58 win->91)\n-> combat(\"Drakkarim Marine\", 19, 23, 1, 2, 1) ->"),
    ],
    5: [
        ("str", "-> combat(\"Drakkarim Marine Officer\", 27, 38, 0, 0, 0) ->",
         "// P1: unarmed R1 + timed <=4->232 else->148 win_branch (Bow loss P2-deferred)\n~ b12_unarmed_rounds = 1\n-> combat_win_branch(\"Drakkarim Marine Officer\", 27, 38, 0, 99) ->"),
        ("regex", "\\{\\n- combat_result == \\\"dead\\\":\\n\\s*-> game_over\\n\\}\\n\\+ \\[[^\\n]*?-> sect232\\n\\+ \\[[^\\n]*?-> sect148\\n",
         "{\n- combat_result == \"dead\":\n    -> game_over\n}\n{ b12_win_rounds <= 4:\n    -> sect232\n- else:\n    -> sect148\n}\n"),
    ],
    6: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect275\\n\\+ \\[[^\\n]*?-> sect75\\n",
         "// P1: Solaris+2 (+1 more if Fire also) <=5->275 else->75 (boring silent)\n~ temp roll = roll_rnt()\n{ b12_has_solaris() == 1:\n    ~ roll = roll + 2\n}\n{ b12_has_solaris() == 1 and b12_has_fire() == 1:\n    ~ roll = roll + 1\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect275\n- else:\n    -> sect75\n}\n"),
    ],
    7: [
        ("str", "// TODO(immunity)\n-> combat(\"Drakkarim Marine\", 23, 27, 0, 0, 1) ->",
         "// P1: MB-only (win->294)\n-> combat(\"Drakkarim Marine\", 23, 27, 0, 0, 1) ->"),
    ],
    8: [
        ("str", "// TODO(temp-mods)\n-> combat(\"Giaks\", 19, 27, 0, 0, 0) ->",
         "// P1: temp -2 R1-2 unless Hunt/Div + timed <=3->311 else->252\n~ temp delta8 = 0\n{ b12_has_disc(Huntmastery) == 0 and b12_has_disc(Divination) == 0:\n    ~ delta8 = -2\n}\n-> combat_temp(\"Giaks\", 19, 27, 0, 0, 0, delta8, 2) ->"),
        ("regex", "\\{\\n- combat_result == \\\"dead\\\":\\n\\s*-> game_over\\n\\}\\n\\+ \\[[^\\n]*?-> sect311\\n\\+ \\[[^\\n]*?-> sect252\\n",
         "{\n- combat_result == \"dead\":\n    -> game_over\n}\n{ b12_win_rounds <= 3:\n    -> sect311\n- else:\n    -> sect252\n}\n"),
    ],
    15: [
        ("str", "// TODO(immunity)\n-> combat(\"Vladoka\", 28, 35, 0, 0, 1) ->",
         "// P1: immune-both (win->308)\n~ b12_psi_immune = 1\n-> combat(\"Vladoka\", 28, 35, 0, 0, 1) ->"),
    ],
    16: [
        ("str", "// TODO(temp-mods)\n-> combat(\"Drakkarim Sailor\", 19, 24, 0, 0, 0) ->",
         "// P1: pre-3 + temp -4 R1-2 unless Hunt (win->243)\n~ lw_end = lw_end - 3\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n~ temp delta16 = 0\n{ b12_has_disc(Huntmastery) == 0:\n    ~ delta16 = -4\n}\n-> combat_temp(\"Drakkarim Sailor\", 19, 24, 0, 0, 0, delta16, 2) ->"),
    ],
    21: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect244\\n\\+ \\[[^\\n]*?-> sect152\\n",
         "// P1: +over3 <=6->244 else->152 (boring silent)\n~ temp roll = roll_rnt()\n~ temp over21 = LIST_COUNT(magnakai) - 3\n{ over21 > 0:\n    ~ roll = roll + over21\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 6:\n    -> sect244\n- else:\n    -> sect152\n}\n"),
    ],
    22: [
        ("regex", "(\\+ \\[[^\\n]*?-> sect247\\n)\\+ \\[[^\\n]*?-> sect96\\n(\\+ \\[[^\\n]*?-> sect349\\n)",
         "// P1: missing-draft combat 17/22 ev-anytime (ev->96 win->349; Use-choice kept post, restructure P2)\n-> combat(\"Giak Sentries\", 17, 22, 1, 0, 0) ->\n~ end_section_healing(1)\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\n- combat_result == \"dead\":\n    -> game_over\n- combat_result == \"evaded\":\n    -> sect96\n}\n\\1\\2"),
    ],
    23: [
        ("str", "// TODO(immunity)\n-> combat(\"Plaak\", 30, 10, 0, 0, 1) ->",
         "// P1: immune-both + unarmed R1 unless Hunt (win->312)\n~ b12_psi_immune = 1\n{ b12_has_disc(Huntmastery) == 0:\n    ~ b12_unarmed_rounds = 1\n}\n-> combat(\"Plaak\", 30, 10, 0, 0, 1) ->"),
    ],
    27: [
        ("str", "-> combat(\"Aarnak Giaks\", 23, 27, 0, 0, 0) ->",
         "// P1: verified plain (win->322)\n-> combat(\"Aarnak Giaks\", 23, 27, 0, 0, 0) ->"),
    ],
    32: [
        ("str", "-> combat(\"Drakkar (surprise attack)\", 12, 26, 0, 0, 0) ->",
         "// P1: unarmed R1-2 (win->253)\n~ b12_unarmed_rounds = 2\n-> combat(\"Drakkar (surprise attack)\", 12, 26, 0, 0, 0) ->"),
    ],
    35: [
        ("str", "// TODO(immunity)\n-> combat(\"Xargath\", 10, 100, 1, 0, 1) ->",
         "// P1: MB-only ev-anytime (ev->277 win->66)\n-> combat(\"Xargath\", 10, 100, 1, 0, 1) ->"),
    ],
    37: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect118\\n\\+ \\[[^\\n]*?-> sect304\\n",
         "// P1: Invis+4 <=3->118 else->304 (boring silent)\n~ temp roll = roll_rnt()\n{ b12_has_disc(Invisibility):\n    ~ roll = roll + 4\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 3:\n    -> sect118\n- else:\n    -> sect304\n}\n"),
    ],
    39: [
        ("str", "-> combat(\"Drakkarim Assault Squad\", 33, 48, 0, 0, 0) ->",
         "// P1: verified plain (win->28)\n-> combat(\"Drakkarim Assault Squad\", 33, 48, 0, 0, 0) ->"),
    ],
    45: [
        ("str", "-> combat(\"Drakkarim Escorts\", 26, 34, 0, 0, 0) ->",
         "// P1: verified plain (win->182)\n-> combat(\"Drakkarim Escorts\", 26, 34, 0, 0, 0) ->"),
    ],
    46: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect348\\n\\+ \\[[^\\n]*?-> sect70\\n",
         "// P1: Invis+PsiScreen+4 <=5->348 else->70 (boring silent)\n~ temp roll = roll_rnt()\n{ b12_has_disc(Invisibility) and b12_has_disc(PsiScreen):\n    ~ roll = roll + 4\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect348\n- else:\n    -> sect70\n}\n"),
    ],
    47: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect204\\n\\+ \\[[^\\n]*?-> sect129\\n",
         "// P1: Spirit+3 <=5->204 else->129 (boring silent)\n~ temp roll = roll_rnt()\n{ b12_has_spirit() == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect204\n- else:\n    -> sect129\n}\n"),
    ],
    55: [
        ("str", "-> combat(\"Ictakko\", 25, 35, 0, 0, 0) ->",
         "// P1: wound+1 unless Nexus+Archmaster (win->343)\n~ b12_venom_add = 0\n{ b12_has_disc(Nexus) == 0 or b12_is_archmaster() == 0:\n    ~ b12_venom_add = 1\n}\n-> combat(\"Ictakko\", 25, 35, 0, 0, 0) ->"),
    ],
    57: [
        ("str", "-> combat(\"Crypt Spawn Flood\", 30, 36, 0, 0, 0) ->",
         "// P1: timed <=3->6 else->195 win_branch\n-> combat_win_branch(\"Crypt Spawn Flood\", 30, 36, 0, 99) ->"),
        ("regex", "\\{\\n- combat_result == \\\"dead\\\":\\n\\s*-> game_over\\n\\}\\n\\+ \\[[^\\n]*?-> sect6\\n\\+ \\[[^\\n]*?-> sect195\\n",
         "{\n- combat_result == \"dead\":\n    -> game_over\n}\n{ b12_win_rounds <= 3:\n    -> sect6\n- else:\n    -> sect195\n}\n"),
    ],
    58: [
        ("str", "// TODO(temp-mods)\n-> combat(\"Drakkarim Sailor\", 19, 24, 0, 0, 0) ->",
         "// P1: temp -2 R1 unless Hunt (win->243)\n~ temp delta58 = 0\n{ b12_has_disc(Huntmastery) == 0:\n    ~ delta58 = -2\n}\n-> combat_temp(\"Drakkarim Sailor\", 19, 24, 0, 0, 0, delta58, 1) ->"),
    ],
    59: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect233\\n\\+ \\[[^\\n]*?-> sect205\\n",
         "// P1: Light+Solaris+3 <=4->233 else->205 (boring silent)\n~ temp roll = roll_rnt()\n{ b12_has_light() == 1 and b12_has_solaris() == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect233\n- else:\n    -> sect205\n}\n"),
    ],
    64: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect237\\n\\+ \\[[^\\n]*?-> sect149\\n",
         "// P1: Hunt+3 <=3->237 else->149 (boring silent)\n~ temp roll = roll_rnt()\n{ b12_has_disc(Huntmastery):\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 3:\n    -> sect237\n- else:\n    -> sect149\n}\n"),
    ],
    67: [
        ("str", "// TODO(mech-item)\n-> combat(\"Minions of Taktaal\", 28, 28, 0, 0, 0) ->",
         "// TODO(mech-item)\n// P1: pre-3 + timed <=4->228 else->121 win_branch (Somm-use pre-choice restructure P2)\n~ lw_end = lw_end - 3\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> combat_win_branch(\"Minions of Taktaal\", 28, 28, 0, 99) ->"),
        ("regex", "\\{\\n- combat_result == \\\"dead\\\":\\n\\s*-> game_over\\n\\}\\n\\+ \\[[^\\n]*?-> sect208\\n\\+ \\[[^\\n]*?-> sect228\\n\\+ \\[[^\\n]*?-> sect121\\n",
         "{\n- combat_result == \"dead\":\n    -> game_over\n}\n{ b12_win_rounds <= 4:\n    -> sect228\n- else:\n    -> sect121\n}\n"),
    ],
    68: [
        ("str", "// TODO(temp-mods)\n-> combat(\"Ironclad Bo’sun\", 20, 26, 1, 0, 0) ->",
         "// P1: weapon-cond -2 whole unless Broadsword/Spear/Quarterstaff/MagicSpear/Somm held + ev-begin-R2 (ev->169 win->51)\n~ temp delta68 = -2\n{ weapons ? Broadsword or weapons ? Spear or weapons ? Quarterstaff or special ? MagicSpear or has_sommerswerd() == 1:\n    ~ delta68 = 0\n}\n-> combat_temp(\"Ironclad Bo’sun\", 20, 26, 1, 1, 0, delta68, 99) ->"),
    ],
    74: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect177\\n\\+ \\[[^\\n]*?-> sect42\\n\\+ \\[[^\\n]*?-> sect288\\n\\+ \\[[^\\n]*?-> sect332\\n",
         "// P1: gate Nexus+Principalin+ ->177 else plain <=3->42 <=6->288 else->332 (boring silent, mix_skip)\n{ b12_has_disc(Nexus) and b12_is_principalin() == 1:\n    -> sect177\n}\n~ temp roll = roll_rnt()\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 3:\n    -> sect42\n- roll <= 6:\n    -> sect288\n- else:\n    -> sect332\n}\n"),
    ],
    75: [
        ("str", "// TODO(immunity)\n-> combat(\"Darklord Kraagenskûl (wounded)\", 30, 29, 0, 0, 1) ->",
         "// P1: MB-only + no-damage R1-3 unless Vashna (+7 if held) (win->240)\n~ temp delta75 = 0\n{ b12_has_vashna == 1:\n    ~ delta75 = 7\n}\n~ b12_no_damage_rounds = 3\n{ b12_has_vashna == 1:\n    ~ b12_no_damage_rounds = 0\n}\n-> combat_temp(\"Darklord Kraagenskûl (wounded)\", 30, 29, 0, 0, 1, delta75, 99) ->"),
    ],
    83: [
        ("str", "-> combat(\"Minions of Taktaal\", 24, 28, 0, 0, 0) ->",
         "// P1: ignore LW losses R1-2 (win->228; Somm-use post-choice kept, restructure P2)\n~ b12_ignore_lloss_rounds = 2\n-> combat(\"Minions of Taktaal\", 24, 28, 0, 0, 0) ->"),
    ],
    86: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect22\\n\\+ \\[[^\\n]*?-> sect227\\n",
         "// P1: Invis+2 Hunt+Primate+3 <=6->22 else->227 (boring silent)\n~ temp roll = roll_rnt()\n{ b12_has_disc(Invisibility):\n    ~ roll = roll + 2\n}\n{ b12_has_disc(Huntmastery) and b12_is_primate() == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 6:\n    -> sect22\n- else:\n    -> sect227\n}\n"),
    ],
    88: [
        ("str", "// TODO(temp-mods)\n// TODO(immunity)\n-> combat(\"Darklord Gnaag\", 50, 70, 0, 0, 1) ->",
         "// P1: +12 whole MB-only (win->350) + Hels perm iff held (R3: 306 either-blade route, Vashna ungranted, 230 parity)\n~ temp delta88 = 12\n{ b12_has_helshezag == 1:\n    ~ b12_helshezag_active = 1\n}\n-> combat_temp(\"Darklord Gnaag\", 50, 70, 0, 0, 1, delta88, 99) ->"),
    ],
    91: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=4->16 else->194 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    92: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect189\\n\\+ \\[[^\\n]*?-> sect65\\n",
         "// P1: Invis+3 Mentora+2 <=6->189 else->65 (boring silent)\n~ temp roll = roll_rnt()\n{ b12_has_disc(Invisibility):\n    ~ roll = roll + 3\n}\n{ b12_is_mentora() == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 6:\n    -> sect189\n- else:\n    -> sect65\n}\n"),
    ],
    96: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect72\\n\\+ \\[[^\\n]*?-> sect161\\n",
         "// P1: Solaris+Light+3 <=4->72 else->161 (boring silent)\n~ temp roll = roll_rnt()\n{ b12_has_solaris() == 1 and b12_has_light() == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect72\n- else:\n    -> sect161\n}\n"),
    ],
    98: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect233\\n\\+ \\[[^\\n]*?-> sect205\\n",
         "// P1: Light+Solaris+3 <=4->233 else->205 (boring silent)\n~ temp roll = roll_rnt()\n{ b12_has_light() == 1 and b12_has_solaris() == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect233\n- else:\n    -> sect205\n}\n"),
    ],
    99: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: bow +missile <=4->336 else->212 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp fired99 = b12_use_arrow()\n{ fired99 == 1:\n    **Fired 1 Arrow. Arrows: {b12_arrows}.**\n}\n~ temp roll = roll_rnt()\n{ fired99 == 1:\n    ~ roll = roll + b12_missile_bonus()\n}"),
    ],
    100: [
        ("str", "-> combat(\"Drakkarim Marine\", 23, 27, 1, 0, 0) ->",
         "// P1: bow-unusable noop + ev-anytime (ev->7 win->248)\n-> combat(\"Drakkarim Marine\", 23, 27, 1, 0, 0) ->"),
    ],
    102: [
        ("str", "-> combat(\"Mind Reaper\", 30, 36, 0, 0, 0) ->",
         "// P1: psychic x2 (win->306)\n~ b12_psychic_mult = 2\n-> combat(\"Mind Reaper\", 30, 36, 0, 0, 0) ->"),
    ],
    104: [
        ("str", "// TODO(temp-mods)\n-> combat(\"Minions of Taktaal\", 31, 43, 0, 0, 0) ->",
         "// P1: Helshezag +5 if held (+perm R2+) (win->164; Somm-use post-choice kept P2)\n~ temp delta104 = 0\n{ b12_has_helshezag == 1:\n    ~ delta104 = 5\n    ~ b12_helshezag_active = 1\n}\n-> combat_temp(\"Minions of Taktaal\", 31, 43, 0, 0, 0, delta104, 99) ->"),
    ],
    107: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: bow +missile <=6->245 else->211 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp fired107 = b12_use_arrow()\n{ fired107 == 1:\n    **Fired 1 Arrow. Arrows: {b12_arrows}.**\n}\n~ temp roll = roll_rnt()\n{ fired107 == 1:\n    ~ roll = roll + b12_missile_bonus()\n}"),
        ("str", "{roll <= 6:\n    -> sect245\n- else:\n    -> sect211\n}",
         "{roll <= 6:\n    -> sect245\n- else:\n    { fired107 == 1 and b12_arrows < 6:\n        ~ b12_arrows = b12_arrows + 1\n        **Retrieved Arrow. Arrows: {b12_arrows}.**\n    }\n    -> sect211\n}"),
    ],
    108: [
        ("str", "-> combat(\"Aarnak Giak Sentry\", 17, 20, 0, 0, 0) ->",
         "// P1: verified plain (win->52)\n-> combat(\"Aarnak Giak Sentry\", 17, 20, 0, 0, 0) ->"),
    ],
    109: [
        ("str", "-> combat(\"Crypt Spawn Flood\", 30, 36, 0, 0, 0) ->",
         "// P1: verified plain no-evade (win->255)\n-> combat(\"Crypt Spawn Flood\", 30, 36, 0, 0, 0) ->"),
    ],
    110: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=4->194 else->16 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    111: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect8\\n\\+ \\[[^\\n]*?-> sect279\\n",
         "// P1: +over3 <=7->8 else->279 (boring silent)\n~ temp roll = roll_rnt()\n~ temp over111 = LIST_COUNT(magnakai) - 3\n{ over111 > 0:\n    ~ roll = roll + over111\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 7:\n    -> sect8\n- else:\n    -> sect279\n}\n"),
    ],
    114: [
        ("str", "-> combat(\"Mind Reaper\", 24, 32, 0, 0, 0) ->",
         "// P1: psychic x2 (win->306)\n~ b12_psychic_mult = 2\n-> combat(\"Mind Reaper\", 24, 32, 0, 0, 0) ->"),
    ],
    124: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect342\\n\\+ \\[[^\\n]*?-> sect48\\n",
         "// P1: Solaris+4 <=4->342 else->48 (boring silent)\n~ temp roll = roll_rnt()\n{ b12_has_solaris() == 1:\n    ~ roll = roll + 4\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect342\n- else:\n    -> sect48\n}\n"),
    ],
    129: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=6->20 else->180 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    133: [
        ("str", "// TODO(temp-mods)\n// TODO(immunity)\n-> combat(\"Darklord Kraagenskûl (without Helshezag)\", 35, 38, 0, 0, 1) ->",
         "// P1: MB-only Helshezag-wielded +7 whole (+perm R2+) (win->240)\n~ temp delta133 = 7\n~ b12_helshezag_active = 1\n-> combat_temp(\"Darklord Kraagenskûl (without Helshezag)\", 35, 38, 0, 0, 1, delta133, 99) ->"),
    ],
    135: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: bow +missile <=8->313 else->105 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp fired135 = b12_use_arrow()\n{ fired135 == 1:\n    **Fired 1 Arrow. Arrows: {b12_arrows}.**\n}\n~ temp roll = roll_rnt()\n{ fired135 == 1:\n    ~ roll = roll + b12_missile_bonus()\n}"),
    ],
    136: [
        ("str", "// TODO(immunity)\n-> combat(\"Plaak\", 30, 10, 0, 0, 1) ->",
         "// P1: pre-4 + immune-both + unarmed R1 unless Hunt (win->218)\n~ lw_end = lw_end - 4\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n~ b12_psi_immune = 1\n{ b12_has_disc(Huntmastery) == 0:\n    ~ b12_unarmed_rounds = 1\n}\n-> combat(\"Plaak\", 30, 10, 0, 0, 1) ->"),
    ],
    145: [
        ("str", "// TODO(mech-item)\n// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect274",
         "// TODO(mech-item)\n// P1: cost addiction roll<=1 (<=3 if ever-used) permanent-4 (single->274, loud; dose-use gate P2)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n~ temp addict145 = 1\n{ b12_adgana_ever_used == 1:\n    ~ addict145 = 3\n}\n{ roll <= addict145:\n    ~ lw_end = lw_end - 4\n    ~ lw_end_max = lw_end_max - 4\n    { lw_end_max <= 0:\n        ~ lw_end = 0\n    }\n    ~ check_death()\n    {lw_dead:\n        -> game_over\n    }\n    **Addicted: permanent -4 END. (END: {lw_end})**\n}\n-> sect274"),
        ("str", "**You pick {roll}.**\n~ temp addict145 = 1\n",
         "{ b12_has_adgana == 1:\n    **You pick {roll}.**\n}\n~ temp addict145 = 1\n"),
    ],
    148: [
        ("str", "-> combat(\"Drakkarim Marines\", 29, 40, 0, 0, 0) ->",
         "// P1: verified plain (win->28)\n-> combat(\"Drakkarim Marines\", 29, 40, 0, 0, 0) ->"),
    ],
    155: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect341\\n\\+ \\[[^\\n]*?-> sect9\\n\\+ \\[[^\\n]*?-> sect319\\n",
         "// P1: Hunt+1 Solaris+3 <=2->341 <=8->9 else->319 (boring silent)\n~ temp roll = roll_rnt()\n{ b12_has_disc(Huntmastery):\n    ~ roll = roll + 1\n}\n{ b12_has_solaris() == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 2:\n    -> sect341\n- roll <= 8:\n    -> sect9\n- else:\n    -> sect319\n}\n"),
    ],
    158: [
        ("str", "-> combat(\"Death Knight Sentinel\", 28, 29, 0, 0, 0) ->",
         "// P1: verified plain (win->139)\n-> combat(\"Death Knight Sentinel\", 28, 29, 0, 0, 0) ->"),
    ],
    160: [
        ("str", "-> combat(\"Ligan\", 25, 26, 0, 0, 0) ->",
         "// P1: flat -1/round unless PsiScreen (win->246)\n~ b12_flat_lloss = 0\n{ b12_has_disc(PsiScreen) == 0:\n    ~ b12_flat_lloss = 1\n}\n-> combat(\"Ligan\", 25, 26, 0, 0, 0) ->"),
    ],
    161: [
        ("str", "-> combat(\"Giak Archers\", 14, 22, 0, 0, 0) ->",
         "// P1: verified plain (win->349)\n-> combat(\"Giak Archers\", 14, 22, 0, 0, 0) ->"),
    ],
    170: [
        ("str", "// TODO(immunity)\n-> combat(\"Helgedad Ghouls\", 23, 32, 0, 0, 1) ->",
         "// P1: immune-both (win->280; Somm-use post-choice kept P2)\n~ b12_psi_immune = 1\n-> combat(\"Helgedad Ghouls\", 23, 32, 0, 0, 1) ->"),
    ],
    171: [
        ("str", "// TODO(temp-mods)\n// TODO(immunity)\n-> combat(\"Darklord Kraagenskûl\", 45, 48, 0, 0, 1) ->",
         "// P1: MB-only Vashna +7 if held whole (win->240)\n~ temp delta171 = 0\n{ b12_has_vashna == 1:\n    ~ delta171 = 7\n}\n-> combat_temp(\"Darklord Kraagenskûl\", 45, 48, 0, 0, 1, delta171, 99) ->"),
    ],
    172: [
        ("str", "// TODO(mech-item)\n// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect222",
         "// TODO(mech-item)\n// P1: cost 0=10 Solaris-2 loss (single->222, loud)\n~ temp roll = roll_rnt()\n{ roll == 0:\n    ~ roll = 10\n}\n~ temp loss172 = roll\n{ b12_has_solaris() == 1:\n    ~ loss172 = loss172 - 2\n}\n{ loss172 < 0:\n    ~ loss172 = 0\n}\n**You pick {roll}.**\n~ lw_end = lw_end - loss172\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n**Lost {loss172} END. (END: {lw_end})**\n-> sect222"),
    ],
    175: [
        ("str", "-> combat(\"Drakkar\", 19, 26, 0, 0, 0) ->",
         "// P1: verified plain (win->79)\n-> combat(\"Drakkar\", 19, 26, 0, 0, 0) ->"),
    ],
    178: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect158\\n\\+ \\[[^\\n]*?-> sect11\\n",
         "// P1: Fire+Solaris+1 Animal+Archmaster+3 <=7->158 else->11 (boring silent)\n~ temp roll = roll_rnt()\n{ b12_has_fire() == 1 and b12_has_solaris() == 1:\n    ~ roll = roll + 1\n}\n{ b12_has_disc(AnimalControl) and b12_is_archmaster() == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 7:\n    -> sect158\n- else:\n    -> sect11\n}\n"),
    ],
    180: [
        ("str", "// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect71",
         "// P1: cost 0=10 loss (single->71, loud)\n~ temp roll = roll_rnt()\n{ roll == 0:\n    ~ roll = 10\n}\n**You pick {roll}.**\n~ lw_end = lw_end - roll\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n**Lost {roll} END. (END: {lw_end})**\n-> sect71"),
    ],
    182: [
        ("str", "-> combat(\"Giak Wagon-guard\", 16, 19, 0, 0, 0) ->",
         "// P1: verified plain (win->335)\n-> combat(\"Giak Wagon-guard\", 16, 19, 0, 0, 0) ->"),
    ],
    186: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: bow +missile <=8->313 else->105 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp fired186 = b12_use_arrow()\n{ fired186 == 1:\n    **Fired 1 Arrow. Arrows: {b12_arrows}.**\n}\n~ temp roll = roll_rnt()\n{ fired186 == 1:\n    ~ roll = roll + b12_missile_bonus()\n}"),
    ],
    189: [
        ("str", "-> combat(\"Death Knight Sentinel\", 28, 29, 0, 0, 0) ->",
         "// P1: verified plain no-evade (win->139)\n-> combat(\"Death Knight Sentinel\", 28, 29, 0, 0, 0) ->"),
    ],
    192: [
        ("str", "// TODO(immunity)\n-> combat(\"Xargath\", 32, 100, 0, 0, 1) ->",
         "// P1: MB-only (win->299)\n-> combat(\"Xargath\", 32, 100, 0, 0, 1) ->"),
    ],
    194: [
        ("str", "// TODO(temp-mods)\n-> combat(\"Drakkarim Sailor\", 19, 24, 0, 0, 0) ->",
         "// P1: temp -2 R1 unless Hunt (win->243)\n~ temp delta194 = 0\n{ b12_has_disc(Huntmastery) == 0:\n    ~ delta194 = -2\n}\n-> combat_temp(\"Drakkarim Sailor\", 19, 24, 0, 0, 0, delta194, 1) ->"),
    ],
    195: [
        ("str", "// TODO(immunity)\n-> combat(\"Darklord Kraagenskûl\", 45, 48, 0, 0, 1) ->",
         "// P1: MB-only (win->318)\n-> combat(\"Darklord Kraagenskûl\", 45, 48, 0, 0, 1) ->"),
    ],
    198: [
        ("str", "-> combat(\"Drakkar\", 21, 26, 0, 0, 0) ->",
         "// P1: unarmed whole combat (win->253)\n~ b12_unarmed_rounds = 99\n-> combat(\"Drakkar\", 21, 26, 0, 0, 0) ->"),
    ],
    203: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect102\\n\\+ \\[[^\\n]*?-> sect114\\n",
         "// P1: Spirit+5 <=6->102 else->114 (boring silent)\n~ temp roll = roll_rnt()\n{ b12_has_spirit() == 1:\n    ~ roll = roll + 5\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 6:\n    -> sect102\n- else:\n    -> sect114\n}\n"),
    ],
    204: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=2->20 else->180 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    205: [
        ("str", "// TODO(immunity)\n-> combat(\"Plaak\", 30, 10, 0, 0, 1) ->",
         "// P1: immune-both (win->312)\n~ b12_psi_immune = 1\n-> combat(\"Plaak\", 30, 10, 0, 0, 1) ->"),
    ],
    206: [
        ("regex", "// TODO\\(mech-item\\)\\n// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect62\\n\\+ \\[[^\\n]*?-> sect123\\n",
         "// TODO(mech-item)\n\n// P1: Rope+1 Hunt+Primate+2 Solaris+3 <=4->62 else->123 (boring silent)\n~ temp roll = roll_rnt()\n{ pack ? Rope:\n    ~ roll = roll + 1\n}\n{ b12_has_disc(Huntmastery) and b12_is_primate() == 1:\n    ~ roll = roll + 2\n}\n{ b12_has_solaris() == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect62\n- else:\n    -> sect123\n}\n"),
    ],
    209: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect309\\n\\+ \\[[^\\n]*?-> sect151\\n",
         "// P1: +over3 <=9->309 else->151 (boring silent)\n~ temp roll = roll_rnt()\n~ temp over209 = LIST_COUNT(magnakai) - 3\n{ over209 > 0:\n    ~ roll = roll + over209\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 9:\n    -> sect309\n- else:\n    -> sect151\n}\n"),
    ],
    213: [
        ("str", "// TODO(evade-rounds)\n-> combat(\"Drakkarim Marine Officer\", 27, 38, 1, 2, 0) ->",
         "// P1: ev-after-2 (ev->274 win->232)\n-> combat(\"Drakkarim Marine Officer\", 27, 38, 1, 2, 0) ->"),
    ],
    224: [
        ("str", "// TODO(immunity)\n-> combat(\"Drakkarim Marine\", 19, 23, 1, 0, 1) ->",
         "// P1: MB-only unarmed R1-2 ev-at-R3 (ev->58 win->91)\n~ b12_unarmed_rounds = 2\n-> combat(\"Drakkarim Marine\", 19, 23, 1, 2, 1) ->"),
    ],
    226: [
        ("str", "-> combat(\"Ictakko\", 25, 35, 0, 0, 0) ->",
         "// P1: pre-3 + wound+1 unless Nexus+Archmaster (win->343)\n~ lw_end = lw_end - 3\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n~ b12_venom_add = 0\n{ b12_has_disc(Nexus) == 0 or b12_is_archmaster() == 0:\n    ~ b12_venom_add = 1\n}\n-> combat(\"Ictakko\", 25, 35, 0, 0, 0) ->"),
    ],
    230: [
        ("str", "// TODO(immunity)\n// TODO(mech-item)\n-> combat(\"Darklord Taktaal (wounded)\", 36, 40, 0, 0, 1) ->",
         "// TODO(mech-item)\n// P1: MB-only +7 if Vashna/Helshezag held whole (win->78)\n~ temp delta230 = 0\n{ b12_has_vashna == 1 or b12_has_helshezag == 1:\n    ~ delta230 = 7\n}\n{ b12_has_helshezag == 1:\n    ~ b12_helshezag_active = 1\n}\n-> combat_temp(\"Darklord Taktaal (wounded)\", 36, 40, 0, 0, 1, delta230, 99) ->"),
    ],
    231: [
        ("str", "-> combat(\"Drakkarim Escorts\", 23, 30, 0, 0, 0) ->",
         "// P1: verified plain (win->182)\n-> combat(\"Drakkarim Escorts\", 23, 30, 0, 0, 0) ->"),
    ],
    239: [
        ("str", "-> combat(\"Drakkarim Gunner\", 19, 25, 0, 0, 0) ->",
         "// P1: timed <=3->272 else->155 win_branch\n-> combat_win_branch(\"Drakkarim Gunner\", 19, 25, 0, 99) ->"),
        ("regex", "\\{\\n- combat_result == \\\"dead\\\":\\n\\s*-> game_over\\n\\}\\n\\+ \\[[^\\n]*?-> sect272\\n\\+ \\[[^\\n]*?-> sect155\\n",
         "{\n- combat_result == \"dead\":\n    -> game_over\n}\n{ b12_win_rounds <= 3:\n    -> sect272\n- else:\n    -> sect155\n}\n"),
    ],
    242: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect120\\n\\+ \\[[^\\n]*?-> sect173\\n",
         "// P1: Path+Mentora+5 <=6->120 else->173 (boring silent)\n~ temp roll = roll_rnt()\n{ b12_has_disc(Pathsmanship) and b12_is_mentora() == 1:\n    ~ roll = roll + 5\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 6:\n    -> sect120\n- else:\n    -> sect173\n}\n"),
    ],
    247: [
        ("str", "-> combat(\"Giak Sentries\", 17, 22, 1, 0, 0) ->",
         "// P1: unarmed R1-2 ev-at-start-R3 (ev->96 win->349)\n~ b12_unarmed_rounds = 2\n-> combat(\"Giak Sentries\", 17, 22, 1, 2, 0) ->"),
    ],
    248: [
        ("str", "-> combat(\"Drakkarim Marine Sergeant\", 26, 30, 1, 0, 0) ->",
         "// P1: ev-after-2 (ev->7 win->290)\n-> combat(\"Drakkarim Marine Sergeant\", 26, 30, 1, 2, 0) ->"),
    ],
    253: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect122\\n\\+ \\[[^\\n]*?-> sect53\\n\\+ \\[[^\\n]*?-> sect321\\n",
         "// P1: Hunt+2 Spirit+3 <=3->122 <=7->53 else->321 (boring silent)\n~ temp roll = roll_rnt()\n{ b12_has_disc(Huntmastery):\n    ~ roll = roll + 2\n}\n{ b12_has_spirit() == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 3:\n    -> sect122\n- roll <= 7:\n    -> sect53\n- else:\n    -> sect321\n}\n"),
    ],
    255: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect90\\n\\+ \\[[^\\n]*?-> sect133\\n",
         "// P1: +over3 <=5->90 else->133 (boring silent)\n~ temp roll = roll_rnt()\n~ temp over255 = LIST_COUNT(magnakai) - 3\n{ over255 > 0:\n    ~ roll = roll + over255\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect90\n- else:\n    -> sect133\n}\n"),
    ],
    256: [
        ("str", "// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()",
         "// P1: verified plain <=1->20 else->180 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()"),
    ],
    257: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect333\\n\\+ \\[[^\\n]*?-> sect112\\n",
         "// P1: Animal+Archmaster+4 <=4->333 else->112 (boring silent)\n~ temp roll = roll_rnt()\n{ b12_has_disc(AnimalControl) and b12_is_archmaster() == 1:\n    ~ roll = roll + 4\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect333\n- else:\n    -> sect112\n}\n"),
    ],
    259: [
        ("str", "-> combat(\"Drakkarim Gunner\", 19, 25, 0, 0, 0) ->",
         "// P1: unarmed R1-2 unless Hunt + timed <=3->272 else->155 win_branch\n{ b12_has_disc(Huntmastery) == 0:\n    ~ b12_unarmed_rounds = 2\n}\n-> combat_win_branch(\"Drakkarim Gunner\", 19, 25, 0, 99) ->"),
        ("regex", "\\{\\n- combat_result == \\\"dead\\\":\\n\\s*-> game_over\\n\\}\\n\\+ \\[[^\\n]*?-> sect272\\n\\+ \\[[^\\n]*?-> sect155\\n",
         "{\n- combat_result == \"dead\":\n    -> game_over\n}\n{ b12_win_rounds <= 3:\n    -> sect272\n- else:\n    -> sect155\n}\n"),
    ],
    264: [
        ("str", "-> combat(\"Egorgh\", 24, 30, 0, 0, 0) ->",
         "// P1: psychic x2 (win->153)\n~ b12_psychic_mult = 2\n-> combat(\"Egorgh\", 24, 30, 0, 0, 0) ->"),
    ],
    268: [
        ("str", "// TODO(immunity)\n-> combat(\"Sea-scavenger\", 22, 10, 0, 0, 1) ->",
         "// P1: MB-only permanent-loss-if-R1-laggard (win->14)\n~ b12_perm_r1_laggard = 1\n-> combat(\"Sea-scavenger\", 22, 10, 0, 0, 1) ->"),
    ],
    273: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect59\\n\\+ \\[[^\\n]*?-> sect23\\n",
         "// P1: Hunt+Path+2 <=4->59 else->23 (boring silent)\n~ temp roll = roll_rnt()\n{ b12_has_disc(Huntmastery) and b12_has_disc(Pathsmanship):\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect59\n- else:\n    -> sect23\n}\n"),
    ],
    275: [
        ("str", "// TODO(immunity)\n-> combat(\"Darklord Kraagenskûl (wounded)\", 36, 38, 0, 0, 1) ->",
         "// P1: MB-only (win->318)\n-> combat(\"Darklord Kraagenskûl (wounded)\", 36, 38, 0, 0, 1) ->"),
    ],
    276: [
        ("str", "-> combat(\"Ictakko (wounded)\", 24, 31, 0, 0, 0) ->",
         "// P1: pre-3 + unarmed R1-2 + wound+1 unless Nexus+Archmaster (win->343)\n~ lw_end = lw_end - 3\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n~ b12_unarmed_rounds = 2\n~ b12_venom_add = 0\n{ b12_has_disc(Nexus) == 0 or b12_is_archmaster() == 0:\n    ~ b12_venom_add = 1\n}\n-> combat(\"Ictakko (wounded)\", 24, 31, 0, 0, 0) ->"),
    ],
    289: [
        ("str", "// TODO(immunity)\n-> combat(\"Vladoka (wounded)\", 22, 25, 0, 0, 1) ->",
         "// P1: immune-both (win->308)\n~ b12_psi_immune = 1\n-> combat(\"Vladoka (wounded)\", 22, 25, 0, 0, 1) ->"),
    ],
    290: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect122\\n\\+ \\[[^\\n]*?-> sect53\\n\\+ \\[[^\\n]*?-> sect321\\n",
         "// P1: Hunt+2 Spirit+3 <=3->122 <=7->53 else->321 (boring silent)\n~ temp roll = roll_rnt()\n{ b12_has_disc(Huntmastery):\n    ~ roll = roll + 2\n}\n{ b12_has_spirit() == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 3:\n    -> sect122\n- roll <= 7:\n    -> sect53\n- else:\n    -> sect321\n}\n"),
    ],
    291: [
        ("str", "// TODO(immunity)\n// TODO(mech-item)\n-> combat(\"Imperial Sector Guards\", 30, 38, 0, 0, 1) ->",
         "// TODO(mech-item)\n// P1: MB-only timed <=5->95 else->199 win_branch (Somm-use pre-choice restructure P2)\n-> combat_win_branch(\"Imperial Sector Guards\", 30, 38, 1, 99) ->"),
        ("regex", "\\{\\n- combat_result == \\\"dead\\\":\\n\\s*-> game_over\\n\\}\\n\\+ \\[[^\\n]*?-> sect208\\n\\+ \\[[^\\n]*?-> sect95\\n\\+ \\[[^\\n]*?-> sect199\\n",
         "{\n- combat_result == \"dead\":\n    -> game_over\n}\n{ b12_win_rounds <= 5:\n    -> sect95\n- else:\n    -> sect199\n}\n"),
    ],
    292: [
        ("str", "-> combat(\"Drakkarim Gunners\", 21, 30, 0, 0, 0) ->",
         "// P1: ignore LW losses R1-2 (win->272)\n~ b12_ignore_lloss_rounds = 2\n-> combat(\"Drakkarim Gunners\", 21, 30, 0, 0, 0) ->"),
    ],
    307: [
        ("str", "// TODO(mech-item)\n-> combat(\"Egorgh\", 25, 34, 0, 0, 0) ->",
         "// TODO(mech-item)\n// P1: psychic x2 + bow-unusable noop (win->153)\n~ b12_psychic_mult = 2\n-> combat(\"Egorgh\", 25, 34, 0, 0, 0) ->"),
    ],
    324: [
        ("regex", "// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect25\\n\\+ \\[[^\\n]*?-> sect193\\n\\+ \\[[^\\n]*?-> sect287\\n",
         "// P1: bow +missile Hunt+Archmaster+3 <=4->25 <=9->193 else->287 (boring silent)\n~ temp fired324 = b12_use_arrow()\n{ fired324 == 1:\n    **Fired 1 Arrow. Arrows: {b12_arrows}.**\n}\n~ temp roll = roll_rnt()\n{ fired324 == 1:\n    ~ roll = roll + b12_missile_bonus()\n}\n{ b12_has_disc(Huntmastery) and b12_is_archmaster() == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 4:\n    -> sect25\n- roll <= 9:\n    -> sect193\n- else:\n    -> sect287\n}\n"),
    ],
    334: [
        ("regex", "// TODO\\(mech-item\\)\\n// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect122\\n\\+ \\[[^\\n]*?-> sect53\\n\\+ \\[[^\\n]*?-> sect321\\n",
         "// TODO(mech-item)\n\n// P1: Hunt+2 Spirit+3 <=3->122 <=7->53 else->321 (boring silent)\n~ temp roll = roll_rnt()\n{ b12_has_disc(Huntmastery):\n    ~ roll = roll + 2\n}\n{ b12_has_spirit() == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 3:\n    -> sect122\n- roll <= 7:\n    -> sect53\n- else:\n    -> sect321\n}\n"),
    ],
    337: [
        ("str", "// TODO(immunity)\n-> combat(\"Sea-scavenger\", 22, 10, 0, 0, 1) ->",
         "// P1: MB-only (win->14)\n-> combat(\"Sea-scavenger\", 22, 10, 0, 0, 1) ->"),
    ],
    342: [
        ("str", "// TODO(temp-mods)\n-> combat(\"Xaghash\", 32, 42, 0, 0, 0) ->",
         "// P1: Helshezag +5 if held (+perm R2+) (win->106; Somm-use post-choice kept P2)\n~ temp delta342 = 0\n{ b12_has_helshezag == 1:\n    ~ delta342 = 5\n    ~ b12_helshezag_active = 1\n}\n-> combat_temp(\"Xaghash\", 32, 42, 0, 0, 0, delta342, 99) ->"),
    ],
    347: [
        ("str", "-> combat(\"Drakkarim Marines\", 29, 40, 0, 0, 0) ->",
         "// P1: verified plain (win->28)\n-> combat(\"Drakkarim Marines\", 29, 40, 0, 0, 0) ->"),
    ],
    348: [
        ("str", "-> combat(\"Ligan\", 25, 26, 0, 0, 0) ->",
         "// P1: flat -1/round unless PsiScreen (win->246)\n~ b12_flat_lloss = 0\n{ b12_has_disc(PsiScreen) == 0:\n    ~ b12_flat_lloss = 1\n}\n-> combat(\"Ligan\", 25, 26, 0, 0, 0) ->"),
    ],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 12 first")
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
