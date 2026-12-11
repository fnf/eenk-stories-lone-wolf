#!/usr/bin/env python3
"""P3 meal/heal for Book 10 draft (idempotent, stdlib only).

Upgrades 10 P2 Hunt-first meals (59/140/175/186/204/205/250/259/313/335,
all wilderness Hunt-exempt per equipmnt universal + discplnz
even-wasteland; b10_require_meal kept, Laumwort/starve prints gain loud
END values) + 1 cost fix (29 Blanket-gated -1, draft coded unconditional)
plus 3 generic sweeps: Curing tick after every healing(0) non-combat,
Laumspur-only healing-post win-only after every healing(1) combat,
Alether pre-combat before every combat call. Section numbers, stat
numbers and Ink code templates only. Match patterns avoid prose (Ink
code context + divert targets + P1/P2 markers).

Requires book10/rules.ink P3 extensions (b10_curing_tick,
b10_require_meal/plain, drink/offer Laumspur, b10_swallow_alether/offer,
b10_bonus_alether + clears) before inklecate. Bare **bold**;
fix_bold_cond guards later.

Idempotent: knots with `// P3:` skip explicit; generic skips knots
with ticks/offers. Fails loudly (exit 1) if pattern missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts
from lw_ops import sweep_healing_posts, sweep_offer_before_combat

HERE = Path(__file__).resolve().parent
BOOK10 = HERE.parent
FULL = BOOK10 / "build" / "full"
CHUNKS = book_paths(BOOK10).chunks
RULES = BOOK10 / "rules.ink"

MARKER = "// P3:"

OFFER_VERBS_B10 = ("combat_win_branch_temp(", "combat_win_branch(", "combat_capped(",
                   "combat_surprise(", "combat_temp(", "combat(")
HEAL_VERBS_B10 = tuple("-> " + v for v in OFFER_VERBS_B10)

ALETHER_OFFER = "-> offer_b10_alether ->"
ALETHER_MARKER = "// P3: offer Alether pre-combat"

HEALING_GATED_P3 = (
    "~ end_section_healing(1)\n"
    "// P3: offer laumspur post-combat (win-only)\n"
    '{combat_result == "win" and lw_dead == 0:\n'
    "-> offer_laumspur_potion ->\n"
    "}"
)


def _meal_p3(note):
    old = ("// P2: meal Hunt-forage else 1 else Laumwort+2 else -3 (%s)\n" % note
           + "~ temp ate = b10_require_meal()\n"
           + "{ ate == 2:\n"
           + "    **Foraged with Huntmastery. Meals: {meals}.**\n"
           + "}\n"
           + "{ ate == 1:\n"
           + "    **Ate 1 Meal. Meals: {meals}.**\n"
           + "}\n"
           + "{ ate == 3:\n"
           + "    **Ate Laumwort (+2 END). Left: {b10_laumwort}.**\n"
           + "}\n"
           + "{ ate == 0:\n"
           + "    **No Meal: -3 END.**\n"
           + "}\n"
           + "{lw_dead:\n"
           + "    -> game_over\n"
           + "}\n")
    new = ("// P2: meal Hunt-forage else 1 else Laumwort+2 else -3 (%s)\n" % note
           + "// P3: meal Hunt-first + Laumwort+2 loud END (wilderness Hunt-exempt)\n"
           + "~ temp ate = b10_require_meal()\n"
           + "{ ate == 2:\n"
           + "    **Foraged with Huntmastery. Meals: {meals}.**\n"
           + "}\n"
           + "{ ate == 1:\n"
           + "    **Ate 1 Meal. Meals: {meals}.**\n"
           + "}\n"
           + "{ ate == 3:\n"
           + "    **Ate Laumwort (+2 END). Left: {b10_laumwort}. (END: {lw_end})**\n"
           + "}\n"
           + "{ ate == 0:\n"
           + "    **No Meal: Lost 3 END. (END: {lw_end})**\n"
           + "}\n"
           + "{lw_dead:\n"
           + "    -> game_over\n"
           + "}\n")
    return ("str", old, new)


MEAL_NOTES = {
    59: "meal first, then Bow-gated 76 vs 311",
    140: "meal first, then Hunt+Principalin-gated 12 vs 122/322",
    175: "single ->295 kept",
    186: "single ->125 kept",
    204: "single ->295 kept",
    205: "single ->50 kept",
    250: "single ->242 kept",
    259: "single ->101 kept",
    313: "single ->291 kept",
    335: "single ->125 kept",
}

PATCHES = {sid: [_meal_p3(note)] for sid, note in MEAL_NOTES.items()}
PATCHES[29] = [("str",
                "~ lw_end = lw_end - 1\n"
                "~ check_death()\n"
                "{lw_dead:\n"
                "    -> game_over\n"
                "}\n"
                "-> sect280",
                "// P3: Blanket-gated -1 (possess Blanket avoids loss) + loud\n"
                "{ b10_has_blanket == 1:\n"
                "    **Rested with Blanket.**\n"
                "- else:\n"
                "    ~ lw_end = lw_end - 1\n"
                "    ~ check_death()\n"
                "    **Lost 1 END. (END: {lw_end})**\n"
                "}\n"
                "{lw_dead:\n"
                "    -> game_over\n"
                "}\n"
                "-> sect280")]


def generic_pass(errors):
    gen_curing, gen_alether, gen_heal = [], [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        for sid, _s, _e in spans:
            k = knots[sid]
            if "~ end_section_healing(0)" in k and "b10_curing_tick" not in k:
                n = k.count("~ end_section_healing(0)")
                if n != 1:
                    errors.append(f"sect{sid} curing-tick found {n}x (want 1x)")
                    continue
                if any((v) in k for v in HEAL_VERBS_B10):
                    errors.append(f"sect{sid} curing-tick skipped: combat knot with healing(0)")
                    continue
                knots[sid] = k.replace(
                    "~ end_section_healing(0)",
                    "~ end_section_healing(0)\n// P3: Curing +1/section non-combat\n~ b10_curing_tick(0)", 1)
                gen_curing.append(sid)
        gen_alether.extend(sweep_offer_before_combat(
            knots, spans, offer_line=ALETHER_OFFER,
            marker_comment=ALETHER_MARKER, verbs=OFFER_VERBS_B10))
        gen_heal.extend(sweep_healing_posts(
            knots, spans, gated=HEALING_GATED_P3, verbs=HEAL_VERBS_B10,
            exclude=(), skip_markers=("offer_laumspur_potion",),
            errors=errors, err_label="healing-post"))
        out = [head]
        for sid, _s, _e in spans:
            out.append(knots[sid])
        new_text = "".join(out)
        if new_text != text:
            write_text(p, new_text)
    print(f"p3: generic Curing knots count={len(gen_curing)}")
    print(f"p3: generic Alether knots={sorted(gen_alether)} count={len(gen_alether)}")
    print(f"p3: generic healing-post knots={sorted(gen_heal)} count={len(gen_heal)}")
    return gen_curing, gen_alether, gen_heal


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P3 marker (bug)",
                              draft_hint="run draft.py --book 10 first")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b10_curing_tick", "function b10_require_meal",
                 "function b10_require_meal_plain",
                 "function drink_laumspur_potion",
                 "=== offer_laumspur_potion ===",
                 "function b10_swallow_alether",
                 "=== offer_b10_alether ===",
                 "function b10_bonus_alether",
                 "VAR b10_alether_active"):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 rules patch first")
    # Dec 11: 23 -> 28 (+5 clone clears in combat_win_branch_temp for sect28).
    if rules.count("b10_alether_active = 0 // P3") != 28:
        errors.append("rules.ink Alether clears want 28x (one per clear_alether)")
    generic_pass(errors)
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    n_tick = sum(1 for k in tables.values() if "b10_curing_tick(0)" in k)
    n_post = sum(1 for k in tables.values() if "offer_laumspur_potion" in k)
    n_aleth = sum(1 for k in tables.values() if "offer_b10_alether" in k)
    # B10: 350 - 43 combat = 307 non-combat (healing0); 43 combat healing-post + Alether
    if n_tick != 307:
        errors.append(f"Curing ticks post-state {n_tick} knots (want 307)")
    if n_post != 43:
        errors.append(f"healing-post post-state {n_post} knots (want 43)")
    if n_aleth != 43:
        errors.append(f"Alether pre post-state {n_aleth} knots (want 43)")
    for sid, k in tables.items():
        if "b10_curing_tick(0)" in k and "offer_laumspur_potion" in k:
            errors.append(f"sect{sid} has both Curing tick and heal-post (want xor)")
        if "b10_curing_tick(0)" in k and "offer_b10_alether" in k:
            errors.append(f"sect{sid} has both Curing tick and Alether pre (want xor)")
    for sid in MEAL_NOTES:
        k = tables.get(sid, "")
        for need in ("b10_require_meal()", "ate == 2", "ate == 3",
                     "Lost 3 END. (END: {lw_end})", "(END: {lw_end})"):
            if need not in k:
                errors.append(f"sect{sid} P3 meal pattern missing ({need})")
        if "b10_require_meal_plain()" in k:
            errors.append(f"sect{sid} must not use plain (wilderness Hunt-exempt)")
        if "**No Meal: -3 END.**" in k:
            errors.append(f"sect{sid} stale P2 starve print still present")
    k29 = tables.get(29, "")
    for need in ("b10_has_blanket == 1", "Rested with Blanket",
                 "Lost 1 END. (END: {lw_end})"):
        if need not in k29:
            errors.append(f"sect29 P3 pattern missing ({need})")
    if "b10_curing_tick(0)" not in tables.get(1, ""):
        errors.append("sect1 Curing tick missing (sweep failed)")
    # Win-only gate + Alether order spot-check (first combat knot)
    k2 = tables.get(2, "")
    h_idx = k2.find("offer laumspur post-combat")
    if h_idx < 0:
        errors.append("sect2 heal-post missing")
    elif '"timeout"' in k2[h_idx:h_idx + 600] or '"evaded"' in k2[h_idx:h_idx + 600]:
        errors.append("sect2 heal gate not win-only (want win-only)")
    a_idx = k2.find("offer_b10_alether")
    c_idx = k2.find("-> combat(")
    if a_idx < 0 or c_idx < 0:
        errors.append("sect2 Alether pre missing")
    elif a_idx > c_idx:
        errors.append("sect2 Alether misordered (want Alether->combat)")
    # 274 sequential: 2 Alether offers (one per bout), 1 heal-post
    k274 = tables.get(274, "")
    if k274.count("-> offer_b10_alether ->") != 2:
        errors.append("sect274 Alether want 2x (one per sequential bout)")
    if k274.count("offer laumspur post-combat") != 1:
        errors.append("sect274 heal-post want 1x (post-both)")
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
