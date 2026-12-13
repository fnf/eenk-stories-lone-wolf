#!/usr/bin/env python3
"""P6 final audit + QA-GATE locks for Book 24 (idempotent, AUDIT-ONLY).

Re-derived for B24 (Dec 11; see decisions.log p6-*/qa-*). Pattern
follows book23/tools/enrich_p6.py (B23 P6 + QA-GATE final form), with
every sect number/stat/cond re-censused from the post-P5 generated
chunks. PATCHES is EMPTY: the P6 audit coded NO chunk change. The
P5 possess-turn audit (112-sect census) already gated the 37 genuine
misses (locked below via enrich_p5 LEGS); every other positive
possession leg was gated at P2/P4, and the remaining hits are
neither/none/yet-to-attain complements (correctly open, locked
below). Everything FAILS LOUD (exit 1) on any invariant break,
including the QA-GATE locks:

- Structure: 350 knots / 547 sect diverts (547 distinct pairs) /
  orphans raw [1]; no-edge terminals 7 [42,111,134,229,267,300
  death + 350 victory]; puzzle edges 297->40, 148->280, 158->221
  (+ hub319->297 gated / ->148 complement); P2 readability splits
  x11.
- TODO total 0 in chunks AND raw chunk text AND rules.ink (held
  from P5). Healing(0)=314 / healing(1)=36 disjoint; Curing tick
  WIRED x314 (P3 capped tick x10/adventure; every healing(0) knot
  carries exactly one b24_curing_tick(0)).
- Combat36 exact tuples: plain combat() x36 (0 combat_temp callers
  -- B24 temp/named mods are conditional sect-side setters);
  evade (allow,evade_rounds)==(0,0) on all 36 (0 combat evade
  offers in B24); immunity immune_mb arg ==1 exactly on F1
  Mindblast-only x2 [161,299] + F2 all-but-Kai x1 [136] + F3
  immune-to-all x8 [4,29,68,75,154,182,206,317] (kai_immune
  setters [4,29,68,75,154,182,206,317], allbutkai setter [136]);
  cs_mod setters KaiScreen +3 x4 [92,182,264,282] (conditional),
  KaiScreen-absent -3 x2 [75,136] (conditional), flat -7 sect154,
  0 timed cs_mod_value setters; survive_rounds=3 sects
  [75,136,154,182] (Zorkaan vial variants, decline sect75 kept)
  + =1 sect80 (loss legs ->64/111), GuardDogs ignore_eloss=2
  sects[101,265,312] + force_unarmed sects[101,312] only (sect265
  has no unarmed sentence), FarmerSon eloss_half sect53,
  ignore_rounds sects9/138/185/211 (=2) + sect206 (=4),
  win-rounds gates sects52/160 (<=5->187 else35) + sect299
  (<=4->13 else174), Kai Weapon named deltas (Spawnsmite +1 x16
  sects, Kaistar +2 x18, Alema +2 x7, Illuminatus +2 x6; other-six
  0 triggers), Alether offers x0 (no Alether in B24; inert parity).
- RNT38: roll_rnt() presence == expected list; band conds/divs
  exact x38 (roll<SID> / roll shapes; parity sect62 locks its
  ==1/3/5/7/9 conds + single continuation; zero-as-10 sects222/288
  lock their ==0+<=3 conds; danger321 rank mod + lodging328 amount
  mod fragment-locked); roll-mod lines fragment-locked on the 17
  band-mod sects.
- END digit-loss dict exact (31 sects / 32 occ) + digit restore
  sect226 (+9, restore-to-original lw_end = lw_end_max); meals
  x23 (19 GH-exempt hunted + x4 forced sects13/63/162/194);
  GC pays occ14/4 sects (amounts exact) + gains occ0.
- Danger {46,116,243} / notice {} P4 locks unmoved; gated101 cond
  dict exact (plain49/neither2/defender5/sentinel8/superior2/
  newdisc3/bow5/gold2/outcome8/item17), gated->terminal only
  (80,111), fully-gated knots [52,80,140,160,221,299] exact
  (win-rounds partitions x3 + sect80 loss partition + sects140/
  221 neither-or partitions). Tunnel gates locked separately
  (shop237 buys x11, labs128/274 takes x4ea, vials256/349 x3ea,
  tools79 x8, vault292 x4, mace/shovel71/323 x2ea, keys54/165,
  Ghilev225, Phosphor186, Chalice310, lodging328 counter).
  Vial routing locked (takes sects256/349, erases sects182/136/
  154, decline sect75 keeps vial); rank complements open
  (->294 x8, sect70->299, sect174 boat legs ->117/185).
- Bow: gate legs x5 (canonical 3-term cond), b24_use_arrow sects
  [6,238,242,262,291,293], arrows>=2 absent (0); sect66 guarded
  replenish-to-6 (equipmnt quiver quantum; qagate-sect66 verdict).
- Loud census exact (Took37/15, Leave14/14, Fired6/6,
  Starved23/23, Ate23/23, Hunted19/19, Restored1/1, Lost32/25,
  Paid14/4, Recorded2/1, Used11/11, Replenished1/1).
- Rules (final audit, 4-path wizard): LIST order exact, Senior
  5-of-16 + disc_quota 5/6/7/8 assignments, GWM quotas 1/2/3/4,
  CS RNT+25 / END RNT+30 x2ea + Gold RNT+20 x4, kit 5-of-10 in
  equipmnt order (new_character_new slice; Axe/Broadsword/Lute
  IN, Quarterstaff/Flute kit labels OUT), NO kit_picks/
  armoury_pick in the veteran slice, pack_cap=10 x2, arrows=6
  x2, Kai Weapon +5 block + named-delta/combat_cs_mod/Talisman
  blocks in b24_effective_cs, survived assignment x3 clones,
  Seota choice + Cowana choice (inert parity, 0 chunk setters),
  kai-ray guard x3 clones (unreachable: sun_prince >=15 vs
  quotas 5/6/7/8), VAR census 233/231/123 (rules ^VAR
  declarations), full reset coverage (reset_gear+wiz_reset+
  sync_new_discs union, incl. new b24_eloss_half/
  b24_ignore_eloss_rounds), clear_combat_flags frags incl. P5
  additions, Sommerswerd/Skarn/Platinum chunk setters 0 (series
  reset), gear_confiscated chunk setters 0 (no confiscation in
  B24), moonstone setters 0, GC cap50/floor0 helper frags x2,
  pool completeness (special/weapon/pack clean; R3: Kai Clothes in
  generic pool, sect67 exclusion caller-local stash).
- Media46: 46 IMAGE lines (ill1..ill20 x1 each + small1..12
  reuses x26) / 32 distinct / all PNGs present nonempty + cover
  480x800; all frontmatter PNGs UNPACKED (0 IMAGE warrant).
- Labels: every choice label <=85 chars, 0 digit-leak labels.
- P5 gate renames locked (enrich_p5 LEGS x37: cond exact +
  renamed labels present).
- qa_config FINAL locks (QA-GATE): expects 36/36/38 + lists,
  orphan [], danger {46,116,243}/notice {} unmoved, mech allows
  []/[], readability focus 11 locked, rnt skips mix[339]/bespoke[]
  /unit-loop[] (loud-shape derivation: sect339 else band is
  mod-reachable only -- PATH+3/GH+2/GN+1 stack on a bare roll max
  9 always lands in the <=9 middle band; every other RNT knot
  partitions clean under the bare-roll check, sect62 single-dest
  auto-passes), directed_test "directed_b24" (directed_b24 in
  shared tools/qa/qa_fuzz.py), MC enabled with mc_expect exact
  (blocks36/knots36/evAllow0/temp0/all-else 0) +
  mc_allow_midlow FAILMID32 + timeouts True / all other check
  flags False held, helm 0/0 (see decisions.log qa-mc-*).

Idempotent: PATCHES={} (audit-only), standalone rerun
patched=[] skipped=[] with all audits stable.
"""
import importlib.util
import re
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, book_paths, strip_ink_comment
from lw_ops import explicit_split_pass, todo_counts

HERE = Path(__file__).resolve().parent
BOOK24 = HERE.parent
FULL = BOOK24 / "build" / "full"
CHUNKS = book_paths(BOOK24).chunks
RULES = BOOK24 / "rules.ink"

MARKER = "// P6:"

PATCHES = {}

NOEDGE_TERMS = [42, 111, 134, 229, 267, 300, 350]
PUZZLE_EXTRA = {(297, 40), (148, 280), (158, 221), (319, 297), (319, 148)}

