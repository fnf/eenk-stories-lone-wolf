#!/usr/bin/env python3
"""P3 meal/heal/restore upgrades for Book 16 draft (idempotent, stdlib only).

Meal census 24 word-boundary sects (maintext == full-text for the meal
signal), partitioned disjoint by raw-sentence token co-occurrence:
8 Grand Huntmastery forced meals (91/112/159/207/222/248/297/347; raw
meal sentence names Grand Huntmastery with eat/Meal/unless/lose/ENDURANCE
in the same sentence, coded P2 via b16_require_meal, hunted print upgraded
loud here; sect112 is the P2 double-call 2-Meal structure) + 3 forced
Meal gains (33 x1 / 117 x2 surplus / 155 x2 surplus, coded P2; restores
at 117/155/293 upgraded below) + 4 list/optional Meal takes
(188/247/289 x3 partial choices, coded P2, no eat instruction; 293
up-to-2 optional gather Take/Leave choice at R1, source permissive) + 1
give-food deduction (122, coded P2, possession-conditional) + 1
restore-only sect (335 full restore coded P2; its meal token is lowercase
flavour with no Meal/eat instruction, full restore upgraded below) + 7
FP no-txn (8/11/84/175/208/338/339: lowercase meal/eat flavour only, 0
capital Meal/Meals tokens, 0 ENDURANCE/GH/unless/numbers in the meal
sentence; logged in decisions.log, no code). Plain forced-eat sects 0
and Grand Nexus+meal same-sentence sects 0 (350 sects + frontmatter),
so no plain/GHGN meal fn is cloned. Companion meal deductions 0
(companion token 0 in all meal sentences; sect122 is a give-food
deduction, already coded). Voluntary eat offers 0.
Explicit restores: P2 basics sects46/335 (full) + 58 (+5) + 89/117/155/
207/293 (+3) upgraded to loud actual-delta capped dead-guarded prints.
Sect207 is both a GH meal sect and a +3 restore (order kept). Somm
pre-combat +5 restores sects36/103/118/142/229 already print actual
delta at P1 (validated held here, no change).
Healer censuses (frontmatter + 350 sects, maintext-scoped):
- Curing: retained discipline verified (gamerulz retained list +
  discplnz Kai/Magnakai Curing entries, 0 numeric tick amounts in B16
  frontmatter) -> generic +1 tick after every end_section_healing(0)
  non-combat knot (314 knots; healing(0) 314 / healing(1) 35 disjoint,
  overlap 0, so no healing_overlap_skip at qa_config). Amount 1 cloned
  from the Book01 Healing-entry precedent recorded at B14/B15 p3-curing.
  Explicit Curing-word sects 39/335 carry no numeric END/cost token in
  the Curing sentence (0 Curing-cost losses censused, no re-verify
  patches cloned from B15).
- Laumspur: 0 sects in all 350 sect files (full-text too); frontmatter
  equipmnt lists the item as a kit-list entry (2 statements of the
  +4-after-combat dose effect) -> P3 0-census ruling held for knots
  (no knot offer sweep cloned here); dose grant/use coded at the WIZ
  phase in rules.ink (drink_b16_laumspur +4, offer tunnelled from the
  combat clones' win exits, kit/Vet grants in the wizards). The former
  rules-text ban on the 2 laumspur names is lifted at WIZ; the knot ban
  below stays (no sect-knot offers).
- Alether: 0 hits in frontmatter and all 350 sects -> 0-census ruling,
  no machinery cloned.
- Wine: sects62/247/289/332, frontmatter 0; wine sentences carry 0
  ENDURANCE/restore/heal/number effect tokens -> no heal/drink
  machinery (P2 backpack toggle at takes 247/289 held as-is).
- Other healers: potion-word sect124 and drink-word sect260 carry 0
  effect tokens; elixir/herb/floroa/oede/sabito 0 sects; heal-word
  sects105/122/217/253 carry 0 END/number tokens in the heal sentence
  (flavour; restores at 155/293 are the coded +3 sects above).
  Deliverance is a discipline (coded P1), not a consumable item.
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + P2 markers + divert targets).

Requires book16/rules.ink P3 extension (b16_curing_tick) before
inklecate (WIZ additions drink_b16_laumspur/b16_offer_laumspur also
required in rules text since the WIZ phase). Bare **bold**;
fix_bold_cond guards later.

Idempotent: knots with `// P3:` skip explicit; generic tick skips knots
already carrying b16_curing_tick. Fails loudly (exit 1) if pattern
missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK16 = HERE.parent
FULL = BOOK16 / "build" / "full"
CHUNKS = book_paths(BOOK16).chunks
RULES = BOOK16 / "rules.ink"

MARKER = "// P3:"

OFFER_VERBS_B16 = ("combat(", "combat_temp(", "combat_win_branch(")
HEAL_VERBS_B16 = tuple("-> " + v for v in OFFER_VERBS_B16)

# Meal census (24): forced GH 8.
MEAL_GH_NOTES = {
    91: "single ->285 kept",
    112: "double-call a+b ->61 kept (2-Meal structure, P2 ruling retained)",
    159: "single ->337 kept (after coded -3 rest loss, P2 order kept)",
    207: "single ->285 kept (+3 invigorated restore upgraded below)",
    222: "single ->61 kept",
    248: "single ->61 kept",
    297: "before gate legs 194/23 kept",
    347: "single ->296 kept",
}

# Meal census: forced gains 3 at R1 (293 moved to optional list takes) (coded P2; restores at 117/155/293 also
# in RESTORE_UPGRADE below, counted once here in the disjoint partition).
MEAL_FORCED = {
    33: "forced take 1 Meal coded P2 (actual print; with +6 Gold same patch)",
    117: "surplus take 2 Meals coded P2 (actual print; +3 restore upgraded below)",
    155: "surplus take 2 Meals coded P2 (actual print; +3 restore upgraded below)",
}

# Meal census: list takes 4 at R1 (188/247/289 coded P2; 293 optional up-to-2 at R1).
MEAL_LIST_TAKES = {
    188: "list take x3 partial coded P2; no eat instruction",
    247: "list take x3 partial coded P2; no eat instruction",
    289: "list take x3 partial coded P2; no eat instruction",
    293: "optional gather up-to-2 Take/Leave choice coded P2 at R1 (source If-you-wish/may-take; +3 restore upgraded below)",
}

# Meal census: give-food deduction 1 (coded P2).
MEAL_DEDUCT = {122: "deduct 1 Meal given as food coded P2 (possession-conditional)"}

# Meal census: restore-only 1 (meal token lowercase flavour; full
# restore coded P2, upgraded below; counted here, not in FP).
MEAL_RESTORE_ONLY = {
    335: "full restore coded P2 (upgraded below); meal token flavour only, no eat instruction",
}

# Meal census: FP no-txn 7 (logged, no code).
MEAL_FP = {
    8: "FP lowercase eat flavour, no Meal token/eat instruction",
    11: "FP lowercase meal/food flavour, no Meal token/eat instruction",
    84: "FP lowercase meal flavour, no Meal token/eat instruction",
    175: "FP lowercase meal flavour x2 sentences, no Meal token/eat instruction",
    208: "FP lowercase meal/food flavour, no Meal token/eat instruction",
    338: "FP lowercase meal flavour, no Meal token/eat instruction",
    339: "FP lowercase eat flavour, no Meal token/eat instruction",
}

# Explicit fixed restores coded basic at P2, upgraded here:
# sid -> (amount, P2 marker, note).
RESTORE_UPGRADE = {
    58: (5, "// P2: +5 END restore coded basic (single ->85 kept)\n",
         "single ->85 kept"),
    89: (3, "// P2: +3 END restore coded basic (single ->279 kept)\n",
         "single ->279 kept"),
    117: (3, "// P2: +3 END restore coded basic + surplus 2 Meals taken (forced gain, actual print; P3 actual-delta upgrade)\n",
          "before surplus 2 Meals take kept; single ->8 kept"),
    155: (3, "// P2: +3 END restore coded basic + surplus 2 Meals taken coded (forced gain, actual print; P3 actual-delta upgrade; single ->338 kept)\n",
          "before surplus 2 Meals take kept; single ->338 kept"),
    293: (3, "// P2: +3 END restore coded basic + optional up-to-2 Meals gather coded as Take/Leave choice (R1: source permissive If-you-wish/may-take, was forced; P3 actual-delta upgrade; single ->18 kept)\n",
          "before optional up-to-2 Meals Take/Leave kept; single ->18 kept"),
}

# Sect207 +3 restore: also a GH meal sect (see MEAL_GH_NOTES); its P2
# marker heads the meal code, so the restore op anchors on the plain
# P2 restore block alone (unique within the knot).
RESTORE_207_NOTE = "invigorated restore after meal structure, order kept; single ->285 kept"

# Explicit full restores coded basic at P2, upgraded here.
# sid -> (P2 marker, note).
RESTORE_FULL = {
    46: ("// P2: restore END to original level coded basic full restore (P3 actual-delta upgrade; single ->29 kept)\n",
         "single ->29 kept"),
    335: ("// P2: restore END to original level coded basic full restore (P3 actual-delta upgrade; single ->64 kept)\n",
          "single ->64 kept"),
}

# Somm pre-combat restores already actual-delta at P1 (held, no change).
SOMM_ALREADY_ACTUAL = (36, 103, 118, 142, 229)


def _meal_gh_p3(sid, note):
    hunted_old = '    {""}**Hunted a meal (Grand Huntmastery).**\n'
    hunted_new = '    {""}**Hunted a meal (Grand Huntmastery). (END: {lw_end})**\n'
    if sid == 112:
        ops = []
        old_temp = "~ temp ate112a = b16_require_meal()\n"
        ops.append(("str", old_temp,
                    "// P3: meal Grand Huntmastery hunt-first loud END (raw template; plain 0, GHGN 0; %s)\n" % note
                    + old_temp))
        for tag in ("a", "b"):
            ops.append(("str",
                        "{ ate112%s == 2:\n" % tag + hunted_old + "}\n",
                        "{ ate112%s == 2:\n" % tag + hunted_new + "}\n"))
        return ops
    old_temp = "~ temp ate%d = b16_require_meal()\n" % sid
    new_temp = ("// P3: meal Grand Huntmastery hunt-first loud END (raw template; plain 0, GHGN 0; %s)\n" % note
                + old_temp)
    return [("str", old_temp, new_temp), ("str", hunted_old, hunted_new)]


def _restore_p3_block(sid, n):
    return ("{lw_dead == 0:\n"
            "    ~ temp r16%d = lw_end\n"
            "    ~ lw_end = lw_end + %d\n"
            "    { lw_end > lw_end_max:\n"
            "        ~ lw_end = lw_end_max\n"
            "    }\n"
            '    {""}**Restored {lw_end - r16%d} END. (END: {lw_end})**\n'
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


def _restore207_p3():
    new = ("// P3: explicit restore +3 END loud capped dead-guarded (unconditional; actual-delta print; %s)\n"
           % RESTORE_207_NOTE
           + _restore_p3_block(207, 3))
    return ("str", _restore_old_block(3), new)


def _full_old_block():
    return ("~ lw_end = lw_end_max\n"
            "{lw_dead:\n"
            "    -> game_over\n"
            "}\n"
            "{lw_dead == 0:\n"
            '    {""}**Restored ENDURANCE to original level. (END: {lw_end})**\n'
            "}\n")


def _full_p3_block(sid):
    return ("{lw_dead == 0:\n"
            "    ~ temp r16%d = lw_end\n"
            "    ~ lw_end = lw_end_max\n"
            '    {""}**Restored {lw_end_max - r16%d} ENDURANCE to original level. (END: {lw_end})**\n'
            "}\n"
            "{lw_dead:\n"
            "    -> game_over\n"
            "}\n") % (sid, sid)


def _full_upgrade_p3(sid, p2marker, note):
    new = (p2marker
           + "// P3: explicit full restore loud capped dead-guarded (actual-delta print; %s)\n" % note
           + _full_p3_block(sid))
    return ("str", p2marker + _full_old_block(), new)


PATCHES = {}

for sid, note in MEAL_GH_NOTES.items():
    PATCHES[sid] = _meal_gh_p3(sid, note)

for sid, (n, p2marker, note) in RESTORE_UPGRADE.items():
    PATCHES[sid] = PATCHES.get(sid, []) + [_restore_upgrade_p3(sid, n, p2marker, note)]

PATCHES[207] = PATCHES[207] + [_restore207_p3()]

for sid, (p2marker, note) in RESTORE_FULL.items():
    PATCHES[sid] = [_full_upgrade_p3(sid, p2marker, note)]


def generic_pass(errors):
    gen_curing = []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        for sid, _s, _e in spans:
            k = knots[sid]
            if "~ end_section_healing(0)" in k and "b16_curing_tick" not in k:
                n = k.count("~ end_section_healing(0)")
                if n != 1:
                    errors.append(f"sect{sid} curing-tick found {n}x (want 1x)")
                    continue
                if any((v) in k for v in HEAL_VERBS_B16):
                    errors.append(f"sect{sid} curing-tick skipped: combat knot with healing(0)")
                    continue
                knots[sid] = k.replace(
                    "~ end_section_healing(0)",
                    "~ end_section_healing(0)\n// P3: Curing +1/section non-combat\n~ b16_curing_tick(0)", 1)
                gen_curing.append(sid)
        out = [head]
        for sid, _s, _e in spans:
            out.append(knots[sid])
        new_text = "".join(out)
        if new_text != text:
            write_text(p, new_text)
    print(f"p3: generic Curing knots count={len(gen_curing)}")
    return gen_curing


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P3 marker (bug)",
                              draft_hint="run draft.py --book 16 first (then enrich_p1, enrich_p2)")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b16_curing_tick", "function b16_require_meal",
                 "function drink_b16_laumspur", "=== b16_offer_laumspur ==="):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 rules first")
    if "function b16_require_meal_plain" in rules or "b16_require_meal_ghgn" in rules:
        errors.append("rules.ink has plain/GHGN meal fn (want none: plain 0, GHGN 0 source sects)")
    for banned in ("offer_b16_alether",
                   "b16_bonus_alether", "b16_has_alether", "offer_b16_wine",
                   "drink_b16_wine"):
        if banned in rules:
            errors.append(f"rules.ink has {banned} (want none: 0-census healers, see docstring)")
    generic_pass(errors)
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    n_tick = sum(1 for k in tables.values() if "b16_curing_tick(0)" in k)
    heal0 = sorted(s for s, k in tables.items() if "end_section_healing(0)" in k)
    heal1 = sorted(s for s, k in tables.items() if "end_section_healing(1)" in k)
    census_parts = [set(MEAL_GH_NOTES), set(MEAL_FORCED), set(MEAL_LIST_TAKES),
                    set(MEAL_DEDUCT), set(MEAL_RESTORE_ONLY), set(MEAL_FP)]
    census = set().union(*census_parts)
    if len(census) != 24 or sum(len(x) for x in census_parts) != 24:
        errors.append(f"meal census overlap/count bug: {len(census)} (want 24 disjoint)")
    # B16: healing(0) 314 knots ticked, healing(1) 35 knots (36 combat
    # knots; sect14 win_branch evade-form carries neither anchor), the
    # sets disjoint so healing_overlap_skip stays [].
    if n_tick != 314:
        errors.append(f"Curing ticks post-state {n_tick} knots (want 314)")
    if len(heal0) != 314:
        errors.append(f"healing(0) post-state {len(heal0)} knots (want 314)")
    if len(heal1) != 35:
        errors.append(f"healing(1) post-state {len(heal1)} knots (want 35)")
    if sorted(set(heal0) & set(heal1)):
        errors.append(f"healing overlap {sorted(set(heal0) & set(heal1))} (want [])")
    for sid, k in tables.items():
        if "b16_curing_tick(0)" in k and "end_section_healing(1)" in k:
            errors.append(f"sect{sid} has both Curing tick and healing(1) (want xor)")
        if "b16_require_meal_ghgn" in k or "b16_require_meal_plain" in k:
            errors.append(f"sect{sid} uses plain/GHGN meal fn (want none)")
        if "b16_offer_laumspur" in k:
            errors.append(f"sect{sid} has Laumspur knot offer (want none: WIZ wiring is combat-clone win-exit, no sweep)")
        if "offer_b16_alether" in k:
            errors.append(f"sect{sid} has 0-census healer offer (want none)")
    for sid in MEAL_GH_NOTES:
        k = tables.get(sid, "")
        loud = "**Hunted a meal (Grand Huntmastery). (END: {lw_end})**"
        if sid == 112:
            needs = ("b16_require_meal()", "ate112a == 2", "ate112b == 2",
                     "Ate 1 Meal. Meals: {meals}.",
                     "Starved. Lost {b16_last_starve} END. (END: {lw_end})",
                     "// P3: meal Grand Huntmastery hunt-first")
            for need in needs:
                if need not in k:
                    errors.append(f"sect{sid} P3 meal pattern missing ({need})")
            if k.count(loud) != 2:
                errors.append(f"sect{sid} loud hunted prints {k.count(loud)}x (want 2x)")
            continue
        for need in ("b16_require_meal()", "ate%d == 2" % sid, loud,
                     "Ate 1 Meal. Meals: {meals}.",
                     "Starved. Lost {b16_last_starve} END. (END: {lw_end})",
                     "// P3: meal Grand Huntmastery hunt-first"):
            if need not in k:
                errors.append(f"sect{sid} P3 meal pattern missing ({need})")
    for sid, n in ((33, 1), (117, 2), (155, 2)):
        if "add_meals_partial(%d)" % n not in tables.get(sid, ""):
            errors.append(f"sect{sid} forced Meal gain pattern missing (census)")
    for sid in MEAL_LIST_TAKES:
        want = 2 if sid == 293 else 3
        if "add_meals_partial(%d)" % want not in tables.get(sid, ""):
            errors.append(f"sect{sid} list Meal take pattern missing (census)")
    if "[Take up to 2 Meals.]" not in tables.get(293, "") or "[Leave the Meals.]" not in tables.get(293, ""):
        errors.append("sect293 optional Meal gather choice missing (R1 Take/Leave)")
    if "meals = meals - 1" not in tables.get(122, ""):
        errors.append("sect122 give-food deduction pattern missing (census)")
    for sid in MEAL_FP:
        if sid not in tables:
            errors.append(f"sect{sid} FP meal knot missing (census)")
    for sid, (n, _marker, _note) in RESTORE_UPGRADE.items():
        k = tables.get(sid, "")
        for need in ("~ lw_end = lw_end + %d" % n, "Restored {lw_end - r16%d} END." % sid,
                     "// P3: explicit restore +%d END loud capped dead-guarded" % n):
            if need not in k:
                errors.append(f"sect{sid} P3 restore pattern missing ({need})")
        if "Restored %d ENDURANCE." % n in k:
            errors.append(f"sect{sid} P2 basic restore print remains (want actual-delta only)")
    k207 = tables.get(207, "")
    for need in ("~ lw_end = lw_end + 3", "Restored {lw_end - r16207} END.",
                 "// P3: explicit restore +3 END loud capped dead-guarded"):
        if need not in k207:
            errors.append(f"sect207 P3 restore pattern missing ({need})")
    if "Restored 3 ENDURANCE." in k207:
        errors.append("sect207 P2 basic restore print remains (want actual-delta only)")
    for sid, (_marker, _note) in RESTORE_FULL.items():
        k = tables.get(sid, "")
        for need in ("~ lw_end = lw_end_max", "Restored {lw_end_max - r16%d} ENDURANCE to original level." % sid,
                     "// P3: explicit full restore loud capped dead-guarded"):
            if need not in k:
                errors.append(f"sect{sid} P3 full restore pattern missing ({need})")
        if "**Restored ENDURANCE to original level." in k:
            errors.append(f"sect{sid} P2 basic full print remains (want actual-delta only)")
    for sid in SOMM_ALREADY_ACTUAL:
        need = "Sommerswerd restores {lw_end - somm_before%d} END" % sid
        if need not in tables.get(sid, ""):
            errors.append(f"sect{sid} P1 Somm actual-delta restore missing (want held)")
    if "b16_curing_tick(0)" not in tables.get(1, ""):
        errors.append("sect1 Curing tick missing (sweep failed)")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p3: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p3: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if sum(counts.values()) != 0:
        errors.append(f"P3 TODO remaining {sum(counts.values())} (want 0)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
