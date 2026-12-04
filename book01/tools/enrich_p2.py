#!/usr/bin/env python3
"""P2 combat enrichment for Book 1 draft (idempotent, stdlib only).

Applies hand-verified combat/RNT mechanics on top of the auto-draft:
temp CS wrappers, Mindblast immunity flags, capped combat (win-within-N
vs still-after-N), staged/cost RNT fixes. This script contains only
section numbers, stat numbers and Ink code templates. No book sentences
are embedded. Match patterns avoid prose (regex for generated labels).

Workflow (draft is regenerable, enrich is deterministic from draft):
    python tools/draft_book01.py
    python tools/enrich_p2.py
    <inklecate> build/full/book01_full.ink

Idempotent: knots already containing a `// P2:` marker are skipped.
Fails loudly (exit 1) if any expected draft pattern is missing.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK01 = HERE.parent
FULL = BOOK01 / "build" / "full"


MARKER = "// P2:"

# Each op: ("str", old, new) exact-once, or ("regex", pattern, repl) once.
# New text carries a `// P2:` marker comment (mechanics note, no prose).
PATCHES = {
    17: [("str",
           '// TODO(temp-mods)\n-> combat("Kraan", 16, 24, 0, 0, 0) ->',
           '// P2: CS -1 whole-fight (wrapper + restore)\n'
           '~ lw_cs = lw_cs - 1\n'
           '-> combat("Kraan", 16, 24, 0, 0, 0) ->\n'
           '~ lw_cs = lw_cs + 1')],
    29: [("str",
           '// TODO(temp-mods)\n-> combat("Vordak", 17, 25, 0, 0, 0) ->',
           '// P2: CS -2 whole-fight unless Mindshield\n'
           '{ not has_disc(Mindshield):\n'
           '    ~ lw_cs = lw_cs - 2\n'
           '}\n'
           '-> combat("Vordak", 17, 25, 0, 0, 0) ->\n'
           '{ not has_disc(Mindshield):\n'
           '    ~ lw_cs = lw_cs + 2\n'
           '}')],
    34: [("str",
           '// TODO(temp-mods)\n-> combat("Vordak", 17, 25, 0, 0, 0) ->',
           '// P2: CS -2 whole-fight unless Mindshield\n'
           '{ not has_disc(Mindshield):\n'
           '    ~ lw_cs = lw_cs - 2\n'
           '}\n'
           '-> combat("Vordak", 17, 25, 0, 0, 0) ->\n'
           '{ not has_disc(Mindshield):\n'
           '    ~ lw_cs = lw_cs + 2\n'
           '}')],
    55: [("str",
           '// TODO(temp-mods)\n-> combat("Giak", 9, 9, 0, 0, 0) ->',
           '// P2: CS +4 whole-fight (wrapper + restore)\n'
           '~ lw_cs = lw_cs + 4\n'
           '-> combat("Giak", 9, 9, 0, 0, 0) ->\n'
           '~ lw_cs = lw_cs - 4')],
    43: [("str",
           '// TODO(trailing)\n// TODO(evade-rounds)\n'
           '-> combat("Black Bear", 16, 10, 1, 3, 0) ->',
           '// TODO(trailing)\n'
           '// P2: evade allow=1 floor=3 verified (evaded->106 win->195)\n'
           '-> combat("Black Bear", 16, 10, 1, 3, 0) ->')],
    21: [("str",
           '// TODO(hand-rnt)',
           '// P2: 3-roll chain R1>=5/R2>7/R3==9 to 189/189/312/death verified'),
          ("str",
           '        {roll3 == 9:\n'
           '            -> sect312\n'
           '        - else:\n'
           '            -> game_over\n'
           '        }',
           '        {roll3 == 9:\n'
           '            -> sect312\n'
           '        - else:\n'
           '            ~ lw_end = 0\n'
           '            ~ check_death()\n'
           '            -> game_over\n'
           '        }')],
    133: [("str",
            '// TODO(immunity)\n-> combat("Winged Serpent", 16, 18, 0, 0, 1) ->',
            '// P2: immune_mb=1 verified, no CS mod\n'
            '-> combat("Winged Serpent", 16, 18, 0, 0, 1) ->')],
    136: [("str",
            '// TODO(temp-mods)\n-> combat("Giak 1", 13, 10, 0, 0, 0) ->',
            '// P2: CS +1 whole-fight spanning both sequential foes\n'
            '~ lw_cs = lw_cs + 1\n'
            '-> combat("Giak 1", 13, 10, 0, 0, 0) ->'),
           ("str",
            '-> combat("Giak 2", 12, 10, 0, 0, 0) ->',
            '-> combat("Giak 2", 12, 10, 0, 0, 0) ->\n~ lw_cs = lw_cs - 1')],
    158: [("str",
            '// TODO(hand-rnt)\n~ temp roll = roll_rnt()',
            '// P2: pre-cost -6 + single roll >=6 for -4, then 106\n'
            '~ lw_end = lw_end - 6\n'
            '~ check_death()\n'
            '{lw_dead:\n'
            '    -> game_over\n'
            '}\n'
            '~ temp roll = roll_rnt()')],
    169: [("str",
            '// TODO(evade-rounds)\n-> combat("Crypt Spawn", 16, 16, 1, 1, 0) ->',
            '// P2: evade allow=1 floor=1 verified (evaded->23 win->137)\n'
            '-> combat("Crypt Spawn", 16, 16, 1, 1, 0) ->')],
    170: [("str",
            '// TODO(temp-mods)\n// TODO(immunity)\n// TODO(mech-item)\n'
            '-> combat("Burrowcrawler", 17, 7, 0, 0, 1) ->',
            '// TODO(mech-item)\n'
            '// P2: CS -3 whole-fight if no Torch; immune_mb=1 verified\n'
            '{ not (pack ? Torch):\n'
            '    ~ lw_cs = lw_cs - 3\n'
            '}\n'
            '-> combat("Burrowcrawler", 17, 7, 0, 0, 1) ->\n'
            '{ not (pack ? Torch):\n'
            '    ~ lw_cs = lw_cs + 3\n'
            '}')],
    188: [("str",
            '// TODO(mech-item)\n// TODO(hand-rnt)\n~ temp roll = roll_rnt()',
            '// P2: single roll <=6 pack-loss vs else -3, then 303\n'
            '~ temp roll = roll_rnt()'),
           ("str",
            '{roll <= 6:\n    // TODO(mech-item)\n- else:',
            '{roll <= 6:\n'
            '    ~ pack = ()\n'
            '    ~ meals = 0\n'
            '    // TODO(mech-item)\n'
            '- else:')],
    229: [("str",
            '// TODO(temp-mods)\n-> combat("Kraan", 16, 25, 0, 0, 0) ->',
            '// P2: CS -1 whole-fight (wrapper + restore, re-applied from pilot)\n'
            '~ lw_cs = lw_cs - 1\n'
            '-> combat("Kraan", 16, 25, 0, 0, 0) ->\n'
            '~ lw_cs = lw_cs + 1')],
    231: [("str",
            '// TODO(evade-rounds)\n-> combat("Robber", 13, 20, 1, 2, 0) ->',
            '// P2: capped allow=1 floor=2 cap=4 (evaded->7 win->94 timeout->203)\n'
            '-> combat_capped("Robber", 13, 20, 1, 2, 0, 4) ->'),
           ("str",
            '- combat_result == "evaded":\n    -> sect7\n}',
            '- combat_result == "evaded":\n'
            '    -> sect7\n'
            '- combat_result == "timeout":\n'
            '    -> sect203\n'
            '- combat_result == "win":\n'
            '    -> sect94\n}'),
           # Drop placeholder win/still choices (labels are generated prose; match structurally).
           ("regex", r"\n\+ [^\n]*?-> sect94\n\+ [^\n]*?-> sect203\n", "\n")],
    255: [("str",
            '// TODO(immunity)\n-> combat("Gourgaz", 20, 30, 0, 0, 1) ->',
            '// P2: immune_mb=1 verified, no CS mod\n'
            '// TODO(mech-item)\n'
            '-> combat("Gourgaz", 20, 30, 0, 0, 1) ->')],
    260: [("str",
            '// TODO(temp-mods)\n-> combat("Giak 1", 11, 18, 0, 0, 0) ->',
            '// P2: CS -4 unarmed whole-fight spanning both foes; WS bonus suppressed\n'
            '~ temp had_ws_w = 0\n'
            '{ has_disc(Weaponskill) and weapons ? ws_weapon:\n'
            '    ~ had_ws_w = 1\n'
            '    ~ weapons -= ws_weapon\n'
            '}\n'
            '~ lw_cs = lw_cs - 4\n'
            '-> combat("Giak 1", 11, 18, 0, 0, 0) ->'),
           ("str",
            '-> combat("Giak 2", 12, 17, 0, 0, 0) ->',
            '-> combat("Giak 2", 12, 17, 0, 0, 0) ->\n'
            '~ lw_cs = lw_cs + 4\n'
            '{ had_ws_w == 1:\n'
            '    ~ weapons += ws_weapon\n'
            '}')],
    283: [("str",
            '// TODO(temp-mods)\n-> combat("Vordak", 17, 25, 0, 0, 0) ->',
            '// P2: R1 +2 / R2+ -2-unless-Mindshield two-phase (phase-2 rounds restart numbering)\n'
            '~ combat_result = ""\n'
            '~ temp foe_end_283 = 25\n'
            '~ temp r1_cs = effective_cs(0) + 2\n'
            '~ temp r1_ratio = r1_cs - 17\n'
            '~ last_ratio = r1_ratio\n'
            '~ temp r1_col = ratio_to_col(r1_ratio)\n'
            '~ temp r1_rnt = roll_rnt()\n'
            '~ last_rnt = r1_rnt\n'
            '~ temp r1_eloss = crt_enemy_loss(r1_col, r1_rnt)\n'
            '~ temp r1_lloss = crt_lw_loss(r1_col, r1_rnt)\n'
            '**Round 1: Vordak (CS 17, END {foe_end_283}) vs you '
            '(CS {r1_cs}, END {lw_end}). Ratio {r1_ratio}, roll {r1_rnt}.**\n'
            '{\n'
            '- r1_eloss >= 999:\n'
            '    **Vordak is slain outright!**\n'
            '    ~ foe_end_283 = 0\n'
            '- r1_eloss > 0:\n'
            '    **Vordak loses {r1_eloss} END.**\n'
            '    ~ foe_end_283 = foe_end_283 - r1_eloss\n'
            '- else:\n'
            '    **No harm to Vordak.**\n'
            '}\n'
            '{\n'
            '- r1_lloss >= 999:\n'
            '    **The blow is mortal!**\n'
            '    ~ lw_end = 0\n'
            '    ~ check_death()\n'
            '- r1_lloss > 0:\n'
            '    **You lose {r1_lloss} END.**\n'
            '    ~ lw_end = lw_end - r1_lloss\n'
            '    ~ check_death()\n'
            '- else:\n'
            '    **You are unharmed.**\n'
            '}\n'
            '{ foe_end_283 <= 0 and lw_dead == 0:\n'
            '    **Victory over Vordak! (END left: {lw_end})**\n'
            '    ~ combat_result = "win"\n'
            '}\n'
            '{ lw_dead == 1:\n'
            '    ~ combat_result = "dead"\n'
            '}\n'
            '{ combat_result == "dead":\n'
            '    -> game_over\n'
            '}\n'
            '{ combat_result == "":\n'
            '    { not has_disc(Mindshield):\n'
            '        ~ lw_cs = lw_cs - 2\n'
            '    }\n'
            '    -> combat("Vordak", 17, foe_end_283, 0, 0, 0) ->\n'
            '    { not has_disc(Mindshield):\n'
            '        ~ lw_cs = lw_cs + 2\n'
            '    }\n'
            '}')],
    339: [("str",
            '// TODO(evade-rounds)\n-> combat("Robber", 13, 20, 1, 0, 0) ->',
            '// P2: capped allow=1 floor=0 cap=4 (evaded->7 win->94 timeout->203)\n'
            '-> combat_capped("Robber", 13, 20, 1, 0, 0, 4) ->'),
           ("str",
            '- combat_result == "evaded":\n    -> sect7\n}',
            '- combat_result == "evaded":\n'
            '    -> sect7\n'
            '- combat_result == "timeout":\n'
            '    -> sect203\n'
            '- combat_result == "win":\n'
            '    -> sect94\n}'),
           ("regex", r"\n\+ [^\n]*?-> sect94\n\+ [^\n]*?-> sect203\n", "\n")],
    342: [("str",
            '// TODO(temp-mods)\n// TODO(immunity)\n'
            '-> combat("Vordak", 18, 26, 0, 0, 1) ->',
            '// P2: CS -2 whole-fight unless Mindshield; immune_mb=1 verified\n'
            '{ not has_disc(Mindshield):\n'
            '    ~ lw_cs = lw_cs - 2\n'
            '}\n'
            '-> combat("Vordak", 18, 26, 0, 0, 1) ->\n'
            '{ not has_disc(Mindshield):\n'
            '    ~ lw_cs = lw_cs + 2\n'
            '}')],
}


def main():
    errors = []
    patched, skipped = [], []
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P2 marker (bug)",
                              draft_hint="run draft_book01.py first")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: 158 loud pre-cost feedback (Issue #3 follow-up, presentation-only).
    # Draft leaves P2 pre-cost -6 silent; insert generic bold after state change.
    # Idempotent: skip if loud line present (bare or guarded form).
    # Bare ** intentional; fix_bold_cond guards before compile.
    loud158_done = []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        if "=== sect158 ===" not in text:
            continue
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        if 158 not in knots:
            continue
        knot = knots[158]
        # Match generic template only, not body prose (which says ENDURANCE).
        if "You lose 6 END. (END:" in knot:
            pass
        else:
            anchor = "~ lw_end = lw_end - 6\n"
            if knot.count(anchor) != 1:
                errors.append("sect158 loud pre-cost anchor found Nx (want 1x)")
            else:
                loud = anchor + "// P2: loud pre-cost -6 feedback\n**You lose 6 END. (END: {lw_end})**\n"
                knot = knot.replace(anchor, loud, 1)
                knots[158] = knot
                out = [head]
                for sid, s, e in spans:
                    out.append(knots[sid])
                write_text(p, "".join(out))
                loud158_done.append(158)
                if 158 not in patched and 158 not in skipped:
                    patched.append(158)
        break
    # Sections not found in any chunk?
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p2: patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p2: loud158={sorted(loud158_done)}")
    # TODO recount (mechanics categories only)
    counts = todo_counts(FULL, CHUNKS)
    print(f"p2: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
