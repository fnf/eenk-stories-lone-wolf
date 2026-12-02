#!/usr/bin/env python3
"""P3 heal/meal/consumables for Book 8 draft (idempotent, stdlib only).

Upgrades P2 meals to Hunt-aware b8_require_meal (105/129/150/152/170/
175/226; 78 stew/free kept, 260 gate kept) plus 2 generic sweeps:
Curing tick after every healing(0), healing-post win-only (Healing+
Laumspur+Flask+Rendalim+Tincture weakest-first + Alether pre-drink).
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + divert targets + P1/P2
markers).

Requires book08/rules.ink P3 extensions (b8_curing_tick,
b8_require_meal, drink/offer Laumspur, b8_drink_flask/rendalim/
tincture/alether + offers) before inklecate. Bare **bold**;
fix_bold_cond guards later.

Idempotent: knots with `// P3:` skip explicit; generic skips knots
with ticks/offers. Fails loudly (exit 1) if pattern missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts
from lw_ops import sweep_healing_posts

HERE = Path(__file__).resolve().parent
BOOK08 = HERE.parent
FULL = BOOK08 / "build" / "full"
CHUNKS = book_paths(BOOK08).chunks
RULES = BOOK08 / "rules.ink"

MARKER = "// P3:"

OFFER_VERBS_B8 = ("combat_win_branch(", "combat_rnt_trap(",
                  "combat_capped(", "combat_surprise(",
                  "combat_temp(", "combat(")
HEAL_VERBS_B8 = tuple("-> " + v for v in OFFER_VERBS_B8)

HEALING_GATED_P3 = (
    "~ end_section_healing(1)\n"
    "// P3: offer healing+laumspur+flask+rendalim+tincture+alether post-combat (win-only)\n"
    '{combat_result == "win" and lw_dead == 0:\n'
    "-> offer_healing_potion ->\n"
    "-> offer_laumspur_potion ->\n"
    "-> offer_b8_flask ->\n"
    "-> offer_b8_rendalim ->\n"
    "-> offer_b8_tincture ->\n"
    "-> offer_b8_alether ->\n"
    "}"
)

def meal_upgrade(sid, ate):
    old = (f"// P2: eat-or--3 (Hunt P3) ->{sid if False else ''}\n"
           f"~ temp {ate} = require_meal(0)\n"
           f"{{ {ate} == 1:\n"
           f"    **Sustained. Meals: {{meals}}.**\n"
           f"}}\n"
           f"{{ {ate} == 0:\n"
           f"    **No Meal: -3 END.**\n"
           f"}}\n")
    # Note: P2 comment varies per sid (destination); match only code part
    return old

PATCHES = {
    105: [("str",
          "~ temp ate105 = require_meal(0)\n{ ate105 == 1:\n    **Sustained. Meals: {meals}.**\n}\n{ ate105 == 0:\n    **No Meal: -3 END.**\n}",
          "// P3: meal via b8_require_meal (Hunt first) + feedback\n"
          "~ temp ate105 = b8_require_meal()\n"
          "{ ate105 == 2:\n"
          "    **Huntmastery sustains you (no Meal needed).**\n"
          "}\n"
          "{ ate105 == 1:\n"
          "    **Ate 1 Meal. Meals: {meals}.**\n"
          "}\n"
          "{ ate105 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}")],
    129: [("str",
          "~ temp ate129 = require_meal(0)\n{ ate129 == 1:\n    **Sustained. Meals: {meals}.**\n}\n{ ate129 == 0:\n    **No Meal: -3 END.**\n}",
          "// P3: meal via b8_require_meal (Hunt first) + feedback\n"
          "~ temp ate129 = b8_require_meal()\n"
          "{ ate129 == 2:\n"
          "    **Huntmastery sustains you (no Meal needed).**\n"
          "}\n"
          "{ ate129 == 1:\n"
          "    **Ate 1 Meal. Meals: {meals}.**\n"
          "}\n"
          "{ ate129 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}")],
    150: [("str",
          "~ temp ate150 = require_meal(0)\n{ ate150 == 1:\n    **Sustained. Meals: {meals}.**\n}\n{ ate150 == 0:\n    **No Meal: -3 END.**\n}",
          "// P3: meal via b8_require_meal (Hunt first) + feedback\n"
          "~ temp ate150 = b8_require_meal()\n"
          "{ ate150 == 2:\n"
          "    **Huntmastery sustains you (no Meal needed).**\n"
          "}\n"
          "{ ate150 == 1:\n"
          "    **Ate 1 Meal. Meals: {meals}.**\n"
          "}\n"
          "{ ate150 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}")],
    152: [("str",
          "~ temp ate152 = require_meal(0)\n{ ate152 == 1:\n    **Sustained. Meals: {meals}.**\n}\n{ ate152 == 0:\n    **No Meal: -3 END.**\n}",
          "// P3: meal via b8_require_meal (Hunt first) + feedback\n"
          "~ temp ate152 = b8_require_meal()\n"
          "{ ate152 == 2:\n"
          "    **Huntmastery sustains you (no Meal needed).**\n"
          "}\n"
          "{ ate152 == 1:\n"
          "    **Ate 1 Meal. Meals: {meals}.**\n"
          "}\n"
          "{ ate152 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}")],
    170: [("str",
          "~ temp ate170 = require_meal(0)\n{ ate170 == 1:\n    **Sustained. Meals: {meals}.**\n}\n{ ate170 == 0:\n    **No Meal: -3 END.**\n}",
          "// P3: meal via b8_require_meal (Hunt first) + feedback\n"
          "~ temp ate170 = b8_require_meal()\n"
          "{ ate170 == 2:\n"
          "    **Huntmastery sustains you (no Meal needed).**\n"
          "}\n"
          "{ ate170 == 1:\n"
          "    **Ate 1 Meal. Meals: {meals}.**\n"
          "}\n"
          "{ ate170 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}")],
    175: [("str",
          "~ temp ate175 = require_meal(0)\n{ ate175 == 1:\n    **Sustained. Meals: {meals}.**\n}\n{ ate175 == 0:\n    **No Meal: -3 END.**\n}",
          "// P3: meal via b8_require_meal (Hunt first) + feedback\n"
          "~ temp ate175 = b8_require_meal()\n"
          "{ ate175 == 2:\n"
          "    **Huntmastery sustains you (no Meal needed).**\n"
          "}\n"
          "{ ate175 == 1:\n"
          "    **Ate 1 Meal. Meals: {meals}.**\n"
          "}\n"
          "{ ate175 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}")],
    226: [("str",
          "~ temp ate226 = require_meal(0)\n{ ate226 == 1:\n    **Sustained. Meals: {meals}.**\n}\n{ ate226 == 0:\n    **No Meal: -3 END.**\n}",
          "// P3: meal via b8_require_meal (Hunt first) + feedback\n"
          "~ temp ate226 = b8_require_meal()\n"
          "{ ate226 == 2:\n"
          "    **Huntmastery sustains you (no Meal needed).**\n"
          "}\n"
          "{ ate226 == 1:\n"
          "    **Ate 1 Meal. Meals: {meals}.**\n"
          "}\n"
          "{ ate226 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}")],
}


def generic_pass(errors):
    gen_curing, gen_heal = [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        for sid, _s, _e in spans:
            k = knots[sid]
            if "~ end_section_healing(0)" in k and "b8_curing_tick" not in k:
                n = k.count("~ end_section_healing(0)")
                if n != 1:
                    errors.append(f"sect{sid} curing-tick found {n}x (want 1x)")
                    continue
                if any(("-> " + v) in k for v in OFFER_VERBS_B8):
                    errors.append(f"sect{sid} curing-tick skipped: combat knot with healing(0)")
                    continue
                knots[sid] = k.replace(
                    "~ end_section_healing(0)",
                    "~ end_section_healing(0)\n// P3: Curing +1/section non-combat\n~ b8_curing_tick(0)", 1)
                gen_curing.append(sid)
        gen_heal.extend(sweep_healing_posts(
            knots, spans, gated=HEALING_GATED_P3, verbs=HEAL_VERBS_B8,
            exclude=(), skip_markers=("offer_healing_potion",
                                      "offer_laumspur_potion",
                                      "offer_b8_flask"),
            errors=errors, err_label="healing-post"))
        out = [head]
        for sid, _s, _e in spans:
            out.append(knots[sid])
        new_text = "".join(out)
        if new_text != text:
            write_text(p, new_text)
    print(f"p3: generic Curing knots count={len(gen_curing)}")
    print(f"p3: generic healing-post knots={sorted(gen_heal)} count={len(gen_heal)}")
    return gen_curing, gen_heal


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P3 marker (bug)",
                              draft_hint="run draft.py --book 08 first")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b8_curing_tick", "function b8_require_meal",
                 "function drink_laumspur_potion",
                 "=== offer_laumspur_potion ===",
                 "function b8_drink_flask",
                 "=== offer_b8_flask ===",
                 "function b8_drink_rendalim",
                 "function b8_drink_tincture"):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 rules patch first")
    generic_pass(errors)
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    n_tick = sum(1 for k in tables.values() if "b8_curing_tick(0)" in k)
    n_post = sum(1 for k in tables.values() if "offer_b8_flask" in k)
    # B8: 350 - 37 combat = 313 non-combat (healing0); 37 combat healing-post
    if n_tick != 313:
        errors.append(f"Curing ticks post-state {n_tick} knots (want 313)")
    if n_post != 37:
        errors.append(f"healing-post post-state {n_post} knots (want 37)")
    for sid, k in tables.items():
        if "b8_curing_tick(0)" in k and "offer_b8_flask" in k:
            errors.append(f"sect{sid} has both Curing tick and heal-post (want xor)")
    for sid, need in ((105, "b8_require_meal()"),
                      (129, "b8_require_meal()"),
                      (150, "b8_require_meal()"),
                      (226, "ate226 == 2")):
        if need not in tables.get(sid, ""):
            errors.append(f"sect{sid} P3 pattern missing ({need})")
    if "require_meal(0)" in tables.get(105, ""):
        errors.append("sect105 stale require_meal(0) still present")
    if "b8_curing_tick(0)" not in tables.get(1, ""):
        errors.append("sect1 Curing tick missing (sweep failed)")
    if 8 in tables:
        k8 = tables[8]
        h_idx = k8.find("offer healing+laumspur+flask")
        if h_idx < 0:
            errors.append("sect8 heal-post missing")
        elif '"timeout"' in k8[h_idx:h_idx + 600] or '"evaded"' in k8[h_idx:h_idx + 600]:
            errors.append("sect8 heal gate not win-only (want win-only)")
    # Sequential x2 single post (13 + 287)
    for sid in (13, 287):
        if tables.get(sid, "").count("offer_b8_flask") != 1:
            errors.append(f"sect{sid} want exactly 1 heal-post (after 2nd fight)")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p3: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p3: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
