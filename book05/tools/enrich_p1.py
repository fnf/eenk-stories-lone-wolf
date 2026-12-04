#!/usr/bin/env python3
"""P1 combat/RNT enrichment for Book 5 draft (idempotent, stdlib only).

Combat + RNT mechanics per triage (verified vs sect*.htm). Section numbers,
stat numbers and Ink code templates only. Match patterns avoid prose (regex
for generated labels, Ink code context + divert targets + TODO comments).

Requires book05/rules.ink P1 extensions (combat/capped/temp/surprise/
oneround/double/capped_parry/rnt_trap/capped_2evade, b5_effective_cs,
rank_*, b5_one_arm/b5_mb4/b5_fought_elix/b5_ignore2/b5_evade_target/
b5_entry_end/item stubs) before inklecate. Emitted Ink uses bare **bold**;
tools/fix_bold_cond.py guards it later in the pipeline.

Idempotent: knots already containing a `// P1:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). CHUNKS book-driven from book.json.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK05 = HERE.parent
FULL = BOOK05 / "build" / "full"
CHUNKS = book_paths(BOOK05).chunks

MARKER = "// P1:"

# Each op: ("str", old, new) exact-once, or ("regex", pattern, repl) once.
# New text carries a `// P1:` marker comment (mechanics note, no prose).
PATCHES = {
    4: [("str",
          '-> combat("Palace Gaoler", 14, 21, 0, 0, 0) ->',
          '// P1: parry-R1 + capped4 win<=4->165 timeout->180\n'
          '-> combat_capped_parry("Palace Gaoler", 14, 21, 0, 0, 0, 4) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n    -> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect165\n\+ \[[^\n]*?-> sect180\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "win":\n'
          '    -> sect165\n'
          '- combat_result == "timeout":\n'
          '    -> sect180\n'
          '}\n'
          '-> sect180\n')],
    11: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect167\n\+ \[[^\n]*?-> sect190\n",
          '// P1: Camo/Hunt-2 <=2->167 else->190 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ has_disc(Camouflage) or has_disc(Hunting):\n'
          '    ~ roll = roll - 2\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 2:\n'
          '    -> sect167\n'
          '- else:\n'
          '    -> sect190\n'
          '}\n')],
    12: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Bloodlug", 17, 11, 0, 0, 1) ->',
          '// P1: whole-2 + immune_mb=1 verified (win->95)\n'
          '~ lw_cs = lw_cs - 2\n'
          '-> combat("Bloodlug", 17, 11, 0, 0, 1) ->\n'
          '~ lw_cs = lw_cs + 2')],
    15: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect151\n\+ \[[^\n]*?-> sect175\n",
          '// P1: Guardian-1 <=7->151 else->175 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ rank_guardian_plus() == 1:\n'
          '    ~ roll = roll - 1\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 7:\n'
          '    -> sect151\n'
          '- else:\n'
          '    -> sect175\n'
          '}\n')],
    20: [("regex",
          r"\+ \[[^\n]*?-> sect142\n\+ \[[^\n]*?-> sect176\n\+ \[[^\n]*?-> sect125\n"
          r"\+ \[[^\n]*?-> sect82\n\+ \[[^\n]*?-> sect161\n",
          '// P1: 5-way Horseman 21/28 capped3 2-evade half-restore (ev1->142 ev2->176 win<=3->125 timeout->82 lose->161)\n'
          '~ b5_store_entry()\n'
          '-> combat_capped_2evade("Horseman", 21, 28, 0, 3) ->\n'
          '~ end_section_healing(1)\n'
          '~ check_death()\n'
          '{\n'
          '- combat_result == "dead":\n'
          '    -> sect161\n'
          '- combat_result == "win":\n'
          '    ~ b5_restore_half()\n'
          '    -> sect125\n'
          '- combat_result == "timeout":\n'
          '    -> sect82\n'
          '- combat_result == "evaded":\n'
          '    ~ b5_restore_half()\n'
          '    { b5_evade_target == 1:\n'
          '        -> sect142\n'
          '    }\n'
          '    -> sect176\n'
          '}\n')],
    23: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect77\n\+ \[[^\n]*?-> sect192\n"
          r"\+ \[[^\n]*?-> sect114\n",
          '// P1: pre-1 + one-arm-3 + Hunt+2 stack <=-1->77 <=6->192 else->114 (boring silent)\n'
          '~ lw_end = lw_end - 1\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '{ has_one_arm() == 1:\n'
          '    ~ roll = roll - 3\n'
          '}\n'
          '{ has_disc(Hunting):\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{\n'
          '- roll <= -1:\n'
          '    -> sect77\n'
          '- roll <= 6:\n'
          '    -> sect192\n'
          '- else:\n'
          '    -> sect114\n'
          '}\n')],
    46: [("str",
          '-> combat("Vestibule Guard 2", 14, 24, 0, 0, 0) ->',
          '// P1: verified (win->3)\n'
          '-> combat("Vestibule Guard 2", 14, 24, 0, 0, 0) ->')],
    48: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect34\n\+ \[[^\n]*?-> sect80\n",
          '// P1: Guardian+3 <=4->34 else->80 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ rank_guardian_plus() == 1:\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 4:\n'
          '    -> sect34\n'
          '- else:\n'
          '    -> sect80\n'
          '}\n')],
    49: [("regex",
          r"// TODO\(mech-item\)\n// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect106\n"
          r"\+ \[[^\n]*?-> sect189\n",
          '// TODO(mech-item)\n'
          '// P1: Hunt+1 + Savant+3 <=5->106 else->189 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ has_disc(Hunting):\n'
          '    ~ roll = roll + 1\n'
          '}\n'
          '{ rank_savant_plus() == 1:\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 5:\n'
          '    -> sect106\n'
          '- else:\n'
          '    -> sect189\n'
          '}\n')],
    57: [("str",
          '// TODO(temp-mods)\n// TODO(mech-item)\n-> combat("Elix", 17, 32, 0, 0, 0) ->',
          '// P1: +2 if b5_fought_elix (dead flag, win->2)\n'
          '// TODO(mech-item)\n'
          '{ b5_fought_elix == 1:\n'
          '    ~ lw_cs = lw_cs + 2\n'
          '}\n'
          '-> combat("Elix", 17, 32, 0, 0, 0) ->\n'
          '{ b5_fought_elix == 1:\n'
          '    ~ lw_cs = lw_cs - 2\n'
          '}\n'
          '~ b5_fought_elix = 1')],
    64: [("str",
          '// TODO(temp-mods)\n-> combat("Kwaraz", 20, 30, 0, 0, 0) ->',
          '// P1: MB+4 via b5_mb4 (win->177)\n'
          '~ b5_mb4 = 1\n'
          '-> combat("Kwaraz", 20, 30, 0, 0, 0) ->')],
    91: [("str",
          '// TODO(temp-mods)\n-> combat("Palace Gaoler", 14, 21, 0, 0, 0) ->',
          '// P1: whole-4 + capped4 win<=4->65 timeout->180\n'
          '~ lw_cs = lw_cs - 4\n'
          '-> combat_capped("Palace Gaoler", 14, 21, 0, 0, 0, 4) ->\n'
          '~ lw_cs = lw_cs + 4'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n    -> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect65\n\+ \[[^\n]*?-> sect180\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "win":\n'
          '    -> sect65\n'
          '- combat_result == "timeout":\n'
          '    -> sect180\n'
          '}\n'
          '-> sect180\n')],
    104: [("str",
          '// TODO(evade-deferred)',
          '// P1: evade-deferred verified (pre-combat choice 20/142/176, no combat() here)')],
    106: [("str",
          '// TODO(temp-mods)\n-> combat("Courier", 16, 23, 0, 0, 0) ->',
          '// P1: temp-2 first 3R (win->189)\n'
          '-> combat_temp("Courier", 16, 23, 0, 0, 0, -2, 3) ->')],
    110: [("str",
          '// TODO(temp-mods)\n-> combat("Kwaraz", 19, 30, 0, 0, 0) ->',
          '// P1: MB+4 via b5_mb4 (win->40)\n'
          '~ b5_mb4 = 1\n'
          '-> combat("Kwaraz", 19, 30, 0, 0, 0) ->')],
    118: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect89\n\+ \[[^\n]*?-> sect21\n",
          '// P1: Hunt+2 + Warmarn+1 <=3->89 else->21 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ has_disc(Hunting):\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '{ rank_warmarn_plus() == 1:\n'
          '    ~ roll = roll + 1\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 3:\n'
          '    -> sect89\n'
          '- else:\n'
          '    -> sect21\n'
          '}\n')],
    119: [("str",
          '-> combat("Palace Gate Guardians", 16, 30, 0, 0, 0) ->',
          '// P1: surprise free 3R (win->137)\n'
          '-> combat_surprise("Palace Gate Guardians", 16, 30, 0, 0, 0, 3) ->')],
    121: [("str",
          '// TODO(evade-deferred)',
          '// P1: evade-deferred verified (pre-combat choice 60/84, no combat() here)')],
    123: [("str",
          '-> combat("Sharnazim Underlord", 18, 28, 1, 0, 0) ->',
          '// P1: verified ev-any (ev->51 win->198)\n'
          '-> combat("Sharnazim Underlord", 18, 28, 1, 0, 0) ->')],
    125: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect50\n\+ \[[^\n]*?-> sect191\n",
          '// P1: Hunt+2 <=3->50 else->191 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ has_disc(Hunting):\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 3:\n'
          '    -> sect50\n'
          '- else:\n'
          '    -> sect191\n'
          '}\n')],
    127: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect159\n\+ \[[^\n]*?-> sect93\n",
          '// P1: RNT+10 vs effective CS <=CS->159 else -1->93\n'
          '~ temp roll = roll_rnt() + 10\n'
          '**You pick {roll}.**\n'
          '{ roll <= b5_effective_cs(0):\n'
          '    -> sect159\n'
          '- else:\n'
          '    ~ lw_end = lw_end - 1\n'
          '    ~ check_death()\n'
          '    {lw_dead:\n'
          '        -> game_over\n'
          '    }\n'
          '    -> sect93\n'
          '}\n')],
    135: [("str",
          '// TODO(temp-mods)\n// TODO(mech-item)\n-> combat("Sharnazim Warrior", 17, 22, 0, 0, 0) ->',
          '// P1: whole-2 + half-restore win->130 lose->161\n'
          '// TODO(mech-item)\n'
          '~ b5_store_entry()\n'
          '~ lw_cs = lw_cs - 2\n'
          '-> combat("Sharnazim Warrior", 17, 22, 0, 0, 0) ->\n'
          '~ lw_cs = lw_cs + 2'),
         ("regex",
          r"\{lw_dead:\n    -> game_over\n\}\n\{\n- combat_result == \"dead\":\n"
          r"    -> game_over\n\}\n\+ \[[^\n]*?-> sect161\n\+ \[[^\n]*?-> sect130\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> sect161\n'
          '- combat_result == "win":\n'
          '    ~ b5_restore_half()\n'
          '    -> sect130\n'
          '}\n'
          '-> sect130\n')],
    142: [("str",
          '// TODO(evade-deferred)',
          '// P1: evade-deferred verified (Animal->134 fight->12 evade->95, no combat() here)')],
    146: [("str",
          # Silent-boring RNT (Dec 4): anchor on roll code only, preserve
          # following silent/You-pick line (no prose re-add, idempotent).
          # Boring 146 stays silent (draft emits // silent RNT...).
          '~ temp roll = roll_rnt()\n',
          '// P1: +Camo/Hunt-2 <=2->44 else->190 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ has_disc(Camouflage) or has_disc(Hunting):\n'
          '    ~ roll = roll - 2\n'
          '}\n')],
    152: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect5\n\+ \[[^\n]*?-> sect38\n"
          r"\+ \[[^\n]*?-> sect87\n",
          '// P1: Hunt+2 + Savant+2 <=2->5 <=8->38 else->87 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ has_disc(Hunting):\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '{ rank_savant_plus() == 1:\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{\n'
          '- roll <= 2:\n'
          '    -> sect5\n'
          '- roll <= 8:\n'
          '    -> sect38\n'
          '- else:\n'
          '    -> sect87\n'
          '}\n')],
    159: [("str",
          '// TODO(temp-mods)\n-> combat("Armoury Guard", 16, 22, 0, 0, 0) ->',
          '// P1: pre-2 + temp-2/3R (win->52)\n'
          '~ lw_end = lw_end - 2\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '-> combat_temp("Armoury Guard", 16, 22, 0, 0, 0, -2, 3) ->')],
    161: [("str",
          '-> sect69',
          '// P1: revive (clear death + half-restore) ->69\n'
          '~ lw_dead = 0\n'
          '~ b5_restore_half()\n'
          '-> sect69')],
    162: [("str",
          '// TODO(immunity)\n// TODO(hand-rnt)\n-> combat("Steamspiders", 10, 35, 0, 0, 1) ->',
          '// P1: pre-1 + one-arm RNT-cost 0=10 else immune combat (win->114)\n'
          '~ lw_end = lw_end - 1\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '{ has_one_arm() == 1:\n'
          '    ~ temp roll162 = roll_rnt()\n'
          '    { roll162 == 0:\n'
          '        ~ roll162 = 10\n'
          '    }\n'
          '    **You pick {roll162}.**\n'
          '    ~ lw_end = lw_end - roll162\n'
          '    ~ check_death()\n'
          '    {lw_dead:\n'
          '        -> game_over\n'
          '    }\n'
          '    -> sect114\n'
          '}\n'
          '-> combat("Steamspiders", 10, 35, 0, 0, 1) ->'),
         ("str",
          '~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect114',
          '-> sect114')],
    168: [("str",
          '-> combat("Vestibule Guard", 15, 23, 0, 0, 0) ->',
          '// P1: capped3 win<=3->101 timeout->46\n'
          '-> combat_capped("Vestibule Guard", 15, 23, 0, 0, 0, 3) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n    -> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect101\n\+ \[[^\n]*?-> sect46\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "win":\n'
          '    -> sect101\n'
          '- combat_result == "timeout":\n'
          '    -> sect46\n'
          '}\n'
          '-> sect46\n')],
    177: [("str",
          '// TODO(evade-deferred)',
          '// P1: evade-deferred verified (pre-combat choice 60/43, no combat() here)')],
    178: [("str",
          '-> combat("Armoury Guard", 16, 22, 0, 0, 0) ->',
          '// P1: verified (win->52/140)\n'
          '-> combat("Armoury Guard", 16, 22, 0, 0, 0) ->')],
    180: [("str",
          '    { has_disc(SixthSense):\n        ~ roll = roll + 3\n    }',
          '    // P1: +Hunt OR (SS/Hunt +3 <=5->120 else->193, MB->45)\n'
          '    { has_disc(SixthSense) or has_disc(Hunting):\n'
          '        ~ roll = roll + 3\n'
          '    }'),
         ("str",
          '// TODO(hand-rnt)\n',
          '')],
    190: [("str",
          '// TODO(temp-mods)\n-> combat("Hammerfist the Armourer", 18, 30, 0, 0, 0) ->',
          '// P1: whole-2 (win->111)\n'
          '~ lw_cs = lw_cs - 2\n'
          '-> combat("Hammerfist the Armourer", 18, 30, 0, 0, 0) ->\n'
          '~ lw_cs = lw_cs + 2')],
    194: [("str",
          '// TODO(temp-mods)\n-> combat("Yas", 14, 28, 0, 0, 0) ->',
          '// P1: cond-3 unless Mindshield (win->35)\n'
          '{ not has_disc(Mindshield):\n'
          '    ~ lw_cs = lw_cs - 3\n'
          '}\n'
          '-> combat("Yas", 14, 28, 0, 0, 0) ->\n'
          '{ not has_disc(Mindshield):\n'
          '    ~ lw_cs = lw_cs + 3\n'
          '}')],
    201: [("str",
          '// TODO(evade-deferred)',
          '// P1: evade-deferred verified (pre-combat choice 273/285, no combat() here)')],
    223: [("str",
          '-> combat("Crypt Spawn", 24, 40, 0, 0, 0) ->',
          '// P1: verified (win->353)\n'
          '-> combat("Crypt Spawn", 24, 40, 0, 0, 0) ->')],
    224: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \{has_disc\(AnimalKinship\)\} \[[^\n]*?-> sect308\n"
          r"\+ \[An Onyx Medallion\.\] \*\*An Onyx Medallion\.\*\* -> sect319\n"
          r"\+ \[[^\n]*?-> sect287\n\+ \[[^\n]*?-> sect240\n"
          r"\+ \[[^\n]*?-> sect370\n\+ \[[^\n]*?-> sect257\n",
          '+ {has_disc(AnimalKinship)} [The Kai Discipline of Animal Kinship.] **The Kai Discipline of Animal Kinship.** -> sect308\n'
          '// P1: Animal->308 Onyx->319 + RNT Aspirant+2 8-11->287 4-7->240 1-3->370 0->257 (boring silent)\n'
          '+ {has_onyx_medallion() == 1} [An Onyx Medallion.] **An Onyx Medallion.** -> sect319\n'
          '~ temp roll = roll_rnt()\n'
          '{ rank_aspirant_plus() == 1:\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{\n'
          '- roll <= 0:\n'
          '    -> sect257\n'
          '- roll <= 3:\n'
          '    -> sect370\n'
          '- roll <= 7:\n'
          '    -> sect240\n'
          '- else:\n'
          '    -> sect287\n'
          '}\n')],
    226: [("regex",
          r"// TODO\(trailing\)\n// TODO\(evade-deferred\)\n"
          r"\+ \[Attack the guards\.\] \*\*Attack the guards\.\*\* -> sect334\n",
          '// P1: set b5_ignore2 on Attack->334 (surprise2) + trailing verified\n'
          '+ [Attack the guards.] **Attack the guards.** ->\n'
          '    ~ b5_ignore2 = 1\n'
          '    -> sect334\n')],
    231: [("str",
          '-> combat("Drakkarim", 18, 34, 0, 0, 0) ->',
          '// P1: verified (win->290)\n'
          '-> combat("Drakkarim", 18, 34, 0, 0, 0) ->')],
    239: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[A Tincture of Graveweed\.\] "
          r"\*\*A Tincture of Graveweed\.\*\* -> sect260\n"
          r"\+ \[[^\n]*?-> sect324\n\+ \[[^\n]*?-> sect303\n",
          '// P1: Tincture->260 + RNT AND(Hunt/Track/Camo)+2 + Guardian+3 <=4->324 else->303 (boring silent)\n'
          '+ {has_graveweed_tincture() == 1} [A Tincture of Graveweed.] **A Tincture of Graveweed.** -> sect260\n'
          '~ temp roll = roll_rnt()\n'
          '{ has_disc(Hunting) and has_disc(Tracking) and has_disc(Camouflage):\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '{ rank_guardian_plus() == 1:\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 4:\n'
          '    -> sect324\n'
          '- else:\n'
          '    -> sect303\n'
          '}\n')],
    240: [("str",
          '// TODO(1-link-other)\n-> combat("Itikar", 17, 30, 0, 0, 0) ->',
          '// P1: double eloss unconditional (win->217)\n'
          '-> combat_double("Itikar", 17, 30, 0, 0, 0) ->')],
    242: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect262\n\+ \[[^\n]*?-> sect378\n",
          '// P1: Camo+2 + MS+3 stack <=6->262 else->378 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ has_disc(Camouflage):\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '{ has_disc(Mindshield):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 6:\n'
          '    -> sect262\n'
          '- else:\n'
          '    -> sect378\n'
          '}\n')],
    244: [("str",
          '-> combat("Drakkarim Kraan-rider", 20, 28, 0, 0, 0) ->',
          '// P1: one-round eloss-vs-lloss 3-way (347/327/271)\n'
          '-> combat_oneround("Drakkarim Kraan-rider", 20, 28, 0) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n    -> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect347\n\+ \[[^\n]*?-> sect327\n\+ \[[^\n]*?-> sect271\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '}\n'
          '{ oneround_lloss > oneround_eloss:\n'
          '    -> sect347\n'
          '}\n'
          '{ oneround_eloss > oneround_lloss:\n'
          '    -> sect327\n'
          '}\n'
          '-> sect271\n')],
    251: [("str",
          '// TODO(1-link-other)',
          '// P1: 1-link verified (pre-6 ->316, lw_end already correct)')],
    253: [("str",
          '// TODO(temp-mods)\n-> combat("Dhorgaan", 20, 40, 0, 0, 0) ->',
          '// P1: +5 if JewelledMace (stub P1, win->335)\n'
          '{ has_jewelled_mace() == 1:\n'
          '    ~ lw_cs = lw_cs + 5\n'
          '}\n'
          '-> combat("Dhorgaan", 20, 40, 0, 0, 0) ->\n'
          '{ has_jewelled_mace() == 1:\n'
          '    ~ lw_cs = lw_cs - 5\n'
          '}')],
    273: [("str",
          '-> combat("Drakkarim", 18, 35, 1, 0, 0) ->',
          '// P1: pre-1 + ev-any verified (ev->238 win->345)\n'
          '~ lw_end = lw_end - 1\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '-> combat("Drakkarim", 18, 35, 1, 0, 0) ->')],
    280: [("str",
          '-> combat("Drakkar", 18, 25, 0, 0, 0) ->',
          '// P1: surprise free 1R (win->213)\n'
          '-> combat_surprise("Drakkar", 18, 25, 0, 0, 0, 1) ->')],
    282: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \{has_disc\(MindOverMatter\)\} "
          r"\[The Kai Discipline of Mind Over Matter\.\] "
          r"\*\*The Kai Discipline of Mind Over Matter\.\*\* -> sect295\n"
          r"\+ \[[^\n]*?-> sect357\n\+ \[[^\n]*?-> sect389\n\+ \[[^\n]*?-> sect236\n",
          '// P1: MoM->295 + RNT Hunt/Camo OR+2 + Warmarn+3 <=4->357 <=9->389 else->236 (boring silent)\n'
          '+ {has_disc(MindOverMatter)} [The Kai Discipline of Mind Over Matter.] **The Kai Discipline of Mind Over Matter.** -> sect295\n'
          '~ temp roll = roll_rnt()\n'
          '{ has_disc(Hunting) or has_disc(Camouflage):\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '{ rank_warmarn_plus() == 1:\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{\n'
          '- roll <= 4:\n'
          '    -> sect357\n'
          '- roll <= 9:\n'
          '    -> sect389\n'
          '- else:\n'
          '    -> sect236\n'
          '}\n')],
    299: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Vordak", 17, 25, 0, 0, 1) ->',
          '// P1: cond-2 unless MS + immune_mb=1 (win->203)\n'
          '{ not has_disc(Mindshield):\n'
          '    ~ lw_cs = lw_cs - 2\n'
          '}\n'
          '-> combat("Vordak", 17, 25, 0, 0, 1) ->\n'
          '{ not has_disc(Mindshield):\n'
          '    ~ lw_cs = lw_cs + 2\n'
          '}')],
    301: [("str",
          # Silent-boring RNT (Dec 4): anchor on roll code only, preserve
          # following silent/You-pick line (no prose re-add, idempotent).
          # Boring 301 stays silent (draft emits // silent RNT...).
          '~ temp roll = roll_rnt()\n',
          '// P1: Guardian-2 + Hunt-1 <=4->363 else->259 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ rank_guardian_plus() == 1:\n'
          '    ~ roll = roll - 2\n'
          '}\n'
          '{ has_disc(Hunting):\n'
          '    ~ roll = roll - 1\n'
          '}\n')],
    312: [("str",
          '{has_disc(SixthSense):\n    -> sect210',
          '// P1: +Hunt OR (Hunt/SS->210 else RNT)\n'
          '{has_disc(SixthSense) or has_disc(Hunting):\n'
          '    -> sect210')],
    316: [("str",
          '// TODO(temp-mods)\n-> combat("Drakkar", 18, 26, 0, 0, 0) ->',
          '// P1: temp-2 first 3R (win->333)\n'
          '-> combat_temp("Drakkar", 18, 26, 0, 0, 0, -2, 3) ->')],
    324: [("str",
          '-> combat("Drakkarim Sentry", 18, 25, 0, 0, 0) ->',
          '// P1: verified (win->395)\n'
          '-> combat("Drakkarim Sentry", 18, 25, 0, 0, 0) ->')],
    325: [("regex",
          r"// TODO\(mech-item\)\n// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect384\n"
          r"\+ \[[^\n]*?-> sect398\n",
          '// TODO(mech-item)\n'
          '// P1: WS+2 <=3->384 else->398 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ has_disc(Weaponskill):\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 3:\n'
          '    -> sect384\n'
          '- else:\n'
          '    -> sect398\n'
          '}\n')],
    330: [("str",
          '-> combat("Drakkar", 18, 23, 0, 0, 0) ->',
          '// P1: capped2 win<=2->243 timeout->394\n'
          '-> combat_capped("Drakkar", 18, 23, 0, 0, 0, 2) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n    -> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect243\n\+ \[[^\n]*?-> sect394\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "win":\n'
          '    -> sect243\n'
          '- combat_result == "timeout":\n'
          '    -> sect394\n'
          '}\n'
          '-> sect394\n')],
    334: [("str",
          '-> combat("Tower Guards", 17, 32, 0, 0, 0) ->',
          '// P1: ev-any + surprise2 if from226 (ev->209 win->310)\n'
          '~ temp free334 = b5_ignore2 * 2\n'
          '~ b5_ignore2 = 0\n'
          '-> combat_surprise("Tower Guards", 17, 32, 1, 0, 0, free334) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n    -> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect209\n\+ \[[^\n]*?-> sect310\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "evaded":\n'
          '    -> sect209\n'
          '}\n'
          '-> sect310\n')],
    353: [("str",
          '// TODO(temp-mods)\n-> combat("Darklord Haakon", 28, 45, 0, 0, 0) ->',
          '// P1: cond-2 unless Mindshield (win->400)\n'
          '{ not has_disc(Mindshield):\n'
          '    ~ lw_cs = lw_cs - 2\n'
          '}\n'
          '-> combat("Darklord Haakon", 28, 45, 0, 0, 0) ->\n'
          '{ not has_disc(Mindshield):\n'
          '    ~ lw_cs = lw_cs + 2\n'
          '}')],
    355: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Vordak", 17, 26, 0, 0, 1) ->',
          '// P1: cond-2 unless MS + immune + capped4 win<=4->249 timeout->304\n'
          '{ not has_disc(Mindshield):\n'
          '    ~ lw_cs = lw_cs - 2\n'
          '}\n'
          '-> combat_capped("Vordak", 17, 26, 0, 0, 1, 4) ->\n'
          '{ not has_disc(Mindshield):\n'
          '    ~ lw_cs = lw_cs + 2\n'
          '}'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n    -> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect249\n\+ \[[^\n]*?-> sect304\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "win":\n'
          '    -> sect249\n'
          '- combat_result == "timeout":\n'
          '    -> sect304\n'
          '}\n'
          '-> sect304\n')],
    357: [("str",
          '// TODO(temp-mods)\n-> combat("Platform Sentry", 15, 23, 0, 0, 0) ->',
          '// P1: whole-2 + RNT1 trap roll_rnt()->293 (win->207/224)\n'
          '~ lw_cs = lw_cs - 2\n'
          '-> combat_rnt_trap("Platform Sentry", 15, 23, 0, 0, 0, 1) ->\n'
          '~ lw_cs = lw_cs + 2'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n    -> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect293\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "trapped":\n'
          '    -> sect293\n'
          '}\n')],
    360: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect226\n\+ \[[^\n]*?-> sect297\n"
          r"\+ \[[^\n]*?-> sect334\n",
          '// P1: double-RNT R1 Hunt+1 vs R2 R2<R1->226 R2>R1->297 tie->334\n'
          '~ temp roll1 = roll_rnt()\n'
          '{ has_disc(Hunting):\n'
          '    ~ roll1 = roll1 + 1\n'
          '}\n'
          '~ temp roll2 = roll_rnt()\n'
          '**You pick {roll1} and {roll2}.**\n'
          '{ roll2 < roll1:\n'
          '    -> sect226\n'
          '}\n'
          '{ roll2 > roll1:\n'
          '    -> sect297\n'
          '}\n'
          '-> sect334\n')],
    361: [("str",
          '-> combat("Drakkar", 18, 25, 0, 0, 0) ->',
          '// P1: capped3 win<=3->288 timeout->382\n'
          '-> combat_capped("Drakkar", 18, 25, 0, 0, 0, 3) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n    -> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect288\n\+ \[[^\n]*?-> sect382\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "win":\n'
          '    -> sect288\n'
          '- combat_result == "timeout":\n'
          '    -> sect382\n'
          '}\n'
          '-> sect382\n')],
    369: [("str",
          '// TODO(1-link-other)',
          '// P1: 1-link verified (pre-6 ->253, lw_end already correct)')],
    370: [("str",
          '// TODO(1-link-other)\n-> combat("Itikar", 17, 30, 0, 0, 0) ->',
          '// P1: pre-3 + double eloss (win->217)\n'
          '~ lw_end = lw_end - 3\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '-> combat_double("Itikar", 17, 30, 0, 0, 0) ->')],
    372: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \{has_disc\(MindOverMatter\)\} "
          r"\[The Kai Discipline of Mind Over Matter\.\] "
          r"\*\*The Kai Discipline of Mind Over Matter\.\*\* -> sect269\n"
          r"\+ \[[^\n]*?-> sect366\n\+ \[[^\n]*?-> sect277\n",
          '// P1: pre-1 + MoM->269 + RNT Aspirant+2 <=3->366 else->277 (boring silent)\n'
          '~ lw_end = lw_end - 1\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '+ {has_disc(MindOverMatter)} [The Kai Discipline of Mind Over Matter.] **The Kai Discipline of Mind Over Matter.** -> sect269\n'
          '~ temp roll = roll_rnt()\n'
          '{ rank_aspirant_plus() == 1:\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 3:\n'
          '    -> sect366\n'
          '- else:\n'
          '    -> sect277\n'
          '}\n')],
    375: [("str",
          '// TODO(immunity)\n-> combat("Tower Guard", 17, 22, 0, 0, 1) ->',
          '// P1: immune_mb=1 verified (win->396)\n'
          '-> combat("Tower Guard", 17, 22, 0, 0, 1) ->')],
    379: [("str",
          '// TODO(1-link-other)',
          '// P1: 1-link verified (pre-6 ->223, lw_end already correct)')],
    385: [("str",
          '// TODO(mech-item)\n// TODO(1-link-other)',
          '// TODO(mech-item)\n'
          '// P1: 1-link verified (pre-12 ->316, lw_end already correct)')],
    387: [("str",
          '-> combat("Drakkarim", 17, 35, 0, 0, 0) ->',
          '// P1: mid-evade any (ev->205 win->341)\n'
          '-> combat("Drakkarim", 17, 35, 1, 0, 0) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n    -> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect205\n\+ \[[^\n]*?-> sect341\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "evaded":\n'
          '    -> sect205\n'
          '}\n'
          '-> sect341\n')],
    389: [("str",
          '-> combat("Sentry", 15, 23, 0, 0, 0) ->',
          '// P1: verified (win->207/224)\n'
          '-> combat("Sentry", 15, 23, 0, 0, 0) ->')],
    392: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect364\n\+ \[[^\n]*?-> sect218\n",
          '// P1: END<15-2 END>25+2 Savant+3 <7->364 else->218 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ lw_end < 15:\n'
          '    ~ roll = roll - 2\n'
          '}\n'
          '{ lw_end > 25:\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '{ rank_savant_plus() == 1:\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll < 7:\n'
          '    -> sect364\n'
          '- else:\n'
          '    -> sect218\n'
          '}\n')],
    393: [("str",
          '// TODO(temp-mods)\n-> combat("Drakkar", 16, 25, 1, 0, 0) ->',
          '// P1: pre-2 unless MS + temp-2/1R + ev-after-3 (ev->228 win->255)\n'
          '{ not has_disc(Mindshield):\n'
          '    ~ lw_end = lw_end - 2\n'
          '    ~ check_death()\n'
          '}\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '-> combat_temp("Drakkar", 16, 25, 1, 3, 0, -2, 1) ->')],
}


def main():
    errors = []
    patched, skipped = [], []
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 05 first")
    if res is None:
        return 1
    patched, skipped = res
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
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
