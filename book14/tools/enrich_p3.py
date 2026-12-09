#!/usr/bin/env python3
"""P3 meal/heal/restore upgrades for Book 14 draft (idempotent, stdlib only).

Meal census 20 word-boundary sects = 6 Grand Huntmastery hunt-first
(7/115/190/278/298/304; raw meal sentence names Grand Huntmastery with
eat/Meal in the same sentence, plain eat sects 0, coded P2, prints
upgraded loud here) + 1 dual-exempt (86; Grand Huntmastery and Grand
Nexus in the same sentence as Meal, unless/possess template, coded P2
via b14_require_meal_ghgn, verified) + 2 eat-notes (114/230 take 2 Meals
coded P2, no eat instruction in those sects) + 11 FP no-txn (38/64/124/
138/142/201/261/273/285/343 eat-word only, 250 unrelated discipline and
meal mentions in separate sentences; logged in decisions.log, no code).
Explicit restores: P2 basics sects6 +3 / 21 +4 / 83 +6 / 208 +3 upgraded
to loud actual-delta capped dead-guarded; missed unconditional restores
sects190/298 +2 coded here (rest sentence immediately before the meal
sentence); losses sects101/207/225/7 -3 re-verified (print only for
survivors, so the fixed print equals the actual loss; starve prints use
the b14_last_starve actual-delta VAR from P2).
Generic sweeps: retained Curing tick +1 after every end_section_healing(0)
non-combat knot (309 knots), win-only Laumspur +4 offer after every
end_section_healing(1) combat knot (41 knots; equipmnt list: after
combat, per dose; sect76 list sentence agrees). No raw sect contains a
drink-word (0 sects), so no mandatory dose-eat sect is coded; the Oede
consume at sect306 stays as coded P2 (sect130 gate unchanged) and
Laumspur doses stay dose-driven from the sect76 take. No pre-combat
dose tunnel (B13 R2 addition not cloned: B14 has no pre-combat dose
list, Laumspur is after-combat only here, Oede has no coded END amount
in sects306/130). Consumable census: no new source-proven had-guarded
consumable beyond P2 (sect223 light-source erase coded P2; wine sects
83/170/230 and torch-light sects 2/236/310/316 mentions only, no
drink/use instruction; comb word-boundary sect76 take only).
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + P2 markers + divert targets).

Requires book14/rules.ink P3 extensions (b14_curing_tick,
drink_b14_laumspur, offer_b14_laumspur) before inklecate. Bare **bold**;
fix_bold_cond guards later.

Idempotent: knots with `// P3:` skip explicit; generics skip knots with
tick/offer markers. Fails loudly (exit 1) if pattern missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts
from lw_ops import sweep_healing_posts

HERE = Path(__file__).resolve().parent
BOOK14 = HERE.parent
FULL = BOOK14 / "build" / "full"
CHUNKS = book_paths(BOOK14).chunks
RULES = BOOK14 / "rules.ink"

MARKER = "// P3:"

OFFER_VERBS_B14 = ("combat(", "combat_temp(", "combat_win_branch(",
                   "combat_threshold(")
HEAL_VERBS_B14 = tuple("-> " + v for v in OFFER_VERBS_B14)

HEALING_GATED_P3 = (
    "~ end_section_healing(1)\n"
    "// P3: offer healing post-combat (win-only)\n"
    '{combat_result == "win" and lw_dead == 0:\n'
    "-> offer_b14_laumspur ->\n"
    "}"
)

# Meal census (20): GH hunt-first 6.
MEAL_GH_NOTES = {
    7: "single ->201 kept",
    115: "fatigue loud pick coded P1 kept",
    190: "single ->201 kept; +2 restore coded below in same knot",
    278: "single ->70 kept",
    298: "single ->201 kept; +2 restore coded below in same knot",
    304: "choices kept",
}

MEAL_GHGN_NOTES = {
    86: "single ->300 kept",
}

# Meal census: eat-notes 2 (P2 take coded; no eat instruction).
MEAL_EATNOTE_MARKERS = {
    114: "// P2: trunk list takes (all Backpack Items): Rope/Lantern/SilverBowl/Whistle/BrassKey/BlackKey/Hammer + 2 Meals partial (single ->224 kept)\n",
    230: "// P2: takes Brass Key (keep one) + Sword/Dagger offers + 2 Meals partial + 80 Kika = 8 Gold Crowns + Bottle of Wine (single ->68 kept)\n",
}
MEAL_EATNOTE_NOTES = {
    114: "take 2 Meals coded P2; no eat/starve instruction",
    230: "take 2 Meals coded P2; no eat/starve instruction",
}

# Meal census: FP no-txn 11 (logged, no code).
MEAL_FP = {
    38: "FP eat-word, no meal token",
    64: "FP eat-word, no meal token",
    124: "FP eat-word, no meal token",
    138: "FP eat-word, no meal token",
    142: "FP eat-word, no meal token",
    201: "FP eat-word, no meal token",
    250: "FP unrelated discipline/meal mentions, separate sentences",
    261: "FP eat-word, no meal token",
    273: "FP eat-word, no meal token",
    285: "FP eat-word, no meal token",
    343: "FP eat-word, no meal token",
}

# Explicit restores coded basic at P2, upgraded here: sid -> (amount, P2 marker, divert note).
RESTORE_UPGRADE = {
    6: (3, "// P2: explicit restore 3 END coded basic (cap at max; P3 heal sweep revisits; single ->281 kept)\n", "single ->281 kept"),
    21: (4, "// P2: explicit restore 4 END coded basic (cap at max; P3 heal sweep revisits; single ->229 kept)\n", "single ->229 kept"),
    83: (6, "// P2: explicit restore 6 END coded basic (cap at max; P3 heal sweep revisits; single ->290 kept)\n", "single ->290 kept"),
    208: (3, "// P2: explicit restore 3 END coded basic (cap at max; P3 heal sweep revisits; single ->86 kept)\n", "single ->86 kept"),
}

# Missed unconditional restores in meal sects (rest sentence before meal sentence).
RESTORE2 = {
    190: "// P2: meal structure Grand Huntmastery-exempt basic (b14_require_meal; P3 upgrades variants; single ->201 kept)\n",
    298: "// P2: meal structure Grand Huntmastery-exempt basic (b14_require_meal; P3 upgrades variants; single ->201 kept)\n",
}

# Explicit losses re-verified at P3 (comment only; code unchanged from P2).
LOSS_REVERIFY = {
    101: "// P2: explicit -3 END coded basic (healing-transfer cost; single ->267 kept)\n",
    207: "// P2: explicit -3 END coded basic (healing-transfer cost; single ->267 kept)\n",
    225: "// P2: explicit -3 END cost coded basic (single ->172 kept)\n",
    7: "// P2: -3 exertion coded basic + meal structure Grand Huntmastery-exempt basic (b14_require_meal; P3 upgrades variants; single ->201 kept)\n",
}


def _meal_gh_p3(sid, note, ghgn=False):
    fn = "b14_require_meal_ghgn" if ghgn else "b14_require_meal"
    label = ("dual-exempt GrandHuntmastery+GrandNexus" if ghgn
             else "Grand Huntmastery hunt-first")
    old_temp = "~ temp ate%d = %s()\n" % (sid, fn)
    new_temp = ("// P3: meal %s loud END (raw template; plain 0; %s)\n" % (label, note)
                + old_temp)
    hunted = ("Hunted a meal (Grand Huntmastery + Grand Nexus)." if ghgn
              else "Hunted a meal (Grand Huntmastery).")
    old_print = '    {""}**%s**\n' % hunted
    new_print = '    {""}**%s (END: {lw_end})**\n' % hunted
    return [("str", old_temp, new_temp), ("str", old_print, new_print)]


def _restore_p3_block(sid, n):
    return ("{lw_dead == 0:\n"
            "    ~ temp r14%d = lw_end\n"
            "    ~ lw_end = lw_end + %d\n"
            "    { lw_end > lw_end_max:\n"
            "        ~ lw_end = lw_end_max\n"
            "    }\n"
            '    {""}**Restored {lw_end - r14%d} END. (END: {lw_end})**\n'
            "}\n"
            "{lw_dead:\n"
            "    -> game_over\n"
            "}\n") % (sid, n, sid)


def _restore_old_block(n):
    return ("~ lw_end = lw_end + %d\n"
            "{ lw_end > lw_end_max:\n"
            "    ~ lw_end = lw_end_max\n"
            "}\n"
            "{lw_dead:\n"
            "    -> game_over\n"
            "}\n"
            "{lw_dead == 0:\n"
            '    {""}**Restored %d ENDURANCE. (END: {lw_end})**\n'
            "}\n") % (n, n)


def _restore_upgrade_p3(sid, n, p2marker, note):
    new = (p2marker
           + "// P3: explicit restore +%d END loud capped dead-guarded (unconditional; actual-delta print; %s)\n" % (n, note)
           + _restore_p3_block(sid, n))
    return ("str", p2marker + _restore_old_block(n), new)


def _restore2_p3(sid, meal_marker):
    new = ("// P3: explicit restore +2 END loud capped dead-guarded (unconditional rest sentence before meal sentence; actual-delta print)\n"
           + _restore_p3_block(sid, 2)
           + meal_marker)
    return ("str", meal_marker, new)


PATCHES = {}

for sid, note in MEAL_GH_NOTES.items():
    PATCHES[sid] = _meal_gh_p3(sid, note)

for sid, note in MEAL_GHGN_NOTES.items():
    PATCHES[sid] = _meal_gh_p3(sid, note, ghgn=True)

for sid, marker_line in MEAL_EATNOTE_MARKERS.items():
    PATCHES[sid] = [("str", marker_line,
                     marker_line
                     + "// P3: eat-note meal census (%s)\n" % MEAL_EATNOTE_NOTES[sid])]

for sid, (n, p2marker, note) in RESTORE_UPGRADE.items():
    PATCHES[sid] = [_restore_upgrade_p3(sid, n, p2marker, note)]

for sid, meal_marker in RESTORE2.items():
    PATCHES[sid] = PATCHES[sid] + [_restore2_p3(sid, meal_marker)]

for sid, marker_line in LOSS_REVERIFY.items():
    comment = ("// P3: explicit -3 END loss re-verified (dead-guarded print; "
               "survivors lost full 3)\n")
    if sid in PATCHES:
        PATCHES[sid] = [("str", marker_line, marker_line + comment)] + PATCHES[sid]
    else:
        PATCHES[sid] = [("str", marker_line, marker_line + comment)]


def generic_pass(errors):
    gen_curing, gen_heal = [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        for sid, _s, _e in spans:
            k = knots[sid]
            if "~ end_section_healing(0)" in k and "b14_curing_tick" not in k:
                n = k.count("~ end_section_healing(0)")
                if n != 1:
                    errors.append(f"sect{sid} curing-tick found {n}x (want 1x)")
                    continue
                if any((v) in k for v in HEAL_VERBS_B14):
                    errors.append(f"sect{sid} curing-tick skipped: combat knot with healing(0)")
                    continue
                knots[sid] = k.replace(
                    "~ end_section_healing(0)",
                    "~ end_section_healing(0)\n// P3: Curing +1/section non-combat\n~ b14_curing_tick(0)", 1)
                gen_curing.append(sid)
        gen_heal.extend(sweep_healing_posts(
            knots, spans, gated=HEALING_GATED_P3, verbs=HEAL_VERBS_B14,
            exclude=(), skip_markers=("offer_b14_laumspur",),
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
                              draft_hint="run draft.py --book 14 first (then enrich_p1, enrich_p2)")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b14_curing_tick", "function drink_b14_laumspur",
                 "=== offer_b14_laumspur ===", "function b14_require_meal",
                 "function b14_require_meal_ghgn"):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 rules first")
    if "function b14_require_meal_plain" in rules:
        errors.append("rules.ink has plain meal fn (want none: plain count 0)")
    generic_pass(errors)
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    n_tick = sum(1 for k in tables.values() if "b14_curing_tick(0)" in k)
    n_post = sum(1 for k in tables.values() if "offer healing post-combat" in k)
    n_laum = sum(1 for k in tables.values() if "offer_b14_laumspur" in k)
    census = set(MEAL_GH_NOTES) | set(MEAL_GHGN_NOTES) | set(MEAL_EATNOTE_NOTES) | set(MEAL_FP)
    if len(census) != 20 or (set(MEAL_GH_NOTES) & set(MEAL_GHGN_NOTES)
                             or set(MEAL_GH_NOTES) & set(MEAL_EATNOTE_NOTES)
                             or set(MEAL_GH_NOTES) & set(MEAL_FP)
                             or set(MEAL_GHGN_NOTES) & set(MEAL_EATNOTE_NOTES)
                             or set(MEAL_GHGN_NOTES) & set(MEAL_FP)
                             or set(MEAL_EATNOTE_NOTES) & set(MEAL_FP)):
        errors.append(f"meal census overlap/count bug: {len(census)} (want 20 disjoint)")
    # B14: 350 - 41 combat = 309 non-combat (healing0); 41 combat healing-post Laumspur
    if n_tick != 309:
        errors.append(f"Curing ticks post-state {n_tick} knots (want 309)")
    if n_post != 41:
        errors.append(f"healing-post post-state {n_post} knots (want 41)")
    if n_laum != 41:
        errors.append(f"Laumspur post-state {n_laum} knots (want 41)")
    for sid, k in tables.items():
        if "b14_curing_tick(0)" in k and "offer healing post-combat" in k:
            errors.append(f"sect{sid} has both Curing tick and heal-post (want xor)")
        if "b14_require_meal_plain" in k:
            errors.append(f"sect{sid} uses plain meal fn (want none, plain count 0)")
    for sid in MEAL_GH_NOTES:
        k = tables.get(sid, "")
        for need in ("b14_require_meal()", "ate%d == 2" % sid,
                     "Hunted a meal (Grand Huntmastery). (END: {lw_end})",
                     "Ate 1 Meal. Meals: {meals}.",
                     "Starved. Lost {b14_last_starve} END. (END: {lw_end})",
                     "// P3: meal Grand Huntmastery hunt-first"):
            if need not in k:
                errors.append(f"sect{sid} P3 meal pattern missing ({need})")
    for sid in MEAL_GHGN_NOTES:
        k = tables.get(sid, "")
        for need in ("b14_require_meal_ghgn()", "ate%d == 2" % sid,
                     "Hunted a meal (Grand Huntmastery + Grand Nexus). (END: {lw_end})",
                     "Ate 1 Meal. Meals: {meals}.",
                     "Starved. Lost {b14_last_starve} END. (END: {lw_end})",
                     "// P3: meal dual-exempt GrandHuntmastery+GrandNexus"):
            if need not in k:
                errors.append(f"sect{sid} P3 meal pattern missing ({need})")
    for sid in MEAL_EATNOTE_NOTES:
        if "// P3: eat-note meal census" not in tables.get(sid, ""):
            errors.append(f"sect{sid} P3 eat-note missing")
    for sid in MEAL_FP:
        if sid not in tables:
            errors.append(f"sect{sid} FP meal knot missing (census)")
    for sid, (n, _marker, _note) in RESTORE_UPGRADE.items():
        k = tables.get(sid, "")
        for need in ("~ lw_end = lw_end + %d" % n, "Restored {lw_end - r14%d} END." % sid,
                     "// P3: explicit restore +%d END loud capped dead-guarded" % n):
            if need not in k:
                errors.append(f"sect{sid} P3 restore pattern missing ({need})")
    for sid in RESTORE2:
        k = tables.get(sid, "")
        for need in ("~ lw_end = lw_end + 2", "Restored {lw_end - r14%d} END." % sid,
                     "// P3: explicit restore +2 END loud capped dead-guarded"):
            if need not in k:
                errors.append(f"sect{sid} P3 restore2 pattern missing ({need})")
    for sid in LOSS_REVERIFY:
        k = tables.get(sid, "")
        for need in ("~ lw_end = lw_end - 3",
                     "// P3: explicit -3 END loss re-verified"):
            if need not in k:
                errors.append(f"sect{sid} P3 loss re-verify pattern missing ({need})")
    if "b14_curing_tick(0)" not in tables.get(1, ""):
        errors.append("sect1 Curing tick missing (sweep failed)")
    # Win-only gate spot-check (first combat knot 5)
    k5 = tables.get(5, "")
    h_idx = k5.find("offer healing post-combat")
    if h_idx < 0:
        errors.append("sect5 heal-post missing")
    elif '{combat_result == "win" and lw_dead == 0:' not in k5[h_idx:h_idx + 300]:
        errors.append("sect5 heal gate not win-only")
    if "offer_b14_laumspur" not in k5:
        errors.append("sect5 heal-post Laumspur missing")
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
