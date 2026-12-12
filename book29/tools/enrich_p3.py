#!/usr/bin/env python3
"""P3 creation wizard + meal/Curing upgrades for Book 29 (idempotent).

Re-derived for B29 from B29 front matter (fail-loud in
_check_source below; decisions.log p3-*): gamerulz (RNT+25 CS,
RNT+30 END, +1 CS / +2 END / +1 Grand Master discipline per
completion, Books 21-28 completed), discplnz (10 retained prior
Kai/Magnakai disciplines incl. Curing; 16 Grand Master
disciplines), equipmnt (kit pick-5 max-2-Weapons in
Broadsword-first order, Kai Weapon table x10, pouch RNT+20
cap 50, pack 10 / Special 12), levels (Senior..Grand Thane
ladder order over Books 21-28), imprvdsc (8 tiers incl. Grand
Thane top tier; flags-only per ruling D), kainame (Tables A/B).
Extended 8 paths -> 9 paths (completions 0-8; Grand Thane rank
13 NEW vs B29 Sun Thane 12): disc quota 5+c, GWM quota 1+c,
CS 25+c..34+c, END 30+2c..39+2c, rank_level 5+c (top c=8:
13 discs, CS 33-42, END 46-55). Form mirrors B29 P3 (see that
file + decisions); B29 adaptations: completions max 8 and the
Grand Thane tier (imprvdsc + sync re-assert + rank prints),
B29 P2 state resets censused from rules.ink (54 b29_* VARs),
meal sect55 only (GH source intersection x0; hunted print is
helper-uniform), generic Curing tick on every healing(0) knot
(heal-cost sects x0, source census).

This pass (1) generates/splices the wizard block into rules.ink
between the P3 WIZARD markers, replacing the P0/P2 new_character
stub (P2 helpers + combat stub above the markers stay intact),
(2) upgrades the sect55 GH-exempt meal hunted print to loud END
form (eaten/starved already loud at P2), (3) audits heal-cost
sects x0 (fail-loud sentence census; a tick-after-cost leg is
kept armed if a heal-cost sentence ever appears), and (4) wires
the generic Curing tick (discplnz Curing: +1 END per non-combat
section, cap 10/adventure, via retained RetCuring), and (5)
fail-loud audits the rules/chunk census (9-path quotas/bounds,
kit order, imp flags-only incl. the Grand Thane re-assert tier,
reset-union completeness over every declared b29_* VAR, wizard
never pre-grants story-only toggles).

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
BOOK29 = HERE.parent
FULL = BOOK29 / "build" / "full"
CHUNKS = book_paths(BOOK29).chunks
RULES = BOOK29 / "rules.ink"
SRC = BOOK29.parent / "Materials" / BOOK29.name.replace("book", "", 1)  # placeholder, replaced below

# Source dir from book.json materials_dir.
import json as _json
with open(BOOK29 / "book.json", encoding="utf-8") as _fh:
    _BJ = _json.load(_fh)
SRC = BOOK29.parent / "Materials" / _BJ["materials_dir"] / _BJ["source_subdir"]

MARKER = "// P3:"
WIZ_BEGIN = "// P3 WIZARD BEGIN"
WIZ_END = "// P3 WIZARD END"
STUB_HEAD = "=== new_character ===\n~ pack_cap = 10"

MEAL_P3 = [55]  # sole b29_require_meal knot (helper-uniform GH branch; source GH-meal x0)
TEMP_MODS_COUNT = 25  # P2 TODO census: temp-mods x25 (P5-owned)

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

# (token, label) LIST B29GWM order (10, paged 5+5).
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

# P2 b29_* VAR census (rules.ink P2 region, declaration order x54;
# fail-loud in _p2_var_census -- the wizard reset partition is
# generated from this census, never hand-listed).
P2_B29_VARS = [
    "b29_rank_level", "b29_gwm", "b29_kai_weapon", "b29_kai_weapon_type",
    "b29_has_bow", "b29_arrows", "b29_has_quiver", "b29_has_flute",
    "b29_has_rope", "b29_has_lantern", "b29_has_candles", "b29_has_manacles",
    "b29_has_whetstone", "b29_has_compass", "b29_has_mortar_pestle",
    "b29_has_chisel", "b29_has_hammer", "b29_has_telescope", "b29_has_crowbar",
    "b29_has_iron_pot", "b29_has_spyglass", "b29_has_blanket",
    "b29_laumspur_doses", "b29_laumwort_doses", "b29_oxydine_doses",
    "b29_alether_doses", "b29_malavan_doses", "b29_tazheng_doses",
    "b29_sabito_doses", "b29_karmo_doses", "b29_alether_berries",
    "b29_has_tracker_gem", "b29_has_samor_queen", "b29_has_wardstone",
    "b29_has_consulate_pass", "b29_has_eye", "b29_has_kenga_ring",
    "b29_has_kirusami", "b29_kirusami_enhanced", "b29_last_starve", "b29_lost_item", "b29_wager",
    "b29_ring_active", "b29_armoury_page", "b29_shop13_page", "b29_shop45_page",
    "b29_shop245_page", "b29_stock258_laumspur",
    "b29_stock336_laumspur", "b29_stock199_laumwort", "b29_stock199_laumspur",
    "b29_stock199_oxydine", "b29_stock199_alether", "b29_stock199_malavan",
]
# P5(B29) combat VAR census (rules.ink P5 region, declaration
# order x30; added with the P5 pass (+1 foe_end_delta P6 kaiblast amendment) so the reset-union audit
# stays green on post-P5 rules.ink, B28 form. Inits mirror the
# P5 declarations: surge/psi bonus VARs restore 8/1/4, all
# others 0.)
P5_B29_VARS = [
    ("b29_combat_cs_mod", "0"), ("b29_kai_named_delta", "0"),
    ("b29_foe_cs_mod", "0"), ("b29_foe_end_delta", "0"),
    ("b29_ignore_eloss_rounds", "0"),
    ("b29_ignore_lloss_rounds", "0"), ("b29_kai_weapon_loss", "0"),
    ("b29_suppress_terms", "0"), ("b29_psychic_mode", "0"),
    ("b29_surge_bonus", "8"), ("b29_surge_cost", "1"),
    ("b29_psi_bonus", "4"), ("b29_kai_surge", "0"),
    ("b29_first_round_mod", "0"), ("b29_round2_mod", "0"),
    ("b29_r1_extra_lloss", "0"), ("b29_round_drain", "0"),
    ("b29_abort_after_rounds", "0"), ("b29_foe_undead", "0"),
    ("b29_big_hit_bonus", "0"), ("b29_r7_foe_cs", "0"),
    ("b29_r7_foe_end", "0"), ("b29_alether_active", "0"),
    ("b29_malavan_active", "0"), ("b29_win_rounds", "0"),
    ("b29_karmo_active", "0"), ("b29_karmo_snap", "0"),
    ("b29_r1_eloss", "0"), ("b29_r1_lloss", "0"),
    ("b29_deliverance_used", "0"),
]
# Wizard-granted P2 VARs (kit / veteran carryover classes only);
# every other censused toggle/dose counter stays story-only
# (sect-side takes; wizard writes = 0 resets only).
WIZARD_GRANTED = {"b29_has_bow", "b29_arrows", "b29_has_quiver",
                  "b29_has_flute", "b29_has_rope", "b29_laumspur_doses",
                  "b29_kai_weapon", "b29_kai_weapon_type"}
# Toolkit VARs cleared by the wizard resets (declared in
# engine/toolkit.ink + engine/crt.ink; asserted fail-loud in
# audit_rules). Values are the reset literals the B28-form
# wiz_reset/reset_gear emit.
TOOLKIT_GEAR_CLEARS = [
    ("weapons", "()"), ("pack", "()"), ("meals", "0"), ("special", "(Map)"),
    ("has_backpack", "1"), ("laumspur", "0"), ("healing_potion", "0"),
    ("laumspur_potion", "0"), ("red_laumspur", "0"), ("potion_active", "0"),
    ("alether_active", "0"),
]
TOOLKIT_WIZ_CLEARS = [
    ("veteran_mode", "0"), ("lw_dead", "0"), ("suppress_unarmed", "0"),
    ("lw_cs", "25"), ("lw_end_max", "30"), ("lw_end", "30"),
    ("combat_result", '""'), ("potion_active", "0"), ("double_eloss", "0"),
    ("baknar_oil", "0"), ("bone_rib_plus", "0"), ("capped_foe_end", "0"),
    ("alether_active", "0"), ("just_ate", "0"), ("last_rnt", "0"),
    ("last_ratio", "0"), ("last_save", "0"), ("got_238_token", "0"),
    ("cart_won", "0"), ("got_327_papers", "0"), ("kalkoth1_end", "0"),
    ("kalkoth2_end", "0"), ("kalkoth3_end", "0"), ("kalkoth_was2", "0"),
    ("kalkoth_foe_end", "0"), ("ws_weapon", "Sword"),
    ("creation_bonus", "-1"), ("undo1", "()"), ("undo2", "()"),
    ("undo3", "()"), ("undo4", "()"), ("undo5", "()"), ("undo6", "()"),
    ("undo7", "()"), ("v10_red", "0"), ("v10_orange", "0"),
    ("v10_green", "0"), ("v10_black", "0"),
]

# Improved-discipline tiers (imprvdsc, 8 tiers): (gate, [(disc, imp var)...]).
IMP_TIERS = [
    ("veteran_mode == 1", [
        ("AnimalMastery", "b29_imp_animal_mastery"),
        ("Assimilance", "b29_imp_assimilance"),
        ("Astrology", "b29_imp_astrology"),
        ("Herbmastery", "b29_imp_herbmastery"),
        ("Elementalism", "b29_imp_elementalism"),
        ("Bardsmanship", "b29_imp_bardsmanship"),
    ]),
    ("b29_rank_level >= 7", [
        ("GrandWeaponmastery", "b29_imp_grand_weaponmastery"),
        ("GrandPathsmanship", "b29_imp_grand_pathsmanship"),
    ]),
    ("b29_rank_level >= 8", [
        ("Deliverance", "b29_imp_deliverance"),
        ("Telegnosis", "b29_imp_telegnosis"),
    ]),
    ("b29_rank_level >= 9", [
        ("GrandHuntmastery", "b29_imp_grand_huntmastery"),
        ("KaiSurge", "b29_imp_kai_surge"),
        ("KaiScreen", "b29_imp_kai_screen"),
        ("MagiMagic", "b29_imp_magi_magic"),
    ]),
    ("b29_rank_level >= 10", [
        ("GrandNexus", "b29_imp_grand_nexus"),
        ("KaiAlchemy", "b29_imp_kai_alchemy"),
    ]),
]
IMP_VARS = [v for _g, pairs in IMP_TIERS for _d, v in pairs]
# imprvdsc Sun Lord dt list (source order): all vars already in IMP_VARS.
SUNLORD_IMP = [
    ("GrandWeaponmastery", "b29_imp_grand_weaponmastery"),
    ("Herbmastery", "b29_imp_herbmastery"),
    ("Assimilance", "b29_imp_assimilance"),
    ("GrandHuntmastery", "b29_imp_grand_huntmastery"),
    ("KaiSurge", "b29_imp_kai_surge"),
    ("Telegnosis", "b29_imp_telegnosis"),
    ("MagiMagic", "b29_imp_magi_magic"),
    ("Bardsmanship", "b29_imp_bardsmanship"),
]
# imprvdsc Sun Thane dt list (source order): all vars already in IMP_VARS.
SUNTHANE_IMP = [
    ("Astrology", "b29_imp_astrology"),
    ("AnimalMastery", "b29_imp_animal_mastery"),
    ("GrandHuntmastery", "b29_imp_grand_huntmastery"),
    ("Deliverance", "b29_imp_deliverance"),
    ("Elementalism", "b29_imp_elementalism"),
    ("GrandPathsmanship", "b29_imp_grand_pathsmanship"),
    ("KaiScreen", "b29_imp_kai_screen"),
    ("KaiAlchemy", "b29_imp_kai_alchemy"),
]
# imprvdsc Grand Thane dt list (source order): all vars already in IMP_VARS.
GRANDTHANE_IMP = [
    ("GrandWeaponmastery", "b29_imp_grand_weaponmastery"),
    ("AnimalMastery", "b29_imp_animal_mastery"),
    ("Assimilance", "b29_imp_assimilance"),
    ("KaiSurge", "b29_imp_kai_surge"),
    ("KaiScreen", "b29_imp_kai_screen"),
    ("GrandNexus", "b29_imp_grand_nexus"),
    ("Telegnosis", "b29_imp_telegnosis"),
    ("MagiMagic", "b29_imp_magi_magic"),
    ("KaiAlchemy", "b29_imp_kai_alchemy"),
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


def _sect_maintext_lower(sid):
    # Lowercased sect maintext (combat paras + nav/footnotes stripped).
    pth = SRC / f"sect{sid}.htm"
    if not pth.exists():
        return ""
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
    return re.sub(r"\s+", " ", s).lower()


def _p2_var_census():
    # Ordered (var, initial literal) census of the P2-region b29_* VARs.
    # Fail-loud: names must equal P2_B29_VARS; dose counters start 0.
    # Dual-stage (B28/B29 P5): post-P5 rules.ink also declares the
    # P5-region VARs below the P5 COMBAT BEGIN marker, which sit
    # before the wizard marker in file order -- the P2 census is
    # therefore scoped to the text above the P5 BEGIN marker (the
    # P5 VARs are censused separately in P5_B29_VARS above).
    text = read_text(RULES)
    pre = text.split(WIZ_BEGIN, 1)[0]
    if "// P5 COMBAT BEGIN" in pre:
        pre = pre.split("// P5 COMBAT BEGIN", 1)[0]
    pairs = [(m.group(1), m.group(2).strip())
             for m in re.finditer(r"^VAR (b29_\w+) = (.+?)(?:\s*//.*)?$",
                                  pre, re.M)]
    names = [v for v, _i in pairs]
    if names != P2_B29_VARS:
        raise SystemExit(f"p3: P2 b29_* VAR census drift: {names}")
    inits = dict(pairs)
    for v in P2_B29_VARS:
        if (v.endswith("_doses") or v == "b29_alether_berries") and inits[v] != "0":
            raise SystemExit(f"p3: P2 dose counter {v} initial {inits[v]!r} (want 0)")
    print(f"p3: P2 b29_* VAR census verified x{len(pairs)} (dose counters 0)")
    return pairs


def _check_source():
    # Fail-loud B29 ladder census from source front matter.
    gr = _maintext("gamerulz.htm")
    for need in ("Add 25 to the number you picked", "Add 30 to this number",
                 "Books 21", "28)", "+1 to your basic COMBAT SKILL",
                 "+2 to your basic ENDURANCE"):
        if need not in gr:
            raise SystemExit(f"p3: gamerulz.htm missing token {need!r}")
    _gr_digits = re.findall(r"\d+", gr)
    if _gr_digits != ["0", "25", "7", "32", "30", "8", "38", "21", "28",
                      "1", "1", "2", "10", "1", "1", "2", "2016", "2016",
                      "2015"]:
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
    # imprvdsc: 8 tier headings (<h4>) with per-tier <dt> discipline lists.
    imp_raw = (SRC / "imprvdsc.htm").read_text(encoding="utf-8", errors="ignore")
    heads = [(m.start(), re.sub(r"\s+", " ", m.group(1)).strip())
             for m in re.finditer(r"<h4>\s*<a[^>]*>([^<]+)</a>", imp_raw, re.I)]
    want_heads = ["Kai Grand Master Superior", "Kai Grand Sentinel",
                  "Kai Grand Defender", "Kai Grand Guardian", "Sun Knight",
                  "Sun Lord", "Sun Thane", "Grand Thane"]
    if [n for _p, n in heads] != want_heads:
        raise SystemExit(f"p3: imprvdsc.htm tier headings drift: {heads}")
    want_dts = {
        "Kai Grand Master Superior": ["animal mastery", "assimilance",
            "astrology", "herbmastery", "elementalism", "bardsmanship"],
        "Kai Grand Sentinel": ["grand weaponmastery", "grand pathsmanship",
            "astrology", "herbmastery", "elementalism", "bardsmanship"],
        "Kai Grand Defender": ["deliverance", "telegnosis", "astrology",
            "herbmastery", "elementalism", "bardsmanship"],
        "Kai Grand Guardian": ["assimilance", "herbmastery", "elementalism",
            "grand huntmastery", "kai-surge", "kai-screen", "magi-magic"],
        "Sun Knight": ["grand weaponmastery", "grand pathsmanship",
            "deliverance", "telegnosis", "grand nexus", "astrology",
            "bardsmanship", "kai-alchemy"],
        "Sun Lord": ["grand weaponmastery", "herbmastery", "assimilance",
            "grand huntmastery", "kai-surge", "telegnosis", "magi-magic",
            "bardsmanship"],
        "Sun Thane": ["astrology", "animal mastery", "grand huntmastery",
            "deliverance", "elementalism", "grand pathsmanship",
            "kai-screen", "kai-alchemy"],
        "Grand Thane": ["grand weaponmastery", "animal mastery",
            "assimilance", "kai-surge", "kai-screen", "grand nexus",
            "telegnosis", "magi-magic", "kai-alchemy"],
    }
    for k, (_p0, tname) in enumerate(heads):
        seg = imp_raw[_p0:heads[k + 1][0] if k + 1 < len(heads) else len(imp_raw)]
        got = [re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x)).strip().lower()
               for x in re.findall(r"<dt[^>]*>(.*?)</dt>", seg, re.S | re.I)]
        if got != want_dts[tname]:
            raise SystemExit(f"p3: imprvdsc.htm {tname} dt list drift: {got}")
    eq = _maintext("equipmnt.htm")
    for need in ("add 20 to the number you have picked", "Fifty is the maximum",
                 "maximum of ten", "maximum number of Special Items",
                 "maximum number of Weapons that you can carry is two",
                 "six Arrows", "only one dose"):
        if need.lower() not in eq.lower():
            raise SystemExit(f"p3: equipmnt.htm missing token {need!r}")
    _kitseg = eq[eq.find("only two of which may be Weapons"):
                 eq.find("Kai Weapons Upon")]
    _kitorder = ["Broadsword (Weapons)", "Sword (Weapons)",
                 "Quiver (Special Items)", "Flute (Backpack Item)",
                 "Dagger (Weapons)", "Axe (Weapons)", "Bow (Weapons)",
                 "2 Meals (Meals)", "Rope (Backpack Item)",
                 "Potion of Laumspur (Backpack Item)"]
    _kitpos = [_kitseg.find(x) for x in _kitorder]
    if any(p < 0 for p in _kitpos) or _kitpos != sorted(_kitpos):
        raise SystemExit(f"p3: equipmnt.htm kit order wrong: "
                         f"{list(zip(_kitorder, _kitpos))}")
    _kaiseg = eq[eq.find("Kai Weapon Table"):eq.find("RN = Random Number")]
    _uniq = [6, 7, 8, 6, 7, 8, 9, 6, 7, 8]
    _wantdigits = []
    for _i in range(len(KAI_WEAPONS)):
        _wantdigits += [str(_i), "5", str(_uniq[_i])]
    _gotdigits = re.findall(r"\d+", _kaiseg) if _kaiseg else []
    if _gotdigits != _wantdigits:
        raise SystemExit(f"p3: equipmnt.htm Kai table digits drift: {_gotdigits}")
    for _typ, nm in KAI_WEAPONS:
        if nm not in eq:
            raise SystemExit(f"p3: equipmnt.htm Kai Weapon {nm!r} missing")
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
    kn = _maintext("kainame.htm")
    _pre = ["Swift", "Sun", "True", "Bold", "Moon", "Sword", "Wise",
            "Storm", "Rune", "Brave"]
    _suf = ["Blade", "Fire", "Hawk", "Heart", "Friend", "Star", "Dancer",
            "Helm", "Strider", "Shield"]
    for _i, _w in enumerate(_pre):
        if f"{_i} = {_w}" not in kn:
            raise SystemExit(f"p3: kainame.htm Table A {_i}={_w} missing")
    for _i, _w in enumerate(_suf):
        if f"{_i} = {_w}" not in kn:
            raise SystemExit(f"p3: kainame.htm Table B {_i}={_w} missing")
    # GH-meal source intersection x0: no sentence pairs a Meal clause
    # with the Grand Huntmastery discipline name (the sect55 hunted
    # print is the helper-uniform branch only).
    _gh = []
    for sid in range(1, 351):
        s = _sect_maintext_lower(sid)
        for sent in re.split(r"(?<=[.!?])\s+", s):
            if "meal" in sent and "grand huntmastery" in sent:
                _gh.append(sid)
    if _gh:
        raise SystemExit(f"p3: GH-meal source sentences found: {sorted(set(_gh))}")
    print("p3: source ladder verified (gamerulz/levels/imprvdsc tiers+dt lists/"
          "equipmnt kit+kai/discplnz/kainame/GH-meal x0)")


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
    out = [prefix + "{ b29_rank_level >= 13:", prefix + "{" + q + "}**Rank Kai Grand Master Grand Thane.**", prefix + "}"]
    out += [prefix + "{ b29_rank_level >= 12:", prefix + "{" + q + "}**Rank Kai Grand Master Sun Thane.**", prefix + "}"]
    out += [prefix + "{ b29_rank_level == 11:", prefix + "{" + q + "}**Rank Kai Grand Master Sun Lord.**", prefix + "}"]
    out += [prefix + "{ b29_rank_level == 10:", prefix + "{" + q + "}**Rank Kai Grand Master Sun Knight.**", prefix + "}"]
    for lvl, nm in ((9, "Guardian"), (8, "Defender"), (7, "Sentinel")):
        out += [prefix + f"{{ b29_rank_level == {lvl}:",
                prefix + "{" + q + "}**Rank Kai Grand Master " + nm + ".**", prefix + "}"]
    out += [prefix + "{ b29_rank_level <= 6:", prefix + "{" + q + "}**Rank Kai Grand Master Superior.**", prefix + "}"]
    return out


def _disc_choices(target):
    out = []
    for idx, (tok, label) in enumerate(GM_DISCS):
        page = idx // 4
        out.append(f"+ {{ page == {page} and not b29_has_gm({tok}) }} [{label}] **{label}** -> b29_learn_gm({tok}) -> {target}")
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
        out.append(f"+ {{ wm_page == {page} and not (b29_gwm ? {tok}) }} [{label}] **{label}** -> b29_gwm_learn({tok}) -> {target}")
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
        out.append(f'    ~ b29_kai_weapon = "{nm}"')
        out.append(f'    ~ b29_kai_weapon_type = "{typ}"')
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
    return [indent + "~ b29_gwm = ()"] + [f"{indent}~ b29_gwm_undo{k} = ()" for k in range(1, 10)]


def build_wizard_block():
    L = []
    L += [
        "// ---------- P3(B29): creation wizard (generated by enrich_p3.py; do not hand-edit between the markers) ----------",
        "// Retained prior Kai disciplines (discplnz: proficient in all basic Kai/Magnakai disciplines);",
        "// the Curing tick reads RetCuring. Undo stacks serve the max quotas (GM 13 / GWM 9).",
        "LIST Retained = RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination",
        "VAR retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)",
        "VAR b29_undo1 = ()", "VAR b29_undo2 = ()", "VAR b29_undo3 = ()", "VAR b29_undo4 = ()",
        "VAR b29_undo5 = ()", "VAR b29_undo6 = ()", "VAR b29_undo7 = ()", "VAR b29_undo8 = ()",
        "VAR b29_undo9 = ()", "VAR b29_undo10 = ()", "VAR b29_undo11 = ()", "VAR b29_undo12 = ()",
        "VAR b29_undo13 = ()",
        "VAR b29_gwm_undo1 = ()", "VAR b29_gwm_undo2 = ()", "VAR b29_gwm_undo3 = ()",
        "VAR b29_gwm_undo4 = ()", "VAR b29_gwm_undo5 = ()", "VAR b29_gwm_undo6 = ()",
        "VAR b29_gwm_undo7 = ()", "VAR b29_gwm_undo8 = ()", "VAR b29_gwm_undo9 = ()",
        "VAR b29_vet_pouch_raw = -1",
        "VAR b29_wiz_completions = 0", "VAR b29_disc_quota = 5", "VAR b29_gwm_quota = 1",
        "VAR b29_cs_min = 25", "VAR b29_cs_max = 34", "VAR b29_end_min = 30", "VAR b29_end_max = 39",
        "VAR b29_carried_gc = 0", "VAR b29_fresh_gc = 0",
        'VAR b29_kai_name = ""', "VAR b29_curing_used = 0",
    ]
    _seen = set()
    for _v in IMP_VARS:
        if _v not in _seen:
            _seen.add(_v)
            L.append(f"VAR {_v} = 0")
    L += [
        "",
        "=== function b29_has_retained(d) ===",
        "~ return retained ? d",
        "",
        "=== function b29_gwm_with_kai_type() ===",
        "// Interface for the P5 combat clone (Grand Weaponmastery held for",
        "// the wielded Kai Weapon TYPE; Short Sword mastery counts for a",
        "// Sword-type Kai Weapon). No P2 sect reader. Name guard kept as",
        "// the form (B29 kai-weapon steal/lose/restore chart events x0 at",
        "// P2; a retained TYPE must not grant the bonus while the name",
        "// is empty).",
        "{ b29_has_gm(GrandWeaponmastery) == 0:",
        "    ~ return 0",
        "}",
        '{ b29_kai_weapon == "":',
        "    ~ return 0",
        "}",
        '{ b29_kai_weapon_type == "Axe" and b29_gwm ? GWM_Axe:',
        "    ~ return 1",
        "}",
        '{ b29_kai_weapon_type == "Sword" and b29_gwm ? GWM_Sword:',
        "    ~ return 1",
        "}",
        '{ b29_kai_weapon_type == "Sword" and b29_gwm ? GWM_ShortSword:',
        "    ~ return 1",
        "}",
        '{ b29_kai_weapon_type == "Broadsword" and b29_gwm ? GWM_Broadsword:',
        "    ~ return 1",
        "}",
        "~ return 0",
        "",
        "=== function b29_curing_tick(fought) ===",
        "// P3(B29): Curing restores 1 END per section passed through with no",
        "// further combat, max 10 END per adventure (discplnz Curing entry).",
        "// Wired by the enrich_p3 generic pass on every healing(0) knot.",
        "{ lw_dead == 1:",
        "    ~ return 0",
        "}",
        "{ fought != 0:",
        "    ~ return 0",
        "}",
        "{ b29_has_retained(RetCuring) == 0:",
        "    ~ return 0",
        "}",
        "{ lw_end >= lw_end_max:",
        "    ~ return 0",
        "}",
        "{ b29_curing_used >= 10:",
        "    ~ return 0",
        "}",
        "~ lw_end = lw_end + 1",
        "~ b29_curing_used = b29_curing_used + 1",
        "~ return 1",
        "",
        "=== function b29_reset_gear() ===",
    ]
    L += [f"~ {v} = {init}" for v, init in TOOLKIT_GEAR_CLEARS]
    # P2-region b29_* gear VARs censused from rules.ink (declared
    # initials restored; rank_level/gwm excluded -- b29_wiz_reset
    # owns them and a fresh kit reset must not clear picks).
    _gear = [(v, i) for v, i in _p2_var_census()
             if v not in ("b29_rank_level", "b29_gwm")]
    L += [f"~ {v} = {init}" for v, init in _gear]
    # P5(B29): combat-state clears (creation reset; per-combat
    # exits clear via b29_clear_combat_flags in the P5 rules
    # section). Added with the P5 pass so the reset-union audit
    # stays green on post-P5 rules.ink (B28 form).
    L += [f"~ {v} = {init}" for v, init in P5_B29_VARS]
    L += ["~ return 1", "",
          "=== function b29_wiz_reset() ===",
          "~ disciplines = ()", "~ grand_master = ()", "~ b29_gwm = ()",
          "~ retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)",
    ]
    L += [f"~ {v} = {init}" for v, init in TOOLKIT_WIZ_CLEARS]
    L += [f"~ b29_undo{k} = ()" for k in range(1, 14)]
    L += [f"~ b29_gwm_undo{k} = ()" for k in range(1, 10)]
    L += ["~ b29_vet_pouch_raw = -1",
          "~ b29_wiz_completions = 0", "~ b29_disc_quota = 5", "~ b29_gwm_quota = 1",
          "~ b29_cs_min = 25", "~ b29_cs_max = 34", "~ b29_end_min = 30", "~ b29_end_max = 39",
          "~ b29_carried_gc = 0", "~ b29_fresh_gc = 0", "~ gold = 0",
          "~ b29_rank_level = 5", "~ b29_curing_used = 0", '~ b29_kai_name = ""',
          "~ v10_red = 0", "~ v10_orange = 0", "~ v10_green = 0", "~ v10_black = 0"]
    L += [f"~ {v} = 0" for v in IMP_VARS]
    L += ["~ b29_reset_gear()", "~ pack_cap = 10", "~ return 1", "",
          "=== function b29_sync_new_discs() ===",
          "// Improved-discipline flags only (ruling D; imprvdsc tiers, cumulative):",
          "// Superior tier on any veteran path, then Sentinel/Defender/Guardian",
          "// tiers gated on rank, then the Sun Knight tier (Grand Nexus and",
          "// Kai-alchemy flags; its Grand Weaponmastery, Grand Pathsmanship,",
          "// Deliverance, Telegnosis, Astrology and Bardsmanship entries share",
          "// the cumulative flags above), then the Sun Lord tier re-asserted",
          "// below with no else branch, then the Sun Thane tier re-asserted",
          "// below with no else branch (its 8 imprvdsc disciplines share",
          "// cumulative flags; setting 1 at rank >= 12 never clears a",
          "// lower-tier flag). The Grand Thane tier is then re-asserted below",
          "// with no else branch (its 9 imprvdsc disciplines share cumulative",
          "// flags). No sect/combat reader consumes them."]
    for gate, pairs in IMP_TIERS:
        for tok, var in pairs:
            L += [f"{{ {gate} and grand_master ? {tok}:",
                  f"    ~ {var} = 1", "- else:", f"    ~ {var} = 0", "}"]
    for tok, var in SUNLORD_IMP:
        L += [f"{{ b29_rank_level >= 11 and grand_master ? {tok}:",
              f"    ~ {var} = 1", "}"]
    for tok, var in SUNTHANE_IMP:
        L += [f"{{ b29_rank_level >= 12 and grand_master ? {tok}:",
              f"    ~ {var} = 1", "}"]
    for tok, var in GRANDTHANE_IMP:
        L += [f"{{ b29_rank_level >= 13 and grand_master ? {tok}:",
              f"    ~ {var} = 1", "}"]
    L += ["~ return 1", ""]
    L += _can_undo("grand_master", "b29_gm_can_undo")
    L += _learn_undo("grand_master", "b29_undo", 13, "b29_learn_gm", "b29_undo_gm", "d")
    L += _can_undo("b29_gwm", "b29_gwm_can_undo")
    L += _learn_undo("b29_gwm", "b29_gwm_undo", 9, "b29_gwm_learn", "b29_gwm_undo", "w")
    L += [
        "=== function b29_wiz_weapons_total() ===",
        "// P2 b29_weapons_total owns the cap truth (LIST + Bow + Kirusami).",
        "~ return b29_weapons_total()",
        "",
        "=== function b29_can_take_bow() ===",
        "{ b29_has_bow == 1:", "    ~ return 0", "}",
        "{ b29_wiz_weapons_total() >= 2:", "    ~ return 0", "}",
        "~ return 1", "",
        "=== new_character ===",
        "// Creation dispatcher: pack cap 10 set here and again in b29_wiz_reset.",
        "~ pack_cap = 10",
        "-> choose_path ->",
        "->->", "",
        "=== choose_path ===",
        '{"\"}**New hero, or Veteran hero from completed Books 21-28?**',
        "+ [New hero] **New hero** ->",
        "    ~ veteran_mode = 0", "    -> new_character_new ->", "    ->->",
        "+ [Veteran hero] **Veteran hero** ->",
        "    ~ veteran_mode = 1", "    -> veteran_character ->", "    ->->",
        "",
        "// Veteran: manual reconstruction of a completer of Books 21-28 (no",
        "// cross-book save import): completions 1-8 set disc quota 5+c, GWM",
        "// quota 1+c, CS stepper 25-34 folded +1/completion, END stepper",
        "// 30-39 folded +2/completion, rank_level 5+c (Superior/Sentinel/",
        "// Defender/Guardian/Sun Knight/Sun Lord/Sun Thane/Grand Thane). Carried Gold Crowns stepper 0-50",
        "// plus one fresh pouch roll RNT+20 capped 50, carried Kai Weapon",
        "// picker, Weapons <=2 + Bow/Quiver, Pack Rope/Flute/1 Laumspur dose/",
        "// Meals stepper. NO kit repick, NO pocket-Specials pages (B29 P2",
        "// declared no carryover specials beyond Quiver/Kai Weapon/kit toggles; none invented).",
        "=== veteran_character ===",
        "~ b29_wiz_reset()", "~ veteran_mode = 1",
        "~ temp page = 0", "~ temp wm_page = 0", "~ temp w_page = 0", "~ temp kai_page = 0",
        "-> vet_completions",
        "- (vet_completions)",
        '{"\"}**Veteran: how many previous New Order adventures (Books 21-28) have you completed? Each completion adds 1 Grand Master Discipline (quota 5 + completions), +1 COMBAT SKILL and +2 ENDURANCE (folded into the steppers below), and 1 additional Grand Weaponmastery weapon if you hold that Discipline. One completion: Superior rank (6 Disciplines). Two completions: Sentinel rank (7 Disciplines). Three completions: Defender rank (8 Disciplines). Four completions: Guardian rank (9 Disciplines). Five completions: Sun Knight rank (10 Disciplines). Six completions: Sun Lord rank (11 Disciplines). Seven completions: Sun Thane rank (12 Disciplines). Eight completions: Grand Thane rank (13 Disciplines).**',
    ]
    for c in range(1, 9):
        label = ("Completed 1 previous adventure" if c == 1 else
                 "Completed all 8 previous adventures" if c == 8 else
                 f"Completed {c} previous adventures")
        _cpage = 0 if c <= 5 else 1
        L += [f"+ {{ page == {_cpage} }} [{label}] **{label}** ->",
              f"    ~ b29_wiz_completions = {c}",
              f"    ~ b29_disc_quota = {5 + c}",
              f"    ~ b29_gwm_quota = {1 + c}",
              f"    ~ b29_cs_min = {25 + c}",
              f"    ~ b29_cs_max = {34 + c}",
              f"    ~ b29_end_min = {30 + 2 * c}",
              f"    ~ b29_end_max = {39 + 2 * c}",
              f"    ~ b29_rank_level = {5 + c}",
              f"    ~ lw_cs = {25 + c}",
              f"    ~ lw_end_max = {30 + 2 * c}",
              f"    ~ lw_end = {30 + 2 * c}",
              "    { LIST_COUNT(grand_master) > b29_disc_quota:",
              "        ~ grand_master = ()",
              ] + [f"        ~ b29_undo{k} = ()" for k in range(1, 14)] + [
              "    }",
              "    { LIST_COUNT(b29_gwm) > b29_gwm_quota:",
              "        ~ b29_gwm = ()",
              ] + [f"        ~ b29_gwm_undo{k} = ()" for k in range(1, 10)] + [
              "    }",
              "    ~ b29_sync_new_discs()",
              "    ~ page = 0",
              "    -> vet_cs"]
        if c == 5:
            L += ["+ { page == 0 } [More completions...] **More completions...** ->",
                  "    ~ page = 1",
                  "    -> vet_completions"]
        if c == 8:
            L += ["+ { page == 1 } [Back to first completions.] **Back to first completions.** ->",
                  "    ~ page = 0",
                  "    -> vet_completions"]
    L += [
        "+ [Back to path] **Back to path** -> choose_path",
        "- (vet_cs)",
        '{"\"}**Veteran: set COMBAT SKILL {lw_cs} ({b29_cs_min}-{b29_cs_max}). Carried from your completed adventure(s), +1 per completion folded in for the new rank.**',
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

    L += stepper_choices("CS", "lw_cs", "b29_cs_min", "b29_cs_max", False, "vet_cs")
    L += ["+ [Keep CS] **Keep CS** -> vet_end",
          "+ [Back to completions] **Back to completions** ->",
          "    ~ page = 0",
          "    -> vet_completions",
          "- (vet_end)",
          '{"\"}**Veteran: set ENDURANCE {lw_end_max} ({b29_end_min}-{b29_end_max}). Carried from your completed adventure(s), +2 per completion folded in for the new rank.**']
    L += stepper_choices("END", "lw_end_max", "b29_end_min", "b29_end_max", True, "vet_end")
    L += ["+ [Keep END] **Keep END** -> vet_gold",
          "+ [Back] **Back** -> vet_cs",
          "- (vet_gold)",
          '{"\"}**Veteran: set carried Gold Crowns {b29_carried_gc} (0-50), the Gold Crowns in your Belt Pouch at the end of your completed adventure. (On Keep, carried + fresh roll is capped at the 50-Gold-Crown Belt Pouch maximum.)**']
    for lab, delta in (("-5", "- 5"), ("-1", "- 1"), ("+1", "+ 1"), ("+5", "+ 5")):
        L += [f"+ [Gold {lab}] **Gold {lab}** ->",
              f"    ~ b29_carried_gc = b29_carried_gc {delta}",
              "    { b29_carried_gc < 0:", "        ~ b29_carried_gc = 0", "    }",
              "    { b29_carried_gc > 50:", "        ~ b29_carried_gc = 50", "    }",
              "    -> vet_gold"]
    L += [
        "+ [Keep Gold] **Keep Gold** -> vet_pouch",
        "+ [Back] **Back** -> vet_end",
        "- (vet_pouch)",
        "{ b29_fresh_gc == 0:",
        "    ~ b29_fresh_gc = roll_rnt() + 20",
        "}",
        "~ gold = 0",
        "~ temp total_gc_vet = b29_carried_gc + b29_fresh_gc",
        "{ total_gc_vet > 50:",
        "    ~ total_gc_vet = 50",
        "}",
        "~ temp gold_gain_vet = b29_gain_gold(total_gc_vet)",
        "{ (b29_carried_gc + b29_fresh_gc) != b29_vet_pouch_raw:",
        "    ~ b29_vet_pouch_raw = b29_carried_gc + b29_fresh_gc",
        '    {"\"}**Pouch +{gold_gain_vet} Gold Crowns (carried {b29_carried_gc} Gold Crowns + fresh roll {b29_fresh_gc} Gold Crowns, capped at {total_gc_vet} of 50 Gold Crowns; Belt Pouch {gold}/50 Gold Crowns).**',
        "}",
        "-> vet_disc",
        "- (vet_disc)",
        "~ b29_sync_new_discs()",
        "// Clear stale GWM when Grand Weaponmastery absent (Back/Undo paths), BEFORE the quota divert.",
        "{ b29_has_gm(GrandWeaponmastery) == 0:",
    ]
    L += _clear_gwm_undos()
    L += ["}",
          "{ LIST_COUNT(grand_master) >= b29_disc_quota:",
          "    -> vet_disc_review", "}",
          '{"\"}**Veteran: choose {b29_disc_quota} Grand Master Disciplines (5 carried + {b29_wiz_completions} new, one per completed adventure). ({b29_disc_quota - LIST_COUNT(grand_master)} left.) Picked: {grand_master}.**']
    L += _rank_prints()
    L += _disc_choices("vet_disc")
    L += ["+ { b29_gm_can_undo(b29_disc_quota) == 1 } [Undo last] **Undo last** -> b29_undo_gm -> vet_disc",
          "+ [Back to Gold] **Back to Gold** -> vet_gold",
          "- (vet_disc_review)",
          "~ b29_sync_new_discs()"]
    L += ["{ b29_rank_level >= 13:", '{"\"}**Picked {b29_disc_quota}: {grand_master}. Rank Kai Grand Master Grand Thane.**', "}",
          "{ b29_rank_level >= 12:", '{"\"}**Picked {b29_disc_quota}: {grand_master}. Rank Kai Grand Master Sun Thane.**', "}",
          "{ b29_rank_level == 11:", '{"\"}**Picked {b29_disc_quota}: {grand_master}. Rank Kai Grand Master Sun Lord.**', "}",
          "{ b29_rank_level == 10:", '{"\"}**Picked {b29_disc_quota}: {grand_master}. Rank Kai Grand Master Sun Knight.**', "}",
          "{ b29_rank_level == 9:", '{"\"}**Picked {b29_disc_quota}: {grand_master}. Rank Kai Grand Master Guardian.**', "}",
          "{ b29_rank_level == 8:", '{"\"}**Picked {b29_disc_quota}: {grand_master}. Rank Kai Grand Master Defender.**', "}",
          "{ b29_rank_level == 7:", '{"\"}**Picked {b29_disc_quota}: {grand_master}. Rank Kai Grand Master Sentinel.**', "}",
          "{ b29_rank_level <= 6:", '{"\"}**Picked {b29_disc_quota}: {grand_master}. Rank Kai Grand Master Superior.**', "}",
          "+ [Keep disciplines] **Keep disciplines** -> vet_gwm_check",
          "+ [Undo last] **Undo last** -> b29_undo_gm -> vet_disc",
          "+ [Back to Gold] **Back to Gold** -> vet_gold",
          "- (vet_gwm_check)",
          "{ b29_has_gm(GrandWeaponmastery):",
          "    -> vet_gwm_pick",
          "- else:"]
    L += _clear_gwm_undos()
    L += ["    -> vet_kai_pick", "}",
          "- (vet_gwm_pick)",
          "{ LIST_COUNT(b29_gwm) >= b29_gwm_quota:",
          "    -> vet_gwm_review", "}",
          '{"\"}**Grand Weaponmastery: choose {b29_gwm_quota} weapons (1 Senior mastery + {b29_wiz_completions} additional distinct weapon(s), one per completed adventure). ({b29_gwm_quota - LIST_COUNT(b29_gwm)} left.) Picked: {b29_gwm}.**']
    L += _gwm_choices("vet_gwm_pick")
    L += ["+ { b29_gwm_can_undo(b29_gwm_quota) == 1 } [Undo last] **Undo last** -> b29_gwm_undo -> vet_gwm_pick",
          "+ [Back to disciplines] **Back to disciplines** -> vet_disc_review",
          "- (vet_gwm_review)",
          '{"\"}**Grand Weaponmastery {b29_gwm_quota}: {b29_gwm}.**',
          "+ [Keep weapons] **Keep weapons** -> vet_kai_pick",
          "+ [Undo last] **Undo last** -> b29_gwm_undo -> vet_gwm_pick",
          "+ [Back to disciplines] **Back to disciplines** -> vet_disc_review",
          "- (vet_kai_pick)",
          '{"\"}**Veteran: record your carried Kai Weapon (choose the one you possess from Book 21). Counts as a Special Item in addition to your two Weapons.**']
    L += _kai_choices("vet_kai_review", "Back to disciplines", "vet_disc_review")
    L += ["- (vet_kai_review)",
          '{"\"}**Carried Kai Weapon: {b29_kai_weapon_type} {b29_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**',
          "+ [Keep Kai Weapon] **Keep Kai Weapon** -> vet_weapons",
          "+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->",
          '    ~ b29_kai_weapon = ""', '    ~ b29_kai_weapon_type = ""',
          "    -> vet_kai_pick",
          "+ [Restart Veteran] **Restart Veteran** -> veteran_character",
          "- (vet_weapons)",
          '{"\"}**Veteran: carry up to 2 Weapons (Bow counts). ({weapons} Bow {b29_has_bow}.)**']
    vet_weapons = [("Axe", "Axe"), ("Sword", "Sword"), ("Dagger", "Dagger"), ("Mace", "Mace"),
                   ("Quarterstaff", "Quarterstaff"), ("Spear", "Spear"), ("Warhammer", "Warhammer"),
                   ("Broadsword", "Broadsword"), ("BoneSword", "Bone Sword")]
    for idx, (tok, lab) in enumerate(vet_weapons):
        page = 0 if idx < 4 else 1
        L += [f"+ {{ w_page == {page} and weapons ? {tok} }} [Drop {lab}] **Drop {lab}** ->",
              f"    ~ drop_weapon({tok})", "    -> vet_weapons",
              f"+ {{ w_page == {page} and not (weapons ? {tok}) and b29_wiz_weapons_total() < 2 }} [{lab}] **{lab}** ->",
              f"    ~ add_weapon({tok})", "    -> vet_weapons"]
    L += ["+ { w_page == 0 } [More weapons...] **More weapons...** ->",
          "    ~ w_page = 1", "    -> vet_weapons",
          "+ { w_page == 1 } [First weapons...] **First weapons...** ->",
          "    ~ w_page = 0", "    -> vet_weapons",
          "+ [Done] **Done** -> vet_bow",
          "+ [Back] **Back** -> vet_kai_review",
          "- (vet_bow)",
          "~ temp wiz_weap_bow = b29_wiz_weapons_total()",
          '{"\"}**Veteran: carry Bow? (counts to 2 Weapon slots, used {wiz_weap_bow}/2.)**',
          "+ { b29_has_bow == 1 or b29_wiz_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->",
          "    ~ b29_has_bow = 1", "    -> vet_quiver",
          "+ [No Bow] **No Bow** ->",
          "    ~ b29_has_bow = 0", "    -> vet_quiver",
          "+ [Back] **Back** -> vet_weapons",
          "- (vet_quiver)",
          '{"\"}**Veteran: carry Quiver (6 Arrows, Special Item)?**',
          "+ [Yes Quiver] **Yes Quiver** ->",
          "    ~ b29_has_quiver = 1", "    ~ b29_arrows = 6", "    -> vet_pack_rope",
          "+ [No Quiver] **No Quiver** ->",
          "    ~ b29_has_quiver = 0", "    ~ b29_arrows = 0", "    -> vet_pack_rope",
          "+ [Back] **Back** -> vet_bow",
          "- (vet_pack_rope)",
          "~ temp pack_now_rope = pack_used()",
          '{"\"}**Veteran: carry Rope? (Backpack Item, Pack {pack_now_rope}/10)**',
          "+ { has_backpack == 1 and (b29_has_rope == 1 or pack_used() + 1 <= pack_cap) } [Yes Rope] **Yes Rope** ->",
          "    ~ b29_has_rope = 1", "    -> vet_pack_flute",
          "+ [No Rope] **No Rope** ->",
          "    ~ b29_has_rope = 0", "    -> vet_pack_flute",
          "+ [Back] **Back** -> vet_quiver",
          "- (vet_pack_flute)",
          "~ temp pack_now_flute = pack_used()",
          '{"\"}**Veteran: carry Flute? (Backpack Item, Pack {pack_now_flute}/10)**',
          "+ { has_backpack == 1 and (b29_has_flute == 1 or pack_used() + 1 <= pack_cap) } [Yes Flute] **Yes Flute** ->",
          "    ~ b29_has_flute = 1", "    -> vet_pack_laumspur",
          "+ [No Flute] **No Flute** ->",
          "    ~ b29_has_flute = 0", "    -> vet_pack_laumspur",
          "+ [Back] **Back** -> vet_pack_rope",
          "- (vet_pack_laumspur)",
          "~ temp pack_now_laum = pack_used()",
          '{"\"}**Veteran: carry Laumspur Potion doses? (Backpack Item, 1 dose, +4 END after combat, Pack {pack_now_laum}/10)**',
          "+ { has_backpack == 1 and (b29_laumspur_doses > 0 or pack_used() + 1 <= pack_cap) } [Yes Laumspur] **Yes Laumspur** ->",
          "    ~ b29_laumspur_doses = 1", "    -> vet_meals",
          "+ [No Laumspur] **No Laumspur** ->",
          "    ~ b29_laumspur_doses = 0", "    -> vet_meals",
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
    imp_print = ", ".join(f"{v.replace('b29_imp_', '').replace('_', ' ').title()} {{{v}}}" for v in IMP_VARS)
    L += ["+ [Keep Meals] **Keep Meals** -> vet_review",
          "+ [Back] **Back** -> vet_pack_laumspur",
          "- (vet_review)",
          "~ b29_sync_new_discs()",
          "{ LIST_COUNT(weapons) == 0 and b29_kai_weapon == \"\":",
          '    {"\"}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**',
          "}",
          "{ b29_has_bow == 1 and b29_arrows == 0:",
          '    {"\"}**Warning: Bow without Quiver/Arrows - find a Quiver in the adventure.**',
          "}",
          "~ temp pack_now_review = pack_used()",
          '{"\"}**Veteran hero ready. Grand Master: {grand_master}. GWM {b29_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns, Weapons {weapons}. Bow {b29_has_bow}. Arrows {b29_arrows}. Kai Weapon {b29_kai_weapon_type} {b29_kai_weapon}. Meals {meals}, Pack {pack_now_review}/10, Special {special} (count {b29_special_count()} incl. toggles). Flute {b29_has_flute}.**']
    L += _rank_prints()
    L += ["+ [Keep hero] **Keep hero** -> vet_finish",
          "+ [Restart Veteran] **Restart Veteran** -> veteran_character",
          "+ [Back to Meals] **Back to Meals** -> vet_meals",
          "- (vet_finish)",
          "~ b29_sync_new_discs()",
          "~ lw_end = lw_end_max",
          "~ temp pack_now_finish = pack_used()",
          '{"\"}**Meals {meals}, Pack {pack_now_finish}/10, Special {special} (count {b29_special_count()} incl. toggles), Weapons {weapons}, Bow {b29_has_bow}, Arrows {b29_arrows}. Laumspur potion doses {b29_laumspur_doses}. Flute {b29_has_flute}. Kai Weapon {b29_kai_weapon_type} {b29_kai_weapon}.**',
          '{"\"}**Grand Master: {grand_master}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns.**',
          '{"\"}**Improved disciplines recorded (flags only, no mechanical effects): ' + imp_print + ".**"]
    L += _rank_prints()
    L += ["->->", "",
          "// Senior creation in print order (gamerulz stats -> discplnz 5-of-16 ->",
          "// GWM 1 -> equipmnt kit 5 -> Kai Weapon). Undo slots above the New",
          "// quotas serve the Veteran quotas. Pouch credited via b29_gain_gold",
          "// from gold = 0 (entry + reroll assign-over).",
          "=== new_character_new ===",
          "~ b29_wiz_reset()",
          "~ lw_cs = roll_rnt() + 25",
          "~ lw_end_max = roll_rnt() + 30",
          "~ lw_end = lw_end_max",
          "~ gold = 0",
          "~ b29_gain_gold(roll_rnt() + 20)",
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
          "    ~ b29_gain_gold(roll_rnt() + 20)",
          "    -> stats_stage",
          "- (name_stage)",
          '{"\"}**Your Kai Name: create your own Kai name, or generate one from Table A (prefix) and Table B (suffix) with two picks from the Random Number Table.**',
          "+ { b29_kai_name != \"\" } [Keep this name] **Keep this name** -> pick",
          "+ [Back to stats] **Back to stats** -> stats_stage",
          "+ [Generate a Kai name] **Generate a Kai name** -> name_gen",
          "+ [Create my own Kai name] **Create my own Kai name** ->",
          '    ~ b29_kai_name = "your own Kai name"', "    -> pick",
          "- (name_gen)",
          "~ temp kai_name_pre = roll_rnt()",
          "~ temp kai_name_suf = roll_rnt()",
          '~ b29_kai_name = ""']
    prefixes = ["Swift", "Sun", "True", "Bold", "Moon", "Sword", "Wise", "Storm", "Rune", "Brave"]
    suffixes = ["Blade", "Fire", "Hawk", "Heart", "Friend", "Star", "Dancer", "Helm", "Strider", "Shield"]
    for i, w in enumerate(prefixes):
        L += [f"{{ kai_name_pre == {i}:", f'    ~ b29_kai_name = "{w}"', "}"]
    for i, w in enumerate(suffixes):
        L += [f"{{ kai_name_suf == {i}:", f'    ~ b29_kai_name = b29_kai_name + "{w}"', "}"]
    L += ['{"\"}**Your Kai name is {b29_kai_name}.**',
          "+ [Keep this name] **Keep this name** -> pick",
          "+ [Generate again] **Generate again** -> name_gen",
          "+ [Create my own Kai name] **Create my own Kai name** ->",
          '    ~ b29_kai_name = "your own Kai name"', "    -> pick",
          "+ [Back to name choices] **Back to name choices** -> name_stage",
          "- (pick)",
          "~ b29_sync_new_discs()",
          "// Clear stale GWM when Grand Weaponmastery absent (Back/Undo paths), BEFORE the quota divert.",
          "{ b29_has_gm(GrandWeaponmastery) == 0:"]
    L += _clear_gwm_undos()
    L += ["}",
          "{ LIST_COUNT(grand_master) >= 5:",
          "    -> review", "}",
          '{"\"}**Choose 5 Grand Master Disciplines. ({5 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}. Rank Kai Grand Master Senior.**']
    L += _disc_choices("pick")
    L += ["+ { b29_gm_can_undo(5) == 1 } [Undo last] **Undo last** -> b29_undo_gm -> pick",
          "+ [Back to stats] **Back to stats** -> stats_stage",
          "- (review)",
          "~ b29_sync_new_discs()",
          '{"\"}**Picked 5: {grand_master}. Rank Kai Grand Master Senior.**',
          "+ [Keep disciplines] **Keep disciplines** -> wm_check",
          "+ [Undo last] **Undo last** -> b29_undo_gm -> pick",
          "+ [Back to stats] **Back to stats** -> stats_stage",
          "- (wm_check)",
          "{ b29_has_gm(GrandWeaponmastery):",
          "    -> wm_pick",
          "- else:"]
    L += _clear_gwm_undos()
    L += ["    -> finish_kit", "}",
          "- (wm_pick)",
          "{ LIST_COUNT(b29_gwm) >= 1:",
          "    -> wm_review", "}",
          '{"\"}**Grand Weaponmastery: choose 1 weapon (Senior mastery). ({1 - LIST_COUNT(b29_gwm)} left.) Picked: {b29_gwm}.**']
    L += _gwm_choices("wm_pick")
    L += ["+ [Back to disciplines] **Back to disciplines** -> review",
          "- (wm_review)",
          '{"\"}**Grand Weaponmastery 1: {b29_gwm}.**',
          "+ [Keep weapons] **Keep weapons** -> finish_kit",
          "+ [Undo last] **Undo last** -> b29_gwm_undo -> wm_pick",
          "+ [Back to disciplines] **Back to disciplines** -> review",
          "- (finish_kit)",
          "~ b29_reset_gear()",
          "~ b29_sync_new_discs()",
          "~ kit_picks = 0", "~ kit_page = 0", "~ kai_page = 0",
          "-> armoury_pick",
          "- (armoury_pick)",
          "{ kit_picks >= 5:",
          "    -> kai_pick", "}",
          "~ temp pack_now_arm = pack_used()",
          "~ temp spec_now_arm = b29_special_count()",
          '{"\"}**Outfitting: choose 5 items, only two of which may be Weapons ({5 - kit_picks} left). Weapons {weapons}. Bow {b29_has_bow}. Arrows {b29_arrows}. Meals {meals}. Pack {pack_now_arm}/10. Special {special} (count {spec_now_arm} incl. toggles). Map/Backpack are not kit picks. The 2 Meals pick counts as one item but takes two Backpack spaces.**',
          "+ { kit_page == 0 and not (weapons ? Broadsword) and b29_wiz_weapons_total() < 2 } [Broadsword (Weapons)] **Broadsword (Weapons)** ->",
          "    ~ add_weapon(Broadsword)", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 0 and not (weapons ? Sword) and b29_wiz_weapons_total() < 2 } [Sword (Weapons)] **Sword (Weapons)** ->",
          "    ~ add_weapon(Sword)", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 0 and b29_has_quiver == 0 } [Quiver (6 Arrows, Special)] **Quiver (6 Arrows, Special)** ->",
          "    ~ b29_has_quiver = 1", "    ~ b29_arrows = 6", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 0 and b29_has_flute == 0 and pack_used() + 1 <= pack_cap } [Flute (Backpack)] **Flute (Backpack)** ->",
          "    ~ b29_has_flute = 1", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 0 and not (weapons ? Dagger) and b29_wiz_weapons_total() < 2 } [Dagger (Weapons)] **Dagger (Weapons)** ->",
          "    ~ add_weapon(Dagger)", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 1 and not (weapons ? Axe) and b29_wiz_weapons_total() < 2 } [Axe (Weapons)] **Axe (Weapons)** ->",
          "    ~ add_weapon(Axe)", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 1 and b29_can_take_bow() == 1 } [Bow (Weapons)] **Bow (Weapons)** ->",
          "    ~ b29_has_bow = 1", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 1 and meals == 0 and pack_used() + 2 <= pack_cap } [2 Meals] **2 Meals** ->",
          "    ~ add_meals(2)", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 1 and b29_has_rope == 0 and pack_used() + 1 <= pack_cap } [Rope (Backpack)] **Rope (Backpack)** ->",
          "    ~ b29_has_rope = 1", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
          "+ { kit_page == 1 and b29_laumspur_doses == 0 and pack_used() + 1 <= pack_cap } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->",
          "    ~ b29_laumspur_doses = 1", "    ~ kit_picks = kit_picks + 1", "    -> armoury_pick",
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
          '{"\"}**Kai Weapon: {b29_kai_weapon_type} {b29_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**',
          "+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done",
          "+ [Choose a different Kai Weapon] **Choose a different Kai Weapon** ->",
          '    ~ b29_kai_weapon = ""', '    ~ b29_kai_weapon_type = ""',
          "    -> kai_pick",
          "+ [Restart outfitting] **Restart outfitting** -> finish_kit",
          "- (kai_gen)",
          "~ temp kai_rnt = roll_rnt()",
          '~ b29_kai_weapon = ""', '~ b29_kai_weapon_type = ""']
    for i, (typ, nm) in enumerate(KAI_WEAPONS):
        L += [f"{{ kai_rnt == {i}:", f'    ~ b29_kai_weapon = "{nm}"', f'    ~ b29_kai_weapon_type = "{typ}"', "}"]
    L += ['{"\"}**Random Kai Weapon {kai_rnt}: {b29_kai_weapon_type} {b29_kai_weapon}. +5 COMBAT SKILL when wielded (Special Item).**',
          "+ [Keep Kai Weapon] **Keep Kai Weapon** -> armoury_done",
          "+ [Generate again] **Generate again** -> kai_gen",
          "+ [Choose instead] **Choose instead** -> kai_pick",
          "- (armoury_done)",
          "~ lw_end = lw_end_max",
          "{ LIST_COUNT(weapons) == 0 and b29_kai_weapon == \"\":",
          '    {"\"}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**',
          "}",
          "{ b29_has_bow == 1 and b29_arrows == 0:",
          '    {"\"}**Warning: Bow without Quiver/Arrows - take a Quiver in the kit or find one later in the adventure.**',
          "}",
          '{"\"}**Outfitting done. You keep a Backpack and a Map. Rank Kai Grand Master Senior.**',
          "~ temp pack_now_new = pack_used()",
          '{"\"}**Meals {meals}, Pack {pack_now_new}/10, Special {special} (count {b29_special_count()} incl. toggles), Weapons {weapons}, Bow {b29_has_bow}, Arrows {b29_arrows}, Flute {b29_has_flute}, Kai Weapon {b29_kai_weapon_type} {b29_kai_weapon}.**',
          '{"\"}**Grand Master: {grand_master}. GWM {b29_gwm}. Kai name {b29_kai_name}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}/50 Gold Crowns, Rank Kai Grand Master Senior.**',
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
    for _fn in ("b29_has_retained", "b29_gwm_with_kai_type", "b29_curing_tick",
                "b29_reset_gear", "b29_wiz_reset", "b29_sync_new_discs",
                "b29_learn_gm", "b29_undo_gm", "b29_gwm_learn", "b29_gwm_undo",
                "b29_wiz_weapons_total", "b29_can_take_bow", "b29_gm_can_undo",
                "b29_gwm_can_undo"):
        # R2: fail-loud exactly-once (was a vacuous pass). Learn helpers
        # are tunnels with args (=== b29_learn_gm(d) ===), so count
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
    old_temp = "~ temp ate%d = b29_require_meal(3)\n" % sid
    new_temp = ("// P3: meal Grand Huntmastery hunt-first loud END "
                "(B29 P3 upgrade; eaten/starved prints already loud at P2, exits kept)\n" + old_temp)
    return [("str", old_temp, new_temp),
            ("str", '    {""}**Hunted a meal (Grand Huntmastery).**\n',
             '    {""}**Hunted a meal (Grand Huntmastery). (END: {lw_end})**\n')]


PATCHES = {sid: _meal_gh_p3(sid) for sid in MEAL_P3}


def _heal_cost_sects(errors):
    """Census heal-action END costs (B27 sects82/102 + B26 sect74 form; B29 x0).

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
    want = {}  # B29 source census x0 (fail-loud if a heal-cost sentence appears)
    found = {}
    for sid in range(1, 351):
        s = _sect_maintext_lower(sid)
        if not s:
            continue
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
            if "~ end_section_healing(0)" in k and "b29_curing_tick" not in k:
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
                    knots[sid] = k2.replace(cost, cost + "\n~ b29_curing_tick(0)", 1)
                else:
                    knots[sid] = k.replace("~ end_section_healing(0)",
                                       "~ end_section_healing(0)\n// P3: Curing +1/section non-combat (cap 10/adventure)\n~ b29_curing_tick(0)", 1)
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
                            ("B29GWM", [d for d, _l in GWM_WEAPONS]),
                            ("Retained", ["RetWeaponmastery", "RetAnimalControl", "RetCuring", "RetInvisibility", "RetHuntmastery", "RetPathsmanship", "RetPsiSurge", "RetPsiScreen", "RetNexus", "RetDivination"])):
        m = re.search(r"LIST " + list_name + r" = ([^\n]+)", rules)
        got = [x.strip() for x in m.group(1).split(",")] if m else []
        if got != want:
            errors.append(f"rules.ink LIST {list_name} {got} (want {want})")
    if len(KAI_WEAPONS) != 10 or len({nm for _ty, nm in KAI_WEAPONS}) != 10:
        errors.append(f"KAI_WEAPONS census {len(KAI_WEAPONS)} (want 10 unique)")
    for _nm, _lst in (("SUNLORD_IMP", SUNLORD_IMP), ("SUNTHANE_IMP", SUNTHANE_IMP),
                      ("GRANDTHANE_IMP", GRANDTHANE_IMP)):
        if {v for _d, v in _lst} - set(IMP_VARS):
            errors.append(f"{_nm} vars outside IMP_VARS")
    for need in ("{ b29_rank_level >= 6:", "{ b29_rank_level >= 13:",
                 "{ b29_rank_level >= 12:", "{ b29_rank_level == 11:",
                 "function b29_require_meal", "function b29_gain_gold",
                 "function b29_pay_gold",
                 "function b29_curing_tick", "{ b29_curing_used >= 10:",
                 "~ b29_curing_used = b29_curing_used + 1", "~ b29_curing_used = 0",
                 "function b29_wiz_reset", "function b29_reset_gear",
                 "function b29_sync_new_discs",
                 "function b29_gwm_with_kai_type", "b29_has_retained(RetCuring)",
                 "=== function b29_has_retained(d) ===",
                 '{ b29_kai_weapon == "":',
                 "=== choose_path ===", "=== veteran_character ===",
                 "=== new_character_new ===",
                 "- (vet_completions)",
                 "Completed 1 previous adventure",
                 "Completed 2 previous adventures",
                 "Completed 3 previous adventures",
                 "Completed 4 previous adventures",
                 "Completed 5 previous adventures",
                 "Completed 6 previous adventures",
                 "Completed 7 previous adventures",
                 "Completed all 8 previous adventures",
                 "Eight completions: Grand Thane rank (13 Disciplines)",
                 "how many previous New Order adventures (Books 21-28)",
                 "({b29_cs_min}-{b29_cs_max})", "({b29_end_min}-{b29_end_max})",
                 "lw_cs < b29_cs_min", "lw_cs > b29_cs_max",
                 "lw_end_max < b29_end_min", "lw_end_max > b29_end_max",
                 "(0-50)", "~ b29_carried_gc = b29_carried_gc + 1",
                 "~ b29_carried_gc = b29_carried_gc - 1",
                 "~ b29_fresh_gc = roll_rnt() + 20", "b29_gain_gold(total_gc_vet)",
                 "capped at {total_gc_vet} of 50 Gold Crowns; Belt Pouch {gold}/50 Gold Crowns",
                 "{ LIST_COUNT(grand_master) >= b29_disc_quota:",
                 "{ LIST_COUNT(grand_master) > b29_disc_quota:",
                 "{ LIST_COUNT(b29_gwm) > b29_gwm_quota:",
                 "{b29_disc_quota - LIST_COUNT(grand_master)}",
                 "b29_gm_can_undo(b29_disc_quota)", "b29_gm_can_undo(5)",
                 "{ LIST_COUNT(grand_master) >= 5:", "Choose 5 Grand Master Disciplines",
                 "{ LIST_COUNT(b29_gwm) >= b29_gwm_quota:", "choose {b29_gwm_quota} weapons",
                 "{b29_gwm_quota - LIST_COUNT(b29_gwm)}", "b29_gwm_can_undo(b29_gwm_quota)",
                 "Grand Weaponmastery {b29_gwm_quota}:",
                 "{ LIST_COUNT(b29_gwm) >= 1:", "choose 1 weapon (Senior mastery)",
                 "kit_picks >= 5", "choose 5 items, only two of which may be Weapons",
                 "({5 - kit_picks} left)", "[Flute (Backpack)]", "b29_can_take_bow() == 1",
                 "~ b29_has_quiver = 1", "~ b29_arrows = 6",
                 "~ b29_laumspur_doses = 1",
                 "Rank Kai Grand Master Grand Thane",
                 "Rank Kai Grand Master Sun Thane", "Rank Kai Grand Master Sun Lord",
                 "Rank Kai Grand Master Sun Knight", "Rank Kai Grand Master Guardian",
                 "Rank Kai Grand Master Defender", "Rank Kai Grand Master Sentinel",
                 "Rank Kai Grand Master Superior",
                 "{ b29_rank_level >= 10 and grand_master ? GrandNexus:",
                 "{ b29_rank_level >= 10 and grand_master ? KaiAlchemy:",
                 "~ b29_imp_grand_nexus = 1", "~ b29_imp_kai_alchemy = 1",
                 "function b29_is_sun_thane", "function b29_is_grand_thane",
                 "{ b29_rank_level >= 9 and grand_master ? GrandHuntmastery:",
                 "{ b29_rank_level >= 9 and grand_master ? KaiSurge:",
                 "{ b29_rank_level >= 9 and grand_master ? KaiScreen:",
                 "{ b29_rank_level >= 9 and grand_master ? MagiMagic:",
                 "- (vet_pack_rope)", "- (vet_pack_flute)",
                 "- (vet_pack_laumspur)", "- (vet_meals)",
                 "~ b29_has_flute = 1", "~ b29_has_bow = 1",
                 '~ b29_kai_weapon = "Magnara"', '~ b29_kai_weapon = "Raumas"',
                 "~ temp kai_rnt = roll_rnt()", "~ b29_kai_name = \"Swift\""):
        if need not in rules:
            errors.append(f"rules.ink missing {need}; apply P3 wizard block first")
    for _gate, _lst in ((">= 11", SUNLORD_IMP), (">= 12", SUNTHANE_IMP),
                        (">= 13", GRANDTHANE_IMP)):
        for tok, _var in _lst:
            if f"{{ b29_rank_level {_gate} and grand_master ? {tok}:" not in rules:
                errors.append(f"rules.ink missing re-assert gate {_gate} for {tok}")
    if rules.count("~ pack_cap = 10") != 2:
        errors.append(f"rules.ink pack_cap=10 sites {rules.count('~ pack_cap = 10')}x (want 2: dispatcher + wiz_reset)")
    if rules.count("Rank Kai Grand Master Senior") != 5:
        errors.append(f"rules.ink Rank Senior prints {rules.count('Rank Kai Grand Master Senior')}x (want 5, New path only)")
    if rules.count("roll_rnt() + 25") != 2 or rules.count("roll_rnt() + 30") != 2:
        errors.append("rules.ink Senior roll sites !=2/2 (want entry+reroll assign-over)")
    if rules.count("b29_gain_gold(roll_rnt() + 20)") != 2:
        errors.append(f"rules.ink New GC pouch sites {rules.count('b29_gain_gold(roll_rnt() + 20)')}x (want 2)")
    if "~ add_gold(" in rules:
        errors.append("rules.ink contains banned ~ add_gold( (toolkit pouch helper; use b29_gain_gold)")
    # Back-chain census (B28 form count; wizard structure locked).
    _wizseg = rules[rules.find(WIZ_BEGIN):rules.find(WIZ_END)] if WIZ_BEGIN in rules else ""
    _nback = _wizseg.count("**Back")
    print(f"p3: wizard Back choices x{_nback}")
    if _nback != 28:
        errors.append(f"rules.ink wizard Back choices {_nback}x (want 28; R1 +vet_completions Back-to-first)")
    # R2 page-domain census: `temp page` is shared by vet_completions
    # (domain {0,1}) and vet_disc (domain {0..3}) in the veteran tunnel.
    # Legs INTO vet_completions -- entry-init x1 (temp page = 0), More x1
    # (page = 1, same-domain intentional paginating), Back-to-first x1
    # (page = 0 block), vet_cs Back x1 (page = 0 block, R2: was inline;
    # stale disc-picker page 2/3 reached it via Gold/END Back legs and
    # left vet_completions with no tier/More/Back-first choice visible).
    # Legs INTO vet_disc from tier picks set page = 0 x8 before vet_cs
    # (then vet_pouch -> vet_disc); disc-internal First/More/Undo legs
    # stay in-domain {0..3} and need no reset. The new-character wizard
    # owns a separate temp page (pick domain {0..3} only; no completions
    # gather, no vet_completions leg); its review gather reads no `page`,
    # and weapons/gear pickers read wm_page/w_page/kai_page/kit_page,
    # never `page` -- so vet_cs Back is the sole cross-domain leg.
    _legc = rules.count("-> vet_completions")
    print(f"p3: R2 page legs into vet_completions x{_legc} (want 4: init/More/BackFirst/vet_csBack)")
    if _legc != 4:
        errors.append(f"rules.ink legs into vet_completions {_legc}x (want 4)")
    if rules.count("    ~ page = 0\n    -> vet_completions") != 2:
        errors.append("rules.ink page=0 reset legs into vet_completions !=2 (Back-to-first + vet_cs Back R2)")
    if rules.count("    ~ page = 1\n    -> vet_completions") != 1:
        errors.append("rules.ink page=1 leg into vet_completions !=1 (More completions, same-domain)")
    if rules.count("    ~ page = 0\n    -> vet_cs") != 8:
        errors.append("rules.ink tier page=0 -> vet_cs legs !=8 (want x8)")
    if len(re.findall(r"\[Back[^\]]*\][^\n]*-> vet_completions", rules)) != 0:
        errors.append("rules.ink inline Back leg into vet_completions without page reset (R2)")
    _newseg = rules[rules.find("=== new_character_new ==="):] if "=== new_character_new ===" in rules else ""
    if "-> vet_completions" in _newseg:
        errors.append("rules.ink new-character tunnel legs into vet_completions (want 0: own temp page)")
    _rev_i = rules.find("- (review)")
    _revseg = rules[_rev_i:rules.find("- (wm_check)", _rev_i)] if 0 <= _rev_i else ""
    if "{ page ==" in _revseg:
        errors.append("rules.ink new-char review gather reads page (want 0: Back-to-disciplines legs need no reset)")
    # Wizard never pre-grants story-only P2 toggles/dose counters
    # (census initials 0; wizard-granted kit classes excluded).
    _census = _p2_var_census()
    for _v, _init in _census:
        if _init != "0" or _v in WIZARD_GRANTED:
            continue
        if f"~ {_v} = 1" in _wizseg or f"~ {_v} = {_v} + 1" in _wizseg:
            errors.append(f"rules.ink wizard must NOT pre-grant story-only toggle {_v} (sect-side takes only)")
    for _v in ("b29_has_bow", "b29_has_quiver", "b29_has_flute", "b29_has_rope",
               "b29_laumspur_doses"):
        if f"~ {_v} = 1" not in _wizseg:
            errors.append(f"rules.ink wizard never grants kit toggle {_v}")
    for c in range(1, 9):
        for need in (f"~ b29_wiz_completions = {c}\n", f"~ b29_disc_quota = {5 + c}\n",
                     f"~ b29_gwm_quota = {1 + c}\n", f"~ b29_cs_min = {25 + c}\n",
                     f"~ b29_cs_max = {34 + c}\n", f"~ b29_end_min = {30 + 2 * c}\n",
                     f"~ b29_end_max = {39 + 2 * c}\n", f"~ b29_rank_level = {5 + c}\n",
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
        clear_at = seg2.find("{ b29_has_gm(GrandWeaponmastery) == 0:")
        quota_at = seg2.find("{ LIST_COUNT(grand_master) >=")
        if clear_at < 0 or quota_at < 0 or clear_at > quota_at:
            errors.append(f"rules.ink stale-GWM clear not before quota divert at {anchor} (clear {clear_at}, quota {quota_at})")
    _lord_vars = {v for _d, v in SUNLORD_IMP}
    _thane_vars = {v for _d, v in SUNTHANE_IMP}
    _gt_vars = {v for _d, v in GRANDTHANE_IMP}
    for var in IMP_VARS:
        # decl+reset+sync set1+sync set0+vet_finish print = 5 base,
        # +1 per re-assert tier (Sun Lord/Sun Thane/Grand Thane).
        _want_imp = 5 + (1 if var in _lord_vars else 0) \
            + (1 if var in _thane_vars else 0) + (1 if var in _gt_vars else 0)
        if rules.count(var) != _want_imp:
            errors.append(f"rules.ink {var} mentions {rules.count(var)}x (want {_want_imp})")
        if f"~ {var} = 1" not in rules:
            errors.append(f"rules.ink {var} never set to 1 by sync")
    # Toolkit-clear literals must be declared toolkit/crt VARs.
    _tkvars = set()
    for _tp in (BOOK29.parent / "engine" / "toolkit.ink",
                BOOK29.parent / "engine" / "crt.ink"):
        if _tp.exists():
            _tkvars |= set(re.findall(r"^VAR\s+(\w+)", _tp.read_text(encoding="utf-8", errors="replace"), re.M))
    for _v, _init in TOOLKIT_GEAR_CLEARS + TOOLKIT_WIZ_CLEARS:
        if _v not in _tkvars:
            errors.append(f"rules.ink toolkit clear {_v} not declared in toolkit/crt")
        if f"~ {_v} = {_init}" not in rules:
            errors.append(f"rules.ink toolkit clear line missing: ~ {_v} = {_init}")
    declared = re.findall(r"^VAR (b29_\w+|grand_master|retained)\b", rules, re.M)
    _wiz_vars = ([f"b29_undo{k}" for k in range(1, 14)]
                 + [f"b29_gwm_undo{k}" for k in range(1, 10)]
                 + ["b29_vet_pouch_raw", "b29_wiz_completions", "b29_disc_quota",
                    "b29_gwm_quota", "b29_cs_min", "b29_cs_max", "b29_end_min",
                    "b29_end_max", "b29_carried_gc", "b29_fresh_gc",
                    "b29_kai_name", "b29_curing_used"] + list(IMP_VARS))
    _expect_vars = (set(P2_B29_VARS) | set(_wiz_vars)
                    | {v for v, _i in P5_B29_VARS}
                    | {"grand_master", "retained"})
    if set(declared) != _expect_vars:
        errors.append(f"rules.ink VAR inventory drift: extra={sorted(set(declared) - _expect_vars)} missing={sorted(_expect_vars - set(declared))}")
    a = rules.find("=== function b29_reset_gear() ===")
    b = rules.find("=== function b29_sync_new_discs() ===")
    span = rules[a:b] if 0 <= a < b else ""
    missing = []
    for var in sorted(set(declared)):
        if f"~ {var} =" not in span:
            missing.append(var)
            errors.append(f"rules.ink reset-union: {var} declared but never reset in b29_reset_gear/b29_wiz_reset span")
    print(f"p3: VAR coverage declared={len(set(declared))} written={len(set(declared)) - len(set(missing))} missing={sorted(set(missing))}")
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
    # Meals (B29 P3: sect55 only -- sole require_meal knot; the other
    # P2 meal sects are provided-meal prints x5 + eat/forage choice).
    require_knots = sorted(sid for sid, k in tables.items()
                           if "b29_require_meal" in k)
    if require_knots != [55]:
        errors.append(f"chunks require_meal knots {require_knots} (want [55])")
    _loud = "**Hunted a meal (Grand Huntmastery). (END: {lw_end})**"
    _bare = "**Hunted a meal (Grand Huntmastery).**"
    if tables.get(55, "").count(_loud) != 1:
        errors.append("sect55 hunted print not loud-END upgraded x1")
    if all_text.count(_loud) != 1:
        errors.append(f"chunks loud hunted print x{all_text.count(_loud)} (want 1, sect55)")
    if all_text.count(_bare) != 0:
        errors.append(f"chunks bare hunted print x{all_text.count(_bare)} (want 0)")
    if tables.get(55, "").count("// P3: meal Grand Huntmastery hunt-first loud END") != 1:
        errors.append("sect55 missing P3 meal marker x1")
    for sid in (97, 184, 216, 299, 308):
        if tables.get(sid, "").count("**Ate a meal (provided).**") != 1:
            errors.append(f"sect{sid} provided-meal print !=1x")
    if tables.get(347, "").count("b29_eat_meal()") < 1:
        errors.append("sect347 eat-meal choice missing (want >=1)")
    if tables.get(347, "").count("**Foraged a meal (Kai Hunting).**") != 1:
        errors.append("sect347 forage print !=1x")
    h0 = sum(k.count("~ end_section_healing(0)") for k in tables.values())
    h1 = sum(k.count("~ end_section_healing(1)") for k in tables.values())
    ticks = sum(k.count("~ b29_curing_tick(0)") for k in tables.values())
    print(f"p3: healing(0)={h0} healing(1)={h1} curing_ticks={ticks}")
    if ticks != h0:
        errors.append(f"chunks curing ticks {ticks}x != healing(0) {h0}x")
    for sid, k in tables.items():
        if "~ end_section_healing(0)" in k and "b29_curing_tick" not in k:
            errors.append(f"sect{sid} healing(0) without curing tick")
        if "~ end_section_healing(1)" in k and "b29_curing_tick" in k:
            errors.append(f"sect{sid} healing(1) knot carries curing tick (want disjoint)")
    # Basic-discipline draft legs: P2 recodes leave ZERO has_disc legs
    # in B29 chunks (a GM creation never populates `disciplines`).
    _hd = all_text.count("has_disc(")
    print(f"p3: chunks has_disc( x{_hd}")
    if _hd != 0:
        errors.append(f"chunks has_disc( x{_hd} (want 0; P2 recode surface)")
    for var in IMP_VARS:
        if var in all_text:
            errors.append(f"chunks read {var} (imp flags-only: no sect readers at P3)")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p3: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    for k, v in counts.items():
        if k != "temp-mods" or v not in (0, TEMP_MODS_COUNT):
            errors.append(f"P3 TODO remaining {dict(sorted(counts.items()))} (want only P5-owned temp-mods x{TEMP_MODS_COUNT} or cleared post-P5)")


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
                              draft_hint="run draft.py --book 29 first (then enrich_p1, enrich_p2)")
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
