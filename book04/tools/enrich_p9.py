#!/usr/bin/env python3
"""P9 review-fix enrichment for Book 4 draft (idempotent, stdlib only).

15 knots: typo/labels (209/246/253/289/344/23/133/274/70/161/135/232/252)
+ tools-aware drop (22) + empty-weapons print (272). Section numbers,
stat numbers and Ink code templates only. Match patterns avoid prose
(Ink code context + divert targets + P2/P5/P7/P8 markers). Emitted Ink
uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Idempotent: knots already containing `// P9:` skip explicit ops.
Fails loudly (exit 1) if any expected pattern is missing.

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

MARKER = "// P9:"

PATCHES = {
    22: [("str",
          "~ temp dropped22 = remove_one_backpack_item_or_meal()",
          "// P9: tools-aware drop (Pick/Shovel are 2-slot Backpack items; reachable via 269->145->162->117->22)\n"
          "~ temp dropped22 = remove_one_b4_incl_tools()"),
         ("str",
          "Dropped one item. Pack: {pack}. Meals: {meals}. Weapons: {weapons}.",
          "Dropped one item. Pack: {pack} Tools P{b4_has_pick}/S{b4_has_shovel} T{b4_torch_count}. Meals: {meals}. Weapons: {weapons}.")],
    23: [("str",
          "+ {pack ? Key == 0} [Do not.]",
          "// P9: label fix (truncated, possession-gate parity with 318/57)\n"
          "+ {pack ? Key == 0} [Do not possess a Brass Key.]"),
         ("str",
          "**Do not.**",
          "**Do not possess a Brass Key.**")],
    70: [("str",
          "+ {special ? Medallion == 0 and has_disc(Camouflage) and rank_guardian_plus() == 1} [The Kai Discipline of Camouflage and have reached the Kai Rank of Guardian or higher.]",
          "// P9: label shorten (85->38ch, at-cap margin)\n"
          "+ {special ? Medallion == 0 and has_disc(Camouflage) and rank_guardian_plus() == 1} [Camouflage and Guardian rank or higher.]"),
         ("str",
          "**The Kai Discipline of Camouflage and have reached the Kai Rank of Guardian or higher.**",
          "**Camouflage and Guardian rank or higher.**")],
    133: [("str",
           # P10 fix: match the full warning line so the marker lands on its
           # own line. The old mid-line insertion split **...** across a
           # newline (// comments to EOL), breaking bold + hiding from
           # bold_phantom QA (2nd line starts with prose, not **).
           "**Warning: any END loss here, even on evade, means failure.**",
           "// P9: understatement fix (any loss routes 17 terminal death)\n"
           "**Warning: any END loss here, even on evade, means death.**")],
    135: [("str",
           "+ [Counterattack the bandits in the hope that your bold action will scare them off.]",
           "// P9: label shorten (core-action, 80->24ch)\n"
           "+ [Counterattack the bandits.]"),
          ("str",
           "**Counterattack the bandits in the hope that your bold action will scare them off.**",
           "**Counterattack the bandits.**"),
          ("str",
           "+ [Detaching a group of ten rangers to follow you whilst sending the remainder off.]",
           "// P9: label shorten (gerund, 80->31ch)\n"
           "+ [Split the company and outrun them.]"),
          ("str",
           "**Detaching a group of ten rangers to follow you whilst sending the remainder off.**",
           "**Split the company and outrun them.**"),
          ("str",
           "+ [To try to reach the shelter of the Ruanon Forest before the bandits close in.]",
           "// P9: label shorten (infinitive, 77->26ch)\n"
           "+ [Make for the Ruanon Forest.]"),
          ("str",
           "**To try to reach the shelter of the Ruanon Forest before the bandits close in.**",
           "**Make for the Ruanon Forest.**")],
    161: [("str",
           "+ [Jump from the wagon and run to the right (Danger!).]",
           "// P9: verb symmetry (Leap/Leap, cf sect9/221)\n"
           "+ [Leap from the wagon and run to the right (Danger!).]"),
          ("str",
           "**Jump from the wagon and run to the right (Danger!).**",
           "**Leap from the wagon and run to the right (Danger!).**")],
    209: [("str",
           "The lance has tom through your cloak",
           "// P9: typo fix (source OCR tom->torn)\n"
           "The lance has torn through your cloak")],
    232: [],  # verified-no-change anchor (252 aligns to this; no edit)
    246: [("str",
           "+ {has_sommerswerd() == 1} [Still alive and you possess the Sommerswerd.]",
           "// P9: label short-form (parity with 168/296, core-action)\n"
           "+ {has_sommerswerd() == 1} [The Sommerswerd.]"),
          ("str",
           "**Still alive and you possess the Sommerswerd.**",
           "**The Sommerswerd.**"),
          ("str",
           "+ {has_sommerswerd() == 0} [Still alive but do not possess this Special Item.]",
           "+ {has_sommerswerd() == 0} [Do not possess this Special Item.]"),
          ("str",
           "**Still alive but do not possess this Special Item.**",
           "**Do not possess this Special Item.**")],
    252: [("str",
           "+ [Continue downstream and look for some other way of crossing the river.]",
           "// P9: unify to 232 to-cross (near-dup)\n"
           "+ [Continue downstream and look for some other way to cross the river.]"),
          ("str",
           "**Continue downstream and look for some other way of crossing the river.**",
           "**Continue downstream and look for some other way to cross the river.**")],
    253: [("str",
           "+ {rank_warmarn_plus() == 1} [Reached the Kai rank of Warmarn (you possess 8 Kai Disciplines).]",
           "// P9: de-digit (only digit labels in book; parity with 113 short)\n"
           "+ {rank_warmarn_plus() == 1} [Reached the Kai rank of Warmarn.]"),
          ("str",
           "**Reached the Kai rank of Warmarn (you possess 8 Kai Disciplines).**",
           "**Reached the Kai rank of Warmarn.**"),
          ("str",
           "+ {rank_warmarn_plus() == 0} [Yet to reach this level of training.]",
           "// P9: Yet-unify (parity with 209 Kai training)\n"
           "+ {rank_warmarn_plus() == 0} [Yet to reach this level of Kai training.]"),
          ("str",
           "**Yet to reach this level of training.**",
           "**Yet to reach this level of Kai training.**")],
    272: [("str",
           "{ LIST_COUNT(weapons) <= 1:\n"
           "    ~ remove_one_weapon()\n"
           "    { b4_has_dval_sword == 1 and not (weapons ? Sword):\n"
           "        ~ b4_has_dval_sword = 0\n"
           "    }\n"
           "    -> lost272\n"
           "}",
           "{ LIST_COUNT(weapons) <= 1:\n"
           "    // P9: empty-weapons parity (sect22 Nothing to drop)\n"
           "    ~ temp had_weapons272 = LIST_COUNT(weapons)\n"
           "    ~ remove_one_weapon()\n"
           "    { b4_has_dval_sword == 1 and not (weapons ? Sword):\n"
           "        ~ b4_has_dval_sword = 0\n"
           "    }\n"
           "    { had_weapons272 == 0:\n"
           "        **No Weapons to lose.**\n"
           "    }\n"
           "    -> lost272\n"
           "}")],
    274: [("str",
           "+ {pack ? Flask == 0} [Do not possess this Special Item.]",
           "// P9: Flask is Backpack not Special (parity with 73 item)\n"
           "+ {pack ? Flask == 0} [Do not possess this item.]"),
          ("str",
           # only the 274 occurrence: PATCHES are per-knot so safe
           "**Do not possess this Special Item.**",
           "**Do not possess this item.**")],
    289: [("str",
           "+ {rank_warmarn_plus() == 1} [Reached the Kai rank of Warmarn (you possess 8 Kai Disciplines).]",
           "// P9: de-digit (parity with 113 short)\n"
           "+ {rank_warmarn_plus() == 1} [Reached the Kai rank of Warmarn.]"),
          ("str",
           "**Reached the Kai rank of Warmarn (you possess 8 Kai Disciplines).**",
           "**Reached the Kai rank of Warmarn.**")],
    344: [("str",
           "+ {rank_aspirant_plus() == 0} [Not yet reached this level of Kai training.]",
           "// P9: Yet-unify (parity with 209)\n"
           "+ {rank_aspirant_plus() == 0} [Yet to reach this level of Kai training.]"),
          ("str",
           "**Not yet reached this level of Kai training.**",
           "**Yet to reach this level of Kai training.**")],
}


def main():
    errors = []
    # Drop empty anchor (232 verified-no-change; keeps PATCHES doc complete).
    patches = {k: v for k, v in PATCHES.items() if v}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P9 marker (bug)",
                              draft_hint="run draft.py --book 04 first")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    checks = [
        (22, "remove_one_b4_incl_tools()", "sect22 tools-aware drop missing"),
        (22, "Tools P{b4_has_pick}", "sect22 tools print missing"),
        (23, "[Do not possess a Brass Key.]", "sect23 fixed label missing"),
        (70, "[Camouflage and Guardian rank or higher.]", "sect70 shortened label missing"),
        (133, "means death.", "sect133 death wording missing"),
        (135, "[Counterattack the bandits.]", "sect135 short label missing"),
        (135, "[Split the company and outrun them.]", "sect135 split label missing"),
        (135, "[Make for the Ruanon Forest.]", "sect135 forest label missing"),
        (161, "[Leap from the wagon and run to the right", "sect161 Leap unify missing"),
        (209, "torn through your cloak", "sect209 typo fix missing"),
        (246, "[The Sommerswerd.]", "sect246 short label missing"),
        (252, "some other way to cross the river", "sect252 unify missing"),
        (253, "[Reached the Kai rank of Warmarn.]", "sect253 de-digit missing"),
        (253, "[Yet to reach this level of Kai training.]", "sect253 Yet-unify missing"),
        (272, "No Weapons to lose.", "sect272 empty print missing"),
        (274, "[Do not possess this item.]", "sect274 item label missing"),
        (289, "[Reached the Kai rank of Warmarn.]", "sect289 de-digit missing"),
        (344, "[Yet to reach this level of Kai training.]", "sect344 Yet-unify missing"),
    ]
    for sid, needle, msg in checks:
        if needle not in tables.get(sid, ""):
            errors.append(msg)
    negs = [
        (23, "[Do not.]", "sect23 old label remains"),
        (133, "means failure.", "sect133 old wording remains"),
        (161, "[Jump from the wagon", "sect161 old Jump remains"),
        (209, "tom through your cloak", "sect209 old typo remains"),
        (253, "you possess 8 Kai", "sect253 old digit remains"),
        (289, "you possess 8 Kai", "sect289 old digit remains"),
        (344, "Not yet reached this level", "sect344 old Yet remains"),
    ]
    for sid, needle, msg in negs:
        if needle in tables.get(sid, ""):
            errors.append(msg)
    # 246 old verbose legs must be gone (both variants).
    k246 = tables.get(246, "")
    if "Still alive and you possess" in k246 or "Still alive but do not possess" in k246:
        errors.append("sect246 old verbose labels remain")
    # 274 must not touch 168/296 Special Item legs (per-knot safety).
    if "[Do not possess this Special Item.]" not in tables.get(168, ""):
        errors.append("sect168 Special leg clobbered (274 overreach)")
    if "[Do not possess this Special Item.]" not in tables.get(296, ""):
        errors.append("sect296 Special leg clobbered (274 overreach)")
    # 133 notice gate substring must survive (qa_config notice_texts).
    if "any END loss here" not in tables.get(133, ""):
        errors.append("sect133 notice substring lost (QA gate)")
    seen = set(patched) | set(skipped)
    report_missing(patches, seen, errors)
    print(f"p9: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p9: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
