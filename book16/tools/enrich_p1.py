#!/usr/bin/env python3
"""P1 combat/RNT enrichment for Book 16 draft (idempotent, stdlib only).

Combat + RNT mechanics per draft structure (verified vs sect raw for
thresholds/modifiers and vs GM frontmatter for discipline numbers:
Grand Weaponmastery +5 replacing retained Weaponmastery +3, Kai-surge
+8/-1 END>6 exclusive with Psi-surge/Mindblast, Deliverance +20 at
END<=8 once-per-book, retained Psi-surge +4/-2 and Mindblast +2;
rank ladder Defender=4/Guardian=5/SunKnight=6/SunLord=7).
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (regex for generated labels, Ink code context,
divert targets and TODO comments) exactly like the Book 15 pass.

Requires book16/rules.ink P1 extensions (combat/temp/win_branch clones,
b16_effective_cs, b16_has_gm/b16_has_retained, b16_gwm_bow,
b16_is_guardian/b16_is_sun_knight) before inklecate. Emitted Ink uses
bare or guarded **bold**; tools/fix_bold_cond.py guards it later.

Deferred at P1 (decisions.log): sect60 Sommerswerd Plane +4 (P10; ruled
deferred-no-hook at P10, final held R1/R2/R3, no code),
Sun Lord Kai-blast/ignited-edge attacks (WIZ/P10; ruled no-hook at P10,
final held R1/R2/R3, no code), Deathstaff
possession/takes (P2; sect345 weapon election coded here), gold/item
payments on loud RNT sects 38/64/131/290 (P2), bow entry gates (P9).

Idempotent: knots already containing a `// P1:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK16 = HERE.parent
FULL = BOOK16 / "build" / "full"
CHUNKS = book_paths(BOOK16).chunks

MARKER = "// P1:"

PATCHES = {
    2: [
        ('regex', '// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect329\\n\\+ \\[[^\\n]*?-> sect211\\n',
         '// P1: Assimilance+3 <=9->329 else->211 (boring silent)\n~ temp roll = roll_rnt()\n{ b16_has_gm(Assimilance) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 9:\n    -> sect329\n- else:\n    -> sect211\n}\n'),
    ],
    7: [
        ('regex', '// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect299\\n\\+ \\[[^\\n]*?-> sect266\\n',
         '// P1: GrandHuntmastery+2, +Assimilance another+2 <=6->299 else->266 (R1: GH+Assim conjunction coded) (boring silent)\n~ temp roll = roll_rnt()\n{ b16_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n{ b16_has_gm(GrandHuntmastery) == 1 and b16_has_gm(Assimilance) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 6:\n    -> sect299\n- else:\n    -> sect266\n}\n'),
    ],
    11: [
        ('str', '// TODO(temp-mods)\n// TODO(evade-rounds)\n-> combat("Vorndarol Jackals", 42, 38, 1, 4, 0) ->\n',
         '// P1: temp -5 whole unless GrandWeaponmastery+SunKnight evade4 (win->347 evade->222)\n~ temp delta11 = -5\n{ b16_has_gm(GrandWeaponmastery) == 1 and b16_is_sun_knight() == 1:\n    ~ delta11 = 0\n}\n-> combat_temp("Vorndarol Jackals", 42, 38, 1, 4, 0, delta11, 99) ->\n'),
    ],
    14: [
        ('str', '// TODO(evade-rounds)\n+ [Evade this combat after two rounds.] **Evade this combat after two rounds.** -> sect312\n+ [Win and the fight lasts five rounds or less.] **Win and the fight lasts five rounds or less.** -> sect25\n+ [Do not continue, but.] **Do not continue, but.** -> sect145\n',
         '// P1: evade2->312 win<=5->25 timeout->145 win_branch+evade (draft evade-form, no combat call)\n-> combat_win_branch("Vakovarian Brigand Captain", 33, 32, 0, 5, 1, 2) ->\n{\n- combat_result == "dead":\n    -> game_over\n- combat_result == "evaded":\n    -> sect312\n}\n{ combat_result == "win" and b16_win_rounds <= 5:\n    -> sect25\n- else:\n    -> sect145\n}\n'),
    ],
    15: [
        ('regex', '// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect336\\n\\+ \\[[^\\n]*?-> sect306\\n',
         '// P1: rank-above-Defender +1/level (count-4) <=5->336 else->306 (boring silent)\n~ temp roll = roll_rnt()\n~ temp gc15 = b16_gm_count()\n{ gc15 > 4:\n    ~ roll = roll + gc15 - 4\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect336\n- else:\n    -> sect306\n}\n'),
    ],
    23: [
        ('regex', '// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect264\\n\\+ \\[[^\\n]*?-> sect125\\n',
         '// P1: GrandPathsmanship +1/level above Guardian <=5->264 else->125 (boring silent)\n~ temp roll = roll_rnt()\n~ temp gc23 = b16_gm_count()\n{ b16_has_gm(GrandPathsmanship) == 1 and gc23 > 5:\n    ~ roll = roll + gc23 - 5\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect264\n- else:\n    -> sect125\n}\n'),
    ],
    36: [
        ('str', '// TODO(temp-mods)\n-> combat("Vortexi", 40, 22, 0, 0, 0) ->\n',
         '// P1: rank-above-Guardian +2/level whole Somm restore5 (win->46)\n{ has_sommerswerd() == 1:\n    ~ temp somm_before36 = lw_end\n    ~ lw_end = lw_end + 5\n    { lw_end > lw_end_max:\n        ~ lw_end = lw_end_max\n    }\n    {""}**Sommerswerd restores {lw_end - somm_before36} END. (END: {lw_end}/{lw_end_max})**\n}\n~ temp delta36 = 0\n{ b16_gm_count() > 5:\n    ~ delta36 = (b16_gm_count() - 5) * 2\n}\n-> combat_temp("Vortexi", 40, 22, 0, 0, 0, delta36, 99) ->\n'),
    ],
    37: [
        ('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
         '// P1: verified plain <=4->333 else->134 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()'),
    ],
    38: [
        ('str', '// TODO(mech-gold)\n// TODO(mech-item)\n// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect341\n',
         '// TODO(mech-gold)\n// TODO(mech-item)\n// P1: pick(0=10)=END lost; gold/items lost deferred P2 (loud) ->341\n~ temp pick38 = roll_rnt()\n{ pick38 == 0:\n    ~ pick38 = 10\n}\n{""}**You pick {pick38}.**\n~ lw_end = lw_end - pick38\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{""}**Lost {pick38} END. (END: {lw_end})**\n-> sect341\n'),
    ],
    39: [
        ('str', '// TODO(temp-mods)\n// TODO(evade-rounds)\n-> combat("Vakovarian Brigands", 38, 38, 1, 6, 0) ->\n',
         '// P1: temp -5 first 3 rounds unless GrandHuntmastery evade6 (win->348 evade->59)\n~ temp delta39 = -5\n{ b16_has_gm(GrandHuntmastery) == 1:\n    ~ delta39 = 0\n}\n-> combat_temp("Vakovarian Brigands", 38, 38, 1, 6, 0, delta39, 3) ->\n'),
    ],
    42: [
        ('regex', '// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect154\\n\\+ \\[[^\\n]*?-> sect310\\n\\+ \\[[^\\n]*?-> sect70\\n',
         '// P1: GrandHuntmastery+Guardian+3 <=3->154 <=7->310 else->70 (boring silent)\n~ temp roll = roll_rnt()\n{ b16_has_gm(GrandHuntmastery) == 1 and b16_is_guardian() == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 3:\n    -> sect154\n- roll <= 7:\n    -> sect310\n- else:\n    -> sect70\n}\n'),
    ],
    48: [
        ('str', '// TODO(temp-mods)\n-> combat("Black Corvayl", 44, 52, 0, 0, 0) ->\n',
         '// P1: temp -10 first round (win->210)\n-> combat_temp("Black Corvayl", 44, 52, 0, 0, 0, -10, 1) ->\n'),
    ],
    52: [
        ('str', '// TODO(evade-rounds)\n-> combat("Lavas", 48, 42, 1, 6, 0) ->\n',
         '// P1: verified plain evade6 (win->3 evade->276)\n-> combat("Lavas", 48, 42, 1, 6, 0) ->\n'),
    ],
    54: [
        ('str', '// TODO(immunity)\n-> combat("Arch Druid Cadak", 50, 35, 0, 0, 1) ->\n',
         '// P1: immune MB+Psi (Kai-surge vulnerable; Kai-blast attack deferred P10) (win->298)\n~ b16_psi_immune = 1\n-> combat("Arch Druid Cadak", 50, 35, 0, 0, 1) ->\n'),
    ],
    64: [
        ('str', '// TODO(mech-gold)\n// TODO(mech-item)\n// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect8\n',
         '// TODO(mech-gold)\n// TODO(mech-item)\n// P1: pick(0=10)=gold given; gold/item payment deferred P2 (loud) ->8\n~ temp pick64 = roll_rnt()\n{ pick64 == 0:\n    ~ pick64 = 10\n}\n{""}**You pick {pick64}.**\n-> sect8\n'),
    ],
    69: [
        ('regex', '// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect271\\n\\+ \\[[^\\n]*?-> sect165\\n',
         '// P1: GrandHuntmastery+2 <=3->271 else->165 (boring silent)\n~ temp roll = roll_rnt()\n{ b16_has_gm(GrandHuntmastery) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 3:\n    -> sect271\n- else:\n    -> sect165\n}\n'),
    ],
    74: [
        ('regex', '// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect43\\n\\+ \\[[^\\n]*?-> sect258\\n',
         '// P1: Assimilance+3 GrandNexus+3 KaiAlchemy+2 <=9->43 else->258 (R1: GN/KA mods coded) (boring silent)\n~ temp roll = roll_rnt()\n{ b16_has_gm(Assimilance) == 1:\n    ~ roll = roll + 3\n}\n{ b16_has_gm(GrandNexus) == 1:\n    ~ roll = roll + 3\n}\n{ b16_has_gm(KaiAlchemy) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 9:\n    -> sect43\n- else:\n    -> sect258\n}\n'),
    ],
    86: [
        ('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
         '// P1: verified plain <=3->96 else->316 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()'),
    ],
    97: [
        ('str', '-> combat("Cheghath", 37, 40, 0, 0, 0) ->\n',
         '// P1: halve psychic bonuses incl Kai-blast scope (win->303)\n~ b16_kai_half = 1\n-> combat("Cheghath", 37, 40, 0, 0, 0) ->\n'),
    ],
    99: [
        ('str', '// TODO(temp-mods)\n// TODO(evade-rounds)\n-> combat("Vorndarol Jackals", 42, 38, 1, 4, 0) ->\n',
         '// P1: temp -5 whole unless GrandWeaponmastery+SunKnight evade4 (win->347 evade->222)\n~ temp delta99 = -5\n{ b16_has_gm(GrandWeaponmastery) == 1 and b16_is_sun_knight() == 1:\n    ~ delta99 = 0\n}\n-> combat_temp("Vorndarol Jackals", 42, 38, 1, 4, 0, delta99, 99) ->\n'),
    ],
    103: [
        ('str', '// TODO(temp-mods)\n-> combat("Vortexi", 44, 30, 0, 0, 0) ->\n',
         '// P1: rank-above-Guardian +2/level whole Somm restore5 (win->46)\n{ has_sommerswerd() == 1:\n    ~ temp somm_before103 = lw_end\n    ~ lw_end = lw_end + 5\n    { lw_end > lw_end_max:\n        ~ lw_end = lw_end_max\n    }\n    {""}**Sommerswerd restores {lw_end - somm_before103} END. (END: {lw_end}/{lw_end_max})**\n}\n~ temp delta103 = 0\n{ b16_gm_count() > 5:\n    ~ delta103 = (b16_gm_count() - 5) * 2\n}\n-> combat_temp("Vortexi", 44, 30, 0, 0, 0, delta103, 99) ->\n'),
    ],
    118: [
        ('str', '// TODO(temp-mods)\n-> combat("Vortexi", 49, 48, 0, 0, 0) ->\n',
         '// P1: rank-above-Guardian +2/level whole Somm restore5 (win->46)\n{ has_sommerswerd() == 1:\n    ~ temp somm_before118 = lw_end\n    ~ lw_end = lw_end + 5\n    { lw_end > lw_end_max:\n        ~ lw_end = lw_end_max\n    }\n    {""}**Sommerswerd restores {lw_end - somm_before118} END. (END: {lw_end}/{lw_end_max})**\n}\n~ temp delta118 = 0\n{ b16_gm_count() > 5:\n    ~ delta118 = (b16_gm_count() - 5) * 2\n}\n-> combat_temp("Vortexi", 49, 48, 0, 0, 0, delta118, 99) ->\n'),
    ],
    120: [
        ('regex', '// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect139\\n\\+ \\[[^\\n]*?-> sect328\\n',
         '// P1: GWM-Bow+5 <=6->139 else->328 (boring silent)\n~ temp roll = roll_rnt()\n{ b16_gwm_bow() == 1:\n    ~ roll = roll + 5\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 6:\n    -> sect139\n- else:\n    -> sect328\n}\n'),
    ],
    121: [
        ('str', '~ temp roll = roll_rnt()\n**You pick {roll}.**\n{roll <= 0:\n    -> sect265\n- else:\n    -> sect114\n}\n',
         '// P1: pick(0=10)=END lost then END<=20->265 else->114 (loud; unit_loop_skip)\n~ temp pick121 = roll_rnt()\n{ pick121 == 0:\n    ~ pick121 = 10\n}\n{""}**You pick {pick121}.**\n~ lw_end = lw_end - pick121\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{""}**Lost {pick121} END. (END: {lw_end})**\n{\n- lw_end <= 20:\n    -> sect265\n- else:\n    -> sect114\n}\n'),
    ],
    123: [
        ('str', '// TODO(immunity)\n-> combat("Arch Druid Cadak", 48, 32, 0, 0, 1) ->\n',
         '// P1: immune MB+Psi (Kai-surge vulnerable; Kai-blast attack deferred P10) (win->298)\n~ b16_psi_immune = 1\n-> combat("Arch Druid Cadak", 48, 32, 0, 0, 1) ->\n'),
    ],
    130: [
        ('str', '-> combat("Acolytes of Vashna", 45, 40, 0, 0, 0) ->\n',
         '// P1: verified plain (win->311)\n-> combat("Acolytes of Vashna", 45, 40, 0, 0, 0) ->\n'),
    ],
    131: [
        ('str', '// TODO(mech-item)\n// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect80\n',
         '// TODO(mech-item)\n// P1: pick(0=10)=END lost; weapon loss deferred P2 (loud) ->80\n~ temp pick131 = roll_rnt()\n{ pick131 == 0:\n    ~ pick131 = 10\n}\n{""}**You pick {pick131}.**\n~ lw_end = lw_end - pick131\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{""}**Lost {pick131} END. (END: {lw_end})**\n-> sect80\n'),
    ],
    132: [
        ('str', '-> combat("Cheghath", 37, 40, 0, 0, 0) ->\n',
         '// P1: halve psychic bonuses incl Kai-blast scope (win->303)\n~ b16_kai_half = 1\n-> combat("Cheghath", 37, 40, 0, 0, 0) ->\n'),
    ],
    135: [
        ('str', '// TODO(immunity)\n-> combat("Arch Druid Cadak", 50, 35, 0, 0, 1) ->\n',
         '// P1: immune MB+Psi (Kai-surge vulnerable; Kai-blast attack deferred P10) (win->298)\n~ b16_psi_immune = 1\n-> combat("Arch Druid Cadak", 50, 35, 0, 0, 1) ->\n'),
    ],
    140: [
        ('str', '-> combat("Acolytes of Vashna (in battle-frenzy)", 34, 40, 0, 0, 0) ->\n',
         '// P1: verified plain (win->325)\n-> combat("Acolytes of Vashna (in battle-frenzy)", 34, 40, 0, 0, 0) ->\n'),
    ],
    142: [
        ('str', '// TODO(temp-mods)\n-> combat("Vortexi", 46, 40, 0, 0, 0) ->\n',
         '// P1: rank-above-Guardian +2/level whole Somm restore5 (win->159)\n{ has_sommerswerd() == 1:\n    ~ temp somm_before142 = lw_end\n    ~ lw_end = lw_end + 5\n    { lw_end > lw_end_max:\n        ~ lw_end = lw_end_max\n    }\n    {""}**Sommerswerd restores {lw_end - somm_before142} END. (END: {lw_end}/{lw_end_max})**\n}\n~ temp delta142 = 0\n{ b16_gm_count() > 5:\n    ~ delta142 = (b16_gm_count() - 5) * 2\n}\n-> combat_temp("Vortexi", 46, 40, 0, 0, 0, delta142, 99) ->\n'),
    ],
    143: [
        ('regex', '// TODO\\(mech-item\\)\\n// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect322\\n\\+ \\[[^\\n]*?-> sect192\\n',
         '// TODO(mech-item)\n// P1: Kai-alchemy/Kai-screen/Assimilance cum +2ea <=4->322 else->192 (boring silent)\n~ temp roll = roll_rnt()\n{ b16_has_gm(KaiAlchemy) == 1:\n    ~ roll = roll + 2\n}\n{ b16_has_gm(KaiScreen) == 1:\n    ~ roll = roll + 2\n}\n{ b16_has_gm(Assimilance) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect322\n- else:\n    -> sect192\n}\n'),
    ],
    150: [
        ('regex', '// TODO\\(mech-item\\)\\n// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect322\\n\\+ \\[[^\\n]*?-> sect192\\n',
         '// TODO(mech-item)\n// P1: Kai-alchemy/Kai-screen/Assimilance cum +2ea <=4->322 else->192 (boring silent)\n~ temp roll = roll_rnt()\n{ b16_has_gm(KaiAlchemy) == 1:\n    ~ roll = roll + 2\n}\n{ b16_has_gm(KaiScreen) == 1:\n    ~ roll = roll + 2\n}\n{ b16_has_gm(Assimilance) == 1:\n    ~ roll = roll + 2\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect322\n- else:\n    -> sect192\n}\n'),
    ],
    152: [
        ('str', '-> combat("Zarthyn", 45, 50, 0, 0, 0) ->\n',
         '// P1: verified plain (win->90)\n-> combat("Zarthyn", 45, 50, 0, 0, 0) ->\n'),
    ],
    158: [
        ('str', '// TODO(evade-rounds)\n-> combat("Lavas", 44, 42, 1, 5, 0) ->\n',
         '// P1: verified plain evade5 (win->3 evade->276)\n-> combat("Lavas", 44, 42, 1, 5, 0) ->\n'),
    ],
    162: [
        ('regex', '// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect206\\n\\+ \\[[^\\n]*?-> sect305\\n\\+ \\[[^\\n]*?-> sect138\\n',
         '// P1: KaiSurge+4 KaiScreen+2 Assimilance+1 END>=18+1/<=17-1 <=3->206 <=8->305 else->138 (R1: KS/Assim mods coded) (boring silent)\n~ temp roll = roll_rnt()\n{ b16_has_gm(KaiSurge) == 1:\n    ~ roll = roll + 4\n}\n{ b16_has_gm(KaiScreen) == 1:\n    ~ roll = roll + 2\n}\n{ b16_has_gm(Assimilance) == 1:\n    ~ roll = roll + 1\n}\n{ lw_end >= 18:\n    ~ roll = roll + 1\n}\n{ lw_end <= 17:\n    ~ roll = roll - 1\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 3:\n    -> sect206\n- roll <= 8:\n    -> sect305\n- else:\n    -> sect138\n}\n'),
    ],
    171: [
        ('regex', '// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect334\\n\\+ \\[[^\\n]*?-> sect34\\n',
         '// P1: Assimilance+2 GrandPathsmanship+1 Telegnosis+1 rank-above-Defender+1/level <=5->334 else->34 (R1: GP/Tele/rank mods coded) (boring silent)\n~ temp roll = roll_rnt()\n{ b16_has_gm(Assimilance) == 1:\n    ~ roll = roll + 2\n}\n{ b16_has_gm(GrandPathsmanship) == 1:\n    ~ roll = roll + 1\n}\n{ b16_has_gm(Telegnosis) == 1:\n    ~ roll = roll + 1\n}\n~ temp gc171 = b16_gm_count()\n{ gc171 > 4:\n    ~ roll = roll + gc171 - 4\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect334\n- else:\n    -> sect34\n}\n'),
    ],
    177: [
        ('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
         '// P1: verified plain <=4->333 else->134 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()'),
    ],
    180: [
        ('str', '// TODO(mech-item)\n-> combat("Durncrag Scavengers", 42, 18, 0, 0, 0) ->\n',
         '// TODO(mech-item)\n// P1: verified plain (win->317)\n-> combat("Durncrag Scavengers", 42, 18, 0, 0, 0) ->\n'),
    ],
    186: [
        ('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
         '// P1: verified plain <=4->96 else->316 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()'),
    ],
    196: [
        ('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
         '// P1: verified plain <=6->190 else->116 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()'),
    ],
    198: [
        ('regex', '// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect48\\n\\+ \\[[^\\n]*?-> sect272\\n',
         '// P1: GWM-Bow+5 <=4->48 else->272 (boring silent)\n~ temp roll = roll_rnt()\n{ b16_gwm_bow() == 1:\n    ~ roll = roll + 5\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect48\n- else:\n    -> sect272\n}\n'),
    ],
    206: [
        ('str', '// TODO(temp-mods)\n-> combat("Vortexi", 44, 30, 0, 0, 0) ->\n',
         '// P1: pre-3 Deathstaff + rank-above-Guardian +2/level whole (win->46)\n~ lw_end = lw_end - 3\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{""}**Lost 3 END. (END: {lw_end})**\n~ temp delta206 = 0\n{ b16_gm_count() > 5:\n    ~ delta206 = (b16_gm_count() - 5) * 2\n}\n-> combat_temp("Vortexi", 44, 30, 0, 0, 0, delta206, 99) ->\n'),
    ],
    208: [
        ('str', '// TODO(temp-mods)\n// TODO(evade-rounds)\n-> combat("Vorndarol Jackals", 42, 38, 1, 4, 0) ->\n',
         '// P1: temp -5 whole unless GrandWeaponmastery+SunKnight evade4 (win->347 evade->222)\n~ temp delta208 = -5\n{ b16_has_gm(GrandWeaponmastery) == 1 and b16_is_sun_knight() == 1:\n    ~ delta208 = 0\n}\n-> combat_temp("Vorndarol Jackals", 42, 38, 1, 4, 0, delta208, 99) ->\n'),
    ],
    216: [
        ('str', '-> combat("Demoness Shamath (in the guise of Gnekasha the Worm-thrall)", 55, 42, 0, 0, 0) ->\n',
         '// P1: verified plain (win->148)\n-> combat("Demoness Shamath (in the guise of Gnekasha the Worm-thrall)", 55, 42, 0, 0, 0) ->\n'),
    ],
    229: [
        ('str', '// TODO(temp-mods)\n-> combat("Vortexi (weakened by psychic attack)", 40, 22, 0, 0, 0) ->\n',
         '// P1: rank-above-Guardian +2/level whole Somm restore5 (win->159)\n{ has_sommerswerd() == 1:\n    ~ temp somm_before229 = lw_end\n    ~ lw_end = lw_end + 5\n    { lw_end > lw_end_max:\n        ~ lw_end = lw_end_max\n    }\n    {""}**Sommerswerd restores {lw_end - somm_before229} END. (END: {lw_end}/{lw_end_max})**\n}\n~ temp delta229 = 0\n{ b16_gm_count() > 5:\n    ~ delta229 = (b16_gm_count() - 5) * 2\n}\n-> combat_temp("Vortexi (weakened by psychic attack)", 40, 22, 0, 0, 0, delta229, 99) ->\n'),
    ],
    232: [
        ('str', '// TODO(temp-mods)\n-> combat("Crypt Spawn", 43, 35, 0, 0, 0) ->\n',
         '// P1: temp -4 whole (win->79)\n-> combat_temp("Crypt Spawn", 43, 35, 0, 0, 0, -4, 99) ->\n'),
    ],
    237: [
        ('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
         '// P1: verified plain <=1->96 else->316 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()'),
    ],
    246: [
        ('regex', '// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect313\\n\\+ \\[[^\\n]*?-> sect350\\n',
         '// P1: END>=14+2/<=13-1 Kai-alchemy+SunKnight+5 <=4->313 else->350 (boring silent)\n~ temp roll = roll_rnt()\n{ lw_end >= 14:\n    ~ roll = roll + 2\n}\n{ lw_end <= 13:\n    ~ roll = roll - 1\n}\n{ b16_has_gm(KaiAlchemy) == 1 and b16_is_sun_knight() == 1:\n    ~ roll = roll + 5\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:\n    -> sect313\n- else:\n    -> sect350\n}\n'),
    ],
    254: [
        ('str', '// TODO(mech-item)\n-> combat("Zarthyn", 48, 50, 0, 0, 0) ->\n',
         '// TODO(mech-item)\n// P1: verified plain (win->90)\n-> combat("Zarthyn", 48, 50, 0, 0, 0) ->\n'),
    ],
    257: [
        ('str', '// TODO(temp-mods)\n-> combat("Black Corvayl", 46, 58, 0, 0, 0) ->\n',
         '// P1: temp -10 first round (win->210)\n-> combat_temp("Black Corvayl", 46, 58, 0, 0, 0, -10, 1) ->\n'),
    ],
    263: [
        ('regex', '// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect206\\n\\+ \\[[^\\n]*?-> sect305\\n\\+ \\[[^\\n]*?-> sect138\\n',
         '// P1: KaiSurge+4 KaiScreen+2 Assimilance+1 END>=18+1/<=17-1 <=3->206 <=8->305 else->138 (R1: KS/Assim mods coded) (boring silent)\n~ temp roll = roll_rnt()\n{ b16_has_gm(KaiSurge) == 1:\n    ~ roll = roll + 4\n}\n{ b16_has_gm(KaiScreen) == 1:\n    ~ roll = roll + 2\n}\n{ b16_has_gm(Assimilance) == 1:\n    ~ roll = roll + 1\n}\n{ lw_end >= 18:\n    ~ roll = roll + 1\n}\n{ lw_end <= 17:\n    ~ roll = roll - 1\n}\n// silent RNT (boring turn-to, no stakes text)\n{\n- roll <= 3:\n    -> sect206\n- roll <= 8:\n    -> sect305\n- else:\n    -> sect138\n}\n'),
    ],
    267: [
        ('str', '// TODO(immunity)\n-> combat("Arch Druid Cadak", 45, 32, 0, 0, 1) ->\n',
         '// P1: immune MB+Psi (Kai-surge vulnerable; Kai-blast attack deferred P10) (win->298)\n~ b16_psi_immune = 1\n-> combat("Arch Druid Cadak", 45, 32, 0, 0, 1) ->\n'),
    ],
    268: [
        ('str', '// TODO(evade-rounds)\n-> combat("Vakovarian Brigands", 38, 38, 1, 6, 0) ->\n',
         '// P1: verified plain evade6 (win->348 evade->59)\n-> combat("Vakovarian Brigands", 38, 38, 1, 6, 0) ->\n'),
    ],
    269: [
        ('regex', '// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect177\\n\\+ \\[[^\\n]*?-> sect129\\n',
         '// P1: rank-above-Guardian +1/level <=5->177 else->129 (boring silent)\n~ temp roll = roll_rnt()\n~ temp gc269 = b16_gm_count()\n{ gc269 > 5:\n    ~ roll = roll + gc269 - 5\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 5:\n    -> sect177\n- else:\n    -> sect129\n}\n'),
    ],
    282: [
        ('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
         '// P1: verified plain <=3->4 else->92 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()'),
    ],
    284: [
        ('str', '// TODO(temp-mods)\n-> combat("Vortexi", 49, 38, 0, 0, 0) ->\n',
         '// P1: rank-above-Guardian +2/level whole (win->46)\n~ temp delta284 = 0\n{ b16_gm_count() > 5:\n    ~ delta284 = (b16_gm_count() - 5) * 2\n}\n-> combat_temp("Vortexi", 49, 38, 0, 0, 0, delta284, 99) ->\n'),
    ],
    285: [
        ('regex', '// TODO\\(mech-item\\)\\n// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect87\\n\\+ \\[[^\\n]*?-> sect172\\n',
         '// TODO(mech-item)\n// P1: parity even->87 odd->172 (boring silent)\n~ temp roll = roll_rnt()\n// silent RNT (boring turn-to, no stakes text)\n{ roll % 2 == 0:\n    -> sect87\n- else:\n    -> sect172\n}\n'),
    ],
    290: [
        ('str', '// TODO(mech-gold)\n// TODO(mech-item)\n// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n// TODO(hand-rnt)\n-> sect147\n',
         '// TODO(mech-gold)\n// TODO(mech-item)\n// P1: pick ranges set gold left 2/3/5; gold coding deferred P2 (loud) ->147\n~ temp pick290 = roll_rnt()\n{""}**You pick {pick290}.**\n-> sect147\n'),
    ],
    296: [
        ('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
         '// P1: verified plain <=4->32 else->155 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()'),
    ],
    301: [
        ('regex', '// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect27\\n\\+ \\[[^\\n]*?-> sect251\\n',
         '// P1: GWM-Bow+5 <=6->27 else->251 (boring silent)\n~ temp roll = roll_rnt()\n{ b16_gwm_bow() == 1:\n    ~ roll = roll + 5\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 6:\n    -> sect27\n- else:\n    -> sect251\n}\n'),
    ],
    304: [
        ('str', '// TODO(evade-rounds)\n-> combat("Vakovarian brigands", 46, 56, 1, 6, 0) ->\n',
         '// P1: verified plain evade6 (win->188 evade->35)\n-> combat("Vakovarian brigands", 46, 56, 1, 6, 0) ->\n'),
    ],
    305: [
        ('str', '// TODO(temp-mods)\n-> combat("Vortexi", 40, 30, 0, 0, 0) ->\n',
         '// P1: pre-2 Deathstaff + rank-above-Guardian +2/level whole (win->46)\n~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{""}**Lost 2 END. (END: {lw_end})**\n~ temp delta305 = 0\n{ b16_gm_count() > 5:\n    ~ delta305 = (b16_gm_count() - 5) * 2\n}\n-> combat_temp("Vortexi", 40, 30, 0, 0, 0, delta305, 99) ->\n'),
    ],
    306: [
        ('str', '// TODO(temp-mods)\n-> combat("Black Corvayl", 38, 56, 0, 0, 0) ->\n',
         '// P1: temp -5 first round (win->210)\n-> combat_temp("Black Corvayl", 38, 56, 0, 0, 0, -5, 1) ->\n'),
    ],
    316: [
        ('regex', '// TODO\\(mech-item\\)\\n// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect245\\n\\+ \\[[^\\n]*?-> sect41\\n',
         '// TODO(mech-item)\n// P1: Assimilance+3 <=6->245 else->41 (boring silent)\n~ temp roll = roll_rnt()\n{ b16_has_gm(Assimilance) == 1:\n    ~ roll = roll + 3\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 6:\n    -> sect245\n- else:\n    -> sect41\n}\n'),
    ],
    321: [
        ('str', '// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect51\n',
         '// P1: pick(0=10)=END lost (loud) ->51\n~ temp pick321 = roll_rnt()\n{ pick321 == 0:\n    ~ pick321 = 10\n}\n{""}**You pick {pick321}.**\n~ lw_end = lw_end - pick321\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{""}**Lost {pick321} END. (END: {lw_end})**\n-> sect51\n'),
    ],
    330: [
        ('regex', '// TODO\\(mech-item\\)\\n// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect268\\n\\+ \\[[^\\n]*?-> sect167\\n',
         '// TODO(mech-item)\n// P1: pick(0=10)=arrows fired; pick>=arrows erase-all->268 else deduct->167 (loud; unit_loop_skip; bow entry gate P9)\n~ temp pick330 = roll_rnt()\n{ pick330 == 0:\n    ~ pick330 = 10\n}\n{""}**You pick {pick330}.**\n{ pick330 >= b16_arrows:\n    ~ b16_arrows = 0\n    {""}**Arrows spent: all gone.**\n    -> sect268\n- else:\n    ~ b16_arrows = b16_arrows - pick330\n    {""}**Arrows spent: {pick330} ({b16_arrows} left).**\n    -> sect167\n}\n'),
    ],
    331: [
        ('regex', '// TODO\\(hand-rnt\\)\\n\\+ \\[[^\\n]*?-> sect160\\n\\+ \\[[^\\n]*?-> sect181\\n',
         '// P1: Assimilance+3 GrandNexus+2 KaiAlchemy+1 <=8->160 else->181 (R1: GN/KA mods coded) (boring silent)\n~ temp roll = roll_rnt()\n{ b16_has_gm(Assimilance) == 1:\n    ~ roll = roll + 3\n}\n{ b16_has_gm(GrandNexus) == 1:\n    ~ roll = roll + 2\n}\n{ b16_has_gm(KaiAlchemy) == 1:\n    ~ roll = roll + 1\n}\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 8:\n    -> sect160\n- else:\n    -> sect181\n}\n'),
    ],
    334: [
        ('str', '// TODO(immunity)\n// TODO(mech-item)\n// TODO(evade-rounds)\n-> combat("Shamath Automatons", 38, 60, 1, 4, 0) ->\n',
         '// TODO(mech-item)\n// P1: immune all psychic except Kai-blast (Kai-blast deferred P10) evade4 (win->240 evade->153)\n~ b16_psi_immune = 1\n~ b16_kai_immune = 1\n-> combat("Shamath Automatons", 38, 60, 1, 4, 0) ->\n'),
    ],
    336: [
        ('str', '// TODO(temp-mods)\n-> combat("Black Corvayl", 46, 58, 0, 0, 0) ->\n',
         '// P1: temp -10 first round (win->210)\n-> combat_temp("Black Corvayl", 46, 58, 0, 0, 0, -10, 1) ->\n'),
    ],
    337: [
        ('str', '// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()',
         '// P1: verified plain <=1->182 else->241 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n~ temp roll = roll_rnt()'),
    ],
    341: [
        ('str', '~ temp roll = roll_rnt()\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:',
         '~ temp roll = roll_rnt()\n~ temp gc341 = b16_gm_count()\n{ b16_has_gm(GrandHuntmastery) == 1 and gc341 > 5:\n    ~ roll = roll + gc341 - 5\n}\n// P1: GrandHuntmastery +1/level above Guardian <=4->307 else->256 (boring silent)\n// silent RNT (boring turn-to, no stakes text)\n{roll <= 4:'),
    ],
    345: [
        ('str', '// TODO(temp-mods)\n// TODO(mech-item)\n-> combat("Acolytes of Vashna", 40, 45, 0, 0, 0) ->\n',
         '// TODO(mech-item)\n// P1: Deathstaff election +10 whole WM/GWM-suppressed win-using->26; plain win-without->324 (R1: Use leg possession-gated; fn17 GWM Quarterstaff/Spear alternative +5 via delta345=15 possession-gated R2: held Quarterstaff, or held Spear/MagicSpear, mirroring b16_gwm_has_melee)\n+ { b16_has_deathstaff == 1 } [Use the Deathstaff.] **Use the Deathstaff.** ->\n    ~ b16_deathstaff_active = 1\n    ~ temp delta345 = 10\n    { b16_has_gm(GrandWeaponmastery) == 1 and b16_gwm ? GWM_Quarterstaff and weapons ? Quarterstaff:\n        ~ delta345 = 15\n    }\n    { b16_has_gm(GrandWeaponmastery) == 1 and b16_gwm ? GWM_Spear and (weapons ? Spear or special ? MagicSpear):\n        ~ delta345 = 15\n    }\n    -> combat_temp("Acolytes of Vashna", 40, 45, 0, 0, 0, delta345, 99) ->\n    { combat_result == "dead":\n        -> game_over\n    }\n    -> sect26\n+ [Do not use the Deathstaff.] **Do not use the Deathstaff.** ->\n    -> combat("Acolytes of Vashna", 40, 45, 0, 0, 0) ->\n    { combat_result == "dead":\n        -> game_over\n    }\n    -> sect324\n'),
        ('regex', '\\{\\n- combat_result == \\"dead\\":\\n\\s*-> game_over\\n\\}\\n\\+ \\[[^\\n]*?-> sect26\\n\\+ \\[[^\\n]*?-> sect324\\n',
         ''),
    ],
}
def main():

    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 16 first")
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
