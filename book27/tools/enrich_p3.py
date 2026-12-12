#!/usr/bin/env python3
"""P3 creation wizard + meal/Curing upgrades for Book 27 (idempotent).

Re-derived for B27 from B26 source patterns + B27 frontmatter
(Dec 11; see decisions.log p3-*): gamerulz (creation CS RNT+25 /
END RNT+30 + per-completion +1 CS / +2 END / +1 discipline, Books
21-26 completed), discplnz (16 Grand Master disciplines; retained
prior Kai disciplines incl. Curing), equipmnt (kit pick-5-max-2-
Weapons in Broadsword-first order, Kai Weapon table x10, pouch
RNT+20 cap 50), levels (Senior..Sun Lord ladder for Books 21-26
completions 0-6), imprvdsc (Sun Lord top tier; its 8 listed
disciplines already cumulative-flagged by lower tiers), kainame
(Tables A/B, identical to the B26 wizard tables). Extended 6
paths -> 7 paths (completions 0-6; Sun Lord rank 11 NEW vs B26
Sun Knight 10): disc quota 5+c, GWM quota 1+c, CS 25+c..34+c,
END 30+2c..39+2c, rank_level 5+c (top c=6: 11 discs, CS 31-40,
END 42-51). Adaptations from the B26 wizard, source/P2-verified
and logged in decisions.log p3-*: CS/END bases are RNT+25/+30;
kit Flute toggle b27_has_flute is P3-added (B27 equipmnt kit item,
no sect reader, pack-counted via P3 rules.ink pool edits); no Bag
of Holding state in B27 P2 (no pack_cap decrement in reset_gear;
wiz_reset still presets pack_cap=10 AFTER the reset_gear call);
no veteran pocket-Specials pages (B27 P2 carryover set is
Quiver/Kai Weapon/kit toggles only, none invented); sect74-class
hurried-healing costs at sects82/102 (-1 coded P2): generic tick
lands after the cost line there (B26 sect74 form; R1 fix, the P3
landing claim of no equivalent missed the P2-coded hurried-healing
sentences); generic tick after healing(0) on every other
non-combat knot, combat healing(1) disjoint.

This pass (1) generates/splices the wizard block into rules.ink
between the P3 WIZARD markers, replacing the P0/P2 new_character
stub (P2 helpers + combat stub above the markers stay intact; no
duplicate pack_used/add_pack definitions -- the wizard reuses
them), (2) upgrades the 8 GH-exempt meal sects
(20/27/31/128/291/314/322/327) hunted prints to loud END form
(mirror of the B26 P3 upgrade; eaten/starved prints already loud
at P2), (3) wires the generic Curing tick (discplnz Curing: +1
END per non-combat section, cap 10/adventure, via retained
RetCuring -- the toolkit end_section_healing(0) checks
has_disc(Healing), which a Grand Master creation never sets, so
the tick is the live route), and (4) fail-loud audits the
rules-side census (7-path quotas/bounds, kit order, imp
flags-only x16 incl. the Sun Lord re-assert tier, reset-union
completeness over every declared b27_* VAR, wizard never
pre-grants story-only toggles).

Idempotent: wizard splice replaces between markers; meal/Curing
knots carrying // P3: markers skip. Fails loudly (exit 1).
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK27 = HERE.parent
FULL = BOOK27 / "build" / "full"
CHUNKS = book_paths(BOOK27).chunks
RULES = BOOK27 / "rules.ink"

MARKER = "// P3:"
WIZ_BEGIN = "// P3 WIZARD BEGIN"
WIZ_END = "// P3 WIZARD END"
STUB_HEAD = "// new_character: draft start tunnel returns here"

MEAL_GH = [20, 27, 31, 128, 291, 314, 322, 327]

# (token, label) in GrandMaster LIST order (rules.ink; 16, paged 4x4).
GM_DISCS = [
    ("GrandWeaponmastery", "Grand Weaponmastery"),
    ("AnimalMastery", "Animal Mastery"),
    ("Deliverance", "Deliverance"),
    ("Assimilance", "Assimilance"),
    ("GrandHuntmastery", "Grand Huntmastery"),
    ("GrandPathsmanship", "Grand Pathsmanship"),
    ("KaiSurge", "Kai-surge"),
    ("KaiScreen", "Kai-screen"),
    ("GrandNexus", "Grand Nexus"),
    ("Telegnosis", "Telegnosis"),
    ("MagiMagic", "Magi-magic"),
    ("KaiAlchemy", "Kai-alchemy"),
    ("Astrology", "Astrology"),
    ("Herbmastery", "Herbmastery"),
    ("Elementalism", "Elementalism"),
    ("Bardsmanship", "Bardsmanship"),
]

# (token, label) LIST B27GWM order (10, paged 5+5).
GWM_WEAPONS = [
    ("GWM_Axe", "Axe"), ("GWM_Sword", "Sword"), ("GWM_ShortSword", "Short Sword"),
    ("GWM_Dagger", "Dagger"), ("GWM_Mace", "Mace"), ("GWM_Quarterstaff", "Quarterstaff"),
    ("GWM_Spear", "Spear"), ("GWM_Warhammer", "Warhammer"), ("GWM_Broadsword", "Broadsword"),
    ("GWM_Bow", "Bow (RNT +5)"),
]

# Kai Weapon table order (equipmnt, RNT 0-9; 10, paged 5+5).
KAI_WEAPONS = [
    ("Axe", "Spawnsmite"), ("Axe", "Alema"), ("Axe", "Magnara"),
    ("Sword", "Sunstrike"), ("Sword", "Kaistar"), ("Sword", "Valiance"),
    ("Sword", "Ulnarias"), ("Broadsword", "Raumas"), ("Broadsword", "Illuminatus"),
    ("Broadsword", "Firefall"),
]

# P2 backpack toggles (reset in b27_reset_gear).
PACK_TOGGLES = ["b27_has_red_key", "b27_has_poghlam", "b27_has_rope", "b27_has_flute"]
SPECIAL_TOGGLES = ["b27_has_claw_of_naar", "b27_has_siyenese_compass", "b27_has_gold_talisman",
                   "b27_has_eye_of_lhaz", "b27_has_tiger_ring"]
TOOK_FLAGS = ["b27_took80_gc", "b27_took80_meals", "b27_took311_gc", "b27_took311_meals",
              "b27_took311_arrows", "b27_took311_laumspur"]

# Improved-discipline tiers (imprvdsc): (gate, [(disc token, imp var)...]).
# Superior = any veteran path (veteran_mode, B26 mirror); higher tiers
# cumulative by rank; Sun Knight (rank >= 10) adds Grand Nexus +
# Kai-alchemy flags (its other entries share the cumulative flags).
# Sun Lord (rank >= 11) imprvdsc list is re-asserted in sync with no
# else branch (SUNLORD_IMP below): its 8 disciplines all share
# cumulative flags from lower tiers, so no new flag VAR exists.
IMP_TIERS = [
    ("veteran_mode == 1", [
        ("AnimalMastery", "b27_imp_animal_mastery"),
        ("Assimilance", "b27_imp_assimilance"),
        ("Astrology", "b27_imp_astrology"),
        ("Herbmastery", "b27_imp_herbmastery"),
        ("Elementalism", "b27_imp_elementalism"),
        ("Bardsmanship", "b27_imp_bardsmanship"),
    ]),
    ("b27_rank_level >= 7", [
        ("GrandWeaponmastery", "b27_imp_grand_weaponmastery"),
        ("GrandPathsmanship", "b27_imp_grand_pathsmanship"),
    ]),
    ("b27_rank_level >= 8", [
        ("Deliverance", "b27_imp_deliverance"),
        ("Telegnosis", "b27_imp_telegnosis"),
    ]),
    ("b27_rank_level >= 9", [
        ("GrandHuntmastery", "b27_imp_grand_huntmastery"),
        ("KaiSurge", "b27_imp_kai_surge"),
        ("KaiScreen", "b27_imp_kai_screen"),
        ("MagiMagic", "b27_imp_magi_magic"),
    ]),
    ("b27_rank_level >= 10", [
        ("GrandNexus", "b27_imp_grand_nexus"),
        ("KaiAlchemy", "b27_imp_kai_alchemy"),
    ]),
]
IMP_VARS = [v for _g, pairs in IMP_TIERS for _d, v in pairs]
# imprvdsc Sun Lord dt list (source order): all vars already in IMP_VARS.
SUNLORD_IMP = [
    ("GrandWeaponmastery", "b27_imp_grand_weaponmastery"),
    ("Herbmastery", "b27_imp_herbmastery"),
    ("Assimilance", "b27_imp_assimilance"),
    ("GrandHuntmastery", "b27_imp_grand_huntmastery"),
    ("KaiSurge", "b27_imp_kai_surge"),
    ("Telegnosis", "b27_imp_telegnosis"),
    ("MagiMagic", "b27_imp_magi_magic"),
    ("Bardsmanship", "b27_imp_bardsmanship"),
]



def _learn_undo(list_var, undo_prefix, slots, learn_name, undo_name, disc_param):
    """Count-based learn/undo tunnel pair (B25 picker-helper idiom)."""
    out = [f"=== {learn_name}({disc_param}) ===",
           f"~ temp n = LIST_COUNT({list_var})"]
    for i in range(slots):
        arg = disc_param
        out += [f"{{ n == {i}:", f"    ~ {undo_prefix}{i + 1} = {arg}", "}"]
    out += [f"~ {list_var} += {disc_param}", "->->", "", f"=== {undo_name} ===",
            f"~ temp n = LIST_COUNT({list_var})"]
    for n in range(slots, 0, -1):
        out.append(f"{{ n == {n}:")
        out.append(f"    ~ {list_var} -= {undo_prefix}{n}")
        for k in range(n, slots + 1):
            out.append(f"    ~ {undo_prefix}{k} = ()")
        out.append("}")
    out += ["->->", ""]
    return out


def _can_undo(list_var, name):
    return [f"=== function {name}(quota) ===",
            f"{{ LIST_COUNT({list_var}) == 0:", "    ~ return 0", "}",
            f"{{ LIST_COUNT({list_var}) >= quota:", "    ~ return 0", "}",
            "~ return 1", ""]


def _rank_prints(prefix=""):
    """Six conditional rank prints (Sun Lord first, descending)."""
    q = chr(34) * 2
    out = [prefix + "{ b27_rank_level >= 11:", prefix + "{" + q + "}**Rank Kai Grand Master Sun Lord.**", prefix + "}"]
    out += [prefix + "{ b27_rank_level == 10:", prefix + "{" + q + "}**Rank Kai Grand Master Sun Knight.**", prefix + "}"]
    for lvl, nm in ((9, "Guardian"), (8, "Defender"), (7, "Sentinel")):
        out += [prefix + f"{{ b27_rank_level == {lvl}:",
                prefix + "{" + q + "}**Rank Kai Grand Master " + nm + ".**", prefix + "}"]
    out += [prefix + "{ b27_rank_level <= 6:", prefix + "{" + q + "}**Rank Kai Grand Master Superior.**", prefix + "}"]
    return out


def _disc_choices(target):
    out = []
    for idx, (tok, label) in enumerate(GM_DISCS):
        page = idx // 4
        out.append(f"+ {{ page == {page} and not b27_has_gm({tok}) }} [{label}] **{label}** -> b27_learn_gm({tok}) -> {target}")
    out += [
        "+ { page == 0 } [More disciplines...] **More disciplines...** ->",
        "    ~ page = 1", f"    -> {target}",
        "+ { page == 1 } [First disciplines...] **First disciplines...** ->",
        "    ~ page = 0", f"    -> {target}",
        "+ { page == 1 } [More disciplines...] **More disciplines...** ->",
        "    ~ page = 2", f"    -> {target}",
        "+ { page == 2 } [First disciplines...] **First disciplines...** ->",
        "    ~ page = 0", f"    -> {target}",
        "+ { page == 2 } [More disciplines...] **More disciplines...** ->",
        "    ~ page = 3", f"    -> {target}",
        "+ { page == 3 } [First disciplines...] **First disciplines...** ->",
        "    ~ page = 0", f"    -> {target}",
    ]
    return out


def _gwm_choices(target):
    out = []
    for idx, (tok, label) in enumerate(GWM_WEAPONS):
        page = idx // 5
        out.append(f"+ {{ wm_page == {page} and not (b27_gwm ? {tok}) }} [{label}] **{label}** -> b27_gwm_learn({tok}) -> {target}")
    out += [
        "+ { wm_page == 0 } [More weapons...] **More weapons...** ->",
        "    ~ wm_page = 1", f"    -> {target}",
        "+ { wm_page == 1 } [First weapons...] **First weapons...** ->",
        "    ~ wm_page = 0", f"    -> {target}",
    ]
    return out


def _kai_choices(target, back_label, back_target):
    out = []
    for idx, (typ, nm) in enumerate(KAI_WEAPONS):
        page = idx // 5
        out.append(f"+ {{ kai_page == {page} }} [{typ} {nm}] **{typ} {nm}** ->")
        out.append(f'    ~ b27_kai_weapon = "{nm}"')
        out.append(f'    ~ b27_kai_weapon_type = "{typ}"')
        out.append(f"    -> {target}")
    out += [
        "+ { kai_page == 0 } [More Kai Weapons...] **More Kai Weapons...** ->",
        "    ~ kai_page = 1", "    -> kai_pick" if target == "kai_review" else "    -> vet_kai_pick",
        "+ { kai_page == 1 } [First Kai Weapons...] **First Kai Weapons...** ->",
        "    ~ kai_page = 0", "    -> kai_pick" if target == "kai_review" else "    -> vet_kai_pick",
        f"+ [{back_label}] **{back_label}** -> {back_target}",
    ]
    return out


def _clear_gwm_undos(indent="    "):
    return [indent + "~ b27_gwm = ()"] + [f"{indent}~ b27_gwm_undo{k} = ()" for k in range(1, 8)]


def build_wizard_block():
    L = []
    L += [
        "// ---------- P3(B27): creation wizard (generated by enrich_p3.py; do not hand-edit between the markers) ----------",
        "// Retained prior Kai disciplines (discplnz: proficient in all basic Kai/Magnakai disciplines);",
        "// the Curing tick reads RetCuring. Undo stacks serve the max quotas (GM 11 / GWM 7).",
        "LIST Retained = RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination",
        "VAR retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)",
        "VAR b27_undo1 = ()", "VAR b27_undo2 = ()", "VAR b27_undo3 = ()", "VAR b27_undo4 = ()",
        "VAR b27_undo5 = ()", "VAR b27_undo6 = ()", "VAR b27_undo7 = ()", "VAR b27_undo8 = ()",
        "VAR b27_undo9 = ()", "VAR b27_undo10 = ()", "VAR b27_undo11 = ()",
        "VAR b27_gwm_undo1 = ()", "VAR b27_gwm_undo2 = ()", "VAR b27_gwm_undo3 = ()",
        "VAR b27_gwm_undo4 = ()", "VAR b27_gwm_undo5 = ()", "VAR b27_gwm_undo6 = ()",
        "VAR b27_gwm_undo7 = ()",
        "VAR b27_vet_pouch_raw = -1",
        "VAR b27_wiz_completions = 0", "VAR b27_disc_quota = 5", "VAR b27_gwm_quota = 1",
        "VAR b27_cs_min = 25", "VAR b27_cs_max = 34", "VAR b27_end_min = 30", "VAR b27_end_max = 39",
        "VAR b27_carried_gc = 0", "VAR b27_fresh_gc = 0",
        'VAR b27_kai_name = ""', "VAR b27_curing_used = 0",
        "",
        "=== function b27_has_retained(d) ===",
        "~ return retained ? d",
        "",
        "=== function b27_curing_tick(fought) ===",
        "// P3(B27): Curing restores 1 END per section passed through with no",
        "// further combat, max 10 END per adventure (discplnz Curing entry).",
        "// Wired by the enrich_p3 generic pass on every healing(0) knot.",
        "{ lw_dead == 1:", "    ~ return 0", "}",
        "{ fought != 0:", "    ~ return 0", "}",
        "{ b27_has_retained(RetCuring) == 0:", "    ~ return 0", "}",
        "{ lw_end >= lw_end_max:", "    ~ return 0", "}",
        "{ b27_curing_used >= 10:", "    ~ return 0", "}",
        "~ lw_end = lw_end + 1",
        "~ b27_curing_used = b27_curing_used + 1",
        "~ return 1",
        "",
        "=== function b27_reset_gear() ===",
        "~ weapons = ()", "~ pack = ()", "~ meals = 0", "~ special = (Map)",
        "~ has_backpack = 1", "~ laumspur = 0", "~ healing_potion = 0",
        "~ laumspur_potion = 0", "~ red_laumspur = 0", "~ potion_active = 0",
        "~ alether_active = 0", "~ b27_has_bow = 0", "~ b27_arrows = 0",
        '~ b27_kai_weapon = ""', '~ b27_kai_weapon_type = ""', "~ b27_has_quiver = 0",
    ]
    # B27 P2 has no Bag of Holding state (no pack_cap mutation in P2),
    # so no Bag-cap revert here; wiz_reset still presets pack_cap = 10
    # AFTER this call (B26 R2/R3 preset order retained).
    L += [f"~ {v} = 0" for v in PACK_TOGGLES + SPECIAL_TOGGLES]
    L += ["~ b27_laumspur_potions = 0", "~ b27_klorva_doses = 0", "~ b27_omaldro_doses = 0",
          "~ b27_omaldro_active = 0", "~ b27_claw_kai_penalty = 0", "~ b27_robe_price = 0",
          "~ b27_loot80_page = 0", "~ b27_loot311_page = 0",
          "~ b27_last_starve = 3", '~ b27_lost_item = ""', "~ b27_lost_count = 0"]
    L += [f"~ {v} = 0" for v in TOOK_FLAGS]
    # P2 combat-adjacent state clears at creation (Claw penalty setter,
    # Omaldro active flag -- lines above).
    # P5(B27): combat-state clears (creation reset; per-combat exits
    # clear via b27_clear_combat_flags in the P5 rules section).
    # Added with the P5 pass so the reset-union audit stays green
    # on post-P5 rules.ink (B26 P5 form).
    L += ["~ b27_kai_immune = 0", "~ b27_kai_named_delta = 0",
          "~ b27_combat_cs_mod = 0", "~ b27_win_rounds = 0",
          "~ b27_kai_surge = 0", "~ b27_kai_bonus = 8", "~ b27_kai_cost = 1",
          "~ b27_deliverance_used = 0"]
    L += ["~ return 1", "",
          "=== function b27_wiz_reset() ===",
          "~ disciplines = ()", "~ grand_master = ()", "~ b27_gwm = ()",
          "~ retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)",
          "~ veteran_mode = 0", "~ lw_dead = 0", "~ suppress_unarmed = 0",
          '~ combat_result = ""', "~ potion_active = 0", "~ double_eloss = 0",
          "~ baknar_oil = 0", "~ bone_rib_plus = 0", "~ capped_foe_end = 0",
          "~ alether_active = 0", "~ just_ate = 0", "~ last_rnt = 0", "~ last_ratio = 0",
          "~ last_save = 0", "~ got_238_token = 0", "~ cart_won = 0", "~ got_327_papers = 0",
          "~ kalkoth1_end = 0", "~ kalkoth2_end = 0", "~ kalkoth3_end = 0",
          "~ kalkoth_was2 = 0", "~ kalkoth_foe_end = 0", "~ ws_weapon = Sword",
          "~ creation_bonus = -1",
          "~ undo1 = ()", "~ undo2 = ()", "~ undo3 = ()", "~ undo4 = ()",
          "~ undo5 = ()", "~ undo6 = ()", "~ undo7 = ()"]
    L += [f"~ b27_undo{k} = ()" for k in range(1, 12)]
    L += [f"~ b27_gwm_undo{k} = ()" for k in range(1, 8)]
    L += ["~ b27_vet_pouch_raw = -1",
          "~ b27_wiz_completions = 0", "~ b27_disc_quota = 5", "~ b27_gwm_quota = 1",
          "~ b27_cs_min = 25", "~ b27_cs_max = 34", "~ b27_end_min = 30", "~ b27_end_max = 39",
          "~ b27_carried_gc = 0", "~ b27_fresh_gc = 0", "~ gold = 0",
          "~ b27_rank_level = 5", "~ b27_curing_used = 0", '~ b27_kai_name = ""',
          "~ v10_red = 0", "~ v10_orange = 0", "~ v10_green = 0", "~ v10_black = 0"]
    L += [f"~ {v} = 0" for v in IMP_VARS]
    L += ["~ b27_reset_gear()", "~ pack_cap = 10", "~ return 1", "",
          "=== function b27_sync_new_discs() ===",
          "// Improved-discipline flags only (ruling D; imprvdsc tiers, cumulative):",
          "// Superior tier on any veteran path, then Sentinel/Defender/Guardian",
          "// tiers gated on rank, then the Sun Knight tier (Grand Nexus and",
          "// Kai-alchemy flags; its Grand Weaponmastery, Grand Pathsmanship,",
          "// Deliverance, Telegnosis, Astrology and Bardsmanship entries share",
          "// the cumulative flags above), then the Sun Lord tier re-asserted",
          "// below with no else branch (its 8 imprvdsc disciplines share",
          "// cumulative flags; setting 1 at rank >= 11 never clears a",
          "// lower-tier flag). No sect/combat reader consumes them."]
    for gate, pairs in IMP_TIERS:
        for tok, var in pairs:
            L += [f"{{ {gate} and grand_master ? {tok}:",
                  f"    ~ {var} = 1", "- else:", f"    ~ {var} = 0", "}"]
    for tok, var in SUNLORD_IMP:
        L += [f"{{ b27_rank_level >= 11 and grand_master ? {tok}:",
              f"    ~ {var} = 1", "}"]
    L += ["~ return 1", ""]
    L += _can_undo("grand_master", "b27_gm_can_undo")
    L += _learn_undo("grand_master", "b27_undo", 11, "b27_learn_gm", "b27_undo_gm", "d")
    L += _can_undo("b27_gwm", "b27_gwm_can_undo")
    L += _learn_undo("b27_gwm", "b27_gwm_undo", 7, "b27_gwm_learn", "b27_gwm_undo", "w")
    L += [
        "=== function b27_wiz_weapons_total() ===",
        "~ return LIST_COUNT(weapons) + b27_has_bow",
        "",
        "=== function b27_can_take_bow() ===",
        "{ b27_has_bow == 1:", "    ~ return 0", "}",
        "{ b27_wiz_weapons_total() >= 2:", "    ~ return 0", "}",
        "~ return 1", "",
        "=== new_character ===",
        "// Creation dispatcher: pack cap 10 set here and again in b27_wiz_reset.",
        "~ pack_cap = 10",
        "-> choose_path ->",
        "->->", "",
        "=== choose_path ===",
        '{""}**New hero, or Veteran hero from completed Books 21-26?**',
        "+ [New hero] **New hero** ->",
        "    ~ veteran_mode = 0", "    -> new_character_new ->", "    ->->",
        "+ [Veteran hero] **Veteran hero** ->",
        "    ~ veteran_mode = 1", "    -> veteran_character ->", "    ->->",
        "",
        "// Veteran: manual reconstruction of a completer of Books 21-26 (no",
        "// cross-book save import): completions 1-6 set disc quota 5+c, GWM",
        "// quota 1+c, CS stepper 25-34 folded +1/completion, END stepper",
        "// 30-39 folded +2/completion, rank_level 5+c (Superior/Sentinel/",
        "// Defender/Guardian/Sun Knight/Sun Lord). Carried Gold Crowns stepper 0-50",
        "// plus one fresh pouch roll RNT+20 capped 50, carried Kai Weapon",
        "// picker, Weapons <=2 + Bow/Quiver, Pack Rope/Flute/1 Laumspur dose/",
        "// Meals stepper. NO kit repick, NO pocket-Specials pages (B27 P2",
        "// declared no carryover specials; none invented).",
        "=== veteran_character ===",
        "~ b27_wiz_reset()", "~ veteran_mode = 1",
        "~ temp page = 0", "~ temp wm_page = 0", "~ temp w_page = 0", "~ temp kai_page = 0",
        "-> vet_completions",
        "- (vet_completions)",
        '{""}**Veteran: how many previous New Order adventures (Books 21-26) have you completed? Each completion adds 1 Grand Master Discipline (quota 5 + completions), +1 COMBAT SKILL and +2 ENDURANCE (folded into the steppers below), and 1 additional Grand Weaponmastery weapon if you hold that Discipline. One completion: Superior rank (6 Disciplines). Two completions: Sentinel rank (7 Disciplines). Three completions: Defender rank (8 Disciplines). Four completions: Guardian rank (9 Disciplines). Five completions: Sun Knight rank (10 Disciplines). Six completions: Sun Lord rank (11 Disciplines).**',
    ]
    # R2 shrink guard: repicking fewer completions via the Back chain
    # must not leave the disc/GWM lists over the new quota (the entry
    # divert would send an over-quota list straight to an unconditional
    # Keep). Over-quota lists clear wholesale (undo stacks too, imp
    # flags re-synced); the picker then starts empty at the new quota.
    for c in range(1, 7):
        label = ("Completed 1 previous adventure" if c == 1 else
                 f"Completed all 6 previous adventures" if c == 6 else
                 f"Completed {c} previous adventures")
        L += [f"+ [{label}] **{label}** ->",
              f"    ~ b27_wiz_completions = {c}",
              f"    ~ b27_disc_quota = {5 + c}",
              f"    ~ b27_gwm_quota = {1 + c}",
              f"    ~ b27_cs_min = {25 + c}",
              f"    ~ b27_cs_max = {34 + c}",
              f"    ~ b27_end_min = {30 + 2 * c}",
              f"    ~ b27_end_max = {39 + 2 * c}",
              f"    ~ b27_rank_level = {5 + c}",
              f"    ~ lw_cs = {25 + c}",
              f"    ~ lw_end_max = {30 + 2 * c}",
              f"    ~ lw_end = {30 + 2 * c}",
              "    { LIST_COUNT(grand_master) > b27_disc_quota:",
              "        ~ grand_master = ()",
              ] + [f"        ~ b27_undo{k} = ()" for k in range(1, 12)] + [
              "    }",
              "    { LIST_COUNT(b27_gwm) > b27_gwm_quota:",
              "        ~ b27_gwm = ()",
              ] + [f"        ~ b27_gwm_undo{k} = ()" for k in range(1, 8)] + [
              "    }",
              "    ~ b27_sync_new_discs()",
              "    -> vet_cs"]
    L += [
        "+ [Back to path] **Back to path** -> choose_path",
        "- (vet_cs)",
        '{""}**Veteran: set COMBAT SKILL {lw_cs} ({b27_cs_min}-{b27_cs_max}). Carried from your completed adventure(s), +1 per completion folded in for the new rank.**',
    ]
    # CS/END steppers with per-choice deltas.
    def stepper_choices(prefix, var, mn, mx, sync_end, target):
        out = []
        for lab, delta in (("-5", "- 5"), ("-1", "- 1"), ("+1", "+ 1"), ("+5", "+ 5")):
            out.append(f"+ [{prefix} {lab}] **{prefix} {lab}** ->")
            out.append(f"    ~ {var} = {var} {delta}")
            out.append(f"    {{ {var} < {mn}:")
            out.append(f"        ~ {var} = {mn}")
            out.append("    }")
            out.append(f"    {{ {var} > {mx}:")
            out.append(f"        ~ {var} = {mx}")
            out.append("    }")
            if sync_end:
                out.append("    ~ lw_end = lw_end_max")
            out.append(f"    -> {target}")
        return out

    L += stepper_choices("CS", "lw_cs", "b27_cs_min", "b27_cs_max", False, "vet_cs")
    L += ["+ [Keep CS] **Keep CS** -> vet_end",
          "+ [Back to completions] **Back to completions** -> vet_completions",
          "- (vet_end)",
          '{""}**Veteran: set ENDURANCE {lw_end_max} ({b27_end_min}-{b27_end_max}). Carried from your completed adventure(s), +2 per completion folded in for the new rank.**']
    L += stepper_choices("END", "lw_end_max", "b27_end_min", "b27_end_max", True, "vet_end")
    L += ["+ [Keep END] **Keep END** -> vet_gold",
          "+ [Back] **Back** -> vet_cs",
          "- (vet_gold)",
          '{""}**Veteran: set carried Gold Crowns {b27_carried_gc} (0-50), the Gold Crowns in your Belt Pouch at the end of your completed adventure. (On Keep, carried + fresh roll is capped at the 50-Gold-Crown Belt Pouch maximum.)**']
    for lab, delta in (("-5", "- 5"), ("-1", "- 1"), ("+1", "+ 1"), ("+5", "+ 5")):
        L += [f"+ [Gold {lab}] **Gold {lab}** ->",
              f"    ~ b27_carried_gc = b27_carried_gc {delta}",
              "    { b27_carried_gc < 0:", "        ~ b27_carried_gc = 0", "    }",
              "    { b27_carried_gc > 50:", "        ~ b27_carried_gc = 50", "    }",
              "    -> vet_gold"]
    L += [
        "+ [Keep Gold] **Keep Gold** -> vet_pouch",
        "+ [Back] **Back** -> vet_end",
        "- (vet_pouch)",
        "{ b27_fresh_gc == 0:",
        "    ~ b27_fresh_gc = roll_rnt() + 20",
        "}",
        "~ gold = 0",
        "~ temp total_gc_vet = b27_carried_gc + b27_fresh_gc",
        "{ total_gc_vet > 50:",
        "    ~ total_gc_vet = 50",
        "}",
        "~ temp gold_gain_vet = b27_gain_gold(total_gc_vet)",
        "{ (b27_carried_gc + b27_fresh_gc) != b27_vet_pouch_raw:",
        "    ~ b27_vet_pouch_raw = b27_carried_gc + b27_fresh_gc",
        '    {""}**Pouch +{gold_gain_vet} Gold Crowns (carried {b27_carried_gc} Gold Crowns + fresh roll {b27_fresh_gc} Gold Crowns, capped at {total_gc_vet} of 50 Gold Crowns; Belt Pouch {gold}/50 Gold Crowns).**',
        "}",
        "-> vet_disc",
        "- (vet_disc)",
        "~ b27_sync_new_discs()",
        "// Clear stale GWM when Grand Weaponmastery absent (Back/Undo paths), BEFORE the quota divert.",
        "{ b27_has_gm(GrandWeaponmastery) == 0:",
    ]
    L += _clear_gwm_undos()
    L += ["}",
          "{ LIST_COUNT(grand_master) >= b27_disc_quota:",
          "    -> vet_disc_review", "}",
          '{""}**Veteran: choose {b27_disc_quota} Grand Master Disciplines (5 carried + {b27_wiz_completions} new, one per completed adventure). ({b27_disc_quota - LIST_COUNT(grand_master)} left.) Picked: {grand_master}.**']
    L += _rank_prints()
    L += _disc_choices("vet_disc")
    L += ["+ { b27_gm_can_undo(b27_disc_quota) == 1 } [Undo last] **Undo last** -> b27_undo_gm -> vet_disc",
          "+ [Back to Gold] **Back to Gold** -> vet_gold",
          "- (vet_disc_review)",
          "~ b27_sync_new_discs()"]
    L += ["{ b27_rank_level >= 11:", '{""}**Picked {b27_disc_quota}: {grand_master}. Rank Kai Grand Master Sun Lord.**', "}",
          "{ b27_rank_level == 10:", '{""}**Picked {b27_disc_quota}: {grand_master}. Rank Kai Grand Master Sun Knight.**', "}",
          "{ b27_rank_level == 9:", '{""}**Picked {b27_disc_quota}: {grand_master}. Rank Kai Grand Master Guardian.**', "}",
          "{ b27_rank_level == 8:", '{""}**Picked {b27_disc_quota}: {grand_master}. Rank Kai Grand Master Defender.**', "}",
          "{ b27_rank_level == 7:", '{""}**Picked {b27_disc_quota}: {grand_master}. Rank Kai Grand Master Sentinel.**', "}",
          "{ b27_rank_level <= 6:", '{""}**Picked {b27_disc_quota}: {grand_master}. Rank Kai Grand Master Superior.**', "}",
          "+ [Keep disciplines] **Keep disciplines** -> vet_gwm_check",
          "+ [Undo last] **Undo last** -> b27_undo_gm -> vet_disc",
          "+ [Back to Gold] **Back to Gold** -> vet_gold",
          "- (vet_gwm_check)",
          "{ b27_has_gm(GrandWeaponmastery):",
          "    -> vet_gwm_pick",
          "- else:"]
    L += _clear_gwm_undos()
    L += ["    -> vet_kai_pick", "}",
          "- (vet_gwm_pick)",
          "{ LIST_COUNT(b27_gwm) >= b27_gwm_quota:",
          "    -> vet_gwm_review", "}",
          '{""}**Grand Weaponmastery: choose {b27_gwm_quota} weapons (1 Senior mastery + {b27_wiz_completions} additional distinct weapon(s), one per completed adventure). ({b27_gwm_quota - LIST_COUNT(b27_gwm)} left.) Picked: {b27_gwm}.**']
    L += _gwm_choices("vet_gwm_pick")
    L += ["+ { b27_gwm_can_undo(b27_gwm_quota) == 1 } [Undo last] **Undo last** -> b27_gwm_undo -> vet_gwm_pick",
          "+ [Back to disciplines] **Back to disciplines** -> vet_disc_review",
          "- (vet_gwm_review)",
          '{""}**Grand Weaponmastery {b27_gwm_quota}: {b27_gwm}.**',
          "+ [Keep weapons] **Keep weapons** -> vet_kai_pick",
          "+ [Undo last] **Undo last** -> b27_gwm_undo -> vet_gwm_pick",
          "+ [Back to disciplines] **Back to disciplines** -> vet_disc_review",
          "- (vet_kai_pick)",
          '{""}**Veteran: record your carried Kai Weapon (choose the one you possess from Book 21). Counts as a Special Item in addition to your two Weapons.**']
    L += _kai_choices("vet_kai_review", "Back to disciplines", "vet_disc_review")
    L += ["- (vet_kai_review)",
          '{""}**Carried Kai Weapon: {b27_kai_weapon_type} {b27_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**',
          "+ [Keep Kai Weapon] **Keep Kai Weapon** -> vet_weapons",
          "+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->",
          '    ~ b27_kai_weapon = ""', '    ~ b27_kai_weapon_type = ""',
          "    -> vet_kai_pick",
          "+ [Restart Veteran] **Restart Veteran** -> veteran_character",
          "- (vet_weapons)",
          '{""}**Veteran: carry up to 2 Weapons (Bow counts). ({weapons} Bow {b27_has_bow}.)**']
    vet_weapons = [("Axe", "Axe"), ("Sword", "Sword"), ("Dagger", "Dagger"), ("Mace", "Mace"),
                   ("Quarterstaff", "Quarterstaff"), ("Spear", "Spear"), ("Warhammer", "Warhammer"),
                   ("Broadsword", "Broadsword"), ("BoneSword", "Bone Sword")]
    for idx, (tok, lab) in enumerate(vet_weapons):
        page = 0 if idx < 4 else 1
        L += [f"+ {{ w_page == {page} and weapons ? {tok} }} [Drop {lab}] **Drop {lab}** ->",
              f"    ~ drop_weapon({tok})", "    -> vet_weapons",
              f"+ {{ w_page == {page} and not (weapons ? {tok}) and b27_wiz_weapons_total() < 2 }} [{lab}] **{lab}** ->",
              f"    ~ add_weapon({tok})", "    -> vet_weapons"]
    L += ["+ { w_page == 0 } [More weapons...] **More weapons...** ->",
          "    ~ w_page = 1", "    -> vet_weapons",
          "+ { w_page == 1 } [First weapons...] **First weapons...** ->",
          "    ~ w_page = 0", "    -> vet_weapons",
          "+ [Done] **Done** -> vet_bow",
          "+ [Back] **Back** -> vet_kai_review",
          "- (vet_bow)",
          "~ temp wiz_weap_bow = b27_wiz_weapons_total()",
          '{""}**Veteran: carry Bow? (counts to 2 Weapon slots, used {wiz_weap_bow}/2.)**',
          "+ { b27_has_bow == 1 or b27_wiz_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->",
          "    ~ b27_has_bow = 1", "    -> vet_quiver",
          "+ [No Bow] **No Bow** ->",
          "    ~ b27_has_bow = 0", "    -> vet_quiver",
          "+ [Back] **Back** -> vet_weapons",
          "- (vet_quiver)",
          '{""}**Veteran: carry Quiver (6 Arrows, Special Item)?**',
          "+ [Yes Quiver] **Yes Quiver** ->",
          "    ~ b27_has_quiver = 1", "    ~ b27_arrows = 6", "    -> vet_pack_rope",
          "+ [No Quiver] **No Quiver** ->",
          "    ~ b27_has_quiver = 0", "    ~ b27_arrows = 0", "    -> vet_pack_rope",
          "+ [Back] **Back** -> vet_bow",
          "- (vet_pack_rope)",
          "~ temp pack_now_rope = pack_used()",
          '{""}**Veteran: carry Rope? (Backpack Item, Pack {pack_now_rope}/10)**',
          "+ { has_backpack == 1 and (b27_has_rope == 1 or pack_used() + 1 <= pack_cap) } [Yes Rope] **Yes Rope** ->",
          "    ~ b27_has_rope = 1", "    -> vet_pack_flute",
          "+ [No Rope] **No Rope** ->",
          "    ~ b27_has_rope = 0", "    -> vet_pack_flute",
          "+ [Back] **Back** -> vet_quiver",
          "- (vet_pack_flute)",
          "~ temp pack_now_flute = pack_used()",
          '{""}**Veteran: carry Flute? (Backpack Item, Pack {pack_now_flute}/10)**',
          "+ { has_backpack == 1 and (b27_has_flute == 1 or pack_used() + 1 <= pack_cap) } [Yes Flute] **Yes Flute** ->",
          "    ~ b27_has_flute = 1", "    -> vet_pack_laumspur",
          "+ [No Flute] **No Flute** ->",
          "    ~ b27_has_flute = 0", "    -> vet_pack_laumspur",
          "+ [Back] **Back** -> vet_pack_rope",
          "- (vet_pack_laumspur)",
          "~ temp pack_now_laum = pack_used()",
          '{""}**Veteran: carry Laumspur Potion doses? (Backpack Item, 1 dose, +4 END after combat, Pack {pack_now_laum}/10)**',
          "+ { has_backpack == 1 and (b27_laumspur_potions > 0 or pack_used() + 1 <= pack_cap) } [Yes Laumspur] **Yes Laumspur** ->",
          "    ~ b27_laumspur_potions = 1", "    -> vet_meals",
          "+ [No Laumspur] **No Laumspur** ->",
          "    ~ b27_laumspur_potions = 0", "    -> vet_meals",
          "+ [Back] **Back** -> vet_pack_flute",
          "- (vet_meals)",
          "{ pack_used() > pack_cap:", "    ~ meals = meals - (pack_used() - pack_cap)", "}",
          "{ meals < 0:", "    ~ meals = 0", "}",
          "~ temp pack_now_vet = pack_used()",
          "~ temp max_meals_vet = pack_cap - (pack_now_vet - meals)",
          '{""}**Veteran: set Meals {meals} (0-{max_meals_vet}, Pack {pack_now_vet}/10).**']
    for lab, delta in (("-5", "- 5"), ("-1", "- 1"), ("+1", "+ 1"), ("+5", "+ 5")):
        L += [f"+ [Meals {lab}] **Meals {lab}** ->",
              f"    ~ meals = meals {delta}",
              "    { meals < 0:", "        ~ meals = 0", "    }",
              "    { pack_used() > pack_cap:",
              "        ~ meals = meals - (pack_used() - pack_cap)", "    }",
              "    -> vet_meals"]
    imp_print = ", ".join(f"{v.replace('b27_imp_', '').replace('_', ' ').title()} {{{v}}}" for v in IMP_VARS)
    L += ["+ [Keep Meals] **Keep Meals** -> vet_review",
          "+ [Back] **Back** -> vet_pack_laumspur",
          "- (vet_review)",
          "~ b27_sync_new_discs()",
          "{ LIST_COUNT(weapons) == 0 and b27_kai_weapon == \"\":",
          '    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**',
          "}",
          "{ b27_has_bow == 1 and b27_arrows == 0:",
          '    {""}**Warning: Bow without Quiver/Arrows - find a Quiver in the adventure.**',
          "}",
          "~ temp pack_now_review = pack_used()",
          '{""}**Veteran hero ready. Grand Master: {grand_master}. GWM {b27_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns, Weapons {weapons}. Bow {b27_has_bow}. Arrows {b27_arrows}. Kai Weapon {b27_kai_weapon_type} {b27_kai_weapon}. Meals {meals}, Pack {pack_now_review}/10, Special {special} (count {b27_special_count()} incl. toggles). Flute {b27_has_flute}.**']
    L += _rank_prints()
    L += ["+ [Keep hero] **Keep hero** -> vet_finish",
          "+ [Restart Veteran] **Restart Veteran** -> veteran_character",
          "+ [Back to Meals] **Back to Meals** -> vet_meals",
          "- (vet_finish)",
          "~ b27_sync_new_discs()",
          "~ lw_end = lw_end_max",
          "~ temp pack_now_finish = pack_used()",
          '{""}**Meals {meals}, Pack {pack_now_finish}/10, Special {special} (count {b27_special_count()} incl. toggles), Weapons {weapons}, Bow {b27_has_bow}, Arrows {b27_arrows}. Laumspur potion doses {b27_laumspur_potions}. Flute {b27_has_flute}. Kai Weapon {b27_kai_weapon_type} {b27_kai_weapon}.**',
          '{""}**Grand Master: {grand_master}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns.**',
          '{""}**Improved disciplines recorded (flags only, no mechanical effects): ' + imp_print + ".**"]
    L += _rank_prints()
    L += ["->->", "",
          "// Senior creation in print order (gamerulz stats -> discplnz 5-of-16 ->",
          "// GWM 1 -> equipmnt kit 5 -> Kai Weapon). Undo slots above the New",
          "// quotas serve the Veteran quotas. Pouch credited via b27_gain_gold",
          "// from gold = 0 (entry + reroll assign-over).",
          "=== new_character_new ===",
          "~ b27_wiz_reset()",
          "~ lw_cs = roll_rnt() + 25",
          "~ lw_end_max = roll_rnt() + 30",
          "~ lw_end = lw_end_max",
          "~ gold = 0",
          "~ b27_gain_gold(roll_rnt() + 20)",
          "~ temp page = 0", "~ temp wm_page = 0", "~ temp kit_page = 0",
          "~ temp kit_picks = 0", "~ temp kai_page = 0",
          "-> stats_stage",
          "- (stats_stage)",
          '{""}**Your COMBAT SKILL is {lw_cs}. Your ENDURANCE is {lw_end_max}. Your Belt Pouch holds {gold} Gold Crowns (maximum 50). Rank Kai Grand Master Senior.**',
          "+ [Back to path] **Back to path** -> choose_path",
          "+ [Keep stats] **Keep stats** -> name_stage",
          "+ [Reroll stats] **Reroll stats** ->",
          "    ~ lw_cs = roll_rnt() + 25",
          "    ~ lw_end_max = roll_rnt() + 30",
          "    ~ lw_end = lw_end_max",
          "    ~ gold = 0",
          "    ~ b27_gain_gold(roll_rnt() + 20)",
          "    -> stats_stage",
          "- (name_stage)",
          '{""}**Your Kai Name: create your own Kai name, or generate one from Table A (prefix) and Table B (suffix) with two picks from the Random Number Table.**',
          "+ [Back to stats] **Back to stats** -> stats_stage",
          "+ [Generate a Kai name] **Generate a Kai name** -> name_gen",
          "+ [Create my own Kai name] **Create my own Kai name** ->",
          '    ~ b27_kai_name = "your own Kai name"', "    -> pick",
          "- (name_gen)",
          "~ temp kai_name_pre = roll_rnt()",
          "~ temp kai_name_suf = roll_rnt()",
          '~ b27_kai_name = ""']
    prefixes = ["Swift", "Sun", "True", "Bold", "Moon", "Sword", "Wise", "Storm", "Rune", "Brave"]
    suffixes = ["Blade", "Fire", "Hawk", "Heart", "Friend", "Star", "Dancer", "Helm", "Strider", "Shield"]
    for i, w in enumerate(prefixes):
        L += [f"{{ kai_name_pre == {i}:", f'    ~ b27_kai_name = "{w}"', "}"]
    for i, w in enumerate(suffixes):
        L += [f"{{ kai_name_suf == {i}:", f'    ~ b27_kai_name = b27_kai_name + "{w}"', "}"]
    L += ['{""}**Your Kai name is {b27_kai_name}.**',
          "+ [Keep this name] **Keep this name** -> pick",
          "+ [Generate again] **Generate again** -> name_gen",
          "+ [Create my own Kai name] **Create my own Kai name** ->",
          '    ~ b27_kai_name = "your own Kai name"', "    -> pick",
          "+ [Back to name choices] **Back to name choices** -> name_stage",
          "- (pick)",
          "~ b27_sync_new_discs()",
          "// Clear stale GWM when Grand Weaponmastery absent (Back/Undo paths), BEFORE the quota divert.",
          "{ b27_has_gm(GrandWeaponmastery) == 0:"]
    L += _clear_gwm_undos()
    L += ["}",
          "{ LIST_COUNT(grand_master) >= 5:",
          "    -> review", "}",
          '{""}**Choose 5 Grand Master Disciplines. ({5 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}. Rank Kai Grand Master Senior.**']
    L += _disc_choices("pick")
    L += ["+ { b27_gm_can_undo(5) == 1 } [Undo last] **Undo last** -> b27_undo_gm -> pick",
          "+ [Back to stats] **Back to stats** -> stats_stage",
          "- (review)",
          "~ b27_sync_new_discs()",
          '{""}**Picked 5: {grand_master}. Rank Kai Grand Master Senior.**',
          "+ [Keep disciplines] **Keep disciplines** -> wm_check",
          "+ [Undo last] **Undo last** -> b27_undo_gm -> pick",
          "+ [Back to stats] **Back to stats** -> stats_stage",
          "- (wm_check)",
          "{ b27_has_gm(GrandWeaponmastery):",
          "    -> wm_pick",
          "- else:"]
    L += _clear_gwm_undos()
    L += ["    -> finish_kit", "}",
          "- (wm_pick)",
          "{ LIST_COUNT(b27_gwm) >= 1:",
          "    -> wm_review", "}",
          '{""}**Grand Weaponmastery: choose 1 weapon (Senior mastery). ({1 - LIST_COUNT(b27_gwm)} left.) Picked: {b27_gwm}.**']
    L += _gwm_choices("wm_pick")
    L += ["+ [Back to disciplines] **Back to disciplines** -> review",
          "- (wm_review)",
          '{""}**Grand Weaponmastery 1: {b27_gwm}.**',
          "+ [Keep weapons] **Keep weapons** -> finish_kit",
          "+ [Undo last] **Undo last** -> b27_gwm_undo -> wm_pick",
          "+ [Back to disciplines] **Back to disciplines** -> review",
          "- (finish_kit)",
          "~ b27_reset_gear()",
          "~ b27_sync_new_discs()",
          "~ kit_picks = 0", "~ kit_page = 0", "~ kai_page = 0",
          "-> armoury_pick",
          "- (armoury_pick)",
          "{ kit_picks >= 5:",
          "    -> kai_pick", "}",
          "~ temp pack_now_arm = pack_used()",
          "~ temp spec_now_arm = b27_special_count()",
          '{""}**Outfitting: choose 5 items, only two of which may be Weapons ({5 - kit_picks} left). Weapons {weapons}. Bow {b27_has_bow}. Arrows {b27_arrows}. Meals {meals}. Pack {pack_now_arm}/10. Special {special} (count {spec_now_arm} incl. toggles). Map/Backpack are not kit picks. The 2 Meals pick counts as one item but takes two Backpack spaces.**',
          # Page 0 in equipmnt order: Broadsword/Sword/Quiver/Flute/Dagger
          "+ { kit_page == 0 and not (weapons ? Broadsword) and b27_wiz_weapons_total() < 2 } [Broadsword (Weapons)] **Broadsword (Weapons)** ->",
          "    ~ add_weapon(Broadsword)", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 0 and not (weapons ? Sword) and b27_wiz_weapons_total() < 2 } [Sword (Weapons)] **Sword (Weapons)** ->",
          "    ~ add_weapon(Sword)", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 0 and b27_has_quiver == 0 } [Quiver (6 Arrows, Special)] **Quiver (6 Arrows, Special)** ->",
          "    ~ b27_has_quiver = 1", "    ~ b27_arrows = 6", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 0 and b27_has_flute == 0 and pack_used() + 1 <= pack_cap } [Flute (Backpack)] **Flute (Backpack)** ->",
          "    ~ b27_has_flute = 1", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 0 and not (weapons ? Dagger) and b27_wiz_weapons_total() < 2 } [Dagger (Weapons)] **Dagger (Weapons)** ->",
          "    ~ add_weapon(Dagger)", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          # Page 1 in equipmnt order: Axe/Bow/2 Meals/Rope/Laumspur potion
          "+ { kit_page == 1 and not (weapons ? Axe) and b27_wiz_weapons_total() < 2 } [Axe (Weapons)] **Axe (Weapons)** ->",
          "    ~ add_weapon(Axe)", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 1 and b27_can_take_bow() == 1 } [Bow (Weapons)] **Bow (Weapons)** ->",
          "    ~ b27_has_bow = 1", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 1 and meals == 0 and pack_used() + 2 <= pack_cap } [2 Meals] **2 Meals** ->",
          "    ~ add_meals(2)", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 1 and b27_has_rope == 0 and pack_used() + 1 <= pack_cap } [Rope (Backpack)] **Rope (Backpack)** ->",
          "    ~ b27_has_rope = 1", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 1 and b27_laumspur_potions == 0 and pack_used() + 1 <= pack_cap } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->",
          "    ~ b27_laumspur_potions = 1", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 0 } [More gear...] **More gear...** ->",
          "    ~ kit_page = 1", "    -> armoury_pick",
          "+ { kit_page == 0 } [Back to disciplines (kit picks reset).] **Back to disciplines (kit picks reset).** -> review",
          "+ { kit_page == 1 } [First gear...] **First gear...** ->",
          "    ~ kit_page = 0", "    -> armoury_pick",
          "+ { kit_page == 1 } [Back to disciplines (kit picks reset).] **Back to disciplines (kit picks reset).** -> review",
          "- (kai_pick)",
          '{""}**Kai Weapon: choose your own Kai Weapon, or generate one at random (pick from the Random Number Table). Each Kai Weapon adds +5 to your COMBAT SKILL when wielded and counts as a Special Item in addition to your two Weapons.**']
    L += _kai_choices("kai_review", "Back to disciplines (kit picks reset).", "review")
    # fix new-path kai paging targets inside _kai_choices already point at kai_pick; add Generate choice before review label
    L += ["+ [Generate at random] **Generate at random** -> kai_gen",
          "- (kai_review)",
          '{""}**Kai Weapon: {b27_kai_weapon_type} {b27_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**',
          "+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done",
          "+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->",
          '    ~ b27_kai_weapon = ""', '    ~ b27_kai_weapon_type = ""',
          "    -> kai_pick",
          "+ [Restart outfitting] **Restart outfitting** -> finish_kit",
          "- (kai_gen)",
          "~ temp kai_rnt = roll_rnt()",
          '~ b27_kai_weapon = ""', '~ b27_kai_weapon_type = ""']
    for i, (typ, nm) in enumerate(KAI_WEAPONS):
        L += [f"{{ kai_rnt == {i}:", f'    ~ b27_kai_weapon = "{nm}"', f'    ~ b27_kai_weapon_type = "{typ}"', "}"]
    L += ['{""}**Random Kai Weapon {kai_rnt}: {b27_kai_weapon_type} {b27_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**',
          "+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done",
          "+ [Generate again] **Generate again** -> kai_gen",
          "+ [Choose instead] **Choose instead** -> kai_pick",
          "- (armoury_done)",
          "~ lw_end = lw_end_max",
          "{ LIST_COUNT(weapons) == 0 and b27_kai_weapon == \"\":",
          '    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**',
          "}",
          "{ b27_has_bow == 1 and b27_arrows == 0:",
          '    {""}**Warning: Bow without Quiver/Arrows - take a Quiver in the kit or find one later in the adventure.**',
          "}",
          '{""}**Outfitting done. You keep a Backpack and a Map. Rank Kai Grand Master Senior.**',
          "~ temp pack_now_new = pack_used()",
          '{""}**Meals {meals}, Pack {pack_now_new}/10, Special {special} (count {b27_special_count()} incl. toggles), Weapons {weapons}, Bow {b27_has_bow}, Arrows {b27_arrows}, Flute {b27_has_flute}, Kai Weapon {b27_kai_weapon_type} {b27_kai_weapon}.**',
          '{""}**Grand Master: {grand_master}. GWM {b27_gwm}. Kai name {b27_kai_name}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns, Rank Kai Grand Master Senior.**',
          "+ [Keep hero] **Keep hero** ->->",
          "+ [Restart outfitting] **Restart outfitting** -> finish_kit",
          "+ [Restart New] **Restart New** -> new_character_new"]
    return "\n".join(L) + "\n"


def splice_wizard(errors):
    if not RULES.exists():
        errors.append("rules.ink missing")
        return
    text = read_text(RULES)
    block = build_wizard_block()
    wrapped = WIZ_BEGIN + "\n" + block + WIZ_END + "\n"
    if WIZ_BEGIN in text and WIZ_END in text:
        if text.count(WIZ_BEGIN) != 1 or text.count(WIZ_END) != 1:
            errors.append("rules.ink: P3 wizard markers must occur exactly once each")
            return
        pre, rest = text.split(WIZ_BEGIN, 1)
        _old, post = rest.split(WIZ_END, 1)
        if post.startswith("\n"):
            post = post[1:]
        new_text = pre + wrapped + post
    elif STUB_HEAD in text:
        _pre, _suffix = text.split(STUB_HEAD, 1)
        _extra = [ln for ln in _suffix.splitlines()
                  if ln.startswith("=== ") and "new_character" not in ln]
        if _extra:
            errors.append("rules.ink: P0 stub suffix carries non-stub knots "
                          "(%s); refusing to truncate" % (_extra[:3],))
            return
        new_text = _pre + wrapped
    else:
        errors.append("rules.ink: no P3 wizard markers and no P0 new_character stub head found")
        return
    if new_text != text:
        write_text(RULES, new_text)
        print("p3: wizard block spliced into rules.ink")


def _meal_gh_p3(sid):
    old_temp = "~ temp ate%d = b27_require_meal()\n" % sid
    new_temp = ("// P3: meal Grand Huntmastery hunt-first loud END "
                "(B27 P3 upgrade; eaten/starved prints already loud at P2, exits kept)\n" + old_temp)
    return [("str", old_temp, new_temp),
            ("str", '    {""}**Hunted a meal (Grand Huntmastery).**\n',
             '    {""}**Hunted a meal (Grand Huntmastery). (END: {lw_end})**\n')]


PATCHES = {sid: _meal_gh_p3(sid) for sid in MEAL_GH}


def generic_curing_pass(errors):
    gen_curing = []
    for fname in CHUNKS:
        pth = FULL / fname
        text = read_text(pth)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        for sid, _s, _e in spans:
            k = knots[sid]
            if "~ end_section_healing(0)" in k and "b27_curing_tick" not in k:
                if k.count("~ end_section_healing(0)") != 1:
                    errors.append(f"sect{sid} curing-tick found {k.count('~ end_section_healing(0)')}x (want 1x)")
                    continue
                if ("-> combat(" in k or "combat_temp(" in k or "combat_win_branch(" in k
                        or "combat_capped(" in k or "combat_threshold(" in k):
                    errors.append(f"sect{sid} curing-tick skipped: combat knot with healing(0)")
                    continue
                if sid in (82, 102):
                    # R1 boundary (B26 sect74 form): generic tick must
                    # land AFTER the hurried-healing -1 cost (cost-
                    # then-tick) -- at full END the head placement
                    # wastes the tick on the full guard (net max-1,
                    # curing_used unchanged) vs after-cost net max
                    # with used+1.
                    cost = "~ lw_end = lw_end - 1"
                    if k.count(cost) != 1:
                        errors.append(f"sect{sid} curing-tick found cost {k.count(cost)}x (want 1x)")
                        continue
                    k2 = k.replace("~ end_section_healing(0)",
                                   "~ end_section_healing(0)\n// P3: Curing +1/section non-combat (cap 10/adventure) [sect82/102 tick after -1 cost]", 1)
                    knots[sid] = k2.replace(cost, cost + "\n~ b27_curing_tick(0)", 1)
                else:
                    knots[sid] = k.replace("~ end_section_healing(0)",
                                       "~ end_section_healing(0)\n// P3: Curing +1/section non-combat (cap 10/adventure)\n~ b27_curing_tick(0)", 1)
                gen_curing.append(sid)
        out = [head] + [knots[sid] for sid, _s, _e in spans]
        new_text = "".join(out)
        if new_text != text:
            write_text(pth, new_text)
    print(f"p3: generic Curing knots count={len(gen_curing)}")
    return gen_curing


def audit_rules(errors):
    rules = read_text(RULES) if RULES.exists() else ""
    # Census vs rules.ink LIST declarations (fail-loud, B27 values):
    for list_name, want in (("GrandMaster", [d for d, _l in GM_DISCS]),
                            ("B27GWM", [d for d, _l in GWM_WEAPONS])):
        m = re.search(r"LIST " + list_name + r" = ([^\n]+)", rules)
        got = [x.strip() for x in m.group(1).split(",")] if m else []
        if got != want:
            errors.append(f"rules.ink LIST {list_name} {got} (want {want})")
    if len(KAI_WEAPONS) != 10 or len({nm for _ty, nm in KAI_WEAPONS}) != 10:
        errors.append(f"KAI_WEAPONS census {len(KAI_WEAPONS)} (want 10 unique)")
    if {v for _d, v in SUNLORD_IMP} - set(IMP_VARS):
        errors.append("SUNLORD_IMP vars outside IMP_VARS (Sun Lord adds no new flag VAR)")
    # Ladder formula census (c=0..6): disc 5+c, GWM 1+c, CS 25+c..34+c,
    # END 30+2c..39+2c, rank 5+c -- preset lines audited per-completion below.
    for need in ("{ b27_rank_level >= 6:", "{ b27_rank_level == 10:",
                 "function b27_require_meal", "function b27_gain_gold", "function b27_pay_gold",
                 "function b27_curing_tick", "{ b27_curing_used >= 10:",
                 "~ b27_curing_used = b27_curing_used + 1", "~ b27_curing_used = 0",
                 "function b27_wiz_reset", "function b27_reset_gear", "function b27_sync_new_discs",
                 "=== choose_path ===", "=== veteran_character ===", "=== new_character_new ===",
                 "- (vet_completions)", "Completed 1 previous adventure",
                 "Completed 2 previous adventures", "Completed 3 previous adventures",
                 "Completed 4 previous adventures", "Completed 5 previous adventures",
                 "Completed all 6 previous adventures",
                 "how many previous New Order adventures (Books 21-26)",
                 "({b27_cs_min}-{b27_cs_max})", "({b27_end_min}-{b27_end_max})",
                 "lw_cs < b27_cs_min", "lw_cs > b27_cs_max",
                 "lw_end_max < b27_end_min", "lw_end_max > b27_end_max",
                 "(0-50)", "~ b27_carried_gc = b27_carried_gc + 1", "~ b27_carried_gc = b27_carried_gc - 1",
                 "~ b27_fresh_gc = roll_rnt() + 20", "b27_gain_gold(total_gc_vet)",
                 "capped at {total_gc_vet} of 50 Gold Crowns; Belt Pouch {gold}/50 Gold Crowns",
                 "{ LIST_COUNT(grand_master) >= b27_disc_quota:",
                 "{ LIST_COUNT(grand_master) > b27_disc_quota:",
                 "{ LIST_COUNT(b27_gwm) > b27_gwm_quota:",
                 "{b27_disc_quota - LIST_COUNT(grand_master)}",
                 "b27_gm_can_undo(b27_disc_quota)", "b27_gm_can_undo(5)",
                 "{ LIST_COUNT(grand_master) >= 5:", "Choose 5 Grand Master Disciplines",
                 "{ LIST_COUNT(b27_gwm) >= b27_gwm_quota:", "choose {b27_gwm_quota} weapons",
                 "{b27_gwm_quota - LIST_COUNT(b27_gwm)}", "b27_gwm_can_undo(b27_gwm_quota)",
                 "Grand Weaponmastery {b27_gwm_quota}:",
                 "{ LIST_COUNT(b27_gwm) >= 1:", "choose 1 weapon (Senior mastery)",
                 "kit_picks >= 5", "choose 5 items, only two of which may be Weapons",
                 "({5 - kit_picks} left)", "[Flute (Backpack)]", "b27_can_take_bow() == 1",
                 "~ b27_has_quiver = 1", "~ b27_arrows = 6",
                 "~ b27_laumspur_potions = 1",
                 "Rank Kai Grand Master Sun Lord", "Rank Kai Grand Master Sun Knight", "Rank Kai Grand Master Guardian",
                 "Rank Kai Grand Master Defender", "Rank Kai Grand Master Sentinel",
                 "Rank Kai Grand Master Superior",
                 "{ b27_rank_level >= 10 and grand_master ? GrandNexus:",
                 "{ b27_rank_level >= 10 and grand_master ? KaiAlchemy:",
                 "~ b27_imp_grand_nexus = 1", "~ b27_imp_kai_alchemy = 1",
                 "function b27_is_sun_lord", "{ b27_rank_level == 11:",
                 "{ b27_rank_level >= 9 and grand_master ? GrandHuntmastery:",
                 "{ b27_rank_level >= 9 and grand_master ? KaiSurge:",
                 "{ b27_rank_level >= 9 and grand_master ? KaiScreen:",
                 "{ b27_rank_level >= 9 and grand_master ? MagiMagic:",
                 "- (vet_pack_rope)", "- (vet_pack_flute)", "- (vet_pack_laumspur)", "- (vet_meals)",
                 "~ b27_has_flute = 1", "~ b27_has_bow = 1",
                 '~ b27_kai_weapon = "Magnara"', '~ b27_kai_weapon = "Raumas"',
                 "~ temp kai_rnt = roll_rnt()", "~ b27_kai_name = \"Swift\""):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 wizard block first")
    for tok, _var in SUNLORD_IMP:
        if f"{{ b27_rank_level >= 11 and grand_master ? {tok}:" not in rules:
            errors.append(f"rules.ink missing Sun Lord re-assert gate for {tok}")
    if rules.count("~ pack_cap = 10") != 2:
        errors.append(f"rules.ink pack_cap=10 sites {rules.count('~ pack_cap = 10')}x (want 2: dispatcher + wiz_reset)")
    if rules.count("Rank Kai Grand Master Senior") != 5:
        errors.append(f"rules.ink Rank Senior prints {rules.count('Rank Kai Grand Master Senior')}x (want 5, New path only)")
    if rules.count("roll_rnt() + 25") != 2 or rules.count("roll_rnt() + 30") != 2:
        errors.append("rules.ink Senior roll sites !=2/2 (want entry+reroll assign-over)")
    if rules.count("b27_gain_gold(roll_rnt() + 20)") != 2:
        errors.append(f"rules.ink New GC pouch sites {rules.count('b27_gain_gold(roll_rnt() + 20)')}x (want 2)")
    if "~ add_gold(" in rules:
        errors.append("rules.ink contains banned ~ add_gold( (toolkit pouch helper; use b27_gain_gold)")
    for _bad in ("~ b27_has_eye_of_lhaz = 1", "~ b27_has_claw_of_naar = 1",
                 "~ b27_has_tiger_ring = 1", "~ b27_has_red_key = 1",
                 "~ b27_has_poghlam = 1"):
        if _bad in rules:
            errors.append(f"rules.ink wizard must NOT pre-grant story-only toggle {_bad} (sect-side takes only)")
    if "~ b27_has_bag_of_holding" in rules:
        errors.append("rules.ink references Bag of Holding state (B27 P2 has none; no invented Bag)")
    # Per-completion presets (c=1..6), each exactly once.
    for c in range(1, 7):
        for need in (f"~ b27_wiz_completions = {c}\n", f"~ b27_disc_quota = {5 + c}\n",
                     f"~ b27_gwm_quota = {1 + c}\n", f"~ b27_cs_min = {25 + c}\n",
                     f"~ b27_cs_max = {34 + c}\n", f"~ b27_end_min = {30 + 2 * c}\n",
                     f"~ b27_end_max = {39 + 2 * c}\n", f"~ b27_rank_level = {5 + c}\n",
                     f"~ lw_cs = {25 + c}\n", f"~ lw_end_max = {30 + 2 * c}\n"):
            if rules.count(need) != 1:
                errors.append(f"rules.ink completion-{c} preset {need.strip()!r} x{rules.count(need)} (want 1)")
    # Kit order slice: equipmnt Broadsword-first order on both pages.
    seg = rules[rules.find("- (armoury_pick)"):]
    seg = seg[:seg.find("- (kai_pick)")] if "- (kai_pick)" in seg else seg
    order = ["[Broadsword (Weapons)]", "[Sword (Weapons)]", "[Quiver (6 Arrows, Special)]",
             "[Flute (Backpack)]", "[Dagger (Weapons)]", "[Axe (Weapons)]", "[Bow (Weapons)]",
             "[2 Meals]", "[Rope (Backpack)]", "[Laumspur Potion (1 dose)]"]
    pos = [seg.find(o) for o in order]
    if any(p < 0 for p in pos) or pos != sorted(pos):
        errors.append(f"rules.ink kit order wrong (equipmnt Broadsword-first wanted): {list(zip(order, pos))}")
    # Stale-GWM clear must precede the quota divert in both disc pickers.
    for anchor in ("- (pick)", "- (vet_disc)"):
        seg2 = rules[rules.find(anchor):]
        seg2 = seg2[:1200]
        clear_at = seg2.find("{ b27_has_gm(GrandWeaponmastery) == 0:")
        quota_at = seg2.find("{ LIST_COUNT(grand_master) >=")
        if clear_at < 0 or quota_at < 0 or clear_at > quota_at:
            errors.append(f"rules.ink stale-GWM clear not before quota divert at {anchor} (clear {clear_at}, quota {quota_at})")
    # Improved flags: each mentioned exactly x5 (decl, wiz_reset, sync set-1,
    # sync set-0, vet_finish print); Sun Lord re-asserted vars x6 (extra
    # >=11 set-1, no else; gate line names the discipline token).
    _sunlord_vars = {v for _d, v in SUNLORD_IMP}
    for var in IMP_VARS:
        _want_imp = 6 if var in _sunlord_vars else 5
        if rules.count(var) != _want_imp:
            errors.append(f"rules.ink {var} mentions {rules.count(var)}x (want {_want_imp})")
        if f"~ {var} = 1" not in rules:
            errors.append(f"rules.ink {var} never set to 1 by sync")
    # Reset-union audit: every declared b27_* VAR (+ grand_master/retained)
    # assigned in the reset span (b27_reset_gear .. b27_sync_new_discs).
    declared = re.findall(r"^VAR (b27_\w+|grand_master|retained)\b", rules, re.M)
    a = rules.find("=== function b27_reset_gear() ===")
    b = rules.find("=== function b27_sync_new_discs() ===")
    span = rules[a:b] if 0 <= a < b else ""
    for var in sorted(set(declared)):
        if f"~ {var} =" not in span:
            errors.append(f"rules.ink reset-union: {var} declared but never reset in b27_reset_gear/b27_wiz_reset span")
    if declared and len(set(declared)) < 60:
        errors.append(f"rules.ink VAR inventory suspiciously small ({len(set(declared))} unique)")
    return rules


def audit_chunks(errors):
    tables = {}
    all_text = ""
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        all_text += text
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    meal_knots = sorted(sid for sid, k in tables.items() if "b27_require_meal()" in k)
    if meal_knots != MEAL_GH:
        errors.append(f"chunks meal knots {meal_knots} (want {MEAL_GH})")
    for sid in MEAL_GH:
        if "**Hunted a meal (Grand Huntmastery). (END: {lw_end})**" not in tables.get(sid, ""):
            errors.append(f"sect{sid} hunted print not loud-END upgraded")
        if "// P3: meal Grand Huntmastery hunt-first loud END" not in tables.get(sid, ""):
            errors.append(f"sect{sid} missing P3 meal marker")
    h0 = sum(k.count("~ end_section_healing(0)") for k in tables.values())
    h1 = sum(k.count("~ end_section_healing(1)") for k in tables.values())
    ticks = sum(k.count("~ b27_curing_tick(0)") for k in tables.values())
    print(f"p3: healing(0)={h0} healing(1)={h1} curing_ticks={ticks}")
    if ticks != h0:
        errors.append(f"chunks curing ticks {ticks}x != healing(0) {h0}x")
    for sid, k in tables.items():
        if "~ end_section_healing(0)" in k and "b27_curing_tick" not in k:
            errors.append(f"sect{sid} healing(0) without curing tick")
        if "~ end_section_healing(1)" in k and "b27_curing_tick" in k:
            errors.append(f"sect{sid} healing(1) knot carries curing tick (want disjoint)")
    for var in IMP_VARS:
        if var in all_text:
            errors.append(f"chunks read {var} (imp flags-only: no sect readers at P3)")
    if "~ b27_has_eye_of_lhaz = 1" in all_text:
        errors.append("chunks pre-grant Eye of Lhaz (no acquisition in B27; gate-only VAR)")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p3: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    _deferred = {"immunity": 4, "temp-mods": 3, "evade-deferred": 1}
    for k, v in counts.items():
        if k not in _deferred or v not in (0, _deferred[k]):
            errors.append(f"P3 TODO remaining {dict(sorted(counts.items()))} (want only P5-owned 8 or cleared)")


def main():
    errors = []
    splice_wizard(errors)
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P3 marker (bug)",
                              draft_hint="run draft.py --book 27 first (then enrich_p1, enrich_p2)")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    _missing = report_missing(PATCHES, set(patched) | set(skipped), errors)
    if _missing:
        errors.append("p3: sections not in draft: %s" % (_missing,))
    print(f"p3: patched={sorted(patched)} skipped={sorted(skipped)}")
    generic_curing_pass(errors)
    audit_rules(errors)
    audit_chunks(errors)
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