# sid -> (name, ecs, eend, immune_mb); all plain combat(), allow=ev=0.
COMBAT_TUPLES = {
    4: ("Duadon River Serpent", 39, 28, 1),
    9: ("Eldenoran Horse-scouts", 34, 34, 0),
    24: ("Frenzied Vorka", 40, 38, 0),
    29: ("Duadon River Serpent", 39, 27, 1),
    31: ("Élite Rune Hall Guard", 38, 32, 0),
    52: ("Vorka Rune Defenders", 40, 35, 0),
    53: ("Farmer’s Son", 19, 24, 0),
    68: ("Duadon River Serpent", 40, 32, 1),
    73: ("Armoured Vorka", 48, 46, 0),
    75: ("Zorkaan the Soultaker", 58, 46, 1),
    80: ("Sinistrari Captain (unarmoured)", 48, 30, 0),
    84: ("Frenzied Vorka", 44, 44, 0),
    92: ("Zorkaan the Soultaker", 48, 38, 0),
    101: ("Guard Dog", 25, 18, 0),
    126: ("Frenzied Vorka", 44, 41, 0),
    136: ("Zorkaan the Soultaker", 58, 46, 1),
    138: ("Eldenoran Horse-scouts", 34, 34, 0),
    154: ("Zorkaan the Soultaker", 58, 46, 1),
    160: ("Vorka Rune Defenders", 40, 35, 0),
    161: ("Vorka", 38, 36, 1),
    182: ("Zorkaan the Soultaker", 58, 46, 1),
    185: ("Eldenoran Horse-scouts", 34, 34, 0),
    196: ("Eldenoran Horse-scouts", 38, 36, 0),
    206: ("Duadon River Serpent", 39, 28, 1),
    211: ("Eldenoran Horse-scouts", 34, 34, 0),
    217: ("Frenzied Vorka", 44, 44, 0),
    223: ("Ogron (with Warhammer)", 42, 42, 0),
    245: ("3 Eldenoran Deserters", 37, 32, 0),
    264: ("Zorkaan the Soultaker", 46, 36, 0),
    265: ("Guard Dog", 25, 18, 0),
    277: ("Frenzied Vorka", 40, 38, 0),
    282: ("Zorkaan the Soultaker", 46, 35, 0),
    299: ("Vorka (wounded)", 36, 34, 1),
    304: ("Frenzied Vorka", 46, 46, 0),
    312: ("Guard Dog", 25, 18, 0),
    317: ("Duadon River Serpent", 39, 28, 1),
}
F1_IMMUNE = [161, 299]
F2_IMMUNE = [136]
F3_IMMUNE = [4, 29, 68, 75, 154, 182, 206, 317]
SHADOW = [92, 264, 282]
CS_MOD = {75: [-3], 92: [3], 136: [-3], 154: [-7], 182: [3],
          264: [3], 282: [3]}
SURVIVE3 = [75, 136, 154, 182]
IGNORE_ROUNDS = {9: [2], 138: [2], 185: [2], 206: [4], 211: [2]}
IGNORE_ELOSS = {101: [2], 265: [2], 312: [2]}
FORCE_UNARMED = [101, 312]
NAMED_DELTAS = {4: [1, 2], 24: [1, 2], 29: [1, 2], 52: [1, 2],
                68: [1, 2], 73: [1, 2], 75: [2, 2], 84: [1, 2],
                92: [2, 2], 126: [1, 2], 136: [2, 2], 154: [2, 2],
                160: [1, 2], 161: [1, 2], 182: [2, 2], 206: [1, 2],
                217: [1, 2], 245: [2, 2], 264: [2, 2], 277: [1, 2],
                282: [2, 2], 299: [1], 304: [1, 2], 317: [1, 2]}
DELTAS = {"Spawnsmite": (1, [4, 24, 29, 52, 68, 73, 84, 126, 160, 161,
                             206, 217, 277, 299, 304, 317]),
          "Kaistar": (2, [24, 52, 73, 75, 84, 92, 126, 136, 154, 160,
                          161, 182, 217, 245, 264, 277, 282, 304]),
          "Alema": (2, [75, 92, 136, 154, 182, 264, 282]),
          "Illuminatus": (2, [4, 29, 68, 206, 245, 317])}

RNT_ALL = [3, 16, 20, 33, 62, 94, 105, 106, 107, 117, 119, 124, 135,
           145, 155, 178, 180, 197, 201, 222, 228, 234, 249, 252, 258,
           272, 283, 288, 294, 295, 313, 315, 318, 320, 321, 328, 339,
           343]
_PARITY = [("==", "1"), ("==", "3"), ("==", "5"), ("==", "7"), ("==", "9")]
RNT_BANDS = {
    3: ([("<=", "3")], [30, 218]),
    16: ([("<=", "3")], [30, 218]),
    20: ([("<=", "3")], [167, 192]),
    33: ([("<=", "3")], [267, 122]),
    62: (_PARITY, [155]),
    94: ([("<=", "3")], [30, 218]),
    105: ([("<=", "4")], [53, 112]),
    106: ([("<=", "2")], [42, 273]),
    107: ([("<=", "4")], [333, 220]),
    117: ([("<=", "4")], [235, 78]),
    119: ([("<=", "3"), ("<=", "6")], [41, 305, 254]),
    124: ([("<=", "4")], [57, 244]),
    135: ([("<=", "4"), ("<=", "8")], [67, 284, 171]),
    145: ([("<=", "3"), ("<=", "6")], [118, 15, 322]),
    155: ([("<=", "4")], [57, 244]),
    178: ([("<=", "3")], [300, 80]),
    180: ([("<=", "3")], [167, 192]),
    197: ([("<=", "2"), ("<=", "7")], [172, 8, 346]),
    201: ([("<=", "3")], [43, 95]),
    222: ([("==", "0"), ("<=", "3")], [232, 81]),
    228: ([("<=", "3"), ("<=", "6")], [41, 305, 254]),
    234: ([("<=", "4")], [5, 166]),
    249: ([("<=", "6")], [107, 302]),
    252: ([("<=", "3"), ("<=", "8")], [99, 216, 153]),
    258: ([("<=", "7")], [245, 278]),
    272: ([("<=", "4")], [5, 166]),
    283: ([("<=", "4")], [193, 101]),
    288: ([("==", "0"), ("<=", "3")], [11, 341]),
    294: ([("<=", "4"), ("<=", "8")], [67, 284, 171]),
    295: ([("<=", "4")], [267, 122]),
    313: ([("<=", "3")], [55, 268]),
    315: ([("<=", "4")], [94, 3]),
    318: ([("<=", "4")], [5, 166]),
    320: ([("<=", "3"), ("<=", "7")], [265, 170, 89]),
    321: ([("<=", "6")], [275, 306]),
    328: ([("<=", "8")], [32, 234]),
    339: ([("<=", "4"), ("<=", "9")], [224, 307, 103]),
    343: ([("<=", "7")], [14, 212]),
}
# Roll-mod lines (roll<SID> = roll<SID> + n) fragment-locked per sect.
RNT_MODS = {
    3: ["+ 3"], 16: ["+ 3"], 94: ["+ 3"], 105: ["+ 1"], 107: ["+ 1"],
    119: ["+ 2"], 135: ["+ 3", "+ 2"], 145: ["+ 3", "+ 2"],
    178: ["+ 3", "+ 2", "+ 1"], 197: ["+ 3", "+ 2"], 228: ["+ 2"],
    252: ["+ 1"], 258: ["+ 5", "+ 2"], 294: ["+ 3", "+ 2"],
    320: ["+ 1", "+ 2"], 339: ["+ 3", "+ 2", "+ 1"], 343: ["+ 1"],
}

END_LOSSES = {3: [2], 4: [1], 8: [2], 15: [2], 22: [2], 30: [3],
              41: [4], 43: [3], 53: [2], 57: [2], 61: [4], 62: [2, 4],
              67: [6], 94: [4], 99: [8], 118: [3], 124: [2], 150: [1],
              153: [3], 172: [4], 216: [5], 220: [1], 224: [5],
              235: [2], 275: [3], 284: [3], 305: [2], 307: [3],
              322: [1], 333: [3], 334: [8]}
END_RESTORES = {226: [9]}
MEAL_EXEMPT = [37, 43, 78, 95, 99, 121, 153, 188, 189, 216, 220, 235,
               255, 266, 275, 302, 306, 324, 333]
MEAL_FORCED = [13, 63, 162, 194]
GOLD_PAY_AMOUNTS = {45: ["10"], 203: ["10"], 234: ["b24_lodging_gc"],
                    237: ["1", "3", "3", "5", "6", "6", "6", "7", "7",
                           "9", "10"]}
BOW_GATE = ("b24_bow_held() == 1 and b24_has_quiver == 1 and "
            "b24_arrows >= 1")

# Gated-leg cond dict exact (101 legs: plain49/neither2/defender5/
# sentinel8/superior2/newdisc3/bow5/gold2/outcome8/item17),
# re-censused from post-P5 chunks. Combat-outcome legs (win_rounds
# x6, sect80 loss comparison x2) are post-combat gates, category
# outcome. Tunnel-loop gates (shop237/labs/vials/tools/vault/
# lodging) divert to loop knots, not sects, locked separately.
def _g(disc):
    return "b24_has_gm(%s) == 1" % disc


