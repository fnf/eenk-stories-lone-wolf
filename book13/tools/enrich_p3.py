#!/usr/bin/env python3
"""P3 meal/heal/costs for Book 13 draft (idempotent, stdlib only).

Meal census 26 word-boundary sects = 12 Grand Huntmastery hunt-first
(76/83/87/106/133/198/209/217/246/254/332/346; every raw sect names Grand
Huntmastery only, frontmatter exemption unconditional, plain/barred 0 —
retained Huntmastery wording absent in meal sects) + 5 eat-note
(66/227/239 take Meals, 340 take Meals, 147 erase Meals; all coded P2,
no eat instruction in those sects) + 9 FP no-txn (13/41/115/118/249/260/
329/337/343; constants only, decisions.log).
Explicit restores 10/199/230 +3 END loud capped dead-guarded
(unconditional) + sect259 +8 resolved unconditional (token scan in
decisions.log) + sect277 Baylon consumable had-guarded consume.
Generic sweeps: retained Curing tick +1 after every end_section_healing(0)
non-combat (299 knots), healing-post win-only Laumspur +4 offer after
every end_section_healing(1) combat (51 knots; sects234/341 + equipmnt
amount, after-combat only). No sect instructs drinking a named potion
(drink-word 0 sects), so no mandatory potion-dose sect consume coded;
dose VARs from P2 retained, Laumspur doses via toolkit laumspur.
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + divert targets + P2 markers).

Requires book13/rules.ink P3 extensions (b13_curing_tick,
drink_b13_laumspur, offer_b13_laumspur, b13_has_baylon_fungi) before
inklecate. Bare **bold**; fix_bold_cond guards later.

Idempotent: knots with `// P3:` skip explicit; generics skip knots with
tick/offer markers. Fails loudly (exit 1) if pattern missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts
from lw_ops import sweep_healing_posts

HERE = Path(__file__).resolve().parent
BOOK13 = HERE.parent
FULL = BOOK13 / "build" / "full"
CHUNKS = book_paths(BOOK13).chunks
RULES = BOOK13 / "rules.ink"

MARKER = "// P3:"

OFFER_VERBS_B13 = ("combat(", "combat_temp(", "combat_win_branch(",
                   "combat_threshold(")
HEAL_VERBS_B13 = tuple("-> " + v for v in OFFER_VERBS_B13)

HEALING_GATED_P3 = (
    "~ end_section_healing(1)\n"
    "// P3: offer healing post-combat (win-only)\n"
    '{combat_result == "win" and lw_dead == 0:\n'
    "-> offer_b13_laumspur ->\n"
    "}"
)

# Meal census (26): GH hunt-first 12.
MEAL_GH_NOTES = {
    76: "single ->230 kept",
    83: "single ->75 kept",
    87: "single ->230 kept",
    106: "single ->94 kept",
    133: "single ->230 kept",
    198: "choices kept",
    209: "single ->230 kept",
    217: "meal before coded -5, single ->230 kept",
    246: "single ->94 kept",
    254: "single ->230 kept",
    332: "single ->118 kept",
    346: "single ->230 kept",
}

# Meal census: eat-notes 5 (P2 take/erase coded; no eat instruction).
MEAL_EATNOTE_MARKERS = {
    66: "// P2: takes Potion of Alether (1 dose, R3 top-up) + 1 Meal partial + Dagger offer (single ->214 kept)\n",
    147: "// P2: erase all Backpack Items and Meals (weapons/arrows/quiver kept; R1 worn margin Robe/Mask kept - not Backpack Items; combat coded P1)\n",
    227: "// P2: takes 2 Arrows/2 Meals/Daggers(1 offer)/Sword/Mirror/Rope + gold FP no amount + riddle word answer ->15 correct (fn3), cannot ->132 kept\n",
    239: "// P2: takes 1 Meal partial + Copper Key (Backpack Item; single ->347 kept)\n",
    340: "// P2: takes 2 Arrows/2 Meals/Daggers(1 offer)/Sword/Mirror/Rope (single ->158 kept)\n",
}
MEAL_EATNOTE_NOTES = {
    66: "take 1 Meal coded P2; no eat/starve instruction",
    147: "erase Meals coded P2; no eat/starve instruction",
    227: "take 2 Meals coded P2; no eat/starve instruction",
    239: "take 1 Meal coded P2; no eat/starve instruction",
    340: "take 2 Meals coded P2; no eat/starve instruction",
}

# Meal census: FP no-txn 9 (logged, no code).
MEAL_FP = {
    13: "FP eaten-word no meal txn",
    41: "FP meal-mention no txn (other party)",
    115: "FP eaten-word no meal txn",
    118: "FP eating-word no meal txn",
    249: "FP eaten-word no meal txn",
    260: "FP meal-mention no txn (offered flavour, no instruction)",
    329: "FP eaten-word no meal txn",
    337: "FP meal-mention no txn (other party)",
    343: "FP eating-word + coded -6 kept P1",
}

RESTORE3 = {
    10: "-> sect160\n",
    199: "-> sect101\n",
    230: "-> sect160\n",
}


def _meal_gh_p3(sid, note):
    old_temp = "~ temp ate%d = b13_require_meal()\n" % sid
    new_temp = ("// P3: meal Grand Huntmastery hunt-first loud END (raw GH-template, plain/barred 0; %s)\n" % note
                + old_temp)
    old_print = '    {""}**Hunted a meal (Grand Huntmastery).**\n'
    new_print = '    {""}**Hunted a meal (Grand Huntmastery). (END: {lw_end})**\n'
    return [("str", old_temp, new_temp), ("str", old_print, new_print)]


def _restore3_p3(sid, divert):
    # R1: print ACTUAL delta after max-cap.
    new = ("// P3: explicit restore +3 END loud capped dead-guarded (unconditional; R1 actual-delta print)\n"
           "{lw_dead == 0:\n"
           "    ~ temp r3b%d = lw_end\n"
           "    ~ lw_end = lw_end + 3\n"
           "    { lw_end > lw_end_max:\n"
           "        ~ lw_end = lw_end_max\n"
           "    }\n"
           '    {""}**Restored {lw_end - r3b%d} END. (END: {lw_end})**\n'
           "}\n"
           + divert) % (sid, sid)
    return ("str", divert, new)


PATCHES = {sid: _meal_gh_p3(sid, note) for sid, note in MEAL_GH_NOTES.items()}

for sid, marker_line in MEAL_EATNOTE_MARKERS.items():
    extra = "~ b13_has_baylon_fungi = 0\n" if sid == 147 else ""
    PATCHES[sid] = [("str", marker_line,
                     marker_line
                     + "// P3: eat-note meal census (%s)\n" % MEAL_EATNOTE_NOTES[sid]
                     + extra)]

for sid, divert in RESTORE3.items():
    PATCHES[sid] = [_restore3_p3(sid, divert)]

PATCHES[259] = [("str",
                 "// P2: explicit restore 8 END coded basic (condition flavour unresolved, 0-safe cap; P3 heal sweep revisits; single ->50 kept)\n"
                 "~ lw_end = lw_end + 8\n"
                 "{ lw_end > lw_end_max:\n"
                 "    ~ lw_end = lw_end_max\n"
                 "}\n"
                 "{lw_dead:\n"
                 "    -> game_over\n"
                 "}\n"
                 "{lw_dead == 0:\n"
                 '    {""}**Restored 8 ENDURANCE. (END: {lw_end})**\n'
                 "}\n",
                 "// P2: explicit restore 8 END coded basic (condition flavour unresolved, 0-safe cap; P3 heal sweep revisits; single ->50 kept)\n"
                 "// P3: restore 8 END resolved unconditional loud capped dead-guarded (token scan: 0 governing conditional clauses; single ->50 kept; R1 actual-delta print)\n"
                 "{lw_dead == 0:\n"
                 "    ~ temp r259b = lw_end\n"
                 "    ~ lw_end = lw_end + 8\n"
                 "    { lw_end > lw_end_max:\n"
                 "        ~ lw_end = lw_end_max\n"
                 "    }\n"
                 '    {""}**Restored {lw_end - r259b} END. (END: {lw_end})**\n'
                 "}\n"
                 "{lw_dead:\n"
                 "    -> game_over\n"
                 "}\n")]

PATCHES[277] = [("str",
                 "// P2: cloud immunity flag set (Backpack consumable taken per narration, no named item consumed 0-safe; single ->79 kept)\n"
                 "~ b13_cloud_immune = 1\n",
                 "// P2: cloud immunity flag set (Backpack consumable taken per narration, no named item consumed 0-safe; single ->79 kept)\n"
                 "// P3: consumable noun name-proven in sect16 gate; had-guarded consume + immunity flag (single ->79 kept)\n"
                 "~ temp had277 = b13_has_baylon_fungi\n"
                 "{ had277 == 1:\n"
                 "    ~ b13_has_baylon_fungi = 0\n"
                 '    {""}**Used Baylon\'s Bough Fungi.**\n'
                 "}\n"
                 "~ b13_cloud_immune = 1\n")]


def generic_pass(errors):
    gen_curing, gen_heal = [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        for sid, _s, _e in spans:
            k = knots[sid]
            if "~ end_section_healing(0)" in k and "b13_curing_tick" not in k:
                n = k.count("~ end_section_healing(0)")
                if n != 1:
                    errors.append(f"sect{sid} curing-tick found {n}x (want 1x)")
                    continue
                if any((v) in k for v in HEAL_VERBS_B13):
                    errors.append(f"sect{sid} curing-tick skipped: combat knot with healing(0)")
                    continue
                knots[sid] = k.replace(
                    "~ end_section_healing(0)",
                    "~ end_section_healing(0)\n// P3: Curing +1/section non-combat\n~ b13_curing_tick(0)", 1)
                gen_curing.append(sid)
        gen_heal.extend(sweep_healing_posts(
            knots, spans, gated=HEALING_GATED_P3, verbs=HEAL_VERBS_B13,
            exclude=(), skip_markers=("offer_b13_laumspur",),
            errors=errors, err_label="healing-post"))
        # R2: pre-combat dose offers (Alether/Laumwort/Oede) before every combat call.
        for sid, _s, _e in spans:
            k = knots[sid]
            if "offer_b13_doses_pre" in k or not any(v in k for v in HEAL_VERBS_B13):
                continue
            k2, nsub = re.subn(r"(?m)^-> (combat\(|combat_temp\(|combat_win_branch\(|combat_threshold\()",
                               r"-> offer_b13_doses_pre ->\n-> \1", k)
            if nsub:
                if sid == 301:
                    # R3: sect301 Kai-surge +10 loud print is gated and evaluated
                    # AFTER the dose tunnel (drinks can move END across the >6
                    # surge gate); p1 sets only the bonus VAR.
                    k2 = k2.replace(
                        "-> offer_b13_doses_pre ->\n-> combat(",
                        "-> offer_b13_doses_pre ->\n"
                        "{ b13_has_gm(KaiSurge) == 1 and lw_end > 6:\n"
                        "    {\"\"}**Kai-surge +10 CS this combat.**\n"
                        "}\n"
                        "-> combat(", 1)
                knots[sid] = k2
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
                              draft_hint="run draft.py --book 13 first (then enrich_p1, enrich_p2)")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b13_curing_tick", "function drink_b13_laumspur",
                 "=== offer_b13_laumspur ===", "=== offer_b13_doses_pre ===", "VAR b13_has_baylon_fungi",
                 "function b13_require_meal"):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 rules first")
    if "function b13_require_meal_plain" in rules:
        errors.append("rules.ink has plain meal fn (want none: plain count 0)")
    generic_pass(errors)
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    n_tick = sum(1 for k in tables.values() if "b13_curing_tick(0)" in k)
    n_post = sum(1 for k in tables.values() if "offer healing post-combat" in k)
    n_laum = sum(1 for k in tables.values() if "offer_b13_laumspur" in k)
    n_pre = sum(k.count("-> offer_b13_doses_pre ->") for k in tables.values())
    if n_pre != 51:
        errors.append(f"pre-combat dose offers post-state {n_pre} calls (want 51)")
    census = set(MEAL_GH_NOTES) | set(MEAL_EATNOTE_NOTES) | set(MEAL_FP)
    if len(census) != 26 or (set(MEAL_GH_NOTES) & set(MEAL_EATNOTE_NOTES)
                             or set(MEAL_GH_NOTES) & set(MEAL_FP)
                             or set(MEAL_EATNOTE_NOTES) & set(MEAL_FP)):
        errors.append(f"meal census overlap/count bug: {len(census)} (want 26 disjoint)")
    # B13: 350 - 51 combat = 299 non-combat (healing0); 51 combat healing-post Laumspur
    if n_tick != 299:
        errors.append(f"Curing ticks post-state {n_tick} knots (want 299)")
    if n_post != 51:
        errors.append(f"healing-post post-state {n_post} knots (want 51)")
    if n_laum != 51:
        errors.append(f"Laumspur post-state {n_laum} knots (want 51)")
    for sid, k in tables.items():
        if "b13_curing_tick(0)" in k and "offer healing post-combat" in k:
            errors.append(f"sect{sid} has both Curing tick and heal-post (want xor)")
        if "b13_require_meal_plain" in k:
            errors.append(f"sect{sid} uses plain meal fn (want none, plain count 0)")
    for sid in MEAL_GH_NOTES:
        k = tables.get(sid, "")
        for need in ("b13_require_meal()", "ate%d == 2" % sid,
                     "Hunted a meal (Grand Huntmastery). (END: {lw_end})",
                     "Ate 1 Meal. Meals: {meals}.",
                     "Starved. Lost {b13_last_starve} END. (END: {lw_end})",
                     "// P3: meal Grand Huntmastery"):
            if need not in k:
                errors.append(f"sect{sid} P3 meal pattern missing ({need})")
    for sid in MEAL_EATNOTE_NOTES:
        if "// P3: eat-note meal census" not in tables.get(sid, ""):
            errors.append(f"sect{sid} P3 eat-note missing")
    for sid in MEAL_FP:
        if sid not in tables:
            errors.append(f"sect{sid} FP meal knot missing (census)")
    for sid in RESTORE3:
        k = tables.get(sid, "")
        for need in ("~ lw_end = lw_end + 3", "Restored {lw_end - r3b%d} END." % sid,
                     "// P3: explicit restore +3"):
            if need not in k:
                errors.append(f"sect{sid} P3 restore3 pattern missing ({need})")
    k259 = tables.get(259, "")
    for need in ("~ lw_end = lw_end + 8", "Restored {lw_end - r259b} END.",
                 "// P3: restore 8 END resolved unconditional"):
        if need not in k259:
            errors.append(f"sect259 P3 restore8 pattern missing ({need})")
    k277 = tables.get(277, "")
    for need in ("b13_has_baylon_fungi = 0", "~ b13_cloud_immune = 1",
                 "// P3: consumable noun name-proven"):
        if need not in k277:
            errors.append(f"sect277 P3 pattern missing ({need})")
    if "~ b13_has_baylon_fungi = 0" not in tables.get(147, ""):
        errors.append("sect147 P3 baylon erase missing")
    if "b13_curing_tick(0)" not in tables.get(1, ""):
        errors.append("sect1 Curing tick missing (sweep failed)")
    # Win-only gate spot-check (first combat knot 3)
    k3 = tables.get(3, "")
    h_idx = k3.find("offer healing post-combat")
    if h_idx < 0:
        errors.append("sect3 heal-post missing")
    elif '{combat_result == "win" and lw_dead == 0:' not in k3[h_idx:h_idx + 300]:
        errors.append("sect3 heal gate not win-only")
    if "offer_b13_laumspur" not in k3:
        errors.append("sect3 heal-post Laumspur missing")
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
