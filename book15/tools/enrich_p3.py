#!/usr/bin/env python3
"""P3 meal/heal/restore upgrades for Book 15 draft (idempotent, stdlib only).

Meal census 23 word-boundary sects: 10 Grand Huntmastery forced meals
(38/72/144/148/185/189/216/277/303/349; raw meal sentence names Grand
Huntmastery with eat/Meal/unless in the same sentence, coded P2 via
b15_require_meal, hunted print upgraded loud here) + 1 companion deduction
(68, gated sect187, coded P2) + 1 possession gate (187, coded P2) + 2
immediate eat restores (173 eat sentence, 188 meal sentence; restore
upgrades below) + 4 Meal takes (12 x1 / 46 x2 / 96 x2 / 311 x1, coded P2,
no eat instruction in those sects) + 1 wipe erase (156, coded P2) + 4 FP
no-txn (88/107/129/282 flavour mentions, no eat/starve instruction; logged
in decisions.log, no code). Plain forced-eat sects 0 and Grand Nexus+meal
same-sentence sects 0 (350 sects + discplnz/imprvdsc/gamerulz/equipmnt
frontmatter), so no plain/GHGN meal fn is cloned (deviation from B14 P3,
which had the dual sect86). Voluntary eat offers 0.
Explicit restores: P2 basics sects33/173/188/236 +3 upgraded to loud
actual-delta capped dead-guarded. Sect33 restore sentences (2 in the same
Floroa eat event) counted once per the P2 ruling retained here; the Floroa
dose take at sect33 stays (Floroa word only in sect33 of 350, so no later
dose-use sect and no Floroa tunnel coded). END-threshold RNT mods sects
63/86/207 (coded P1) and Kai-alchemy +5 CS elections sects121/297 (WIZ/P10)
are not END restores and stay untouched.
Generic sweeps (B14 P3 pattern): retained Curing tick +1 after every
end_section_healing(0) non-combat knot (316 knots = 350 - 34 combat),
win-only Laumspur +4 offer after every end_section_healing(1) combat knot
(34 knots; equipmnt dose definition: +4 END after combat), pre-combat
Alether offer before every combat call except sect244 (R1: source bars
potions prior to that combat; 33 knots; sect46 list: +2 CS for
one combat, single dose, local pending->active transfer in rules.ink;
toolkit +4 rejected). No raw sect contains a drink-word (0 sects), so no
mandatory dose-drink sect is coded. Explicit Curing/healing-use END losses
sects3/132/145/176/186/211/243/313 re-verified comment-only (dead-guarded
diverts already coded P1/P2).
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + P2 markers + divert targets).

Requires book15/rules.ink P3 extensions (b15_curing_tick,
drink_b15_laumspur, offer_b15_laumspur, offer_b15_alether,
b15_bonus_alether) before inklecate. Bare **bold**; fix_bold_cond guards
later.

Idempotent: knots with `// P3:` skip explicit; generics skip knots with
tick/offer markers. Fails loudly (exit 1) if pattern missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts
from lw_ops import sweep_healing_posts, sweep_offer_before_combat

HERE = Path(__file__).resolve().parent
BOOK15 = HERE.parent
FULL = BOOK15 / "build" / "full"
CHUNKS = book_paths(BOOK15).chunks
RULES = BOOK15 / "rules.ink"

MARKER = "// P3:"

OFFER_VERBS_B15 = ("combat(", "combat_temp(", "combat_win_branch(")
HEAL_VERBS_B15 = tuple("-> " + v for v in OFFER_VERBS_B15)

HEALING_GATED_P3 = (
    "~ end_section_healing(1)\n"
    "// P3: offer healing post-combat (win-only)\n"
    '{combat_result == "win" and lw_dead == 0:\n'
    "-> offer_b15_laumspur ->\n"
    "}"
)

ALETHER_OFFER_LINE = "-> offer_b15_alether ->"
ALETHER_MARKER = "// P3: offer Alether pre-combat (pending +2 CS one combat)"

# Meal census (23): forced GH 10.
MEAL_GH_NOTES = {
    38: "single ->322 kept",
    72: "single ->322 kept; unreachable by design, coding inert",
    144: "single ->322 kept",
    148: "single ->322 kept",
    185: "single ->322 kept",
    189: "single ->90 kept",
    216: "single ->103 kept",
    277: "single ->90 kept",
    303: "single ->322 kept",
    349: "single ->322 kept",
}

# Meal census: companion deduction + possession gate (coded P2, no eat
# upgrade here; counted in the 23 census validation below).
MEAL_COMPANION = {68: "deduct 1 Meal shared coded P2 (gate sect187 meals>0)"}
MEAL_GATE = {187: "meals>0 gate ->68 coded P2 (282 open fallback kept)"}

# Meal census: immediate eat restores 2 (also in RESTORE_UPGRADE below).
MEAL_IMMEDIATE = {
    173: "eat sentence +3 END coded P2 basic; upgraded below",
    188: "meal sentence +3 END coded P2 basic; upgraded below",
}

# Meal census: takes 4 (coded P2; no eat instruction in those sects).
MEAL_TAKES = {
    12: "take Meal x1 coded P2; no eat/starve instruction",
    46: "take Meal x2 coded P2; no eat/starve instruction (Alether P3 note below)",
    96: "take Meal x2 coded P2; no eat/starve instruction",
    311: "take Meal x1 coded P2; no eat/starve instruction",
}

# Meal census: wipe erase 1 (coded P2).
MEAL_WIPE = {156: "erase all Meals coded P2 at sect156 wipe"}

# Meal census: FP no-txn 4 (logged, no code).
MEAL_FP = {
    88: "FP meal-token flavour, no eat instruction",
    107: "FP meal-token flavour, no eat instruction",
    129: "FP meal-token flavour, no eat instruction",
    282: "FP meal-token flavour at no-Meal fallback, no eat instruction",
}

# Explicit restores coded basic at P2, upgraded here:
# sid -> (amount, P2 marker, note).
RESTORE_UPGRADE = {
    33: (3, "// P2: +3 END (Floroa eaten) coded basic + Floroa dose take BP (single ->333 kept; later dose use is P3)\n",
         "Floroa eat event counted once (P2 ruling retained; dose take kept, 0 later Floroa use sects); single ->333 kept"),
    173: (3, "// P2: +3 END (scraps eaten) coded basic (cap at max; P3 revisits)\n",
          "choices 227/131 kept"),
    188: (3, "// P2: +3 END (scraps eaten) coded basic before RNT (cap at max; P3 revisits)\n",
          "before RNT kept"),
    236: (3, "// P2: +3 END (food/ale given) coded basic, no Meal tick (single ->23 kept; P3 revisits)\n",
          "no Meal tick; single ->23 kept"),
}

# Explicit Curing/healing-use losses re-verified at P3 (comment only;
# code unchanged from P1/P2). sid -> (amount, P2 marker or None for draft).
LOSS_REVERIFY = {
    3: (3, "// P2: -3 END loss coded (healing-transfer cost; single ->157 kept)\n"),
    132: (4, "// P2: -4 kept as coded (single ->325 kept)\n"),
    145: (3, "// P2: explicit -3 END coded (powers cost; single ->106 kept)\n"),
    176: (5, None),
    186: (2, "// P2: -2 kept as coded (single ->325 kept)\n"),
    211: (3, "// P2: -3 END loss coded (rescue exertion; Rope retained, no erase stated; single ->157 kept)\n"),
    243: (5, "// P2: -5 END loss coded (rescue exertion; single ->157 kept)\n"),
    313: (5, "// P2: -5 END loss coded (rescue exertion; single ->157 kept)\n"),
}

# Alether dose-use note at the sect46 take sect (comment only here; the
# pending/active mechanism lives in rules.ink, offers are the generic
# pre-combat sweep below).
ALETHER46_MARKER = "// P2: backpack list takes Bow/2Arrows/Mealx2/Alether/Wine/Bowstring (single ->103 kept; Alether drink is P3)\n"


def _meal_gh_p3(sid, note):
    old_temp = "~ temp ate%d = b15_require_meal()\n" % sid
    new_temp = ("// P3: meal Grand Huntmastery hunt-first loud END (raw template; plain 0, GHGN 0; %s)\n" % note
                + old_temp)
    old_print = '    {""}**Hunted a meal (Grand Huntmastery).**\n'
    new_print = '    {""}**Hunted a meal (Grand Huntmastery). (END: {lw_end})**\n'
    return [("str", old_temp, new_temp), ("str", old_print, new_print)]


def _restore_p3_block(sid, n):
    return ("{lw_dead == 0:\n"
            "    ~ temp r15%d = lw_end\n"
            "    ~ lw_end = lw_end + %d\n"
            "    { lw_end > lw_end_max:\n"
            "        ~ lw_end = lw_end_max\n"
            "    }\n"
            '    {""}**Restored {lw_end - r15%d} END. (END: {lw_end})**\n'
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


PATCHES = {}

for sid, note in MEAL_GH_NOTES.items():
    PATCHES[sid] = _meal_gh_p3(sid, note)

for sid, (n, p2marker, note) in RESTORE_UPGRADE.items():
    PATCHES[sid] = [_restore_upgrade_p3(sid, n, p2marker, note)]

for sid, (n, marker_line) in LOSS_REVERIFY.items():
    comment = ("// P3: explicit -%d END loss re-verified (dead-guarded divert; "
               "survivors lost full %d)\n") % (n, n)
    if marker_line is not None:
        op = ("str", marker_line, marker_line + comment)
    else:
        amt = "~ lw_end = lw_end - %d\n" % n
        op = ("str", amt, comment + amt)
    PATCHES.setdefault(sid, [])
    PATCHES[sid] = [op] + PATCHES[sid]

PATCHES[46] = [("str", ALETHER46_MARKER,
                ALETHER46_MARKER
                + "// P3: Alether dose use in rules (pre-combat offer_b15_alether, +2 CS one combat pending->active; single ->103 kept)\n")]


def generic_pass(errors):
    gen_curing, gen_heal, gen_alether = [], [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        for sid, _s, _e in spans:
            k = knots[sid]
            if "~ end_section_healing(0)" in k and "b15_curing_tick" not in k:
                n = k.count("~ end_section_healing(0)")
                if n != 1:
                    errors.append(f"sect{sid} curing-tick found {n}x (want 1x)")
                    continue
                if any((v) in k for v in HEAL_VERBS_B15):
                    errors.append(f"sect{sid} curing-tick skipped: combat knot with healing(0)")
                    continue
                knots[sid] = k.replace(
                    "~ end_section_healing(0)",
                    "~ end_section_healing(0)\n// P3: Curing +1/section non-combat\n~ b15_curing_tick(0)", 1)
                gen_curing.append(sid)
        gen_heal.extend(sweep_healing_posts(
            knots, spans, gated=HEALING_GATED_P3, verbs=HEAL_VERBS_B15,
            exclude=(), skip_markers=("offer_b15_laumspur",),
            errors=errors, err_label="healing-post"))
        gen_alether.extend(sweep_offer_before_combat(
            knots, spans, offer_line=ALETHER_OFFER_LINE,
            marker_comment=ALETHER_MARKER, verbs=OFFER_VERBS_B15, exclude=(244,)))
        out = [head]
        for sid, _s, _e in spans:
            out.append(knots[sid])
        new_text = "".join(out)
        if new_text != text:
            write_text(p, new_text)
    print(f"p3: generic Curing knots count={len(gen_curing)}")
    print(f"p3: generic healing-post knots={sorted(gen_heal)} count={len(gen_heal)}")
    print(f"p3: generic Alether pre-combat knots={sorted(gen_alether)} count={len(gen_alether)}")
    return gen_curing, gen_heal, gen_alether


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P3 marker (bug)",
                              draft_hint="run draft.py --book 15 first (then enrich_p1, enrich_p2)")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b15_curing_tick", "function drink_b15_laumspur",
                 "=== offer_b15_laumspur ===", "=== offer_b15_alether ===",
                 "function b15_bonus_alether", "function b15_require_meal"):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 rules first")
    if "function b15_require_meal_plain" in rules or "b15_require_meal_ghgn" in rules:
        errors.append("rules.ink has plain/GHGN meal fn (want none: plain 0, GHGN 0 source sects)")
    if rules.count("~ b15_alether_active = b15_alether_pending") != 3:
        errors.append("rules.ink Alether entry transfers !=3 combat fns (want 3)")
    if "~ cs = cs + b15_bonus_alether()" not in rules:
        errors.append("rules.ink effective_cs missing b15_bonus_alether")
    generic_pass(errors)
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    n_tick = sum(1 for k in tables.values() if "b15_curing_tick(0)" in k)
    n_post = sum(1 for k in tables.values() if "offer healing post-combat" in k)
    n_laum = sum(1 for k in tables.values() if "offer_b15_laumspur" in k)
    n_ale = sum(1 for k in tables.values() if ALETHER_OFFER_LINE in k)
    census_parts = [set(MEAL_GH_NOTES), set(MEAL_COMPANION), set(MEAL_GATE),
                    set(MEAL_IMMEDIATE), set(MEAL_TAKES), set(MEAL_WIPE),
                    set(MEAL_FP)]
    census = set().union(*census_parts)
    if len(census) != 23 or sum(len(x) for x in census_parts) != 23:
        errors.append(f"meal census overlap/count bug: {len(census)} (want 23 disjoint)")
    # B15: 350 - 34 combat = 316 non-combat (healing0); 34 combat healing-post
    # Laumspur offers + 33 pre-combat Alether offers (R1: sect244 excluded,
    # no potions prior to combat; post-combat Laumspur at 244 kept).
    if n_tick != 316:
        errors.append(f"Curing ticks post-state {n_tick} knots (want 316)")
    if n_post != 34:
        errors.append(f"healing-post post-state {n_post} knots (want 34)")
    if n_laum != 34:
        errors.append(f"Laumspur post-state {n_laum} knots (want 34)")
    if n_ale != 33:
        errors.append(f"Alether pre-combat post-state {n_ale} knots (want 33, sect244 excluded R1)")
    if ALETHER_OFFER_LINE in tables.get(244, ""):
        errors.append("sect244 Alether pre-combat offer present (want excluded R1: no potions prior)")
    for sid, k in tables.items():
        if "b15_curing_tick(0)" in k and "offer healing post-combat" in k:
            errors.append(f"sect{sid} has both Curing tick and heal-post (want xor)")
        if "b15_require_meal_ghgn" in k or "b15_require_meal_plain" in k:
            errors.append(f"sect{sid} uses plain/GHGN meal fn (want none)")
    for sid in MEAL_GH_NOTES:
        k = tables.get(sid, "")
        for need in ("b15_require_meal()", "ate%d == 2" % sid,
                     "Hunted a meal (Grand Huntmastery). (END: {lw_end})",
                     "Ate 1 Meal. Meals: {meals}.",
                     "Starved. Lost {b15_last_starve} END. (END: {lw_end})",
                     "// P3: meal Grand Huntmastery hunt-first"):
            if need not in k:
                errors.append(f"sect{sid} P3 meal pattern missing ({need})")
    for sid in (68, 187, 156):
        if sid not in tables:
            errors.append(f"sect{sid} meal-census knot missing (census)")
    for sid in MEAL_TAKES:
        if sid not in tables:
            errors.append(f"sect{sid} meal-take knot missing (census)")
    for sid in MEAL_FP:
        if sid not in tables:
            errors.append(f"sect{sid} FP meal knot missing (census)")
    for sid, (n, _marker, _note) in RESTORE_UPGRADE.items():
        k = tables.get(sid, "")
        for need in ("~ lw_end = lw_end + %d" % n, "Restored {lw_end - r15%d} END." % sid,
                     "// P3: explicit restore +%d END loud capped dead-guarded" % n):
            if need not in k:
                errors.append(f"sect{sid} P3 restore pattern missing ({need})")
        if "Restored %d ENDURANCE." % n in k:
            errors.append(f"sect{sid} P2 basic restore print remains (want actual-delta only)")
    for sid, (n, _marker) in LOSS_REVERIFY.items():
        k = tables.get(sid, "")
        for need in ("~ lw_end = lw_end - %d" % n,
                     "// P3: explicit -%d END loss re-verified" % n):
            if need not in k:
                errors.append(f"sect{sid} P3 loss re-verify pattern missing ({need})")
    if "// P3: Alether dose use in rules" not in tables.get(46, ""):
        errors.append("sect46 P3 Alether note missing")
    if "b15_curing_tick(0)" not in tables.get(1, ""):
        errors.append("sect1 Curing tick missing (sweep failed)")
    # Win-only gate + Alether-before-combat spot-check (first combat knot 6)
    k6 = tables.get(6, "")
    h_idx = k6.find("offer healing post-combat")
    if h_idx < 0:
        errors.append("sect6 heal-post missing")
    elif '{combat_result == "win" and lw_dead == 0:' not in k6[h_idx:h_idx + 300]:
        errors.append("sect6 heal gate not win-only")
    if "offer_b15_laumspur" not in k6:
        errors.append("sect6 heal-post Laumspur missing")
    a_idx = k6.find(ALETHER_MARKER)
    c_idx = min([i for i in (k6.find("-> " + v) for v in OFFER_VERBS_B15) if i >= 0],
                default=-1)
    if a_idx < 0 or c_idx < 0 or a_idx > c_idx:
        errors.append("sect6 Alether pre-combat offer missing or misplaced")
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
