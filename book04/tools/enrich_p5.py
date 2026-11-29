#!/usr/bin/env python3
"""P5 review-fix enrichment for Book 4 draft (idempotent, stdlib only).

36 explicit knots + 4 danger bespoke: OR-gates (87/224/244/182), rank gates
(40/54/209/344/253/289/113), meal-after potion swap (19/78/126/129/139/141/
185/188/204/247/269/324/339), decline-leg meal (165), residual heal1
(36/47/56), timeout dead-guard (193/260), throw print (283), forced Scroll
(84), drop mirror sync (22), entry notices (168/246/133); danger suffix
(105/109/161/235). Section numbers, stat numbers and Ink code templates
only. Match patterns avoid prose (Ink code context + divert targets +
P1/P2/P3 markers). Emitted Ink uses bare **bold** (guarded by
tools/fix_bold_cond.py later in the pipeline).

Requires book04/rules.ink P5 (rank_aspirant_plus, rank_warmarn_plus)
before inklecate.

Idempotent: knots already containing `// P5:` skip explicit ops; danger
pass skips knots already containing the danger tag.
Fails loudly (exit 1) if any expected pattern is missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, DEFAULT_CHUNKS as CHUNKS
from lw_ops import (explicit_split_pass, report_missing, todo_counts,
                    add_danger, danger_choice_line, danger_choice_re,
                    DANGER_TAG as DANGER)

HERE = Path(__file__).resolve().parent
BOOK04 = HERE.parent
FULL = BOOK04 / "build" / "full"
RULES = BOOK04 / "rules.ink"

MARKER = "// P5:"

# Bespoke danger map: sid -> death-terminal divert target.
DANGER_MAP = {105: 267, 109: 347, 161: 144, 235: 177}

# New generic warnings (not book prose; mechanics wording only).
WARN_SWORD = "**Warning: without the Sommerswerd this fight is far deadlier.**"
WARN_FLAWLESS = "**Warning: any END loss here, even on evade, means failure.**"

# Meal-after potion swap (13 knots): P3 Herbs offer is dead in B4
# (no Herbs grant path); potion +4 replaces it, P3 marker kept.
MEAL_KNOTS = (19, 78, 126, 129, 139, 141, 185, 188, 204, 247, 269, 324, 339)
MEAL_OLD = "// P3: offer laumspur after meal\n-> offer_laumspur ->"
MEAL_NEW = ("// P3: offer laumspur after meal\n"
            "// P5: potion (+4) replaces Herbs offer (dead in B4)\n"
            "-> offer_laumspur_potion ->")

# Each op: ("str"|"regex", old, new) exact-once (P2-style: gates +
# divert targets + markers only, labels via captures). New carries `// P5:`.
PATCHES = {
    sid: [("str", MEAL_OLD, MEAL_NEW)] for sid in MEAL_KNOTS
}
PATCHES.update({
    # OR/rank/partition ops use P2-style regex (gate + divert target only;
    # labels preserved via capture groups, never quoted: no book prose).
    87: [("regex",
          r"\+ \{has_disc\(SixthSense\)\} \[([^\n]*?-> sect60\n)",
          "// P5: OR-gate (label says or; fallback legs free)\n"
          "+ {has_disc(SixthSense) or has_disc(Tracking)} [\\1")],
    224: [("regex",
           r"\+ \{has_disc\(SixthSense\)\} \[([^\n]*?-> sect60\n)",
           "// P5: OR-gate (label says or; fallback legs free)\n"
           "+ {has_disc(SixthSense) or has_disc(Tracking)} [\\1")],
    244: [("regex",
           r"\+ \{has_disc\(SixthSense\)\} \[([^\n]*?-> sect250\n)",
           "// P5: OR-gate (label says or; fallback legs free)\n"
           "+ {has_disc(SixthSense) or has_disc(Tracking)} [\\1")],
    182: [("regex",
           r"\+ \{has_disc\(Tracking\)\} \[([^\n]*?-> sect332\n)",
           "// P5: OR-gate (label says either-or; other legs free)\n"
           "+ {has_disc(Tracking) or has_disc(Hunting)} [\\1")],
    40: [("regex",
          r"\+ \{has_disc\(Tracking\)\} \[([^\n]*?-> sect349\n)",
          "// P5: Tracking AND Aspirant+ (other legs free)\n"
          "+ {has_disc(Tracking) and rank_aspirant_plus() == 1} [\\1")],
    54: [("regex",
          r"\+ \{has_disc\(Healing\)\} \[([^\n]*?-> sect4\n)",
          "// P5: Healing AND Warmarn+ (other legs free)\n"
          "+ {has_disc(Healing) and rank_warmarn_plus() == 1} [\\1")],
    209: [("regex",
           r"\+ \[([^\n]*?-> sect111\n)\+ \[([^\n]*?-> sect43\n)",
           "// P5: forced partition Aspirant+ ->111\n"
           "+ {rank_aspirant_plus() == 1} [\\1"
           "// P5: forced partition below Aspirant ->43\n"
           "+ {rank_aspirant_plus() == 0} [\\2")],
    344: [("regex",
           r"\+ \[([^\n]*?-> sect111\n)\+ \[([^\n]*?-> sect43\n)",
           "// P5: forced partition Aspirant+ ->111\n"
           "+ {rank_aspirant_plus() == 1} [\\1"
           "// P5: forced partition below Aspirant ->43\n"
           "+ {rank_aspirant_plus() == 0} [\\2")],
    253: [("regex",
           r"\+ \[([^\n]*?-> sect72\n)\+ \[([^\n]*?-> sect135\n)",
           "// P5: forced partition Warmarn+ ->72\n"
           "+ {rank_warmarn_plus() == 1} [\\1"
           "// P5: forced partition below Warmarn ->135\n"
           "+ {rank_warmarn_plus() == 0} [\\2")],
    289: [("regex",
           r"\+ \[([^\n]*?-> sect255\n)",
           "// P5: Warmarn+ leg (Help/Rally free)\n"
           "+ {rank_warmarn_plus() == 1} [\\1")],
    113: [("regex",
           r"\+ \[([^\n]*?-> sect166\n)",
           "// P5: Warmarn+ leg (other 3 free)\n"
           "+ {rank_warmarn_plus() == 1} [\\1")],
    165: [("regex",
           r"\+ \[([^\]]+)\] \*\*([^*]+)\*\* -> sect13\n",
           "+ [\\1] **\\2** ->\n"
           "    // P5: decline-leg meal consumption (w0; feast leg free)\n"
           "    ~ require_meal(0)\n"
           "    ~ check_death()\n"
           "    {lw_dead:\n"
           "        -> game_over\n"
           "    }\n"
           "    -> sect13\n")],
    36: [("str",
          '-> combat("Vassagonian Warhound", 17, capped_foe_end, 0, 0, 0) ->\n~ end_section_healing(0)',
          '-> combat("Vassagonian Warhound", 17, capped_foe_end, 0, 0, 0) ->\n~ end_section_healing(1)\n'
          '// P5: residual heal1 (combat occurred, suppress Healing+1)')],
    47: [("str",
          '-> combat("Giant Meresquid", 16, capped_foe_end, 0, 0, 0) ->\n~ end_section_healing(0)',
          '-> combat("Giant Meresquid", 16, capped_foe_end, 0, 0, 0) ->\n~ end_section_healing(1)\n'
          '// P5: residual heal1 (combat occurred, suppress Healing+1)')],
    56: [("str",
          '-> combat("Wounded Guard", 12, capped_foe_end, 0, 0, 0) ->\n~ end_section_healing(0)',
          '-> combat("Wounded Guard", 12, capped_foe_end, 0, 0, 0) ->\n~ end_section_healing(1)\n'
          '// P5: residual heal1 (combat occurred, suppress Healing+1)')],
    193: [("str",
           '{combat_result == "win" or combat_result == "timeout":',
           '// P5: timeout guard (+dead==0, B3 P12 parity)\n'
           '{((combat_result == "win" or combat_result == "timeout") and lw_dead == 0):')],
    260: [("str",
           '{combat_result == "win" or combat_result == "timeout":',
           '// P5: timeout guard (+dead==0, B3 P12 parity)\n'
           '{((combat_result == "win" or combat_result == "timeout") and lw_dead == 0):')],
    283: [("str",
           "// P2: Holy throw consumes Flask, -3 END, Barraka destroyed ->350\n~ pack -= Flask",
           "// P2: Holy throw consumes Flask, -3 END, Barraka destroyed ->350\n"
           "// P5: throw print (consumes even if death)\n"
           "**Threw Flask (-3 END).**\n"
           "~ pack -= Flask")],
    84: [("str",
          "// P2: Scroll via offer_pack (DEVIATION: source Special->engine Pack; mandatory->offer, engine-untouched)\n-> offer_pack(Scroll) ->",
          "// P2: Scroll via offer_pack (DEVIATION: source Special->engine Pack; mandatory->offer, engine-untouched)\n"
          "// P5: forced take (source place-in-pocket; grant backpack if missing, no swap)\n"
          "{ has_backpack == 0:\n"
          "    ~ has_backpack = 1\n"
          "}\n"
          "~ add_pack(Scroll)\n"
          "**Took Scroll.**")],
    22: [("str",
          "~ temp dropped22 = remove_one_backpack_item_or_meal()",
          "~ temp dropped22 = remove_one_backpack_item_or_meal()\n"
          "// P5: mirror sync (Torch count + DVal Sword clear on loss)\n"
          "{ pack ? Torch == 0:\n"
          "    ~ b4_torch_count = 0\n"
          "}\n"
          "{ weapons ? Sword == 0:\n"
          "    ~ b4_has_dval_sword = 0\n"
          "}")],
    168: [("str",
           "// P2: Sommerswerd ->34 else ->85 (Firesphere persists, light FP)",
           "// P5: entry notice (!Sword, 0 divert)\n"
           "{ has_sommerswerd() == 0:\n"
           "    " + WARN_SWORD + "\n"
           "}\n"
           "// P2: Sommerswerd ->34 else ->85 (Firesphere persists, light FP)")],
    246: [("str",
           "// P2: Sommerswerd ->34 else ->85 (mandatory exclusive; -8 kept)",
           "// P5: entry notice (!Sword, 0 divert)\n"
           "{ has_sommerswerd() == 0:\n"
           "    " + WARN_SWORD + "\n"
           "}\n"
           "// P2: Sommerswerd ->34 else ->85 (mandatory exclusive; -8 kept)")],
    133: [("str",
           "// P2: flawless-or-17 verified (start_end compare; evade->307/17 win->265/17)",
           "// P5: flawless notice (any END loss routes 17, even on evade; 0 divert)\n"
           + WARN_FLAWLESS + "\n"
           "// P2: flawless-or-17 verified (start_end compare; evade->307/17 win->265/17)")],
})


def danger_pass(errors):
    """Bespoke danger-suffix pass over DANGER_MAP (book02 p10 shape)."""
    patched, skipped = [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, tgt in sorted(DANGER_MAP.items()):
            if sid not in knots:
                continue
            knot = knots[sid]
            if MARKER in knot and DANGER in knot:
                skipped.append(sid)
                continue
            if DANGER in knot:
                skipped.append(sid)
                continue
            pat = danger_choice_re(tgt)
            m = pat.search(knot)
            if not m:
                errors.append(f"sect{sid} missing choice ->sect{tgt}")
                continue
            prefix, lab1 = m.group(1), m.group(2)
            new_label = add_danger(lab1)
            if len(new_label) > 85:
                errors.append(f"sect{sid} danger label exceeds 85")
                continue
            marker_line = f"// P5: danger suffix (->sect{tgt} death)\n"
            old_line = m.group(0)
            new_line = danger_choice_line(prefix, new_label, tgt)
            knots[sid] = knot.replace(old_line, marker_line + new_line, 1)
            patched.append(sid)
            dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(p, "".join(out))
    return patched, skipped


def main():
    errors = []
    # Phase A: explicit PATCHES (per-book op list; shared apply op).
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P5 marker (bug)",
                              draft_hint="run draft.py --book 04 first")
    if res is None:
        return 1
    patched, skipped = res
    # Phase B: rules.ink P5 requirements (fail loudly before inklecate).
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function rank_aspirant_plus",
                 "function rank_warmarn_plus"):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P5 rules patch first")
    # Phase C: bespoke danger suffix (0 divert change).
    danger_patched, danger_skipped = danger_pass(errors)
    # Phase D: quirk verifications (re-read after passes).
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    for sid in (87, 224, 244):
        k = tables.get(sid, "")
        if "has_disc(SixthSense) or has_disc(Tracking)" not in k:
            errors.append(f"sect{sid} OR-gate SS-or-Tracking missing")
    if "has_disc(Tracking) or has_disc(Hunting)" not in tables.get(182, ""):
        errors.append("sect182 OR-gate Tracking-or-Hunting missing")
    if "has_disc(Tracking) and rank_aspirant_plus() == 1" not in tables.get(40, ""):
        errors.append("sect40 Tracking AND Aspirant+ missing")
    if "has_disc(Healing) and rank_warmarn_plus() == 1" not in tables.get(54, ""):
        errors.append("sect54 Healing AND Warmarn+ missing")
    for sid in (209, 344):
        k = tables.get(sid, "")
        if k.count("rank_aspirant_plus()") != 2:
            errors.append(f"sect{sid} want 2 gated legs (Aspirant partition)")
    k = tables.get(253, "")
    if k.count("rank_warmarn_plus()") != 2:
        errors.append("sect253 want 2 gated legs (Warmarn partition)")
    for sid in (289, 113):
        if tables.get(sid, "").count("rank_warmarn_plus()") != 1:
            errors.append(f"sect{sid} want 1 gated Warmarn leg")
    for sid in MEAL_KNOTS:
        k = tables.get(sid, "")
        if "-> offer_laumspur ->" in k:
            errors.append(f"sect{sid} bare Herbs offer remains (want potion)")
        if "-> offer_laumspur_potion ->" not in k:
            errors.append(f"sect{sid} potion offer missing")
    k = tables.get(165, "")
    if "~ require_meal(0)" not in k or "-> sect13" not in k:
        errors.append("sect165 decline-leg meal consumption missing")
    for sid in (36, 47, 56):
        if "~ end_section_healing(0)" in tables.get(sid, ""):
            errors.append(f"sect{sid} residual heal0 remains (want heal1)")
    for sid in (193, 260):
        if '((combat_result == "win" or combat_result == "timeout") and lw_dead == 0)' not in tables.get(sid, ""):
            errors.append(f"sect{sid} timeout dead-guard missing")
    if "Threw Flask (-3 END)" not in tables.get(283, ""):
        errors.append("sect283 throw print missing")
    k = tables.get(84, "")
    if "-> offer_pack(Scroll) ->" in k or "~ add_pack(Scroll)" not in k:
        errors.append("sect84 forced Scroll take missing")
    k = tables.get(22, "")
    if "~ b4_torch_count = 0" not in k or "~ b4_has_dval_sword = 0" not in k:
        errors.append("sect22 mirror sync missing")
    for sid, tgt in DANGER_MAP.items():
        if DANGER not in tables.get(sid, ""):
            errors.append(f"sect{sid} danger suffix missing")
        if not danger_choice_re(tgt).search(tables.get(sid, "")):
            errors.append(f"sect{sid} danger choice line missing/commented (->sect{tgt})")
    for sid in (168, 246):
        if WARN_SWORD not in tables.get(sid, ""):
            errors.append(f"sect{sid} entry notice missing")
    if WARN_FLAWLESS not in tables.get(133, ""):
        errors.append("sect133 flawless notice missing")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p5: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p5: danger patched={sorted(danger_patched)} skipped={sorted(danger_skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p5: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
