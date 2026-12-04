#!/usr/bin/env python3
"""P1 combat/RNT enrichment for Book 6 draft (idempotent, stdlib only).

Combat + RNT mechanics per triage (verified vs sect*.htm). Section numbers,
stat numbers and Ink code templates only. Match patterns avoid prose (regex
for generated labels, Ink code context + divert targets + TODO comments).

Requires book06/rules.ink P1 extensions (combat/capped/surprise/temp/
win_branch/rnt_trap, b6_effective_cs, b6_has_disc, Bow/psi/circle/flags)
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
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK06 = HERE.parent
FULL = BOOK06 / "build" / "full"
CHUNKS = book_paths(BOOK06).chunks

MARKER = "// P1:"

# Each op: ("str", old, new) exact-once, or ("regex", pattern, repl) once.
# New text carries a `// P1:` marker comment (mechanics note, no prose).
PATCHES = {
    12: [("str",
          '-> combat("Yawshath", 22, 32, 1, 0, 0) ->',
          '// P1: surprise free2 (face-down, ev->305 win->112)\n'
          '-> combat_surprise("Yawshath", 22, 32, 1, 0, 0, 2) ->')],
    26: [("str",
          '// TODO(mech-item)\n-> combat("Altan", 28, 50, 0, 0, 0) ->',
          '// TODO(mech-item)\n'
          '// P1: TARGET-pool 50 + no-Shield/Sword + bow_combat + Jakan-0 trap (trapped->335 loss->183 win->252; P9: suppress_unarmed archery)\n'
          '~ b6_saved_end = lw_end\n'
          '~ b6_saved_max = lw_end_max\n'
          '~ lw_end = 50\n'
          '~ lw_end_max = 50\n'
          '~ b6_no_shield = 1\n'
          '~ b6_no_sword = 1\n'
          '~ b6_bow_combat = 1\n'
          '~ suppress_unarmed = 1\n'
          '~ temp trap = -1\n'
          '{ b6_has_jakan == 1 and b6_jakan_broken == 0:\n'
          '    ~ trap = 0\n'
          '}\n'
          '-> combat_rnt_trap("Altan", 28, 50, 0, 0, 0, trap) ->'),
         ("regex",
          r"~\s*end_section_healing\(1\)\n~\s*check_death\(\)\n\{lw_dead:\n\s*-> game_over\n\}\n\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect335\n\+ \[[^\n]*?-> sect183\n\+ \[[^\n]*?-> sect252\n",
          '~ lw_end = b6_saved_end\n'
          '~ lw_end_max = b6_saved_max\n'
          '~ lw_dead = 0\n'
          '~ end_section_healing(1)\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '{\n'
          '- combat_result == "trapped":\n'
          '    -> sect335\n'
          '- combat_result == "dead":\n'
          '    -> sect183\n'
          '- combat_result == "win":\n'
          '    -> sect252\n'
          '}\n'
          '-> sect252\n')],
    34: [("str",
          '// TODO(mech-gold)\n// TODO(hand-rnt)\n~ temp roll = roll_rnt() + 5',
          '// P1: gold cost roll+5 (single->211)\n'
          '~ temp roll = roll_rnt() + 5'),
         ("str",
          '**You pick {roll}.**\n-> sect211',
          '**You pick {roll}.**\n'
          '~ temp before34 = gold\n'
          '~ add_gold(roll)\n'
          '~ temp got34 = gold - before34\n'
          '**Took {got34} Gold Crowns. Pouch: {gold}.**\n'
          '-> sect211')],
    37: [("str",
          '-> combat("Chanda the Taxidermist", 17, 24, 1, 0, 0) ->',
          '// P1: verified (ev->279 win->8; pre-12 deferred P2)\n'
          '-> combat("Chanda the Taxidermist", 17, 24, 1, 0, 0) ->')],
    42: [("str",
          '-> combat("Thief", 16, 21, 1, 0, 0) ->',
          '// P1: verified (ev->70 win->86)\n'
          '-> combat("Thief", 16, 21, 1, 0, 0) ->')],
    47: [("str",
          '-> combat("Bodyguards", 18, 34, 0, 0, 0) ->',
          '// P1: verified no-evade cannot-Bow (win->263)\n'
          '-> combat("Bodyguards", 18, 34, 0, 0, 0) ->')],
    56: [("str",
          '// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect182',
          '// P1: END cost 0=10 (single->182, dead->game_over; P8: arrow erase field shot)\n'
          '~ b6_use_arrow()\n'
          '**Fired 1 Arrow. Arrows: {b6_arrows}.\n'
          '~ temp roll = roll_rnt()\n'
          '{ roll == 0:\n'
          '    ~ roll = 10\n'
          '}\n'
          '**You pick {roll}.**\n'
          '~ lw_end = lw_end - roll\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '-> sect182')],
    69: [("str",
          '~ temp roll = roll_rnt() + 5',
          '// P1: Invis+5 <=5->128 else->246 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b6_has_disc(Invisibility):\n'
          '    ~ roll = roll + 5\n'
          '}'),
         ("str",
          '// TODO(hand-rnt)',
          '// P1: hand-rnt fixed (see roll mods)')],
    71: [("str",
          '// TODO(temp-mods)\n-> combat("Redbeard", 19, 28, 1, 0, 0) ->',
          '// P1: Animal+2 whole (ev->279 win->237)\n'
          '~ temp delta71 = 0\n'
          '{ b6_has_disc(AnimalControl):\n'
          '    ~ delta71 = 2\n'
          '}\n'
          '-> combat_temp("Redbeard", 19, 28, 1, 0, 0, delta71, 99) ->')],
    72: [("str",
          '~ temp roll = roll_rnt() + 2',
          '// P1: Animal+2 <=1->36 <=7->166 else->274 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b6_has_disc(AnimalControl):\n'
          '    ~ roll = roll + 2\n'
          '}'),
         ("str",
          '// TODO(hand-rnt)',
          '// P1: hand-rnt fixed (see roll mods)')],
    77: [("str",
          '// TODO(immunity)\n-> combat("Pirate Berserkers", 20, 30, 0, 0, 1) ->',
          '// P1: immune-MB-only (immune_mb=1 blocks MB, psi_immune=0 allows Psi; win->297)\n'
          '-> combat("Pirate Berserkers", 20, 30, 0, 0, 1) ->')],
    78: [("str",
          '// TODO(1-link-other)\n-> combat("Roark", 24, 30, 0, 0, 0) ->',
          '// TODO(1-link-other)\n'
          '// P1: verified (threshold-11 deferred P2, win->180)\n'
          '-> combat("Roark", 24, 30, 0, 0, 0) ->')],
    91: [("str",
          '// TODO(mech-gold)\n// TODO(hand-rnt)',
          '// P1: gold win roll+5 cost, 2-way choice unrelated (232/172)\n'
          '~ temp roll = roll_rnt() + 5\n'
          '**You pick {roll}.**\n'
          '~ temp before91 = gold\n'
          '~ add_gold(roll)\n'
          '~ temp got91 = gold - before91\n'
          '**Won {got91} Gold Crowns. Pouch: {gold}.**')],
    95: [("str",
          '~ temp roll = roll_rnt() + 3',
          '// P1: Bow+3 <=3->155 else->12 (boring silent)\n'
          '~ b6_use_arrow()\n'
          '**Fired 1 Arrow. Arrows: {b6_arrows}.\n'
          '~ temp roll = roll_rnt()\n'
          '~ roll = roll + b6_bow_bonus()'),
         ("str",
          '// TODO(hand-rnt)',
          '// P1: hand-rnt fixed (see roll mods)')],
    101: [("regex",
          r"// TODO\(mech-item\)\n// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect348\n\+ \[[^\n]*?-> sect207\n",
          '// TODO(mech-item)\n'
          '// P1: Hunt+3 <=4->348 else->207 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b6_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 4:\n'
          '    -> sect348\n'
          '- else:\n'
          '    -> sect207\n'
          '}\n')],
    114: [("str",
          '// TODO(temp-mods)\n-> combat("Backstabber", 15, 22, 0, 0, 0) ->',
          '// P1: surprise +2 R1 (win->88)\n'
          '-> combat_temp("Backstabber", 15, 22, 0, 0, 0, 2, 1) ->')],
    116: [("str",
          '-> combat("Ravenous Warhound", 17, 25, 1, 0, 0) ->',
          '// P1: evade-R1-only via max=1 (ev->105 win->193)\n'
          '~ b6_evade_max = 1\n'
          '-> combat("Ravenous Warhound", 17, 25, 1, 0, 0) ->')],
    138: [("str",
          '-> combat("Varetta City Watch", 18, 35, 0, 0, 0) ->',
          '// P1: verified no-evade (win->34)\n'
          '-> combat("Varetta City Watch", 18, 35, 0, 0, 0) ->')],
    142: [("str",
          # Silent-boring RNT (Dec 4): anchor on roll code only, preserve
          # following silent/You-pick line (no prose re-add, idempotent).
          # Boring 142 stays silent (draft emits // silent RNT...).
          '~ temp roll = roll_rnt()\n',
          '// P1: Nexus/Div-2 Shield-3 <=4->184 else->51 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b6_has_disc(Nexus) or b6_has_disc(Divination):\n'
          '    ~ roll = roll - 2\n'
          '}\n'
          '{ special ? Shield:\n'
          '    ~ roll = roll - 3\n'
          '}\n')],
    155: [("str",
          '// TODO(temp-mods)\n-> combat("Yawshath", 22, 38, 1, 0, 0) ->',
          '// P1: bare -4 R1 + ev-after-4 (ev->305 win->112; P8: 0 if unarmed else -4, no double; P10: cancel WM/Sword/Bronin R1; P11: Bronin live Sword-aware)\n'
          '~ temp delta155 = -4\n'
          '{ LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0:\n'
          '    ~ delta155 = 0\n'
          '- else:\n'
          '    { b6_wm_has_melee() == 1:\n'
          '        ~ delta155 = delta155 - 3\n'
          '    }\n'
          '    { has_sommerswerd() == 1:\n'
          '        ~ delta155 = delta155 - 8\n'
          '    }\n'
          '    { b6_bonus_bronin() == 1:\n'
          '        ~ delta155 = delta155 - 1\n'
          '    }\n'
          '}\n'
          '-> combat_temp("Yawshath", 22, 38, 1, 4, 0, delta155, 1) ->')],
    156: [("str",
          '-> combat("Sewer Door", 13, 35, 0, 0, 0) ->',
          '// P1: RESISTANCE inanimate immune-both ev-any (ev->339 win->200)\n'
          '~ b6_psi_immune = 1\n'
          '-> combat("Sewer Door", 13, 35, 1, 0, 1) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect339\n\+ \[[^\n]*?-> sect200\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "evaded":\n'
          '    -> sect339\n'
          '}\n'
          '-> sect200\n')],
    159: [("str",
          '-> combat("Varettian Mercenaries", 26, 35, 0, 0, 0) ->',
          '// P1: verified no-evade cannot-Bow (win->48)\n'
          '-> combat("Varettian Mercenaries", 26, 35, 0, 0, 0) ->')],
    163: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect197\n\+ \[[^\n]*?-> sect229\n",
          '// P1: Invis+4 <=3->197 else->229 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b6_has_disc(Invisibility):\n'
          '    ~ roll = roll + 4\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 3:\n'
          '    -> sect197\n'
          '- else:\n'
          '    -> sect229\n'
          '}\n')],
    164: [("str",
          '// TODO(temp-mods)\n-> combat("Armoured Assassin", 24, 26, 0, 0, 0) ->',
          '// P1: Animal+1 whole cannot-Bow (win->28; pre-2 deferred P2)\n'
          '~ temp delta164 = 0\n'
          '{ b6_has_disc(AnimalControl):\n'
          '    ~ delta164 = 1\n'
          '}\n'
          '-> combat_temp("Armoured Assassin", 24, 26, 0, 0, 0, delta164, 99) ->')],
    170: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect23\n\+ \[[^\n]*?-> sect265\n",
          '// P1: Bow+3 Hunt+1 <=5->23 else->265 (boring silent)\n'
          '~ b6_use_arrow()\n'
          '**Fired 1 Arrow. Arrows: {b6_arrows}.\n'
          '~ temp roll = roll_rnt()\n'
          '~ roll = roll + b6_bow_bonus()\n'
          '{ b6_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 1\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 5:\n'
          '    -> sect23\n'
          '- else:\n'
          '    -> sect265\n'
          '}\n')],
    178: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect296\n\+ \[[^\n]*?-> sect303\n",
          '// P1: Bow+3 <=7->296 else->303 (boring silent)\n'
          '~ b6_use_arrow()\n'
          '**Fired 1 Arrow. Arrows: {b6_arrows}.\n'
          '~ temp roll = roll_rnt()\n'
          '~ roll = roll + b6_bow_bonus()\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 7:\n'
          '    -> sect296\n'
          '- else:\n'
          '    -> sect303\n'
          '}\n')],
    194: [("str",
          '// TODO(temp-mods)\n-> combat("Acolytes of Vashna", 22, 48, 1, 0, 0) ->',
          '// P1: Animal+2 whole horse-hooves (ev->289 win->145)\n'
          '~ temp delta194 = 0\n'
          '{ b6_has_disc(AnimalControl):\n'
          '    ~ delta194 = 2\n'
          '}\n'
          '-> combat_temp("Acolytes of Vashna", 22, 48, 1, 0, 0, delta194, 99) ->')],
    201: [("str",
          '-> combat("Town Sergeant", 18, 27, 0, 0, 0) ->',
          '// P1: win_branch capped3 win<=3->15 slow->87\n'
          '-> combat_win_branch("Town Sergeant", 18, 27, 0, 3) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n\s*-> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect15\n\+ \[[^\n]*?-> sect87\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "win":\n'
          '    { b6_win_rounds <= 3:\n'
          '        -> sect15\n'
          '    - else:\n'
          '        -> sect87\n'
          '    }\n'
          '}\n')],
    208: [("str",
          '-> combat("Chanda the Taxidermist", 17, 24, 1, 0, 0) ->',
          '// P1: verified forewarned no-pre (ev->279 win->8)\n'
          '-> combat("Chanda the Taxidermist", 17, 24, 1, 0, 0) ->')],
    215: [("str",
          '// TODO(evade-rounds)\n-> combat("River Pirates", 19, 28, 1, 2, 0) ->',
          '// P1: ev-after-2 verified (ev->286 win->111)\n'
          '-> combat("River Pirates", 19, 28, 1, 2, 0) ->')],
    234: [("str",
          '-> combat("Armoured Assassin", 24, 26, 0, 0, 0) ->',
          '// P1: verified no-evade cannot-Bow (win->28)\n'
          '-> combat("Armoured Assassin", 24, 26, 0, 0, 0) ->')],
    243: [("str",
          '~ temp roll = roll_rnt() + 3',
          '// P1: Bow+3 <=3->155 <=8->292 else->264 (boring silent)\n'
          '~ b6_use_arrow()\n'
          '**Fired 1 Arrow. Arrows: {b6_arrows}.\n'
          '~ temp roll = roll_rnt()\n'
          '~ roll = roll + b6_bow_bonus()'),
         ("str",
          '// TODO(hand-rnt)',
          '// P1: hand-rnt fixed (see roll mods)')],
    252: [("str",
          '// TODO(mech-item)\n// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect33',
          '// P1: Silver Bow prize +3 future Bow RNT (single->33; dummy RNT kept P1, remove P2)\n'
          '~ b6_has_silverbow = 1\n'
          '~ b6_has_bow = 1\n'
          '~ temp roll = roll_rnt()\n'
          '**You pick {roll}.**\n'
          '-> sect33')],
    254: [("str",
          '// TODO(temp-mods)\n-> combat("Pirates", 18, 27, 0, 0, 0) ->',
          '// P1: -2 R1 unless Hunt (win->77)\n'
          '~ temp delta254 = -2\n'
          '{ b6_has_disc(Huntmastery):\n'
          '    ~ delta254 = 0\n'
          '}\n'
          '-> combat_temp("Pirates", 18, 27, 0, 0, 0, delta254, 1) ->')],
    261: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect99\n\+ \[[^\n]*?-> sect187\n\+ \[[^\n]*?-> sect22\n",
          '// P1: Animal+3 <=2->99 <=6->187 else->22 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b6_has_disc(AnimalControl):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{\n'
          '- roll <= 2:\n'
          '    -> sect99\n'
          '- roll <= 6:\n'
          '    -> sect187\n'
          '- else:\n'
          '    -> sect22\n'
          '}\n')],
    268: [("str",
          '~ temp roll = roll_rnt() + 3',
          '// P1: Bow+3 <=5->155 <=8->236 else->75 (boring silent)\n'
          '~ b6_use_arrow()\n'
          '**Fired 1 Arrow. Arrows: {b6_arrows}.\n'
          '~ temp roll = roll_rnt()\n'
          '~ roll = roll + b6_bow_bonus()'),
         ("str",
          '// TODO(hand-rnt)',
          '// P1: hand-rnt fixed (see roll mods)')],
    270: [("str",
          '// TODO(temp-mods)\n// TODO(immunity)\n-> combat("Undead Summonation", 18, 35, 0, 0, 1) ->',
          '// P1: -2 R1-2 unless Hunt + cold2 unless Nexus + immune-both + Sword-double (win->326)\n'
          '~ temp delta270 = -2\n'
          '{ b6_has_disc(Huntmastery):\n'
          '    ~ delta270 = 0\n'
          '}\n'
          '~ b6_cold_drain = 2\n'
          '~ b6_psi_immune = 1\n'
          '{ has_sommerswerd() == 1:\n'
          '    ~ double_eloss = 1\n'
          '}\n'
          '-> combat_temp("Undead Summonation", 18, 35, 0, 0, 1, delta270, 2) ->')],
    271: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect52\n\+ \[[^\n]*?-> sect81\n",
          '// P1: Animal/Hunt OR+3 <=5->52 else->81 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b6_has_disc(AnimalControl) or b6_has_disc(Huntmastery):\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 5:\n'
          '    -> sect52\n'
          '- else:\n'
          '    -> sect81\n'
          '}\n')],
    282: [("str",
          '-> combat("Backstabbers", 18, 25, 0, 0, 0) ->',
          '// P1: verified no-evade (win->88; pre-1 deferred P2)\n'
          '-> combat("Backstabbers", 18, 25, 0, 0, 0) ->')],
    283: [("str",
          '// TODO(temp-mods)\n-> combat("Armoured Assassin", 24, 26, 0, 0, 0) ->',
          '// P1: Animal+1 whole cannot-Bow (win->28)\n'
          '~ temp delta283 = 0\n'
          '{ b6_has_disc(AnimalControl):\n'
          '    ~ delta283 = 1\n'
          '}\n'
          '-> combat_temp("Armoured Assassin", 24, 26, 0, 0, 0, delta283, 99) ->')],
    284: [("regex",
          r"// TODO\(mech-gold\)\n// TODO\(mech-item\)\n// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect336\n\+ \[[^\n]*?-> sect347\n\+ \[[^\n]*?-> sect76\n",
          '// TODO(mech-item)\n'
          '// P1: bet double-RNT compare up-to-3 (quit->336 3rounds->347 broke->76; bespoke, tie-loses)\n'
          '~ temp rounds284 = 0\n'
          '~ temp stake284 = 0\n'
          '~ temp roll1 = 0\n'
          '~ temp roll2 = 0\n'
          '~ temp win284 = 0\n'
          '- (bet_loop284)\n'
          '+ [Quit.] **Quit.** -> sect336\n'
          '+ { gold >= 1 } [Bet 1GC.] **Bet 1GC.** ->\n'
          '    ~ stake284 = 1\n'
          '    -> bet_resolve284\n'
          '+ { gold >= 5 } [Bet 5GC.] **Bet 5GC.** ->\n'
          '    ~ stake284 = 5\n'
          '    -> bet_resolve284\n'
          '+ { gold >= 10 } [Bet 10GC.] **Bet 10GC.** ->\n'
          '    ~ stake284 = 10\n'
          '    -> bet_resolve284\n'
          '- (bet_resolve284)\n'
          '~ roll1 = roll_rnt()\n'
          '~ roll2 = roll_rnt() + 3\n'
          '**You pick {roll1} vs {roll2}.**\n'
          '{ roll1 > roll2:\n'
          '    ~ win284 = stake284 * 2\n'
          '    ~ temp before284 = gold\n'
          '    ~ add_gold(win284)\n'
          '    ~ temp got284 = gold - before284\n'
          '    **Won {got284} Gold Crowns. Pouch: {gold}.**\n'
          '- else:\n'
          '    ~ add_gold(0 - stake284)\n'
          '    **Lost {stake284} Gold Crowns.**\n'
          '}\n'
          '~ rounds284 = rounds284 + 1\n'
          '{ gold <= 0:\n'
          '    -> sect76\n'
          '}\n'
          '{ rounds284 >= 3:\n'
          '    -> sect347\n'
          '}\n'
          '-> bet_loop284\n')],
    298: [("str",
          '// TODO(mech-item)\n// TODO(hand-rnt)\n~ temp roll = roll_rnt()\n**You pick {roll}.**\n-> sect340',
          '// TODO(mech-item)\n'
          '// P1: Jakan flag (CS-2 + break-0 deferred P2 tourney; dummy RNT kept P1)\n'
          '~ b6_has_jakan = 1\n'
          '~ b6_has_bow = 1\n'
          '~ temp roll = roll_rnt()\n'
          '**You pick {roll}.**\n'
          '-> sect340')],
    317: [("str",
          # Silent-boring RNT (Dec 4): anchor on roll code only, preserve
          # following silent/You-pick line (no prose re-add, idempotent).
          # Boring 317 stays silent (draft emits // silent RNT...).
          '~ temp roll = roll_rnt()\n',
          '// P1: Div/Hunt-5 <=6->85 else->153 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ b6_has_disc(Divination) or b6_has_disc(Huntmastery):\n'
          '    ~ roll = roll - 5\n'
          '}\n')],
    337: [("str",
          '-> combat("Grave Robbers", 17, 32, 1, 0, 0) ->',
          '// P1: evade-R1-only via max=1 (ev->191 win->40)\n'
          '~ b6_evade_max = 1\n'
          '-> combat("Grave Robbers", 17, 32, 1, 0, 0) ->')],
    340: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect103\n\+ \[[^\n]*?-> sect26\n",
          '// P1: 3-dice sum Bow+3 <=7->103 else->26 (boring silent)\n'
          '~ b6_use_arrow()\n'
          '~ b6_use_arrow()\n'
          '~ b6_use_arrow()\n'
          '~ temp roll1 = roll_rnt()\n'
          '~ temp roll2 = roll_rnt()\n'
          '~ temp roll3 = roll_rnt()\n'
          '~ temp roll = roll1 + roll2 + roll3\n'
          '~ roll = roll + b6_bow_bonus()\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 7:\n'
          '    -> sect103\n'
          '- else:\n'
          '    -> sect26\n'
          '}\n')],
    343: [("str",
          '-> combat("Yawshath", 22, 38, 1, 0, 0) ->',
          '// P1: ev-after-3 (ev->305 win->112)\n'
          '-> combat("Yawshath", 22, 38, 1, 3, 0) ->')],
    344: [("str",
          '// TODO(immunity)\n// TODO(1-link-other)\n-> combat("Dakomyd", 25, 50, 0, 0, 1) ->',
          '// TODO(1-link-other)\n'
          '// P1: immune-both (threshold-25 deferred P2, win->310)\n'
          '~ b6_psi_immune = 1\n'
          '-> combat("Dakomyd", 25, 50, 0, 0, 1) ->')],
    92: [("regex",
          r"(\+ \[[^\n]*?-> sect286\n)",
          '// TODO(capped3)\n'
          '// P1: capped3 deferred (ev->286 win<=3->77 slow->215; needs win_branch+evade)\n'
          '\\1')],
}


def main():
    errors = []
    patched, skipped = [], []
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 06 first")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: 56 loud RNT END-loss feedback (Issue #3 follow-up, presentation-only).
    # P1 0=10 bespoke leaves -roll silent; insert generic bold after state change.
    # Idempotent: skip if loud line present (bare or guarded form).
    # Bare ** intentional; fix_bold_cond guards before compile.
    loud56_done = []
    for fname in CHUNKS:
        fp = FULL / fname
        ftext = read_text(fp)
        if "=== sect56 ===" not in ftext:
            continue
        fhead, fspans = split_knots(ftext)
        fknots = {sid: ftext[s:e] for sid, s, e in fspans}
        if 56 not in fknots:
            continue
        knot56 = fknots[56]
        # Match generic template only, not body prose (which says ENDURANCE).
        if "You lose {roll} END" in knot56:
            pass
        else:
            anchor56 = "~ lw_end = lw_end - roll\n"
            if knot56.count(anchor56) != 1:
                errors.append("sect56 loud RNT anchor found Nx (want 1x)")
            else:
                loud56 = anchor56 + "// P1: loud RNT END-loss feedback\n**You lose {roll} END. (END: {lw_end})**\n"
                knot56 = knot56.replace(anchor56, loud56, 1)
                fknots[56] = knot56
                out56 = [fhead]
                for sid, s, e in fspans:
                    out56.append(fknots[sid])
                write_text(fp, "".join(out56))
                loud56_done.append(56)
                if 56 not in patched and 56 not in skipped:
                    patched.append(56)
        break
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p1: patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p1: loud56={sorted(loud56_done)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p1: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
