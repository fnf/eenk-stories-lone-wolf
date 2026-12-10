#!/usr/bin/env python3
"""P3 wizards validation + meal print upgrades for Book 20 draft
(idempotent, stdlib only).

Re-derived for B20 from B20 source (Dec 10; see decisions.log p3-*/wiz-*).
B19 P3 method mirrored (meal hunted prints loud, fail-loud rules census
of the wizard block); every sect number/amount below is B20-censused,
never copied from B19. The wizard block itself is rules.ink-side
(re-derived at P3 from B20 frontmatter XHTML gamerulz/equipmnt/discplnz/
levels/imprvdsc -- see decisions.log wiz-*); this pass patches only the
5 meal sects and fail-loud validates the rules-side census (Sun Prince
11/GWM 9 quotas, undo slots 11/9, CS/END 32-41/44-53 steppers, kit
4-of-10 with Quarterstaff AND Broadsword in, NO Platinum wizard step,
carry-over steps, laumspur tunnels, full VAR reset audit).

Meals (B20 census p2-meals, held at P3): exactly 5 genuine meal
transactions, all forced GH-exempt sects 88/95/158/196/204 (source:
eat a Meal or lose 3 ENDURANCE unless Grand Huntmastery), all coded
P2 via b20_require_meal with the identical raw template
(hunt -> eat 1 Meal -> starve -3, actual starve delta); hunted print
upgraded loud here (B19 P3 form). 0 meal-gain sects in B20 (no
may-record-Meals sentences censused). Re-census at P3: word-boundary
Meal/eat hits in source sects are exactly these 5; no other meal,
hunt-for-food or eat sect exists to include (food word 0 sects).
Eaten/starved prints were already loud at P2; variants are hunted
fresh kill (return 2, no Meal eaten) vs carried Meal eaten (1) vs
starvation (0, actual delta in b20_last_starve, dead-guarded).
Grand Huntmastery+GrandNexus and plain forced-eat variants are
0-census in B20 -> no plain/GHGN helper cloned (B19 P3 precedent).

Healer censuses (frontmatter + 350 sects, Dec 10):
- Laumspur: equipmnt kit item (+4 END after combat, 1 dose). Grant/
  drink/offer machinery sits in rules.ink (New kit pick + Vet backpack
  step, drink_b20_laumspur + b20_offer_laumspur tunnelled from the
  combat clones' win exits x2 incl. combat_temp); validated here, not
  added or re-tunnelled at P3. No in-book Laumspur gains censused.
- Curing tick: WIRED at R1 (generic_curing_pass below; supersedes
  the P3 dormancy, decisions.log p3-curing -> r1-curing, B17/B18/B19
  R1 precedent). Every end_section_healing(0) knot gets
  b20_curing_tick(0) after it x324 (B20 has no healing(0) fought
  knot -- no duel analogue; all 26 combat knots are healing(1),
  disjoint asserted). Census on generated chunks:
  end_section_healing(0) 324 occurrences / (1) 26, disjoint per knot.
- Alether/Wine: no machinery cloned (0-census at P2; toolkit
  alether_active stays inert parity, reset in b20_wiz_reset).

Wizard (rules.ink-side, re-derived at P3): New CS RNT+25 / END RNT+30
/ Gold RNT+20, exactly 4 of 12 GM disciplines (Kai Grand Defender),
GWM 2, kit exactly 4 of 10 in equipmnt order Quarterstaff/Broadsword/
Bow/Quiver-6/Dagger/Sword/2-Meals/Rope/Laumspur/Axe (Quarterstaff
returns AND Broadsword stays -- B20 delta vs B19 4-of-9); caps Weapons
2 (incl. Bow)/Pack 10/Special 12/Gold 50/Quiver 6. Veteran FIXED n=7
instantiation (NO completed-books stepper UI; B14-B19 fixed-n
precedent scaled, any-N player-picked per parent ruling): Sun Prince
any-11-of-12, CS 32-41 / END 44-53 (= New base + 7 x (+1 CS/+2 END)),
GWM any-9-of-10, carried Gold stepper + pouch RNT+20 once.
b20_is_sun_prince() (count>=11, P0 stub) is LIVE at P3 via the Veteran
11-pick (New picks 4 never); section-level Sun Prince tier gates
remain P5. Kai-surge/Mindblast exclusivity is a combat-USE rule
enforced in b20_bonus_psychic (Mindblast = lesser use of KaiSurge,
no LIST token), not a picker exclusion.
Parity disposition: B19-live toggles with 0 B20 hits/setters
(naphtha/iron_disc/ruby_ring/gold_cup/black_clasp/bronze_disc/
wolfs_bane/platinum_ingot) join the clone parity-dead set (never set
in chunks or wizard); gamerulz-10 carry-over toggles stay Vet
wizard-settable by source list (incl. inert ones), but Platinum
Amulet has NO wizard step at B20 (parent ruling, superseding B19:
in-book-only, reset 0). No Sabito/Oede/Matho wizard offers (0 B20
hits/uses, parity-dead). Gold wizard logic is LIVE here (B20 Gold is
live currency: pouch roll + carried stepper, syncs add_gold/pay_gold).

Requires book20/rules.ink P3 wizard block (b20_wiz_reset incl.
b20_reset_gear + undo11/gwm_undo9 slots, choose_path/
veteran_character/new_character_new, vet_pack_rope/laumspur steps)
before inklecate. Bare **bold**; fix_bold_cond guards later.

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
BOOK20 = HERE.parent
FULL = BOOK20 / "build" / "full"
CHUNKS = book_paths(BOOK20).chunks
RULES = BOOK20 / "rules.ink"

MARKER = "// P3:"

# Meal census: 5 forced GH-exempt sects (p2-meals, identical template).
MEAL_GH = [88, 95, 158, 196, 204]


def _meal_gh_p3(sid):
    hunted_old = '    {""}**Hunted a meal (Grand Huntmastery).**\n'
    hunted_new = '    {""}**Hunted a meal (Grand Huntmastery). (END: {lw_end})**\n'
    old_temp = "~ temp ate%d = b20_require_meal()\n" % sid
    new_temp = ("// P3: meal Grand Huntmastery hunt-first loud END "
                "(raw template; plain 0, GHGN 0; B20 P3 upgrade, exits kept)\n"
                + old_temp)
    return [("str", old_temp, new_temp), ("str", hunted_old, hunted_new)]


PATCHES = {}
for sid in MEAL_GH:
    PATCHES[sid] = _meal_gh_p3(sid)

# Parity-dead item toggles (0 B20 hits/gains/gates/uses/setters except
# where noted wizard-settable gamerulz-10 carry-over): declared in
# rules for clone parity, reset in b20_reset_gear, NEVER set by any
# chunk or wizard pick. Rope/quiver are LIVE kit items (excluded).
PARITY_DEAD = [
    "b20_has_sabito", "b20_has_stone_bowl", "b20_has_crystal_tiara",
    "b20_has_coil_rope", "b20_has_small_sack", "b20_has_spyglass",
    "b20_has_iron_key", "b20_has_talisman_of_ishir",
    "b20_has_matho_potion", "b20_has_oede", "b20_has_tinderbox",
    "b20_has_blanket", "b20_has_boar_whip", "b20_has_hammer",
    "b20_has_lantern", "b20_has_mirror", "b20_has_tobacco",
    "b20_has_military_pass", "b20_has_map_palmyrion",
    "b20_has_flask_of_aquas", "b20_has_onyx_key", "b20_has_green_gem",
    "b20_has_power_spike", "b20_has_dessi", "b20_has_sun_crystal",
    "b20_has_silver_seal", "b20_has_helmet", "b20_has_breastplate",
    "b20_has_naphtha_bomb", "b20_has_platinum_ingot",
    "b20_has_iron_disc", "b20_has_bronze_disc", "b20_has_ruby_ring",
    "b20_has_gold_cup", "b20_has_black_clasp",
    "b20_has_wolfs_bane_amulet",
]


def generic_curing_pass(errors):
    # R1: Curing +1 per non-combat section (B17/B18/B19 r1-curing
    # pattern). Every end_section_healing(0) knot gets
    # b20_curing_tick(0) after it; combat knots use healing(1) and
    # are disjoint (asserted in main). B20 has no healing(0) fought
    # knot (no duel analogue), so no exclusion slot is needed; a
    # combat call inside a healing(0) knot FAILS LOUD instead.
    # Idempotent: knots already carrying the tick are skipped.
    gen_curing = []
    for fname in CHUNKS:
        pth = FULL / fname
        text = read_text(pth)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        for sid, _s, _e in spans:
            k = knots[sid]
            if "~ end_section_healing(0)" in k and "b20_curing_tick" not in k:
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
                    "~ end_section_healing(0)\n// P3: Curing +1/section non-combat\n~ b20_curing_tick(0)", 1)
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
                              no_marker_msg="sect{sid}: patched but no P3 marker (bug)",
                              draft_hint="run draft.py --book 20 first (then enrich_p1, enrich_p2)")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    report_missing(PATCHES, set(patched) | set(skipped), errors)
    print(f"p3: patched={sorted(patched)} skipped={sorted(skipped)}")
    gen_curing = generic_curing_pass(errors)
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ("function b20_is_sun_prince", "{ LIST_COUNT(grand_master) >= 11:",
                 "function b20_is_grand_crown", "{ LIST_COUNT(grand_master) >= 10:",
                 "function b20_require_meal", "function b20_curing_tick", "function drink_b20_laumspur",
                 "=== b20_offer_laumspur ===", "function b20_wiz_reset",
                 "function b20_reset_gear",
                 "=== veteran_character ===", "=== new_character_new ===",
                 "=== choose_path ===", "~ b20_tagazin_margin = 0",
                 # Veteran Sun Prince quotas (fixed-n=7, any-11 / GWM 9)
                 "choose 11 Grand Master Disciplines",
                 "{11 - LIST_COUNT(grand_master)}", "Picked 11:", "Rank Sun Prince",
                 "b20_gm_can_undo(11)", "VAR b20_undo11 = ()",
                 "{ LIST_COUNT(b20_gwm) >= 9:", "choose 9 weapons",
                 "{9 - LIST_COUNT(b20_gwm)}", "Grand Weaponmastery 9:",
                 "b20_gwm_can_undo(9)", "VAR b20_gwm_undo9 = ()",
                 "~ b20_undo11 = d", "~ b20_gwm_undo9 = w",
                 "~ grand_master -= b20_undo11", "~ b20_gwm -= b20_gwm_undo9",
                 "(32-41)", "(44-53)",
                 # New quotas held (4-of-12 / GWM 2 / kit 4-of-10)
                 "{ LIST_COUNT(grand_master) >= 4:", "b20_gm_can_undo(4)",
                 "{ LIST_COUNT(b20_gwm) >= 2:", "b20_gwm_can_undo(2)",
                 "kit_picks >= 4", "choose exactly 4 of 10",
                 "roll_rnt() + 25", "roll_rnt() + 30", "roll_rnt() + 20",
                 # Carry-over: gamerulz-10 chain ONLY (no Platinum step)
                 "~ b20_has_vashna = 1", "~ b20_has_helshezag = 1",
                 "~ b20_has_silver_bow = 1",
                 "special += Sommerswerd",
                 "- (vet_pack_rope)", "- (vet_pack_laumspur)",
                 "{ b20_has_silver_bow == 1:",
                 "LIST_COUNT(weapons) + b20_has_bow + b20_has_silver_bow",
                 # Wizard sync to P2 gates: rope toggle (sect283), bow
                 # toggle (b20_bow_held), quiver/arrows, deliverance reset
                 "~ b20_has_rope = 1", "~ b20_has_bow = 1",
                 "~ b20_has_quiver = 1", "~ b20_arrows = 6",
                 "~ b20_deliverance_used = 0", "~ b20_has_platinum_amulet = 0"):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 wizard block first")
    if rules.count("~ pack_cap = 10") < 2:
        errors.append("rules.ink pack_cap=10 sites <2 (want dispatcher + wiz_reset, both paths pre-offer)")
    if rules.count("Rank Sun Prince") != 4:
        errors.append(f"rules.ink Rank Sun Prince prints {rules.count('Rank Sun Prince')}x (want 4 veteran prints)")
    if rules.count("-> b20_offer_laumspur ->") != 2:
        errors.append(f"rules.ink laumspur win-exit offers {rules.count('-> b20_offer_laumspur ->')}x (want 2: plain + temp combat clones at P3)")
    # Veteran slice: old B19 quotas/steppers and banned offers absent.
    _vet_slice = rules[rules.find("=== veteran_character ==="):rules.find("=== new_character_new ===")]
    for banned in ("Rank Grand Crown", "(31-40)", "(42-51)",
                   "choose 10 Grand Master", "{10 - LIST_COUNT(grand_master)}",
                   "Picked 10:", "b20_gm_can_undo(10)",
                   "choose 8 weapons", "{8 - LIST_COUNT(b20_gwm)}",
                   "Grand Weaponmastery 8:", "{ LIST_COUNT(b20_gwm) >= 8:",
                   "b20_gwm_can_undo(8)", "vet_sp_silverseal",
                   "vet_pack_sabito", "vet_pack_oede", "vet_pack_matho",
                   "vet_sp_platinum",
                   "~ b20_has_silver_seal = 1", "~ b20_has_sabito = 1",
                   "~ b20_has_oede = 1", "~ b20_has_matho_potion = 1",
                   "~ b20_has_platinum_amulet = 1",
                   "~ lw_cs = 31\n", "~ lw_end_max = 42\n", "~ lw_end = 42\n"):
        if banned in _vet_slice:
            errors.append(f"rules.ink veteran slice has {banned} (want none: B19 clone residue / banned Platinum step)")
    for need in ("~ lw_cs = 32\n", "~ lw_end_max = 44\n", "~ lw_end = 44\n"):
        if need not in _vet_slice:
            errors.append(f"rules.ink veteran slice missing init {need} (want CS32/END44)")
    # Platinum Amulet: in-book-only -- no wizard setter anywhere in rules.
    if "~ b20_has_platinum_amulet = 1" in rules:
        errors.append("rules.ink sets Platinum Amulet (want none: in-book-only, P2 setters in sects89/296 chunks only)")
    for banned in ("offer_b20_alether",
                   "function b20_require_meal_plain",
                   "function b20_require_meal_ghgn"):
        if banned in rules:
            errors.append(f"rules.ink has {banned} (want none: 0-census alether / 0 plain+GHGN meal sects)")
    # New-path kit slice: Quarterstaff AND Broadsword both in (B20 delta),
    # in equipmnt order Quarterstaff before Broadsword.
    _new_slice = rules[rules.find("=== new_character_new ==="):]
    for need in ("~ add_weapon(Quarterstaff)", "~ add_weapon(Broadsword)",
                 "~ b20_has_bow = 1", "~ b20_has_quiver = 1",
                 "~ add_meals(2)", "~ b20_has_rope = 1", "~ add_laumspur(1)",
                 "~ add_weapon(Axe)", "~ add_weapon(Sword)"):
        if need not in _new_slice:
            errors.append(f"rules.ink new_character_new missing kit pick {need}")
    _qpos = _new_slice.find("~ add_weapon(Quarterstaff)")
    _bpos = _new_slice.find("~ add_weapon(Broadsword)")
    if not (0 <= _qpos < _bpos):
        errors.append("rules.ink kit order Quarterstaff must precede Broadsword (equipmnt order)")
    # Sun Prince helper LIVE wiring: count>=11 fn + Vet 11-pick threshold.
    _sp = rules[rules.find("=== function b20_is_sun_prince() ==="):]
    _sp_fn = _sp[:_sp.find("===")] if False else _sp
    if "{ LIST_COUNT(grand_master) >= 11:" not in _sp_fn[:600]:
        errors.append("b20_is_sun_prince helper missing >=11 count (want P0 stub wired live)")
    # Reset audit: every rules VAR b20_* / grand_master / retained is
    # assigned in b20_reset_gear or b20_wiz_reset (kai/deliverance/etc
    # flags included; lw_cs/lw_end/gold are caller-set at entry).
    _rg = rules[rules.find("=== function b20_reset_gear() ==="):rules.find("// ---------- WIZ: picker helpers")]
    _reset_vars = set(re.findall(r"VAR (\w+)", rules))
    for _v in sorted(_reset_vars):
        if _v.startswith("b20_") or _v in ("grand_master", "retained"):
            if ("~ %s =" % _v) not in _rg:
                errors.append(f"rules.ink VAR {_v} not reset in b20_reset_gear/b20_wiz_reset (want full coverage)")
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    meal_knots = sorted(s for s, k in tables.items() if "b20_require_meal()" in k)
    if meal_knots != MEAL_GH:
        errors.append(f"forced-meal knots {meal_knots} (want {MEAL_GH})")
    for sid in MEAL_GH:
        k = tables.get(sid, "")
        loud = "**Hunted a meal (Grand Huntmastery). (END: {lw_end})**"
        plain = "**Hunted a meal (Grand Huntmastery).**"
        for need in ("b20_require_meal()", "ate%d == 2" % sid, loud,
                     "Ate 1 Meal. Meals: {meals}.",
                     "Starved. Lost {b20_last_starve} END. (END: {lw_end})",
                     "// P3: meal Grand Huntmastery hunt-first"):
            if need not in k:
                errors.append(f"sect{sid} P3 meal pattern missing ({need})")
        if plain in k and loud not in k:
            errors.append(f"sect{sid} P2 basic hunted print remains (want loud END print)")
        if "{""}**Hunted a meal (Grand Huntmastery).**" in k:
            errors.append(f"sect{sid} hunted print lacks (END:) (want B19 P3 loud form)")
    # Grand Crown gate (sect283) LIVE at P3: Vet 11 >= 10 fires it.
    if "b20_is_grand_crown()" not in tables.get(283, ""):
        errors.append("sect283 missing b20_is_grand_crown() gate (want live P3 GC gate)")
    # Sun Prince-count gate sect228 (P2 Assimilance+SunPrince->273) present.
    if "b20_is_sun_prince()" not in tables.get(228, ""):
        errors.append("sect228 missing b20_is_sun_prince() gate (want live P3 Sun Prince gate)")
    # Parity-dead toggles: never set in chunks or rules (wizard offers
    # for Sabito/Oede/Matho/Silver Seal absent; rest never offered).
    _allk = "".join(tables.values())
    for var in PARITY_DEAD:
        if ("~ %s = 1" % var) in rules or ("~ %s = 1" % var) in _allk:
            errors.append(f"parity-dead toggle {var} is settable (want no setter in rules/chunks)")
    if "vet_sp_silverseal" in rules or "vet_pack_sabito" in rules:
        errors.append("rules.ink has removed parity offer knot (want none)")
    # Curing tick WIRED at R1 (B17/B18/B19 precedent; supersedes the
    # P3 dormancy): healing(0)/healing(1) disjoint, tick x1 on every
    # healing(0) knot, x0 on healing(1) knots.
    _h0 = sum(k.count("~ end_section_healing(0)") for k in tables.values())
    _h1 = sum(k.count("~ end_section_healing(1)") for k in tables.values())
    _ntick = _allk.count("~ b20_curing_tick(0)")
    print(f"p3: healing(0)={_h0} healing(1)={_h1} curing-ticks={_ntick} (want 324/26/324 wired at R1)")
    if (_h0, _h1) != (324, 26):
        errors.append(f"healing census {_h0}/{_h1} (want 324/26)")
    if _ntick != 324:
        errors.append(f"curing ticks {_ntick}x (want 324, R1 wired)")
    for sid, k in tables.items():
        _want_tick = 1 if "~ end_section_healing(0)" in k else 0
        if k.count("~ b20_curing_tick(0)") != _want_tick:
            errors.append(f"sect{sid} curing ticks {k.count('~ b20_curing_tick(0)')}x (want {_want_tick}x: healing(0) knots only, R1)")
    for sid, k in tables.items():
        if ("~ end_section_healing(0)" in k and "~ end_section_healing(1)" in k):
            errors.append(f"sect{sid} has both healing(0) and healing(1) (want disjoint)")
        if "b20_offer_laumspur" in k or "drink_b20_laumspur" in k:
            errors.append(f"sect{sid} has Laumspur knot offer (want none: wiring is combat win exits in rules.ink)")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p3: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    # Stage-tolerant (B20 defers immunity/temp to P5): in-pipeline p3
    # sees the 33 deferred, a final-chunk standalone rerun sees 0.
    _deferred = {"immunity": 19, "temp-mods": 14}
    for _k, _v in counts.items():
        if _k not in _deferred or _v not in (0, _deferred[_k]):
            errors.append(f"TODO remaining {dict(sorted(counts.items()))} (want only P5-deferred immunity19/temp-mods14, each full or cleared)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