GATED_COND = {}
for _s, _t, _c in [
        (5, 286, _g("Deliverance") + " and b24_is_defender() == 1"),
        (12, 146, _g("AnimalMastery")),
        (23, 76, _g("KaiAlchemy")),
        (23, 86, "b24_has_bardsmanship == 1 and b24_is_defender() == 1"),
        (25, 74, _g("Bardsmanship")),
        (25, 179, _g("KaiAlchemy")),
        (30, 331, _g("KaiAlchemy")),
        (35, 69, _g("KaiAlchemy")),
        (35, 238, BOW_GATE),
        (35, 316, "b24_has_elementalism == 1 and b24_is_defender() == 1"),
        (38, 337, _g("GrandNexus")),
        (40, 87, "b24_has_gallowbrush == 1"),
        (40, 169, "b24_has_volzoc == 1"),
        (40, 195, "b24_has_graveweed == 1"),
        (40, 271, "b24_has_ghilev == 1"),
        (40, 327, "b24_has_mokradon == 1"),
        (44, 291, BOW_GATE),
        (52, 35, "b24_win_rounds >= 6"),
        (52, 187, "b24_win_rounds <= 5"),
        (55, 242, BOW_GATE),
        (59, 259, _g("AnimalMastery")),
        (65, 203, "gold >= 10"),
        (70, 63, _g("AnimalMastery") + " and b24_is_superior() == 1"),
        (80, 64, "b24_last_eloss >= b24_last_lloss"),
        (80, 111, "b24_last_lloss > b24_last_eloss"),
        (82, 199, "b24_has_elementalism == 1 and b24_is_defender() == 1"),
        (83, 219, _g("KaiAlchemy")),
        (97, 2, _g("Telegnosis")),
        (109, 54, _g("KaiAlchemy")),
        (109, 165, _g("Bardsmanship")),
        (120, 308, "b24_has_astrology == 1"),
        (127, 151, _g("MagiMagic")),
        (127, 279, _g("GrandNexus")),
        (127, 347, _g("Elementalism")),
        (133, 331, _g("KaiAlchemy")),
        (140, 256, _g("KaiSurge").replace("== 1", "== 0") + " and "
         + _g("KaiScreen").replace("== 1", "== 0")),
        (140, 349, _g("KaiSurge") + " or " + _g("KaiScreen")),
        (141, 76, _g("KaiAlchemy")),
        (141, 86, "b24_has_bardsmanship == 1 and b24_is_defender() == 1"),
        (144, 48, _g("MagiMagic")),
        (144, 176, _g("GrandNexus")),
        (144, 269, _g("Elementalism")),
        (149, 194, _g("Assimilance")),
        (152, 311, _g("AnimalMastery")),
        (157, 264, _g("MagiMagic")),
        (157, 282, _g("KaiAlchemy")),
        (159, 45, "gold >= 10"),
        (160, 35, "b24_win_rounds >= 6"),
        (160, 187, "b24_win_rounds <= 5"),
        (163, 24, _g("KaiAlchemy")),
        (163, 277, _g("MagiMagic")),
        (167, 33, _g("Elementalism")),
        (167, 332, _g("KaiAlchemy")),
        (168, 6, BOW_GATE),
        (168, 131, _g("KaiAlchemy")),
        (168, 342, _g("MagiMagic")),
        (174, 201, "b24_has_elementalism == 1"),
        (174, 321, _g("Assimilance") + " and b24_is_superior() == 1"),
        (175, 136, "b24_has_blue_vial == 1"),
        (175, 154, "b24_has_yellow_vial == 1"),
        (175, 182, "b24_has_red_vial == 1"),
        (190, 84, _g("KaiAlchemy")),
        (190, 217, _g("MagiMagic")),
        (191, 150, _g("KaiScreen")),
        (198, 208, "b24_has_dungeon_keys == 1"),
        (209, 289, _g("KaiScreen")),
        (210, 233, _g("AnimalMastery")),
        (214, 4, _g("KaiSurge")),
        (214, 29, _g("MagiMagic")),
        (214, 96, _g("AnimalMastery") + " or b24_has_eye_lhaz == 1"),
        (214, 130, _g("KaiAlchemy")),
        (218, 331, _g("KaiAlchemy")),
        (221, 256, _g("KaiSurge").replace("== 1", "== 0") + " and "
         + _g("KaiScreen").replace("== 1", "== 0")),
        (221, 349, _g("KaiSurge") + " or " + _g("KaiScreen")),
        (231, 56, BOW_GATE),
        (231, 113, _g("KaiAlchemy")),
        (263, 335, "b24_has_tekaro_chalice == 1"),
        (268, 336, _g("KaiAlchemy")),
        (270, 296, "b24_has_tekaro_chalice == 1"),
        (280, 87, "b24_has_gallowbrush == 1"),
        (280, 169, "b24_has_volzoc == 1"),
        (280, 195, "b24_has_graveweed == 1"),
        (280, 271, "b24_has_ghilev == 1"),
        (280, 327, "b24_has_mokradon == 1"),
        (281, 28, _g("Elementalism")),
        (281, 125, _g("KaiSurge")),
        (299, 13, "b24_win_rounds <= 4"),
        (299, 174, "b24_win_rounds >= 5"),
        (319, 297, _g("GrandNexus")),
        (324, 36, _g("KaiAlchemy")),
        (340, 163, "b24_has_phosphor_bomb == 1"),
        (344, 225, "b24_has_herbmastery == 1"),
        (345, 36, _g("KaiAlchemy")),
]:
    GATED_COND[(_s, _t)] = _c
for _s in (58, 85, 91, 129, 166, 204, 213, 278):
    GATED_COND[(_s, 51)] = (_g("GrandPathsmanship")
                            + " and b24_is_sentinel() == 1")
DEFENDER_LEGS = [(5, 286), (23, 86), (35, 316), (82, 199), (141, 86)]
SENTINEL_LEGS = [(58, 51), (85, 51), (91, 51), (129, 51), (166, 51),
                 (204, 51), (213, 51), (278, 51)]
SUPERIOR_LEGS = [(70, 63), (174, 321)]
NEITHER_LEGS = [(140, 256), (221, 256)]
BOW_LEGS = [(35, 238), (44, 291), (55, 242), (168, 6), (231, 56)]
GOLD_LEGS = [(65, 203), (159, 45)]
NEWDISC_LEGS = [(120, 308), (174, 201), (344, 225)]
ITEM_LEGS = [(40, 87), (40, 169), (40, 195), (40, 271), (40, 327),
             (280, 87), (280, 169), (280, 195), (280, 271), (280, 327),
             (175, 136), (175, 154), (175, 182), (198, 208),
             (263, 335), (270, 296), (340, 163)]
OUTCOME_LEGS = [(52, 35), (52, 187), (80, 64), (80, 111), (160, 35),
                (160, 187), (299, 13), (299, 174)]
TUNNEL_CONDS = {
    237: ['gold >= 1',
          'gold >= 3 and weapons ? Dagger == 0 and b24_weapons_total() < 2',
          'gold >= 3 and weapons ? Quarterstaff == 0 and b24_weapons_total() < 2',
          'gold >= 5 and weapons ? Spear == 0 and b24_weapons_total() < 2',
          'gold >= 6 and weapons ? Sword == 0 and b24_weapons_total() < 2',
          'gold >= 6 and weapons ? Axe == 0 and b24_weapons_total() < 2',
          'gold >= 6 and weapons ? Mace == 0 and b24_weapons_total() < 2',
          'gold >= 7 and weapons ? Sword == 0 and b24_weapons_total() < 2',
          'gold >= 7 and weapons ? Warhammer == 0 and b24_weapons_total() < 2',
          'gold >= 9 and weapons ? Broadsword == 0 and b24_weapons_total() < 2',
          'gold >= 10 and b24_has_bow == 0 and b24_weapons_total() < 2'],
    128: ['has_backpack == 1 and pack_used() < pack_cap and b24_has_gallowbrush == 0',
          'has_backpack == 1 and pack_used() < pack_cap and b24_has_graveweed == 0',
          'has_backpack == 1 and pack_used() < pack_cap and b24_has_mokradon == 0',
          'has_backpack == 1 and pack_used() < pack_cap and b24_has_volzoc == 0'],
    274: ['has_backpack == 1 and pack_used() < pack_cap and b24_has_gallowbrush == 0',
          'has_backpack == 1 and pack_used() < pack_cap and b24_has_graveweed == 0',
          'has_backpack == 1 and pack_used() < pack_cap and b24_has_mokradon == 0',
          'has_backpack == 1 and pack_used() < pack_cap and b24_has_volzoc == 0'],
    256: ['b24_has_red_vial == 0', 'b24_has_blue_vial == 0',
          'b24_has_yellow_vial == 0'],
    349: ['b24_has_red_vial == 0', 'b24_has_blue_vial == 0',
          'b24_has_yellow_vial == 0'],
    79: ['has_backpack == 1 and pack_used() < pack_cap and b24_has_hammer == 0',
         'has_backpack == 1 and pack_used() < pack_cap and b24_has_rope == 0',
         'has_backpack == 1 and pack_used() < pack_cap and b24_has_pliers == 0',
         'has_backpack == 1 and pack_used() < pack_cap and b24_has_pincers == 0',
         'has_backpack == 1 and pack_used() < pack_cap and b24_has_spike == 0',
         'has_backpack == 1 and pack_used() < pack_cap and b24_has_plane == 0',
         'has_backpack == 1 and pack_used() < pack_cap and b24_has_saw == 0',
         'weapons ? Axe == 0 and b24_weapons_total() < 2'],
    292: ['has_backpack == 1 and pack_used() < pack_cap and b24_has_bowl == 0',
          'has_backpack == 1 and pack_used() < pack_cap and b24_has_mirror == 0',
          'has_backpack == 1 and pack_used() < pack_cap and b24_has_pitcher == 0',
          'has_backpack == 1 and pack_used() < pack_cap and b24_has_flute == 0'],
    71: ['weapons ? Mace == 0 and b24_weapons_total() < 2',
         'has_backpack == 1 and pack_used() < pack_cap and b24_has_shovel == 0'],
    323: ['weapons ? Mace == 0 and b24_weapons_total() < 2',
          'has_backpack == 1 and pack_used() < pack_cap and b24_has_shovel == 0'],
    54: ['b24_has_dungeon_keys == 0'],
    165: ['b24_has_dungeon_keys == 0'],
    225: ['has_backpack == 1 and pack_used() < pack_cap and b24_has_ghilev == 0'],
    186: ['has_backpack == 1 and pack_used() < pack_cap and b24_has_phosphor_bomb == 0'],
    310: ['has_backpack == 1 and pack_used() < pack_cap and b24_has_tekaro_chalice == 0'],
    91: ['has_backpack == 1 and pack_used() < pack_cap and b24_has_tekaro_chalice == 0',
         'b24_has_gm(GrandPathsmanship) == 1 and b24_is_sentinel() == 1'],
    328: ['gold > b24_lodging_gc'],
}

