#!/usr/bin/env python3
"""P3 wizard validation + meal/Curing upgrades + sect24/78 gates for
Book 22 draft (idempotent, stdlib only).

Re-derived for B22 from B22 source (Dec 11; see decisions.log p3-*/wiz-*).
B20 P3 method mirrored (veteran wizard census, meal hunted prints loud,
generic Curing pass, sect gate asserts); every sect number/amount below
is B22-censused, never copied from B20/B21. The B21-clone placeholder
ops (12-meal list, RNT-15 sects 46/51/.../345) are NOT B22 coding and
are removed: B22 RNT was fully coded at P2 (expect 38/38), and the B22
forced-meal census is the 8 sects below. The wizard block itself is
rules.ink-side (re-derived at P3 from B22 frontmatter XHTML
gamerulz/discplnz/equipmnt/kainame/levels/imprvdsc -- see decisions.log
wiz-*); this pass patches the 8 meal sects + sects24/78 gates, wires
the capped Curing tick, and fail-loud validates the rules-side census
(New Senior quotas, Veteran Superior steppers/quotas/carry chain,
improved-discipline flags-only, full VAR reset audit).

Meals (B22 census p2-meals, held + re-censused at P3): exactly 8 forced
GrandHuntmastery-exempt sects 4/38/93/101/102/171/205/244 (source: eat
a Meal or lose 3 ENDURANCE unless Grand Huntmastery), all coded P2 via
b22_require_meal with the identical raw template (hunt -> eat 1 Meal ->
starve -3, actual starve delta); hunted print upgraded loud here (B19/
B20 P3 form). Meal-gain sects153/220 + Meal-buy sect114 were coded at
P2 (no print upgrade due; 0 gain-by-eating sects per p2-meals).

Sect gates wired here (P2-deferred veteran/rank wiring):
- sect24: Assimilance leg ->234 gated to Assimilance + Superior rank
  (veteran-only; New Senior quota 5 never reaches count>=6); Grand
  Nexus leg ->302 gated to GrandNexus; decline leg ->130 kept open.
  Dest sect234 uses the improved Assimilance noise in prose -- flagged
  contradiction vs the flags-only default (decisions wiz-improved);
  no extra mechanical effect is coded (P2 return code stands).
- sect78: Bisutan leg ->322 gated to b22_visited_bisutan (set only by
  the veteran builder; Book 21 visits Bisutan); Not leg ->43 open.
Sect265/209 discipline legs stay open (non-TODO discipline audit is
P5-owned per p2-deferred; wizard state is exposed for it).

Curing (P3): discplnz Curing entry restores 1 END per section with no
combat, capped at 10 END per adventure. rules.ink b22_curing_tick(0)
carries the b22_curing_used accumulator cap; this pass wires it on
every end_section_healing(0) knot (generic pass, B19/B20 mechanism).
Census on generated chunks: end_section_healing(0) 325 / (1) 25,
disjoint per knot, every knot has exactly one.

Healers otherwise: Laumspur is a kit/carry item here (+4 END after
combat; drink_b22_laumspur/offer machinery already in rules.ink,
tunnelled x2 from the plain+temp combat clones) -- validated, not
added. Alether drink hook stays P5 (p2-shops).

Wizard (rules.ink-side, re-derived at P3): New Senior CS RNT+25 /
END RNT+30 / Gold RNT+20 (cap 50), Kai name generate-or-create stage
(kainame Tables A/B), exactly 5 of 16 GM disciplines (12 prior pool +
Astrology/Herbmastery/Elementalism/Bardsmanship; new-discipline gate
toggles synced by b22_sync_new_discs), GWM exactly 1 mastery, kit
exactly 5 of 10 in equipmnt order Quarterstaff/Bow/Quiver-6/Flute/
Dagger/Sword/2 Meals/Rope/Laumspur/Axe (only two may be Weapons, Bow
counts via b22_wiz_weapons_total), Kai Weapon 1-of-10 or RNT-generate
(+5 base; situational named triggers are P5). Veteran Superior (Book
21 completer, manual reconstruction -- no cross-book save import in
this engine): CS stepper 26-35 / END stepper 32-41 (Book 21 ranges
25-34/30-39 folded with +1 CS / +2 END excess), carried Gold stepper
0-50 + fresh pouch roll RNT+20 once cap 50, 6 GM disciplines (5
carried + 1 new pick), GWM 2 when held, carried Kai Weapon picker,
Weapons <=2 + Bow/Quiver, pocket Specials Yes/No, Pack Rope/Flute/
Laumspur-1-dose/Meals. NO kit repick, NO Sommerswerd/Platinum steps
(B21 reset). Superior improved disciplines recorded as flags only
(imprvdsc Superior list; sect234 flagged above). Moonstone is forced
at sect1 (P2), never granted by either wizard path, and is excluded
from carry-out to Book 23 (delivered sect350).

Requires book22/rules.ink P3 wizard block (choose_path +
veteran_character + new_character_new, b22_wiz_reset incl.
b22_reset_gear + b22_sync_new_discs + capped b22_curing_tick) before
inklecate. Bare **bold**; fix_bold_cond guards later.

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
BOOK22 = HERE.parent
FULL = BOOK22 / "build" / "full"
CHUNKS = book_paths(BOOK22).chunks
RULES = BOOK22 / "rules.ink"

MARKER = "// P3:"

# Meal census: 8 forced GH-exempt sects (p2-meals, identical template).
MEAL_GH = [4, 38, 93, 101, 102, 171, 205, 244]


def _meal_gh_p3(sid):
    hunted_old = '    {""}**Hunted a meal (Grand Huntmastery).**\n'
    hunted_new = '    {""}**Hunted a meal (Grand Huntmastery). (END: {lw_end})**\n'
    old_temp = "~ temp ate%d = b22_require_meal()\n" % sid
    new_temp = ("// P3: meal Grand Huntmastery hunt-first loud END "
                "(raw template; plain 0, GHGN 0; B22 P3 upgrade, exits kept)\n"
                + old_temp)
    return [("str", old_temp, new_temp), ("str", hunted_old, hunted_new)]


PATCHES = {}
for sid in MEAL_GH:
    PATCHES[sid] = _meal_gh_p3(sid)

# --- Sect24 rank/discipline gates (P2-deferred veteran wiring) -------------
PATCHES[24] = [
    ("str",
     "+ [Assimilance and have attained the rank of Kai Grand Master Superior.] **Assimilance and have attained the rank of Kai Grand Master Superior.** -> sect234\n",
     "// P3: Superior-rank Assimilance leg gated (veteran Superior + Assimilance only; dest sect234 improved-Assimilance noise is prose, no extra effect coded)\n"
     "+ {b22_has_gm(Assimilance) == 1 and b22_is_superior() == 1} [Assimilance and have attained the rank of Kai Grand Master Superior.] **Assimilance and have attained the rank of Kai Grand Master Superior.** -> sect234\n"),
    ("str",
     "+ [Use it.] **Use it.** -> sect302\n",
     "+ {b22_has_gm(GrandNexus) == 1} [Use it.] **Use it.** -> sect302\n"),
]

# --- Sect78 Bisutan leg (veteran-only previous-adventure visit) ------------
PATCHES[78] = [
    ("str",
     "// P2: FP no txn (gold word is the night guards' gold armour description; Bisutan visited/not legs kept open (veteran carry-over wiring is P3 wizard scope, not coded here))\n",
     "// P2: FP no txn (gold word is the night guards' gold armour description)\n"
     "// P3: Bisutan visited leg gated to veteran builder below (Book 21 visit)\n"),
    ("str",
     "+ [Ever visited the city of Bisutan in a previous Lone Wolf New Order adventure.] **Ever visited the city of Bisutan in a previous Lone Wolf New Order adventure.** -> sect322\n",
     "+ {b22_visited_bisutan == 1} [Ever visited the city of Bisutan in a previous Lone Wolf New Order adventure.] **Ever visited the city of Bisutan in a previous Lone Wolf New Order adventure.** -> sect322\n"),
]

# Parity-dead item toggles (0 B22 hits/gains/gates/setters in chunks or
# wizard after P3; declared in rules for clone parity, reset in
# b22_reset_gear, NEVER set): B22 census Dec 11 -- live B22 toggles
# (P2 takes/shops, kit Rope/Flute/Quiver/Bow, veteran-carried
# Temujun/IronSkull/Siyen/Kutyan) excluded. Silver Bow/Sommerswerd/
# Platinum wizard steps absent (B21 reset; 0 B21 setters for the
# pocket clone set beyond the 4 veteran-mapped specials).
PARITY_DEAD = [
    "b22_has_black_clasp", "b22_has_blue_diamond", "b22_has_boar_whip",
    "b22_has_breastplate", "b22_has_bronze_disc", "b22_has_candles",
    "b22_has_chalk_ball", "b22_has_coil_rope", "b22_has_copper_cup",
    "b22_has_crystal_tiara", "b22_has_dessi", "b22_has_flask_of_aquas",
    "b22_has_gallowbrush", "b22_has_gold_cup", "b22_has_green_gem",
    "b22_has_helmet", "b22_has_helshezag", "b22_has_hourglass",
    "b22_has_iron_disc", "b22_has_jewelled_mace", "b22_has_kagonite",
    "b22_has_korlinium", "b22_has_kunae_ring", "b22_has_lantern",
    "b22_has_lyre", "b22_has_map_palmyrion", "b22_has_matho_potion",
    "b22_has_military_pass", "b22_has_muntaag_honey", "b22_has_mustow",
    "b22_has_naphtha_bomb", "b22_has_nzapok_amulet", "b22_has_oede",
    "b22_has_onyx_key", "b22_has_platinum_amulet", "b22_has_platinum_ingot",
    "b22_has_power_spike", "b22_has_ruby_ring", "b22_has_sabito",
    "b22_has_scarab_wingless_dragon", "b22_has_scented_oil",
    "b22_has_sebaris", "b22_has_shamath_potion", "b22_has_silver_bow",
    "b22_has_silver_bracers", "b22_has_silver_seal", "b22_has_skarn_ska",
    "b22_has_slippers", "b22_has_small_sack", "b22_has_stone_bowl",
    "b22_has_sun_crystal", "b22_has_talisman_of_ishir",
    "b22_has_tinderbox", "b22_has_tobacco", "b22_has_tome_of_darkness",
    "b22_has_vashna", "b22_has_wolfs_bane_amulet",
]

IMP_VARS = ["b22_imp_animal_mastery", "b22_imp_assimilance",
            "b22_imp_astrology", "b22_imp_herbmastery",
            "b22_imp_elementalism", "b22_imp_bardsmanship"]


def generic_curing_pass(errors):
    # P3: Curing +1 per non-combat section, capped 10/adventure
    # (B19/B20 generic mechanism; B22 cap via b22_curing_used in the
    # tick fn). Every end_section_healing(0) knot gets
    # b22_curing_tick(0) after it; combat knots use healing(1) and are
    # disjoint (asserted in main). A combat call inside a healing(0)
    # knot FAILS LOUD instead (no duel analogue in B22).
    # Idempotent: knots already carrying the tick are skipped.
    gen_curing = []
    for fname in CHUNKS:
        pth = FULL / fname
        text = read_text(pth)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        for sid, _s, _e in spans:
            k = knots[sid]
            if "~ end_section_healing(0)" in k and "b22_curing_tick" not in k:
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
                    "~ end_section_healing(0)\n// P3: Curing +1/section non-combat (cap 10/adventure)\n~ b22_curing_tick(0)", 1)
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
                              draft_hint="run draft.py --book 22 first (then enrich_p1, enrich_p2)")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    report_missing(PATCHES, set(patched) | set(skipped), errors)
    print(f"p3: patched={sorted(patched)} skipped={sorted(skipped)}")
    gen_curing = generic_curing_pass(errors)
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b22_is_senior", "function b22_is_superior",
                 "{ LIST_COUNT(grand_master) == 5:", "{ LIST_COUNT(grand_master) >= 6:",
                 "function b22_require_meal", "function b22_curing_tick",
                 "{ b22_curing_used >= 10:", "~ b22_curing_used = b22_curing_used + 1",
                 "~ b22_curing_used = 0", "function drink_b22_laumspur",
                 "=== b22_offer_laumspur ===", "function b22_wiz_reset",
                 "function b22_reset_gear", "function b22_sync_new_discs",
                 "=== choose_path ===", "=== veteran_character ===",
                 "=== new_character_new ===", "~ b22_tagazin_margin = 0",
                 # Senior creation rolls (entry + reroll, assign-over)
                 "roll_rnt() + 25", "roll_rnt() + 30", "roll_rnt() + 20",
                 # New 5-of-16 GM quota + new-discipline sync setters
                 "{ LIST_COUNT(grand_master) >= 5:", "Choose 5 Grand Master Disciplines",
                 "{5 - LIST_COUNT(grand_master)}", "Picked 5:",
                 "b22_gm_can_undo(5)", "b22_learn_gm(Astrology)",
                 "b22_learn_gm(Herbmastery)", "b22_learn_gm(Elementalism)",
                 "b22_learn_gm(Bardsmanship)", "~ b22_has_astrology = 1",
                 "~ b22_has_herbmastery = 1", "~ b22_has_elementalism = 1",
                 "~ b22_has_bardsmanship = 1",
                 # New GWM Senior quota 1
                 "{ LIST_COUNT(b22_gwm) >= 1:", "choose 1 weapon (Senior mastery)",
                 "{1 - LIST_COUNT(b22_gwm)}", "Grand Weaponmastery 1:",
                 # New kit 5-of-10, max 2 Weapons
                 "kit_picks >= 5", "choose 5 items, only two of which may be Weapons",
                 "({5 - kit_picks} left)",
                 # Kai Weapon picker + random gen + CS modifier (both paths pick)
                 '~ b22_kai_weapon = "Spawnsmite"', '~ b22_kai_weapon = "Alema"',
                 '~ b22_kai_weapon = "Magnara"', '~ b22_kai_weapon = "Sunstrike"',
                 '~ b22_kai_weapon = "Kaistar"', '~ b22_kai_weapon = "Valiance"',
                 '~ b22_kai_weapon = "Ulnarias"', '~ b22_kai_weapon = "Raumas"',
                 '~ b22_kai_weapon = "Illuminatus"', '~ b22_kai_weapon = "Firefall"',
                 "~ temp kai_rnt = roll_rnt()", '~ b22_kai_weapon_type = "Broadsword"',
                 'b22_kai_weapon != "" and b22_force_unarmed == 0',
                 "Carried Kai Weapon:",
                 # Kai name generate stage (kainame Tables A/B)
                 '~ b22_kai_name = "Swift"', '~ b22_kai_name = b22_kai_name + "Blade"',
                 '~ b22_kai_name = b22_kai_name + "Shield"',
                 # Veteran Superior quotas/steppers (n=1 excess fold)
                 "(26-35)", "(32-41)", "choose 6 Grand Master Disciplines",
                 "{6 - LIST_COUNT(grand_master)}", "Picked 6:",
                 "b22_gm_can_undo(6)", "{ LIST_COUNT(b22_gwm) >= 2:",
                 "choose 2 weapons", "{2 - LIST_COUNT(b22_gwm)}",
                 "Grand Weaponmastery 2:", "b22_gwm_can_undo(2)",
                 "~ lw_cs = 26\n", "~ lw_end_max = 32\n", "~ lw_end = 32\n",
                 "~ b22_pouch_rolled = 1", "~ b22_visited_bisutan = 1",
                 # Veteran carry chain setters
                 "~ b22_has_temujun_ring = 1", "~ b22_has_iron_skull = 1",
                 "~ b22_has_siyen_crown = 1", "~ b22_has_kutyan_emerald = 1",
                 "- (vet_pack_rope)", "- (vet_pack_flute)",
                 "- (vet_pack_laumspur)", "- (vet_meals)",
                 # Wizard sync: flute, bow, quiver/arrows, deliverance reset
                 "~ b22_has_flute = 1", "~ b22_has_bow = 1",
                 "~ b22_has_quiver = 1", "~ b22_arrows = 6",
                 "~ b22_deliverance_used = 0"):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 wizard block first")
    if rules.count("~ pack_cap = 10") < 2:
        errors.append("rules.ink pack_cap=10 sites <2 (want dispatcher + wiz_reset, both paths pre-offer)")
    if rules.count("Rank Kai Grand Master Senior") != 5:
        errors.append(f"rules.ink Rank Senior prints {rules.count('Rank Kai Grand Master Senior')}x (want 5)")
    if rules.count("-> b22_offer_laumspur ->") != 2:
        errors.append(f"rules.ink laumspur win-exit offers {rules.count('-> b22_offer_laumspur ->')}x (want 2: plain + temp combat clones)")
    if rules.count("roll_rnt() + 25") != 2 or rules.count("roll_rnt() + 30") != 2:
        errors.append("rules.ink Senior roll sites !=2/2 (want entry+reroll assign-over)")
    if rules.count("roll_rnt() + 20") != 3:
        errors.append(f"rules.ink roll+20 sites {rules.count('roll_rnt() + 20')}x (want 3: entry+reroll+veteran pouch)")
    # Veteran slice: B20-clone residue, kit repick, banned grants absent.
    _vet_slice = rules[rules.find("=== veteran_character ==="):rules.find("=== new_character_new ===")]
    if _vet_slice.count("Rank Kai Grand Master Superior") != 4:
        errors.append(f"rules.ink veteran Superior prints {_vet_slice.count('Rank Kai Grand Master Superior')}x (want 4)")
    for banned in ("Rank Sun Prince", "Rank Grand Crown", "choose 11 Grand Master",
                   "choose 5 items", "kit_picks", "armoury_pick", "kai_gen",
                   "special += Sommerswerd", "~ b22_has_platinum_amulet = 1",
                   "~ b22_has_moonstone = 1", "~ b22_has_silver_bow = 1",
                   "vet_sp_silverbow", "vet_pack_sabito", "~ lw_cs = 32\n",
                   "~ lw_end_max = 44\n", "{ LIST_COUNT(b22_gwm) >= 9:"):
        if banned in _vet_slice:
            errors.append(f"rules.ink veteran slice has {banned} (want none: clone residue / kit repick / banned grant)")
    # Moonstone/Platinum: no wizard setter anywhere in rules (sect1 chunk
    # forced record is the sole Moonstone setter; carry-out excluded).
    if "~ b22_has_moonstone = 1" in rules:
        errors.append("rules.ink sets Moonstone (want none: sect1 forced record only)")
    if "~ b22_has_platinum_amulet = 1" in rules:
        errors.append("rules.ink sets Platinum Amulet (want none: 0 B22 setters, no wizard step)")
    # New-path kit slice: equipmnt order, Flute in / Broadsword-as-kit out.
    _new_slice = rules[rules.find("=== new_character_new ==="):]
    for need in ("~ add_weapon(Quarterstaff)", "~ b22_has_bow = 1",
                 "~ b22_has_quiver = 1", "~ b22_has_flute = 1",
                 "~ add_weapon(Dagger)", "~ add_weapon(Sword)",
                 "~ add_meals(2)", "~ b22_has_rope = 1", "~ add_laumspur(1)",
                 "~ add_weapon(Axe)"):
        if need not in _new_slice:
            errors.append(f"rules.ink new_character_new missing kit pick {need}")
    _qpos = _new_slice.find("~ add_weapon(Quarterstaff)")
    _fpos = _new_slice.find("~ b22_has_flute = 1")
    _apos = _new_slice.find("~ add_weapon(Axe)")
    if not (0 <= _qpos < _fpos < _apos):
        errors.append("rules.ink kit order Quarterstaff<Flute<Axe (equipmnt order)")
    if "~ add_weapon(Broadsword)" in _new_slice:
        errors.append("rules.ink new kit grants Broadsword (want none: Broadsword out of B22 kit)")
    # Improved flags-only: each flag mentioned exactly 5x in rules
    # (decl, wiz_reset, sync set1, sync set0, veteran finish print),
    # 0x in chunks, 0x in the combat region (no mechanical readers).
    _combat_region = rules[rules.find("=== combat(name"):rules.find("// ---------- P3: character creation")]
    for _v in IMP_VARS:
        if rules.count(_v) != 5:
            errors.append(f"rules.ink {_v} mentions {rules.count(_v)}x (want 5: decl/reset/syncx2/print, flags-only)")
        if _v in _combat_region:
            errors.append(f"rules.ink combat region reads {_v} (want none: flags-only)")
        if ("~ %s = 1" % _v) not in rules:
            errors.append(f"rules.ink {_v} never set by sync (want veteran+discipline flag)")
    # Reset audit: every rules VAR b22_* / grand_master / retained is
    # assigned in b22_reset_gear or b22_wiz_reset (kai/deliverance/etc
    # flags included; lw_cs/lw_end/gold are caller-set at entry).
    _rg = rules[rules.find("=== function b22_reset_gear() ==="):rules.find("// ---------- WIZ: picker helpers")]
    _reset_vars = set(re.findall(r"VAR (\w+)", rules))
    for _v in sorted(_reset_vars):
        if _v.startswith("b22_") or _v in ("grand_master", "retained"):
            if ("~ %s =" % _v) not in _rg:
                errors.append(f"rules.ink VAR {_v} not reset in b22_reset_gear/b22_wiz_reset (want full coverage)")
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    meal_knots = sorted(s for s, k in tables.items() if "b22_require_meal()" in k)
    if meal_knots != MEAL_GH:
        errors.append(f"forced-meal knots {meal_knots} (want {MEAL_GH})")
    for sid in MEAL_GH:
        k = tables.get(sid, "")
        loud = "**Hunted a meal (Grand Huntmastery). (END: {lw_end})**"
        plain = "**Hunted a meal (Grand Huntmastery).**"
        for need in ("b22_require_meal()", "ate%d == 2" % sid, loud,
                     "Ate 1 Meal. Meals: {meals}.",
                     "Starved. Lost {b22_last_starve} END. (END: {lw_end})",
                     "// P3: meal Grand Huntmastery hunt-first"):
            if need not in k:
                errors.append(f"sect{sid} P3 meal pattern missing ({need})")
        if plain in k and loud not in k:
            errors.append(f"sect{sid} P2 basic hunted print remains (want loud END print)")
    # Sect24/78 gates LIVE at P3 (open legs kept honest).
    _k24 = tables.get(24, "")
    for need in ("{b22_has_gm(Assimilance) == 1 and b22_is_superior() == 1}",
                 "{b22_has_gm(GrandNexus) == 1}", "-> sect234", "-> sect302",
                 "+ [Have yet to attain the required level of Kai Mastery, or choose not to use.] **Have yet to attain the required level of Kai Mastery, or choose not to use.** -> sect130",
                 "// P3: Superior-rank Assimilance leg gated"):
        if need not in _k24:
            errors.append(f"sect24 P3 gate pattern missing ({need})")
    _k78 = tables.get(78, "")
    for need in ("{b22_visited_bisutan == 1}", "-> sect322",
                 "// P3: Bisutan visited leg gated"):
        if need not in _k78:
            errors.append(f"sect78 P3 gate pattern missing ({need})")
    # R1: complement label renamed at P5 (stage-tolerant: pre-P5 "Not." / post-P5 long form).
    if ("+ [Not.] **Not.** -> sect43" not in _k78
            and "+ [Have not visited Bisutan, or choose not to go there.] **Have not visited Bisutan, or choose not to go there.** -> sect43" not in _k78):
        errors.append("sect78 P3 gate pattern missing (complement label, pre/post R1 rename)")
    # Moonstone: sole setter is the sect1 forced record; no wizard grant.
    _moon_setters = sorted(s for s, k in tables.items()
                           if "~ b22_has_moonstone = 1" in k)
    if _moon_setters != [1]:
        errors.append(f"Moonstone setters { _moon_setters} (want [1] sect1 forced record only)")
    # Parity-dead toggles: never set in chunks or rules.
    _allk = "".join(tables.values())
    for var in PARITY_DEAD:
        if ("~ %s = 1" % var) in rules or ("~ %s = 1" % var) in _allk:
            errors.append(f"parity-dead toggle {var} is settable (want no setter in rules/chunks)")
    if "vet_sp_silverbow" in rules or "vet_pack_sabito" in rules:
        errors.append("rules.ink has removed parity offer knot (want none)")
    # Healing/Curing census: healing(0)/healing(1) disjoint, tick x1 on
    # every healing(0) knot, x0 on healing(1) knots.
    _h0 = sum(k.count("~ end_section_healing(0)") for k in tables.values())
    _h1 = sum(k.count("~ end_section_healing(1)") for k in tables.values())
    _ntick = _allk.count("~ b22_curing_tick(0)")
    print(f"p3: healing(0)={_h0} healing(1)={_h1} curing-ticks={_ntick} (want 325/25/325)")
    if (_h0, _h1) != (325, 25):
        errors.append(f"healing census {_h0}/{_h1} (want 325/25)")
    if _ntick != 325:
        errors.append(f"curing ticks {_ntick}x (want 325)")
    for sid, k in tables.items():
        _want_tick = 1 if "~ end_section_healing(0)" in k else 0
        if k.count("~ b22_curing_tick(0)") != _want_tick:
            errors.append(f"sect{sid} curing ticks {k.count('~ b22_curing_tick(0)')}x (want {_want_tick}x: healing(0) knots only)")
    for sid, k in tables.items():
        if ("~ end_section_healing(0)" in k and "~ end_section_healing(1)" in k):
            errors.append(f"sect{sid} has both healing(0) and healing(1) (want disjoint)")
        if "b22_offer_laumspur" in k or "drink_b22_laumspur" in k:
            errors.append(f"sect{sid} has Laumspur knot offer (want none: wiring is combat win exits in rules.ink)")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p3: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (B22 defers immunity/temp-mods to P5): in-pipeline
    # p3 sees the 13 deferred, a final-chunk standalone rerun sees 0.
    _deferred = {"immunity": 7, "temp-mods": 6}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"TODO remaining {dict(sorted(counts.items()))} (want only P5-deferred immunity7/temp-mods6, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
