#!/usr/bin/env python3
"""P3 meal/heal for Book 11 draft (idempotent, stdlib only).

Upgrades 8 P2 meals (35/138/245/276/334 Hunt-first wilderness + 74/143/231 plain Hunt-barred/indoor, Senara+3 fallback, starve prints gain loud END values)
+ 4 cost fixes (118 Curing-Mentora/Nexus-Primate-gated -5, 217 Nexus-gated
-3, 313 Solaris-gated -3, 234 -6 loud + Laumspur-gated 277) plus 2 generic
sweeps: Curing tick after every healing(0) non-combat, healing-post
win-only (Laumspur+Haina+Flask) after every healing(1) combat. B11 has no
Alether (270 flavor only, kit 9 has none), so no Alether pre-combat sweep.
Section numbers, stat numbers and Ink code templates only. Match patterns
avoid prose (Ink code context + divert targets + P1/P2 markers).

Requires book11/rules.ink P3 extensions (b11_curing_tick, b11_require_meal
/plain, drink/offer Laumspur, drink/offer Haina, drink/offer Flask,
b11_bonus_alether dummy) before inklecate. Bare **bold**; fix_bold_cond
guards later.

Idempotent: knots with `// P3:` skip explicit; generic skips knots with
ticks/offers. Fails loudly (exit 1) if pattern missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts
from lw_ops import sweep_healing_posts

HERE = Path(__file__).resolve().parent
BOOK11 = HERE.parent
FULL = BOOK11 / "build" / "full"
CHUNKS = book_paths(BOOK11).chunks
RULES = BOOK11 / "rules.ink"

MARKER = "// P3:"

OFFER_VERBS_B11 = ("combat_win_branch(", "combat_threshold(",
                   "combat_temp(", "combat(")
HEAL_VERBS_B11 = tuple("-> " + v for v in OFFER_VERBS_B11)

HEALING_GATED_P3 = (
    "~ end_section_healing(1)\n"
    "// P3: offer healing post-combat (win-only)\n"
    '{combat_result == "win" and lw_dead == 0:\n'
    "-> offer_laumspur_potion ->\n"
    "-> offer_b11_haina ->\n"
    "-> offer_b11_flask ->\n"
    "}"
)


def _meal_hunt_p3(note):
    old = ("// P2: meal Hunt else 1 else Senara+3 else -3 (%s)\n" % note
           + "~ temp ate = b11_require_meal()\n"
           + "{ ate == 2:\n"
           + "    **Foraged with Huntmastery. Meals: {meals}.**\n"
           + "}\n"
           + "{ ate == 1:\n"
           + "    **Ate 1 Meal. Meals: {meals}.**\n"
           + "}\n"
           + "{ ate == 3:\n"
           + "    **Ate Senara (+3 END). Left: {b11_senara_meals}.**\n"
           + "}\n"
           + "{ ate == 0:\n"
           + "    **No Meal: -3 END.**\n"
           + "}\n"
           + "{lw_dead:\n"
           + "    -> game_over\n"
           + "}\n")
    new = ("// P2: meal Hunt else 1 else Senara+3 else -3 (%s)\n" % note
           + "// P3: meal Hunt-first + Senara+3 loud END (wilderness Hunt-exempt)\n"
           + "~ temp ate = b11_require_meal()\n"
           + "{ ate == 2:\n"
           + "    **Foraged with Huntmastery. Meals: {meals}.**\n"
           + "}\n"
           + "{ ate == 1:\n"
           + "    **Ate 1 Meal. Meals: {meals}.**\n"
           + "}\n"
           + "{ ate == 3:\n"
           + "    **Ate Senara (+3 END). Left: {b11_senara_meals}. (END: {lw_end})**\n"
           + "}\n"
           + "{ ate == 0:\n"
           + "    **No Meal: Lost 3 END. (END: {lw_end})**\n"
           + "}\n"
           + "{lw_dead:\n"
           + "    -> game_over\n"
           + "}\n")
    return ("str", old, new)


def _meal_plain_p3(note):
    old = ("// P2: meal plain 1 else Senara+3 else -3 no-Hunt (%s)\n" % note
           + "~ temp ate = b11_require_meal_plain()\n"
           + "{ ate == 1:\n"
           + "    **Ate 1 Meal. Meals: {meals}.**\n"
           + "}\n"
           + "{ ate == 3:\n"
           + "    **Ate Senara (+3 END). Left: {b11_senara_meals}.**\n"
           + "}\n"
           + "{ ate == 0:\n"
           + "    **No Meal: -3 END.**\n"
           + "}\n"
           + "{lw_dead:\n"
           + "    -> game_over\n"
           + "}\n")
    new = ("// P2: meal plain 1 else Senara+3 else -3 no-Hunt (%s)\n" % note
           + "// P3: meal plain + Senara+3 loud END (Hunt barred)\n"
           + "~ temp ate = b11_require_meal_plain()\n"
           + "{ ate == 1:\n"
           + "    **Ate 1 Meal. Meals: {meals}.**\n"
           + "}\n"
           + "{ ate == 3:\n"
           + "    **Ate Senara (+3 END). Left: {b11_senara_meals}. (END: {lw_end})**\n"
           + "}\n"
           + "{ ate == 0:\n"
           + "    **No Meal: Lost 3 END. (END: {lw_end})**\n"
           + "}\n"
           + "{lw_dead:\n"
           + "    -> game_over\n"
           + "}\n")
    return ("str", old, new)


MEAL_HUNT_NOTES = {
    35: "single ->222 kept",
    138: "map-check FP, RNT kept",
    245: "single ->264 kept",
    276: "map-check FP, RNT kept",
    334: "single ->112 kept",
}

MEAL_PLAIN_NOTES = {
    74: "single ->117 kept",
    143: "Backpack-word FP, single ->117 kept",
    231: "170 branch, then Sword take",
}

PATCHES = {sid: [_meal_hunt_p3(note)] for sid, note in MEAL_HUNT_NOTES.items()}
for sid, note in MEAL_PLAIN_NOTES.items():
    PATCHES[sid] = [_meal_plain_p3(note)]

PATCHES[118] = [("str",
                "~ lw_end = lw_end - 5\n"
                "~ check_death()\n"
                "{lw_dead:\n"
                "    -> game_over\n"
                "}\n"
                "-> sect276",
                "// P3: Nexus/Curing-gated -5 + loud (Curing Mentora+ or Nexus Primate+ avoids)\n"
                "~ temp resist118 = 0\n"
                "{ b11_has_disc(Curing) == 1 and b11_is_mentora() == 1:\n"
                "    ~ resist118 = 1\n"
                "}\n"
                "{ b11_has_disc(Nexus) == 1 and b11_is_primate() == 1:\n"
                "    ~ resist118 = 1\n"
                "}\n"
                "{ resist118 == 1:\n"
                "    **Resisted marsh gas.**\n"
                "- else:\n"
                "    ~ lw_end = lw_end - 5\n"
                "    ~ check_death()\n"
                "    **Lost 5 END. (END: {lw_end})**\n"
                "}\n"
                "{lw_dead:\n"
                "    -> game_over\n"
                "}\n"
                "-> sect276")]

PATCHES[217] = [("str",
                "~ lw_end = lw_end - 3\n"
                "~ check_death()\n"
                "{lw_dead:\n"
                "    -> game_over\n"
                "}\n"
                "-> sect195",
                "// P3: Nexus-gated -3 + loud\n"
                "{ b11_has_disc(Nexus) == 1:\n"
                "    **Resisted fumes.**\n"
                "- else:\n"
                "    ~ lw_end = lw_end - 3\n"
                "    ~ check_death()\n"
                "    **Lost 3 END. (END: {lw_end})**\n"
                "}\n"
                "{lw_dead:\n"
                "    -> game_over\n"
                "}\n"
                "-> sect195")]

PATCHES[313] = [("str",
                "~ lw_end = lw_end - 3\n"
                "~ check_death()\n"
                "{lw_dead:\n"
                "    -> game_over\n"
                "}\n"
                "-> sect161",
                "// P3: Solaris-gated -3 + loud\n"
                "{ b11_has_solaris() == 1:\n"
                "    **Sure-footed, no injury.**\n"
                "- else:\n"
                "    ~ lw_end = lw_end - 3\n"
                "    ~ check_death()\n"
                "    **Lost 3 END. (END: {lw_end})**\n"
                "}\n"
                "{lw_dead:\n"
                "    -> game_over\n"
                "}\n"
                "-> sect161")]

PATCHES[234] = [("str",
                "~ lw_end = lw_end - 6\n"
                "~ check_death()\n"
                "{lw_dead:\n"
                "    -> game_over\n"
                "}\n"
                "+ [Laumwort, or Oede herb.] **Laumwort, or Oede herb.** -> sect277\n"
                "+ [Do not possess any of these items.] **Do not possess any of these items.** -> sect11",
                "// P3: -6 loud + Laumspur-gated 277 (pack LaumspurPotion, 11 open)\n"
                "~ lw_end = lw_end - 6\n"
                "~ check_death()\n"
                "**Lost 6 END. (END: {lw_end})**\n"
                "{lw_dead:\n"
                "    -> game_over\n"
                "}\n"
                "+ {pack ? LaumspurPotion} [Laumwort, or Oede herb.] **Laumwort, or Oede herb.** -> sect277\n"
                "+ [Do not possess any of these items.] **Do not possess any of these items.** -> sect11")]


def generic_pass(errors):
    gen_curing, gen_heal = [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        for sid, _s, _e in spans:
            k = knots[sid]
            if "~ end_section_healing(0)" in k and "b11_curing_tick" not in k:
                n = k.count("~ end_section_healing(0)")
                if n != 1:
                    errors.append(f"sect{sid} curing-tick found {n}x (want 1x)")
                    continue
                if any((v) in k for v in HEAL_VERBS_B11):
                    errors.append(f"sect{sid} curing-tick skipped: combat knot with healing(0)")
                    continue
                knots[sid] = k.replace(
                    "~ end_section_healing(0)",
                    "~ end_section_healing(0)\n// P3: Curing +1/section non-combat\n~ b11_curing_tick(0)", 1)
                gen_curing.append(sid)
        gen_heal.extend(sweep_healing_posts(
            knots, spans, gated=HEALING_GATED_P3, verbs=OFFER_VERBS_B11,
            exclude=(), skip_markers=("offer_laumspur_potion", "offer_b11_haina", "offer_b11_flask",),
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



def threshold_heal_pass(errors):
    """R1: widen heal-post gate to win-or-threshold for 22/97/206/274 (threshold 20->306)."""
    any_dirty = False
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid in (22, 97, 206, 274):
            if sid not in knots:
                continue
            k = knots[sid]
            if 'offer healing post-combat (win-or-threshold)' in k:
                continue
            old = '{"combat_result == "win" and lw_dead == 0:'
            # actual file uses {combat_result == "win" ... (no empty-string guard, P3 emits bare)
            old2 = '{combat_result == "win" and lw_dead == 0:'
            if old2 not in k:
                errors.append(f"sect{sid} threshold heal base win-only gate missing")
                continue
            new = '// P3: offer healing post-combat (win-or-threshold)' + chr(10) + '{(combat_result == "win" or combat_result == "threshold") and lw_dead == 0:'
            # Replace marker + gate: marker is '// P3: offer healing post-combat (win-only)' then gate
            k = k.replace('// P3: offer healing post-combat (win-only)', '// P3: offer healing post-combat (win-or-threshold)', 1)
            k = k.replace(old2, '{(combat_result == "win" or combat_result == "threshold") and lw_dead == 0:', 1)
            knots[sid] = k
            dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(p, "".join(out))
            any_dirty = True
    if any_dirty:
        print("p3: threshold heal-post widened 22/97/206/274")
    else:
        print("p3: threshold heal-post already-widened-skipped")


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P3 marker (bug)",
                              draft_hint="run draft.py --book 11 first")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b11_curing_tick", "function b11_require_meal",
                 "function b11_require_meal_plain",
                 "function drink_laumspur_potion",
                 "=== offer_laumspur_potion ===",
                 "function drink_b11_haina",
                 "=== offer_b11_haina ===",
                 "function drink_b11_flask",
                 "=== offer_b11_flask ===",
                 "function b11_bonus_alether",
                 "VAR b11_alether_active"):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 rules patch first")
    if "pack ? AletherPotion" in rules and "offer_b11_alether" in rules:
        errors.append("rules.ink must not define B11 Alether offer (B11 has no Alether)")
    generic_pass(errors)
    threshold_heal_pass(errors)
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    n_tick = sum(1 for k in tables.values() if "b11_curing_tick(0)" in k)
    n_post = sum(1 for k in tables.values() if "offer healing post-combat" in k)
    n_laum = sum(1 for k in tables.values() if "offer_laumspur_potion" in k)
    n_haina = sum(1 for k in tables.values() if "offer_b11_haina" in k)
    n_flask = sum(1 for k in tables.values() if "offer_b11_flask" in k)
    # B11: 350 - 40 combat = 310 non-combat (healing0); 40 combat healing-post triple
    if n_tick != 310:
        errors.append(f"Curing ticks post-state {n_tick} knots (want 310)")
    if n_post != 40:
        errors.append(f"healing-post post-state {n_post} knots (want 40)")
    if n_laum != 40:
        errors.append(f"Laumspur post-state {n_laum} knots (want 40)")
    if n_haina != 40:
        errors.append(f"Haina post-state {n_haina} knots (want 40)")
    if n_flask != 40:
        errors.append(f"Flask post-state {n_flask} knots (want 40)")
    for sid, k in tables.items():
        if "b11_curing_tick(0)" in k and "offer healing post-combat" in k:
            errors.append(f"sect{sid} has both Curing tick and heal-post (want xor)")
    for sid in MEAL_HUNT_NOTES:
        k = tables.get(sid, "")
        for need in ("b11_require_meal()", "ate == 2",
                     "Lost 3 END. (END: {lw_end})", "(END: {lw_end})"):
            if need not in k:
                errors.append(f"sect{sid} P3 meal pattern missing ({need})")
        if "b11_require_meal_plain()" in k:
            errors.append(f"sect{sid} must not use plain (wilderness Hunt-exempt)")
        if "**No Meal: -3 END.**" in k:
            errors.append(f"sect{sid} stale P2 starve print still present")
    for sid in MEAL_PLAIN_NOTES:
        k = tables.get(sid, "")
        for need in ("b11_require_meal_plain()", "ate == 1",
                     "Lost 3 END. (END: {lw_end})", "(END: {lw_end})"):
            if need not in k:
                errors.append(f"sect{sid} P3 meal pattern missing ({need})")
        if "ate == 2" in k:
            errors.append(f"sect{sid} must not use Hunt (Hunt barred)")
        if "**No Meal: -3 END.**" in k:
            errors.append(f"sect{sid} stale P2 starve print still present")
    for sid, needs in ((118, ("resist118", "Resisted marsh gas", "Lost 5 END. (END: {lw_end})")),
                       (217, ("b11_has_disc(Nexus)", "Resisted fumes", "Lost 3 END. (END: {lw_end})")),
                       (313, ("b11_has_solaris", "Sure-footed", "Lost 3 END. (END: {lw_end})")),
                       (234, ("Lost 6 END. (END: {lw_end})", "pack ? LaumspurPotion", "-> sect277", "-> sect11"))):
        k = tables.get(sid, "")
        for need in needs:
            if need not in k:
                errors.append(f"sect{sid} P3 pattern missing ({need})")
    if "b11_curing_tick(0)" not in tables.get(1, ""):
        errors.append("sect1 Curing tick missing (sweep failed)")
    # Win-only gate spot-check (first combat knot 10)
    k10 = tables.get(10, "")
    h_idx = k10.find("offer healing post-combat")
    if h_idx < 0:
        errors.append("sect10 heal-post missing")
    elif '"timeout"' in k10[h_idx:h_idx + 800] or '"evaded"' in k10[h_idx:h_idx + 800]:
        errors.append("sect10 heal gate not win-only (want win-only)")
    if "offer_b11_haina" not in k10 or "offer_b11_flask" not in k10:
        errors.append("sect10 heal-post triple missing Haina/Flask")
    # R1: threshold 4 win-or-threshold gate spot-check (22 sample + all 4)
    for _tsid in (22, 97, 206, 274):
        _k = tables.get(_tsid, "")
        if "offer healing post-combat (win-or-threshold)" not in _k:
            errors.append(f"sect{_tsid} heal-post win-or-threshold marker missing")
        if '(combat_result == "win" or combat_result == "threshold")' not in _k:
            errors.append(f"sect{_tsid} heal gate not win-or-threshold")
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
