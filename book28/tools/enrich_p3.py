#!/usr/bin/env python3
"""P3 creation wizard + meal/Curing upgrades for Book 28 (idempotent).

Re-derived for B28 from B28 front matter Dec 12 (fail-loud in
_check_source below; decisions.log p3-*): gamerulz (RNT+25 CS,
RNT+30 END, +1 CS / +2 END / +1 Grand Master discipline per
completion, Books 21-27 completed), discplnz (10 retained prior
Kai/Magnakai disciplines incl. Curing; 16 Grand Master
disciplines), equipmnt (kit pick-5 max-2-Weapons in
Broadsword-first order, Kai Weapon table x10, pouch RNT+20
cap 50, pack 10 / Special 12), levels (Senior..Sun Thane
ladder order over Books 21-27), imprvdsc (9 tiers incl. Sun
Thane top tier; flags-only per ruling D), kainame (Tables A/B).
Extended 7 paths -> 8 paths (completions 0-7; Sun Thane rank
12 NEW vs B27 Sun Lord 11): disc quota 5+c, GWM quota 1+c,
CS 25+c..34+c, END 30+2c..39+2c, rank_level 5+c (top c=7:
12 discs, CS 32-41, END 44-53). Form mirrors B27 P3 (see that
file + decisions); B28 adaptations: completions max 7 and the
Sun Thane tier (imprvdsc + sync re-assert + rank prints),
B28 P2 state resets (pack_toggles/special_toggles/took flags
censused from rules.ink), meals sects 7/9/89/97/154/295,
generic Curing tick on every healing(0) knot (heal-cost sects
{29:1,98:3,210:1,241:2,285:1} tick-after-cost, R1 census).

This pass (1) generates/splices the wizard block into rules.ink
between the P3 WIZARD markers, replacing the P0/P2 new_character
stub (P2 helpers + combat stub above the markers stay intact),
(2) upgrades the 6 GH-exempt meal sects (7/9/89/97/154/295)
hunted prints to loud END form (eaten/starved already loud at
P2), (3) audits heal-cost sects x5 {29:1,98:3,210:1,241:2,285:1}
(fail-loud sentence census; tick lands after the cost line),
and (4) wires the generic Curing tick (discplnz Curing: +1 END
per non-combat section, cap 10/adventure, via retained
RetCuring), and (5) fail-loud audits the rules/chunk census
(8-path quotas/bounds, kit order, imp flags-only incl. the Sun
Thane re-assert tier, reset-union completeness over every
declared b28_* VAR, wizard never pre-grants story-only toggles).

Idempotent: wizard splice replaces between markers; meal/
Curing knots carrying // P3: markers skip. Fails loudly (exit 1).
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK28 = HERE.parent
FULL = BOOK28 / "build" / "full"
CHUNKS = book_paths(BOOK28).chunks
RULES = BOOK28 / "rules.ink"
SRC = BOOK28.parent / "Materials" / BOOK28.name.replace("book", "", 1)  # placeholder, replaced below

# Source dir from book.json materials_dir.
import json as _json
with open(BOOK28 / "book.json", encoding="utf-8") as _fh:
    _BJ = _json.load(_fh)
SRC = BOOK28.parent / "Materials" / _BJ["materials_dir"] / _BJ["source_subdir"]

MARKER = "// P3:"
WIZ_BEGIN = "// P3 WIZARD BEGIN"
WIZ_END = "// P3 WIZARD END"
STUB_HEAD = "=== new_character ===\n~ pack_cap = 10"

MEAL_GH = [7, 9, 89, 97, 154, 295]
TEMP_MODS = [39, 63, 72, 77, 82, 106, 115, 143, 174, 179, 200, 224]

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

# (token, label) LIST B28GWM order (10, paged 5+5).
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

# P2 backpack toggles (reset in b28_reset_gear; sect-side takes only
# for the story-only ones -- wizard grants Rope/Flute/Laumspur only).
PACK_TOGGLES = ["b28_has_rope", "b28_has_flute", "b28_has_sabito_root",
                "b28_has_andui_flask", "b28_has_rice_wine",
                "b28_has_gallowbrush", "b28_has_ashexa"]
# P2 special toggles incl. cap-exempt + weapon adjunct (reset only).
SPECIAL_TOGGLES = ["b28_has_tome_of_tzu", "b28_has_arrow_of_atonement",
                   "b28_has_xi_die", "b28_has_angsei", "b28_has_kirusami"]
TOOK_FLAGS = ["b28_took87_laumspur", "b28_took227_meals",
              "b28_armoury_page", "b28_took237_arrows"]

# Improved-discipline tiers (imprvdsc, 9 tiers): (gate, [(disc, imp var)...]).
IMP_TIERS = [
    ("veteran_mode == 1", [
        ("AnimalMastery", "b28_imp_animal_mastery"),
        ("Assimilance", "b28_imp_assimilance"),
        ("Astrology", "b28_imp_astrology"),
        ("Herbmastery", "b28_imp_herbmastery"),
        ("Elementalism", "b28_imp_elementalism"),
        ("Bardsmanship", "b28_imp_bardsmanship"),
    ]),
    ("b28_rank_level >= 7", [
        ("GrandWeaponmastery", "b28_imp_grand_weaponmastery"),
        ("GrandPathsmanship", "b28_imp_grand_pathsmanship"),
    ]),
    ("b28_rank_level >= 8", [
        ("Deliverance", "b28_imp_deliverance"),
        ("Telegnosis", "b28_imp_telegnosis"),
    ]),
    ("b28_rank_level >= 9", [
        ("GrandHuntmastery", "b28_imp_grand_huntmastery"),
        ("KaiSurge", "b28_imp_kai_surge"),
        ("KaiScreen", "b28_imp_kai_screen"),
        ("MagiMagic", "b28_imp_magi_magic"),
    ]),
    ("b28_rank_level >= 10", [
        ("GrandNexus", "b28_imp_grand_nexus"),
        ("KaiAlchemy", "b28_imp_kai_alchemy"),
    ]),
]
IMP_VARS = [v for _g, pairs in IMP_TIERS for _d, v in pairs]
# imprvdsc Sun Lord dt list (source order): all vars already in IMP_VARS.
SUNLORD_IMP = [
    ("GrandWeaponmastery", "b28_imp_grand_weaponmastery"),
    ("Herbmastery", "b28_imp_herbmastery"),
    ("Assimilance", "b28_imp_assimilance"),
    ("GrandHuntmastery", "b28_imp_grand_huntmastery"),
    ("KaiSurge", "b28_imp_kai_surge"),
    ("Telegnosis", "b28_imp_telegnosis"),
    ("MagiMagic", "b28_imp_magi_magic"),
    ("Bardsmanship", "b28_imp_bardsmanship"),
]
# imprvdsc Sun Thane dt list (source order): all vars already in IMP_VARS.
SUNTHANE_IMP = [
    ("Astrology", "b28_imp_astrology"),
    ("AnimalMastery", "b28_imp_animal_mastery"),
    ("GrandHuntmastery", "b28_imp_grand_huntmastery"),
    ("Deliverance", "b28_imp_deliverance"),
    ("Elementalism", "b28_imp_elementalism"),
    ("GrandPathsmanship", "b28_imp_grand_pathsmanship"),
    ("KaiScreen", "b28_imp_kai_screen"),
    ("KaiAlchemy", "b28_imp_kai_alchemy"),
]


def _maintext(name):
    p = SRC / name
    if not p.exists():
        raise SystemExit(f"p3: source front matter missing: {p}")
    t = p.read_text(encoding="utf-8", errors="ignore")
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"(?i)&(ndash|mdash|rsquo|lsquo|rdquo|ldquo|nbsp);", " ", t)
    t = re.sub(r"\s+", " ", t)
    return t


def _check_source():
    """Fail-loud B28 ladder census from source front matter."""
    gr = _maintext("gamerulz.htm")
    for need in ("Add 25 to the number you picked", "Add 30 to this number",
                 "Books 21", "27)", "+1 to your basic COMBAT SKILL",
                 "+2 to your basic ENDURANCE"):
        if need not in gr:
            raise SystemExit(f"p3: gamerulz.htm missing token {need!r}")
    if "Books 21" not in gr or "27" not in gr:
        raise SystemExit("p3: gamerulz.htm completions range 21-27 not found")
    _gr_digits = re.findall(r"\d+", gr)
    if _gr_digits != ["0", "25", "7", "32", "30", "8", "38", "21", "27",
                      "2", "1", "2", "10", "2", "1", "2", "1998", "1998"]:
        raise SystemExit(f"p3: gamerulz.htm digit sequence drift: {_gr_digits}")
    lev = _maintext("levels.htm")
    order = ["Kai Grand Master Senior", "Kai Grand Master Superior",
             "Kai Grand Sentinel", "Kai Grand Defender", "Kai Grand Guardian",
             "Sun Knight", "Sun Lord", "Sun Thane", "Grand Thane",
             "Grand Crown", "Sun Prince"]
    pos = [lev.find(x) for x in order]
    if "Kai Supreme Master" not in lev:
        raise SystemExit("p3: levels.htm Kai Supreme Master missing")
    if any(p < 0 for p in pos) or pos != sorted(pos):
        raise SystemExit(f"p3: levels.htm rank order wrong: {list(zip(order, pos))}")
    imp = _maintext("imprvdsc.htm")
    for tier in ("Kai Grand Master Superior", "Kai Grand Sentinel",
                 "Kai Grand Defender", "Kai Grand Guardian", "Sun Knight",
                 "Sun Lord", "Sun Thane"):
        if tier not in imp:
            raise SystemExit(f"p3: imprvdsc.htm tier {tier!r} missing")
    _lord = imp.find("Sun Lord If you are")
    _thane = imp.find("Sun Thane If you are")
    if _lord < 0 or _thane < 0 or _thane < _lord:
        raise SystemExit("p3: imprvdsc.htm Sun Lord/Sun Thane order wrong")
    eq = _maintext("equipmnt.htm")
    for need in ("add 20 to the number you have picked", "Fifty is the maximum",
                 "maximum of ten", "maximum number of Special Items",
                 "maximum number of Weapons that you can carry is two",
                 "six Arrows", "only one dose"):
        if need.lower() not in eq.lower():
            raise SystemExit(f"p3: equipmnt.htm missing token {need!r}")
    for _typ, nm in KAI_WEAPONS:
        if nm not in eq:
            raise SystemExit(f"p3: equipmnt.htm Kai Weapon {nm!r} missing")
    for item in ("Broadsword", "Sword", "Quiver", "Flute", "Dagger", "Axe",
                 "Bow", "2 Meals", "Rope", "Potion of Laumspur"):
        if item not in eq:
            raise SystemExit(f"p3: equipmnt.htm kit item {item!r} missing")
    disc = _maintext("discplnz.htm")
    for label in ("Weaponmastery", "Animal Control", "Curing", "Invisibility",
                  "Huntmastery", "Pathsmanship", "Psi-surge", "Psi-screen",
                  "Nexus", "Divination",
                  "Grand Weaponmastery", "Animal Mastery", "Deliverance",
                  "Assimilance", "Grand Huntmastery", "Grand Pathsmanship",
                  "Kai-surge", "Kai-screen", "Grand Nexus", "Telegnosis",
                  "Magi-magic", "Kai-alchemy", "Astrology", "Herbmastery",
                  "Elementalism", "Bardsmanship"):
        if label not in disc:
            raise SystemExit(f"p3: discplnz.htm discipline {label!r} missing")
    if "1 ENDURANCE point for every numbered section" not in disc:
        raise SystemExit("p3: discplnz.htm Curing tick sentence missing")
    if "limited to 10 per adventure" not in disc:
        raise SystemExit("p3: discplnz.htm Curing cap 10 missing")
    sect36 = _maintext("sect36.htm")
    if "rank of Sun Knight" not in sect36 or "up to that of Kai Grand Guardian" not in sect36:
        raise SystemExit("p3: sect36.htm Sun Knight/Guardian partition missing")
    kn = _maintext("kainame.htm")
    for w in ("Swift", "Blade", "Brave", "Shield"):
        if w not in kn:
            raise SystemExit(f"p3: kainame.htm token {w!r} missing")
    print("p3: source ladder verified (gamerulz/levels/discplnz/imprvdsc/equipmnt/sect36/kainame)")


def _learn_undo(list_var, undo_prefix, slots, learn_name, undo_name, disc_param):
    out = [f"=== {learn_name}({disc_param}) ===",
           f"~ temp n = LIST_COUNT({list_var})"]
    for i in range(slots):
        arg = disc_param
        out += [f"{{ n == {i}:", f"    ~ {undo_prefix}{i + 1} = {arg}", "}"]
    out += [f"{{ n < {slots}:", f"    ~ {list_var} += {disc_param}", "}", "->->", "", f"=== {undo_name} ===",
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
    q = chr(34) * 2
    out = [prefix + "{ b28_rank_level >= 12:", prefix + "{" + q + "}**Rank Kai Grand Master Sun Thane.**", prefix + "}"]
    out += [prefix + "{ b28_rank_level == 11:", prefix + "{" + q + "}**Rank Kai Grand Master Sun Lord.**", prefix + "}"]
    out += [prefix + "{ b28_rank_level == 10:", prefix + "{" + q + "}**Rank Kai Grand Master Sun Knight.**", prefix + "}"]
    for lvl, nm in ((9, "Guardian"), (8, "Defender"), (7, "Sentinel")):
        out += [prefix + f"{{ b28_rank_level == {lvl}:",
                prefix + "{" + q + "}**Rank Kai Grand Master " + nm + ".**", prefix + "}"]
    out += [prefix + "{ b28_rank_level <= 6:", prefix + "{" + q + "}**Rank Kai Grand Master Superior.**", prefix + "}"]
    return out


def _disc_choices(target):
    out = []
    for idx, (tok, label) in enumerate(GM_DISCS):
        page = idx // 4
        out.append(f"+ {{ page == {page} and not b28_has_gm({tok}) }} [{label}] **{label}** -> b28_learn_gm({tok}) -> {target}")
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
        out.append(f"+ {{ wm_page == {page} and not (b28_gwm ? {tok}) }} [{label}] **{label}** -> b28_gwm_learn({tok}) -> {target}")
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
        out.append(f'    ~ b28_kai_weapon = "{nm}"')
        out.append(f'    ~ b28_kai_weapon_type = "{typ}"')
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
    return [indent + "~ b28_gwm = ()"] + [f"{indent}~ b28_gwm_undo{k} = ()" for k in range(1, 9)]


def build_wizard_block():
    L = []
    L += [
        "// ---------- P3(B28): creation wizard (generated by enrich_p3.py; do not hand-edit between the markers) ----------",
        "// Retained prior Kai disciplines (discplnz: proficient in all basic Kai/Magnakai disciplines);",
        "// the Curing tick reads RetCuring. Undo stacks serve the max quotas (GM 12 / GWM 8).",
        "LIST Retained = RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination",
        "VAR retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)",
        "VAR b28_undo1 = ()", "VAR b28_undo2 = ()", "VAR b28_undo3 = ()", "VAR b28_undo4 = ()",
        "VAR b28_undo5 = ()", "VAR b28_undo6 = ()", "VAR b28_undo7 = ()", "VAR b28_undo8 = ()",
        "VAR b28_undo9 = ()", "VAR b28_undo10 = ()", "VAR b28_undo11 = ()", "VAR b28_undo12 = ()",
        "VAR b28_gwm_undo1 = ()", "VAR b28_gwm_undo2 = ()", "VAR b28_gwm_undo3 = ()",
        "VAR b28_gwm_undo4 = ()", "VAR b28_gwm_undo5 = ()", "VAR b28_gwm_undo6 = ()",
        "VAR b28_gwm_undo7 = ()", "VAR b28_gwm_undo8 = ()",
        "VAR b28_vet_pouch_raw = -1",
        "VAR b28_wiz_completions = 0", "VAR b28_disc_quota = 5", "VAR b28_gwm_quota = 1",
        "VAR b28_cs_min = 25", "VAR b28_cs_max = 34", "VAR b28_end_min = 30", "VAR b28_end_max = 39",
        "VAR b28_carried_gc = 0", "VAR b28_fresh_gc = 0",
        'VAR b28_kai_name = ""', "VAR b28_curing_used = 0",
    ]
    _seen = set()
    for _v in IMP_VARS:
        if _v not in _seen:
            _seen.add(_v)
            L.append(f"VAR {_v} = 0")
    L += [
        "",
        "=== function b28_has_retained(d) ===",
        "~ return retained ? d",
        "",
        "=== function b28_gwm_with_kai_type() ===",
        "// Interface for the P5 combat clone (Grand Weaponmastery held for",
        "// the wielded Kai Weapon TYPE; Short Sword mastery counts for a",
        "// Sword-type Kai Weapon). No P2 sect reader. R2: name guard --",
        "// the sect139 steal restores name-only (sects12/128), so the",
        "// retained TYPE must not grant the bonus while name is empty",
        "// (b28_kai_term possession-guard form).",
        "{ b28_has_gm(GrandWeaponmastery) == 0:",
        "    ~ return 0",
        "}",
        '{ b28_kai_weapon == "":',
        "    ~ return 0",
        "}",
        '{ b28_kai_weapon_type == "Axe" and b28_gwm ? GWM_Axe:',
        "    ~ return 1",
        "}",
        '{ b28_kai_weapon_type == "Sword" and b28_gwm ? GWM_Sword:',
        "    ~ return 1",
        "}",
        '{ b28_kai_weapon_type == "Sword" and b28_gwm ? GWM_ShortSword:',
        "    ~ return 1",
        "}",
        '{ b28_kai_weapon_type == "Broadsword" and b28_gwm ? GWM_Broadsword:',
        "    ~ return 1",
        "}",
        "~ return 0",
        "",
        "=== function b28_curing_tick(fought) ===",
        "// P3(B28): Curing restores 1 END per section passed through with no",
        "// further combat, max 10 END per adventure (discplnz Curing entry).",
        "// Wired by the enrich_p3 generic pass on every healing(0) knot.",
        "{ lw_dead == 1:",
        "    ~ return 0",
        "}",
        "{ fought != 0:",
        "    ~ return 0",
        "}",
        "{ b28_has_retained(RetCuring) == 0:",
        "    ~ return 0",
        "}",
        "{ lw_end >= lw_end_max:",
        "    ~ return 0",
        "}",
        "{ b28_curing_used >= 10:",
        "    ~ return 0",
        "}",
        "~ lw_end = lw_end + 1",
        "~ b28_curing_used = b28_curing_used + 1",
        "~ return 1",
        "",
        "=== function b28_reset_gear() ===",
        "~ weapons = ()", "~ pack = ()", "~ meals = 0", "~ special = (Map)",
        "~ has_backpack = 1", "~ laumspur = 0", "~ healing_potion = 0",
        "~ laumspur_potion = 0", "~ red_laumspur = 0", "~ potion_active = 0",
        "~ alether_active = 0", "~ b28_has_bow = 0", "~ b28_arrows = 0",
        '~ b28_kai_weapon = ""', '~ b28_kai_weapon_type = ""', '~ b28_kai_weapon_lost = ""',
        "~ b28_has_quiver = 0",
    ]
    L += [f"~ {v} = 0" for v in PACK_TOGGLES + SPECIAL_TOGGLES]
    L += ["~ b28_laumspur_potions = 0", "~ b28_klorva_doses = 0",
          "~ b28_last_starve = 3", '~ b28_lost_item = ""']
    L += [f"~ {v} = 0" for v in TOOK_FLAGS]
    # P5(B28): combat-state clears (creation reset; per-combat exits
    # clear via b28_clear_combat_flags in the P5 rules section).
    # Added with the P5 pass so the reset-union audit stays green
    # on post-P5 rules.ink (B27 P5 form).
    L += ["~ b28_kai_named_delta = 0", "~ b28_combat_cs_mod = 0",
          "~ b28_foe_cs_mod = 0", "~ b28_ignore_eloss_rounds = 0",
          "~ b28_kai_weapon_loss = 0",
          "~ b28_kai_surge = 0", "~ b28_kai_bonus = 8", "~ b28_kai_cost = 1",
          "~ b28_deliverance_used = 0"]
    L += ["~ return 1", "",
          "=== function b28_wiz_reset() ===",
          "~ disciplines = ()", "~ grand_master = ()", "~ b28_gwm = ()",
          "~ retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)",
          "~ veteran_mode = 0", "~ lw_dead = 0", "~ suppress_unarmed = 0",
          "~ lw_cs = 25", "~ lw_end_max = 30", "~ lw_end = 30",
          '~ combat_result = ""', "~ potion_active = 0", "~ double_eloss = 0",
          "~ baknar_oil = 0", "~ bone_rib_plus = 0", "~ capped_foe_end = 0",
          "~ alether_active = 0", "~ just_ate = 0", "~ last_rnt = 0", "~ last_ratio = 0",
          "~ last_save = 0", "~ got_238_token = 0", "~ cart_won = 0", "~ got_327_papers = 0",
          "~ kalkoth1_end = 0", "~ kalkoth2_end = 0", "~ kalkoth3_end = 0",
          "~ kalkoth_was2 = 0", "~ kalkoth_foe_end = 0", "~ ws_weapon = Sword",
          "~ creation_bonus = -1",
          "~ undo1 = ()", "~ undo2 = ()", "~ undo3 = ()", "~ undo4 = ()",
          "~ undo5 = ()", "~ undo6 = ()", "~ undo7 = ()"]
    L += [f"~ b28_undo{k} = ()" for k in range(1, 13)]
    L += [f"~ b28_gwm_undo{k} = ()" for k in range(1, 9)]
    L += ["~ b28_vet_pouch_raw = -1",
          "~ b28_wiz_completions = 0", "~ b28_disc_quota = 5", "~ b28_gwm_quota = 1",
          "~ b28_cs_min = 25", "~ b28_cs_max = 34", "~ b28_end_min = 30", "~ b28_end_max = 39",
          "~ b28_carried_gc = 0", "~ b28_fresh_gc = 0", "~ gold = 0",
          "~ b28_rank_level = 5", "~ b28_curing_used = 0", '~ b28_kai_name = ""',
          "~ v10_red = 0", "~ v10_orange = 0", "~ v10_green = 0", "~ v10_black = 0"]
    L += [f"~ {v} = 0" for v in IMP_VARS]
    L += ["~ b28_reset_gear()", "~ pack_cap = 10", "~ return 1", "",
          "=== function b28_sync_new_discs() ===",
          "// Improved-discipline flags only (ruling D; imprvdsc tiers, cumulative):",
          "// Superior tier on any veteran path, then Sentinel/Defender/Guardian",
          "// tiers gated on rank, then the Sun Knight tier (Grand Nexus and",
          "// Kai-alchemy flags; its Grand Weaponmastery, Grand Pathsmanship,",
          "// Deliverance, Telegnosis, Astrology and Bardsmanship entries share",
          "// the cumulative flags above), then the Sun Lord tier re-asserted",
          "// below with no else branch, then the Sun Thane tier re-asserted",
          "// below with no else branch (its 8 imprvdsc disciplines share",
          "// cumulative flags; setting 1 at rank >= 12 never clears a",
          "// lower-tier flag). No sect/combat reader consumes them."]
    for gate, pairs in IMP_TIERS:
        for tok, var in pairs:
            L += [f"{{ {gate} and grand_master ? {tok}:",
                  f"    ~ {var} = 1", "- else:", f"    ~ {var} = 0", "}"]
    for tok, var in SUNLORD_IMP:
        L += [f"{{ b28_rank_level >= 11 and grand_master ? {tok}:",
              f"    ~ {var} = 1", "}"]
    for tok, var in SUNTHANE_IMP:
        L += [f"{{ b28_rank_level >= 12 and grand_master ? {tok}:",
              f"    ~ {var} = 1", "}"]
    L += ["~ return 1", ""]
    L += _can_undo("grand_master", "b28_gm_can_undo")
    L += _learn_undo("grand_master", "b28_undo", 12, "b28_learn_gm", "b28_undo_gm", "d")
    L += _can_undo("b28_gwm", "b28_gwm_can_undo")
    L += _learn_undo("b28_gwm", "b28_gwm_undo", 8, "b28_gwm_learn", "b28_gwm_undo", "w")
    L += [
        "=== function b28_wiz_weapons_total() ===",
        "~ return LIST_COUNT(weapons) + b28_has_bow",
        "",
        "=== function b28_can_take_bow() ===",
        "{ b28_has_bow == 1:", "    ~ return 0", "}",
        "{ b28_wiz_weapons_total() >= 2:", "    ~ return 0", "}",
        "~ return 1", "",
        "=== new_character ===",
        "// Creation dispatcher: pack cap 10 set here and again in b28_wiz_reset.",
        "~ pack_cap = 10",
        "-> choose_path ->",
        "->->", "",
        "=== choose_path ===",
        '{"\"}**New hero, or Veteran hero from completed Books 21-27?**',
        "+ [New hero] **New hero** ->",
        "    ~ veteran_mode = 0", "    -> new_character_new ->", "    ->->",
        "+ [Veteran hero] **Veteran hero** ->",
        "    ~ veteran_mode = 1", "    -> veteran_character ->", "    ->->",
        "",
        "// Veteran: manual reconstruction of a completer of Books 21-27 (no",
        "// cross-book save import): completions 1-7 set disc quota 5+c, GWM",
        "// quota 1+c, CS stepper 25-34 folded +1/completion, END stepper",
        "// 30-39 folded +2/completion, rank_level 5+c (Superior/Sentinel/",
        "// Defender/Guardian/Sun Knight/Sun Lord/Sun Thane). Carried Gold Crowns stepper 0-50",
        "// plus one fresh pouch roll RNT+20 capped 50, carried Kai Weapon",
        "// picker, Weapons <=2 + Bow/Quiver, Pack Rope/Flute/1 Laumspur dose/",
        "// Meals stepper. NO kit repick, NO pocket-Specials pages (B28 P2",
        "// declared no carryover specials beyond Quiver/Kai Weapon/kit toggles; none invented).",
        "=== veteran_character ===",
        "~ b28_wiz_reset()", "~ veteran_mode = 1",
        "~ temp page = 0", "~ temp wm_page = 0", "~ temp w_page = 0", "~ temp kai_page = 0",
        "-> vet_completions",
        "- (vet_completions)",
        '{"\"}**Veteran: how many previous New Order adventures (Books 21-27) have you completed? Each completion adds 1 Grand Master Discipline (quota 5 + completions), +1 COMBAT SKILL and +2 ENDURANCE (folded into the steppers below), and 1 additional Grand Weaponmastery weapon if you hold that Discipline. One completion: Superior rank (6 Disciplines). Two completions: Sentinel rank (7 Disciplines). Three completions: Defender rank (8 Disciplines). Four completions: Guardian rank (9 Disciplines). Five completions: Sun Knight rank (10 Disciplines). Six completions: Sun Lord rank (11 Disciplines). Seven completions: Sun Thane rank (12 Disciplines).**',
    ]
    for c in range(1, 8):
        label = ("Completed 1 previous adventure" if c == 1 else
                 "Completed all 7 previous adventures" if c == 7 else
                 f"Completed {c} previous adventures")
        L += [f"+ [{label}] **{label}** ->",
              f"    ~ b28_wiz_completions = {c}",
              f"    ~ b28_disc_quota = {5 + c}",
              f"    ~ b28_gwm_quota = {1 + c}",
              f"    ~ b28_cs_min = {25 + c}",
              f"    ~ b28_cs_max = {34 + c}",
              f"    ~ b28_end_min = {30 + 2 * c}",
              f"    ~ b28_end_max = {39 + 2 * c}",
              f"    ~ b28_rank_level = {5 + c}",
              f"    ~ lw_cs = {25 + c}",
              f"    ~ lw_end_max = {30 + 2 * c}",
              f"    ~ lw_end = {30 + 2 * c}",
              "    { LIST_COUNT(grand_master) > b28_disc_quota:",
              "        ~ grand_master = ()",
              ] + [f"        ~ b28_undo{k} = ()" for k in range(1, 13)] + [
              "    }",
              "    { LIST_COUNT(b28_gwm) > b28_gwm_quota:",
              "        ~ b28_gwm = ()",
              ] + [f"        ~ b28_gwm_undo{k} = ()" for k in range(1, 9)] + [
              "    }",
              "    ~ b28_sync_new_discs()",
              "    -> vet_cs"]
    L += [
        "+ [Back to path] **Back to path** -> choose_path",
        "- (vet_cs)",
        '{"\"}**Veteran: set COMBAT SKILL {lw_cs} ({b28_cs_min}-{b28_cs_max}). Carried from your completed adventure(s), +1 per completion folded in for the new rank.**',
    ]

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

    L += stepper_choices("CS", "lw_cs", "b28_cs_min", "b28_cs_max", False, "vet_cs")
    L += ["+ [Keep CS] **Keep CS** -> vet_end",
          "+ [Back to completions] **Back to completions** -> vet_completions",
          "- (vet_end)",
          '{"\"}**Veteran: set ENDURANCE {lw_end_max} ({b28_end_min}-{b28_end_max}). Carried from your completed adventure(s), +2 per completion folded in for the new rank.**']
    L += stepper_choices("END", "lw_end_max", "b28_end_min", "b28_end_max", True, "vet_end")
    L += ["+ [Keep END] **Keep END** -> vet_gold",
          "+ [Back] **Back** -> vet_cs",
          "- (vet_gold)",
          '{"\"}**Veteran: set carried Gold Crowns {b28_carried_gc} (0-50), the Gold Crowns in your Belt Pouch at the end of your completed adventure. (On Keep, carried + fresh roll is capped at the 50-Gold-Crown Belt Pouch maximum.)**']
    for lab, delta in (("-5", "- 5"), ("-1", "- 1"), ("+1", "+ 1"), ("+5", "+ 5")):
        L += [f"+ [Gold {lab}] **Gold {lab}** ->",
              f"    ~ b28_carried_gc = b28_carried_gc {delta}",
              "    { b28_carried_gc < 0:", "        ~ b28_carried_gc = 0", "    }",
              "    { b28_carried_gc > 50:", "        ~ b28_carried_gc = 50", "    }",
              "    -> vet_gold"]
    L += [
        "+ [Keep Gold] **Keep Gold** -> vet_pouch",
        "+ [Back] **Back** -> vet_end",
        "- (vet_pouch)",
        "{ b28_fresh_gc == 0:",
        "    ~ b28_fresh_gc = roll_rnt() + 20",
        "}",
        "~ gold = 0",
        "~ temp total_gc_vet = b28_carried_gc + b28_fresh_gc",
        "{ total_gc_vet > 50:",
        "    ~ total_gc_vet = 50",
        "}",
        "~ temp gold_gain_vet = b28_gain_gold(total_gc_vet)",
        "{ (b28_carried_gc + b28_fresh_gc) != b28_vet_pouch_raw:",
        "    ~ b28_vet_pouch_raw = b28_carried_gc + b28_fresh_gc",
        '    {"\"}**Pouch +{gold_gain_vet} Gold Crowns (carried {b28_carried_gc} Gold Crowns + fresh roll {b28_fresh_gc} Gold Crowns, capped at {total_gc_vet} of 50 Gold Crowns; Belt Pouch {gold}/50 Gold Crowns).**',
        "}",
        "-> vet_disc",
        "- (vet_disc)",
        "~ b28_sync_new_discs()",
        "// Clear stale GWM when Grand Weaponmastery absent (Back/Undo paths), BEFORE the quota divert.",
        "{ b28_has_gm(GrandWeaponmastery) == 0:",
    ]
    L += _clear_gwm_undos()
    L += ["}",
          "{ LIST_COUNT(grand_master) >= b28_disc_quota:",
          "    -> vet_disc_review", "}",
          '{"\"}**Veteran: choose {b28_disc_quota} Grand Master Disciplines (5 carried + {b28_wiz_completions} new, one per completed adventure). ({b28_disc_quota - LIST_COUNT(grand_master)} left.) Picked: {grand_master}.**']
    L += _rank_prints()
    L += _disc_choices("vet_disc")
    L += ["+ { b28_gm_can_undo(b28_disc_quota) == 1 } [Undo last] **Undo last** -> b28_undo_gm -> vet_disc",
          "+ [Back to Gold] **Back to Gold** -> vet_gold",
          "- (vet_disc_review)",
          "~ b28_sync_new_discs()"]
    L += ["{ b28_rank_level >= 12:", '{"\"}**Picked {b28_disc_quota}: {grand_master}. Rank Kai Grand Master Sun Thane.**', "}",
          "{ b28_rank_level == 11:", '{"\"}**Picked {b28_disc_quota}: {grand_master}. Rank Kai Grand Master Sun Lord.**', "}",
          "{ b28_rank_level == 10:", '{"\"}**Picked {b28_disc_quota}: {grand_master}. Rank Kai Grand Master Sun Knight.**', "}",
          "{ b28_rank_level == 9:", '{"\"}**Picked {b28_disc_quota}: {grand_master}. Rank Kai Grand Master Guardian.**', "}",
          "{ b28_rank_level == 8:", '{"\"}**Picked {b28_disc_quota}: {grand_master}. Rank Kai Grand Master Defender.**', "}",
          "{ b28_rank_level == 7:", '{"\"}**Picked {b28_disc_quota}: {grand_master}. Rank Kai Grand Master Sentinel.**', "}",
          "{ b28_rank_level <= 6:", '{"\"}**Picked {b28_disc_quota}: {grand_master}. Rank Kai Grand Master Superior.**', "}",
          "+ [Keep disciplines] **Keep disciplines** -> vet_gwm_check",
          "+ [Undo last] **Undo last** -> b28_undo_gm -> vet_disc",
          "+ [Back to Gold] **Back to Gold** -> vet_gold",
          "- (vet_gwm_check)",
          "{ b28_has_gm(GrandWeaponmastery):",
          "    -> vet_gwm_pick",
          "- else:"]
    L += _clear_gwm_undos()
    L += ["    -> vet_kai_pick", "}",
          "- (vet_gwm_pick)",
          "{ LIST_COUNT(b28_gwm) >= b28_gwm_quota:",
          "    -> vet_gwm_review", "}",
          '{"\"}**Grand Weaponmastery: choose {b28_gwm_quota} weapons (1 Senior mastery + {b28_wiz_completions} additional distinct weapon(s), one per completed adventure). ({b28_gwm_quota - LIST_COUNT(b28_gwm)} left.) Picked: {b28_gwm}.**']
    L += _gwm_choices("vet_gwm_pick")
    L += ["+ { b28_gwm_can_undo(b28_gwm_quota) == 1 } [Undo last] **Undo last** -> b28_gwm_undo -> vet_gwm_pick",
          "+ [Back to disciplines] **Back to disciplines** -> vet_disc_review",
          "- (vet_gwm_review)",
          '{"\"}**Grand Weaponmastery {b28_gwm_quota}: {b28_gwm}.**',
          "+ [Keep weapons] **Keep weapons** -> vet_kai_pick",
          "+ [Undo last] **Undo last** -> b28_gwm_undo -> vet_gwm_pick",
          "+ [Back to disciplines] **Back to disciplines** -> vet_disc_review",
          "- (vet_kai_pick)",
          '{"\"}**Veteran: record your carried Kai Weapon (choose the one you possess from Book 21). Counts as a Special Item in addition to your two Weapons.**']
    L += _kai_choices("vet_kai_review", "Back to disciplines", "vet_disc_review")
    L += ["- (vet_kai_review)",
          '{"\"}**Carried Kai Weapon: {b28_kai_weapon_type} {b28_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**',
          "+ [Keep Kai Weapon] **Keep Kai Weapon** -> vet_weapons",
          "+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->",
          '    ~ b28_kai_weapon = ""', '    ~ b28_kai_weapon_type = ""',
          "    -> vet_kai_pick",
          "+ [Restart Veteran] **Restart Veteran** -> veteran_character",
          "- (vet_weapons)",
          '{"\"}**Veteran: carry up to 2 Weapons (Bow counts). ({weapons} Bow {b28_has_bow}.)**']
    vet_weapons = [("Axe", "Axe"), ("Sword", "Sword"), ("Dagger", "Dagger"), ("Mace", "Mace"),
                   ("Quarterstaff", "Quarterstaff"), ("Spear", "Spear"), ("Warhammer", "Warhammer"),
                   ("Broadsword", "Broadsword"), ("BoneSword", "Bone Sword")]
    for idx, (tok, lab) in enumerate(vet_weapons):
        page = 0 if idx < 4 else 1
        L += [f"+ {{ w_page == {page} and weapons ? {tok} }} [Drop {lab}] **Drop {lab}** ->",
              f"    ~ drop_weapon({tok})", "    -> vet_weapons",
              f"+ {{ w_page == {page} and not (weapons ? {tok}) and b28_wiz_weapons_total() < 2 }} [{lab}] **{lab}** ->",
              f"    ~ add_weapon({tok})", "    -> vet_weapons"]
    L += ["+ { w_page == 0 } [More weapons...] **More weapons...** ->",
          "    ~ w_page = 1", "    -> vet_weapons",
          "+ { w_page == 1 } [First weapons...] **First weapons...** ->",
          "    ~ w_page = 0", "    -> vet_weapons",
          "+ [Done] **Done** -> vet_bow",
          "+ [Back] **Back** -> vet_kai_review",
          "- (vet_bow)",
          "~ temp wiz_weap_bow = b28_wiz_weapons_total()",
          '{"\"}**Veteran: carry Bow? (counts to 2 Weapon slots, used {wiz_weap_bow}/2.)**',
          "+ { b28_has_bow == 1 or b28_wiz_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->",
          "    ~ b28_has_bow = 1", "    -> vet_quiver",
          "+ [No Bow] **No Bow** ->",
          "    ~ b28_has_bow = 0", "    -> vet_quiver",
          "+ [Back] **Back** -> vet_weapons",
          "- (vet_quiver)",
          '{"\"}**Veteran: carry Quiver (6 Arrows, Special Item)?**',
          "+ [Yes Quiver] **Yes Quiver** ->",
          "    ~ b28_has_quiver = 1", "    ~ b28_arrows = 6", "    -> vet_pack_rope",
          "+ [No Quiver] **No Quiver** ->",
          "    ~ b28_has_quiver = 0", "    ~ b28_arrows = 0", "    -> vet_pack_rope",
          "+ [Back] **Back** -> vet_bow",
          "- (vet_pack_rope)",
          "~ temp pack_now_rope = pack_used()",
          '{"\"}**Veteran: carry Rope? (Backpack Item, Pack {pack_now_rope}/10)**',
          "+ { has_backpack == 1 and (b28_has_rope == 1 or pack_used() + 1 <= pack_cap) } [Yes Rope] **Yes Rope** ->",
          "    ~ b28_has_rope = 1", "    -> vet_pack_flute",
          "+ [No Rope] **No Rope** ->",
          "    ~ b28_has_rope = 0", "    -> vet_pack_flute",
          "+ [Back] **Back** -> vet_quiver",
          "- (vet_pack_flute)",
          "~ temp pack_now_flute = pack_used()",
          '{"\"}**Veteran: carry Flute? (Backpack Item, Pack {pack_now_flute}/10)**',
          "+ { has_backpack == 1 and (b28_has_flute == 1 or pack_used() + 1 <= pack_cap) } [Yes Flute] **Yes Flute** ->",
          "    ~ b28_has_flute = 1", "    -> vet_pack_laumspur",
          "+ [No Flute] **No Flute** ->",
          "    ~ b28_has_flute = 0", "    -> vet_pack_laumspur",
          "+ [Back] **Back** -> vet_pack_rope",
          "- (vet_pack_laumspur)",
          "~ temp pack_now_laum = pack_used()",
          '{"\"}**Veteran: carry Laumspur Potion doses? (Backpack Item, 1 dose, +4 END after combat, Pack {pack_now_laum}/10)**',
          "+ { has_backpack == 1 and (b28_laumspur_potions > 0 or pack_used() + 1 <= pack_cap) } [Yes Laumspur] **Yes Laumspur** ->",
          "    ~ b28_laumspur_potions = 1", "    -> vet_meals",
          "+ [No Laumspur] **No Laumspur** ->",
          "    ~ b28_laumspur_potions = 0", "    -> vet_meals",
          "+ [Back] **Back** -> vet_pack_flute",
          "- (vet_meals)",
          "{ pack_used() > pack_cap:",
          "    ~ meals = meals - (pack_used() - pack_cap)", "}",
          "{ meals < 0:", "    ~ meals = 0", "}",
          "~ temp pack_now_vet = pack_used()",
          "~ temp max_meals_vet = pack_cap - (pack_now_vet - meals)",
          '{"\"}**Veteran: set Meals {meals} (0-{max_meals_vet}, Pack {pack_now_vet}/10).**']
    for lab, delta in (("-5", "- 5"), ("-1", "- 1"), ("+1", "+ 1"), ("+5", "+ 5")):
        L += [f"+ [Meals {lab}] **Meals {lab}** ->",
              f"    ~ meals = meals {delta}",
              "    { meals < 0:", "        ~ meals = 0", "    }",
              "    { pack_used() > pack_cap:",
              "        ~ meals = meals - (pack_used() - pack_cap)", "    }",
              "    -> vet_meals"]
    imp_print = ", ".join(f"{v.replace('b28_imp_', '').replace('_', ' ').title()} {{{v}}}" for v in IMP_VARS)
    L += ["+ [Keep Meals] **Keep Meals** -> vet_review",
          "+ [Back] **Back** -> vet_pack_laumspur",
          "- (vet_review)",
          "~ b28_sync_new_discs()",
          "{ LIST_COUNT(weapons) == 0 and b28_kai_weapon == \"\":",
          '    {"\"}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**',
          "}",
          "{ b28_has_bow == 1 and b28_arrows == 0:",
          '    {"\"}**Warning: Bow without Quiver/Arrows - find a Quiver in the adventure.**',
          "}",
          "~ temp pack_now_review = pack_used()",
          '{"\"}**Veteran hero ready. Grand Master: {grand_master}. GWM {b28_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns, Weapons {weapons}. Bow {b28_has_bow}. Arrows {b28_arrows}. Kai Weapon {b28_kai_weapon_type} {b28_kai_weapon}. Meals {meals}, Pack {pack_now_review}/10, Special {special} (count {b28_special_count()} incl. toggles). Flute {b28_has_flute}.**']
    L += _rank_prints()
    L += ["+ [Keep hero] **Keep hero** -> vet_finish",
          "+ [Restart Veteran] **Restart Veteran** -> veteran_character",
          "+ [Back to Meals] **Back to Meals** -> vet_meals",
          "- (vet_finish)",
          "~ b28_sync_new_discs()",
          "~ lw_end = lw_end_max",
          "~ temp pack_now_finish = pack_used()",
          '{"\"}**Meals {meals}, Pack {pack_now_finish}/10, Special {special} (count {b28_special_count()} incl. toggles), Weapons {weapons}, Bow {b28_has_bow}, Arrows {b28_arrows}. Laumspur potion doses {b28_laumspur_potions}. Flute {b28_has_flute}. Kai Weapon {b28_kai_weapon_type} {b28_kai_weapon}.**',
          '{"\"}**Grand Master: {grand_master}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns.**',
          '{"\"}**Improved disciplines recorded (flags only, no mechanical effects): ' + imp_print + ".**"]
    L += _rank_prints()
    L += ["->->", "",
          "// Senior creation in print order (gamerulz stats -> discplnz 5-of-16 ->",
          "// GWM 1 -> equipmnt kit 5 -> Kai Weapon). Undo slots above the New",
          "// quotas serve the Veteran quotas. Pouch credited via b28_gain_gold",
          "// from gold = 0 (entry + reroll assign-over).",
          "=== new_character_new ===",
          "~ b28_wiz_reset()",
          "~ lw_cs = roll_rnt() + 25",
          "~ lw_end_max = roll_rnt() + 30",
          "~ lw_end = lw_end_max",
          "~ gold = 0",
          "~ b28_gain_gold(roll_rnt() + 20)",
          "~ temp page = 0", "~ temp wm_page = 0", "~ temp kit_page = 0",
          "~ temp kit_picks = 0", "~ temp kai_page = 0",
          "-> stats_stage",
          "- (stats_stage)",
          '{"\"}**Your COMBAT SKILL is {lw_cs}. Your ENDURANCE is {lw_end_max}. Your Belt Pouch holds {gold} Gold Crowns (maximum 50). Rank Kai Grand Master Senior.**',
          "+ [Back to path] **Back to path** -> choose_path",
          "+ [Keep stats] **Keep stats** -> name_stage",
          "+ [Reroll stats] **Reroll stats** ->",
          "    ~ lw_cs = roll_rnt() + 25",
          "    ~ lw_end_max = roll_rnt() + 30",
          "    ~ lw_end = lw_end_max",
          "    ~ gold = 0",
          "    ~ b28_gain_gold(roll_rnt() + 20)",
          "    -> stats_stage",
          "- (name_stage)",
          '{"\"}**Your Kai Name: create your own Kai name, or generate one from Table A (prefix) and Table B (suffix) with two picks from the Random Number Table.**',
          "+ { b28_kai_name != \"\" } [Keep this name] **Keep this name** -> pick",
          "+ [Back to stats] **Back to stats** -> stats_stage",
          "+ [Generate a Kai name] **Generate a Kai name** -> name_gen",
          "+ [Create my own Kai name] **Create my own Kai name** ->",
          '    ~ b28_kai_name = "your own Kai name"', "    -> pick",
          "- (name_gen)",
          "~ temp kai_name_pre = roll_rnt()",
          "~ temp kai_name_suf = roll_rnt()",
          '~ b28_kai_name = ""']
    prefixes = ["Swift", "Sun", "True", "Bold", "Moon", "Sword", "Wise", "Storm", "Rune", "Brave"]
    suffixes = ["Blade", "Fire", "Hawk", "Heart", "Friend", "Star", "Dancer", "Helm", "Strider", "Shield"]
    for i, w in enumerate(prefixes):
        L += [f"{{ kai_name_pre == {i}:", f'    ~ b28_kai_name = "{w}"', "}"]
    for i, w in enumerate(suffixes):
        L += [f"{{ kai_name_suf == {i}:", f'    ~ b28_kai_name = b28_kai_name + "{w}"', "}"]
    L += ['{"\"}**Your Kai name is {b28_kai_name}.**',
          "+ [Keep this name] **Keep this name** -> pick",
          "+ [Generate again] **Generate again** -> name_gen",
          "+ [Create my own Kai name] **Create my own Kai name** ->",
          '    ~ b28_kai_name = "your own Kai name"', "    -> pick",
          "+ [Back to name choices] **Back to name choices** -> name_stage",
          "- (pick)",
          "~ b28_sync_new_discs()",
          "// Clear stale GWM when Grand Weaponmastery absent (Back/Undo paths), BEFORE the quota divert.",
          "{ b28_has_gm(GrandWeaponmastery) == 0:"]
    L += _clear_gwm_undos()
    L += ["}",
          "{ LIST_COUNT(grand_master) >= 5:",
          "    -> review", "}",
          '{"\"}**Choose 5 Grand Master Disciplines. ({5 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}. Rank Kai Grand Master Senior.**']
    L += _disc_choices("pick")
    L += ["+ { b28_gm_can_undo(5) == 1 } [Undo last] **Undo last** -> b28_undo_gm -> pick",
          "+ [Back to stats] **Back to stats** -> stats_stage",
          "- (review)",
          "~ b28_sync_new_discs()",
          '{"\"}**Picked 5: {grand_master}. Rank Kai Grand Master Senior.**',
          "+ [Keep disciplines] **Keep disciplines** -> wm_check",
          "+ [Undo last] **Undo last** -> b28_undo_gm -> pick",
          "+ [Back to stats] **Back to stats** -> stats_stage",
          "- (wm_check)",
          "{ b28_has_gm(GrandWeaponmastery):",
          "    -> wm_pick",
          "- else:"]
    L += _clear_gwm_undos()
    L += ["    -> finish_kit", "}",
          "- (wm_pick)",
          "{ LIST_COUNT(b28_gwm) >= 1:",
          "    -> wm_review", "}",
          '{"\"}**Grand Weaponmastery: choose 1 weapon (Senior mastery). ({1 - LIST_COUNT(b28_gwm)} left.) Picked: {b28_gwm}.**']
    L += _gwm_choices("wm_pick")
    L += ["+ [Back to disciplines] **Back to disciplines** -> review",
          "- (wm_review)",
          '{"\"}**Grand Weaponmastery 1: {b28_gwm}.**',
          "+ [Keep weapons] **Keep weapons** -> finish_kit",
          "+ [Undo last] **Undo last** -> b28_gwm_undo -> wm_pick",
          "+ [Back to disciplines] **Back to disciplines** -> review",
          "- (finish_kit)",
          "~ b28_reset_gear()",
          "~ b28_sync_new_discs()",
          "~ kit_picks = 0", "~ kit_page = 0", "~ kai_page = 0",
          "-> armoury_pick",
          "- (armoury_pick)",
          "{ kit_picks >= 5:",
          "    -> kai_pick", "}",
          "~ temp pack_now_arm = pack_used()",
          "~ temp spec_now_arm = b28_special_count()",
          '{"\"}**Outfitting: choose 5 items, only two of which may be Weapons ({5 - kit_picks} left). Weapons {weapons}. Bow {b28_has_bow}. Arrows {b28_arrows}. Meals {meals}. Pack {pack_now_arm}/10. Special {special} (count {spec_now_arm} incl. toggles). Map/Backpack are not kit picks. The 2 Meals pick counts as one item but takes two Backpack spaces.**',
          "+ { kit_page == 0 and not (weapons ? Broadsword) and b28_wiz_weapons_total() < 2 } [Broadsword (Weapons)] **Broadsword (Weapons)** ->",
          "    ~ add_weapon(Broadsword)", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 0 and not (weapons ? Sword) and b28_wiz_weapons_total() < 2 } [Sword (Weapons)] **Sword (Weapons)** ->",
          "    ~ add_weapon(Sword)", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 0 and b28_has_quiver == 0 } [Quiver (6 Arrows, Special)] **Quiver (6 Arrows, Special)** ->",
          "    ~ b28_has_quiver = 1", "    ~ b28_arrows = 6", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 0 and b28_has_flute == 0 and pack_used() + 1 <= pack_cap } [Flute (Backpack)] **Flute (Backpack)** ->",
          "    ~ b28_has_flute = 1", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 0 and not (weapons ? Dagger) and b28_wiz_weapons_total() < 2 } [Dagger (Weapons)] **Dagger (Weapons)** ->",
          "    ~ add_weapon(Dagger)", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 1 and not (weapons ? Axe) and b28_wiz_weapons_total() < 2 } [Axe (Weapons)] **Axe (Weapons)** ->",
          "    ~ add_weapon(Axe)", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 1 and b28_can_take_bow() == 1 } [Bow (Weapons)] **Bow (Weapons)** ->",
          "    ~ b28_has_bow = 1", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 1 and meals == 0 and pack_used() + 2 <= pack_cap } [2 Meals] **2 Meals** ->",
          "    ~ add_meals(2)", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 1 and b28_has_rope == 0 and pack_used() + 1 <= pack_cap } [Rope (Backpack)] **Rope (Backpack)** ->",
          "    ~ b28_has_rope = 1", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 1 and b28_laumspur_potions == 0 and pack_used() + 1 <= pack_cap } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->",
          "    ~ b28_laumspur_potions = 1", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 0 } [More gear...] **More gear...** ->",
          "    ~ kit_page = 1", "    -> armoury_pick",
          "+ { kit_page == 0 } [Back to disciplines (kit picks reset).] **Back to disciplines (kit picks reset).** -> review",
          "+ { kit_page == 1 } [First gear...] **First gear...** ->",
          "    ~ kit_page = 0", "    -> armoury_pick",
          "+ { kit_page == 1 } [Back to disciplines (kit picks reset).] **Back to disciplines (kit picks reset).** -> review",
          "- (kai_pick)",
          '{"\"}**Kai Weapon: choose your own Kai Weapon, or generate one at random (pick from the Random Number Table). Each Kai Weapon adds +5 to your COMBAT SKILL when wielded and counts as a Special Item in addition to your two Weapons.**']
    L += _kai_choices("kai_review", "Back to disciplines (kit picks reset).", "review")
    L += ["+ [Generate at random] **Generate at random** -> kai_gen",
          "- (kai_review)",
          '{"\"}**Kai Weapon: {b28_kai_weapon_type} {b28_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**',
          "+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done",
          "+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->",
          '    ~ b28_kai_weapon = ""', '    ~ b28_kai_weapon_type = ""',
          "    -> kai_pick",
          "+ [Restart outfitting] **Restart outfitting** -> finish_kit",
          "- (kai_gen)",
          "~ temp kai_rnt = roll_rnt()",
          '~ b28_kai_weapon = ""', '~ b28_kai_weapon_type = ""']
    for i, (typ, nm) in enumerate(KAI_WEAPONS):
        L += [f"{{ kai_rnt == {i}:", f'    ~ b28_kai_weapon = "{nm}"', f'    ~ b28_kai_weapon_type = "{typ}"', "}"]
    L += ['{"\"}**Random Kai Weapon {kai_rnt}: {b28_kai_weapon_type} {b28_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**',
          "+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done",
          "+ [Generate again] **Generate again** -> kai_gen",
          "+ [Choose instead] **Choose instead** -> kai_pick",
          "- (armoury_done)",
          "~ lw_end = lw_end_max",
          "{ LIST_COUNT(weapons) == 0 and b28_kai_weapon == \"\":",
          '    {"\"}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**',
          "}",
          "{ b28_has_bow == 1 and b28_arrows == 0:",
          '    {"\"}**Warning: Bow without Quiver/Arrows - take a Quiver in the kit or find one later in the adventure.**',
          "}",
          '{"\"}**Outfitting done. You keep a Backpack and a Map. Rank Kai Grand Master Senior.**',
          "~ temp pack_now_new = pack_used()",
          '{"\"}**Meals {meals}, Pack {pack_now_new}/10, Special {special} (count {b28_special_count()} incl. toggles), Weapons {weapons}, Bow {b28_has_bow}, Arrows {b28_arrows}, Flute {b28_has_flute}, Kai Weapon {b28_kai_weapon_type} {b28_kai_weapon}.**',
          '{"\"}**Grand Master: {grand_master}. GWM {b28_gwm}. Kai name {b28_kai_name}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns, Rank Kai Grand Master Senior.**',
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
        if WIZ_END not in rest:
            errors.append("rules.ink: P3 WIZARD END not after BEGIN")
            return
        _old, post = rest.split(WIZ_END, 1)
        if post.startswith("\n"):
            post = post[1:]
        elif post.startswith("\r\n"):
            post = post[2:]
        new_text = pre + wrapped + post
    elif STUB_HEAD in text:
        _pre, _suffix = text.split(STUB_HEAD, 1)
        _extra = [ln for ln in _suffix.splitlines()
                  if ln.startswith("=== ") and "new_character" not in ln]
        if _extra:
            errors.append("rules.ink: P0 stub suffix carries non-stub knots "
                          "(%s); refusing to truncate" % (_extra[:3],))
            return
        # Stub had no trailing content after END marker in P0/P2 form;
        # pre keeps everything before BEGIN (stub head sits after BEGIN,
        # so _pre still contains BEGIN unless stub form lacks markers).
        if WIZ_BEGIN in _pre:
            _pre = _pre.split(WIZ_BEGIN, 1)[0] + WIZ_BEGIN + "\n"
        new_text = _pre + block + WIZ_END + "\n"
    else:
        # R2: BEGIN without END and without the P0 stub head is a
        # corrupt/truncated file, not the P0/P2 stub form (handled by
        # the STUB_HEAD branch above). Refuse to truncate the tail.
        errors.append("rules.ink: P3 wizard BEGIN without END or P0 stub head (refusing to truncate)")
        return
    # Helper-name uniqueness guard (no duplicate helpers).
    for _fn in ("b28_has_retained", "b28_gwm_with_kai_type", "b28_curing_tick",
                "b28_reset_gear", "b28_wiz_reset", "b28_sync_new_discs",
                "b28_learn_gm", "b28_undo_gm", "b28_gwm_learn", "b28_gwm_undo",
                "b28_wiz_weapons_total", "b28_can_take_bow", "b28_gm_can_undo",
                "b28_gwm_can_undo"):
        # R2: fail-loud exactly-once (was a vacuous pass). Learn helpers
        # are tunnels with args (=== b28_learn_gm(d) ===), so count
        # both the function and arg-tunnel definition forms.
        _ndef = (new_text.count(f"=== function {_fn}(")
                 + new_text.count(f"=== {_fn}(")
                 + new_text.count(f"=== {_fn} ==="))
        if _ndef != 1:
            errors.append(f"rules.ink: helper {_fn} definitions {_ndef} (want 1)")
    if new_text != text:
        write_text(RULES, new_text)
        print("p3: wizard block spliced into rules.ink")


def _meal_gh_p3(sid):
    old_temp = "~ temp ate%d = b28_require_meal()\n" % sid
    new_temp = ("// P3: meal Grand Huntmastery hunt-first loud END "
                "(B28 P3 upgrade; eaten/starved prints already loud at P2, exits kept)\n" + old_temp)
    return [("str", old_temp, new_temp),
            ("str", '    {""}**Hunted a meal (Grand Huntmastery).**\n',
             '    {""}**Hunted a meal (Grand Huntmastery). (END: {lw_end})**\n')]


PATCHES = {sid: _meal_gh_p3(sid) for sid in MEAL_GH}


def _heal_cost_sects(errors):
    """Census heal-action END costs (R1; B27 sects82/102 + B26 sect74 form).

    A sect whose maintext sentence uses healing skills (heal or
    curing token) with a lose/deduct ENDURANCE clause in the same
    sentence charges that cost for the healing action itself: the
    generic Curing tick must land AFTER the cost line (at full END
    a head tick is wasted on the full guard; net differs by 1 END).
    The P3 hurried-word census missed the heal-verb forms; this
    R1 sentence census (maintext only, digit in the lose clause)
    re-derives the set fail-loud and asserts the coded cost line
    amount per sect.
    """
    want = {29: 1, 98: 3, 210: 1, 241: 2, 285: 1}
    found = {}
    for sid in range(1, 301):
        pth = SRC / f"sect{sid}.htm"
        if not pth.exists():
            continue
        txt = pth.read_text(encoding="utf-8", errors="ignore")
        m = re.search(r'<div class="maintext[^"]*"[^>]*>', txt, re.I)
        s = txt[m.end():] if m else txt
        for pat in (r'<p id="page-navigation"', r'<section id="footnotes"',
                    r"<footer>"):
            mm = re.search(pat, s, re.I)
            if mm:
                s = s[:mm.start()]
        s = re.sub(r'<p class="combat"[^>]*>.*?</p>', " ", s, flags=re.S | re.I)
        s = re.sub(r"<[^>]+>", " ", s)
        s = re.sub(r"\s+", " ", s).lower()
        for sent in re.split(r"(?<=[.!?])\s+", s):
            if ("heal" in sent or "curing" in sent) and "endurance" in sent                     and re.search(r"\b(lose|loses|lost|deduct|reduc)", sent):
                mm = re.search(r"\b(lose|loses|lost|deduct|reduc)[^.\d]{0,24}?(\d+)", sent)
                amt = None
                if mm:
                    amt = int(mm.group(2))
                else:
                    dm = re.search(r"\b(lose|loses|lost|deduct|reduc)", sent)
                    span = sent[dm.start():dm.start() + 80] if dm else ""
                    digs = re.findall(r"\b\d+\b", span)
                    if len(digs) == 1:
                        amt = int(digs[0])
                if amt is None:
                    errors.append(f"sect{sid} heal-cost sentence digit missing")
                elif sid in found and found[sid] != amt:
                    errors.append(f"sect{sid} heal-cost digit drift {found[sid]} vs {amt}")
                else:
                    found[sid] = amt
    if found != want:
        errors.append(f"p3 heal-cost census {found} (want {want})")
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s0, e0 in spans:
            tables[sid] = text[s0:e0]
    for sid, amt in sorted(want.items()):
        k = tables.get(sid, "")
        cost = "~ lw_end = lw_end - %d" % amt
        if k.count(cost) != 1:
            errors.append(f"sect{sid} heal-cost coded line x{k.count(cost)} (want 1x -{amt})")
    print(f"p3: heal-cost sects count={len(found)} {sorted(found.items())}")
    return found


def generic_curing_pass(errors):
    gen_curing = []
    cost_sects = _heal_cost_sects(errors)
    for fname in CHUNKS:
        pth = FULL / fname
        text = read_text(pth)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        for sid, _s, _e in spans:
            k = knots[sid]
            if "~ end_section_healing(0)" in k and "b28_curing_tick" not in k:
                if k.count("~ end_section_healing(0)") != 1:
                    errors.append(f"sect{sid} curing-tick found {k.count('~ end_section_healing(0)')}x (want 1x)")
                    continue
                if ("-> combat(" in k or "combat_temp(" in k or "combat_win_branch(" in k
                        or "combat_capped(" in k or "combat_threshold(" in k):
                    errors.append(f"sect{sid} curing-tick skipped: combat knot with healing(0)")
                    continue
                if sid in cost_sects:
                    cost = "~ lw_end = lw_end - %d" % cost_sects[sid]
                    if k.count(cost) != 1:
                        errors.append(f"sect{sid} curing-tick found cost {k.count(cost)}x (want 1x)")
                        continue
                    k2 = k.replace("~ end_section_healing(0)",
                                   "~ end_section_healing(0)\n// P3: Curing +1/section non-combat (cap 10/adventure) [tick after heal-cost -%d]" % cost_sects[sid], 1)
                    knots[sid] = k2.replace(cost, cost + "\n~ b28_curing_tick(0)", 1)
                else:
                    knots[sid] = k.replace("~ end_section_healing(0)",
                                       "~ end_section_healing(0)\n// P3: Curing +1/section non-combat (cap 10/adventure)\n~ b28_curing_tick(0)", 1)
                gen_curing.append(sid)
        out = [head] + [knots[sid] for sid, _s, _e in spans]
        new_text = "".join(out)
        if new_text != text:
            write_text(pth, new_text)
    print(f"p3: generic Curing knots count={len(gen_curing)}")
    return gen_curing


def audit_rules(errors):
    rules = read_text(RULES) if RULES.exists() else ""
    for list_name, want in (("GrandMaster", [d for d, _l in GM_DISCS]),
                            ("B28GWM", [d for d, _l in GWM_WEAPONS]),
                            ("Retained", ["RetWeaponmastery", "RetAnimalControl", "RetCuring", "RetInvisibility", "RetHuntmastery", "RetPathsmanship", "RetPsiSurge", "RetPsiScreen", "RetNexus", "RetDivination"])):
        m = re.search(r"LIST " + list_name + r" = ([^\n]+)", rules)
        got = [x.strip() for x in m.group(1).split(",")] if m else []
        if got != want:
            errors.append(f"rules.ink LIST {list_name} {got} (want {want})")
    if len(KAI_WEAPONS) != 10 or len({nm for _ty, nm in KAI_WEAPONS}) != 10:
        errors.append(f"KAI_WEAPONS census {len(KAI_WEAPONS)} (want 10 unique)")
    if {v for _d, v in SUNLORD_IMP} - set(IMP_VARS):
        errors.append("SUNLORD_IMP vars outside IMP_VARS")
    if {v for _d, v in SUNTHANE_IMP} - set(IMP_VARS):
        errors.append("SUNTHANE_IMP vars outside IMP_VARS")
    for need in ("{ b28_rank_level >= 6:", "{ b28_rank_level >= 12:", "{ b28_rank_level == 11:",
                 "function b28_require_meal", "function b28_gain_gold", "function b28_pay_gold",
                 "function b28_curing_tick", "{ b28_curing_used >= 10:",
                 "~ b28_curing_used = b28_curing_used + 1", "~ b28_curing_used = 0",
                 "function b28_wiz_reset", "function b28_reset_gear", "function b28_sync_new_discs",
                 "function b28_gwm_with_kai_type", "b28_has_retained(RetCuring)",
                 '{ b28_kai_weapon == "":',
                 "=== choose_path ===", "=== veteran_character ===", "=== new_character_new ===",
                 "- (vet_completions)", "Completed 1 previous adventure",
                 "Completed 2 previous adventures", "Completed 3 previous adventures",
                 "Completed 4 previous adventures", "Completed 5 previous adventures",
                 "Completed 6 previous adventures", "Completed all 7 previous adventures",
                 "how many previous New Order adventures (Books 21-27)",
                 "({b28_cs_min}-{b28_cs_max})", "({b28_end_min}-{b28_end_max})",
                 "lw_cs < b28_cs_min", "lw_cs > b28_cs_max",
                 "lw_end_max < b28_end_min", "lw_end_max > b28_end_max",
                 "(0-50)", "~ b28_carried_gc = b28_carried_gc + 1", "~ b28_carried_gc = b28_carried_gc - 1",
                 "~ b28_fresh_gc = roll_rnt() + 20", "b28_gain_gold(total_gc_vet)",
                 "capped at {total_gc_vet} of 50 Gold Crowns; Belt Pouch {gold}/50 Gold Crowns",
                 "{ LIST_COUNT(grand_master) >= b28_disc_quota:",
                 "{ LIST_COUNT(grand_master) > b28_disc_quota:",
                 "{ LIST_COUNT(b28_gwm) > b28_gwm_quota:",
                 "{b28_disc_quota - LIST_COUNT(grand_master)}",
                 "b28_gm_can_undo(b28_disc_quota)", "b28_gm_can_undo(5)",
                 "{ LIST_COUNT(grand_master) >= 5:", "Choose 5 Grand Master Disciplines",
                 "{ LIST_COUNT(b28_gwm) >= b28_gwm_quota:", "choose {b28_gwm_quota} weapons",
                 "{b28_gwm_quota - LIST_COUNT(b28_gwm)}", "b28_gwm_can_undo(b28_gwm_quota)",
                 "Grand Weaponmastery {b28_gwm_quota}:",
                 "{ LIST_COUNT(b28_gwm) >= 1:", "choose 1 weapon (Senior mastery)",
                 "kit_picks >= 5", "choose 5 items, only two of which may be Weapons",
                 "({5 - kit_picks} left)", "[Flute (Backpack)]", "b28_can_take_bow() == 1",
                 "~ b28_has_quiver = 1", "~ b28_arrows = 6",
                 "~ b28_laumspur_potions = 1",
                 "Rank Kai Grand Master Sun Thane", "Rank Kai Grand Master Sun Lord",
                 "Rank Kai Grand Master Sun Knight", "Rank Kai Grand Master Guardian",
                 "Rank Kai Grand Master Defender", "Rank Kai Grand Master Sentinel",
                 "Rank Kai Grand Master Superior",
                 "{ b28_rank_level >= 10 and grand_master ? GrandNexus:",
                 "{ b28_rank_level >= 10 and grand_master ? KaiAlchemy:",
                 "~ b28_imp_grand_nexus = 1", "~ b28_imp_kai_alchemy = 1",
                 "function b28_is_sun_thane", "{ b28_rank_level == 11:",
                 "{ b28_rank_level >= 9 and grand_master ? GrandHuntmastery:",
                 "{ b28_rank_level >= 9 and grand_master ? KaiSurge:",
                 "{ b28_rank_level >= 9 and grand_master ? KaiScreen:",
                 "{ b28_rank_level >= 9 and grand_master ? MagiMagic:",
                 "- (vet_pack_rope)", "- (vet_pack_flute)", "- (vet_pack_laumspur)", "- (vet_meals)",
                 "~ b28_has_flute = 1", "~ b28_has_bow = 1",
                 '~ b28_kai_weapon = "Magnara"', '~ b28_kai_weapon = "Raumas"',
                 "~ temp kai_rnt = roll_rnt()", "~ b28_kai_name = \"Swift\""):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 wizard block first")
    for tok, _var in SUNLORD_IMP:
        if f"{{ b28_rank_level >= 11 and grand_master ? {tok}:" not in rules:
            errors.append(f"rules.ink missing Sun Lord re-assert gate for {tok}")
    for tok, _var in SUNTHANE_IMP:
        if f"{{ b28_rank_level >= 12 and grand_master ? {tok}:" not in rules:
            errors.append(f"rules.ink missing Sun Thane re-assert gate for {tok}")
    if rules.count("~ pack_cap = 10") != 2:
        errors.append(f"rules.ink pack_cap=10 sites {rules.count('~ pack_cap = 10')}x (want 2: dispatcher + wiz_reset)")
    if rules.count("Rank Kai Grand Master Senior") != 5:
        errors.append(f"rules.ink Rank Senior prints {rules.count('Rank Kai Grand Master Senior')}x (want 5, New path only)")
    if rules.count("roll_rnt() + 25") != 2 or rules.count("roll_rnt() + 30") != 2:
        errors.append("rules.ink Senior roll sites !=2/2 (want entry+reroll assign-over)")
    if rules.count("b28_gain_gold(roll_rnt() + 20)") != 2:
        errors.append(f"rules.ink New GC pouch sites {rules.count('b28_gain_gold(roll_rnt() + 20)')}x (want 2)")
    if "~ add_gold(" in rules:
        errors.append("rules.ink contains banned ~ add_gold( (toolkit pouch helper; use b28_gain_gold)")
    for _bad in ("~ b28_has_sabito_root = 1", "~ b28_has_andui_flask = 1",
                 "~ b28_has_rice_wine = 1", "~ b28_has_gallowbrush = 1",
                 "~ b28_has_ashexa = 1", "~ b28_has_tome_of_tzu = 1",
                 "~ b28_has_arrow_of_atonement = 1", "~ b28_has_xi_die = 1",
                 "~ b28_has_angsei = 1", "~ b28_has_kirusami = 1"):
        if _bad in rules:
            errors.append(f"rules.ink wizard must NOT pre-grant story-only toggle {_bad} (sect-side takes only)")
    for c in range(1, 8):
        for need in (f"~ b28_wiz_completions = {c}\n", f"~ b28_disc_quota = {5 + c}\n",
                     f"~ b28_gwm_quota = {1 + c}\n", f"~ b28_cs_min = {25 + c}\n",
                     f"~ b28_cs_max = {34 + c}\n", f"~ b28_end_min = {30 + 2 * c}\n",
                     f"~ b28_end_max = {39 + 2 * c}\n", f"~ b28_rank_level = {5 + c}\n",
                     f"~ lw_cs = {25 + c}\n", f"~ lw_end_max = {30 + 2 * c}\n"):
            if rules.count(need) != 1:
                errors.append(f"rules.ink completion-{c} preset {need.strip()!r} x{rules.count(need)} (want 1)")
    seg = rules[rules.find("- (armoury_pick)"):]
    seg = seg[:seg.find("- (kai_pick)")] if "- (kai_pick)" in seg else seg
    order = ["[Broadsword (Weapons)]", "[Sword (Weapons)]", "[Quiver (6 Arrows, Special)]",
             "[Flute (Backpack)]", "[Dagger (Weapons)]", "[Axe (Weapons)]", "[Bow (Weapons)]",
             "[2 Meals]", "[Rope (Backpack)]", "[Laumspur Potion (1 dose)]"]
    pos = [seg.find(o) for o in order]
    if any(p < 0 for p in pos) or pos != sorted(pos):
        errors.append(f"rules.ink kit order wrong (equipmnt Broadsword-first wanted): {list(zip(order, pos))}")
    for anchor in ("- (pick)", "- (vet_disc)"):
        seg2 = rules[rules.find(anchor):]
        seg2 = seg2[:1200]
        clear_at = seg2.find("{ b28_has_gm(GrandWeaponmastery) == 0:")
        quota_at = seg2.find("{ LIST_COUNT(grand_master) >=")
        if clear_at < 0 or quota_at < 0 or clear_at > quota_at:
            errors.append(f"rules.ink stale-GWM clear not before quota divert at {anchor} (clear {clear_at}, quota {quota_at})")
    _sun_vars = {v for _d, v in SUNLORD_IMP} | {v for _d, v in SUNTHANE_IMP}
    for var in IMP_VARS:
        _want_imp = 7 if var in _sun_vars else 5
        # SunLord-only vars: decl+reset+sync set1+sync set0+vet_finish print+sunlord set1 = 6
        # SunThane-only vars: +sunthane set1 = 6; vars in both: +1 more = 7.
        _in_lord = var in {v for _d, v in SUNLORD_IMP}
        _in_thane = var in {v for _d, v in SUNTHANE_IMP}
        _want_imp = 5 + (1 if _in_lord else 0) + (1 if _in_thane else 0)
        if rules.count(var) != _want_imp:
            errors.append(f"rules.ink {var} mentions {rules.count(var)}x (want {_want_imp})")
        if f"~ {var} = 1" not in rules:
            errors.append(f"rules.ink {var} never set to 1 by sync")
    declared = re.findall(r"^VAR (b28_\w+|grand_master|retained)\b", rules, re.M)
    a = rules.find("=== function b28_reset_gear() ===")
    b = rules.find("=== function b28_sync_new_discs() ===")
    span = rules[a:b] if 0 <= a < b else ""
    missing = []
    for var in sorted(set(declared)):
        if f"~ {var} =" not in span:
            missing.append(var)
            errors.append(f"rules.ink reset-union: {var} declared but never reset in b28_reset_gear/b28_wiz_reset span")
    print(f"p3: VAR coverage declared={len(set(declared))} written={len(set(declared)) - len(set(missing))} missing={sorted(set(missing))}")
    if declared and len(set(declared)) < 60:
        errors.append(f"rules.ink VAR inventory suspiciously small ({len(set(declared))} unique)")
    # sect27 basic-discipline leg: retained Divination reader fn must exist.
    if "=== function b28_has_retained(d) ===" not in rules:
        errors.append("rules.ink missing b28_has_retained sect27 reader fn")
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
    meal_knots = sorted(sid for sid, k in tables.items() if "b28_require_meal()" in k)
    if meal_knots != MEAL_GH:
        errors.append(f"chunks meal knots {meal_knots} (want {MEAL_GH})")
    for sid in MEAL_GH:
        if "**Hunted a meal (Grand Huntmastery). (END: {lw_end})**" not in tables.get(sid, ""):
            errors.append(f"sect{sid} hunted print not loud-END upgraded")
        if "// P3: meal Grand Huntmastery hunt-first loud END" not in tables.get(sid, ""):
            errors.append(f"sect{sid} missing P3 meal marker")
    h0 = sum(k.count("~ end_section_healing(0)") for k in tables.values())
    h1 = sum(k.count("~ end_section_healing(1)") for k in tables.values())
    ticks = sum(k.count("~ b28_curing_tick(0)") for k in tables.values())
    print(f"p3: healing(0)={h0} healing(1)={h1} curing_ticks={ticks}")
    if ticks != h0:
        errors.append(f"chunks curing ticks {ticks}x != healing(0) {h0}x")
    for sid, k in tables.items():
        if "~ end_section_healing(0)" in k and "b28_curing_tick" not in k:
            errors.append(f"sect{sid} healing(0) without curing tick")
        if "~ end_section_healing(1)" in k and "b28_curing_tick" in k:
            errors.append(f"sect{sid} healing(1) knot carries curing tick (want disjoint)")
    # sect27: both draft SixthSense legs recoded to retained Divination.
    s27 = tables.get(27, "")
    if "has_disc(SixthSense)" in s27:
        errors.append("sect27 still carries has_disc(SixthSense) (want b28_has_retained(RetDivination))")
    if s27.count("b28_has_retained(RetDivination)") != 2:
        errors.append(f"sect27 retained-Divination legs {s27.count('b28_has_retained(RetDivination)')}x (want 2)")
    if "// P3: sect27 basic-discipline leg recoded" not in s27:
        errors.append("sect27 missing P3 retained-Divination marker")
    for var in IMP_VARS:
        if var in all_text:
            errors.append(f"chunks read {var} (imp flags-only: no sect readers at P3)")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p3: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    for k, v in counts.items():
        if k != "temp-mods" or v not in (0, len(TEMP_MODS)):
            errors.append(f"P3 TODO remaining {dict(sorted(counts.items()))} (want only P5-owned temp-mods x{len(TEMP_MODS)} or cleared post-P5)")


def sect27_pass(errors):
    """Recode the draft basic-discipline leg set to retained readers.

    Draft emits has_disc(SixthSense) for `Kai Sixth Sense` legs.
    A Grand Master creation always retains Divination (discplnz)
    and never populates the basic `disciplines` LIST (B27 form:
    disciplines=() at wiz_reset), so the draft form is a permanent
    softlock. Mirror B27: the wizard declares LIST Retained +
    b28_has_retained; sect legs read retained. Also fixes the
    toolkit end_section_healing(0) basic-Healing leg the same way
    the B27 ticks do (tick reads RetCuring, not has_disc(Healing)).
    """
    for fname in CHUNKS:
        pth = FULL / fname
        text = read_text(pth)
        _head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        changed = False
        for sid, _s, _e in spans:
            k = knots[sid]
            if "has_disc(SixthSense)" in k:
                n = k.count("has_disc(SixthSense)")
                if n != 2 or sid != 27:
                    errors.append(f"sect{sid} has_disc(SixthSense) x{n} (want sect27 x2 only)")
                    continue
                k2 = k.replace("has_disc(SixthSense)", "b28_has_retained(RetDivination)")
                k2 = k2.replace("~ end_section_healing(0)\n",
                                "~ end_section_healing(0)\n// P3: sect27 basic-discipline leg recoded to retained Divination (discplnz; draft has_disc form never populated by GM creation)\n", 1)
                knots[sid] = k2
                changed = True
        if changed:
            out = [_head] + [knots[sid] for sid, _s, _e in spans]
            write_text(pth, "".join(out))
            print("p3: sect27 retained-Divination recode applied")


def main():
    errors = []
    try:
        _check_source()
    except SystemExit as ex:
        print(f"ERROR: {ex}", file=sys.stderr)
        return 1
    splice_wizard(errors)
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P3 marker (bug)",
                              draft_hint="run draft.py --book 28 first (then enrich_p1, enrich_p2)")
    if res is None:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    patched, skipped = res
    _missing = report_missing(PATCHES, set(patched) | set(skipped), errors)
    if _missing:
        errors.append("p3: sections not in draft: %s" % (_missing,))
    print(f"p3: patched={sorted(patched)} skipped={sorted(skipped)}")
    sect27_pass(errors)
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
