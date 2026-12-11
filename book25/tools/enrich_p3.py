#!/usr/bin/env python3
"""P3 wizard validation + meal/Curing upgrades for Book 25 draft
(idempotent, stdlib only).

Re-derived for B25 from B25 source (Dec 11; see decisions.log p3-*/wiz-*).
B24 P3 method mirrored (meal hunted prints loud, generic Curing pass,
wizard census asserts); every sect number/amount below is B25-censused
at P2/P3, never copied from the predecessor clone. Predecessor-coded
content NOT carried: the predecessor forced-meal sect set (B25 forced
no-exemption sects are 129/251/340), the predecessor kit Lute pick
(equipmnt B25 kit swaps in Flute), the 3-completion cap (B25 offers
the completion COUNT 1/2/3/4, Books 21-24), and the predecessor
visited-city logic (B25 sets b25_visited_duadon only on the
4-completion Book-24 path for the sects 49/67/132/294/325 gates; the
clone visited VAR stays inert parity with 0 setters). The wizard
block itself is rules.ink-side (re-derived at P3 from B25
frontmatter XHTML gamerulz/discplnz/equipmnt/kainame/levels/imprvdsc
-- see decisions.log wiz-*); this pass patches the 4 GH-exempt meal
sects, wires the capped Curing tick, and fail-loud validates the
rules-side census (New Senior quotas + GC pouch, 5-path Veteran
completions quotas/steppers/rank_level, improved flags-only, full
VAR reset audit, Duadon/asterisk interfaces).

Meals (B25 census p2-meals, held + re-verified at P3): exactly 4
forced GrandHuntmastery-exempt sects 83/95/154/240 (source: eat a
Meal or lose 3 ENDURANCE unless Grand Huntmastery), all coded P2
via b25_require_meal with the identical template (hunt -> eat 1
Meal -> starve -3, actual starve delta); hunted print upgraded loud
here (predecessor P3 form). Eaten/starved prints were already loud
at P2. The 3 no-exemption forced variants sects129/251/340
(b25_require_meal_forced; source states unable-to-use-GH in each
instance) are kept untouched at P3: no hunted branch exists to
upgrade. Meal gains coded at P2 need no print upgrade.

Curing (P3): discplnz Curing entry restores 1 END per section with
no combat, capped at 10 END per adventure. rules.ink
b25_curing_tick(0) carries the b25_curing_used accumulator cap; this
pass wires it on every end_section_healing(0) knot (generic pass).
Census on generated chunks: end_section_healing(0) 311 / (1) 39,
disjoint per knot, every knot has exactly one, no combat call
inside any healing(0) knot (asserted below).

Healers otherwise: Laumspur is a kit/carry item here (+4 END after
combat; drink_b25_laumspur/offer machinery already in rules.ink,
tunnelled x2 from the plain+temp combat clones) -- validated, not
added.

Wizard (rules.ink-side, re-derived at P3): New Senior CS RNT+25 /
END RNT+30 / pouch RNT+20 Gold Crowns via b25_gain_gold (cap 50 GC,
ruling B -- no shops, no conversion), Kai name generate-or-create
stage (kainame Tables A/B), exactly 5 of 16 GM disciplines (12 prior
pool + Astrology/Herbmastery/Elementalism/Bardsmanship;
new-discipline gate toggles synced by b25_sync_new_discs from
grand_master), GWM exactly 1 mastery, kit exactly 5 of 10 in
equipmnt order Axe/Sword/Quiver-6/Flute/Dagger/Bow/2 Meals/Rope/
Laumspur/Broadsword (only two may be Weapons, Bow counts via
b25_wiz_weapons_total), Kai Weapon 1-of-10 or RNT-generate (+5 base;
situational named triggers are P5). Kai Weapon creation starts
possessed: b25_kai_weapon_asterisk = 0 in wiz_reset. Veteran
variable (ruling A; manual reconstruction -- no cross-book save
import): completions COUNT stage (1/2/3/4 completed Books 21-24
sequential; print caps at 4 prior books) sets disc quota
5+completions, GWM quota 1+completions, CS stepper creation 25-34
folded +1/completion, END stepper 30-39 folded +2/completion,
b25_rank_level 5+completions (6 Superior / 7 Sentinel / 8 Defender
/ 9 Guardian), b25_visited_duadon = 1 only at 4 completions (the
Book-24 path; 1-3 completions set 0), carried Gold Crowns stepper
0-50 + one fresh RNT+20 roll capped 50 GC credited direct (ruling
B), carried Kai Weapon picker (sets name + type for the sect346
RNT mod and P5 triggers), Weapons <=2 + Bow/Quiver, pocket Specials
Yes/No x10 (B21-vintage x4 + B22-vintage x6 builder-declared carry
set retained from the predecessor; Moonstone excluded, 0 B25
sects), Pack Rope/Flute/Laumspur-1-dose/Meals. NO kit repick.
Improved disciplines flags only (ruling D; Superior tier x6 on any
veteran path cumulative + Sentinel-only Grand Weaponmastery/Grand
Pathsmanship flags at rank >= 7 + Defender-only
Deliverance/Telegnosis flags at rank >= 8 + Guardian-only Grand
Huntmastery/Kai-surge/Kai-screen/Magi-magic flags at rank >= 9;
imprvdsc lists).

Requires book25/rules.ink P3 wizard block (choose_path +
veteran_character with vet_completions + new_character_new,
b25_wiz_reset incl. b25_reset_gear + b25_sync_new_discs + capped
b25_curing_tick) before inklecate. Bare **bold**; fix_bold_cond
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
BOOK25 = HERE.parent
FULL = BOOK25 / "build" / "full"
CHUNKS = book_paths(BOOK25).chunks
RULES = BOOK25 / "rules.ink"

MARKER = "// P3:"

# Meal census: 4 forced GH-exempt sects (p2-meals, identical template;
# per-sect source wording re-verified at P3 -- all eat-or-lose-3 unless
# Grand Huntmastery). Sects129/251/340 forced no-exemption variants
# kept untouched (P3).
MEAL_GH = [83, 95, 154, 240]
MEAL_FORCED = [129, 251, 340]

# Duadon gates (p2-gates): visited-Duadon legs ->255 in these sects,
# gated on b25_visited_duadon == 1 (Not leg ->136 kept open). The flag
# is wizard-set only (4-completion Book-24 path); 0 chunk setters.
DUADON_SECTS = [49, 67, 132, 294, 325]


def _meal_gh_p3(sid):
    hunted_old = '    {""}**Hunted a meal (Grand Huntmastery).**\n'
    hunted_new = '    {""}**Hunted a meal (Grand Huntmastery). (END: {lw_end})**\n'
    old_temp = "~ temp ate%d = b25_require_meal()\n" % sid
    new_temp = ("// P3: meal Grand Huntmastery hunt-first loud END "
                "(B25 P3 upgrade; eaten/starved prints already loud at P2, exits kept)\n"
                + old_temp)
    return [("str", old_temp, new_temp), ("str", hunted_old, hunted_new)]


PATCHES = {}
for sid in MEAL_GH:
    PATCHES[sid] = _meal_gh_p3(sid)

# No sect patch for the Duadon gates at P3: P2 already coded the
# gated legs; the wizard only writes the flag (asserted below).

# Parity-dead item toggles (0 B25 hits/gains/gates/setters in chunks
# or wizard after P3; declared in rules for clone parity, reset in
# b25_reset_gear, NEVER set): predecessor P3 list re-censused for
# B25 at P3. B25 deltas vs the predecessor list: Platinum Amulet
# REMOVED (live B25 toggle: forced Special record sect1, coded P2),
# Tinderbox REMOVED (live B25 toggle: loot take sect109, coded P2),
# Lute ADDED (dead in B25: kit swaps in Flute, 0 setters anywhere),
# Gallowbrush ADDED (dead in B25: the predecessor lab toggle has no
# B25 take). Live B25 toggles (P2 takes/loot, kit
# Rope/Flute/Quiver/Bow, sect1 Platinum Amulet) and veteran-declared
# specials (Temujun/IronSkull/Siyen/Kutyan/SilverClasp/
# EmeraldMedallion/SeotaDust/TalismanDefiance/EyeOfLhaz/
# CrystalPrism) excluded. Moonstone handled separately below
# (0 setters anywhere).
PARITY_DEAD = [
    "b25_has_black_clasp", "b25_has_blue_diamond", "b25_has_boar_whip",
    "b25_has_breastplate", "b25_has_bronze_disc", "b25_has_candles",
    "b25_has_chalk_ball", "b25_has_coil_rope", "b25_has_copper_cup",
    "b25_has_crystal_tiara", "b25_has_dessi", "b25_has_flask_of_aquas",
    "b25_has_gallowbrush", "b25_has_gold_cup", "b25_has_green_gem",
    "b25_has_helmet", "b25_has_helshezag", "b25_has_hourglass",
    "b25_has_iron_disc", "b25_has_jewelled_mace", "b25_has_kagonite",
    "b25_has_korlinium", "b25_has_kunae_ring", "b25_has_lute",
    "b25_has_lyre", "b25_has_map_palmyrion", "b25_has_matho_potion",
    "b25_has_military_pass", "b25_has_muntaag_honey", "b25_has_mustow",
    "b25_has_naphtha_bomb", "b25_has_nzapok_amulet", "b25_has_oede",
    "b25_has_onyx_key", "b25_has_platinum_ingot",
    "b25_has_power_spike", "b25_has_ruby_ring", "b25_has_sabito",
    "b25_has_scarab_wingless_dragon", "b25_has_scented_oil",
    "b25_has_sebaris", "b25_has_shamath_potion", "b25_has_silver_bow",
    "b25_has_silver_bracers", "b25_has_silver_seal", "b25_has_skarn_ska",
    "b25_has_slippers", "b25_has_small_sack", "b25_has_stone_bowl",
    "b25_has_sun_crystal", "b25_has_talisman_of_ishir",
    "b25_has_tobacco", "b25_has_tome_of_darkness",
    "b25_has_vashna", "b25_has_wolfs_bane_amulet",
]

IMP_VARS = ["b25_imp_animal_mastery", "b25_imp_assimilance",
            "b25_imp_astrology", "b25_imp_herbmastery",
            "b25_imp_elementalism", "b25_imp_bardsmanship",
            "b25_imp_grand_weaponmastery", "b25_imp_grand_pathsmanship",
            "b25_imp_deliverance", "b25_imp_telegnosis",
            "b25_imp_grand_huntmastery", "b25_imp_kai_surge",
            "b25_imp_kai_screen", "b25_imp_magi_magic"]

# Veteran pocket specials declared Yes/No in the builder (B21-vintage
# x4 + B22-vintage x6): rules setter x1 each (builder only), chunks
# setter x0 each (no B25 sect grants them), all counted by
# b25_special_count and reset by b25_reset_gear.
VET_SPECIALS = ["b25_has_temujun_ring", "b25_has_iron_skull",
                "b25_has_siyen_crown", "b25_has_kutyan_emerald",
                "b25_has_silver_clasp", "b25_has_emerald_medallion",
                "b25_has_seota_dust", "b25_has_talisman_defiance",
                "b25_has_eye_lhaz", "b25_has_crystal_prism"]


def generic_curing_pass(errors):
    # P3: Curing +1 per non-combat section, capped 10/adventure
    # (B25 cap via b25_curing_used in the tick fn). Every
    # end_section_healing(0) knot gets b25_curing_tick(0) after it;
    # combat knots use healing(1) and are disjoint (asserted in
    # main). A combat call inside a healing(0) knot FAILS LOUD
    # instead. Idempotent: knots already carrying the tick skip.
    gen_curing = []
    for fname in CHUNKS:
        pth = FULL / fname
        text = read_text(pth)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        for sid, _s, _e in spans:
            k = knots[sid]
            if "~ end_section_healing(0)" in k and "b25_curing_tick" not in k:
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
                    "~ end_section_healing(0)\n// P3: Curing +1/section non-combat (cap 10/adventure)\n~ b25_curing_tick(0)", 1)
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
                              draft_hint="run draft.py --book 25 first (then enrich_p1, enrich_p2)")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    report_missing(PATCHES, set(patched) | set(skipped), errors)
    print(f"p3: patched={sorted(patched)} skipped={sorted(skipped)}")
    generic_curing_pass(errors)
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b25_is_senior", "function b25_is_superior",
                 "function b25_is_sentinel", "function b25_is_defender",
                 "function b25_is_guardian",
                 "~ return b25_rank_level", "{ b25_rank_level == 5:",
                 "{ b25_rank_level >= 6:", "{ b25_rank_level >= 7:",
                 "{ b25_rank_level >= 8:", "{ b25_rank_level >= 9:",
                 "function b25_require_meal", "function b25_require_meal_forced",
                 "function b25_gain_gold", "function b25_pay_gold",
                 "function b25_curing_tick",
                 "{ b25_curing_used >= 10:",
                 "~ b25_curing_used = b25_curing_used + 1",
                 "~ b25_curing_used = 0", "function drink_b25_laumspur",
                 "=== b25_offer_laumspur ===", "function b25_wiz_reset",
                 "function b25_reset_gear", "function b25_sync_new_discs",
                 "=== choose_path ===", "=== veteran_character ===",
                 "=== new_character_new ===", "~ b25_tagazin_margin = 0",
                 # Senior creation rolls (entry + reroll, assign-over)
                 "roll_rnt() + 25", "roll_rnt() + 30",
                 # New GC pouch direct (entry + reroll, from gold = 0)
                 "b25_gain_gold(roll_rnt() + 20)",
                 # New 5-of-16 GM quota + new-discipline sync setters
                 "{ LIST_COUNT(grand_master) >= 5:", "Choose 5 Grand Master Disciplines",
                 "{5 - LIST_COUNT(grand_master)}", "Picked 5:",
                 "b25_gm_can_undo(5)", "b25_learn_gm(Astrology)",
                 "b25_learn_gm(Herbmastery)", "b25_learn_gm(Elementalism)",
                 "b25_learn_gm(Bardsmanship)", "~ b25_has_astrology = 1",
                 "~ b25_has_herbmastery = 1", "~ b25_has_elementalism = 1",
                 "~ b25_has_bardsmanship = 1",
                 # New GWM Senior quota 1
                 "{ LIST_COUNT(b25_gwm) >= 1:", "choose 1 weapon (Senior mastery)",
                 "{1 - LIST_COUNT(b25_gwm)}", "Grand Weaponmastery 1:",
                 # New kit 5-of-10, max 2 Weapons, Flute in (B25 kit)
                 "kit_picks >= 5", "choose 5 items, only two of which may be Weapons",
                 "({5 - kit_picks} left)", "[Flute (Backpack)]",
                 # Kai Weapon picker + random gen + CS modifier (both paths pick)
                 '~ b25_kai_weapon = "Spawnsmite"', '~ b25_kai_weapon = "Alema"',
                 '~ b25_kai_weapon = "Magnara"', '~ b25_kai_weapon = "Sunstrike"',
                 '~ b25_kai_weapon = "Kaistar"', '~ b25_kai_weapon = "Valiance"',
                 '~ b25_kai_weapon = "Ulnarias"', '~ b25_kai_weapon = "Raumas"',
                 '~ b25_kai_weapon = "Illuminatus"', '~ b25_kai_weapon = "Firefall"',
                 "~ temp kai_rnt = roll_rnt()", '~ b25_kai_weapon_type = "Broadsword"',
                 'b25_kai_weapon != "" and b25_force_unarmed == 0',
                 "Carried Kai Weapon:",
                 # Kai name generate stage (kainame Tables A/B)
                 '~ b25_kai_name = "Swift"', '~ b25_kai_name = b25_kai_name + "Blade"',
                 '~ b25_kai_name = b25_kai_name + "Shield"',
                 # Veteran completions COUNT stage (variable per ruling A)
                 "- (vet_completions)", "Completed 1 previous adventure",
                 "Completed 2 previous adventures",
                 "Completed 3 previous adventures",
                 "Completed all 4 previous adventures",
                 "how many previous New Order adventures (Books 21-24)",
                 # Duadon veteran flag: 4-completion Book-24 path only
                 "~ b25_visited_duadon = 1", "~ b25_visited_duadon = 0",
                 # Kai Weapon possessed at creation (asterisk reset only)
                 "~ b25_kai_weapon_asterisk = 0",
                 # Veteran CS/END stepper bounds via VARs (folded excess)
                 "({b25_cs_min}-{b25_cs_max})", "({b25_end_min}-{b25_end_max})",
                 "lw_cs < b25_cs_min", "lw_cs > b25_cs_max",
                 "lw_end_max < b25_end_min", "lw_end_max > b25_end_max",
                 # Veteran carried-Gold GC stepper + fresh-roll GC credit (ruling B)
                 "(0-50)", "~ b25_carried_gc = b25_carried_gc + 1",
                 "~ b25_carried_gc = b25_carried_gc - 1",
                 "~ b25_fresh_gc = roll_rnt() + 20",
                 "b25_gain_gold(total_gc_vet)",
                 "capped at {total_gc_vet} of 50 Gold Crowns; Belt Pouch {gold}/50 Gold Crowns",
                 "~ b25_pouch_rolled = 1",
                 # Veteran parameterized quotas (diverts + undos + headers)
                 "{ LIST_COUNT(grand_master) >= b25_disc_quota:",
                 "{b25_disc_quota - LIST_COUNT(grand_master)}",
                 "b25_gm_can_undo(b25_disc_quota)",
                 "{ LIST_COUNT(b25_gwm) >= b25_gwm_quota:",
                 "choose {b25_gwm_quota} weapons",
                 "{b25_gwm_quota - LIST_COUNT(b25_gwm)}",
                 "b25_gwm_can_undo(b25_gwm_quota)",
                 "Grand Weaponmastery {b25_gwm_quota}:",
                 # Veteran rank prints (all four conditional branches)
                 "Rank Kai Grand Master Guardian",
                 "Rank Kai Grand Master Defender", "Rank Kai Grand Master Sentinel",
                 "Rank Kai Grand Master Superior",
                 "~ b25_rank_level = 9",
                 # Guardian-tier improved sync (flags only, ruling D)
                 "{ b25_rank_level >= 9 and grand_master ? GrandHuntmastery:",
                 "{ b25_rank_level >= 9 and grand_master ? KaiSurge:",
                 "{ b25_rank_level >= 9 and grand_master ? KaiScreen:",
                 "{ b25_rank_level >= 9 and grand_master ? MagiMagic:",
                 "~ b25_imp_grand_huntmastery = 1", "~ b25_imp_kai_surge = 1",
                 "~ b25_imp_kai_screen = 1", "~ b25_imp_magi_magic = 1",
                 # Veteran pack chain knots
                 "- (vet_pack_rope)", "- (vet_pack_flute)",
                 "- (vet_pack_spike)",  # R1(B25): Spike declaration page
                 "- (vet_pack_laumspur)", "- (vet_meals)",
                 # Wizard sync: flute (kit + vet pack), bow, quiver/arrows, deliverance reset
                 "~ b25_has_flute = 1", "~ b25_has_bow = 1",
                 "~ b25_has_quiver = 1", "~ b25_arrows = 6",
                 "~ b25_deliverance_used = 0"):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 wizard block first")
    if rules.count("~ pack_cap = 10") != 2:
        errors.append(f"rules.ink pack_cap=10 sites {rules.count('~ pack_cap = 10')}x (want 2: dispatcher + wiz_reset, both paths pre-offer)")
    if rules.count("Rank Kai Grand Master Senior") != 5:
        errors.append(f"rules.ink Rank Senior prints {rules.count('Rank Kai Grand Master Senior')}x (want 5)")
    if rules.count("-> b25_offer_laumspur ->") != 2:
        errors.append(f"rules.ink laumspur win-exit offers {rules.count('-> b25_offer_laumspur ->')}x (want 2: plain + temp combat clones)")
    if rules.count("roll_rnt() + 25") != 2 or rules.count("roll_rnt() + 30") != 2:
        errors.append("rules.ink Senior roll sites !=2/2 (want entry+reroll assign-over)")
    if rules.count("b25_gain_gold(roll_rnt() + 20)") != 2:
        errors.append(f"rules.ink New GC pouch sites {rules.count('b25_gain_gold(roll_rnt() + 20)')}x (want 2: entry+reroll)")
    if rules.count("~ b25_fresh_gc = roll_rnt() + 20") != 1:
        errors.append(f"rules.ink veteran fresh-roll sites {rules.count('~ b25_fresh_gc = roll_rnt() + 20')}x (want 1)")
    if rules.count("~ b25_has_flute = 1") != 2:
        errors.append(f"rules.ink flute setters {rules.count('~ b25_has_flute = 1')}x (want 2: New kit + veteran pack)")
    if rules.count("~ b25_visited_duadon = 1") != 1:
        errors.append(f"rules.ink visited_duadon setters {rules.count('~ b25_visited_duadon = 1')}x (want 1: 4-completion Book-24 path only)")
    if rules.count("~ b25_visited_duadon = 0") != 4:
        errors.append(f"rules.ink visited_duadon clears {rules.count('~ b25_visited_duadon = 0')}x (want 4: wiz_reset + 1/2/3-completion choices)")
    if rules.count("~ b25_kai_weapon_asterisk = 0") != 1:
        errors.append(f"rules.ink asterisk clears {rules.count('~ b25_kai_weapon_asterisk = 0')}x (want 1: wiz_reset, Kai Weapon possessed at creation)")
    if rules.count("~ b25_kai_weapon_asterisk = 1") != 0:
        errors.append(f"rules.ink asterisk setters {rules.count('~ b25_kai_weapon_asterisk = 1')}x (want 0: sect49 chunk setter only, coded P2)")
    if "~ add_gold(" in rules:
        errors.append("rules.ink uses toolkit ~ add_gold( (want none: B25 pouch is Gold Crowns via b25_gain_gold/b25_pay_gold only)")
    if "b25_gain_lune" in rules or "b25_pay_lune" in rules:
        errors.append("rules.ink has Lune pouch helpers (want none: ruling B GC cap50 pouch)")
    if "Caeno" in rules or "visited_caeno" in rules:
        errors.append("rules.ink has predecessor visited-city clone logic (want none: B25 veteran flag is b25_visited_duadon)")
    # Completions parameterization counts (count choices 1/2/3/4, one each).
    for pat, want in (("~ b25_wiz_completions = 1", 1), ("~ b25_wiz_completions = 2", 1),
                      ("~ b25_wiz_completions = 3", 1), ("~ b25_wiz_completions = 4", 1),
                      ("~ b25_disc_quota = 6", 1), ("~ b25_disc_quota = 7", 1),
                      ("~ b25_disc_quota = 8", 1), ("~ b25_disc_quota = 9", 1),
                      ("~ b25_gwm_quota = 2", 1), ("~ b25_gwm_quota = 3", 1),
                      ("~ b25_gwm_quota = 4", 1), ("~ b25_gwm_quota = 5", 1),
                      ("~ b25_cs_min = 26", 1), ("~ b25_cs_min = 27", 1),
                      ("~ b25_cs_min = 28", 1), ("~ b25_cs_min = 29", 1),
                      ("~ b25_cs_max = 35", 1), ("~ b25_cs_max = 36", 1),
                      ("~ b25_cs_max = 37", 1), ("~ b25_cs_max = 38", 1),
                      ("~ b25_end_min = 32", 1), ("~ b25_end_min = 34", 1),
                      ("~ b25_end_min = 36", 1), ("~ b25_end_min = 38", 1),
                      ("~ b25_end_max = 41", 1), ("~ b25_end_max = 43", 1),
                      ("~ b25_end_max = 45", 1), ("~ b25_end_max = 47", 1),
                      ("~ lw_cs = 26\n", 1), ("~ lw_cs = 27\n", 1),
                      ("~ lw_cs = 28\n", 1), ("~ lw_cs = 29\n", 1),
                      ("~ lw_end_max = 32\n", 1), ("~ lw_end_max = 34\n", 1),
                      ("~ lw_end_max = 36\n", 1), ("~ lw_end_max = 38\n", 1),
                      ("~ b25_rank_level = 5", 1), ("~ b25_rank_level = 6", 1),
                      ("~ b25_rank_level = 7", 1), ("~ b25_rank_level = 8", 1),
                      ("~ b25_rank_level = 9", 1)):
        if rules.count(pat) != want:
            errors.append(f"rules.ink {pat!r} x{rules.count(pat)} (want {want}x: completions parameterization)")
    # Stale-GWM clears BEFORE quota diverts in both pickers (B22 R1 lesson).
    _vet_disc_seg = rules[rules.find("- (vet_disc)"):rules.find("- (vet_disc_review)")]
    _clear_pos = _vet_disc_seg.find("clear stale GWM")
    _quota_pos = _vet_disc_seg.find("{ LIST_COUNT(grand_master) >= b25_disc_quota:")
    if not (0 <= _clear_pos < _quota_pos):
        errors.append("rules.ink veteran stale-GWM clear not before disc-quota divert (want clear first, R1 lesson)")
    _new_pick_seg = rules[rules.find("- (pick)"):rules.find("- (review)")]
    _clear_pos = _new_pick_seg.find("clear stale GWM")
    _quota_pos = _new_pick_seg.find("{ LIST_COUNT(grand_master) >= 5:")
    if not (0 <= _clear_pos < _quota_pos):
        errors.append("rules.ink New stale-GWM clear not before disc-quota divert (want clear first, R1 lesson)")
    # Veteran slice: clone residue, kit repick, banned grants absent.
    _vet_slice = rules[rules.find("=== veteran_character ==="):rules.find("=== new_character_new ===")]
    if _vet_slice.count("Rank Kai Grand Master Superior") != 4:
        errors.append(f"rules.ink veteran Superior prints {_vet_slice.count('Rank Kai Grand Master Superior')}x (want 4: picker/review/vet_review/vet_finish else-branches)")
    if _vet_slice.count("Rank Kai Grand Master Sentinel") != 4:
        errors.append(f"rules.ink veteran Sentinel prints {_vet_slice.count('Rank Kai Grand Master Sentinel')}x (want 4: picker/review/vet_review/vet_finish mid-branches)")
    if _vet_slice.count("Rank Kai Grand Master Defender") != 4:
        errors.append(f"rules.ink veteran Defender prints {_vet_slice.count('Rank Kai Grand Master Defender')}x (want 4: picker/review/vet_review/vet_finish Defender-branches)")
    if _vet_slice.count("Rank Kai Grand Master Guardian") != 4:
        errors.append(f"rules.ink veteran Guardian prints {_vet_slice.count('Rank Kai Grand Master Guardian')}x (want 4: picker/review/vet_review/vet_finish Guardian-branches)")
    if _vet_slice.count("~ b25_visited_duadon = 1") != 1:
        errors.append(f"rules.ink veteran-slice visited_duadon setters {_vet_slice.count('~ b25_visited_duadon = 1')}x (want 1: 4-completion choice)")
    if _vet_slice.count("~ b25_visited_duadon = 0") != 3:
        errors.append(f"rules.ink veteran-slice visited_duadon clears {_vet_slice.count('~ b25_visited_duadon = 0')}x (want 3: 1/2/3-completion choices)")
    for banned in ("Rank Sun Prince", "Rank Grand Crown", "choose 11 Grand Master",
                   "choose 5 items", "kit_picks",
                   "armoury_pick", "kai_gen", "special += Sommerswerd",
                   "~ b25_has_platinum_amulet = 1", "~ b25_has_moonstone = 1",
                   "~ b25_has_silver_bow = 1", "vet_sp_silverbow", "vet_pack_sabito",
                   "{ LIST_COUNT(b25_gwm) >= 9:", "~ b25_rank_level = 5",
                   "Lune", "lune", "Caeno", "caeno",
                   "[Lute (Backpack)]", "~ b25_has_lute = 1"):
        if banned in _vet_slice:
            errors.append(f"rules.ink veteran slice has {banned} (want none: clone residue / kit repick / banned grant)")
    # Wizard slice (creation header..EOF): no Lune-unit/predecessor
    # visited-city clone logic (B25 flag is b25_visited_duadon; the
    # clone b25_visited_bisutan VAR is inert parity, asserted below).
    _wiz_slice = rules[rules.find("// ---------- P3: character creation"):]
    for banned in ("Lune", "lune", "Caeno", "caeno", "visited_caeno",
                   "b25_gain_lune", "b25_pay_lune"):
        if banned in _wiz_slice:
            errors.append(f"rules.ink wizard slice has {banned} (want none: clone leftover)")
    # Moonstone: no setter anywhere in rules (carry-in excluded).
    # Platinum Amulet: no RULES setter (live B25 chunk record sect1).
    if "~ b25_has_moonstone = 1" in rules:
        errors.append("rules.ink sets Moonstone (want none: excluded carry-in, 0 B25 sects)")
    if "~ b25_has_platinum_amulet = 1" in rules:
        errors.append("rules.ink sets Platinum Amulet (want none: sect1 chunk record only, no wizard step)")
    # Inert clone visited VAR: declaration + wiz_reset only, 0 setters.
    if rules.count("b25_visited_bisutan") != 2:
        errors.append(f"rules.ink visited_bisutan mentions {rules.count('b25_visited_bisutan')}x (want 2: decl + wiz_reset inert parity, 0 setters/readers)")
    if "~ b25_visited_bisutan = 1" in rules:
        errors.append("rules.ink sets visited_bisutan (want none: inert parity superseded by b25_visited_duadon)")
    # New-path kit slice: equipmnt B25 order, Axe/Flute/Broadsword in,
    # Quarterstaff/Lute out of the KIT (Flute also vet-pack).
    _arm_slice = rules[rules.find("- (armoury_pick)"):rules.find("- (kai_pick)")]
    for need in ("~ add_weapon(Axe)", "~ add_weapon(Sword)",
                 "~ b25_has_quiver = 1", "~ b25_has_flute = 1",
                 "~ add_weapon(Dagger)", "~ b25_has_bow = 1",
                 "~ add_meals(2)", "~ b25_has_rope = 1", "~ add_laumspur(1)",
                 "~ add_weapon(Broadsword)"):
        if need not in _arm_slice:
            errors.append(f"rules.ink armoury_pick missing kit pick {need}")
    _apos = _arm_slice.find("~ add_weapon(Axe)")
    _fpos = _arm_slice.find("~ b25_has_flute = 1")
    _bpos = _arm_slice.find("~ add_weapon(Broadsword)")
    if not (0 <= _apos < _fpos < _bpos):
        errors.append("rules.ink kit order Axe<Flute<Broadsword (equipmnt order)")
    if "Quarterstaff" in _arm_slice:
        errors.append("rules.ink kit offers Quarterstaff (want none: Quarterstaff out of B25 kit)")
    if "~ b25_has_lute = 1" in _arm_slice or "[Lute" in _arm_slice:
        errors.append("rules.ink kit grants Lute (want none: Lute out of B25 kit, Flute in)")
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
    # Reset audit: every rules VAR b25_* / grand_master / retained is
    # assigned in b25_reset_gear or b25_wiz_reset (kai/deliverance/etc
    # flags included; lw_cs/lw_end/gold are caller-set at entry).
    _rg = rules[rules.find("=== function b25_reset_gear() ==="):rules.find("// ---------- WIZ: picker helpers")]
    _reset_vars = set(re.findall(r"VAR (\w+)", rules))
    for _v in sorted(_reset_vars):
        if _v.startswith("b25_") or _v in ("grand_master", "retained"):
            if ("~ %s =" % _v) not in _rg:
                errors.append(f"rules.ink VAR {_v} not reset in b25_reset_gear/b25_wiz_reset (want full coverage)")
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    meal_knots = sorted(s for s, k in tables.items() if "b25_require_meal()" in k)
    if meal_knots != MEAL_GH:
        errors.append(f"forced-meal knots {meal_knots} (want {MEAL_GH})")
    for sid in MEAL_GH:
        k = tables.get(sid, "")
        loud = "**Hunted a meal (Grand Huntmastery). (END: {lw_end})**"
        plain = "**Hunted a meal (Grand Huntmastery).**"
        for need in ("b25_require_meal()", "ate%d == 2" % sid, loud,
                     "Ate 1 Meal. Meals: {meals}.",
                     "Starved. Lost {b25_last_starve} END. (END: {lw_end})",
                     "// P3: meal Grand Huntmastery hunt-first"):
            if need not in k:
                errors.append(f"sect{sid} P3 meal pattern missing ({need})")
        if plain in k and loud not in k:
            errors.append(f"sect{sid} P2 basic hunted print remains (want loud END print)")
    # Forced no-exemption variants kept: no hunted branch, no P3 patch.
    for sid in MEAL_FORCED:
        k = tables.get(sid, "")
        for need in ("b25_require_meal_forced()", "ate%d == 1" % sid, "ate%d == 0" % sid):
            if need not in k:
                errors.append(f"sect{sid} forced-meal pattern missing ({need}; keep P2 variant)")
        if "ate%d == 2" % sid in k or "Hunted a meal" in k:
            errors.append(f"sect{sid} has hunted branch (want none: no-exemption variant kept, P2)")
    # Duadon gates: gated legs in the 5 sects (P2-coded), flag is
    # wizard-set only (0 chunk setters); asterisk lifecycle in chunks
    # (sect49 set x1, clears x4) with no rules-side setter (above).
    for sid in DUADON_SECTS:
        if "{b25_visited_duadon == 1}" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Duadon gate missing (want gated ->255 leg on b25_visited_duadon, P2)")
    _allk_pre = "".join(tables.values())
    if "~ b25_visited_duadon = 1" in _allk_pre:
        errors.append("chunk sets visited_duadon (want none: wizard-set only, 4-completion path)")
    if _allk_pre.count("~ b25_kai_weapon_asterisk = 1") != 1:
        errors.append(f"chunk asterisk setters {_allk_pre.count('~ b25_kai_weapon_asterisk = 1')}x (want 1: sect49 P2)")
    if _allk_pre.count("~ b25_kai_weapon_asterisk = 0") != 4:
        errors.append(f"chunk asterisk clears {_allk_pre.count('~ b25_kai_weapon_asterisk = 0')}x (want 4: sects341/294/132/229 P2)")
    # Moonstone: no setter in chunks either (0 B25 sects anywhere).
    if any("~ b25_has_moonstone = 1" in k for k in tables.values()):
        errors.append("chunk sets Moonstone (want none: no B25 setter anywhere)")
    if any("caeno" in k.lower() for k in tables.values()):
        errors.append("chunk has predecessor visited-city clone leg (want none: 0 B25 source legs)")
    if any("~ b25_visited_bisutan = 1" in k or "b25_visited_bisutan ==" in k for k in tables.values()):
        errors.append("chunk reads/sets visited_bisutan (want none: inert parity VAR, Duadon gates use b25_visited_duadon)")
    # Veteran specials: builder setter x1 in rules, x0 in chunks.
    _allk = "".join(tables.values())
    for var in VET_SPECIALS:
        if rules.count("~ %s = 1" % var) != 1:
            errors.append(f"rules.ink {var} setter x{rules.count('~ %s = 1' % var)} (want 1: veteran builder only)")
        if ("~ %s = 1" % var) in _allk:
            errors.append(f"chunk sets veteran special {var} (want none: declaration-only toggles in B25)")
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
    _ntick = _allk.count("~ b25_curing_tick(0)")
    print(f"p3: healing(0)={_h0} healing(1)={_h1} curing-ticks={_ntick} (want 311/39/311)")
    if (_h0, _h1) != (311, 39):
        errors.append(f"healing census {_h0}/{_h1} (want 311/39)")
    if _ntick != 311:
        errors.append(f"curing ticks {_ntick}x (want 311)")
    for sid, k in tables.items():
        _want_tick = 1 if "~ end_section_healing(0)" in k else 0
        if k.count("~ b25_curing_tick(0)") != _want_tick:
            errors.append(f"sect{sid} curing ticks {k.count('~ b25_curing_tick(0)')}x (want {_want_tick}x: healing(0) knots only)")
    for sid, k in tables.items():
        if ("~ end_section_healing(0)" in k and "~ end_section_healing(1)" in k):
            errors.append(f"sect{sid} has both healing(0) and healing(1) (want disjoint)")
        if "b25_offer_laumspur" in k or "drink_b25_laumspur" in k:
            errors.append(f"sect{sid} has Laumspur knot offer (want none: wiring is combat win exits in rules.ink)")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p3: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (B25 defers combat specials to P5): in-pipeline
    # p3 sees the 19 deferred, a final-chunk standalone rerun sees 0.
    _deferred = {"immunity": 7, "temp-mods": 5, "evade-rounds": 7}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"TODO remaining {dict(sorted(counts.items()))} (want only P5-deferred immunity7/temp-mods5/evade-rounds7, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