LOUD_EXPECT = {r"\*\*Took": (37, 15), r"\*\*Leave": (14, 14),
               r"\*\*Fired": (6, 6),
               r"\*\*Starved": (23, 23), r"\*\*Ate": (23, 23),
               r"\*\*Hunted": (19, 19), r"\*\*Restored": (1, 1),
               r"\*\*Lost": (32, 25), r"\*\*Paid": (14, 4),
               r"\*\*Recorded": (2, 1), r"\*\*Used": (11, 11),
               r"\*\*Replenished": (1, 1)}


def _load_mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    errors = []
    gen = 0
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P6 marker (bug)",
                              draft_hint="run draft.py --book 24 first (then enrich_p1..p5)")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    sblob = {sid: "\n".join(strip_ink_comment(ln) for ln in k.splitlines())
             for sid, k in tables.items()}
    rules = read_text(RULES) if RULES.exists() else ""
    blob = "\n".join(sblob.values())
    raw_blob = "\n".join(tables.values())
    qa = _load_mod("b24_qa_config", BOOK24 / "qa_config.py")
    qacfg = qa.QA
    counts = todo_counts(FULL, CHUNKS)

    def chk(cond, msg):
        nonlocal gen
        gen += 1
        if not cond:
            errors.append(msg)

    DIVERT_RE = re.compile(r"->\s*sect(\d+)")

    def divs_of(sid):
        return [int(m.group(1)) for m in DIVERT_RE.finditer(sblob[sid])]

    def call_pos(sid):
        m = re.search(r"->\s*combat\w*\(", sblob[sid])
        return m.start() if m else -1

    def setter_census(frag):
        return sorted(s for s in tables if frag in sblob[s])

    def setter_ok(sid, frag):
        return (sblob[sid].count(frag) >= 1
                and 0 <= sblob[sid].find(frag) < call_pos(sid))

    # --- Structure -------------------------------------------------------
    chk(sorted(tables) == list(range(1, 351)), "knots != 1..350")
    pairs = [(s, int(m.group(1))) for s in tables for m in DIVERT_RE.finditer(sblob[s])]
    chk(len(pairs) == 547 and len(set(pairs)) == 547,
        f"diverts occ/distinct {len(pairs)}/{len(set(pairs))} (want 547/547)")
    inbound = {t for _s, t in pairs}
    chk(sorted(set(tables) - inbound) == [1], "orphans raw != [1]")
    noedge = sorted(s for s in tables if not divs_of(s))
    chk(noedge == NOEDGE_TERMS, f"no-edge terminals {noedge} (want {NOEDGE_TERMS})")
    for s, t in sorted(PUZZLE_EXTRA):
        chk(t in divs_of(s), f"puzzle edge {s}->{t} missing")
    chk(divs_of(297) == [40, 248] and divs_of(148) == [280, 248]
        and divs_of(158) == [221, 26] and divs_of(319) == [297, 148],
        "puzzle routing divs drift (297/148/158/319)")
    for sid in qacfg["readability_focus"]:
        chk(tables[sid].count("// P2: split long") >= 1,
            f"sect{sid} P2 split marker missing")
    chk(sum(counts.values()) == 0, f"TODO total {dict(counts)} (want 0)")
    chk("TODO" not in raw_blob, "raw chunk text contains TODO marker (want 0)")
    chk("TODO" not in rules, "rules.ink contains TODO marker (want 0)")

    # --- Combat36 + setters ------------------------------------------------
    chk(sorted(COMBAT_TUPLES) == qacfg["expected_combat_list"], "combat tuple census drift vs qa_config")
    for sid, (name, cs, en, immune) in sorted(COMBAT_TUPLES.items()):
        chk(f'-> combat("{name}", {cs}, {en}, 0, 0, {immune})' in sblob[sid],
            f"sect{sid} combat tuple drift ({name} {cs}/{en} immune={immune})")
    chk("combat_temp(" not in blob, "combat_temp caller present (want 0 in B24)")
    for sid in COMBAT_TUPLES:
        m = re.search(r'->\s*combat\w*\("[^"]*",\s*\d+,\s*\d+,\s*(\d+),\s*(\d+)', sblob[sid])
        chk(m is not None and (int(m.group(1)), int(m.group(2))) == (0, 0),
            f"sect{sid} evade tuple drift (want (0,0): 0 combat evade offers in B24)")
    immune_sids = sorted(s for s in COMBAT_TUPLES
                         if re.search(r'->\s*combat\w*\("[^"]*",\s*\d+,\s*\d+,\s*\d+,\s*\d+,\s*1[,\ )]', sblob[s]))
    chk(immune_sids == sorted(F1_IMMUNE + F2_IMMUNE + F3_IMMUNE),
        f"immune_mb=1 call census drift {immune_sids} (want F1 x2 + F2 x1 + F3 x8 = 11)")
    chk(setter_census("~ b24_psychic_double = 1") == [], "psychic_double setter present (want 0)")
    chk(setter_census("b24_cs_mod_value") == [], "timed cs_mod_value setter present (want 0 in B24)")
    chk(setter_census("~ b24_unarmed_rounds") == [], "unarmed_rounds setter present (want 0)")
    for sid in F3_IMMUNE:
        chk(sblob[sid].count("~ b24_kai_immune = 1") == 1 and setter_ok(sid, "~ b24_kai_immune = 1"),
            f"sect{sid} kai_immune setter drift (F3)")
    chk(setter_census("~ b24_kai_immune = 1") == F3_IMMUNE, "kai_immune census drift (want F3 x8)")
    chk(sblob[136].count("~ b24_allbutkai_immune = 1") == 1 and setter_ok(136, "~ b24_allbutkai_immune = 1"),
        "sect136 allbutkai setter drift (F2)")
    chk(setter_census("~ b24_allbutkai_immune = 1") == F2_IMMUNE, "allbutkai census drift (want [136])")
    for sid in SHADOW:
        chk(re.search(r'->\s*combat\w*\("[^"]*",\s*\d+,\s*\d+,\s*0,\s*0,\s*0\)', sblob[sid]) is not None,
            f"sect{sid} shadow immune_mb drift (want 0: temporarily vulnerable)")
    got_csmod = {}
    for sid in tables:
        vs = [int(x) for x in re.findall(r"b24_combat_cs_mod\s*=\s*(-?\d+)", sblob[sid])]
        if vs:
            got_csmod[sid] = vs
    chk(got_csmod == CS_MOD, f"combat_cs_mod census drift {got_csmod}")
    for sid, vals in sorted(CS_MOD.items()):
        for v in vals:
            chk(setter_ok(sid, "~ b24_combat_cs_mod = %d" % v),
                f"sect{sid} cs_mod={v} setter not before call")
    for sid in SURVIVE3:
        chk(sblob[sid].count("~ b24_survive_rounds = 3") == 1 and setter_ok(sid, "~ b24_survive_rounds = 3"),
            f"sect{sid} survive_rounds=3 setter drift (Zorkaan vial variant)")
    chk(setter_census("~ b24_survive_rounds") == [75, 80, 136, 154, 182],
        "survive_rounds census drift (want survive-3 x4 + sect80 x1)")
    chk(sblob[80].count("~ b24_survive_rounds = 1") == 1 and setter_ok(80, "~ b24_survive_rounds = 1"),
        "sect80 survive_rounds=1 setter drift")
    chk(divs_of(80) == [64, 111],
        f"sect80 loss-leg routing divs {divs_of(80)} (want [64,111])")
    for frag in ("+ {b24_last_eloss >= b24_last_lloss}", "+ {b24_last_lloss > b24_last_eloss}"):
        chk(frag in sblob[80], f"sect80 loss cond {frag} drift")
    got_ign = {}
    for sid in tables:
        vs = re.findall(r"b24_ignore_rounds\s*=\s*(\d+)", sblob[sid])
        if vs:
            got_ign[sid] = [int(x) for x in vs]
    chk(got_ign == IGNORE_ROUNDS, f"ignore_rounds census drift {got_ign}")
    for sid, vals in sorted(IGNORE_ROUNDS.items()):
        chk(setter_ok(sid, "~ b24_ignore_rounds = %d" % vals[0]),
            f"sect{sid} ignore_rounds setter not before call")
    got_ign_e = {}
    for sid in tables:
        vs = re.findall(r"b24_ignore_eloss_rounds\s*=\s*(\d+)", sblob[sid])
        if vs:
            got_ign_e[sid] = [int(x) for x in vs]
    chk(got_ign_e == IGNORE_ELOSS, f"ignore_eloss_rounds census drift {got_ign_e} (want GuardDogs x3 =2)")
    chk(sblob[53].count("~ b24_eloss_half = 1") == 1 and setter_ok(53, "~ b24_eloss_half = 1"),
        "sect53 eloss_half setter drift (Farmer's Son)")
    chk(setter_census("~ b24_eloss_half = 1") == [53], "eloss_half census drift (want [53])")
    chk(setter_census("~ b24_force_unarmed = 1") == FORCE_UNARMED,
        "force_unarmed census drift (want [101,312]; sect265 has no unarmed sentence)")
    for sid in FORCE_UNARMED:
        chk(sblob[sid].count("~ b24_force_unarmed = 1") == 1 and setter_ok(sid, "~ b24_force_unarmed = 1"),
            f"sect{sid} force_unarmed setter drift")
    for sid, lo, dests in ((52, "5", [187, 35]), (160, "5", [187, 35]), (299, "4", [13, 174])):
        chk(divs_of(sid) == dests, f"sect{sid} win-rounds routing divs drift")
        chk(("b24_win_rounds <= %s" % lo) in sblob[sid], f"sect{sid} win_rounds <= {lo} cond drift")
        chk("b24_win_rounds >= " in sblob[sid], f"sect{sid} win_rounds high cond drift")
    got_deltas = {}
    for sid in tables:
        vs = re.findall(r"b24_kai_named_delta\s*=\s*(-?\d+)", sblob[sid])
        if vs:
            got_deltas[sid] = [int(x) for x in vs]
    chk(got_deltas == NAMED_DELTAS, f"kai_named_delta census drift {got_deltas}")
    for wname, (_delta, _sids) in sorted(DELTAS.items()):
        chk(setter_census('{ b24_kai_weapon == "%s":' % wname) == _sids,
            f"{wname} named-block sect census drift (want x{len(_sids)})")
    for wname in ("Magnara", "Sunstrike", "Valiance", "Ulnarias", "Raumas", "Firefall"):
        chk(blob.count('b24_kai_weapon == "%s"' % wname) == 0,
            f"{wname} combat trigger present (want 0: named-triggers-only ruling C)")
    chk(setter_census("-> b24_offer_alether ->") == [],
        "Alether offer present (want 0 in B24: 0 Alether mentions, inert parity)")

    # --- RNT38 ---------------------------------------------------------------
    roll_sects = sorted(s for s in tables if "roll_rnt()" in sblob[s])
    chk(roll_sects == RNT_ALL and roll_sects == qacfg["expected_rnt_list"],
        "roll_rnt census drift (want RNT38 == expected_rnt_list)")
    for sid, (conds, divs) in sorted(RNT_BANDS.items()):
        got_conds = re.findall(r"(?:roll|pick|tot)\d*\s*(<=|>=|>|<|==)\s*(\d+)", sblob[sid])
        chk(got_conds == conds and divs_of(sid) == divs,
            f"sect{sid} RNT band drift conds={got_conds} divs={divs_of(sid)} (want {conds} {divs})")
    for sid, mods in sorted(RNT_MODS.items()):
        for mfrag in mods:
            chk(f"~ roll{sid} = roll{sid} {mfrag}" in sblob[sid],
                f"sect{sid} RNT roll-mod {mfrag} drift")
    chk("~ roll321 = roll321 + (b24_rank_level - 5)" in sblob[321],
        "sect321 danger rank mod drift (roll + completions 0-3)")
    chk("~ roll328 = roll328 + b24_lodging_gc" in sblob[328],
        "sect328 lodging amount mod drift")
    for sid in (222, 288):
        chk("{ roll == 0:" in sblob[sid] and "~ roll = 10" in sblob[sid],
            f"sect{sid} zero-counts-as-10 mod drift")
    chk("(roll == 1 or roll == 3 or roll == 5 or roll == 7 or roll == 9)" in sblob[62]
        and divs_of(62) == [155],
        "sect62 parity bands drift (odd -2 / even -4, single continuation ->155)")

    # --- END losses / restores / meals / Gold -----------------------------------
    got_losses = {}
    for sid in tables:
        ll = [int(x) for x in re.findall(r"lw_end\s*=\s*lw_end\s*-\s*(\d+)", sblob[sid])]
        if ll:
            got_losses[sid] = ll
    chk(got_losses == END_LOSSES,
        f"digit END-loss dict drift (got {len(got_losses)} sids, want 31 sects/32 occ)")
    got_restores = {}
    for sid in tables:
        ll = [int(x) for x in re.findall(r"lw_end\s*=\s*lw_end\s*\+\s*(\d+)", sblob[sid])]
        if ll:
            got_restores[sid] = ll
    chk(got_restores == END_RESTORES,
        f"digit END-restore dict drift (got {got_restores}, want 226:+9)")
    chk(setter_census("~ lw_end = lw_end_max") == [226],
        "restore-to-original sect census drift (want [226])")
    for sid in MEAL_EXEMPT:
        chk(sblob[sid].count("= b24_require_meal()") == 1, f"sect{sid} forced-meal call != 1x")
        chk("**Hunted a meal (Grand Huntmastery). (END: {lw_end})**" in sblob[sid],
            f"sect{sid} hunted loud print drift")
        chk("**Ate 1 Meal." in sblob[sid], f"sect{sid} ate loud print drift")
        chk("**Starved" in sblob[sid], f"sect{sid} starved loud print drift")
    for sid in MEAL_FORCED:
        chk(sblob[sid].count("= b24_require_meal_forced()") == 1
            and "**Ate 1 Meal." in sblob[sid] and "**Hunted" not in sblob[sid],
            f"sect{sid} forced-meal (no GH exemption) drift")
    got_pay = {}
    for sid in tables:
        aa = re.findall(r"b24_pay_gold\(([^)]*)\)", sblob[sid])
        if aa:
            got_pay[sid] = aa
    chk(got_pay == GOLD_PAY_AMOUNTS, f"GC pay census drift {got_pay} (want occ14/4 sects)")
    chk("b24_gain_gold(" not in blob,
        "chunk GC gain present (want 0: no in-book GC gain sect in B24)")

    # --- Danger / notice / gated101 ---------------------------------------------
    CG = re.compile(r"\+\s*\{([^}]*)\}\s*\[([^\]]*)\].*?->\s*sect(\d+)")
    CC = re.compile(r"\+\s*\{([^}]*)\}\s*\[([^\]]*)\]")
    UC = re.compile(r"^\+\s*\[([^\]]*)\].*?->\s*sect(\d+)")
    got_cond, all_choices, labels = {}, {}, []
    for sid, k in tables.items():
        all_choices[sid] = []
        pending = None
        for ln in k.splitlines():
            line = strip_ink_comment(ln)
            m = CG.search(line)
            if m:
                got_cond[(sid, int(m.group(3)))] = m.group(1).strip()
                all_choices[sid].append((m.group(1).strip(), int(m.group(3))))
                labels.append(m.group(2))
                pending = None
                continue
            cm = CC.search(line)
            if cm:
                pending = (cm.group(1), 0, cm.group(2))
                continue
            if pending is not None:
                pending = (pending[0], pending[1] + 1, pending[2])
                dm = DIVERT_RE.search(line)
                if dm and pending[1] <= 3:
                    got_cond[(sid, int(dm.group(1)))] = pending[0].strip()
                    all_choices[sid].append((pending[0].strip(), int(dm.group(1))))
                    labels.append(pending[2])
                    pending = None
                    continue
                if pending[1] > 3:
                    pending = None
                continue
            um = UC.search(line.strip()) if line.strip().startswith("+") else None
            if um:
                all_choices[sid].append((None, int(um.group(2))))
                labels.append(um.group(1))
    chk(len(GATED_COND) == 101, "GATED_COND table != 101 (internal census bug)")
    chk(got_cond == GATED_COND, "generated gated101 cond dict drift vs GATED_COND")

    def classify(cond):
        if "b24_bow_held()" in cond:
            return "bow"
        if "b24_win_rounds" in cond or "b24_last_" in cond:
            return "outcome"
        if "b24_is_defender()" in cond:
            return "defender"
        if "b24_is_sentinel()" in cond:
            return "sentinel"
        if "b24_is_superior()" in cond:
            return "superior"
        if "== 0" in cond and "b24_has_gm" in cond:
            return "neither"
        if re.search(r"\bgold\b", cond):
            return "gold"
        if "b24_has_gm" in cond:
            return "plain"
        if any(("b24_has_" + low) in cond
               for low in ("elementalism", "astrology", "herbmastery", "bardsmanship")):
            return "newdisc"
        return "item"

    cls = {}
    for leg, cond in got_cond.items():
        cls.setdefault(classify(cond), []).append(leg)
    chk({k: len(v) for k, v in cls.items()} == {"plain": 49, "neither": 2,
                                                "defender": 5, "sentinel": 8,
                                                "superior": 2, "newdisc": 3,
                                                "bow": 5, "gold": 2,
                                                "outcome": 8, "item": 17},
        f"gated category census drift {{k: len(v) for k, v in cls.items()}}")
    chk(sorted(cls["plain"]) == sorted(set(GATED_COND) - set(DEFENDER_LEGS)
        - set(SENTINEL_LEGS) - set(SUPERIOR_LEGS) - set(NEITHER_LEGS)
        - set(BOW_LEGS) - set(GOLD_LEGS) - set(NEWDISC_LEGS)
        - set(ITEM_LEGS) - set(OUTCOME_LEGS)), "plain leg census drift (want x49 residual)")
    chk(sorted(cls["defender"]) == sorted(DEFENDER_LEGS), "defender leg census drift (want x5)")
    chk(sorted(cls["sentinel"]) == sorted(SENTINEL_LEGS), "sentinel leg census drift (want x8)")
    chk(sorted(cls["superior"]) == sorted(SUPERIOR_LEGS), "superior leg census drift (want x2)")
    chk(sorted(cls["neither"]) == sorted(NEITHER_LEGS), "neither leg census drift (want x2 sects140/221)")
    chk(sorted(cls["bow"]) == sorted(BOW_LEGS), "bow leg census drift (want x5)")
    chk(sorted(cls["gold"]) == sorted(GOLD_LEGS), "gold leg census drift (want x2)")
    chk(sorted(cls["newdisc"]) == sorted(NEWDISC_LEGS), "newdisc leg census drift (want x3 pure)")
    chk(sorted(cls["item"]) == sorted(ITEM_LEGS), "item leg census drift (want x17)")
    chk(sorted(cls["outcome"]) == sorted(OUTCOME_LEGS), "outcome leg census drift (want x8)")
    gated_terms = sorted(leg for leg in got_cond if leg[1] in NOEDGE_TERMS)
    chk(gated_terms == [(80, 111)],
        f"gated legs into no-edge terminals {gated_terms} (want only (80,111) sect80 loss leg)")
    fully_gated = sorted(s for s, ch in all_choices.items()
                         if ch and all(c is not None for c, _t in ch))
    chk(fully_gated == [52, 80, 140, 160, 221, 299],
        f"fully-gated knots {fully_gated} (want [52,80,140,160,221,299]: win-rounds x3 + sect80 + neither/or x2)")
    chk(blob.count("(Danger!)") == 12, "danger suffix census drift (want 12 mentions = 6 legs x2)")
    for sid in (46, 116, 243):
        chk(all(any(c is None and t == d for c, t in all_choices[sid]) for d in (229, 134)),
            f"sect{sid} danger legs gated (want open: ->229/134 ungated (Danger!) legs)")
    chk((80, 111) in got_cond and (80, 64) in got_cond,
        "sect80 legs not gated (want loss-comparison partition, not danger legs)")
    # Tunnel-loop gates (divert to loop knots, not sects): exact conds.
    for sid, want in sorted(TUNNEL_CONDS.items()):
        got_t = []
        for ln in sblob[sid].splitlines():
            mm = CC.search(ln)
            if mm:
                got_t.append(mm.group(1).strip())
        chk(got_t == want, f"sect{sid} tunnel conds drift {got_t} (want {want})")
    # Audit-only discharge: rank complements stay open (source neither/
    # yet-to-attain legs); boat legs sect174 likewise.
    chk(all(any(c is None and t == 294 for c, t in all_choices[s])
            for s in (58, 85, 91, 129, 166, 204, 213, 278)),
        "Sentinel complement legs gated (want open ->294 at all 8 clones)")
    chk(any(c is None and t == 299 for c, t in all_choices[70]),
        "sect70 complement leg gated (want open ->299)")
    chk(any(c is None and t == 117 for c, t in all_choices[174])
        and any(c is None and t == 185 for c, t in all_choices[174]),
        "sect174 boat legs gated (want open ->117/185 neither-complement pair)")
    chk(any(c is None and t == 148 for c, t in all_choices[319]),
        "hub319 complement leg gated (want open ->148)")
    # Hub175 vial routing: takes at sects256/349, erases at dests,
    # decline sect75 keeps any vial.
    chk(divs_of(175) == [182, 136, 154, 75], "hub175 routing divs drift")
    chk(any(c is None and t == 75 for c, t in all_choices[175]),
        "hub175 decline leg gated (want open ->75)")
    for _v, _erase in (("red_vial", 182), ("blue_vial", 136), ("yellow_vial", 154)):
        chk(setter_census("~ b24_has_%s = 1" % _v) == [256, 349],
            f"{_v} take census drift (want sects256/349 only)")
        chk(setter_census("~ b24_has_%s = 0" % _v) == [_erase],
            f"{_v} erase census drift (want sect{_erase} only; sect75 decline erases nothing)")
    # Shop237 sole sect exit + bow grant inside the loop.
    chk(divs_of(237) == [147], "shop237 sect divs drift (want sole exit ->147)")
    chk(sblob[237].count("~ b24_has_bow = 1") == 1, "shop237 bow grant drift")
    # Sect66 guarded replenish (qagate-sect66 verdict: equipmnt
    # quiver quantum six; guarded arrows<6 so larger stock kept).
    chk(sblob[66].count("~ b24_arrows = 6") == 1
        and "{ b24_has_quiver == 1 and b24_arrows < 6:" in sblob[66],
        "sect66 replenish guard/setter drift")
    chk(divs_of(66) == [140, 183], "sect66 legs drift (want ungated ->140/183)")

    # --- P5 gate locks (enrich_p5 LEGS x37) -------------------------------------
    _p5mod = _load_mod("b24_enrich_p5", HERE / "enrich_p5.py")
    chk(len(_p5mod.LEGS) == 37, "enrich_p5 LEGS != 37 (internal census bug)")
    for _sid, _old, _gate, _newlabel in _p5mod.LEGS:
        _dest = int(re.search(r"-> sect(\d+)", _old).group(1))
        chk(got_cond.get((_sid, _dest)) == _gate,
            f"sect{_sid} P5 gate cond drift for ->{_dest} (want {_gate!r})")
        if _newlabel is not None:
            chk(f"[{_newlabel}] **{_newlabel}**" in sblob.get(_sid, ""),
                f"sect{_sid} P5 renamed label missing {_newlabel!r}")

    # --- R1 review locks (enrich_p5 R1_RENAMES + clothes + tunnel91) ----------
    for _sid, _old, _new in _p5mod.R1_RENAMES:
        chk(f"[{_new}] **{_new}**" in sblob.get(_sid, ""),
            f"sect{_sid} R1 rename label missing {_new!r}")
    chk("[Use it.]" not in blob and "[Use it (" not in blob
        and "+ [Do not.]" not in blob and "Do not possess this " not in blob
        and "[Yet to attain" not in blob
        and "[Target the rune that is embedded.]" not in blob,
        "R1 rename residue in chunks (unnamed/bare/possess-claim label survives)")
    for _sid in (156, 348):
        chk(sblob[_sid].count("{ pack_used() + 2 > pack_cap:") == 1
            and ("~ temp got%da = b24_lose_one_pack_item()" % _sid) in sblob[_sid]
            and ("~ temp got%db = b24_lose_one_pack_item()" % _sid) in sblob[_sid],
            f"sect{_sid} Kai Clothes discard-enough lock drift (R1 fix)")

    # --- Bow + inert families + rank ----------------------------------------------
    chk(setter_census("b24_use_arrow()") == [6, 238, 242, 262, 291, 293],
        "b24_use_arrow caller census drift (want x6 fire sects)")
    chk(setter_census("b24_bow_held()") == [35, 44, 55, 168, 231],
        "bow-gate sect census drift (want 5 legs)")
    chk("b24_arrows >= 2" not in blob and "b24_arrows >= 3" not in blob,
        "multi-arrow gate present (want 0: no two-arrow sentence in B24)")
    chk(setter_census("~ b24_gear_confiscated = 1") == []
        and setter_census("~ b24_gear_confiscated = 0") == [],
        "gear-confiscated chunk setter present (want 0: no confiscation asterisk in B24)")
    chk("~ b24_rank_level" not in blob,
        "rank_level chunk setter present (want 0: rules wizard owns it)")

    # --- Loud census ----------------------------------------------------------------
    for pat, (occ, nsids) in LOUD_EXPECT.items():
        got_occ = sum(len(re.findall(pat, sblob[s])) for s in tables)
        got_sids = sum(1 for s in tables if re.search(pat, sblob[s]))
        chk((got_occ, got_sids) == (occ, nsids), f"loud census {pat} {got_occ}/{got_sids} (want {occ}/{nsids})")

    # --- Rules: wizard / kai-ray / resets / rank -------------------------------------
    chk(any(ln.startswith("LIST GrandMaster = GrandWeaponmastery, AnimalMastery, Deliverance, Assimilance, GrandHuntmastery, GrandPathsmanship, KaiSurge, KaiScreen, GrandNexus, Telegnosis, MagiMagic, KaiAlchemy, Astrology, Herbmastery, Elementalism, Bardsmanship") for ln in rules.splitlines()),
        "GrandMaster LIST order drift")
    for frag, want in [
        ("**Choose 5 Grand Master Disciplines.", 1),
        ("{5 - LIST_COUNT(grand_master)}", 1),
        ("~ b24_disc_quota = 5", 1),
        ("~ b24_disc_quota = 6", 1),
        ("~ b24_disc_quota = 7", 1),
        ("~ b24_disc_quota = 8", 1),
        ("~ b24_gwm_quota = 1", 1),
        ("~ b24_gwm_quota = 2", 1),
        ("~ b24_gwm_quota = 3", 1),
        ("~ b24_gwm_quota = 4", 1),
        ("~ b24_rank_level = 5", 1),
        ("~ b24_rank_level = 6", 1),
        ("~ b24_rank_level = 7", 1),
        ("~ b24_rank_level = 8", 1),
        ("~ b24_wiz_completions = 1", 1),
        ("~ b24_wiz_completions = 2", 1),
        ("~ b24_wiz_completions = 3", 1),
        ("Grand Weaponmastery: choose 1 weapon (Senior mastery)", 1),
        ("{1 - LIST_COUNT(b24_gwm)}", 1),
        ("LIST_COUNT(b24_gwm) >= b24_gwm_quota", 1),
        ("kit_picks >= 5", 1),
        ("choose 5 items, only two of which may be Weapons", 1),
        ("~ pack_cap = 10", 2),
        ("~ b24_arrows = 6", 2),
        ("roll_rnt() + 25", 2), ("roll_rnt() + 30", 2), ("roll_rnt() + 20", 4),
        ("function b24_curing_tick", 1),
        ("b24_curing_used >= 10", 1),
        ("-> b24_offer_laumspur ->", 2),
        ("[Use Kai-ray.]", 3),
        ("foe_end = foe_end - 15", 3),
        ("[Swallow Cowana dose.]", 1),
        ("[Use Pouch of Seota Dust.]", 1),
        ('~ combat_result = "survived"', 3),
        ('{ b24_kai_weapon != "" and b24_force_unarmed == 0 and b24_gear_confiscated == 0:\n    ~ cs = cs + 5\n}', 1),
        ("{ b24_kai_named_delta != 0 and b24_force_unarmed == 0 and b24_gear_confiscated == 0:", 1),
        ("{ b24_combat_cs_mod != 0:", 1),
        ("{ b24_has_talisman_defiance == 1:", 3),
        ("[Broadsword (Weapons)]", 1),
        ("[Quarterstaff (Weapons)]", 0),
        ("[Flute (Backpack)]", 0),
        ("~ b24_has_lute = 1", 1),
        ("~ b24_has_flute = 1", 1),
    ]:
        chk(rules.count(frag) == want, f"rules fragment {frag!r} count {rules.count(frag)} (want {want})")
    ray_guard = ("+ { b24_is_sun_prince() == 1 and b24_has_gm(KaiSurge) == 1 and "
                 "b24_kai_ray_used == 0 and lw_end > 10 and b24_kai_immune == 0 }")
    chk(rules.count(ray_guard) == 3, "kai-ray guard fragment != 3 clones (unreachable at quotas 5/6/7/8)")
    chk("Sommerswerd" not in blob, "chunks Sommerswerd hits present (want 0: series reset)")
    chk("~ b24_has_skarn_ska = 1" not in blob and "~ b24_has_platinum_amulet = 1" not in blob,
        "Skarn/Platinum chunk setter present (want 0: series reset)")
    chk("~ b24_has_moonstone = 1" not in blob and "~ b24_has_moonstone = 1" not in rules,
        "moonstone setter present (want 0: excluded from B24 carry, 0 sects)")
    chk("b24_has_cowana" not in blob, "chunk Cowana toggle present (want 0 in B24)")
    _vet = rules[rules.find("=== veteran_character ==="):rules.find("=== new_character_new ===")]
    chk("kit_picks" not in _vet and "armoury_pick" not in _vet,
        "veteran slice contains kit repick (want none: NO new kit selection)")
    chk("~ veteran_mode = 1" in _vet
        and all(_vet.count("~ b24_rank_level = %d" % n) == 1 for n in (6, 7, 8)),
        "veteran entry setters drift (mode/rank6/7/8 x1ea)")
    _new_slice = rules[rules.find("=== new_character_new ==="):]
    kit_labels = ["[Axe (Weapons)]", "[Sword (Weapons)]",
                  "[Quiver (6 Arrows, Special)]", "[Lute (Backpack)]",
                  "[Dagger (Weapons)]", "[Bow (Weapons)]", "[2 Meals]",
                  "[Rope (Backpack)]", "[Laumspur Potion (1 dose)]",
                  "[Broadsword (Weapons)]"]
    kit_pos = [_new_slice.find(x) for x in kit_labels]
    chk(all(p >= 0 for p in kit_pos) and kit_pos == sorted(kit_pos),
        f"kit 5-of-10 equipmnt order drift {kit_pos}")
    nvar = len(re.findall(r"^VAR ", rules, re.M))
    nb24 = len(re.findall(r"^VAR b24_", rules, re.M))
    nb24has = len(re.findall(r"^VAR b24_has_", rules, re.M))
    chk((nvar, nb24, nb24has) == (233, 231, 123), f"VAR census {nvar}/{nb24}/{nb24has} (want 233/231/123)")
    _rg = rules[rules.find("=== function b24_reset_gear() ==="):rules.find("=== function b24_wiz_weapons_total() ===")]
    for v in sorted(set(re.findall(r"VAR (\w+)", rules))):
        if v.startswith("b24_") or v in ("grand_master", "retained"):
            chk((("~ %s =" % v) in _rg), f"VAR {v} not reset in reset_gear+wiz_reset+sync union")
    _clr_start = rules.find("=== function b24_clear_combat_flags() ===")
    _clr_end = rules.find("\n===", _clr_start + 10)
    _clr = rules[_clr_start:_clr_end]
    for frag in ("~ b24_psi_immune = 0", "~ b24_kai_immune = 0", "~ b24_ray_only = 0",
                 "~ b24_allbutkai_immune = 0", "~ b24_alether_active = 0",
                 "~ b24_kai_named_delta = 0", "~ b24_combat_cs_mod = 0",
                 "~ b24_cs_mod_value = 0", "~ b24_cs_mod_from_round = 0",
                 "~ b24_cs_mod_to_round = 0", "~ b24_survive_rounds = 0",
                 "~ b24_kai_ray_used = 0", "~ b24_force_unarmed = 0",
                 "~ b24_unarmed_rounds = 0", "~ b24_psychic_double = 0",
                 "~ b24_ignore_rounds = 0", "~ b24_eloss_half = 0",
                 "~ b24_ignore_eloss_rounds = 0", "~ b24_somm_barred = 0",
                 "~ b24_twohand_gate = 0"):
        chk(frag in _clr, f"clear_combat_flags missing {frag}")
    chk(rules.count("~ b24_kai_ray_used = 0") == 5,
        "kai_ray_used resets != 5 (clear + clone entries + wiz_reset)")
    # Last-loss record must NOT be cleared at combat exit (sect80
    # caller reads it after return); reset at clone entries instead.
    chk("~ b24_last_lloss = 0" not in _clr and "~ b24_last_eloss = 0" not in _clr,
        "clear_combat_flags still clears last-loss (sect80 eq-only bug)")
    chk(rules.count("~ b24_last_lloss = 0") == 8 and rules.count("~ b24_last_eloss = 0") == 8,
        "last-loss resets != 8 (3 clone entries + 3 clone dead-entries + reset_gear/wiz_reset)")
    _rec = "~ b24_last_lloss = lloss + kai_loss + psi_loss"
    chk(rules.count(_rec) == 3, "sect80 surge-inclusive record != 3 clones")
    _pos = 0
    for _ in range(3):
        _ri = rules.find(_rec, _pos)
        _kai_a = rules.rfind("~ kai_loss = b24_kai_cost", 0, _ri)
        _psi_a = rules.rfind("~ psi_loss = 2", 0, _ri)
        chk(0 <= _kai_a < _psi_a < _ri, "sect80 clone surge-assign order drift (kai < psi < record)")
        _pos = _ri + 1
    chk(rules.count("~ gold = 50") == 2 and rules.count("{ gold > 50:") == 2
        and rules.count("{ gold < 0:") == 2,
        "GC cap50/floor0 helper frags drift (gain+pay; ruling B)")
    chk(rules.count("~ b24_last_starve = 3") == 3 and rules.count("~ meals = meals - 1") == 4,
        "require_meal starve-3/eat-1 frags drift (want x3/x4 incl reset + offer eat sites)")
    chk("~ lw_end = lw_end + 1\n~ b24_curing_used = b24_curing_used + 1" in rules,
        "curing tick +1 END/+1 used drift")

    # Pool completeness (B23 R3 pattern): counted+settable toggles
    # must be losable. R3(B24): Kai Clothes IS in the generic pool
    # (sects284/333 source has no exclusion); the sect67 exclusion
    # is caller-local (enrich_p2 _lose_two_pack stash/restore).
    def _fn_slice(fname):
        _i = rules.find("=== function %s" % fname)
        _j = rules.find("=== function", _i + 10)
        return rules[_i:_j] if _i >= 0 else ""
    _setters = set(re.findall(r"~ (b24_has_\w+) = 1", rules + blob))
    _sp_counted = set(re.findall(r"\{ (b24_has_\w+) == 1:", _fn_slice("b24_special_count()")))
    _sp_pool = set(re.findall(r"\{ (b24_has_\w+) == 1:", _fn_slice("b24_lose_one_special()")))
    chk(not ((_setters & _sp_counted) - _sp_pool),
        "special pool incomplete: %s counted+settable but unlosable" % sorted((_setters & _sp_counted) - _sp_pool))
    _pu_line = [ln for ln in _fn_slice("pack_used()").splitlines() if "return LIST_COUNT" in ln]
    _pack_vars = set(re.findall(r"\b(b24_has_\w+|b24_cowana|b24_liera)\b", _pu_line[0])) if _pu_line else set()
    _pack_pool = set(re.findall(r"\{ (b24_has_\w+|b24_cowana|b24_liera) [=>]", _fn_slice("b24_lose_one_pack_item()")))
    chk(((_setters & _pack_vars) - _pack_pool) == set(),
        "pack pool incomplete: %s counted+settable but unlosable (want empty; R3 clothes in pool)" % sorted((_setters & _pack_vars) - _pack_pool))
    chk("b24_has_kai_clothes" in _pack_pool,
        "pack pool missing Kai Clothes branch (R3: sects284/333 must be able to lose it)")
    chk("~ temp had_clothes67 = b24_has_kai_clothes" in sblob[67]
        and "~ b24_has_kai_clothes = 0" in sblob[67]
        and "~ b24_has_kai_clothes = had_clothes67" in sblob[67],
        "sect67 Kai Clothes caller-local stash missing (R3)")
    # R2 exception: sect39 hand-weapon pool deliberately EXCLUDES Bow/
    # Silver Bow (source "neither a Bow, nor your Kai Weapon"); a Bow-only
    # holder loses nothing (loud print). Pool must hold 0 b24_has branches
    # (weapons_total vars are exactly the excluded Bow/Silver pair) and
    # exactly 9 hand-weapon LIST branches.
    _w_pool = set(re.findall(r"\{ (b24_has_\w+) == 1:", _fn_slice("b24_lose_one_weapon()")))
    chk(_w_pool == set() and _fn_slice("b24_lose_one_weapon()").count("weapons ?") == 9,
        "sect39 weapon pool drift (want 0 b24_has branches [Bow/Silver excluded R2], 9 hand branches)")
    # R3(B24) lists + Dec 11 shared draft __list__ emission + fragment completions.
    chk(all(q in sblob[148] for q in (
        "How many gate guards did you encounter when you first arrived at Duadon?",
        "How many Grand Master Disciplines are achieved upon reaching the rank of Kai Grand Guardian?",
        "How many bridges still remained intact at Quarlen when the New Order Kai entered the town?")),
        "sect148 three questions missing (R3 <ol> restore)")
    chk(all(("fatal when swallowed" in sblob[s] and "induces sleep for 1" in sblob[s]
             and "irreversible blindness" in sblob[s] and "violent hallucinations" in sblob[s])
            for s in (128, 274)),
        "lab potion descriptors missing at sects128/274 (R3 <ol> restore)")
    chk("Hammer, Pliers, Pincers, Axe (Weapon), Rope, Spike, Plane, Saw." in sblob[79],
        "sect79 tool list missing (R3 <ol> restore)")
    chk("Arrows 1 Gold Crown (per arrow)" in sblob[237] and "Bows 10 Gold Crowns." in sblob[237],
        "sect237 sign price list missing (R3 <ol> restore)")
    chk("Bowl, Mirror, Pitcher, Flute." in sblob[292],
        "sect292 vault list missing (R3 <ol> restore)")
    chk("picked is 3 or lower, he tells you the way." in sblob[222]
        and "picked is 3 or lower.\n" not in sblob[222],
        "sect222 dangling conditional not completed (R3)")
    chk("If you have survived this painful fall, you may continue." in sblob[224],
        "sect224 dangling conditional not completed (R3)")
    chk(rules.count("[Back to disciplines (kit picks reset).]") == 2,
        "armoury Back-to-disciplines reset-warning label drift (R3, want x2)")

    # --- Curing wired (P3) ------------------------------------------------------------
    h0 = sum(sblob[s].count("~ end_section_healing(0)") for s in tables)
    h1 = sum(sblob[s].count("~ end_section_healing(1)") for s in tables)
    ntick = blob.count("~ b24_curing_tick(0)")
    chk((h0, h1, ntick) == (314, 36, 314), f"healing/curing census {h0}/{h1}/{ntick} (want 314/36/314)")
    for sid in tables:
        want = 1 if "~ end_section_healing(0)" in sblob[sid] else 0
        chk(sblob[sid].count("~ b24_curing_tick(0)") == want, f"sect{sid} curing tick count drift")

    # --- Media46 + frontmatter disposition ----------------------------------------------
    p4mod = _load_mod("b24_enrich_p4", HERE / "enrich_p4.py")
    chk(len(p4mod.LARGE_MAP) == 20
        and sum(len(v) for v in p4mod.INSERT_MAP.values()) == 26,
        "media map census drift (want 20 ill + 26 small placements/24 sects =46)")
    img_lines = re.findall(r"# IMAGE: (\S+)", blob)
    chk(len(img_lines) == 46 and len(set(img_lines)) == 32,
        f"IMAGE lines {len(img_lines)}/distinct {len(set(img_lines))} (want 46/32)")
    chk(set(img_lines) == ({"ill%d.png" % i for i in range(1, 21)}
                           | {"small%d.png" % i for i in range(1, 13)}),
        "IMAGE set != ill1..20+small1..12 (frontmatter PNG leaked in / inline missing)")
    for png in sorted(set(img_lines)):
        fp = FULL / png
        chk(fp.exists() and fp.stat().st_size > 0, f"media file {png} missing/empty in build/full")
    cov = FULL / "cover.jpg"
    chk(cov.exists() and cov.stat().st_size > 0, "cover.jpg missing in build/full")
    if cov.exists():
        with open(cov, "rb") as fh:
            head8 = fh.read(24)
        is_png = head8[:8] == b"\x89PNG\r\n\x1a\n"
        if is_png and len(head8) >= 24:
            dims = struct.unpack(">II", head8[16:24])
        elif head8[:2] == b"\xff\xd8":
            data = cov.read_bytes()
            dims, i = None, 2
            while i + 9 < len(data):
                if data[i] != 0xFF:
                    break
                mk = data[i + 1]
                if mk in (0xC0, 0xC2):
                    dims = (struct.unpack(">H", data[i + 5:i + 7])[0],
                            struct.unpack(">H", data[i + 7:i + 9])[0])
                    break
                ln = struct.unpack(">H", data[i + 2:i + 4])[0]
                i += 2 + ln
            if dims is not None:
                dims = (dims[1], dims[0])
        else:
            dims = None
        chk(dims == (480, 800), f"cover dims {dims} (want 480x800)")

    # --- Labels ---------------------------------------------------------------------------
    chk(all(len(x) <= 85 for x in labels), f"choice label >85 chars (max {max((len(x) for x in labels), default=0)})")
    chk(not any(re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", x) for x in labels),
        "digit-leak choice label present")

    # --- R5/tunnel-sweep: tunnel-return crash lock (book24) -------------------------
    # Sect knots are entered by normal divert; a bare ->-> (tunnel return)
    # in a sect-knot gather pops an empty frame stack. Exit branches now
    # fall through their "-" gather; the chunk count must stay 0.
    chk(blob.count("->->") == 0,
        f"chunk tunnel-return lines {blob.count('->->')} (want 0; R5/tunnel-sweep crash lock)")

    # --- qa_config FINAL locks --------------------------------------------------------------
    chk(qacfg["expected_combat_knots"] == 36 and qacfg["expected_combat_blocks"] == 36
        and qacfg["expected_rnt_knots"] == 38, "qa expects drift (want 36/36/38)")
    chk(qacfg["expected_combat_list"] == sorted(COMBAT_TUPLES) and qacfg["expected_rnt_list"] == RNT_ALL,
        "qa expected lists drift")
    chk(qacfg["orphan_allow"] == [], "orphan_allow drift (want [])")
    chk(qacfg["danger_choices"] == {46: [229, 134], 116: [229, 134], 243: [229, 134]},
        "danger_choices drift (want P4 lock unmoved)")
    chk(qacfg["notice_texts"] == {}, "notice_texts drift (want {} P4 lock unmoved)")
    chk(qacfg["mech_untodoed_allow"] == [] and qacfg["mech_nodigit_allow"] == [],
        "mech allows drift (want []/[])")
    chk(qacfg["readability_focus"] == [350, 102, 227, 1, 226, 261, 124, 318, 234, 348, 40],
        "readability_focus drift")
    chk(qacfg["rnt_mix_skip"] == [339] and qacfg["rnt_bespoke_skip"] == []
        and qacfg["rnt_unit_loop_skip"] == [],
        "rnt skips drift (want mix[339]/bespoke[]/unit-loop[]: sect339 else band mod-reachable only; all other RNT sects partition clean, sect62 single-dest auto-passes bespoke check)")
    chk(qacfg["directed_test"] == "directed_b24", "directed_test drift (want directed_b24)")
    chk(qacfg["montecarlo_enabled"] is True, "montecarlo_enabled drift (want True)")
    chk(qacfg["mc_expect"] == {"blocks": 36, "knots": 36, "evAllow": 0, "drain": 0,
                               "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0,
                               "ally": 0, "carry": 0, "temp": 0, "breath": 0, "oneround": 0,
                               "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0,
                               "winbranch": 0, "thresh": 0}, "mc_expect drift")
    chk(qacfg["mc_allow_midlow"] == [4, 9, 24, 29, 31, 52, 68, 73, 75, 80, 84, 92, 126,
                                    136, 138, 154, 160, 161, 182, 185, 196, 206, 211, 217,
                                    223, 245, 264, 277, 282, 299, 304, 317],
        "mc_allow_midlow drift (want FAILMID32 measured N2000)")
    chk(qacfg["mc_check_timeouts_zero"] is True, "mc_check_timeouts_zero drift (want True)")
    chk(qacfg["mc_check_evdead_zero"] is False and qacfg["mc_check_sword"] is False
        and qacfg["mc_dbl_rules_cond"] is False and qacfg["mc_check_shield"] is False
        and qacfg["mc_check_helm"] is False and qacfg["mc_check_waist"] is False
        and qacfg["mc_helm_cs"] == 0 and qacfg["mc_helm_end"] == 0,
        "MC held-False flags drift (want evdead/sword/dbl/shield/helm/waist False, helm 0/0)")


    # --- R2 review locks (Dec 11) ------------------------------------------
    for _fn in ("b24_require_meal()", "b24_require_meal_forced()"):
        chk("{ lw_dead == 1:" in _fn_slice(_fn),
            "R2 meal helper dead guard missing in %s" % _fn)
    chk(sblob[344].count("+ {b24_has_herbmastery == 1} [Herbmastery.]") == 1
        and "b24_has_gm(Herbmastery)" not in sblob[344],
        "R2 sect344 Herbmastery toggle gate drift")
    for _rank in (5, 6, 7, 8):
        _off = _rank - 5
        chk(any(_r + _off == 6 for _r in range(10))
            and any(_r + _off == 7 for _r in range(10)),
            "sect321 boundary totals 6/7 unreachable at rank %d" % _rank)
    chk(blob.count("-> take256") >= 1 and blob.count("-> take349") >= 1
        and "b24_has_blue_vial == 0" in blob and "b24_has_yellow_vial == 0" in blob,
        "R2 hub175 vial take-tunnel loop drift (both-vials carriage)")
    for _frag in ("round <= b24_ignore_eloss_rounds",
                  "round >= b24_survive_rounds", "~ eloss = eloss / 2"):
        chk(rules.count(_frag) == 3,
            "combat reader boundary frag drift %r (want x3 clones)" % _frag)
    chk(rules.count("~ b24_has_seota_dust = 1") == 1
        and rules.count("[Use Pouch of Seota Dust.]") == 1
        and blob.count("~ b24_has_seota_dust = 1") == 0,
        "R2 seota lock drift (wizard setter x1 + use choice x1 + 0 chunk setters)")

    seen = set(patched) | set(skipped)
    print(f"p6: patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p6: audit checks={gen} errors={len(errors)}")
    if errors:
        for e in errors:
            print("ERROR: %s" % e, file=sys.stderr)
        return 1
    print("p6: PASS all final-locks audits (gated101/combat36/RNT38/VAR233/media46)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
