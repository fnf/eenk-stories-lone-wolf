#!/usr/bin/env python3
"""P10 review-fix enrichment for Book 4 draft (idempotent, stdlib only).

13 label knots (40/54/38/276/254/290/335/279/143/182/113/139/258)
+ sect133 bold-split repair + flawless potion gate + sect272 loud
print. Section numbers, stat numbers and Ink code templates only.
Match patterns avoid prose (Ink code context + divert targets +
P2/P5/P7/P9 markers). Emitted Ink uses bare **bold** (guarded by
tools/fix_bold_cond.py later in the pipeline).

Idempotent: label knots already containing `// P10:` skip explicit
ops; custom 133/272 ops check their own `// P10:` sub-markers.
Fails loudly (exit 1) if any expected pattern is missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). Custom two-variant anchors follow the
book03 P14 pattern (guarded-first; fresh and incremental builds
converge after fix_bold_cond).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import (split_knots, read_text, write_text,
                       load_chunks, save_chunks, get_knot_span,
                       DEFAULT_CHUNKS as CHUNKS)
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK04 = HERE.parent
FULL = BOOK04 / "build" / "full"

MARKER = "// P10:"
BP = '{"\"}'  # bold-cond prefix (fix_bold_cond.py adds to bare **)

# Each op: ("str", old, new) exact-once per knot. Labels are mid-line
# **...** (fix_bold_cond only touches line-start **), so anchors are
# identical in fresh and incremental builds. New carries `// P10:`.
PATCHES = {
    38: [("str",
          "+ [Riding full speed for Ruanon.] **Riding full speed for Ruanon.** -> sect297",
          "// P10: imperative mood (parity with Avoid leg)\n"
          "+ [Ride full speed for Ruanon.] **Ride full speed for Ruanon.** -> sect297")],
    40: [("str",
          "+ {has_disc(Tracking) and rank_aspirant_plus() == 1} [And if you have reached the Kai rank of Aspirant or higher.] **And if you have reached the Kai rank of Aspirant or higher.** -> sect349",
          "// P10: core-action (drop conditional-wish prefix, name Tracking+rank; parity P9-70)\n"
          "+ {has_disc(Tracking) and rank_aspirant_plus() == 1} [Tracking and Aspirant rank or higher.] **Tracking and Aspirant rank or higher.** -> sect349")],
    54: [("str",
          "+ {has_disc(Healing) and rank_warmarn_plus() == 1} [The Kai Discipline of Healing and you have reached the Kai rank of Warmarn.] **The Kai Discipline of Healing and you have reached the Kai rank of Warmarn.** -> sect4",
          "// P10: core-action (drop wish-prefix; parity P9-70)\n"
          "+ {has_disc(Healing) and rank_warmarn_plus() == 1} [Healing and Warmarn rank or higher.] **Healing and Warmarn rank or higher.** -> sect4")],
    113: [("str",
           "+ [Try to sneak.] **Try to sneak.** -> sect316",
           "// P10: clarify object (vague vs detailed siblings)\n"
           "+ [Try to sneak past the bandits.] **Try to sneak past the bandits.** -> sect316")],
    139: [("str",
           "+ [Still ride east towards the town of Eshnar.] **Still ride east towards the town of Eshnar.** -> sect92",
           "// P10: filler drop (parity with Send/Wait legs)\n"
           "+ [Ride east towards the town of Eshnar.] **Ride east towards the town of Eshnar.** -> sect92")],
    143: [("str",
           "+ [Evade] **Evade** -> sect87",
           "// P10: terminal period (only free labels lacking it)\n"
           "+ [Evade.] **Evade.** -> sect87"),
          ("str",
           "+ [Fight on] **Fight on**",
           "// P10: terminal period (parity with Evade leg)\n"
           "+ [Fight on.] **Fight on.**")],
    182: [("str",
           "+ {has_disc(Tracking) or has_disc(Hunting)} [Give chase and have either the Kai Discipline of Tracking or Hunting.] **Give chase and have either the Kai Discipline of Tracking or Hunting.** -> sect332",
           "// P10: discipline-only (action+gate mix; OR-gate parity 87/224/244; Give chase leg stays)\n"
           "+ {has_disc(Tracking) or has_disc(Hunting)} [The Kai Discipline of Tracking or Hunting.] **The Kai Discipline of Tracking or Hunting.** -> sect332")],
    254: [("str",
           "+ [Alternatively you can enter the south tunnel.] **Alternatively you can enter the south tunnel.** -> sect101",
           "// P10: filler drop (symmetric with east-tunnel leg)\n"
           "+ [Enter the south tunnel.] **Enter the south tunnel.** -> sect101")],
    258: [("str",
           "+ {special ? Medallion == 0 and has_disc(Camouflage) and rank_guardian_plus() == 1} [The Kai Discipline of Camouflage.] **The Kai Discipline of Camouflage.** -> sect49",
           "// P10: name rank (gate misleads; parity P9-70)\n"
           "+ {special ? Medallion == 0 and has_disc(Camouflage) and rank_guardian_plus() == 1} [Camouflage and Guardian rank or higher.] **Camouflage and Guardian rank or higher.** -> sect49")],
    276: [("str",
           "+ [You run back to the ladder.] **You run back to the ladder.** -> sect26",
           "// P10: imperative mood (parity with Stand leg)\n"
           "+ [Run back to the ladder.] **Run back to the ladder.** -> sect26")],
    279: [("str",
           "+ {b4_has_dval_sword == 1} [Captain D'Val's sword.] **Captain D'Val's sword.** -> sect327",
           "// P10: capitalize Sword (parity sect57)\n"
           "+ {b4_has_dval_sword == 1} [Captain D'Val's Sword.] **Captain D'Val's Sword.** -> sect327")],
    290: [("str",
           "+ [Your hand extended in a gesture of friendship.] **Your hand extended in a gesture of friendship.** -> sect78",
           "// P10: imperative mood (noun phrase vs Signal/Try legs)\n"
           "+ [Extend your hand in friendship.] **Extend your hand in friendship.** -> sect78")],
    335: [("str",
           "+ [You will have to launch a surprise attack on the guard.] **You will have to launch a surprise attack on the guard.** -> sect147",
           "// P10: core-action (wordy vs discipline labels)\n"
           "+ [Launch a surprise attack on the guard.] **Launch a surprise attack on the guard.** -> sect147")],
}


def _swap(knot, olds, new, label, errors):
    """Replace exactly one of `olds` variants with `new`; else error."""
    for old in olds:
        if knot.count(old) == 1:
            return knot.replace(old, new, 1), True
    errors.append(f"{label} anchor found 0x (want 1x of {len(olds)} variants)")
    return knot, False


P9_MARK = "// P9: understatement fix (any loss routes 17 terminal death)"
P10_BOLD_MARK = "// P10: bold repair (P9 marker split **...**, comment to EOL)"
WARN_FIXED = "**Warning: any END loss here, even on evade, means death.**"


def patch_133(data, errors, patched):
    sid = 133
    fn, s, e = get_knot_span(data, CHUNKS, sid)
    if fn is None:
        errors.append("sect133 missing")
        return
    knot = data[fn][s:e]
    changed = False
    # --- bold repair (two guarded/bare variants + P9-fixed-source form).
    if P10_BOLD_MARK not in knot:
        olds = [
            # A: incremental build (fix_bold already guarded the split 1st line).
            (f'{BP}**Warning: {P9_MARK}\n'
             'any END loss here, even on evade, means death.**'),
            # B: fresh build with P9 source fix (marker on own line, bare).
            (f'{P9_MARK}\n{WARN_FIXED}'),
            # C: defensive — fresh build with pre-fix P9 (bare split).
            (f'**Warning: {P9_MARK}\n'
             'any END loss here, even on evade, means death.**'),
        ]
        new_guarded = (f'{P9_MARK}\n{P10_BOLD_MARK}\n{BP}{WARN_FIXED}')
        new_bare = (f'{P9_MARK}\n{P10_BOLD_MARK}\n{WARN_FIXED}')
        if knot.count(olds[0]) == 1:
            knot = knot.replace(olds[0], new_guarded, 1)
            changed = True
        elif knot.count(olds[1]) == 1:
            knot = knot.replace(olds[1], new_bare, 1)
            changed = True
        elif knot.count(olds[2]) == 1:
            knot = knot.replace(olds[2], new_bare, 1)
            changed = True
        else:
            errors.append("sect133 bold anchor found 0x (want 1x of 3 variants)")
            return
    # --- flawless potion gate (code-only, identical fresh/incremental).
    if "lost133 == 0" not in knot:
        old = ("// P3: heal-post win-only (flagged above, potions cannot mask flawless)\n"
               '{combat_result == "win" and lw_dead == 0:\n'
               "-> offer_healing_potion ->\n"
               "-> offer_laumspur_potion ->\n"
               "}")
        new = ("// P3: heal-post win-only (flagged above, potions cannot mask flawless)\n"
               "// P10: skip potions on flawless-fail path (lost133->17 wastes doses)\n"
               '{combat_result == "win" and lw_dead == 0 and lost133 == 0:\n'
               "-> offer_healing_potion ->\n"
               "-> offer_laumspur_potion ->\n"
               "}")
        knot, ok = _swap(knot, [old], new, "sect133 potion gate", errors)
        if not ok:
            return
        changed = True
    if changed:
        data[fn] = data[fn][:s] + knot + data[fn][e:]
        patched.append(sid)


def patch_272(data, errors, patched):
    sid = 272
    fn, s, e = get_knot_span(data, CHUNKS, sid)
    if fn is None:
        errors.append("sect272 missing")
        return
    knot = data[fn][s:e]
    submark = "// P10: loud result (auto-loss leg was silent when armed"
    if submark in knot:
        return
    olds = [
        ("    { had_weapons272 == 0:\n"
         f"        {BP}**No Weapons to lose.**\n"
         "    }\n"
         "    -> lost272"),
        ("    { had_weapons272 == 0:\n"
         "        **No Weapons to lose.**\n"
         "    }\n"
         "    -> lost272"),
    ]
    new = ("    { had_weapons272 == 0:\n"
           "        **No Weapons to lose.**\n"
           "    }\n"
           "    // P10: loud result (auto-loss leg was silent when armed; lost272 only prints now-state)\n"
           "    { had_weapons272 >= 1:\n"
           "        **Lost one Weapon.**\n"
           "    }\n"
           "    -> lost272")
    knot, ok = _swap(knot, olds, new, "sect272 loud print", errors)
    if not ok:
        return
    data[fn] = data[fn][:s] + knot + data[fn][e:]
    patched.append(sid)


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P10 marker (bug)",
                              draft_hint="run draft.py --book 04 first")
    if res is None:
        return 1
    patched, skipped = res
    data = load_chunks(FULL, CHUNKS)
    custom_patched = []
    patch_133(data, errors, custom_patched)
    patch_272(data, errors, custom_patched)
    if not errors:
        save_chunks(FULL, data)
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    checks = [
        (38, "[Ride full speed for Ruanon.]", "sect38 imperative label missing"),
        (40, "[Tracking and Aspirant rank or higher.]", "sect40 core-action label missing"),
        (54, "[Healing and Warmarn rank or higher.]", "sect54 core-action label missing"),
        (113, "[Try to sneak past the bandits.]", "sect113 clarified label missing"),
        (139, "[Ride east towards the town of Eshnar.]", "sect139 filler-drop label missing"),
        (143, "[Evade.]", "sect143 Evade period missing"),
        (143, "[Fight on.]", "sect143 Fight-on period missing"),
        (182, "[The Kai Discipline of Tracking or Hunting.]", "sect182 discipline-only label missing"),
        (254, "[Enter the south tunnel.]", "sect254 filler-drop label missing"),
        (258, "[Camouflage and Guardian rank or higher.]", "sect258 rank label missing"),
        (276, "[Run back to the ladder.]", "sect276 imperative label missing"),
        (279, "[Captain D'Val's Sword.]", "sect279 caps label missing"),
        (290, "[Extend your hand in friendship.]", "sect290 imperative label missing"),
        (335, "[Launch a surprise attack on the guard.]", "sect335 core-action label missing"),
        (133, "any END loss here, even on evade, means death.", "sect133 repaired warning missing"),
        (133, "lost133 == 0", "sect133 potion gate missing"),
        (272, "**Lost one Weapon.**", "sect272 loud print missing"),
    ]
    for sid, needle, msg in checks:
        if needle not in tables.get(sid, ""):
            errors.append(msg)
    negs = [
        (38, "[Riding full speed", "sect38 old gerund remains"),
        (40, "[And if you have reached", "sect40 old wish-prefix remains"),
        (54, "and you have reached the Kai rank of Warmarn", "sect54 old wish-prefix remains"),
        (113, "[Try to sneak.]", "sect113 old vague label remains"),
        (139, "[Still ride east", "sect139 old filler remains"),
        (143, "**Evade** ->", "sect143 old Evade remains"),
        (143, "**Fight on**\n", "sect143 old Fight-on remains"),
        (182, "[Give chase and have either", "sect182 old mixed label remains"),
        (254, "[Alternatively you can", "sect254 old filler remains"),
        (258, "} [The Kai Discipline of Camouflage.]", "sect258 old rankless label remains"),
        (276, "[You run back", "sect276 old declarative remains"),
        (279, "D'Val's sword.]", "sect279 old lowercase remains"),
        (290, "[Your hand extended", "sect290 old noun-phrase remains"),
        (335, "[You will have to launch", "sect335 old wordy label remains"),
        (133, "**Warning: // P9:", "sect133 split bold remains"),
    ]
    for sid, needle, msg in negs:
        if needle in tables.get(sid, ""):
            errors.append(msg)
    # 133 notice gate substring must survive (qa_config notice_texts).
    if "any END loss here" not in tables.get(133, ""):
        errors.append("sect133 notice substring lost (QA gate)")
    # 291 Camouflage leg must be untouched (per-knot safety for 258 edit).
    if "[The Kai Discipline of Camouflage.]" not in tables.get(291, ""):
        errors.append("sect291 Camouflage leg clobbered (258 overreach)")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p10: explicit patched={sorted(patched)} skipped={sorted(skipped)} custom={sorted(custom_patched)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p10: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
