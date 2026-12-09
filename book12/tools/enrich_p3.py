#!/usr/bin/env python3
"""P3 meal/heal/costs for Book 12 draft (idempotent, stdlib only).

Upgrades 8 P2 meal structures (36/137/157/174/271/284 Hunt-first wilderness
+ 144/338 plain Hunt-barred cabin, Gnallia+2 fallback, starve -3 loud END)
+ Gnallia sect93 eat-note, plus 3 generic sweeps: Curing tick after every
healing(0) non-combat, healing-post win-only (Laumspur) after every
healing(1) combat, loud prints for fixed-amount coded END losses + explicit sect13/183 fixed losses and sect50 restore (R3).
Section numbers, stat numbers and Ink code templates only. Match patterns
avoid prose (Ink code context + divert targets + P2 markers).

Requires book12/rules.ink P3 extensions (b12_curing_tick, b12_require_meal,
b12_require_meal_plain, drink/offer Laumspur) before inklecate. Bare
**bold**; fix_bold_cond guards later.

Idempotent: knots with `// P3:` skip explicit; generics skip knots with
ticks/offers/loud markers. Fails loudly (exit 1) if pattern missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts
from lw_ops import sweep_healing_posts

HERE = Path(__file__).resolve().parent
BOOK12 = HERE.parent
FULL = BOOK12 / "build" / "full"
CHUNKS = book_paths(BOOK12).chunks
RULES = BOOK12 / "rules.ink"

MARKER = "// P3:"

OFFER_VERBS_B12 = ("combat_win_branch(", "combat_temp(", "combat(")
HEAL_VERBS_B12 = tuple("-> " + v for v in OFFER_VERBS_B12)

HEALING_GATED_P3 = (
    "~ end_section_healing(1)\n"
    "// P3: offer healing post-combat (win-only)\n"
    '{combat_result == "win" and lw_dead == 0:\n'
    "-> offer_b12_laumspur ->\n"
    "}"
)

LOUD_RE = re.compile(r"(?m)^~ lw_end = lw_end - (\d+)\n~ check_death\(\)$")
LOUD_SIDS = [9, 12, 16, 42, 44, 53, 67, 136, 220, 226, 237, 244, 267, 276, 288, 333, 13, 183]  # 13/183 R3 explicit (coded here, not generic)


def _meal_hunt_p3(sid, note):
    old = ("// P2: meal structure wild Hunt-exempt (eat/starve logic P3) (%s)\n" % note
           + "~ temp meal%d_hunt = 0\n" % sid
           + "{ b12_has_disc(Huntmastery):\n"
           + "    ~ meal%d_hunt = 1\n" % sid
           + "}\n")
    new = ("// P2: meal structure wild Hunt-exempt (eat/starve logic P3) (%s)\n" % note
           + "// P3: meal Hunt-first + Gnallia+2 loud END (wilderness Hunt-exempt)\n"
           + "~ temp ate = b12_require_meal()\n"
           + "{ ate == 2:\n"
           + "    **Foraged with Huntmastery. Meals: {meals}.**\n"
           + "}\n"
           + "{ ate == 1:\n"
           + "    **Ate 1 Meal. Meals: {meals}.**\n"
           + "}\n"
           + "{ ate == 4:\n"
           + "    **Ate Gnallia (+2 END). Gnallia: {b12_gnallia_meals}. (END: {lw_end})**\n"
           + "}\n"
           + "{ ate == 0:\n"
           + "    **No Meal: Lost 3 END. (END: {lw_end})**\n"
           + "}\n"
           + "{lw_dead:\n"
           + "    -> game_over\n"
           + "}\n")
    return ("str", old, new)


def _meal_plain_p3(sid, note):
    old = ("// P2: meal structure plain Hunt-barred (eat/starve logic P3) (%s)\n" % note
           + "~ temp meal%d_plain = 1\n" % sid)
    new = ("// P2: meal structure plain Hunt-barred (eat/starve logic P3) (%s)\n" % note
           + "// P3: meal plain + Gnallia+2 loud END (Hunt barred)\n"
           + "~ temp ate = b12_require_meal_plain()\n"
           + "{ ate == 1:\n"
           + "    **Ate 1 Meal. Meals: {meals}.**\n"
           + "}\n"
           + "{ ate == 4:\n"
           + "    **Ate Gnallia (+2 END). Gnallia: {b12_gnallia_meals}. (END: {lw_end})**\n"
           + "}\n"
           + "{ ate == 0:\n"
           + "    **No Meal: Lost 3 END. (END: {lw_end})**\n"
           + "}\n"
           + "{lw_dead:\n"
           + "    -> game_over\n"
           + "}\n")
    return ("str", old, new)


MEAL_HUNT_NOTES = {
    36: "single ->10 kept",
    137: "single ->165 kept",
    157: "choices kept",
    174: "choices kept",
    271: "after takes, single ->200 kept",
    284: "single ->146 kept",
}

MEAL_PLAIN_NOTES = {
    144: "locked cabin, choices kept",
    338: "locked cabin, choices kept",
}

PATCHES = {sid: [_meal_hunt_p3(sid, note)] for sid, note in MEAL_HUNT_NOTES.items()}
for sid, note in MEAL_PLAIN_NOTES.items():
    PATCHES[sid] = [_meal_plain_p3(sid, note)]

PATCHES[93] = [("str",
                "// P2: Gnallia Meals take partial <=10 (pack slots; +2 END eat logic P3; single ->303 kept)\n",
                "// P2: Gnallia Meals take partial <=10 (pack slots; +2 END eat logic P3; single ->303 kept)\n"
                "// P3: Gnallia eaten as Meal fallback (+2 END each) via b12_require_meal sites; sect93 take kept\n")]

PATCHES[13] = [("str",
                "-> sect48\n",
                "// P3: loud END loss (R3 explicit fixed -5; was mech_untodoed FP allow)\n"
                "~ lw_end = lw_end - 5\n"
                "~ check_death()\n"
                "**Lost 5 END. (END: {lw_end})**\n"
                "{lw_dead:\n"
                "    -> game_over\n"
                "}\n"
                "-> sect48\n")]

PATCHES[183] = [("str",
                "-> sect300\n",
                "// P3: loud END loss (R3 explicit fixed -4; was mech_untodoed FP allow)\n"
                "~ lw_end = lw_end - 4\n"
                "~ check_death()\n"
                "**Lost 4 END. (END: {lw_end})**\n"
                "{lw_dead:\n"
                "    -> game_over\n"
                "}\n"
                "-> sect300\n")]

PATCHES[50] = [("str",
                "+ [The Magnakai Discipline of Divination.] **The Magnakai Discipline of Divination.** -> sect203\n",
                "// P3: restore END to original level (R3 explicit; was mech_nodigit FP allow)\n"
                "{lw_dead == 0:\n"
                "    ~ lw_end = lw_end_max\n"
                "    **Restored END to maximum. (END: {lw_end})**\n"
                "}\n"
                "+ [The Magnakai Discipline of Divination.] **The Magnakai Discipline of Divination.** -> sect203\n")]


def generic_pass(errors):
    gen_curing, gen_heal, gen_loud = [], [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        for sid, _s, _e in spans:
            k = knots[sid]
            if "~ end_section_healing(0)" in k and "b12_curing_tick" not in k:
                n = k.count("~ end_section_healing(0)")
                if n != 1:
                    errors.append(f"sect{sid} curing-tick found {n}x (want 1x)")
                    continue
                if any((v) in k for v in HEAL_VERBS_B12):
                    errors.append(f"sect{sid} curing-tick skipped: combat knot with healing(0)")
                    continue
                knots[sid] = k.replace(
                    "~ end_section_healing(0)",
                    "~ end_section_healing(0)\n// P3: Curing +1/section non-combat\n~ b12_curing_tick(0)", 1)
                gen_curing.append(sid)
            k = knots[sid]
            if "// P3: loud" not in k:
                def _loud_repl(m):
                    return ("~ lw_end = lw_end - %s\n~ check_death()\n"
                            "// P3: loud END loss\n"
                            "**Lost %s END. (END: {lw_end})**" % (m.group(1), m.group(1)))
                newk, nsub = LOUD_RE.subn(_loud_repl, k)
                if nsub:
                    if nsub != 1:
                        errors.append(f"sect{sid} loud-loss found {nsub}x (want 1x)")
                        continue
                    knots[sid] = newk
                    gen_loud.append(sid)
        gen_heal.extend(sweep_healing_posts(
            knots, spans, gated=HEALING_GATED_P3, verbs=OFFER_VERBS_B12,
            exclude=(), skip_markers=("offer_b12_laumspur",),
            errors=errors, err_label="healing-post"))
        out = [head]
        for sid, _s, _e in spans:
            out.append(knots[sid])
        new_text = "".join(out)
        if new_text != text:
            write_text(p, new_text)
    print(f"p3: generic Curing knots count={len(gen_curing)}")
    print(f"p3: generic healing-post knots={sorted(gen_heal)} count={len(gen_heal)}")
    print(f"p3: generic loud-loss knots={sorted(gen_loud)} count={len(gen_loud)}")
    return gen_curing, gen_heal, gen_loud


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P3 marker (bug)",
                              draft_hint="run draft.py --book 12 first (then enrich_p1, enrich_p2)")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b12_curing_tick", "function b12_require_meal",
                 "function b12_require_meal_plain",
                 "function drink_b12_laumspur",
                 "=== offer_b12_laumspur ===",
                 "function b12_can_undo", "function b12_wm_can_undo",
                 "=== b12_learn(d) ===", "=== b12_wm_learn(w) ===",
                 "=== new_character_new ===", "=== veteran_character ===",
                 "VAR b12_undo9", "VAR b12_wm_undo9", "VAR b12_has_lantern"):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 rules first")
    generic_pass(errors)
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    n_tick = sum(1 for k in tables.values() if "b12_curing_tick(0)" in k)
    n_post = sum(1 for k in tables.values() if "offer healing post-combat" in k)
    n_laum = sum(1 for k in tables.values() if "offer_b12_laumspur" in k)
    n_loud = sum(1 for k in tables.values() if "// P3: loud" in k)
    # B12: 350 - 65 combat = 285 non-combat (healing0); 65 combat healing-post Laumspur
    if n_tick != 285:
        errors.append(f"Curing ticks post-state {n_tick} knots (want 285)")
    if n_post != 65:
        errors.append(f"healing-post post-state {n_post} knots (want 65)")
    if n_laum != 65:
        errors.append(f"Laumspur post-state {n_laum} knots (want 65)")
    if n_loud != len(LOUD_SIDS):
        errors.append(f"loud-loss post-state {n_loud} knots (want {len(LOUD_SIDS)})")
    for sid in LOUD_SIDS:
        if "// P3: loud" not in tables.get(sid, ""):
            errors.append(f"sect{sid} P3 loud-loss marker missing")
    for sid, amt in ((13, 5), (183, 4)):
        if "~ lw_end = lw_end - %d" % amt not in tables.get(sid, ""):
            errors.append(f"sect{sid} P3 explicit loss missing (R3)")
    if "~ lw_end = lw_end_max" not in tables.get(50, ""):
        errors.append("sect50 P3 restore missing (R3)")
    for sid, k in tables.items():
        if "b12_curing_tick(0)" in k and "offer healing post-combat" in k:
            errors.append(f"sect{sid} has both Curing tick and heal-post (want xor)")
    for sid in MEAL_HUNT_NOTES:
        k = tables.get(sid, "")
        for need in ("b12_require_meal()", "ate == 2", "ate == 4",
                     "Lost 3 END. (END: {lw_end})", "(END: {lw_end})"):
            if need not in k:
                errors.append(f"sect{sid} P3 meal pattern missing ({need})")
        if "b12_require_meal_plain()" in k:
            errors.append(f"sect{sid} must not use plain (wilderness Hunt-exempt)")
        if "meal%d_hunt" % sid in k and "b12_require_meal()" not in k:
            errors.append(f"sect{sid} stale P2 meal temp still present")
    for sid in MEAL_PLAIN_NOTES:
        k = tables.get(sid, "")
        for need in ("b12_require_meal_plain()", "ate == 1", "ate == 4",
                     "Lost 3 END. (END: {lw_end})", "(END: {lw_end})"):
            if need not in k:
                errors.append(f"sect{sid} P3 meal pattern missing ({need})")
        if "ate == 2" in k:
            errors.append(f"sect{sid} must not use Hunt (Hunt barred)")
    if "Gnallia eaten as Meal fallback" not in tables.get(93, ""):
        errors.append("sect93 P3 Gnallia eat-note missing")
    if "b12_curing_tick(0)" not in tables.get(1, ""):
        errors.append("sect1 Curing tick missing (sweep failed)")
    # Win-only gate spot-check (first combat knot 2)
    k2 = tables.get(2, "")
    h_idx = k2.find("offer healing post-combat")
    if h_idx < 0:
        errors.append("sect2 heal-post missing")
    elif '{combat_result == "win" and lw_dead == 0:' not in k2[h_idx:h_idx + 300]:
        errors.append("sect2 heal gate not win-only")
    if "offer_b12_laumspur" not in k2:
        errors.append("sect2 heal-post Laumspur missing")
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
