#!/usr/bin/env python3
"""P3 meal/heal for Book 9 draft (idempotent, stdlib only).

Upgrades P2 plain meals to b9_require_meal_plain (63/247/252, no Hunt
per section text) and P2 Hunt-split meals to unified b9_require_meal
(175/218, Hunt-first Zaaryx) plus 2 generic sweeps: Curing tick after
every healing(0) non-combat, Laumspur-only healing-post win-only after
every healing(1) combat. Sect11 double-2 bespoke kept (Hunt forages).
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + divert targets + P1/P2
markers).

Requires book09/rules.ink P4 extensions (b9_curing_tick,
b9_require_meal/plain, drink/offer Laumspur) before inklecate. Bare
**bold**; fix_bold_cond guards later.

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
BOOK09 = HERE.parent
FULL = BOOK09 / "build" / "full"
CHUNKS = book_paths(BOOK09).chunks
RULES = BOOK09 / "rules.ink"

MARKER = "// P3:"

OFFER_VERBS_B9 = ("combat_win_branch(", "combat_capped(",
                  "combat_surprise(", "combat_temp(", "combat(")
HEAL_VERBS_B9 = tuple("-> " + v for v in OFFER_VERBS_B9)

HEALING_GATED_P3 = (
    "~ end_section_healing(1)\n"
    "// P3: offer laumspur post-combat (win-only)\n"
    '{combat_result == "win" and lw_dead == 0:\n'
    "-> offer_laumspur_potion ->\n"
    "}"
)

PATCHES = {
    63: [("str",
          "// P2: eat-or--3 ->145\n"
          "~ temp ate63 = require_meal(0)\n"
          "{ ate63 == 1:\n"
          "    **Sustained. Meals: {meals}.**\n"
          "}\n"
          "{ ate63 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}",
          "// P2: eat-or--3 ->145\n"
          "// P3: meal via b9_require_meal_plain (no Hunt, no Laumspur) + feedback\n"
          "~ temp ate63 = b9_require_meal_plain()\n"
          "{ ate63 == 1:\n"
          "    **Ate 1 Meal. Meals: {meals}.**\n"
          "}\n"
          "{ ate63 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}")],
    247: [("str",
          "// P2: eat-or--3 ->318\n"
          "~ temp ate247 = require_meal(0)\n"
          "{ ate247 == 1:\n"
          "    **Sustained. Meals: {meals}.**\n"
          "}\n"
          "{ ate247 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}",
          "// P2: eat-or--3 ->318\n"
          "// P3: meal via b9_require_meal_plain (no Hunt, no Laumspur) + feedback\n"
          "~ temp ate247 = b9_require_meal_plain()\n"
          "{ ate247 == 1:\n"
          "    **Ate 1 Meal. Meals: {meals}.**\n"
          "}\n"
          "{ ate247 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}")],
    252: [("str",
          "// P2: eat-or--3 ->318\n"
          "~ temp ate252 = require_meal(0)\n"
          "{ ate252 == 1:\n"
          "    **Sustained. Meals: {meals}.**\n"
          "}\n"
          "{ ate252 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}",
          "// P2: eat-or--3 ->318\n"
          "// P3: meal via b9_require_meal_plain (no Hunt, no Laumspur) + feedback\n"
          "~ temp ate252 = b9_require_meal_plain()\n"
          "{ ate252 == 1:\n"
          "    **Ate 1 Meal. Meals: {meals}.**\n"
          "}\n"
          "{ ate252 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}")],
    175: [("str",
          "// P2: eat-or--3 (Hunt forages) + Spirit gate 281\n"
          "{ b9_has_disc(Huntmastery):\n"
          "    **Foraged. Meals: {meals}.**\n"
          "- else:\n"
          "    ~ temp ate175 = require_meal(0)\n"
          "    { ate175 == 1:\n"
          "        **Sustained. Meals: {meals}.**\n"
          "    }\n"
          "    { ate175 == 0:\n"
          "        **No Meal: -3 END.**\n"
          "    }\n"
          "    {lw_dead:\n"
          "        -> game_over\n"
          "    }\n"
          "}",
          "// P2: eat-or--3 (Hunt forages) + Spirit gate 281\n"
          "// P3: meal via b9_require_meal (Hunt first) + feedback\n"
          "~ temp ate175 = b9_require_meal()\n"
          "{ ate175 == 2:\n"
          "    **Huntmastery sustains you (no Meal needed).**\n"
          "}\n"
          "{ ate175 == 1:\n"
          "    **Ate 1 Meal. Meals: {meals}.**\n"
          "}\n"
          "{ ate175 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}\n"
          "{lw_dead:\n"
          "    -> game_over\n"
          "}")],
    218: [("str",
          "// P2: eat-or--3 (Hunt forages) ->97\n"
          "{ b9_has_disc(Huntmastery):\n"
          "    **Foraged. Meals: {meals}.**\n"
          "- else:\n"
          "    ~ temp ate218 = require_meal(0)\n"
          "    { ate218 == 1:\n"
          "        **Sustained. Meals: {meals}.**\n"
          "    }\n"
          "    { ate218 == 0:\n"
          "        **No Meal: -3 END.**\n"
          "    }\n"
          "    {lw_dead:\n"
          "        -> game_over\n"
          "    }\n"
          "}",
          "// P2: eat-or--3 (Hunt forages) ->97\n"
          "// P3: meal via b9_require_meal (Hunt first) + feedback\n"
          "~ temp ate218 = b9_require_meal()\n"
          "{ ate218 == 2:\n"
          "    **Huntmastery sustains you (no Meal needed).**\n"
          "}\n"
          "{ ate218 == 1:\n"
          "    **Ate 1 Meal. Meals: {meals}.**\n"
          "}\n"
          "{ ate218 == 0:\n"
          "    **No Meal: -3 END.**\n"
          "}\n"
          "{lw_dead:\n"
          "    -> game_over\n"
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
            if "~ end_section_healing(0)" in k and "b9_curing_tick" not in k:
                n = k.count("~ end_section_healing(0)")
                if n != 1:
                    errors.append(f"sect{sid} curing-tick found {n}x (want 1x)")
                    continue
                if any((v) in k for v in HEAL_VERBS_B9):
                    errors.append(f"sect{sid} curing-tick skipped: combat knot with healing(0)")
                    continue
                knots[sid] = k.replace(
                    "~ end_section_healing(0)",
                    "~ end_section_healing(0)\n// P3: Curing +1/section non-combat\n~ b9_curing_tick(0)", 1)
                gen_curing.append(sid)
        gen_heal.extend(sweep_healing_posts(
            knots, spans, gated=HEALING_GATED_P3, verbs=HEAL_VERBS_B9,
            exclude=(), skip_markers=("offer_laumspur_potion",),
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
                              draft_hint="run draft.py --book 09 first")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b9_curing_tick", "function b9_require_meal",
                 "function b9_require_meal_plain",
                 "function drink_laumspur_potion",
                 "=== offer_laumspur_potion ==="):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P4 rules patch first")
    generic_pass(errors)
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    n_tick = sum(1 for k in tables.values() if "b9_curing_tick(0)" in k)
    n_post = sum(1 for k in tables.values() if "offer_laumspur_potion" in k)
    # B9: 350 - 38 combat = 312 non-combat (healing0); 38 combat healing-post
    if n_tick != 312:
        errors.append(f"Curing ticks post-state {n_tick} knots (want 312)")
    if n_post != 38:
        errors.append(f"healing-post post-state {n_post} knots (want 38)")
    for sid, k in tables.items():
        if "b9_curing_tick(0)" in k and "offer_laumspur_potion" in k:
            errors.append(f"sect{sid} has both Curing tick and heal-post (want xor)")
    for sid, need in ((63, "b9_require_meal_plain()"),
                      (247, "b9_require_meal_plain()"),
                      (252, "b9_require_meal_plain()"),
                      (175, "b9_require_meal()"),
                      (218, "b9_require_meal()"),
                      (175, "ate175 == 2"),
                      (218, "ate218 == 2")):
        if need not in tables.get(sid, ""):
            errors.append(f"sect{sid} P3 pattern missing ({need})")
    for sid in (63, 247, 252, 175, 218):
        if "require_meal(0)" in tables.get(sid, ""):
            errors.append(f"sect{sid} stale require_meal(0) still present")
    if "b9_curing_tick(0)" not in tables.get(1, ""):
        errors.append("sect1 Curing tick missing (sweep failed)")
    # Sect11 double bespoke kept (Hunt forages + 2-meal branch, no P3 meal patch)
    k11 = tables.get(11, "")
    if "m11" not in k11 or "Foraged" not in k11:
        errors.append("sect11 double-2 P2 pattern missing (want bespoke kept)")
    if "b9_require_meal" in k11:
        errors.append("sect11 must not use b9_require_meal (double bespoke)")
    # Win-only gate spot-check (first combat knot)
    if 3 in tables:
        k3 = tables[3]
        h_idx = k3.find("offer laumspur post-combat")
        if h_idx < 0:
            errors.append("sect3 heal-post missing")
        elif '"timeout"' in k3[h_idx:h_idx + 600] or '"evaded"' in k3[h_idx:h_idx + 600]:
            errors.append("sect3 heal gate not win-only (want win-only)")
    # 201 steal + 91 halve exactness notes (P2, verify only)
    k201 = tables.get(201, "")
    if "roll201" not in k201 or "b9_stolen_roll" not in k201:
        errors.append("sect201 steal roll missing (want roll201->b9_stolen_roll)")
    if "Stolen:" not in k201:
        errors.append("sect201 steal loud feedback missing")
    k91 = tables.get(91, "")
    if "b9_remove_one_pack_item" not in k91:
        errors.append("sect91 halve missing (want b9_remove_one_pack_item)")
    k331 = tables.get(331, "")
    if "b9_has_boza" not in k331:
        errors.append("sect331 Boza cap missing")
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
