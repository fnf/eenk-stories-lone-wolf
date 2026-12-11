#!/usr/bin/env python3
"""P3 wizard validation + meal/Curing upgrades + sect1 Caeno gate for
Book 23 draft (idempotent, stdlib only).

Re-derived for B23 from B23 source (Dec 11; see decisions.log p3-*/wiz-*).
B22 P3 method mirrored (meal hunted prints loud, generic Curing pass,
wizard census asserts); every sect number/amount below is B23-censused,
never copied from B22. The B22-clone placeholder ops (8-meal list,
sects24/78 gates, fixed Superior veteran asserts) are NOT B23 coding
and are removed: B23 forced meals were coded at P2 (24 Grand
Huntmastery-exempt sects + sect245 forced variant, expect RNT 40/40),
and the B23 veteran is variable (ruling A). The wizard block itself is
rules.ink-side (re-derived at P3 from B23 frontmatter XHTML
gamerulz/discplnz/equipmnt/kainame/levels/imprvdsc -- see
decisions.log wiz-*); this pass patches the 24 meal sects + sect1
Caeno gate, wires the capped Curing tick, and fail-loud validates the
rules-side census (New Senior quotas + Lune conversion, variable
Veteran completions quotas/steppers/Sentinel VAR, improved flags-only,
full VAR reset audit).

Meals (B23 census p2-meals, held + re-verified at P3): exactly 24
forced GrandHuntmastery-exempt sects 32/33/35/45/67/82/115/121/129/
132/160/172/174/176/193/215/220/221/248/255/295/304/325/329 (source:
eat a Meal or lose 3 ENDURANCE unless Grand Huntmastery -- identical
wording class at all 24, re-verified sect-by-sect at P3), all coded P2
via b23_require_meal with the identical template (hunt -> eat 1 Meal
-> starve -3, actual starve delta); hunted print upgraded loud here
(B22 P3 form). Eaten/starved prints were already loud at P2. Sect245
(b23_require_meal_forced, no exemption in source) is kept untouched
at P3: no hunted branch exists to upgrade. Meal gains/buys coded at
P2 need no print upgrade.

Sect gate wired here (P2-deferred veteran-memory wiring, B22 sect78
Bisutan pattern):
- sect1: Caeno-visited leg ->165 gated to b23_visited_caeno (set only
  by the veteran builder when Book 22 completed; Caeno/Melchar are
  B22 voyage content, 0 B21 mentions); Never-visited leg ->299 kept
  open. Dests sects165/299 are narrative variants converging ->90
  with no txn (verified at P3).

Curing (P3): discplnz Curing entry restores 1 END per section with no
combat, capped at 10 END per adventure. rules.ink b23_curing_tick(0)
carries the b23_curing_used accumulator cap; this pass wires it on
every end_section_healing(0) knot (generic pass, B19-B22 mechanism).
Census on generated chunks: end_section_healing(0) 333 / (1) 17,
disjoint per knot, every knot has exactly one, no combat call inside
any healing(0) knot (asserted below).

Healers otherwise: Laumspur is a kit/carry item here (+4 END after
combat; drink_b23_laumspur/offer machinery already in rules.ink,
tunnelled x2 from the plain+temp combat clones) -- validated, not
added.

Wizard (rules.ink-side, re-derived at P3): New Senior CS RNT+25 /
END RNT+30 / pouch (RNT+20 Gold Crowns) x4 Lune via b23_gain_lune
(cap 200 Lune), Kai name generate-or-create stage (kainame Tables
A/B), exactly 5 of 16 GM disciplines (12 prior pool +
Astrology/Herbmastery/Elementalism/Bardsmanship; new-discipline gate
toggles synced by b23_sync_new_discs), GWM exactly 1 mastery, kit
exactly 5 of 10 in equipmnt order Quarterstaff/Bow/Quiver-6/Flute/
Dagger/Sword/2 Meals/Rope/Laumspur/Axe (only two may be Weapons, Bow
counts via b23_wiz_weapons_total), Kai Weapon 1-of-10 or RNT-generate
(+5 base; situational named triggers are P5). Veteran variable
(ruling A; manual reconstruction -- no cross-book save import):
completions stage (Book 21 only / Book 22 only = 1, both = 2) sets
disc quota 5+completions, GWM quota 1+completions, CS stepper
creation 25-34 folded +1/completion, END stepper 30-39 folded
+2/completion, carried Gold Crowns stepper 0-50 (GC-denominated) +
one fresh RNT+20 roll capped 50 GC = 200 Lune credited x4,
b23_rank_sentinel = 1 only at 2 completions, b23_visited_caeno = 1
iff Book 22 completed, carried Kai Weapon picker, Weapons <=2 +
Bow/Quiver, pocket Specials Yes/No x10 (B21-vintage x4 + B22-vintage
x6; Moonstone excluded, no B23 setter), Pack Rope/Flute/Laumspur-
1-dose/Meals. NO kit repick, NO Sommerswerd/Platinum steps.
Improved disciplines flags only (ruling D; Superior tier x6 on any
veteran path + Sentinel-only Grand Weaponmastery/Grand
Pathsmanship flags on the Sentinel path; imprvdsc lists).

Requires book23/rules.ink P3 wizard block (choose_path +
veteran_character with vet_completions + new_character_new,
b23_wiz_reset incl. b23_reset_gear + b23_sync_new_discs + capped
b23_curing_tick) before inklecate. Bare **bold**; fix_bold_cond
guards later.

Idempotent: knots with `// P3:` skip explicit. Fails loudly (exit 1)
if pattern missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK23 = HERE.parent
FULL = BOOK23 / "build" / "full"
CHUNKS = book_paths(BOOK23).chunks
RULES = BOOK23 / "rules.ink"

MARKER = "// P3:"

# Meal census: 24 forced GH-exempt sects (p2-meals, identical template;
# per-sect source wording re-verified at P3 -- all eat-or-lose-3 unless
# Grand Huntmastery). Sect245 forced variant kept untouched (P3).
MEAL_GH = [32, 33, 35, 45, 67, 82, 115, 121, 129, 132, 160, 172, 174,
           176, 193, 215, 220, 221, 248, 255, 295, 304, 325, 329]


def _meal_gh_p3(sid):
    hunted_old = '    {""}**Hunted a meal (Grand Huntmastery).**\n'
    hunted_new = '    {""}**Hunted a meal (Grand Huntmastery). (END: {lw_end})**\n'
    old_temp = "~ temp ate%d = b23_require_meal()\n" % sid
    new_temp = ("// P3: meal Grand Huntmastery hunt-first loud END "
                "(B23 P3 upgrade; eaten/starved prints already loud at P2, exits kept)\n"
                + old_temp)
    return [("str", old_temp, new_temp), ("str", hunted_old, hunted_new)]


PATCHES = {}
for sid in MEAL_GH:
    PATCHES[sid] = _meal_gh_p3(sid)

# --- Sect1 Caeno veteran-memory leg (P2-deferred wizard wiring) ----------
PATCHES[1] = [
    ("str",
     "// P2: FP no txn (Caeno visited/never choices are veteran carry-over memory (wizard wiring is P3); legs kept open, no item txn)\n",
     "// P2: FP no txn (Caeno dests sects165/299 converge ->90, no item txn)\n"
     "// P3: Caeno visited leg gated to b23_visited_caeno (set only by the veteran builder when Book 22 completed; Never leg kept open)\n"),
    ("str",
     "+ [Ever visited the city of Caeno (in a previous Lone Wolf New Order adventure).] **Ever visited the city of Caeno (in a previous Lone Wolf New Order adventure).** -> sect165\n",
     "+ {b23_visited_caeno == 1} [Ever visited the city of Caeno (in a previous Lone Wolf New Order adventure).] **Ever visited the city of Caeno (in a previous Lone Wolf New Order adventure).** -> sect165\n"),
]

# Parity-dead item toggles (0 B23 hits/gains/gates/setters in chunks or
# wizard after P3; declared in rules for clone parity, reset in
# b23_reset_gear, NEVER set): B22 P3 list re-censused for B23 at P3 --
# b23_has_lantern REMOVED (live B23 toggle: shop166 Lantern buy coded
# P2). Live B23 toggles (P2 takes/shops, kit Rope/Flute/Quiver/Bow) and
# veteran-declared specials (Temujun/IronSkull/Siyen/Kutyan/SilverClasp/
# EmeraldMedallion/SeotaDust/TalismanDefiance/EyeOfLhaz/CrystalPrism)
# excluded. Moonstone handled separately below (0 setters anywhere).
PARITY_DEAD = [
    "b23_has_black_clasp", "b23_has_blue_diamond", "b23_has_boar_whip",
    "b23_has_breastplate", "b23_has_bronze_disc", "b23_has_candles",
    "b23_has_chalk_ball", "b23_has_coil_rope", "b23_has_copper_cup",
    "b23_has_crystal_tiara", "b23_has_dessi", "b23_has_flask_of_aquas",
    "b23_has_gallowbrush", "b23_has_gold_cup", "b23_has_green_gem",
    "b23_has_helmet", "b23_has_helshezag", "b23_has_hourglass",
    "b23_has_iron_disc", "b23_has_jewelled_mace", "b23_has_kagonite",
    "b23_has_korlinium", "b23_has_kunae_ring",
    "b23_has_lyre", "b23_has_map_palmyrion", "b23_has_matho_potion",
    "b23_has_military_pass", "b23_has_muntaag_honey", "b23_has_mustow",
    "b23_has_naphtha_bomb", "b23_has_nzapok_amulet", "b23_has_oede",
    "b23_has_onyx_key", "b23_has_platinum_amulet", "b23_has_platinum_ingot",
    "b23_has_power_spike", "b23_has_ruby_ring", "b23_has_sabito",
    "b23_has_scarab_wingless_dragon", "b23_has_scented_oil",
    "b23_has_sebaris", "b23_has_shamath_potion", "b23_has_silver_bow",
    "b23_has_silver_bracers", "b23_has_silver_seal", "b23_has_skarn_ska",
    "b23_has_slippers", "b23_has_small_sack", "b23_has_stone_bowl",
    "b23_has_sun_crystal", "b23_has_talisman_of_ishir",
    "b23_has_tinderbox", "b23_has_tobacco", "b23_has_tome_of_darkness",
    "b23_has_vashna", "b23_has_wolfs_bane_amulet",
]

IMP_VARS = ["b23_imp_animal_mastery", "b23_imp_assimilance",
            "b23_imp_astrology", "b23_imp_herbmastery",
            "b23_imp_elementalism", "b23_imp_bardsmanship",
            "b23_imp_grand_weaponmastery", "b23_imp_grand_pathsmanship"]

# Veteran pocket specials declared Yes/No in the builder (B21-vintage
# x4 + B22-vintage x6): rules setter x1 each (builder only), chunks
# setter x0 each (no B23 sect grants them), all counted by
# b23_special_count and reset by b23_reset_gear.
VET_SPECIALS = ["b23_has_temujun_ring", "b23_has_iron_skull",
                "b23_has_siyen_crown", "b23_has_kutyan_emerald",
                "b23_has_silver_clasp", "b23_has_emerald_medallion",
                "b23_has_seota_dust", "b23_has_talisman_defiance",
                "b23_has_eye_lhaz", "b23_has_crystal_prism"]


def generic_curing_pass(errors):
    # P3: Curing +1 per non-combat section, capped 10/adventure
    # (B19-B22 generic mechanism; B23 cap via b23_curing_used in the
    # tick fn). Every end_section_healing(0) knot gets
    # b23_curing_tick(0) after it; combat knots use healing(1) and are
    # disjoint (asserted in main). A combat call inside a healing(0)
    # knot FAILS LOUD instead.
    # Idempotent: knots already carrying the tick are skipped.
    gen_curing = []
    for fname in CHUNKS:
        pth = FULL / fname
        text = read_text(pth)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        for sid, _s, _e in spans:
            k = knots[sid]
            if "~ end_section_healing(0)" in k and "b23_curing_tick" not in k:
                n = k.count("~ end_section_healing(0)")
                if n != 1:
                    errors.append(f"sect{sid} curing-tick found {n}x (want 1x)")
                    continue
                if ("-> combat(" in k or "combat_temp(" in k
                        or "combat_win_branch(" in k
                        or "combat_capped(" in k or "combat_threshold(" in k):
                    errors.append(f"sect{sid} curing-tick skipped: combat knot with healing(0)")
                    continue
                knots[sid] = k.replace(
                    "~ end_section_healing(0)",
                    "~ end_section_healing(0)\n// P3: Curing +1/section non-combat (cap 10/adventure)\n~ b23_curing_tick(0)", 1)
                gen_curing.append(sid)
        out = [head]
        for sid, _s, _e in spans:
            out.append(knots[sid])
        new_text = "".join(out)
        if new_text != text:
            write_text(pth, new_text)
    print(f"p3: generic Curing knots count={len(gen_curing)}")
    return gen_curing


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P3 marker (bug)",
                              draft_hint="run draft.py --book 23 first (then enrich_p1, enrich_p2)")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    report_missing(PATCHES, set(patched) | set(skipped), errors)
    print(f"p3: patched={sorted(patched)} skipped={sorted(skipped)}")
    gen_curing = generic_curing_pass(errors)
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b23_is_senior", "function b23_is_superior",
                 "function b23_is_sentinel", "~ return b23_rank_sentinel",
                 "{ LIST_COUNT(grand_master) == 5:", "{ LIST_COUNT(grand_master) >= 6:",
                 "function b23_require_meal", "function b23_curing_tick",
                 "{ b23_curing_used >= 10:", "~ b23_curing_used = b23_curing_used + 1",
                 "~ b23_curing_used = 0", "function drink_b23_laumspur",
                 "=== b23_offer_laumspur ===", "function b23_wiz_reset",
                 "function b23_reset_gear", "function b23_sync_new_discs",
                 "=== choose_path ===", "=== veteran_character ===",
                 "=== new_character_new ===", "~ b23_tagazin_margin = 0",
                 # Senior creation rolls (entry + reroll, assign-over)
                 "roll_rnt() + 25", "roll_rnt() + 30",
                 # New Lune conversion x4 (entry + reroll, from gold = 0)
                 "b23_gain_lune((roll_rnt() + 20) * 4)",
                 # New 5-of-16 GM quota + new-discipline sync setters
                 "{ LIST_COUNT(grand_master) >= 5:", "Choose 5 Grand Master Disciplines",
                 "{5 - LIST_COUNT(grand_master)}", "Picked 5:",
                 "b23_gm_can_undo(5)", "b23_learn_gm(Astrology)",
                 "b23_learn_gm(Herbmastery)", "b23_learn_gm(Elementalism)",
                 "b23_learn_gm(Bardsmanship)", "~ b23_has_astrology = 1",
                 "~ b23_has_herbmastery = 1", "~ b23_has_elementalism = 1",
                 "~ b23_has_bardsmanship = 1",
                 # New GWM Senior quota 1
                 "{ LIST_COUNT(b23_gwm) >= 1:", "choose 1 weapon (Senior mastery)",
                 "{1 - LIST_COUNT(b23_gwm)}", "Grand Weaponmastery 1:",
                 # New kit 5-of-10, max 2 Weapons
                 "kit_picks >= 5", "choose 5 items, only two of which may be Weapons",
                 "({5 - kit_picks} left)",
                 # Kai Weapon picker + random gen + CS modifier (both paths pick)
                 '~ b23_kai_weapon = "Spawnsmite"', '~ b23_kai_weapon = "Alema"',
                 '~ b23_kai_weapon = "Magnara"', '~ b23_kai_weapon = "Sunstrike"',
                 '~ b23_kai_weapon = "Kaistar"', '~ b23_kai_weapon = "Valiance"',
                 '~ b23_kai_weapon = "Ulnarias"', '~ b23_kai_weapon = "Raumas"',
                 '~ b23_kai_weapon = "Illuminatus"', '~ b23_kai_weapon = "Firefall"',
                 "~ temp kai_rnt = roll_rnt()", '~ b23_kai_weapon_type = "Broadsword"',
                 'b23_kai_weapon != "" and b23_force_unarmed == 0',
                 "Carried Kai Weapon:",
                 # Kai name generate stage (kainame Tables A/B)
                 '~ b23_kai_name = "Swift"', '~ b23_kai_name = b23_kai_name + "Blade"',
                 '~ b23_kai_name = b23_kai_name + "Shield"',
                 # Veteran completions stage (variable per ruling A)
                 "- (vet_completions)", "Completed Book 21 only",
                 "Completed Book 22 only", "Completed both Books 21 and 22",
                 # Veteran CS/END stepper bounds via VARs (folded excess)
                 "({b23_cs_min}-{b23_cs_max})", "({b23_end_min}-{b23_end_max})",
                 "lw_cs < b23_cs_min", "lw_cs > b23_cs_max",
                 "lw_end_max < b23_end_min", "lw_end_max > b23_end_max",
                 # Veteran carried-Gold GC stepper + fresh-roll Lune conversion
                 "(0-50)", "~ b23_carried_gc = b23_carried_gc + 1",
                 "~ b23_carried_gc = b23_carried_gc - 1",
                 "~ b23_fresh_gc = roll_rnt() + 20",
                 "b23_gain_lune(total_gc_vet * 4)", "of 50 Gold Crowns, converted at 1 Gold Crown = 4 Lune",
                 "~ b23_pouch_rolled = 1",
                 # Veteran parameterized quotas (diverts + undos + headers)
                 "{ LIST_COUNT(grand_master) >= b23_disc_quota:",
                 "{b23_disc_quota - LIST_COUNT(grand_master)}",
                 "b23_gm_can_undo(b23_disc_quota)",
                 "{ LIST_COUNT(b23_gwm) >= b23_gwm_quota:",
                 "choose {b23_gwm_quota} weapons",
                 "{b23_gwm_quota - LIST_COUNT(b23_gwm)}",
                 "b23_gwm_can_undo(b23_gwm_quota)",
                 "Grand Weaponmastery {b23_gwm_quota}:",
                 # Veteran rank prints (both conditional branches)
                 "Rank Kai Grand Master Sentinel", "Rank Kai Grand Master Superior",
                 "~ b23_rank_sentinel = 1",
                 # Veteran pack chain knots
                 "- (vet_pack_rope)", "- (vet_pack_flute)",
                 "- (vet_pack_laumspur)", "- (vet_meals)",
                 # Wizard sync: flute, bow, quiver/arrows, deliverance reset
                 "~ b23_has_flute = 1", "~ b23_has_bow = 1",
                 "~ b23_has_quiver = 1", "~ b23_arrows = 6",
                 "~ b23_deliverance_used = 0"):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 wizard block first")
    if rules.count("~ pack_cap = 10") != 2:
        errors.append(f"rules.ink pack_cap=10 sites {rules.count('~ pack_cap = 10')}x (want 2: dispatcher + wiz_reset, both paths pre-offer)")
    if rules.count("Rank Kai Grand Master Senior") != 5:
        errors.append(f"rules.ink Rank Senior prints {rules.count('Rank Kai Grand Master Senior')}x (want 5)")
    if rules.count("-> b23_offer_laumspur ->") != 2:
        errors.append(f"rules.ink laumspur win-exit offers {rules.count('-> b23_offer_laumspur ->')}x (want 2: plain + temp combat clones)")
    if rules.count("roll_rnt() + 25") != 2 or rules.count("roll_rnt() + 30") != 2:
        errors.append("rules.ink Senior roll sites !=2/2 (want entry+reroll assign-over)")
    if rules.count("b23_gain_lune((roll_rnt() + 20) * 4)") != 2:
        errors.append(f"rules.ink New Lune conversion sites {rules.count('b23_gain_lune((roll_rnt() + 20) * 4)')}x (want 2: entry+reroll)")
    if rules.count("~ b23_fresh_gc = roll_rnt() + 20") != 1:
        errors.append(f"rules.ink veteran fresh-roll sites {rules.count('~ b23_fresh_gc = roll_rnt() + 20')}x (want 1)")
    if "~ add_gold(" in rules:
        errors.append("rules.ink uses toolkit ~ add_gold( (want none: B23 pouch is Lune units via b23_gain_lune/b23_pay_lune only)")
    # Completions parameterization counts (1-comp x2 books, 2-comp x1).
    for pat, want in (("~ b23_wiz_completions = 1", 2), ("~ b23_wiz_completions = 2", 1),
                      ("~ b23_disc_quota = 6", 2), ("~ b23_disc_quota = 7", 1),
                      ("~ b23_gwm_quota = 2", 2), ("~ b23_gwm_quota = 3", 1),
                      ("~ b23_cs_min = 26", 2), ("~ b23_cs_min = 27", 1),
                      ("~ b23_cs_max = 35", 2), ("~ b23_cs_max = 36", 1),
                      ("~ b23_end_min = 32", 2), ("~ b23_end_min = 34", 1),
                      ("~ b23_end_max = 41", 2), ("~ b23_end_max = 43", 1),
                      ("~ lw_cs = 26\n", 2), ("~ lw_cs = 27\n", 1),
                      ("~ lw_end_max = 32\n", 2), ("~ lw_end_max = 34\n", 1),
                      ("~ b23_rank_sentinel = 1", 1), ("~ b23_rank_sentinel = 0", 3),
                      ("~ b23_visited_caeno = 1", 2)):
        if rules.count(pat) != want:
            errors.append(f"rules.ink {pat!r} x{rules.count(pat)} (want {want}x: completions parameterization)")
    if "~ b23_visited_bisutan = 1" in rules:
        errors.append("rules.ink sets b23_visited_bisutan (want none: inert B23 parity, Caeno is the B23 leg)")
    # Stale-GWM clears BEFORE quota diverts in both pickers (B22 R1 lesson).
    _vet_disc_seg = rules[rules.find("- (vet_disc)"):rules.find("- (vet_disc_review)")]
    _clear_pos = _vet_disc_seg.find("clear stale GWM")
    _quota_pos = _vet_disc_seg.find("{ LIST_COUNT(grand_master) >= b23_disc_quota:")
    if not (0 <= _clear_pos < _quota_pos):
        errors.append("rules.ink veteran stale-GWM clear not before disc-quota divert (want clear first, R1 lesson)")
    _new_pick_seg = rules[rules.find("- (pick)"):rules.find("- (review)")]
    _clear_pos = _new_pick_seg.find("clear stale GWM")
    _quota_pos = _new_pick_seg.find("{ LIST_COUNT(grand_master) >= 5:")
    if not (0 <= _clear_pos < _quota_pos):
        errors.append("rules.ink New stale-GWM clear not before disc-quota divert (want clear first, R1 lesson)")
    # Veteran slice: fixed-Superior clone residue, kit repick, banned grants absent.
    _vet_slice = rules[rules.find("=== veteran_character ==="):rules.find("=== new_character_new ===")]
    if _vet_slice.count("Rank Kai Grand Master Superior") != 4:
        errors.append(f"rules.ink veteran Superior prints {_vet_slice.count('Rank Kai Grand Master Superior')}x (want 4: picker/review/vet_review/vet_finish else-branches)")
    if _vet_slice.count("Rank Kai Grand Master Sentinel") != 4:
        errors.append(f"rules.ink veteran Sentinel prints {_vet_slice.count('Rank Kai Grand Master Sentinel')}x (want 4: picker/review/vet_review/vet_finish if-branches)")
    for banned in ("Rank Sun Prince", "Rank Grand Crown", "choose 11 Grand Master",
                   "choose 6 Grand Master Disciplines", "choose 5 items", "kit_picks",
                   "armoury_pick", "kai_gen", "special += Sommerswerd",
                   "~ b23_has_platinum_amulet = 1", "~ b23_has_moonstone = 1",
                   "~ b23_has_silver_bow = 1", "vet_sp_silverbow", "vet_pack_sabito",
                   "~ b23_visited_bisutan = 1", "{ LIST_COUNT(b23_gwm) >= 9:",
                   "~ lw_cs = 32\n", "~ lw_end_max = 44\n"):
        if banned in _vet_slice:
            errors.append(f"rules.ink veteran slice has {banned} (want none: clone residue / kit repick / banned grant)")
    # Moonstone/Platinum: no setter anywhere in rules (Moonstone also
    # none in chunks -- no B23 forced record exists; carry-in excluded).
    if "~ b23_has_moonstone = 1" in rules:
        errors.append("rules.ink sets Moonstone (want none: excluded carry-in, no B23 setter)")
    if "~ b23_has_platinum_amulet = 1" in rules:
        errors.append("rules.ink sets Platinum Amulet (want none: 0 B23 setters, no wizard step)")
    # New-path kit slice: equipmnt order, Flute in / Broadsword-as-kit out.
    _new_slice = rules[rules.find("=== new_character_new ==="):]
    for need in ("~ add_weapon(Quarterstaff)", "~ b23_has_bow = 1",
                 "~ b23_has_quiver = 1", "~ b23_has_flute = 1",
                 "~ add_weapon(Dagger)", "~ add_weapon(Sword)",
                 "~ add_meals(2)", "~ b23_has_rope = 1", "~ add_laumspur(1)",
                 "~ add_weapon(Axe)"):
        if need not in _new_slice:
            errors.append(f"rules.ink new_character_new missing kit pick {need}")
    _qpos = _new_slice.find("~ add_weapon(Quarterstaff)")
    _fpos = _new_slice.find("~ b23_has_flute = 1")
    _apos = _new_slice.find("~ add_weapon(Axe)")
    if not (0 <= _qpos < _fpos < _apos):
        errors.append("rules.ink kit order Quarterstaff<Flute<Axe (equipmnt order)")
    if "~ add_weapon(Broadsword)" in _new_slice:
        errors.append("rules.ink new kit grants Broadsword (want none: Broadsword out of B23 kit)")
    # Improved flags-only: each flag mentioned exactly 5x in rules
    # (decl, wiz_reset, sync set1, sync set0, veteran finish print),
    # 0x in the combat region (no mechanical readers).
    _combat_region = rules[rules.find("=== combat(name"):rules.find("// ---------- P3: character creation")]
    for _v in IMP_VARS:
        if rules.count(_v) != 5:
            errors.append(f"rules.ink {_v} mentions {rules.count(_v)}x (want 5: decl/reset/syncx2/print, flags-only)")
        if _v in _combat_region:
            errors.append(f"rules.ink combat region reads {_v} (want none: flags-only)")
        if ("~ %s = 1" % _v) not in rules:
            errors.append(f"rules.ink {_v} never set by sync (want veteran+discipline flag)")
    # Reset audit: every rules VAR b23_* / grand_master / retained is
    # assigned in b23_reset_gear or b23_wiz_reset (kai/deliverance/etc
    # flags included; lw_cs/lw_end/gold are caller-set at entry).
    _rg = rules[rules.find("=== function b23_reset_gear() ==="):rules.find("// ---------- WIZ: picker helpers")]
    _reset_vars = set(re.findall(r"VAR (\w+)", rules))
    for _v in sorted(_reset_vars):
        if _v.startswith("b23_") or _v in ("grand_master", "retained"):
            if ("~ %s =" % _v) not in _rg:
                errors.append(f"rules.ink VAR {_v} not reset in b23_reset_gear/b23_wiz_reset (want full coverage)")
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    meal_knots = sorted(s for s, k in tables.items() if "b23_require_meal()" in k)
    if meal_knots != MEAL_GH:
        errors.append(f"forced-meal knots {meal_knots} (want {MEAL_GH})")
    for sid in MEAL_GH:
        k = tables.get(sid, "")
        loud = "**Hunted a meal (Grand Huntmastery). (END: {lw_end})**"
        plain = "**Hunted a meal (Grand Huntmastery).**"
        for need in ("b23_require_meal()", "ate%d == 2" % sid, loud,
                     "Ate 1 Meal. Meals: {meals}.",
                     "Starved. Lost {b23_last_starve} END. (END: {lw_end})",
                     "// P3: meal Grand Huntmastery hunt-first"):
            if need not in k:
                errors.append(f"sect{sid} P3 meal pattern missing ({need})")
        if plain in k and loud not in k:
            errors.append(f"sect{sid} P2 basic hunted print remains (want loud END print)")
    # Sect245 forced variant kept: no hunted branch, no P3 meal patch.
    _k245 = tables.get(245, "")
    for need in ("b23_require_meal_forced()", "ate245 == 1", "ate245 == 0"):
        if need not in _k245:
            errors.append(f"sect245 forced-meal pattern missing ({need}; keep P2 variant)")
    if "ate245 == 2" in _k245 or "Hunted a meal" in _k245:
        errors.append("sect245 has hunted branch (want none: no-exemption variant kept, P2)")
    # Sect1 Caeno gate LIVE at P3 (Never leg + dests kept honest).
    _k1 = tables.get(1, "")
    for need in ("{b23_visited_caeno == 1}", "-> sect165", "-> sect299",
                 "+ [Never visited the city of Caeno.] **Never visited the city of Caeno.** -> sect299",
                 "// P3: Caeno visited leg gated"):
        if need not in _k1:
            errors.append(f"sect1 P3 Caeno gate pattern missing ({need})")
    for _dest in (165, 299):
        if "-> sect90" not in tables.get(_dest, ""):
            errors.append(f"sect{_dest} Caeno dest lost -> sect90 (want convergence kept)")
    # Moonstone: no setter in chunks either (no B23 forced record).
    if any("~ b23_has_moonstone = 1" in k for k in tables.values()):
        errors.append("chunk sets Moonstone (want none: no B23 setter anywhere)")
    # Veteran specials: builder setter x1 in rules, x0 in chunks.
    _allk = "".join(tables.values())
    for var in VET_SPECIALS:
        if rules.count("~ %s = 1" % var) != 1:
            errors.append(f"rules.ink {var} setter x{rules.count('~ %s = 1' % var)} (want 1: veteran builder only)")
        if ("~ %s = 1" % var) in _allk:
            errors.append(f"chunk sets veteran special {var} (want none: declaration-only toggles in B23)")
    # Parity-dead toggles: never set in chunks or rules.
    for var in PARITY_DEAD:
        if ("~ %s = 1" % var) in rules or ("~ %s = 1" % var) in _allk:
            errors.append(f"parity-dead toggle {var} is settable (want no setter in rules/chunks)")
    if "vet_sp_silverbow" in rules or "vet_pack_sabito" in rules:
        errors.append("rules.ink has removed parity offer knot (want none)")
    # Healing/Curing census: healing(0)/healing(1) disjoint, tick x1 on
    # every healing(0) knot, x0 on healing(1) knots.
    _h0 = sum(k.count("~ end_section_healing(0)") for k in tables.values())
    _h1 = sum(k.count("~ end_section_healing(1)") for k in tables.values())
    _ntick = _allk.count("~ b23_curing_tick(0)")
    print(f"p3: healing(0)={_h0} healing(1)={_h1} curing-ticks={_ntick} (want 333/17/333)")
    if (_h0, _h1) != (333, 17):
        errors.append(f"healing census {_h0}/{_h1} (want 333/17)")
    if _ntick != 333:
        errors.append(f"curing ticks {_ntick}x (want 333)")
    for sid, k in tables.items():
        _want_tick = 1 if "~ end_section_healing(0)" in k else 0
        if k.count("~ b23_curing_tick(0)") != _want_tick:
            errors.append(f"sect{sid} curing ticks {k.count('~ b23_curing_tick(0)')}x (want {_want_tick}x: healing(0) knots only)")
    for sid, k in tables.items():
        if ("~ end_section_healing(0)" in k and "~ end_section_healing(1)" in k):
            errors.append(f"sect{sid} has both healing(0) and healing(1) (want disjoint)")
        if "b23_offer_laumspur" in k or "drink_b23_laumspur" in k:
            errors.append(f"sect{sid} has Laumspur knot offer (want none: wiring is combat win exits in rules.ink)")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p3: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (B23 defers immunity/temp-mods to P5): in-pipeline
    # p3 sees the 19 deferred, a final-chunk standalone rerun sees 0.
    _deferred = {"immunity": 7, "temp-mods": 12}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"TODO remaining {dict(sorted(counts.items()))} (want only P5-deferred immunity7/temp-mods12, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
