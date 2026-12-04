#!/usr/bin/env python3
"""P1 combat/RNT enrichment for Book 7 draft (idempotent, stdlib only).

Combat + RNT mechanics per triage (verified vs sect*.htm). Section numbers,
stat numbers and Ink code templates only. Match patterns avoid prose (regex
for generated labels, Ink code context + divert targets + TODO comments).

Requires book07/rules.ink P1 extensions (combat/capped/surprise/temp/
win_branch/rnt_trap, b7_effective_cs, b7_has_disc, Bow/psi/circle/flags)
before inklecate. Emitted Ink uses bare **bold**;
tools/fix_bold_cond.py guards it later in the pipeline.

Idempotent: knots already containing a `// P1:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). CHUNKS book-driven from book.json.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK07 = HERE.parent
FULL = BOOK07 / "build" / "full"
CHUNKS = book_paths(BOOK07).chunks

MARKER = "// P1:"

# Each op: ("str", old, new) exact-once, or ("regex", pattern, repl) once.
# New text carries a `// P1:` marker comment (mechanics note, no prose).
PATCHES = {
    8: [("str",
          '// TODO(immunity)\n-> combat("Hound of Death", 22, 40, 0, 0, 1) ->',
          '// P1: MB-only (immune_mb1, Psi live; win->194)\n'
          '-> combat("Hound of Death", 22, 40, 0, 0, 1) ->')],
    19: [("str",
          '// TODO(temp-mods)\n// TODO(evade-rounds)\n-> combat("Dhax", 25, 32, 1, 3, 0) ->',
          '// P1: -3 R1-2 unless Hunt (ev3->241 win->141)\n'
          '~ temp delta19 = -3\n'
          '{ b7_has_disc(Huntmastery):\n'
          '    ~ delta19 = 0\n'
          '}\n'
          '-> combat_temp("Dhax", 25, 32, 1, 3, 0, delta19, 2) ->')],
    26: [("str",
          '// TODO(hand-rnt)\n~ temp roll = roll_rnt() + 3\n**You pick {roll}.**\n-> sect151',
          '// P1: cost roll+3 WM-sword-2 (single->151)\n'
          '~ temp roll = roll_rnt() + 3\n'
          '{ b7_has_disc(Weaponmastery):\n'
          '    ~ roll = roll - 2\n'
          '}\n'
          '**You pick {roll}.**\n'
          '~ lw_end = lw_end - roll\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '-> sect151')],
    27: [("str",
          '// TODO(temp-mods)\n-> combat("Oudakon", 20, 29, 0, 0, 0) ->',
          '// P1: -3 R1-3 unless Hunt (Psi-screen->38 win->5)\n'
          '~ temp delta27 = -3\n'
          '{ b7_has_disc(Huntmastery):\n'
          '    ~ delta27 = 0\n'
          '}\n'
          '-> combat_temp("Oudakon", 20, 29, 0, 0, 0, delta27, 3) ->')],
    35: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect97\n\+ \[[^\n]*?-> sect246\n",
          '// P1: Primate+1 <=4->97 else->246 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b7_is_primate() == 1:\n'
          '    ~ roll = roll + 1\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 4:\n'
          '    -> sect97\n'
          '- else:\n'
          '    -> sect246\n'
          '}\n')],
    39: [("str",
          # Silent-boring RNT (Dec 4): anchor on roll code only, preserve
          # following silent/You-pick line (no prose re-add, idempotent).
          # Boring 39 stays silent (draft emits // silent RNT...).
          '~ temp roll = roll_rnt()\n',
          '// P1: verified plain <=4->344 else->58 (boring silent)\n'
          '~ temp roll = roll_rnt()\n')],
    40: [("str",
          '// TODO(mech-item)\n-> combat("Zahda Beastmen", 30, 39, 0, 0, 0) ->',
          '// TODO(mech-item)\n'
          '// P1: win_branch capped3 (<=3->248 slow->160)\n'
          '-> combat_win_branch("Zahda Beastmen", 30, 39, 0, 3) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect248\n\+ \[[^\n]*?-> sect160\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "win":\n'
          '    { b7_win_rounds <= 3:\n'
          '        -> sect248\n'
          '    - else:\n'
          '        -> sect160\n'
          '    }\n'
          '}\n')],
    45: [("str",
          '// TODO(temp-mods)\n// TODO(evade-rounds)\n-> combat("Flood of Giant Rats", 15, 80, 1, 3, 0) ->',
          '// P1: Light-circle +2 whole (ev3->336 win->283)\n'
          '~ temp delta45 = 0\n'
          '{ b7_has_disc(AnimalControl) and b7_has_disc(Curing):\n'
          '    ~ delta45 = 2\n'
          '}\n'
          '-> combat_temp("Flood of Giant Rats", 15, 80, 1, 3, 0, delta45, 99) ->')],
    50: [("str",
          '-> combat("Zahda Beastmen", 28, 35, 0, 0, 0) ->',
          '// P1: win_branch capped3 (<=3->248 slow->160)\n'
          '-> combat_win_branch("Zahda Beastmen", 28, 35, 0, 3) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect248\n\+ \[[^\n]*?-> sect160\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "win":\n'
          '    { b7_win_rounds <= 3:\n'
          '        -> sect248\n'
          '    - else:\n'
          '        -> sect160\n'
          '    }\n'
          '}\n')],
    55: [("regex",
          r"// TODO\(mech-gold\)\n// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect189\n\+ \[[^\n]*?-> sect62\n",
          '// TODO(mech-gold)\n'
          '// P1: Hunt/Div OR+3 <=2->189 else->62 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b7_has_disc(Huntmastery) or b7_has_disc(Divination):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 2:\n'
          '    -> sect189\n'
          '- else:\n'
          '    -> sect62\n'
          '}\n')],
    62: [("str",
          '-> combat("Throne-hall Guard", 14, 22, 0, 0, 0) ->',
          '// P1: verified (win->282)\n'
          '-> combat("Throne-hall Guard", 14, 22, 0, 0, 0) ->')],
    75: [("str",
          '// TODO(mech-item)\n-> combat("Zahda Beastmen", 30, 39, 0, 0, 0) ->',
          '// TODO(mech-item)\n'
          '// P1: win_branch capped3 (<=3->248 slow->160)\n'
          '-> combat_win_branch("Zahda Beastmen", 30, 39, 0, 3) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect248\n\+ \[[^\n]*?-> sect160\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "win":\n'
          '    { b7_win_rounds <= 3:\n'
          '        -> sect248\n'
          '    - else:\n'
          '        -> sect160\n'
          '    }\n'
          '}\n')],
    76: [("str",
          '-> combat("Lekhor", 16, 30, 0, 0, 0) ->',
          '// P1: no-Shield/2H + venom x3 (win->296)\n'
          '~ b7_no_shield = 1\n'
          '~ b7_no_2h = 1\n'
          '~ b7_venom_mult = 3\n'
          '-> combat("Lekhor", 16, 30, 0, 0, 0) ->')],
    78: [("str",
          '// TODO(immunity)\n-> combat("Hound of Death", 22, 40, 0, 0, 1) ->',
          '// P1: MB-only (immune_mb1, Psi live; win->341)\n'
          '-> combat("Hound of Death", 22, 40, 0, 0, 1) ->')],
    81: [("str",
          '-> combat("Throne-hall Guard", 14, 22, 0, 0, 0) ->',
          '// P1: verified (win->105)\n'
          '-> combat("Throne-hall Guard", 14, 22, 0, 0, 0) ->')],
    85: [("str",
          '// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect27',
          '// P1: cost roll+2 Hunt+Primate-2 (single->27)\n'
          '~ temp roll = roll_rnt() + 2\n'
          '{ b7_has_disc(Huntmastery) and b7_is_primate() == 1:\n'
          '    ~ roll = roll - 2\n'
          '}\n'
          '**You pick {roll}.**\n'
          '~ lw_end = lw_end - roll\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '-> sect27')],
    86: [("str",
          # Silent-boring RNT (Dec 4): anchor on roll code only, preserve
          # following silent/You-pick line (no prose re-add, idempotent).
          # Boring 86 stays silent (draft emits // silent RNT...).
          '~ temp roll = roll_rnt()\n',
          '// P1: verified plain <=4->109 else->278 (boring silent)\n'
          '~ temp roll = roll_rnt()\n')],
    93: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n// TODO(mech-item)\n-> combat("Trap-webs", 14, 34, 0, 0, 1) ->',
          '// TODO(mech-item)\n'
          '// P1: immune-both + -4 whole (win->131)\n'
          '~ b7_psi_immune = 1\n'
          '-> combat_temp("Trap-webs", 14, 34, 0, 0, 1, -4, 99) ->')],
    97: [("str",
          '// TODO(immunity)',
          '// P1: audit no-combat (Fireseeds->10 Sword->317 neither->331; immunity text, no combat call)')],
    116: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect77\n\+ \[[^\n]*?-> sect198\n\+ \[[^\n]*?-> sect235\n",
          '// P1: Hunt+3 <=2->77 <=6->198 else->235 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b7_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{\n'
          '- roll <= 2:\n'
          '    -> sect77\n'
          '- roll <= 6:\n'
          '    -> sect198\n'
          '- else:\n'
          '    -> sect235\n'
          '}\n')],
    118: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Lord Zahda", 23, 45, 0, 0, 1) ->',
          '// P1: Lorestone restore-to-full + Hunt+2 whole + MB-only (win->200)\n'
          '~ lw_end = lw_end_max\n'
          '**Restored to {lw_end}/{lw_end_max}.**\n'
          '~ temp delta118 = 0\n'
          '{ b7_has_disc(Huntmastery):\n'
          '    ~ delta118 = 2\n'
          '}\n'
          '-> combat_temp("Lord Zahda", 23, 45, 0, 0, 1, delta118, 99) ->')],
    126: [("str",
          '// TODO(immunity)\n-> combat("Flame-man", 14, 40, 0, 0, 1) ->',
          '// P1: MB-only + burn x2 unless Nexus (win->147)\n'
          '{ b7_has_disc(Nexus) == 0:\n'
          '    ~ b7_venom_mult = 2\n'
          '}\n'
          '-> combat("Flame-man", 14, 40, 0, 0, 1) ->')],
    128: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect77\n\+ \[[^\n]*?-> sect198\n\+ \[[^\n]*?-> sect235\n",
          '// P1: Hunt+3 <=1->77 <=6->198 else->235 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b7_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{\n'
          '- roll <= 1:\n'
          '    -> sect77\n'
          '- roll <= 6:\n'
          '    -> sect198\n'
          '- else:\n'
          '    -> sect235\n'
          '}\n')],
    129: [("regex",
          r"// TODO\(mech-item\)\n// TODO\(hand-rnt\)\n(\+ \[[^\n]*?-> sect83\n)(\+ \[[^\n]*?-> sect323\n)(\+ \[[^\n]*?-> sect201\n)",
          '// TODO(mech-item)\n'
          '// P1: Adgana take (1 dose, +6 first/+3 later, addiction RNT post-win in combat)\n'
          '+ [Take the Adgana leaves.] **Take the Adgana leaves.** ->\n'
          '    ~ b7_adgana_doses = 1\n'
          '    **Took Adgana leaves (1 dose).**\n'
          '    -> adgana_nav129\n'
          '+ [Leave the leaves.] **Leave the leaves.** -> adgana_nav129\n'
          '- (adgana_nav129)\n'
          '\\1\\2\\3')],
    142: [("str",
          '-> combat("Beastman Gaoler", 17, 22, 0, 0, 0) ->',
          '// P1: win_branch capped3 (<=3->238 slow->212)\n'
          '-> combat_win_branch("Beastman Gaoler", 17, 22, 0, 3) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect238\n\+ \[[^\n]*?-> sect212\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "win":\n'
          '    { b7_win_rounds <= 3:\n'
          '        -> sect238\n'
          '    - else:\n'
          '        -> sect212\n'
          '    }\n'
          '}\n')],
    148: [("str",
          # Silent-boring RNT (Dec 4): anchor on roll code only, preserve
          # following silent/You-pick line (no prose re-add, idempotent).
          # Boring 148 stays silent (draft emits // silent RNT...).
          '~ temp roll = roll_rnt()\n',
          '// P1: verified plain <=4->63 else->346 (boring silent)\n'
          '~ temp roll = roll_rnt()\n')],
    166: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect275\n\+ \[[^\n]*?-> sect222\n\+ \[[^\n]*?-> sect311\n",
          '// P1: Hunt+2 <=2->275 <=7->222 else->311 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b7_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{\n'
          '- roll <= 2:\n'
          '    -> sect275\n'
          '- roll <= 7:\n'
          '    -> sect222\n'
          '- else:\n'
          '    -> sect311\n'
          '}\n')],
    169: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect237\n\+ \[[^\n]*?-> sect326\n",
          '// P1: Hunt+3 <=4->237 else->326 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b7_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 4:\n'
          '    -> sect237\n'
          '- else:\n'
          '    -> sect326\n'
          '}\n')],
    174: [("str",
          '// TODO(immunity)\n-> combat("Lord Zahda (with power-staff)", 33, 45, 0, 0, 1) ->',
          '// P1: immune-both (win->149)\n'
          '~ b7_psi_immune = 1\n'
          '-> combat("Lord Zahda (with power-staff)", 33, 45, 0, 0, 1) ->')],
    175: [("str",
          # Silent-boring RNT (Dec 4): anchor on roll code only, preserve
          # following silent/You-pick line (no prose re-add, idempotent).
          # Boring 175 stays silent (draft emits // silent RNT...; Fired loud kept).
          '~ temp roll = roll_rnt()\n',
          '// P1: WM-Bow/Nexus else -3 (arrow attempt, <=5->19 else->314) (boring silent)\n'
          '~ temp fired175 = b7_use_arrow()\n'
          '{ fired175 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b7_arrows}.**\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '{ b7_bow_bonus() == 0 and b7_has_disc(Nexus) == 0:\n'
          '    ~ roll = roll - 3\n'
          '}\n')],
    178: [("str",
          '-> combat("Hactaraton Brood", 15, 28, 0, 0, 0) ->',
          '// P1: venom x2 unless Curing (Use-it->191 P2, win->346)\n'
          '{ b7_has_disc(Curing) == 0:\n'
          '    ~ b7_venom_mult = 2\n'
          '}\n'
          '-> combat("Hactaraton Brood", 15, 28, 0, 0, 0) ->')],
    185: [("str",
          # Silent-boring RNT (Dec 4): anchor on roll code only, preserve
          # following silent/You-pick line (no prose re-add, idempotent).
          # Boring 185 stays silent (draft emits // silent RNT...).
          '~ temp roll = roll_rnt()\n',
          '// P1: verified plain <=8->241 else->106 (boring silent)\n'
          '~ temp roll = roll_rnt()\n')],
    198: [("str",
          '// TODO(immunity)\n-> combat("Rahkos", 18, 30, 0, 0, 1) ->',
          '// P1: pre-2 + MB-only (win->22)\n'
          '~ lw_end = lw_end - 2\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '-> combat("Rahkos", 18, 30, 0, 0, 1) ->')],
    202: [("str",
          '// TODO(immunity)\n-> combat("Lord Zahda", 25, 45, 0, 0, 1) ->',
          '// P1: MB-only (win->149)\n'
          '-> combat("Lord Zahda", 25, 45, 0, 0, 1) ->')],
    206: [("str",
          '-> combat("Zahda Beastmen", 28, 35, 0, 0, 0) ->',
          '// P1: win_branch capped3 (<=3->17 slow->160)\n'
          '-> combat_win_branch("Zahda Beastmen", 28, 35, 0, 3) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect17\n\+ \[[^\n]*?-> sect160\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "win":\n'
          '    { b7_win_rounds <= 3:\n'
          '        -> sect17\n'
          '    - else:\n'
          '        -> sect160\n'
          '    }\n'
          '}\n')],
    212: [("str",
          '-> combat("Beastman Gaoler No. 1", 17, 23, 0, 0, 0) ->',
          '// P1: sequential x2 verified (win->80)\n'
          '-> combat("Beastman Gaoler No. 1", 17, 23, 0, 0, 0) ->'),
         ("str",
          '-> combat("Beastman Gaoler No. 2", 16, 21, 0, 0, 0) ->',
          '// P1: sequential 2nd verified\n'
          '-> combat("Beastman Gaoler No. 2", 16, 21, 0, 0, 0) ->')],
    214: [("str",
          '// TODO(temp-mods)\n-> combat("Tunnel Door", 19, 50, 0, 0, 0) ->',
          '// P1: RESISTANCE unarmed-4 unless Nexus + immune-both + ev-any (ev->277 win->114)\n'
          '{ b7_has_disc(Nexus) == 0:\n'
          '    ~ b7_force_unarmed = 1\n'
          '}\n'
          '~ b7_psi_immune = 1\n'
          '-> combat("Tunnel Door", 19, 50, 1, 0, 1) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect277\n\+ \[[^\n]*?-> sect114\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "evaded":\n'
          '    -> sect277\n'
          '}\n'
          '-> sect114\n')],
    219: [("str",
          '// TODO(temp-mods)\n-> combat("Giant Hactaraton", 20, 45, 0, 0, 0) ->',
          '// P1: pre-6 + weapon-down -4 R1-2 + venom x2 unless Curing (win->21)\n'
          '~ lw_end = lw_end - 6\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '{ b7_has_disc(Curing) == 0:\n'
          '    ~ b7_venom_mult = 2\n'
          '}\n'
          '-> combat_temp("Giant Hactaraton", 20, 45, 0, 0, 0, -4, 2) ->')],
    221: [("regex",
          r"// TODO\(evade-rounds\)\n\+ \[[^\n]*?-> sect229\n\+ \[[^\n]*?-> sect70\n\+ \[[^\n]*?-> sect271\n",
          '// P1: Zagothal 29/28 + Invis free-evade (fight ev2->229 win->271; Invis->70; Bow N/A melee)\n'
          '+ { b7_has_disc(Invisibility) } [Evade without fighting.] **Evade without fighting.** -> sect70\n'
          '-> combat("Zagothal", 29, 28, 1, 2, 0) ->\n'
          '~ end_section_healing(1)\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "evaded":\n'
          '    -> sect229\n'
          '}\n'
          '-> sect271\n')],
    225: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect196\n\+ \[[^\n]*?-> sect112\n",
          '// P1: WM-Bow+3 (arrow attempt, <=6->196 else->112) (boring silent)\n'
          '~ temp fired225 = b7_use_arrow()\n'
          '{ fired225 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b7_arrows}.**\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '~ roll = roll + b7_bow_bonus()\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 6:\n'
          '    -> sect196\n'
          '- else:\n'
          '    -> sect112\n'
          '}\n')],
    233: [("str",
          '-> combat("Oudagorg", 17, 17, 0, 0, 0) ->',
          '// P1: psi/MB double-enemy (win->209)\n'
          '{ b7_bonus_psi(0) > 0:\n'
          '    ~ b7_double_enemy = 1\n'
          '}\n'
          '-> combat("Oudagorg", 17, 17, 0, 0, 0) ->')],
    235: [("str",
          '// TODO(immunity)\n-> combat("Rahkos", 18, 30, 0, 0, 1) ->',
          '// P1: MB-only (win->22)\n'
          '-> combat("Rahkos", 18, 30, 0, 0, 1) ->')],
    241: [("str",
          '// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect277',
          '// P1: cost roll Curing-1 floor0 (single->277)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b7_has_disc(Curing):\n'
          '    ~ roll = roll - 1\n'
          '}\n'
          '**You pick {roll}.**\n'
          '{ roll > 0:\n'
          '    ~ lw_end = lw_end - roll\n'
          '    ~ check_death()\n'
          '}\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '-> sect277')],
    245: [("str",
          '// TODO(immunity)\n-> combat("Hound of Death", 22, 40, 0, 0, 1) ->',
          '// P1: MB-only (win->259)\n'
          '-> combat("Hound of Death", 22, 40, 0, 0, 1) ->')],
    249: [("str",
          '// TODO(evade-rounds)\n-> combat("Dhax", 27, 35, 1, 3, 0) ->',
          '// P1: ev-after-3 verified (ev->241 win->141)\n'
          '-> combat("Dhax", 27, 35, 1, 3, 0) ->')],
    253: [("str",
          '// TODO(mech-item)\n-> combat("Dhax", 20, 26, 1, 0, 0) ->',
          '// TODO(mech-item)\n'
          '// P1: ev-any verified (ev->277 win->141)\n'
          '-> combat("Dhax", 20, 26, 1, 0, 0) ->')],
    255: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect154\n\+ \[[^\n]*?-> sect208\n\+ \[[^\n]*?-> sect52\n",
          '// P1: END20+ +2 <=2->154 <=8->208 else->52 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ lw_end >= 20:\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{\n'
          '- roll <= 2:\n'
          '    -> sect154\n'
          '- roll <= 8:\n'
          '    -> sect208\n'
          '- else:\n'
          '    -> sect52\n'
          '}\n')],
    257: [("str",
          '// TODO(temp-mods)\n// TODO(evade-rounds)\n-> combat("Invisible Whipmaster", 24, 26, 1, 3, 0) ->',
          '// P1: pre-2 + -2 whole unless Hunt + wrap +1 (ev3->64 win->186; wrap VARs P2-wired)\n'
          '~ lw_end = lw_end - 2\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '~ temp delta257 = 0\n'
          '{ b7_has_disc(Huntmastery) == 0:\n'
          '    ~ delta257 = -2\n'
          '}\n'
          '{ b7_has_blanket == 1 or b7_has_robe == 1 or b7_has_towel == 1:\n'
          '    ~ delta257 = delta257 + 1\n'
          '}\n'
          '-> combat_temp("Invisible Whipmaster", 24, 26, 1, 3, 0, delta257, 99) ->')],
    266: [("regex",
          r"// TODO\(mech-item\)\n// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect75\n\+ \[[^\n]*?-> sect162\n",
          '// TODO(mech-item)\n'
          '// P1: WM-Bow+3 (arrow attempt, <=6->75 else->162) (boring silent)\n'
          '~ temp fired266 = b7_use_arrow()\n'
          '{ fired266 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b7_arrows}.**\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '~ roll = roll + b7_bow_bonus()\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 6:\n'
          '    -> sect75\n'
          '- else:\n'
          '    -> sect162\n'
          '}\n')],
    280: [("str",
          '-> combat("Giant Fist", 10, 42, 0, 0, 0) ->',
          '// P1: win_branch capped3 (<=3->291 slow->156)\n'
          '-> combat_win_branch("Giant Fist", 10, 42, 0, 3) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect291\n\+ \[[^\n]*?-> sect156\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "win":\n'
          '    { b7_win_rounds <= 3:\n'
          '        -> sect291\n'
          '    - else:\n'
          '        -> sect156\n'
          '    }\n'
          '}\n')],
    285: [("str",
          '-> combat("Vampire Bats", 19, 32, 0, 0, 0) ->',
          '// P1: venom x2 unless Curing (win->161)\n'
          '{ b7_has_disc(Curing) == 0:\n'
          '    ~ b7_venom_mult = 2\n'
          '}\n'
          '-> combat("Vampire Bats", 19, 32, 0, 0, 0) ->')],
    290: [("str",
          '-> combat("Beastman Gaoler", 17, 22, 0, 0, 0) ->',
          '// P1: ally double-enemy (win->220)\n'
          '~ b7_double_enemy = 1\n'
          '-> combat("Beastman Gaoler", 17, 22, 0, 0, 0) ->')],
    299: [("str",
          '-> combat("Dhax", 27, 35, 0, 0, 0) ->',
          '// P1: verified no-evade (win->339)\n'
          '-> combat("Dhax", 27, 35, 0, 0, 0) ->')],
    301: [("str",
          '// TODO(evade-rounds)\n-> combat("Giant Hactaraton", 22, 60, 1, 4, 0) ->',
          '// P1: ev-after-4 + venom x2 unless Curing (ev->91 win->21)\n'
          '{ b7_has_disc(Curing) == 0:\n'
          '    ~ b7_venom_mult = 2\n'
          '}\n'
          '-> combat("Giant Hactaraton", 22, 60, 1, 4, 0) ->')],
    314: [("str",
          '// TODO(mech-item)\n-> combat("Dhax", 20, 28, 1, 0, 0) ->',
          '// TODO(mech-item)\n'
          '// P1: ev-any verified (ev->277 win->141)\n'
          '-> combat("Dhax", 20, 28, 1, 0, 0) ->')],
    316: [("str",
          '-> combat("Zahda Beastmen", 30, 39, 0, 0, 0) ->',
          '// P1: win_branch capped3 (<=3->248 slow->160)\n'
          '-> combat_win_branch("Zahda Beastmen", 30, 39, 0, 3) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect248\n\+ \[[^\n]*?-> sect160\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "win":\n'
          '    { b7_win_rounds <= 3:\n'
          '        -> sect248\n'
          '    - else:\n'
          '        -> sect160\n'
          '    }\n'
          '}\n')],
    319: [("str",
          '-> combat("Zahda Beastmen", 28, 35, 0, 0, 0) ->',
          '// P1: verified (win->56)\n'
          '-> combat("Zahda Beastmen", 28, 35, 0, 0, 0) ->')],
    325: [("str",
          '// TODO(1-link-other)\n-> combat("Black Lakeweed", 10, 50, 0, 0, 0) ->',
          '// TODO(1-link-other)\n'
          '// P1: air-drain 2/round (win->158)\n'
          '~ b7_round_drain = 2\n'
          '-> combat("Black Lakeweed", 10, 50, 0, 0, 0) ->')],
    327: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect184\n\+ \[[^\n]*?-> sect4\n",
          '// P1: Primate+2 <=4->184 else->4 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b7_is_primate() == 1:\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 4:\n'
          '    -> sect184\n'
          '- else:\n'
          '    -> sect4\n'
          '}\n')],
    328: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect232\n\+ \[[^\n]*?-> sect67\n",
          '// P1: WM-Bow+3 Fire+1 (arrow attempt, <=4->232 else->67) (boring silent)\n'
          '~ temp fired328 = b7_use_arrow()\n'
          '{ fired328 == 1:\n'
          '    **Fired 1 Arrow. Arrows: {b7_arrows}.**\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '~ roll = roll + b7_bow_bonus()\n'
          '{ b7_has_disc(Weaponmastery) and b7_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 1\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 4:\n'
          '    -> sect232\n'
          '- else:\n'
          '    -> sect67\n'
          '}\n')],
    337: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect237\n\+ \[[^\n]*?-> sect188\n",
          '// P1: Hunt+3 <=4->237 else->188 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b7_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 4:\n'
          '    -> sect237\n'
          '- else:\n'
          '    -> sect188\n'
          '}\n')],
    343: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect69\n\+ \[[^\n]*?-> sect197\n",
          '// P1: Invis+3 <=7->69 else->197 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b7_has_disc(Invisibility):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 7:\n'
          '    -> sect69\n'
          '- else:\n'
          '    -> sect197\n'
          '}\n')],
}


def main():
    errors = []
    patched, skipped = [], []
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 07 first")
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
