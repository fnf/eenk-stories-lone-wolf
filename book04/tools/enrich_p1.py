#!/usr/bin/env python3
"""P1 combat/RNT enrichment for Book 4 draft (idempotent, stdlib only).

32 knots: 17 combat (36/47/56 capped-carry, 62/153 temp, 77 drain,
122 pre+cond, 143 evade-between, 147 surprise, 176/284 pre, 193/260
capped-survive, 194/234 breath, 316 whole-combat, 333 one-round) +
8 RNT-only (35/43/67/75/112/117/173/343) + 7 TODO-clear
(111/200/220/223/26/88/325). Section numbers, stat numbers and Ink
code templates only. Match patterns avoid prose (regex for generated
labels, Ink code context + divert targets + TODO comments).

Requires book04/rules.ink P1 extensions (combat_capped_carry,
combat_temp, combat_breath, combat_oneround, rank_guardian_plus,
has_pick_shovel) before inklecate. Emitted Ink uses bare **bold**;
tools/fix_bold_cond.py guards it later in the pipeline.

Idempotent: knots already containing a `// P1:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK04 = HERE.parent
FULL = BOOK04 / "build" / "full"

MARKER = "// P1:"

# Each op: ("str", old, new) exact-once, or ("regex", pattern, repl) once.
# New text carries a `// P1:` marker comment (mechanics note, no prose).
PATCHES = {
    26: [("str",
          '// TODO(immunity)\n-> combat("Stoneworm", 15, 38, 0, 0, 1) ->',
          '// P1: immune_mb=1 verified (win->321)\n'
          '-> combat("Stoneworm", 15, 38, 0, 0, 1) ->')],
    35: [("str",
          '{ has_disc(Hunting):\n    ~ roll = roll + 3\n}',
          '{ has_disc(Hunting) or rank_guardian_plus() == 1:\n'
          '    ~ roll = roll + 3\n'
          '}\n'
          '// P1: +3 Hunting OR Guardian+ (rank~=discs>=7)')],
    36: [("str",
          '-> combat("Vassagonian Warhound", 17, 25, 0, 0, 0) ->',
          '// P1: win<=3r->155 else residual->277\n'
          '-> combat_capped_carry("Vassagonian Warhound", 17, 25, 0, 0, 0, 3) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n    -> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect155\n\+ \[[^\n]*?-> sect277\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "win":\n'
          '    -> sect155\n'
          '}\n'
          '-> combat("Vassagonian Warhound", 17, capped_foe_end, 0, 0, 0) ->\n'
          '~ end_section_healing(0)\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '}\n'
          '-> sect277\n')],
    43: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect262\n\+ \[[^\n]*?-> sect111\n",
          '// P1: stack +1 MoM/WS +2 Hunt/SS, <=6->262 else->111 (boring silent)\n'
          '~ temp roll = roll_rnt()\n'
          '{ has_disc(MindOverMatter) or has_disc(Weaponskill):\n'
          '    ~ roll = roll + 1\n'
          '}\n'
          '{ has_disc(Hunting) or has_disc(SixthSense):\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{roll <= 6:\n'
          '    -> sect262\n'
          '- else:\n'
          '    -> sect111\n'
          '}\n')],
    47: [("str",
          '-> combat("Giant Meresquid", 16, 37, 0, 0, 0) ->',
          '// P1: win<=5r->32 else residual->340\n'
          '-> combat_capped_carry("Giant Meresquid", 16, 37, 0, 0, 0, 5) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n    -> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect340\n\+ \[[^\n]*?-> sect32\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "win":\n'
          '    -> sect32\n'
          '}\n'
          '-> combat("Giant Meresquid", 16, capped_foe_end, 0, 0, 0) ->\n'
          '~ end_section_healing(0)\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '}\n'
          '-> sect340\n')],
    56: [("str",
          '-> combat("Wounded Guard", 12, 18, 0, 0, 0) ->',
          '// P1: win<=3r->69 else residual->203\n'
          '-> combat_capped_carry("Wounded Guard", 12, 18, 0, 0, 0, 3) ->'),
         ("regex",
          r"\{\n- combat_result == \"dead\":\n    -> game_over\n\}\n"
          r"\+ \[[^\n]*?-> sect69\n\+ \[[^\n]*?-> sect203\n",
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '- combat_result == "win":\n'
          '    -> sect69\n'
          '}\n'
          '-> combat("Wounded Guard", 12, capped_foe_end, 0, 0, 0) ->\n'
          '~ end_section_healing(0)\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '{\n'
          '- combat_result == "dead":\n'
          '    -> game_over\n'
          '}\n'
          '-> sect203\n')],
    62: [("str",
          '// TODO(temp-mods)\n-> combat("Bandit Warrior", 17, 24, 0, 0, 0) ->',
          '// P1: CS-2 first 3 rounds (win->148)\n'
          '-> combat_temp("Bandit Warrior", 17, 24, 0, 0, 0, -2, 3) ->')],
    67: [("regex",
          r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect292\n"
          r"\+ \[[^\n]*?-> sect242\n\+ \[[^\n]*?-> sect263\n\+ \[[^\n]*?-> sect278\n",
          '// P1: pre-1 + Sword->292 else RNT+2 Hunt/MoM <=4->242 <=8->263 else->278 (boring silent)\n'
          '~ lw_end = lw_end - 1\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '{ has_sommerswerd() == 1:\n'
          '    -> sect292\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '{ has_disc(Hunting) or has_disc(MindOverMatter):\n'
          '    ~ roll = roll + 2\n'
          '}\n'
          '// silent RNT (boring turn-to, no stakes text)\n'
          '{\n'
          '- roll <= 4:\n'
          '    -> sect242\n'
          '- roll <= 8:\n'
          '    -> sect263\n'
          '- else:\n'
          '    -> sect278\n'
          '}\n')],
    75: [("str",
          '~ temp roll = roll_rnt()\n{ has_disc(Camouflage):',
          '// P1: pre-2 + Camo+3 verified (<=5->192 else->16)\n'
          '~ lw_end = lw_end - 2\n'
          '~ check_death()\n'
          '{lw_dead:\n'
          '    -> game_over\n'
          '}\n'
          '~ temp roll = roll_rnt()\n'
          '{ has_disc(Camouflage):')],
    77: [("str",
          '// TODO(immunity)\n// TODO(evade-rounds)\n'
          '-> combat("Vassagonian Captain", 22, 28, 1, 2, 1) ->',
          '// P1: drain1/round unless Mindshield (evade2->98 win->10)\n'
          '-> combat_drain("Vassagonian Captain", 22, 28, 1, 2, 1, 1) ->')],
    88: [("str",
          '// TODO(immunity)\n-> combat("Stoneworm", 15, 38, 0, 0, 1) ->',
          '// P1: immune_mb=1 verified (win->321)\n'
          '-> combat("Stoneworm", 15, 38, 0, 0, 1) ->')],
    111: [("str",
           '// TODO(evade-deferred)',
           '// P1: evade-deferred verified (pre-combat choice 90/163, no combat() here)')],
    112: [("regex",
           r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect42\n\+ \[[^\n]*?-> sect303\n",
           '// P1: END<10 -3 END>20 +3, <=4->42 else->303 (boring silent)\n'
           '~ temp roll = roll_rnt()\n'
           '{ lw_end < 10:\n'
           '    ~ roll = roll - 3\n'
           '}\n'
           '{ lw_end > 20:\n'
           '    ~ roll = roll + 3\n'
           '}\n'
           '// silent RNT (boring turn-to, no stakes text)\n'
           '{roll <= 4:\n'
           '    -> sect42\n'
           '- else:\n'
           '    -> sect303\n'
           '}\n')],
    117: [("regex",
           r"// TODO\(mech-item\)\n// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect22\n"
           r"\+ \[[^\n]*?-> sect99\n\+ \[[^\n]*?-> sect256\n",
           '// P1: Torch+Tinderbox OR Firesphere->22 else RNT+3 SS/Track <=6->99 else->256 (boring silent)\n'
           '{ pack ? Torch and pack ? Tinderbox:\n'
           '    -> sect22\n'
           '}\n'
           '{ special ? Firesphere:\n'
           '    -> sect22\n'
           '}\n'
           '~ temp roll = roll_rnt()\n'
           '{ has_disc(SixthSense) or has_disc(Tracking):\n'
           '    ~ roll = roll + 3\n'
           '}\n'
           '// silent RNT (boring turn-to, no stakes text)\n'
           '{roll <= 6:\n'
           '    -> sect99\n'
           '- else:\n'
           '    -> sect256\n'
           '}\n')],
    122: [("str",
           '// TODO(immunity)\n-> combat("Barraka", 25, 29, 0, 0, 1) ->',
           '// P1: pre-1 + cond CS-4 unless Mindshield (win->350)\n'
           '~ lw_end = lw_end - 1\n'
           '~ check_death()\n'
           '{lw_dead:\n'
           '    -> game_over\n'
           '}\n'
           '{ not has_disc(Mindshield):\n'
           '    ~ lw_cs = lw_cs - 4\n'
           '}\n'
           '-> combat("Barraka", 25, 29, 0, 0, 1) ->\n'
           '{ not has_disc(Mindshield):\n'
           '    ~ lw_cs = lw_cs + 4\n'
           '}')],
    143: [("str",
           '-> combat("Tunnel Guard 1", 16, 22, 1, 0, 0) ->\n'
           '{\n'
           '- combat_result == "dead" or lw_dead:\n'
           '    -> game_over\n'
           '- combat_result == "evaded":\n'
           '    -> sect87\n'
           '}',
           '-> combat("Tunnel Guard 1", 16, 22, 0, 0, 0) ->\n'
           '{\n'
           '- combat_result == "dead" or lw_dead:\n'
           '    -> game_over\n'
           '}\n'
           '// P1: evade-between only (kill1->87 / fight on, no mid-fight evade)\n'
           '+ [Evade] **Evade** -> sect87\n'
           '+ [Fight on] **Fight on**'),
          ("str",
           '-> combat("Tunnel Guard 2", 15, 21, 1, 0, 0) ->',
           '-> combat("Tunnel Guard 2", 15, 21, 0, 0, 0) ->'),
          ("str",
           '{\n'
           '- combat_result == "dead":\n'
           '    -> game_over\n'
           '- combat_result == "evaded":\n'
           '    -> sect87\n'
           '}',
           '{\n'
           '- combat_result == "dead":\n'
           '    -> game_over\n'
           '}')],
    147: [("str",
           '-> combat("Bridge Guard", 14, 23, 0, 0, 0) ->',
           '// P1: surprise free round 1 (win->280)\n'
           '-> combat_surprise("Bridge Guard", 14, 23, 0, 0, 0, 1) ->')],
    153: [("str",
           '// TODO(temp-mods)\n-> combat("Vassagonian Warrior", 17, 26, 0, 0, 0) ->',
           '// P1: CS-4 first 2 rounds (win->174)\n'
           '-> combat_temp("Vassagonian Warrior", 17, 26, 0, 0, 0, -4, 2) ->')],
    173: [("regex",
           r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect275\n"
           r"\+ \[[^\n]*?-> sect143\n\+ \[[^\n]*?-> sect179\n",
           '// P1: Sword->275 else RNT+2 Pick/Shovel <=6->143 else->179 (boring silent)\n'
           '{ has_sommerswerd() == 1:\n'
           '    -> sect275\n'
           '}\n'
           '~ temp roll = roll_rnt()\n'
           '{ has_pick_shovel() == 1:\n'
           '    ~ roll = roll + 2\n'
           '}\n'
           '// silent RNT (boring turn-to, no stakes text)\n'
           '{roll <= 6:\n'
           '    -> sect143\n'
           '- else:\n'
           '    -> sect179\n'
           '}\n')],
    176: [("str",
           '-> combat("Bandit Warrior", 17, 25, 0, 0, 0) ->',
           '// P1: pre-3 (win->7)\n'
           '~ lw_end = lw_end - 3\n'
           '~ check_death()\n'
           '{lw_dead:\n'
           '    -> game_over\n'
           '}\n'
           '-> combat("Bandit Warrior", 17, 25, 0, 0, 0) ->')],
    193: [("str",
           '// TODO(1-link-other)\n-> combat("Vassagonian Warhounds", 17, 30, 0, 0, 0) ->',
           '// P1: survive-2 (win-or-timeout->311)\n'
           '-> combat_capped("Vassagonian Warhounds", 17, 30, 0, 0, 0, 2) ->'),
          ("str",
           '{\n'
           '- combat_result == "dead":\n'
           '    -> game_over\n'
           '}\n'
           '-> sect311',
           '{\n'
           '- combat_result == "dead":\n'
           '    -> game_over\n'
           '- combat_result == "timeout":\n'
           '    -> sect311\n'
           '}\n'
           '-> sect311')],
    194: [("str",
           '// TODO(mech-item)\n// TODO(hand-rnt)\n'
           '-> combat("Giant Meresquid", 16, 37, 0, 0, 0) ->',
           '// P1: RNT-first breath 0=10 MoM+2, delayed drain2 (win->32)\n'
           '~ temp breath = roll_rnt()\n'
           '{ breath == 0:\n'
           '    ~ breath = 10\n'
           '}\n'
           '{ has_disc(MindOverMatter):\n'
           '    ~ breath = breath + 2\n'
           '}\n'
           '**Breath {breath}.**\n'
           '-> combat_breath("Giant Meresquid", 16, 37, 0, 0, 0, breath, 2) ->'),
          ("regex",
           r"\{\n- combat_result == \"dead\":\n    -> game_over\n\}"
           r"[\s\S]*?~ temp roll = roll_rnt\(\)\n"
           r"\{ has_disc\(MindOverMatter\):\n    ~ roll = roll \+ 2\n\}\n"
           r"\*\*You pick \{roll\}\.\*\*\n-> sect32\n",
           '{\n'
           '- combat_result == "dead":\n'
           '    -> game_over\n'
           '}\n'
           '-> sect32\n')],
    200: [("str",
           '// TODO(evade-deferred)',
           '// P1: evade-deferred verified (gated->45 fight->133 run->307; GornCove flag deferred)')],
    220: [("str",
           '// TODO(evade-deferred)',
           '// P1: evade-deferred verified (pre-combat choice 90/163, no combat() here)')],
    223: [("str",
           '// TODO(mech-item)\n// TODO(evade-deferred)',
           '// TODO(mech-item)\n'
           '// P1: evade-deferred verified (fight->77 evade->128, no combat() here)')],
    234: [("str",
           '// TODO(mech-item)\n// TODO(hand-rnt)\n'
           '-> combat("Giant Meresquid", 16, 37, 0, 0, 0) ->',
           '// P1: RNT-first breath 0=10 MoM+2, delayed drain2 (win->32)\n'
           '~ temp breath = roll_rnt()\n'
           '{ breath == 0:\n'
           '    ~ breath = 10\n'
           '}\n'
           '{ has_disc(MindOverMatter):\n'
           '    ~ breath = breath + 2\n'
           '}\n'
           '**Breath {breath}.**\n'
           '-> combat_breath("Giant Meresquid", 16, 37, 0, 0, 0, breath, 2) ->'),
          ("regex",
           r"\{\n- combat_result == \"dead\":\n    -> game_over\n\}"
           r"[\s\S]*?~ temp roll = roll_rnt\(\)\n"
           r"\{ has_disc\(MindOverMatter\):\n    ~ roll = roll \+ 2\n\}\n"
           r"\*\*You pick \{roll\}\.\*\*\n-> sect32\n",
           '{\n'
           '- combat_result == "dead":\n'
           '    -> game_over\n'
           '}\n'
           '-> sect32\n')],
    260: [("str",
           '// TODO(1-link-other)\n-> combat("Vassagonian Warhounds", 18, 30, 0, 0, 0) ->',
           '// P1: survive-3 (win-or-timeout->311)\n'
           '-> combat_capped("Vassagonian Warhounds", 18, 30, 0, 0, 0, 3) ->'),
          ("str",
           '{\n'
           '- combat_result == "dead":\n'
           '    -> game_over\n'
           '}\n'
           '-> sect311',
           '{\n'
           '- combat_result == "dead":\n'
           '    -> game_over\n'
           '- combat_result == "timeout":\n'
           '    -> sect311\n'
           '}\n'
           '-> sect311')],
    284: [("str",
           '-> combat("Bandit Warrior", 16, 25, 1, 0, 0) ->',
           '// P1: pre-3 (evade->89 win->7)\n'
           '~ lw_end = lw_end - 3\n'
           '~ check_death()\n'
           '{lw_dead:\n'
           '    -> game_over\n'
           '}\n'
           '-> combat("Bandit Warrior", 16, 25, 1, 0, 0) ->')],
    316: [("str",
           '// TODO(temp-mods)\n-> combat("Bandit Warrior", 16, 26, 1, 0, 0) ->',
           '// P1: whole-combat CS-2 (evade->31 win->146)\n'
           '~ lw_cs = lw_cs - 2\n'
           '-> combat("Bandit Warrior", 16, 26, 1, 0, 0) ->\n'
           '~ lw_cs = lw_cs + 2')],
    325: [("str",
           '// TODO(immunity)\n-> combat("Barraka", 25, 29, 0, 0, 1) ->',
           '// P1: immune_mb=1 verified (win->350)\n'
           '-> combat("Barraka", 25, 29, 0, 0, 1) ->')],
    333: [("str",
           '-> combat("Vassagonian Horseman", 20, 28, 0, 0, 0) ->',
           '// P1: one-round eloss-vs-lloss 3-way (209/220/344)\n'
           '-> combat_oneround("Vassagonian Horseman", 20, 28, 0) ->'),
          ("regex",
           r"\{\n- combat_result == \"dead\":\n    -> game_over\n\}\n"
           r"\+ \[[^\n]*?-> sect209\n\+ \[[^\n]*?-> sect220\n\+ \[[^\n]*?-> sect344\n",
           '{\n'
           '- combat_result == "dead":\n'
           '    -> game_over\n'
           '}\n'
           '{ oneround_lloss > oneround_eloss:\n'
           '    -> sect209\n'
           '}\n'
           '{ oneround_eloss > oneround_lloss:\n'
           '    -> sect220\n'
           '}\n'
           '-> sect344\n')],
    343: [("regex",
           r"// TODO\(hand-rnt\)\n\+ \[[^\n]*?-> sect194\n\+ \[[^\n]*?-> sect61\n",
           '// P1: END>=20 +3 END<=12 -2, <=6->194 else->61 (boring silent)\n'
           '~ temp roll = roll_rnt()\n'
           '{ lw_end >= 20:\n'
           '    ~ roll = roll + 3\n'
           '}\n'
           '{ lw_end <= 12:\n'
           '    ~ roll = roll - 2\n'
           '}\n'
           '// silent RNT (boring turn-to, no stakes text)\n'
           '{roll <= 6:\n'
           '    -> sect194\n'
           '- else:\n'
           '    -> sect61\n'
           '}\n')],
}


def main():
    errors = []
    patched, skipped = [], []
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P1 marker (bug)",
                              draft_hint="run draft.py --book 04 first")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: RNT loud pre-cost feedback (Issue #3 follow-up, presentation-only).
    # Draft+P1 leave 67 pre-1 and 75 pre-2 silent; insert generic bold after
    # state change. Idempotent: skip if loud line present (bare/guarded).
    # Bare ** intentional; fix_bold_cond guards before compile. No book text.
    loud_done = []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for _sid, _amt in ((67, 1), (75, 2)):
            if _sid not in knots:
                continue
            knot = knots[_sid]
            # Match generic template only, not body prose (which says ENDURANCE).
            if f"You lose {_amt} END. (END:" in knot:
                continue
            anchor = f"~ lw_end = lw_end - {_amt}\n"
            if knot.count(anchor) != 1:
                errors.append(f"sect{_sid} loud pre-cost anchor found Nx (want 1x)")
                continue
            loud = anchor + f"// P1: loud pre-cost -{_amt} feedback\n**You lose {_amt} END. (END: {{lw_end}})**\n"
            knots[_sid] = knot.replace(anchor, loud, 1)
            loud_done.append(_sid)
            dirty = True
        if dirty:
            out = [head]
            for sid, s, e in spans:
                out.append(knots[sid])
            write_text(p, "".join(out))
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p1: patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p1: loud RNT pre-cost={sorted(loud_done)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p1: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
