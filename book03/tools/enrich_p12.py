#!/usr/bin/env python3
"""P12 review round for Book 3 draft (idempotent, stdlib only).

Review round 4 (0 divert, TODO 0):
- Sect158 single-round: Alether pre-offer + post-compare clear (all other
  combats offer Alether; 158 manual effective_cs benefits, was missing).
- Sect16 crush: RedLaumspur discard branch (completeness, unreachable pre-233)
  + Dropped prints on all 24 legs (parity with 119/223 salvage).
- Armed gates: 150 drops dead Sword disjunct (pre-diverted to 120) + adds
  MagicSpear; 244/277 add MagicSpear (weapon-like Special, unarmed=0).
- Feedback: 79 Graveweed drop, 18 wielded drop, 49 backpack-loss,
  10/38 backpack-gain prints (parity with 157/196 P9 drops).
- Sect137 partial-MB: +1 moved after offer_alether (minimal mutation window).
- Heal-post guards: 164/200/208 first-phase win-leg + 296 win/timeout gain
  lw_dead==0 (consistency with all other combats; win implies alive).
- Comments: 180 P2 flawless->lost fix, 86 WS-scope verified note.
- Verified no-change: 88 no-evade (source), Furs/Tent no cold bonus,
  29/146 sequential RNT (works), long knots (QA wrapped PASS).

No book sentences embedded. Match patterns use code context only
(section numbers + regex + divert targets + mech funcs).

Workflow:
    python tools/draft_book03.py --force
    python tools/p2_toolkit_patch.py
    python tools/enrich_p2.py
    ... (p3..p11)
    python tools/p12_toolkit_patch.py
    python tools/enrich_p12.py
    <inklecate> build/full/book03_full.ink

Idempotent: skips knots with // P12:. Fails loudly (exit 1)
if expected pattern missing.

Wave 4: per-book op LIST + bespoke logic over shared transforms (tools/lw_ops.py; harness: tools/lw_common.py).
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import load_chunks, save_chunks, get_knot_span, inbound_map, DEFAULT_CHUNKS as CHUNKS

HERE = Path(__file__).resolve().parent
BOOK03 = HERE.parent
FULL = BOOK03 / "build" / "full"


MARKER = "// P12:"
TODO_RE = re.compile(r"//\s*TODO\(([^)]+)\)")


def main():
    for fn in CHUNKS:
        if not (FULL / fn).exists():
            print(f"ERROR: missing {FULL / fn}", file=sys.stderr)
            return 1
    data = load_chunks(FULL, CHUNKS)
    errors = []
    patched = 0

    # Phase A: 158 Alether pre + clear post.
    fn, s, e = get_knot_span(data, CHUNKS, 158)
    if fn is None:
        errors.append("sect158 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect158 P12 present, skip")
        else:
            old_pre = ("~ combat_result = \"\"\n"
                       "~ temp r1_cs = effective_cs(0)")
            if old_pre not in knot:
                errors.append("sect158 missing pre anchor")
            else:
                new_pre = ("~ combat_result = \"\"\n"
                           "// P12: Alether pre-offer (all combats offer, manual effective_cs benefits)\n"
                           "-> offer_alether ->\n"
                           "~ temp r1_cs = effective_cs(0)")
                knot = knot.replace(old_pre, new_pre, 1)
                old_post = "~ end_section_healing(1) // P11: single-round combat, no Healing +1 (was 0)"
                if old_post not in knot:
                    errors.append("sect158 missing post anchor")
                else:
                    new_post = ("~ clear_alether() // P12: one-combat clear (post-compare)\n"
                                + old_post)
                    knot = knot.replace(old_post, new_post, 1)
                    data[fn] = data[fn][:s] + knot + data[fn][e:]
                    patched += 1

    # Phase B: 16 Red discard + Dropped prints.
    fn, s, e = get_knot_span(data, CHUNKS, 16)
    if fn is None:
        errors.append("sect16 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect16 P12 present, skip")
        else:
            # B1: Red branch after LaumspurPotion discard, before Graveweed.
            old_red = ("+ {pack ? LaumspurPotion} [Discard LaumspurPotion] **Discard LaumspurPotion** ->\n"
                       "    ~ pack -= LaumspurPotion\n"
                       "    ~ laumspur_potion = 0\n"
                       "    ~ crushed16 = crushed16 + 1\n"
                       "    -> crush16\n"
                       "+ {pack ? GraveweedPotion} [Discard GraveweedPotion]")
            if old_red not in knot:
                errors.append("sect16 missing Red anchor")
            else:
                new_red = ("+ {pack ? LaumspurPotion} [Discard LaumspurPotion] **Discard LaumspurPotion** ->\n"
                           "    ~ pack -= LaumspurPotion\n"
                           "    ~ laumspur_potion = 0\n"
                           "    ~ crushed16 = crushed16 + 1\n"
                           "    -> crush16\n"
                           "// P12: Red discard (completeness, unreachable pre-233)\n"
                           "+ {pack ? RedLaumspur} [Discard RedLaumspur] **Discard RedLaumspur** ->\n"
                           "    ~ pack -= RedLaumspur\n"
                           "    ~ red_laumspur = 0\n"
                           "    ~ crushed16 = crushed16 + 1\n"
                           "    -> crush16\n"
                           "+ {pack ? GraveweedPotion} [Discard GraveweedPotion]")
                knot = knot.replace(old_red, new_red, 1)
                # B2: Dropped prints on all pack-discard legs (regex, named).
                pat = re.compile(
                    r"(^\+ \{pack \? (\w+)\} \[Discard (\w+)\] \*\*Discard \w+\*\* ->\n"
                    r"(?:    ~ .*\n)+?"
                    r"    ~ crushed16 = crushed16 \+ 1\n)"
                    r"(    -> crush16)",
                    re.M)
                def _add_drop(m):
                    item = m.group(2)
                    line = '    {""}**Dropped ' + item + '. Pack: {pack} Meals: {meals}.**\n'
                    return m.group(1) + line + m.group(4)
                knot2, n_sub = pat.subn(_add_drop, knot)
                # Meal leg (no pack item).
                old_meal = ("+ {meals > 0} [Discard Meal] **Discard Meal** ->\n"
                            "    ~ meals = meals - 1\n"
                            "    ~ crushed16 = crushed16 + 1\n"
                            "    -> crush16")
                if old_meal not in knot2:
                    errors.append("sect16 missing Meal anchor")
                else:
                    new_meal = ("+ {meals > 0} [Discard Meal] **Discard Meal** ->\n"
                                "    ~ meals = meals - 1\n"
                                "    ~ crushed16 = crushed16 + 1\n"
                                '    {""}**Dropped Meal. Pack: {pack} Meals: {meals}.**\n'
                                "    -> crush16")
                    knot2 = knot2.replace(old_meal, new_meal, 1)
                    # Marker comment at picker head.
                    # P15: p8 now guards col-0 (baed62e), so match the guard
                    # first; bare-substring replace would orphan {"\"} onto
                    # the marker line (extra blank line in output).
                    old_head_bare = "**Crushed {crushed16}/2. Pack {pack} Meals {meals}.**"
                    old_head_guarded = '{"\"}' + old_head_bare
                    head_marker = "// P12: Dropped prints (parity with 119/223 salvage)\n"
                    head_ok = True
                    if old_head_guarded in knot2:
                        knot2 = knot2.replace(old_head_guarded,
                            head_marker + old_head_guarded, 1)
                    elif old_head_bare in knot2:
                        knot2 = knot2.replace(old_head_bare,
                            head_marker + old_head_bare, 1)
                    else:
                        errors.append("sect16 missing Crushed head anchor")
                        head_ok = False
                    if head_ok and n_sub != 24:
                        errors.append(f"sect16 Dropped legs want 24 got {n_sub}")
                    elif head_ok:
                        data[fn] = data[fn][:s] + knot2 + data[fn][e:]
                        patched += 1

    # Phase C: armed gates 150/244/277.
    fn, s, e = get_knot_span(data, CHUNKS, 150)
    if fn is None:
        errors.append("sect150 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect150 P12 present, skip")
        else:
            old = "+ {LIST_COUNT(weapons) > 0 or has_sommerswerd() == 1} [Attack with a weapon.] **Attack with a weapon.** -> sect18"
            if old not in knot:
                errors.append("sect150 missing gate anchor")
            else:
                new = ("// P12: Sword pre-diverted to 120 (dead disjunct dropped), MagicSpear weapon-like added\n"
                       "+ {LIST_COUNT(weapons) > 0 or special ? MagicSpear} [Attack with a weapon.] **Attack with a weapon.** -> sect18")
                knot = knot.replace(old, new, 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                patched += 1
    for sid, label in [(244, "statue"), (277, "outcrop")]:
        fn, s, e = get_knot_span(data, CHUNKS, sid)
        if fn is None:
            errors.append(f"sect{sid} missing")
            continue
        knot = data[fn][s:e]
        if MARKER in knot:
            print(f"sect{sid} P12 present, skip")
            continue
        old = "+ {LIST_COUNT(weapons) > 0 or has_sommerswerd() == 1} [Strike"
        if old not in knot:
            errors.append(f"sect{sid} missing gate anchor")
            continue
        new = ("// P12: MagicSpear weapon-like added (unarmed=0, parity with lose_wielded)\n"
               "+ {LIST_COUNT(weapons) > 0 or has_sommerswerd() == 1 or special ? MagicSpear} [Strike")
        knot = knot.replace(old, new, 1)
        data[fn] = data[fn][:s] + knot + data[fn][e:]
        patched += 1

    # Phase D: feedback prints 79/18/49/10/38.
    fn, s, e = get_knot_span(data, CHUNKS, 79)
    if fn is None:
        errors.append("sect79 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect79 P12 present, skip")
        else:
            old = "~ pack -= GraveweedPotion\n"
            if old not in knot:
                errors.append("sect79 missing anchor")
            else:
                knot = knot.replace(old,
                    old + "// P12: drop feedback (parity with 157 Gallowbrush)\n**Dropped Graveweed Potion.**\n", 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                patched += 1
    fn, s, e = get_knot_span(data, CHUNKS, 18)
    if fn is None:
        errors.append("sect18 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect18 P12 present, skip")
        else:
            old = "~ lose_wielded_weapon()\n"
            if old not in knot:
                errors.append("sect18 missing anchor")
            else:
                knot = knot.replace(old,
                    old + "// P12: drop feedback (toolkit func silent, parity with 196)\n**Dropped wielded weapon.**\n", 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                patched += 1
    fn, s, e = get_knot_span(data, CHUNKS, 49)
    if fn is None:
        errors.append("sect49 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect49 P12 present, skip")
        else:
            old = "~ lose_backpack()\n"
            if old not in knot:
                errors.append("sect49 missing anchor")
            else:
                knot = knot.replace(old,
                    old + "// P12: loss feedback (toolkit func silent)\n**Lost Backpack and contents.**\n", 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                patched += 1
    fn, s, e = get_knot_span(data, CHUNKS, 10)
    if fn is None:
        errors.append("sect10 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect10 P12 present, skip")
        else:
            old = ("// P4: auto Backpack recover (idempotent)\n"
                   "~ gain_backpack()\n")
            if old not in knot:
                errors.append("sect10 missing anchor")
            else:
                new = ("// P4: auto Backpack recover (idempotent)\n"
                       "// P12: gain feedback (only when actually gained)\n"
                       "{ has_backpack == 0:\n"
                       "    ~ gain_backpack()\n"
                       '    {""}**Took Backpack.**\n'
                       "}\n")
                knot = knot.replace(old, new, 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                patched += 1
    fn, s, e = get_knot_span(data, CHUNKS, 38)
    if fn is None:
        errors.append("sect38 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect38 P12 present, skip")
        else:
            old = ("{ has_backpack == 0:\n"
                   "    ~ gain_backpack()\n"
                   "}")
            if old not in knot:
                errors.append("sect38 missing anchor")
            else:
                new = ("{ has_backpack == 0:\n"
                       "    ~ gain_backpack()\n"
                       '    {""}**Took Backpack.** // P12: gain feedback\n'
                       "}")
                knot = knot.replace(old, new, 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                patched += 1

    # Phase E: 137 partial-MB +1 after offer.
    fn, s, e = get_knot_span(data, CHUNKS, 137)
    if fn is None:
        errors.append("sect137 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect137 P12 present, skip")
        else:
            old = ("// P2: partial MB +1 only (imm=1 blocks +2, net +1; win->28)\n"
                   "{ has_disc(Mindblast):\n"
                   "    ~ lw_cs = lw_cs + 1\n"
                   "}\n"
                   "// P5-DONE: offer Alether pre-combat\n"
                   "-> offer_alether ->\n"
                   "-> combat(\"Ice Barbarian + Doomwolf\", 30, 30, 0, 0, 1) ->")
            if old not in knot:
                errors.append("sect137 missing anchor")
            else:
                new = ("// P2: partial MB +1 only (imm=1 blocks +2, net +1; win->28)\n"
                       "// P5-DONE: offer Alether pre-combat\n"
                       "-> offer_alether ->\n"
                       "// P12: +1 after offer (minimal mutation window, no early divert)\n"
                       "{ has_disc(Mindblast):\n"
                       "    ~ lw_cs = lw_cs + 1\n"
                       "}\n"
                       "-> combat(\"Ice Barbarian + Doomwolf\", 30, 30, 0, 0, 1) ->")
                knot = knot.replace(old, new, 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                patched += 1

    # Phase F: heal-post dead-guards 164/200/208 win-leg + 296.
    for sid in [164, 200, 208]:
        fn, s, e = get_knot_span(data, CHUNKS, sid)
        if fn is None:
            errors.append(f"sect{sid} missing")
            continue
        knot = data[fn][s:e]
        if MARKER in knot:
            print(f"sect{sid} P12 present, skip")
            continue
        old = ("- combat_result == \"win\":\n"
               "    // P10: red-heal (Red +5 post-combat)\n"
               "// P6: heal-post win-leg (first-phase kill)\n"
               "    -> offer_healing_potion ->\n"
               "    -> offer_laumspur_potion ->\n"
               "-> offer_red_laumspur -> // P10: red-heal (+5)")
        if old not in knot:
            errors.append(f"sect{sid} missing win-leg anchor")
            continue
        new = ("- combat_result == \"win\":\n"
               "    // P10: red-heal (Red +5 post-combat)\n"
               "// P6: heal-post win-leg (first-phase kill)\n"
               "    // P12: dead guard (consistency, win implies alive)\n"
               "    { lw_dead == 0:\n"
               "    -> offer_healing_potion ->\n"
               "    -> offer_laumspur_potion ->\n"
               "-> offer_red_laumspur -> // P10: red-heal (+5)\n"
               "    }")
        knot = knot.replace(old, new, 1)
        data[fn] = data[fn][:s] + knot + data[fn][e:]
        patched += 1
    fn, s, e = get_knot_span(data, CHUNKS, 296)
    if fn is None:
        errors.append("sect296 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect296 P12 present, skip")
        else:
            old = "{combat_result == \"win\" or combat_result == \"timeout\":"
            if old not in knot:
                errors.append("sect296 missing anchor")
            else:
                knot = knot.replace(old,
                    "{(combat_result == \"win\" or combat_result == \"timeout\") and lw_dead == 0: // P12: dead guard (consistency)", 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                patched += 1

    # Phase G: comments 180/86.
    fn, s, e = get_knot_span(data, CHUNKS, 180)
    if fn is None:
        errors.append("sect180 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect180 P12 present, skip")
        else:
            old = "// P2: Fenor ally -3 foe/round via combat_ally (flawless->129 else->70 kept)"
            if old not in knot:
                errors.append("sect180 missing anchor")
            else:
                knot = knot.replace(old,
                    "// P2: Fenor ally -3 foe/round via combat_ally (lost->129 else->70 kept) // P12: comment fix (was inverted)", 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                patched += 1
    fn, s, e = get_knot_span(data, CHUNKS, 86)
    if fn is None:
        errors.append("sect86 missing")
    else:
        knot = data[fn][s:e]
        if MARKER in knot:
            print("sect86 P12 present, skip")
        else:
            old = "// P6: WS Dagger/Sword only (Bone maps Sword, single-in 15)"
            if old not in knot:
                errors.append("sect86 missing anchor")
            else:
                knot = knot.replace(old,
                    old + " // P12: verified (using Dagger/Bone per source, other-WS denied correct)", 1)
                data[fn] = data[fn][:s] + knot + data[fn][e:]
                patched += 1

    # Asserts: 86 single-in 15; 150 inbound; 10 gain preserved.
    inbound = inbound_map(data)
    src86 = sorted(set(inbound.get(86, [])))
    if src86 != [15]:
        errors.append(f"sect86 inbound want [15] got {src86}")
    # 16 Red count: exactly 1 RedLaumspur discard branch.
    fn16, s16, e16 = get_knot_span(data, CHUNKS, 16)
    if fn16 is not None:
        n_red = data[fn16][s16:e16].count("[Discard RedLaumspur]")
        if n_red != 1:
            errors.append(f"sect16 Red branches want 1 got {n_red}")

    # TODO audit (must stay 0).
    total_todo = 0
    for ffn in CHUNKS:
        total_todo += len(TODO_RE.findall(data[ffn]))

    if errors:
        for er in errors:
            print(f"ERROR: {er}", file=sys.stderr)
        return 1
    save_chunks(FULL, data)
    print(f"P12 done: patched={patched} TODO={total_todo}")
    if total_todo != 0:
        print(f"ERROR: TODO={total_todo} want 0", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
