#!/usr/bin/env python3
"""P9 review-4 enrichment for Book 5 (idempotent, stdlib only).

Critical: 156 AND SixthSense + 161 revive-before-bleed.
Rules-adjacent: 63 cure, 14 cure-after-restore, 310 either-only, 333 warn
remove, 19 item-count gate, 2/10/69/176/169/40 print gates, 162 info move,
137/320 meal feedback, labels 16.

Section numbers, stat numbers and Ink code templates only. Emitted Ink
uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Rules fixes (direct book05/rules.ink edit, not here): Jakan-Arrow armed/
offset, choose_loss/lose_one weapon gating + Jakan, remove_one_special B5
VARs, b5_count_backpack_nonmeal, 2evade labels, lost_sword clear, fire_dart
pipe guard, jakan print.

Idempotent: knots already containing `// P9:` skip explicit ops.
Fails loudly (exit 1) if any expected pattern is missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths
from lw_ops import explicit_split_pass

HERE = Path(__file__).resolve().parent
BOOK05 = HERE.parent
FULL = BOOK05 / "build" / "full"
CHUNKS = book_paths(BOOK05).chunks

MARKER = "// P9:"

PATCHES = {
    156: [("str",
          "{has_disc(MindOverMatter):\n    -> sect8\n- else:\n    -> sect98\n}",
          "// P9: MindOverMatter AND SixthSense (source both required)\n{has_disc(MindOverMatter) and has_disc(SixthSense):\n    -> sect8\n- else:\n    -> sect98\n}")],
    161: [("str",
          "// P1: revive (clear death + half-restore) ->69\n~ lw_dead = 0\n// P7: revive half-restore actual print\n~ temp rh161 = b5_restore_half()\n**Revived. Restored {rh161} END (now {lw_end}/{lw_end_max}).**\n-> sect69",
          "// P9: revive moved before bleed (see top insert)\n-> sect69"),
          ("str",
          "~ end_section_healing(0)\n// P6: bleed (63 wound chain; no-op unless poisoned)",
          "~ end_section_healing(0)\n// P9: revive before bleed tick (arrivals dead from 20/135; tick+death-check would game_over before revive)\n// P1: revive (clear death + half-restore) ->69 (P9 moved)\n~ lw_dead = 0\n// P7: revive half-restore actual print (P9 moved)\n~ temp rh161 = b5_restore_half()\n**Revived. Restored {rh161} END (now {lw_end}/{lw_end_max}).**\n// P6: bleed (63 wound chain; no-op unless poisoned)")],
    63: [("str",
          "~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n+ [Search the bodies of the dead guards.]",
          "~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n// P9: bleed cure (holder cures immediately, avoids forced extra -2 at 102/150)\n-> offer_b5_bleed_cure ->\n+ [Search the bodies of the dead guards.]")],
    14: [("str",
          "// P2: bleed tick + found confiscated gear - restore stash (idempotent if none held)\n~ b5_bleed_tick()\n{lw_dead:\n    -> game_over\n}\n// P8: bleed cure (Laumspur-only, no-op unless bleeding+dose)\n-> offer_b5_bleed_cure ->\n// P8: restore print gated on actual (no-op when never-captured)\n~ temp _r14 = b5_restore()\n{ _r14 == 1:\n    **Confiscated gear restored.**\n}",
          "// P2: bleed tick + found confiscated gear - restore stash (idempotent if none held)\n~ b5_bleed_tick()\n{lw_dead:\n    -> game_over\n}\n// P8: restore print gated on actual (no-op when never-captured) (P9: moved before cure)\n~ temp _r14 = b5_restore()\n{ _r14 == 1:\n    **Confiscated gear restored.**\n}\n// P9: bleed cure after restore (restored Laumspur usable)\n-> offer_b5_bleed_cure ->")],
    310: [("str",
          "-> offer_b5_canteen ->\n-> offer_b5_weapon(Broadsword) ->",
          "// P9: either-only (source either vs 341 either-or-both; Broadsword only if Canteen not newly taken)\n~ temp had310c = b5_has_canteen\n-> offer_b5_canteen ->\n{ had310c == 1 or b5_has_canteen == 0:\n    -> offer_b5_weapon(Broadsword) ->\n}")],
    333: [("str",
          "// P5: entry notice (!Sword, 0 divert)\n{ has_sommerswerd() == 0:\n    **Warning: without the Sommerswerd this fight is far deadlier.**\n}\n// P5: Sommerswerd ->258 else ->348 (mandatory exclusive)",
          "// P9: P5 !Sword warning removed (both 258/348 ->267 linear, no combat; warning lied)\n// P5: Sommerswerd ->258 else ->348 (mandatory exclusive)")],
    19: [("str",
          "// P2: bribe 2 non-meal Backpack items (pack_used-meals>=2 gate, choice loss) ->137 else ->49\n+ {pack_used() - meals >= 2} [Erase any two Backpack Items.] **Erase any two Backpack Items.** ->",
          "// P9: bribe 2 non-meal Backpack items (item-count gate, Towel 1; Weapon never) ->137 else ->49\n+ {b5_count_backpack_nonmeal() >= 2} [Give the guards two Backpack items (not Meals).] **Give the guards two Backpack items (not Meals).** ->")],
    2: [("str",
         "~ b5_clear_one_arm()\n// P6: M6 arm-restored print (0 divert)\n**Arm use restored.**",
         "// P9: arm-restored print gated on had one-arm (29/55 bypass reaches without)\n~ temp had2arm = b5_one_arm\n~ b5_clear_one_arm()\n{ had2arm == 1:\n    **Arm use restored.**\n}")],
    10: [("str",
         "~ b5_confiscate()\n// P6: M5 confiscate print (0 divert)\n**Your gear is seized.**",
         "// P9: confiscate print gated on actual (10->69 double-seize 2nd no-op silent)\n~ temp _c10 = b5_confiscate()\n{ _c10 == 1:\n    **Your gear is seized.**\n}")],
    69: [("str",
         "~ b5_confiscate()\n// P6: M5 confiscate print (0 divert)\n**Your gear is seized.**",
         "// P9: confiscate print gated on actual (idempotent 2nd no-op silent)\n~ temp _c69 = b5_confiscate()\n{ _c69 == 1:\n    **Your gear is seized.**\n}")],
    176: [("str",
          "~ b5_confiscate()\n// P6: M5 confiscate print (0 divert)\n**Your gear is seized.**",
          "// P9: confiscate print gated on actual (176->69 double-seize 2nd no-op silent)\n~ temp _c176 = b5_confiscate()\n{ _c176 == 1:\n    **Your gear is seized.**\n}")],
    169: [("str",
          "// P6: P3 poor notice (0 divert)\n{ gold < 2:\n    **Sash costs 2GC (purse {gold}).**\n}",
          "// P9: poor notice gated on sash==0 (bought exact-change no longer lies)\n{ gold < 2 and b5_has_sash == 0:\n    **Sash costs 2GC (purse {gold}).**\n}")],
    40: [("str",
         "~ gold = 0\n// P6: M10 gold-loss print (0 divert)\n**Lost all Gold Crowns. Pouch: {gold}.**",
         "// P9: gold-loss print gated on before>0 (empty stays honest)\n~ temp had40g = gold\n~ gold = 0\n{ had40g > 0:\n    **Lost all Gold Crowns. Pouch: {gold}.**\n}\n{ had40g == 0:\n    **Pouch already empty.**\n}")],
    85: [("str",
         "+ [Do not wish to attack.] **Do not wish to attack.** -> sect163",
         "// P9: label Wish->action (gate/divert kept)\n+ [Hold back.] **Hold back.** -> sect163")],
    98: [("str",
         "+ [Do not want to attack them and decide to try to dodge the second blowpipe dart.] **Do not want to attack them and decide to try to dodge the second blowpipe dart.** -> sect118",
         "// P9: label want-trim (gate/divert kept)\n+ [Dodge the second blowpipe dart.] **Dodge the second blowpipe dart.** -> sect118")],
    208: [("str",
          "+ [Do not wish to give it to the man, you can flee the cave with Banedon.] **Do not wish to give it to the man, you can flee the cave with Banedon.** -> sect270",
          "// P9: label Wish+splice (covers no-Oede too, gate/divert kept)\n+ [Flee the cave with Banedon.] **Flee the cave with Banedon.** -> sect270")],
    248: [("str",
          "+ [Do not want to buy the waistcoat or cannot afford to pay him 5 Gold Crowns.] **Do not want to buy the waistcoat or cannot afford to pay him 5 Gold Crowns.** -> sect274",
          "// P9: label want-trim (gate/divert kept)\n+ [Decline the waistcoat.] **Decline the waistcoat.** -> sect274")],
    267: [("str",
          "+ [Do not wish to attack.] **Do not wish to attack.** -> sect394",
          "// P9: label Wish->action (gate/divert kept)\n+ [Hold back.] **Hold back.** -> sect394")],
    344: [("str",
          "+ [Do not wish to give it to this unfortunate wretch, flee the cave.] **Do not wish to give it to this unfortunate wretch, flee the cave.** -> sect270",
          "// P9: label Wish+splice (covers no-Oede too, gate/divert kept)\n+ [Flee the cave.] **Flee the cave.** -> sect270")],
    132: [("str",
          "+ [Towards the noise.] **Towards the noise.** -> sect195",
          "// P9: label verb+direction (source go west, gate/divert kept)\n+ [Go west towards the noise.] **Go west towards the noise.** -> sect195")],
    150: [("str",
          "+ [Towards the stairs.] **Towards the stairs.** -> sect93\n+ [Towards the door.] **Towards the door.** -> sect122",
          "// P9: labels verb+direction (source go east/west, gates/diverts kept)\n+ [Go east towards the stairs.] **Go east towards the stairs.** -> sect93\n+ [Go west towards the door.] **Go west towards the door.** -> sect122")],
    322: [("str",
          "+ [Prefer to ignore the drum and escape out onto the platform.] **Prefer to ignore the drum and escape out onto the platform.** -> sect387",
          "// P9: label filler-drop (gate/divert kept)\n+ [Ignore the drum and escape out onto the platform.] **Ignore the drum and escape out onto the platform.** -> sect387")],
    226: [("str",
          "+ [Evade before they have a chance to strike at you by running back up to stairs.] **Evade before they have a chance to strike at you by running back up to stairs.** -> sect209",
          "// P9: typo up-to->up-the (source typo, gate/divert kept)\n+ [Evade before they have a chance to strike at you by running back up the stairs.] **Evade before they have a chance to strike at you by running back up the stairs.** -> sect209")],
    215: [("str",
          "+ {has_copper() == 0} [Run back up the stairs.] **Run back up the stairs.** -> sect375",
          "// P9: label +attack (gate/divert kept, 375 is combat)\n+ {has_copper() == 0} [Run back up the stairs and attack the guards.] **Run back up the stairs and attack the guards.** -> sect375")],
    66: [("str",
         "+ [Jump back into the palace gardens.] **Jump back into the palace gardens.** -> sect149",
         "// P9: label +destination (source trophy room, gate/divert kept)\n+ [Jump back into the palace gardens and try the trophy room.] **Jump back into the palace gardens and try the trophy room.** -> sect149")],
    195: [("str",
          "+ [Leave the chamber.] **Leave the chamber.** -> sect30",
          "// P9: label +retrace (source full, gate/divert kept)\n+ [Leave the chamber and retrace your steps.] **Leave the chamber and retrace your steps.** -> sect30")],
    216: [("str",
          "+ [Try to reason.] **Try to reason.** -> sect284",
          "// P9: label +crowd (source names crowd, gate/divert kept)\n+ [Reason with the crowd.] **Reason with the crowd.** -> sect284")],
    382: [("str",
          "+ {has_ever_pendant() == 0} [Do not have this Special Item.] **Do not have this Special Item.** -> sect294",
          "// P9: label history-accurate (gate/divert kept)\n+ {has_ever_pendant() == 0} [Never received the Pendant.] **Never received the Pendant.** -> sect294")],
    137: [("str",
          "~ require_meal(1)\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n// P3: offer laumspur after meal",
          "// P9: meal feedback (ate/hunt/starve)\n~ temp _m137 = require_meal(1)\n{ _m137 == 1:\n    **Ate 1 Meal (or Laumspur).**\n}\n{ _m137 == 2:\n    **Hunting sustains you (no Meal needed).**\n}\n{ _m137 == 0:\n    **No Meal: -3 END.**\n}\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n// P3: offer laumspur after meal")],
    320: [("str",
          "~ require_meal(0)\n~ check_death()\n{lw_dead:\n    -> game_over\n}",
          "// P9: meal feedback (wasteland, Hunting barred)\n~ temp _m320 = require_meal(0)\n{ _m320 == 1:\n    **Ate 1 Meal (or Laumspur).**\n}\n{ _m320 == 0:\n    **No Meal: -3 END.**\n}\n~ check_death()\n{lw_dead:\n    -> game_over\n}")],
}


def move_162_info(errors, patched, skipped):
    # P9: move trailing immune/one-arm info line before RNT/combat (no prose embed;
    # match by short prefix, move whole line as found).
    from lw_common import split_knots, read_text, write_text
    prefix = "These creatures are immune to Mindblast."
    anchor = "Steamspiders: COMBAT SKILL 10 ENDURANCE 35"
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        if "=== sect162 ===" not in text:
            continue
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        k = knots.get(162, "")
        if not k:
            continue
        if "// P9: immune/one-arm info moved" in k:
            skipped.append(162)
            return
        lines = k.splitlines(keepends=True)
        info_idx = next((i for i, ln in enumerate(lines) if ln.startswith(prefix)), None)
        anchor_idx = next((i for i, ln in enumerate(lines) if anchor in ln), None)
        if info_idx is None or anchor_idx is None:
            errors.append("sect162 info/anchor line missing")
            return
        if info_idx < anchor_idx:
            skipped.append(162)
            return
        info_line = lines.pop(info_idx)
        # Re-find anchor after pop (indices shift if info was before, but it was after).
        anchor_idx = next((i for i, ln in enumerate(lines) if anchor in ln), None)
        lines.insert(anchor_idx + 1, "// P9: immune/one-arm info moved before RNT/combat (was trailing, one-arm bypassed)\n")
        lines.insert(anchor_idx + 2, info_line)
        knots[162] = "".join(lines)
        out = [head]
        for sid, _s, _e in spans:
            out.append(knots[sid])
        write_text(p, "".join(out))
        patched.append(162)


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P9 marker (bug)",
                              draft_hint="run draft.py --book 05 first")
    if res is None:
        return 1
    patched, skipped = res
    move_162_info(errors, patched, skipped)
    # Verification gates (presence, not full semantics).
    from lw_common import split_knots, read_text
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    checks = [
        (156, "has_disc(MindOverMatter) and has_disc(SixthSense)", "156 AND gate"),
        (161, "~ lw_dead = 0\n", "161 revive"),
        (161, "b5_restore_half()", "161 half"),
        (63, "offer_b5_bleed_cure", "63 cure"),
        (14, "_r14 = b5_restore()", "14 restore"),
        (310, "had310c", "310 exclusive"),
        (19, "b5_count_backpack_nonmeal", "19 count gate"),
        (2, "had2arm", "2 arm gate"),
        (10, "_c10 = b5_confiscate()", "10 confiscate gate"),
        (69, "_c69 = b5_confiscate()", "69 confiscate gate"),
        (176, "_c176 = b5_confiscate()", "176 confiscate gate"),
        (169, "b5_has_sash == 0", "169 sash gate"),
        (40, "had40g", "40 gold gate"),
        (85, "[Hold back.]", "85 label"),
        (333, "P9: P5 !Sword warning removed", "333 warn removed"),
    ]
    for sid, sub, msg in checks:
        if sub not in tables.get(sid, ""):
            errors.append(f"sect{sid} {msg} missing ({sub!r})")
    # 333 warning must be gone.
    k333 = tables.get(333, "")
    if "without the Sommerswerd this fight is far deadlier" in k333:
        errors.append("sect333 false warning still present")
    # 161 revive must precede bleed tick.
    k161 = tables.get(161, "")
    if k161.find("~ lw_dead = 0") > k161.find("~ b5_bleed_tick()") and "~ b5_bleed_tick()" in k161:
        errors.append("sect161 revive still after bleed tick")
    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        return 1
    print(f"enrich_p9: patched={sorted(patched)} skipped={sorted(skipped)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
