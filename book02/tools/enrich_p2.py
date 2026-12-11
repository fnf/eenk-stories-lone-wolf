#!/usr/bin/env python3
"""P2 combat enrichment for Book 2 draft (idempotent, stdlib only).

Applies hand-verified combat/RNT mechanics on top of the auto-draft:
undead double-eloss, Helghast drain, MagicSpear gates, R1 bonus,
unarmed/bare-handed wrappers, evade verification, hand-RNT gold calcs
+ Cartwheel/Portholes loops. This script contains only section numbers,
stat numbers and Ink code templates. No book sentences are embedded.
Match patterns avoid prose (regex for generated labels).

Workflow (draft is regenerable, enrich is deterministic from draft):
    python tools/draft_book02.py
    python tools/enrich_p2.py
    <inklecate> build/full/book02_full.ink

Idempotent: knots already containing a `// P2:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.

Requires toolkit.ink P2 extensions (double_eloss, combat_drain,
MagicSpear/Sommerswerd, got_238_token/cart_won) before inklecate.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK02 = HERE.parent
FULL = BOOK02 / "build" / "full"


MARKER = "// P2:"

# Each op: ("str", old, new) exact-once, or ("regex", pattern, repl) once.
# New text carries a `// P2:` marker comment (mechanics note, no prose).
PATCHES = {
    5: [("str",
           '// TODO(immunity)\n-> combat("Wounded Helghast", 22, 20, 0, 0, 1) ->',
           '// P2: immune_mb=1 verified; undead eloss x2 via flag (win->166, no evade)\n'
           '~ double_eloss = 1\n'
           '-> combat("Wounded Helghast", 22, 20, 0, 0, 1) ->')],
    7: [("str",
           '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Dorier + Ganon", 28, 30, 0, 0, 1) ->',
           '// P2: R1 +2 manual + residual combat (phase-2 rounds restart numbering)\n'
           '~ combat_result = ""\n'
           '~ temp foe_end_7 = 30\n'
           '~ temp r1_cs = effective_cs(1) + 2\n'
           '~ temp r1_ratio = r1_cs - 28\n'
           '~ last_ratio = r1_ratio\n'
           '~ temp r1_col = ratio_to_col(r1_ratio)\n'
           '~ temp r1_rnt = roll_rnt()\n'
           '~ last_rnt = r1_rnt\n'
           '~ temp r1_eloss = crt_enemy_loss(r1_col, r1_rnt)\n'
           '~ temp r1_lloss = crt_lw_loss(r1_col, r1_rnt)\n'
           '**Round 1: Dorier + Ganon (CS 28, END {foe_end_7}) vs you '
           '(CS {r1_cs}, END {lw_end}). Ratio {r1_ratio}, roll {r1_rnt}.**\n'
           '{\n'
           '- r1_eloss >= 999:\n'
           '    ~ foe_end_7 = 0\n'
           '- r1_eloss > 0:\n'
           '    ~ foe_end_7 = foe_end_7 - r1_eloss\n'
           '}\n'
           '{\n'
           '- r1_lloss >= 999:\n'
           '    ~ lw_end = 0\n'
           '    ~ check_death()\n'
           '- r1_lloss > 0:\n'
           '    ~ lw_end = lw_end - r1_lloss\n'
           '    ~ check_death()\n'
           '}\n'
           '{ foe_end_7 <= 0 and lw_dead == 0:\n'
           '    ~ combat_result = "win"\n'
           '}\n'
           '{ lw_dead == 1:\n'
           '    ~ combat_result = "dead"\n'
           '}\n'
           '{ combat_result == "dead":\n'
           '    -> game_over\n'
           '}\n'
           '{ combat_result == "":\n'
           '    -> combat("Dorier + Ganon", 28, foe_end_7, 0, 0, 1) ->\n'
           '}')],
    17: [("str",
           '// TODO(immunity)\n-> combat("Helghast", 22, 30, 0, 0, 1) ->',
           '// P2: pre-cost -5 + undead eloss x2 (immune_mb=1, win->166)\n'
           '~ lw_end = lw_end - 5\n'
           '~ check_death()\n'
           '{lw_dead:\n'
           '    -> game_over\n'
           '}\n'
           '~ double_eloss = 1\n'
           '-> combat("Helghast", 22, 30, 0, 0, 1) ->')],
    21: [("str",
           '// TODO(mech-gold)\n// TODO(mech-item)\n// TODO(hand-rnt)\n'
           '~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect314',
           '// TODO(mech-item)\n'
           '// P2: RNT 0=10 x3 win3-30 -1room ->314 (Dagger to P4)\n'
           '~ temp roll = roll_rnt()\n'
           '~ temp face21 = roll\n'
           '{ roll == 0:\n'
           '    ~ face21 = 10\n'
           '}\n'
           '~ temp win21 = face21 * 3\n'
           '~ add_gold(win21)\n'
           '~ add_gold(-1)\n'
           '**You pick {face21} (+{win21} -1).**\n'
           '-> sect314')],
    30: [("str",
           '// TODO(immunity)\n-> combat("Zombie Crew", 13, 16, 0, 0, 1) ->',
           '// P2: immune_mb=1 verified; undead eloss x2 via flag (win->258, no evade)\n'
           '~ double_eloss = 1\n'
           '-> combat("Zombie Crew", 13, 16, 0, 0, 1) ->')],
    57: [("str",
           '// TODO(mech-gold)\n// TODO(hand-rnt)\n'
           '~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect282',
           '// P2: RNT 0=10 loss1-10 floor-to-held ->282\n'
           '~ temp roll = roll_rnt()\n'
           '~ temp loss57 = roll\n'
           '{ roll == 0:\n'
           '    ~ loss57 = 10\n'
           '}\n'
           '{ loss57 > gold:\n'
           '    ~ loss57 = gold\n'
           '}\n'
           '~ add_gold(0 - loss57)\n'
           '**You pick {roll} (-{loss57}).**\n'
           '-> sect282')],
    59: [("regex",
           r"// TODO\(immunity\)\n// TODO\(evade-deferred\)\n\+ [^\n]*?-> sect332\n\+ [^\n]*?-> sect311",
           '// P2: gated on MagicSpear have->332 else->311, no free choice\n'
           '{ special ? MagicSpear:\n'
           '    -> sect332\n'
           '- else:\n'
           '    -> sect311\n'
           '}')],
    66: [("str",
           '// TODO(immunity)\n-> combat("Zombie Captain", 15, 15, 0, 0, 1) ->',
           '// P2: immune_mb=1 verified; undead eloss x2 via flag (win->218, no evade)\n'
           '~ double_eloss = 1\n'
           '-> combat("Zombie Captain", 15, 15, 0, 0, 1) ->')],
    106: [("str",
            '// TODO(immunity)\n// TODO(mech-item)\n// TODO(1-link-other)\n'
            '-> combat("Helghast", 22, 30, 0, 0, 1) ->',
            '// P2: pre-2 + Spear-only WS + drain2 (auto-wield, win->320)\n'
            '~ lw_end = lw_end - 2\n'
            '~ check_death()\n'
            '{lw_dead:\n'
            '    -> game_over\n'
            '}\n'
            '~ suppress_unarmed = 1\n'
            '{ has_disc(Weaponskill) and ws_weapon == Spear:\n'
            '    ~ lw_cs = lw_cs + 2\n'
            '}\n'
            '-> combat_drain("Helghast", 22, 30, 0, 0, 1, 2) ->\n'
            '{ has_disc(Weaponskill) and ws_weapon == Spear:\n'
            '    ~ lw_cs = lw_cs - 2\n'
            '}\n'
            '~ suppress_unarmed = 0'),
           ("regex", r"\n-> sect320\n", "\n~ special += MagicSpear\n-> sect320\n")],
    110: [("str",
            '// TODO(temp-mods)\n-> combat("Watchtower Guard", 15, 22, 1, 0, 0) ->',
            '// P2: unarmed -4 FP (toolkit auto when weapons empty); allow=1 floor=0 evaded->65 win->331 verified\n'
            '-> combat("Watchtower Guard", 15, 22, 1, 0, 0) ->')],
    116: [("str",
            '// TODO(mech-gold)\n// TODO(hand-rnt)\n'
            '~ temp roll = roll_rnt() + 5\n**You pick {roll}.**\n-> sect314',
            '// P2: RNT+5 win5-14 -1room ->314 (0=5, no 0=10)\n'
            '~ temp roll = roll_rnt() + 5\n'
            '~ add_gold(roll)\n'
            '~ add_gold(-1)\n'
            '**You pick {roll} (+{roll} -1).**\n'
            '-> sect314')],
    128: [("str",
            '-> combat("Zombie Crew", 13, 19, 0, 0, 0) ->',
            '// P2: undead eloss x2 via flag (immune_mb=0 MB-vulnerable, win->237)\n'
            '~ double_eloss = 1\n'
            '-> combat("Zombie Crew", 13, 19, 0, 0, 0) ->')],
    131: [("str",
            '// TODO(temp-mods)\n// TODO(mech-gold)\n'
            '-> combat("Street Thief Leader", 15, 23, 1, 0, 0) ->',
            '// P2: CS -4 bare-handed whole-chain 3 foes; manual+suppress (WS off no -8); re-assert after autoclear\n'
            '// TODO(mech-gold)\n'
            '~ suppress_unarmed = 1\n'
            '~ lw_cs = lw_cs - 4\n'
            '-> combat("Street Thief Leader", 15, 23, 1, 0, 0) ->'),
           ("str",
            '- combat_result == "evaded":\n    -> sect121\n}\n'
            '-> combat("Street Thief 1", 13, 21, 1, 0, 0) ->',
            '- combat_result == "evaded":\n'
            '    ~ lw_cs = lw_cs + 4\n'
            '    ~ suppress_unarmed = 0\n'
            '    -> sect121\n'
            '}\n'
            '~ suppress_unarmed = 1\n'
            '-> combat("Street Thief 1", 13, 21, 1, 0, 0) ->'),
           ("str",
            '- combat_result == "evaded":\n    -> sect121\n}\n'
            '-> combat("Street Thief 2", 13, 20, 1, 0, 0) ->',
            '- combat_result == "evaded":\n'
            '    ~ lw_cs = lw_cs + 4\n'
            '    ~ suppress_unarmed = 0\n'
            '    -> sect121\n'
            '}\n'
            '~ suppress_unarmed = 1\n'
            '-> combat("Street Thief 2", 13, 20, 1, 0, 0) ->'),
           ("str",
            '-> combat("Street Thief 2", 13, 20, 1, 0, 0) ->\n~ end_section_healing(1)',
            '-> combat("Street Thief 2", 13, 20, 1, 0, 0) ->\n'
            '~ lw_cs = lw_cs + 4\n'
            '~ suppress_unarmed = 0\n'
            '~ end_section_healing(1)')],
    157: [("str",
            '// TODO(temp-mods)\n-> combat("Watchtower Guard", 15, 22, 1, 0, 0) ->',
            '// P2: unarmed -4 FP (toolkit auto when weapons empty); allow=1 floor=0 evaded->65 win->331 verified\n'
            '-> combat("Watchtower Guard", 15, 22, 1, 0, 0) ->')],
    218: [("str",
            '// TODO(evade-deferred)',
            '// P2: evade-deferred verified (43 fight / 105 pre-combat evade, no combat() here)')],
    237: [("str",
            '// TODO(immunity)\n-> combat("Helghast", 23, 30, 0, 0, 1) ->',
            '// P2: immune_mb=1 verified; undead eloss x2 via flag (win->309, no evade)\n'
            '~ double_eloss = 1\n'
            '-> combat("Helghast", 23, 30, 0, 0, 1) ->')],
    238: [("regex",
            r"// TODO\(mech-gold\)\n// TODO\(mech-item\)\n// TODO\(hand-rnt\)\n\+ [^\n]*?-> sect169\n\+ [^\n]*?-> sect186",
            '// TODO(mech-item)\n'
            '// P2: Cartwheel loop exact+8x adj+5x else-stake cap40 token-once ->169/186\n'
            '~ temp stake238 = 1\n'
            '~ temp bet238 = 0\n'
            '~ temp spin238 = 0\n'
            '~ temp gain238 = 0\n'
            '~ temp diff238 = 0\n'
            '{ got_238_token == 0:\n'
            '    ~ got_238_token = 1\n'
            '    ~ add_gold(1)\n'
            '}\n'
            '{ gold == 0:\n'
            '    -> sect169\n'
            '}\n'
            '- (cart_loop238)\n'
            '{ gold <= 0:\n'
            '    -> sect169\n'
            '}\n'
            '{ cart_won >= 40:\n'
            '    -> sect186\n'
            '}\n'
            '{ stake238 > gold:\n'
            '    ~ stake238 = gold\n'
            '}\n'
            '{ stake238 < 1:\n'
            '    ~ stake238 = 1\n'
            '}\n'
            '**Gold {gold} Won {cart_won}/40 Stake {stake238} Bet {bet238}.**\n'
            '+ [Play] **Play** -> cart_stake238\n'
            '+ [Leave] **Leave** -> sect186\n'
            '- (cart_stake238)\n'
            '**Stake {stake238} / {gold}.**\n'
            '+ {stake238 > 1} [-1] **-1** ->\n'
            '    ~ stake238 = stake238 - 1\n'
            '    -> cart_stake238\n'
            '+ {stake238 < gold} [+1] **+1** ->\n'
            '    ~ stake238 = stake238 + 1\n'
            '    -> cart_stake238\n'
            '+ {stake238 < gold} [+5] **+5** ->\n'
            '    ~ stake238 = stake238 + 5\n'
            '    { stake238 > gold:\n'
            '        ~ stake238 = gold\n'
            '    }\n'
            '    -> cart_stake238\n'
            '+ {stake238 > 1} [-5] **-5** ->\n'
            '    ~ stake238 = stake238 - 5\n'
            '    { stake238 < 1:\n'
            '        ~ stake238 = 1\n'
            '    }\n'
            '    -> cart_stake238\n'
            '+ [Stake {stake238}] **Stake {stake238}** -> cart_bet238\n'
            '+ [Back] **Back** -> cart_loop238\n'
            '- (cart_bet238)\n'
            '**Bet {bet238}.**\n'
            '+ [0] **0** ->\n'
            '    ~ bet238 = 0\n'
            '    -> cart_spin238\n'
            '+ [1] **1** ->\n'
            '    ~ bet238 = 1\n'
            '    -> cart_spin238\n'
            '+ [2] **2** ->\n'
            '    ~ bet238 = 2\n'
            '    -> cart_spin238\n'
            '+ [3] **3** ->\n'
            '    ~ bet238 = 3\n'
            '    -> cart_spin238\n'
            '+ [4] **4** ->\n'
            '    ~ bet238 = 4\n'
            '    -> cart_spin238\n'
            '+ [5] **5** ->\n'
            '    ~ bet238 = 5\n'
            '    -> cart_spin238\n'
            '+ [6] **6** ->\n'
            '    ~ bet238 = 6\n'
            '    -> cart_spin238\n'
            '+ [7] **7** ->\n'
            '    ~ bet238 = 7\n'
            '    -> cart_spin238\n'
            '+ [8] **8** ->\n'
            '    ~ bet238 = 8\n'
            '    -> cart_spin238\n'
            '+ [9] **9** ->\n'
            '    ~ bet238 = 9\n'
            '    -> cart_spin238\n'
            '+ [Back] **Back** -> cart_stake238\n'
            '- (cart_spin238)\n'
            '~ spin238 = roll_rnt()\n'
            '~ last_rnt = spin238\n'
            '{ spin238 == bet238:\n'
            '    ~ gain238 = stake238 * 8\n'
            '    { cart_won + gain238 > 40:\n'
            '        ~ gain238 = 40 - cart_won\n'
            '    }\n'
            '    ~ cart_won = cart_won + gain238\n'
            '    ~ add_gold(gain238)\n'
            '    **Spin {spin238}: exact +{gain238}.**\n'
            '    -> cart_loop238\n'
            '- else:\n'
            '    ~ diff238 = bet238 - spin238\n'
            '    { diff238 == 1 or diff238 == -1 or diff238 == 9 or diff238 == -9:\n'
            '        ~ gain238 = stake238 * 5\n'
            '        { cart_won + gain238 > 40:\n'
            '            ~ gain238 = 40 - cart_won\n'
            '        }\n'
            '        ~ cart_won = cart_won + gain238\n'
            '        ~ add_gold(gain238)\n'
            '        **Spin {spin238}: adjacent +{gain238}.**\n'
            '        -> cart_loop238\n'
            '    - else:\n'
            '        ~ gain238 = stake238\n'
            '        ~ add_gold(0 - gain238)\n'
            '        **Spin {spin238}: lost -{gain238}.**\n'
            '        -> cart_loop238\n'
            '    }\n'
            '}')],
    254: [("str",
            '// TODO(evade-deferred)',
            '// P2: evade-deferred verified (344 SixthSense / 69 fight / 183 pre-combat evade, no combat() here)')],
    268: [("str",
            '// TODO(evade-rounds)\n-> combat("Harbour Thugs", 16, 25, 1, 2, 0) ->',
            '// P2: evade allow=1 floor=2 verified (evaded->125 win->333); as-one single foe no cap\n'
            '-> combat("Harbour Thugs", 16, 25, 1, 2, 0) ->')],
    270: [("str",
            '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Ganon + Dorier", 28, 30, 0, 0, 1) ->',
            '// P2: R1 +2 manual + residual combat (phase-2 rounds restart numbering)\n'
            '~ combat_result = ""\n'
            '~ temp foe_end_270 = 30\n'
            '~ temp r1_cs = effective_cs(1) + 2\n'
            '~ temp r1_ratio = r1_cs - 28\n'
            '~ last_ratio = r1_ratio\n'
            '~ temp r1_col = ratio_to_col(r1_ratio)\n'
            '~ temp r1_rnt = roll_rnt()\n'
            '~ last_rnt = r1_rnt\n'
            '~ temp r1_eloss = crt_enemy_loss(r1_col, r1_rnt)\n'
            '~ temp r1_lloss = crt_lw_loss(r1_col, r1_rnt)\n'
            '**Round 1: Ganon + Dorier (CS 28, END {foe_end_270}) vs you '
            '(CS {r1_cs}, END {lw_end}). Ratio {r1_ratio}, roll {r1_rnt}.**\n'
            '{\n'
            '- r1_eloss >= 999:\n'
            '    ~ foe_end_270 = 0\n'
            '- r1_eloss > 0:\n'
            '    ~ foe_end_270 = foe_end_270 - r1_eloss\n'
            '}\n'
            '{\n'
            '- r1_lloss >= 999:\n'
            '    ~ lw_end = 0\n'
            '    ~ check_death()\n'
            '- r1_lloss > 0:\n'
            '    ~ lw_end = lw_end - r1_lloss\n'
            '    ~ check_death()\n'
            '}\n'
            '{ foe_end_270 <= 0 and lw_dead == 0:\n'
            '    ~ combat_result = "win"\n'
            '}\n'
            '{ lw_dead == 1:\n'
            '    ~ combat_result = "dead"\n'
            '}\n'
            '{ combat_result == "dead":\n'
            '    -> game_over\n'
            '}\n'
            '{ combat_result == "":\n'
            '    -> combat("Ganon + Dorier", 28, foe_end_270, 0, 0, 1) ->\n'
            '}')],
    271: [("str",
            '// TODO(evade-deferred)',
            '// P2: evade-deferred verified (151 Camouflage / 157 fight / 65 pre-combat evade, no combat() here)')],
    298: [("str",
            '// TODO(temp-mods)\n-> combat("Street Thief Leader", 15, 23, 1, 0, 0) ->',
            '// P2: CS -4 bare-handed whole-chain 3 foes; manual+suppress (WS off no -8); re-assert after autoclear\n'
            '~ suppress_unarmed = 1\n'
            '~ lw_cs = lw_cs - 4\n'
            '-> combat("Street Thief Leader", 15, 23, 1, 0, 0) ->'),
           ("str",
            '- combat_result == "evaded":\n    -> sect121\n}\n'
            '-> combat("Street Thief 1", 13, 21, 1, 0, 0) ->',
            '- combat_result == "evaded":\n'
            '    ~ lw_cs = lw_cs + 4\n'
            '    ~ suppress_unarmed = 0\n'
            '    -> sect121\n'
            '}\n'
            '~ suppress_unarmed = 1\n'
            '-> combat("Street Thief 1", 13, 21, 1, 0, 0) ->'),
           ("str",
            '- combat_result == "evaded":\n    -> sect121\n}\n'
            '-> combat("Street Thief 2", 13, 20, 1, 0, 0) ->',
            '- combat_result == "evaded":\n'
            '    ~ lw_cs = lw_cs + 4\n'
            '    ~ suppress_unarmed = 0\n'
            '    -> sect121\n'
            '}\n'
            '~ suppress_unarmed = 1\n'
            '-> combat("Street Thief 2", 13, 20, 1, 0, 0) ->'),
           ("str",
            '-> combat("Street Thief 2", 13, 20, 1, 0, 0) ->\n~ end_section_healing(1)',
            '-> combat("Street Thief 2", 13, 20, 1, 0, 0) ->\n'
            '~ lw_cs = lw_cs + 4\n'
            '~ suppress_unarmed = 0\n'
            '~ end_section_healing(1)')],
    306: [("str",
            '// TODO(1-link-other)\n-> combat("Border Guard", 16, 24, 0, 0, 0) ->',
            '// TODO(1-link-other)\n'
            '// P2: knockout double eloss x2 via flag (non-undead, win->35)\n'
            '~ double_eloss = 1\n'
            '-> combat("Border Guard", 16, 24, 0, 0, 0) ->')],
    308: [("str",
            '// TODO(mech-gold)\n// TODO(hand-rnt)\n'
            '~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect197',
            '// P2: Portholes loop 2d10x3 auto-win +6/-3/tie0 stake3 ->197\n'
            '~ temp r1308 = 0\n'
            '~ temp r2308 = 0\n'
            '~ temp o1_308 = 0\n'
            '~ temp o2_308 = 0\n'
            '~ temp me308 = 0\n'
            '~ temp o1p308 = 0\n'
            '~ temp o2p308 = 0\n'
            '~ temp mep308 = 0\n'
            '- (port_loop308)\n'
            '{ gold < 3:\n'
            '    -> sect197\n'
            '}\n'
            '**Gold {gold}. Stake 3.**\n'
            '+ [Throw] **Throw** -> port_spin308\n'
            '+ [Leave] **Leave** -> sect197\n'
            '- (port_spin308)\n'
            '~ r1308 = roll_rnt()\n'
            '~ r2308 = roll_rnt()\n'
            '~ o1_308 = r1308 + r2308\n'
            '~ o1p308 = 0\n'
            '{ r1308 == 0 and r2308 == 0:\n'
            '    ~ o1p308 = 1\n'
            '}\n'
            '~ r1308 = roll_rnt()\n'
            '~ r2308 = roll_rnt()\n'
            '~ o2_308 = r1308 + r2308\n'
            '~ o2p308 = 0\n'
            '{ r1308 == 0 and r2308 == 0:\n'
            '    ~ o2p308 = 1\n'
            '}\n'
            '~ r1308 = roll_rnt()\n'
            '~ r2308 = roll_rnt()\n'
            '~ me308 = r1308 + r2308\n'
            '~ mep308 = 0\n'
            '{ r1308 == 0 and r2308 == 0:\n'
            '    ~ mep308 = 1\n'
            '}\n'
            '~ last_rnt = r2308\n'
            '{ mep308 == 1:\n'
            '    ~ add_gold(6)\n'
            '    **You {me308} vs {o1_308}/{o2_308}: portholes +6.**\n'
            '    -> port_loop308\n'
            '}\n'
            '{ o1p308 == 1 or o2p308 == 1:\n'
            '    ~ add_gold(-3)\n'
            '    **You {me308} vs {o1_308}/{o2_308}: foe portholes -3.**\n'
            '    -> port_loop308\n'
            '}\n'
            '{ me308 > o1_308 and me308 > o2_308:\n'
            '    ~ add_gold(6)\n'
            '    **You {me308} vs {o1_308}/{o2_308}: win +6.**\n'
            '    -> port_loop308\n'
            '}\n'
            '{ o1_308 > me308 or o2_308 > me308:\n'
            '    ~ add_gold(-3)\n'
            '    **You {me308} vs {o1_308}/{o2_308}: lost -3.**\n'
            '    -> port_loop308\n'
            '}\n'
            '**You {me308} vs {o1_308}/{o2_308}: tie 0.**\n'
            '-> port_loop308')],
    332: [("str",
            '// TODO(immunity)\n-> combat("Helghast", 21, 30, 1, 0, 1) ->',
            '// P2: Spear-only WS + drain2 (single-entry from 59, allow=1 floor=0)\n'
            '~ suppress_unarmed = 1\n'
            '{ has_disc(Weaponskill) and ws_weapon == Spear:\n'
            '    ~ lw_cs = lw_cs + 2\n'
            '}\n'
            '-> combat_drain("Helghast", 21, 30, 1, 0, 1, 2) ->\n'
            '{ has_disc(Weaponskill) and ws_weapon == Spear:\n'
            '    ~ lw_cs = lw_cs - 2\n'
            '}\n'
            '~ suppress_unarmed = 0')],
    344: [("str",
            '// TODO(immunity)\n-> sect183',
            '// P2: flavor immunity, no combat, no code\n-> sect183')],
    348: [("str",
            '// TODO(evade-rounds)\n-> combat("Harbour Thugs", 16, 25, 1, 2, 0) ->',
            '// P2: evade allow=1 floor=2 verified (evaded->125 win->333); as-one single foe no cap\n'
            '-> combat("Harbour Thugs", 16, 25, 1, 2, 0) ->')],
}


# Dec 11: shared-draft <ul> list paras (draft.py __list__) add new TODO
# categories at list sects (detect_flags over li text). Consume each with a
# neutral marker op: list prose is now printed by draft, txns unchanged
# (all pre-list coding kept; no new txn at these sects for these cats).
PATCHES.setdefault(15, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(15, []).append(("str", "// TODO(mech-item)\n", "// P2: source list printed by shared draft Dec 11 (mech-item marker from list items; no new txn)\n"))
PATCHES.setdefault(181, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(187, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(262, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(283, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(283, []).append(("str", "// TODO(mech-item)\n", "// P2: source list printed by shared draft Dec 11 (mech-item marker from list items; no new txn)\n"))
PATCHES.setdefault(302, []).append(("str", "// TODO(mech-gold)\n", "// P2: source list printed by shared draft Dec 11 (mech-gold marker from list items; no new txn)\n"))
PATCHES.setdefault(302, []).append(("str", "// TODO(mech-item)\n", "// P2: source list printed by shared draft Dec 11 (mech-item marker from list items; no new txn)\n"))

def main():
    errors = []
    patched, skipped = [], []
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft_book02.py first")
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
