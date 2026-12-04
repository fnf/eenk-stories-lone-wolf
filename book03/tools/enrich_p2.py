#!/usr/bin/env python3
"""P2 combat/RNT enrichment for Book 3 draft (idempotent, stdlib only).

Applies hand-verified combat/RNT mechanics on top of the auto-draft:
Baknar-oil flag, Javek venom saves, Fenor ally dot, timed/capped routing,
Sword gates, RNT OR-modifiers/END-modifiers/wager/0=10. This script contains
only section numbers, stat numbers and Ink code templates. No book sentences
are embedded. Match patterns avoid prose (regex for generated labels).

Workflow (draft is regenerable, enrich is deterministic from draft):
    python tools/draft_book03.py
    python tools/p2_toolkit_patch.py
    python tools/enrich_p2.py
    <inklecate> build/full/book03_full.ink

Idempotent: knots already containing a `// P2:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.

Requires toolkit.ink P2 extensions (baknar_oil, combat_javek,
combat_ally, combat_capped_carry) before inklecate.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK03 = HERE.parent
FULL = BOOK03 / "build" / "full"


MARKER = "// P2:"

# Each op: ("str", old, new) exact-once, or ("regex", pattern, repl) once.
# New text carries a `// P2:` marker comment (mechanics note, no prose).
PATCHES = {
    8: [("regex",
         r"// TODO\(mech-item\)\n-> sect325\n",
         '// TODO(mech-item)\n'
         '// P2: Baknar-oil smear sets flag (gates 27/96/129/150/70/151)\n'
         '~ baknar_oil = 1\n'
         '-> sect325\n')],
    27: [("str",
          '~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}',
          '// P2: Baknar-oil negates cold -2 (unconditional draft overcharged)\n'
          '{ baknar_oil == 0:\n'
          '    ~ lw_end = lw_end - 2\n'
          '    ~ check_death()\n'
          '    {lw_dead:\n'
          '        -> game_over\n'
          '    }\n'
          '}')],
    29: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[\S[^\n]*?-> sect43\n\+ \{has_disc\(MindOverMatter\)\} [^\n]*?-> sect121\n\+ \[[^\n]*?-> sect226\n\+ \[[^\n]*?-> sect266\n\+ \[[^\n]*?-> sect312\n",
          # Silent-boring RNT (Dec 4): gated keeps Sword/MoM gates, boring
          # plain 0/1-4/5-9 silent (no You-pick, roll + diverts only).
          '// P2: Sword->43 + MoM->121 priority, else RNT 0->312/1-4->226/5-9->266 (boring silent)\n'
          '{ has_sommerswerd() == 1:\n'
          '    -> sect43\n'
          '}\n'
          '{ has_disc(MindOverMatter):\n'
          '    -> sect121\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{ roll == 0:\n'
          '    -> sect312\n'
          '}\n'
          '{ roll <= 4:\n'
          '    -> sect226\n'
          '- else:\n'
          '    -> sect266\n'
          '}\n')],
    52: [("str",
          '// TODO(evade-deferred)',
          '// P2: evade-deferred verified (169 pre-combat evade / 265 fight, no combat() here)')],
    54: [("str",
          '{ has_disc(MindOverMatter):\n    ~ roll = roll + 3\n}',
          '{ has_disc(MindOverMatter) or has_disc(Mindblast):\n'
          '    ~ roll = roll + 3\n'
          '}'),
         ("str",
          '}\n// TODO(hand-rnt)',
          '}\n// P2: +3 if MoM OR Mindblast (single-disc draft under-buffed)')],
    70: [("regex",
          r"\+ \[[^\n]*?-> sect209\n\+ \[[^\n]*?-> sect339\n",
          '// P2: Baknar-oil flag routes 209/339 (free-choice draft leakable)\n'
          '{ baknar_oil == 1:\n'
          '    -> sect209\n'
          '- else:\n'
          '    -> sect339\n'
          '}\n')],
    83: [("str",
          '// TODO(immunity)\n-> combat("Ice Barbarian Mutants", 18, 24, 0, 0, 1) ->',
          '// P2: pre-cost -2 unless Mindshield, one-time before combat (win->313)\n'
          '{ not has_disc(Mindshield):\n'
          '    ~ lw_end = lw_end - 2\n'
          '    ~ check_death()\n'
          '    {lw_dead:\n'
          '        -> game_over\n'
          '    }\n'
          '}\n'
          '-> combat("Ice Barbarian Mutants", 18, 24, 0, 0, 1) ->')],
    86: [("str",
          '{ has_disc(Weaponskill):\n    ~ roll = roll + 3\n}',
          '// P2: +3 only with wielded-weapon WS (bonus>0 proxy)\n'
          '{ bonus_weaponskill() > 0:\n'
          '    ~ roll = roll + 3\n'
          '}')],
    88: [("str",
          '// TODO(immunity)\n// TODO(hand-rnt)\n'
          '-> combat("Javek", 15, 15, 0, 0, 1) ->\n'
          '~ end_section_healing(1)\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '}\n'
          'If you lose any ENDURANCE',
          '// P2: Javek venom (CRT loss->save 0-8 ignore / 9 death, K converts, win->269)\n'
          '-> combat_javek("Javek", 15, 15) ->\n'
          '~ end_section_healing(1)\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '}\n'
          'If you lose any ENDURANCE'),
         ("str",
          '~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect269',
          '-> sect269')],
    91: [("regex",
          r"// TODO\(mech-item\)\n-> sect134\n",
          '// TODO(mech-item)\n'
          '// P2: Baknar-oil smear sets flag (gates 27/96/129/150/70/151)\n'
          '~ baknar_oil = 1\n'
          '-> sect134\n')],
    96: [("str",
          # Silent-boring RNT (Dec 4): anchor on roll code only, preserve
          # following silent/You-pick line (no prose re-add, idempotent).
          # Boring 96 stays silent (draft emits // silent RNT...).
          '~ temp roll = roll_rnt() + 2\n',
          '~ temp roll = roll_rnt()\n'
          '{ baknar_oil == 1:\n'
          '    ~ roll = roll + 2\n'
          '}\n'),
         ("str",
          '}\n// TODO(hand-rnt)',
          '}\n// P2: +2 only if Baknar-oil smeared (unconditional draft over-buffed)')],
    99: [("str",
          '// TODO(immunity)\n-> combat("Helghast", 22, 30, 0, 0, 1) ->',
          '// P2: undead eloss x2 + Mindforce drain2/round unless Mindshield (win->230)\n'
          '~ double_eloss = 1\n'
          '-> combat_drain("Helghast", 22, 30, 0, 0, 1, 2) ->')],
    106: [("str",
           '// TODO(immunity)\n-> combat("Ice Barbarians", 19, 36, 1, 0, 1) ->',
           '// P2: immune_mb=1 verified (allow=1 floor=0 evaded->145 win->338)\n'
           '-> combat("Ice Barbarians", 19, 36, 1, 0, 1) ->')],
    108: [("str",
           '-> combat("Ice Barbarian", 16, 24, 0, 0, 0) ->',
           '// P2: evade after 1 round (allow=1 floor=1; north/south evade, win->282)\n'
           '-> combat("Ice Barbarian", 16, 24, 1, 1, 0) ->'),
          ("regex",
           r"\{\n- combat_result == \"dead\":\n    -> game_over\n\}\n"
           r"\+ \[[^\n]*?-> sect330\n\+ \[[^\n]*?-> sect198\n\+ \[[^\n]*?-> sect282\n",
           '{\n'
           '- combat_result == "dead":\n'
           '    -> game_over\n'
           '- combat_result == "evaded":\n'
           '    + [Head south.] **Head south.** -> sect330\n'
           '    + [Head north.] **Head north.** -> sect198\n'
           '}\n'
           '-> sect282\n')],
    129: [("str",
           '~ lw_end = lw_end - 3\n~ check_death()\n{lw_dead:\n    -> game_over\n}',
           '// P2: Baknar-oil negates cold -3 (unconditional draft overcharged)\n'
           '{ baknar_oil == 0:\n'
           '    ~ lw_end = lw_end - 3\n'
           '    ~ check_death()\n'
           '    {lw_dead:\n'
           '        -> game_over\n'
           '    }\n'
           '}')],
    137: [("str",
           '// TODO(temp-mods)\n// TODO(immunity)\n'
           '-> combat("Ice Barbarian + Doomwolf", 30, 30, 0, 0, 1) ->',
           '// P2: partial MB +1 only (imm=1 blocks +2, net +1; win->28)\n'
           '{ has_disc(Mindblast):\n'
           '    ~ lw_cs = lw_cs + 1\n'
           '}\n'
           '-> combat("Ice Barbarian + Doomwolf", 30, 30, 0, 0, 1) ->\n'
           '{ has_disc(Mindblast):\n'
           '    ~ lw_cs = lw_cs - 1\n'
           '}')],
    146: [("regex",
           r"// TODO\(hand-rnt\)\n\+ \[\S[^\n]*?-> sect43\n\+ \{has_disc\(MindOverMatter\)\} [^\n]*?-> sect121\n\+ \[[^\n]*?-> sect226\n\+ \[[^\n]*?-> sect266\n\+ \[[^\n]*?-> sect312\n",
           # Silent-boring RNT (Dec 4): gated keeps Sword/MoM gates, boring
           # plain 0/1-4/5-9 silent (no You-pick, roll + diverts only).
           '// P2: Sword->43 + MoM->121 priority, else RNT 0->312/1-4->226/5-9->266 (boring silent)\n'
           '{ has_sommerswerd() == 1:\n'
           '    -> sect43\n'
           '}\n'
           '{ has_disc(MindOverMatter):\n'
           '    -> sect121\n'
           '}\n'
           '~ temp roll = roll_rnt()\n'
           '// silent RNT (boring turn-to, no stakes text)\n'
           '{ roll == 0:\n'
           '    -> sect312\n'
           '}\n'
           '{ roll <= 4:\n'
           '    -> sect226\n'
           '- else:\n'
           '    -> sect266\n'
           '}\n')],
    149: [("str",
           '{ has_disc(SixthSense):\n    ~ roll = roll + 2\n}',
           '{ has_disc(Tracking) or has_disc(Hunting) or has_disc(SixthSense):\n'
           '    ~ roll = roll + 2\n'
           '}'),
          ("str",
           '}\n// TODO(hand-rnt)',
           '}\n// P2: +2 if Tracking OR Hunting OR SixthSense (single-disc under-buffed)')],
    150: [("str",
           '// TODO(nav-mech)\n~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}',
           '// TODO(nav-mech)\n'
           '// P2: Baknar-oil negates ice-blast -2 (unconditional draft overcharged)\n'
           '{ baknar_oil == 0:\n'
           '    ~ lw_end = lw_end - 2\n'
           '    ~ check_death()\n'
           '    {lw_dead:\n'
           '        -> game_over\n'
           '    }\n'
           '}'),
          ("regex",
           r"\+ \[[^\n]*?-> sect120\n\+ \[[^\n]*?-> sect310\n\+ \[[^\n]*?-> sect18\n\+ \[[^\n]*?-> sect211\n",
           '// P2: Sword->120 priority, else Firesphere->310/weapon->18/escape->211 gated\n'
           '{ has_sommerswerd() == 1:\n'
           '    -> sect120\n'
           '}\n'
           '+ {pack ? Firesphere or special ? Firesphere} [Use the Firesphere.] **Use the Firesphere.** -> sect310\n'
           '+ {LIST_COUNT(weapons) > 0 or has_sommerswerd() == 1} [Attack with a weapon.] **Attack with a weapon.** -> sect18\n'
           '+ [Escape into the archway.] **Escape into the archway.** -> sect211\n')],
    151: [("regex",
           r"\+ \[[^\n]*?-> sect209\n\+ \[[^\n]*?-> sect339\n",
           '// P2: Baknar-oil flag routes 209/339 (free-choice draft leakable)\n'
           '{ baknar_oil == 1:\n'
           '    -> sect209\n'
           '- else:\n'
           '    -> sect339\n'
           '}\n')],
    152: [("regex",
           r"// TODO\(mech-gold\)\n// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect319\n\+ \[[^\n]*?-> sect181\n",
           '// TODO(mech-gold)\n'
           '// P2: wager stake 1..min(gold,10), face 0=10, spend-then-compare ->319/181\n'
           '~ temp stake152 = 1\n'
           '{ gold < 1:\n'
           '    -> sect181\n'
           '}\n'
           '- (stake_loop152)\n'
           '{ stake152 > gold:\n'
           '    ~ stake152 = gold\n'
           '}\n'
           '{ stake152 > 10:\n'
           '    ~ stake152 = 10\n'
           '}\n'
           '{ stake152 < 1:\n'
           '    ~ stake152 = 1\n'
           '}\n'
           '**Gold {gold}. Stake {stake152}.**\n'
           '+ {stake152 > 1} [-1] **-1** ->\n'
           '    ~ stake152 = stake152 - 1\n'
           '    -> stake_loop152\n'
           '+ {stake152 < gold and stake152 < 10} [+1] **+1** ->\n'
           '    ~ stake152 = stake152 + 1\n'
           '    -> stake_loop152\n'
           '+ [Throw {stake152}] **Throw {stake152}** -> stake_spin152\n'
           '- (stake_spin152)\n'
           '~ temp face152 = roll_rnt()\n'
           '{ face152 == 0:\n'
           '    ~ face152 = 10\n'
           '}\n'
           '~ add_gold(0 - stake152)\n'
           '**You pick {face152} vs {stake152}.**\n'
           '{ face152 <= stake152:\n'
           '    -> sect319\n'
           '- else:\n'
           '    -> sect181\n'
           '}\n')],
    155: [("regex",
           r"// TODO\(mech-meal\)\n// TODO\(mech-item\)\n// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect248\n\+ \[[^\n]*?-> sect191\n",
           # Silent-boring RNT (Dec 4): END-mods kept (P16 loud), boring
           # plain ranges silent (no You-pick, roll + diverts only).
           '// TODO(mech-meal)\n'
           '// TODO(mech-item)\n'
           '// P2: END<10 -2 / END>20 +1, <=2->248 else->191 (meal defers to P3, boring silent)\n'
           '~ temp roll = roll_rnt()\n'
           '{ lw_end < 10:\n'
           '    ~ roll = roll - 2\n'
           '}\n'
           '{ lw_end > 20:\n'
           '    ~ roll = roll + 1\n'
           '}\n'
           '// silent RNT (boring turn-to, no stakes text)\n'
           '{ roll <= 2:\n'
           '    -> sect248\n'
           '- else:\n'
           '    -> sect191\n'
           '}\n')],
    158: [("str",
           '-> combat("Ice Barbarian Scout", 20, 28, 0, 0, 0) ->\n'
           '~ end_section_healing(1)\n'
           '~ check_death()\n'
           '{lw_dead:\n'
           '    -> game_over\n'
           '}\n'
           '{\n'
           '- combat_result == "dead":\n'
           '    -> game_over\n'
           '}',
           '// P2: single-round compare (LW-loss>foe->165 / foe>LW->271 / tie->337; K=999)\n'
           '~ combat_result = ""\n'
           '~ temp r1_cs = effective_cs(0)\n'
           '~ temp r1_ratio = r1_cs - 20\n'
           '~ last_ratio = r1_ratio\n'
           '~ temp r1_col = ratio_to_col(r1_ratio)\n'
           '~ temp r1_rnt = roll_rnt()\n'
           '~ last_rnt = r1_rnt\n'
           '~ temp r1_eloss = crt_enemy_loss(r1_col, r1_rnt)\n'
           '~ temp r1_lloss = crt_lw_loss(r1_col, r1_rnt)\n'
           '**Round 1: Scout (CS 20) vs you (CS {r1_cs}). Ratio {r1_ratio}, roll {r1_rnt}.**\n'
           '{\n'
           '- r1_lloss >= 999:\n'
           '    ~ lw_end = 0\n'
           '    ~ check_death()\n'
           '    -> game_over\n'
           '- r1_lloss > 0:\n'
           '    ~ lw_end = lw_end - r1_lloss\n'
           '    ~ check_death()\n'
           '    {lw_dead:\n'
           '        -> game_over\n'
           '    }\n'
           '}\n'
           '~ end_section_healing(0)\n'
           '{ r1_lloss > r1_eloss:\n'
           '    -> sect165\n'
           '}\n'
           '{ r1_eloss > r1_lloss:\n'
           '    -> sect271\n'
           '}\n'
           '-> sect337  // P2: tie falls through (0-0 included, K-vs-K impossible)'),
          ("regex",
           r"\+ \[[^\n]*?-> sect165\n\+ \[[^\n]*?-> sect271\n\+ \[[^\n]*?-> sect337\n",
           '')],
    161: [("str",
           '// TODO(immunity)\n-> combat("Ice Barbarian", 17, 29, 0, 0, 1) ->',
           '// P2: immune_mb=1 verified (no evade, win->210)\n'
           '-> combat("Ice Barbarian", 17, 29, 0, 0, 1) ->')],
    164: [("str",
           '-> combat("Akraa’Neonor", 23, 50, 0, 0, 0) ->',
           '// P2: undead eloss x2 iff Sword held; win<=5r->272 else residual->324\n'
           '{ has_sommerswerd() == 1:\n'
           '    ~ double_eloss = 1\n'
           '}\n'
           '-> combat_capped_carry("Akraa’Neonor", 23, 50, 0, 0, 0, 5) ->'),
          ("regex",
           r"\{\n- combat_result == \"dead\":\n    -> game_over\n\}\n"
           r"\+ \[[^\n]*?-> sect272\n\+ \[[^\n]*?-> sect324\n",
           '{\n'
           '- combat_result == "dead":\n'
           '    -> game_over\n'
           '- combat_result == "win":\n'
           '    -> sect272\n'
           '}\n'
           '{ has_sommerswerd() == 1:\n'
           '    ~ double_eloss = 1\n'
           '}\n'
           '-> combat("Akraa’Neonor", 23, capped_foe_end, 0, 0, 0) ->\n'
           '~ end_section_healing(0)\n'
           '~ check_death()\n'
           '{lw_dead:\n'
           '    -> game_over\n'
           '}\n'
           '{\n'
           '- combat_result == "dead":\n'
           '    -> game_over\n'
           '}\n'
           '-> sect324\n')],
    170: [("regex",
           r"\+ \[[^\n]*?-> sect304\n\+ \[[^\n]*?-> sect175\n",
           '// P2: Sword->304 else->175, gated on has_sommerswerd (no free death-dodge)\n'
           '{ has_sommerswerd() == 1:\n'
           '    -> sect304\n'
           '- else:\n'
           '    -> sect175\n'
           '}\n')],
    175: [("str",
           '// TODO(immunity)\n-> game_over',
           '// P2: flavor immunity (auto-death, no combat, no code)\n-> game_over')],
    180: [("str",
           '-> combat("Kalkoth", 11, 35, 0, 0, 0) ->',
           '// P2: Fenor ally -3 foe/round via combat_ally (flawless->129 else->70 kept)\n'
           '-> combat_ally("Kalkoth", 11, 35, 0, 0, 0, 3) ->')],
    200: [("str",
           '-> combat("Akraa’Neonor", 22, 50, 0, 0, 0) ->',
           '// P2: no double (source omits); win<=7r->272 else residual->324\n'
           '-> combat_capped_carry("Akraa’Neonor", 22, 50, 0, 0, 0, 7) ->'),
          ("regex",
           r"\{\n- combat_result == \"dead\":\n    -> game_over\n\}\n"
           r"\+ \[[^\n]*?-> sect272\n\+ \[[^\n]*?-> sect324\n",
           '{\n'
           '- combat_result == "dead":\n'
           '    -> game_over\n'
           '- combat_result == "win":\n'
           '    -> sect272\n'
           '}\n'
           '-> combat("Akraa’Neonor", 22, capped_foe_end, 0, 0, 0) ->\n'
           '~ end_section_healing(0)\n'
           '~ check_death()\n'
           '{lw_dead:\n'
           '    -> game_over\n'
           '}\n'
           '{\n'
           '- combat_result == "dead":\n'
           '    -> game_over\n'
           '}\n'
           '-> sect324\n')],
    208: [("str",
           '-> combat("Ice Barbarian", 17, 30, 0, 0, 0) ->',
           '// P2: timed win<=4r->4 else residual->81\n'
           '-> combat_capped_carry("Ice Barbarian", 17, 30, 0, 0, 0, 4) ->'),
          ("regex",
           r"\{\n- combat_result == \"dead\":\n    -> game_over\n\}\n"
           r"\+ \[[^\n]*?-> sect4\n\+ \[[^\n]*?-> sect81\n",
           '{\n'
           '- combat_result == "dead":\n'
           '    -> game_over\n'
           '- combat_result == "win":\n'
           '    -> sect4\n'
           '}\n'
           '-> combat("Ice Barbarian", 17, capped_foe_end, 0, 0, 0) ->\n'
           '~ end_section_healing(0)\n'
           '~ check_death()\n'
           '{lw_dead:\n'
           '    -> game_over\n'
           '}\n'
           '{\n'
           '- combat_result == "dead":\n'
           '    -> game_over\n'
           '}\n'
           '-> sect81\n')],
    211: [("regex",
           r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect95\n\+ \[[^\n]*?-> sect196\n",
           '// P2: END<10 -3, <=3->95 else->196\n'
           '~ temp roll = roll_rnt()\n'
           '{ lw_end < 10:\n'
           '    ~ roll = roll - 3\n'
           '}\n'
           '**You pick {roll}.**\n'
           '{ roll <= 3:\n'
           '    -> sect95\n'
           '- else:\n'
           '    -> sect196\n'
           '}\n')],
    241: [("str",
           '-> combat("Ice Barbarian", 18, 28, 0, 0, 0) ->',
           '// P2: ignore LW loss rounds 1-2 via combat_surprise (win->186)\n'
           '-> combat_surprise("Ice Barbarian", 18, 28, 0, 0, 0, 2) ->')],
    258: [("str",
           '// TODO(mech-gold)\n// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect63',
           '// TODO(mech-gold)\n'
           '// P2: face 0=10, -2 if Hunting/SixthSense, floor 0, END loss (bracelet P3)\n'
           '~ temp face258 = roll_rnt()\n'
           '{ face258 == 0:\n'
           '    ~ face258 = 10\n'
           '}\n'
           '{ has_disc(Hunting) or has_disc(SixthSense):\n'
           '    ~ face258 = face258 - 2\n'
           '}\n'
           '{ face258 < 0:\n'
           '    ~ face258 = 0\n'
           '}\n'
           '~ lw_end = lw_end - face258\n'
           '~ check_death()\n'
           '**Mind assault -{face258} (END {lw_end}).**\n'
           '{lw_dead:\n'
           '    -> game_over\n'
           '}\n'
           '-> sect63')],
    260: [("str",
           '// TODO(immunity)\n-> combat("Ice Barbarian", 17, 29, 0, 0, 1) ->',
           '// P2: immune_mb=1 + ignore LW loss rounds 1-2 via combat_surprise\n'
           '-> combat_surprise("Ice Barbarian", 17, 29, 0, 0, 1, 2) ->')],
    265: [("str",
           '// TODO(immunity)\n// TODO(mech-item)',
           '// P2: immune_mb=1 verified (no evade, win->3)\n// TODO(mech-item)')],
    272: [("regex",
           r"// TODO\(mech-item\)\n// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect213\n\+ \[[^\n]*?-> sect143\n\+ \[[^\n]*?-> sect58\n",
           # Silent-boring RNT (Dec 4): gated keeps Sword gate, boring
           # plain 0-3/4-9 silent (no You-pick, roll + diverts only).
           '// TODO(mech-item)\n'
           '// P2: Sword->213 else RNT 0-3->143/4-9->58 (boring silent)\n'
           '{ has_sommerswerd() == 1:\n'
           '    -> sect213\n'
           '}\n'
           '~ temp roll = roll_rnt()\n'
           '// silent RNT (boring turn-to, no stakes text)\n'
           '{ roll <= 3:\n'
           '    -> sect143\n'
           '- else:\n'
           '    -> sect58\n'
           '}\n')],
    284: [("regex",
           r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect94\n\+ \[[^\n]*?-> sect176\n",
           # Silent-boring RNT (Dec 4): Hunting/END-mods kept (P16 loud),
           # boring plain ranges silent (no You-pick, roll + diverts only).
           '// P2: Hunting +2 stacks with END<8 -2, <=3->94 else->176 (boring silent)\n'
           '~ temp roll = roll_rnt()\n'
           '{ has_disc(Hunting):\n'
           '    ~ roll = roll + 2\n'
           '}\n'
           '{ lw_end < 8:\n'
           '    ~ roll = roll - 2\n'
           '}\n'
           '// silent RNT (boring turn-to, no stakes text)\n'
           '{ roll <= 3:\n'
           '    -> sect94\n'
           '- else:\n'
           '    -> sect176\n'
           '}\n')],
    296: [("str",
           '-> combat("Ice Barbarians", 17, 30, 0, 0, 0) ->',
           '// P2: guards collapse after 3 rounds (win/timeout->173, dead ends)\n'
           '-> combat_capped("Ice Barbarians", 17, 30, 0, 0, 0, 3) ->'),
          ("str",
           '{\n- combat_result == "dead":\n    -> game_over\n}\n-> sect173',
           '{\n- combat_result == "dead":\n    -> game_over\n'
           '- combat_result == "win":\n'
           '    -> sect173\n'
           '- combat_result == "timeout":\n'
           '    -> sect173\n'
           '}')],
    304: [("str",
           '// TODO(immunity)\n-> combat("Helghast", 22, 30, 0, 0, 1) ->',
           '// P2: undead eloss x2 + Mindforce drain2/round unless Mindshield (win->20)\n'
           '~ double_eloss = 1\n'
           '-> combat_drain("Helghast", 22, 30, 0, 0, 1, 2) ->')],
    323: [("str",
           '{ has_disc(SixthSense):\n    ~ roll = roll + 3\n}',
           '{ has_disc(SixthSense) or has_disc(Tracking) or has_disc(Hunting):\n'
           '    ~ roll = roll + 3\n'
           '}'),
          ("str",
           '}\n// TODO(hand-rnt)',
           '}\n// P2: +3 if SixthSense OR Tracking OR Hunting (single-disc under-buffed)')],
    328: [("regex",
           r"\+ \[[^\n]*?-> sect99\n\+ \[[^\n]*?-> sect175\n",
           '// P2: Sword->99 else->175, gated on has_sommerswerd (no free death-dodge)\n'
           '{ has_sommerswerd() == 1:\n'
           '    -> sect99\n'
           '- else:\n'
           '    -> sect175\n'
           '}\n')],
    343: [("str",
           '// TODO(immunity)\n-> combat("Doomwolf 1", 15, 24, 0, 0, 1) ->',
           '// P2: only Barbarian immune (Doomwolves 1-3 imm 0, Barb stays 1)\n'
           '-> combat("Doomwolf 1", 15, 24, 0, 0, 0) ->'),
          ("str",
           '-> combat("Doomwolf 2", 14, 23, 0, 0, 1) ->',
           '-> combat("Doomwolf 2", 14, 23, 0, 0, 0) ->'),
          ("str",
           '-> combat("Doomwolf 3", 14, 20, 0, 0, 1) ->',
           '-> combat("Doomwolf 3", 14, 20, 0, 0, 0) ->')],
}


def main():
    errors = []
    patched, skipped = [], []
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft_book03.py first")
    if res is None:
        return 1
    patched, skipped = res
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p2: patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p2: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
