#!/usr/bin/env python3
"""P6 final audit + QA-GATE locks for Book 25 (idempotent, AUDIT-ONLY).

Re-derived for B25 (Dec 11; see decisions.log p6-*). Pattern follows
book24/tools/enrich_p6.py (B24 P6 + QA-GATE final form), with every
sect number/stat/cond re-censused from the post-P5 generated chunks
and rules.ink. PATCHES is EMPTY: the P6 audit coded NO chunk change.
The P5 possess-turn audit already gated the 3 genuine misses
(sect168 KaiAlchemy/MagiMagic + sect255 KaiScreen, locked below via
enrich_p5 LEGS); every other positive possession leg was gated at
P2/P4, and the remaining hits are complements (correctly open,
locked below). Everything FAILS LOUD (exit 1) on any invariant
break, including the QA-GATE locks:

- Structure: 350 knots / 566 sect diverts (566 distinct pairs) /
  orphans raw [1, 38]; no-edge terminals 8 [61,227,249,269,297,323,
  336 death + 350 victory]; puzzle edges 219->12, 39/256/293/348->20,
  11/300->105 (x7, no hub sect in B25); P2 readability split x1
  (sect282); sect38 documented unreachable (own footnote fn7,
  equivalent to sect301; kept in orphan_allow [38], never coded
  reachable; legal union in directed_b25 is 349 = all-but-38).
- TODO total 0 in chunks AND raw chunk text AND rules.ink (held
  from P5). Healing(0)=311 / healing(1)=39 disjoint; Curing tick
  WIRED x311 (P3 capped tick x10/adventure; every healing(0) knot
  carries exactly one b25_curing_tick(0)).
- Combat39 exact tuples: plain combat() x39 (0 combat_temp callers
  -- B25 temp/named mods are conditional sect-side setters);
  evade-after-N x7 sects84(=3)/97(=5)/190(=4)/207(=4)/265(=6)/
  279(=5)/324(=4) (allow,evade_rounds)==(1,N) on those, (0,0) on
  the other 32; immunity immune_mb arg ==1 exactly on F1
  Mindblast-only x1 [84] + F3 immune-to-all x5 [140,172,183,187,222]
  (kai_immune setters == F3 list; no F2 sect in B25, allbutkai
  setters 0); zombie clones sects140/172/187/222 survive_rounds=3
  (->260) + KaiScreen-absent cs_mod -3 conditional + Platinum
  Amulet lloss_reduce=5 conditional (b25_has_platinum_amulet,
  floored 0); sect265 ignore_eloss_rounds=1 + lloss_double_rounds=1
  (R1 double-bind); sect312 blindness cs_mod -15; sect237 timed
  win-rounds legs (<=3 ->293 / >=4 ->184); inert clone shapes 0
  chunk setters (eloss_half/force_unarmed/ignore_rounds/
  psychic_double/unarmed_rounds/timed cs_mod_value); Kai Weapon
  named deltas ruling C (Raumas +1 x8 sects, Kaistar +2 x7,
  Spawnsmite +1 x3, Alema +2 x5, Valiance +3 x6, Firefall +3 x1;
  Magnara/Sunstrike/Ulnarias/Illuminatus 0 triggers), every named
  block asterisk-gated (b25_kai_weapon_asterisk == 0); Alether
  offers x0 (inert parity).
- Rank gates: Guardian sect87 (GH) + sect223 (Assimilance +
  KaiSurge legs) + sect304 (Elementalism) x4; Defender-or-higher
  sect20 (Elementalism toggle + defender); Sentinel-or-higher
  sect238 (GrandWeaponmastery); Superior sects91 (AnimalMastery)
  + 139 (Bardsmanship toggle); Duadon previous-adventure sects
  49/67/132/294/325 ->255 (b25_visited_duadon == 1, wizard-set for
  Book-24 completers; Not ->136 open at all x5). Kai Weapon
  asterisk lifecycle: set sect49 =1, clearers sects341/294/132/229
  (clear-if-set =0), gate sect153 (225 iff 0 / 341 iff 1).
- RNT44: roll_rnt() presence == expected list; band conds/divs
  exact x44 (roll<N> / roll shapes; parity sects128/151 single-
  continuation locks + odd/even losses 128: odd5/even3, 151:
  odd3/even5); rank-mod sects47 (roll + (rank_level - 6), guard
  rank > 6) + 318 (roll + (rank_level - 7), guard rank > 7)
  fragment-locked; roll-mod lines fragment-locked on the 26
  mod sects (+1/-1/+2/+3/+4/+5/-2 forms).
- END digit-loss dict exact (50 sects / 52 occ, incl. parity
  sects128/151 x2ea + P1 mech debts sects10/13/52/102/156/258);
  digit restores x0 in sects (Gnallia/meal restores live in rules
  helpers); meals x7 forced (4 GH-exempt hunted sects83/95/154/240
  + 3 no-exemption forced sects129/251/340); GC pays occ0 (ruling
  B: no shops) + chunk gains occ2 (sects101/330 +2GC loot).
- Danger {} / notice {} P4 locks unmoved (0 (Danger!) suffixes);
  gated116 cond dict exact (plain65/bow13/item10/newdisc8/
  duadon5/guardian4/asterisk2/outcome2/superior2/neither1/
  surgeorscreen1/defender1/sentinel1/sixth1, gold0), gated->
  terminal legs 0, fully-gated knots [51,153,237] exact (sect51
  surge/screen partition + sect153 asterisk partition + sect237
  win-rounds partition). Tunnel gates locked separately (loot
  sects101/109/330/333, hurl181 x17 (R2: generic tokens pruned to Torch), forfeit185/296 x16ea, jars
  sects79/130/163/234, decanters53/116, gnallia12, takes
  14/202/209/246). Rank/asterisk/duadon complements open (sect87
  ->29, sect223 ->25, sect304 ->258, sect20 ->111, sect238 ->334,
  sect91 ->173, sect139 ->213, duadon sects ->136 x5).
- Bow strict: gate legs x13 (12 fire + sect276 second shot,
  canonical 3-term cond), b25_use_arrow entry erases sects
  [17,98,99,161,198,207,248,268,272,277] x10, arrows>=2 absent (0).
- Loud census exact (Took43/16, Leave17/17, Fired10/10,
  Starved7/7, Ate7/7, Hunted4/4, Lost50/44, Recorded3/3,
  Used5/5, Placed1/1; Paid/Restored/Replenished 0 in B25).
- Rules (final audit, 5-path wizard): LIST order exact, disc
  quotas 5/6/7/8/9 + GWM quotas 1/2/3/4/5 + rank_level 5/6/7/8/9
  assignments, completions 0/1/2/3/4, CS RNT+25 / END RNT+30 x2ea
  + Gold RNT+20 x4, kit 5-of-10 in equipmnt order (new_character_new
  slice; Axe/Sword/Quiver/Flute/Dagger/Bow/2-Meals/Rope/Laumspur/
  Broadsword; Lute/Quarterstaff kit labels OUT), NO kit_picks/
  armoury_pick/kai_gen in the veteran slice, pack_cap=10 x2,
  arrows=6 x2, Kai Weapon +5 block + named-delta (asterisk-gated)/
  combat_cs_mod/Talisman blocks in b25_effective_cs, survived
  assignment x3 clones, Seota choice + Cowana choice (inert
  parity, 0 chunk setters), kai-ray guard x3 clones (unreachable:
  sun_prince >=15 vs quotas 5-9), imp_* flags-only x14 vars
  (sync assignments x3ea, 0 sect readers), VAR census 263/261/129
  (rules ^VAR declarations), full reset coverage
  (reset_gear+wiz_reset+sync_new_discs union incl. lloss_reduce/
  lloss_double_rounds), clear_combat_flags frags incl. P5
  additions, reader frags x3 clones (lloss_reduce subtract /
  lloss_double round<= / ignore_eloss round<= / survive round>= /
  eloss_half divide), Skarn_ska chunk+rules setters 0,
  Platinum_amulet setter sect1 only (LIVE in B25, cap-exempt),
  Sommerswerd setters 0 (prose mentions for Lone Wolf's blade are
  narrative only), gear_confiscated chunk setters 0, moonstone
  setters 0, GC cap50/floor0 helper frags x2, pool completeness
  (special/pack counted+settable always losable; Platinum
  deliberately excluded from special_count + lose pool, Gnallia
  excluded from pack pool as Meals-section).
- Media47: 47 IMAGE lines (ill1..ill20 x1 each + small1..12
  reuses x27) / 32 distinct / all PNGs present nonempty + cover
  480x800; all frontmatter PNGs UNPACKED (0 IMAGE warrant).
- Labels: every choice label <=85 chars, 0 digit-leak labels.
- P5 gate renames locked (enrich_p5 LEGS x3: cond exact +
  renamed labels present).
- qa_config FINAL locks (QA-GATE): expects 39/39/44 + lists,
  orphan_allow [38] (documented unreachable sect38), danger {}/
  notice {} unmoved, mech allows []/[], readability focus [282]
  locked, rnt skips []/[]/[] (loud-shape derivation: every RNT
  knot partitions clean under the bare-roll check, parity
  sects128/151 single-dest auto-pass, rank-mod sects47/318 bands
  partition bare rolls 0-9), directed_test "directed_b25"
  (directed_b25 in shared tools/qa/qa_fuzz.py), MC enabled with
  mc_expect exact (blocks39/knots39/evAllow7/temp0/all-else 0) +
  mc_allow_midlow FAILMID37 + timeouts True / all other check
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
BOOK25 = HERE.parent
FULL = BOOK25 / "build" / "full"
CHUNKS = book_paths(BOOK25).chunks
RULES = BOOK25 / "rules.ink"

MARKER = "// P6:"

PATCHES = {}

NOEDGE_TERMS = [61, 227, 249, 269, 297, 323, 336, 350]
PUZZLE_EXTRA = {(219, 12), (39, 20), (256, 20), (293, 20), (348, 20),
                (11, 105), (300, 105)}

# sid -> (name, ecs, eend, allow_evade, evade_rounds, immune_mb)
COMBAT_TUPLES = {
    2: ("Wolfhound Handler", 29, 32, 0, 0, 0),
    4: ("Hammerland Bandits (in psychic shock)", 28, 36, 0, 0, 0),
    17: ("Kraan (wounded)", 32, 38, 0, 0, 0),
    25: ("Hammerland Bandits", 29, 36, 0, 0, 0),
    31: ("Kraan (wounded)", 32, 38, 0, 0, 0),
    64: ("Helkona Kraan", 35, 40, 0, 0, 0),
    68: ("Helkona Direflies", 40, 35, 0, 0, 0),
    70: ("Xaol the Necromancer (with Serpent Rod)", 50, 40, 0, 0, 0),
    76: ("Wolfhound Handler", 29, 32, 0, 0, 0),
    78: ("Helkona Drakkarim", 30, 35, 0, 0, 0),
    84: ("Urgaroh", 42, 40, 1, 3, 1),
    90: ("Fydakzh", 52, 58, 0, 0, 0),
    94: ("Helkona Drakkarim", 30, 35, 0, 0, 0),
    97: ("Skryza", 48, 40, 1, 5, 0),
    119: ("Helkona Kraan", 35, 40, 0, 0, 0),
    127: ("Helkona Drakkarim", 30, 35, 0, 0, 0),
    140: ("Xaol Zombie (possessed by Zorkaan)", 55, 43, 0, 0, 1),
    172: ("Xaol Zombie (possessed by Zorkaan)", 55, 43, 0, 0, 1),
    180: ("Drakkarim Assault Squad", 45, 40, 0, 0, 0),
    183: ("Xaol’s Skeleton Guards", 45, 35, 0, 0, 1),
    184: ("Helkona Drakkarim", 32, 35, 0, 0, 0),
    187: ("Xaol Zombie (possessed by Zorkaan)", 52, 40, 0, 0, 1),
    190: ("Skryza (wounded)", 44, 40, 1, 4, 0),
    195: ("Helkona Drakkarim", 30, 35, 0, 0, 0),
    207: ("Skryza (wounded)", 46, 40, 1, 4, 0),
    213: ("Helkona Kraan", 38, 40, 0, 0, 0),
    216: ("Drakkarim Assault Squad", 45, 40, 0, 0, 0),
    221: ("Helkona Drakkarim", 30, 35, 0, 0, 0),
    222: ("Xaol Zombie (possessed by Zorkaan)", 55, 43, 0, 0, 1),
    237: ("Akataz", 25, 20, 0, 0, 0),
    250: ("Helkona Xaghash", 52, 58, 0, 0, 0),
    265: ("Skryza", 48, 40, 1, 6, 0),
    268: ("Helkona Drakkar", 25, 30, 0, 0, 0),
    277: ("Kraan (wounded)", 32, 38, 0, 0, 0),
    279: ("Skryza", 48, 40, 1, 5, 0),
    311: ("Kraan (with wounded jaw)", 32, 38, 0, 0, 0),
    312: ("Hammerland Bandits", 32, 36, 0, 0, 0),
    324: ("Skryza (wounded)", 45, 40, 1, 4, 0),
    343: ("Helkona Drakkarim", 30, 35, 0, 0, 0),
}
F1_IMMUNE = [84]
F3_IMMUNE = [140, 172, 183, 187, 222]
ZOMBIES = [140, 172, 187, 222]
EVADE_AFTER = {84: 3, 97: 5, 190: 4, 207: 4, 265: 6, 279: 5, 324: 4}
CS_MOD = {140: [-3], 172: [-3], 187: [-3], 222: [-3], 312: [-15]}
SURVIVE3 = ZOMBIES
LLOSS_REDUCE = {140: [5], 172: [5], 187: [5], 222: [5]}
IGNORE_ELOSS = {265: [1]}
LLOSS_DOUBLE = {265: [1]}
NAMED_DELTAS = {17: [1], 31: [1], 64: [1], 68: [1, 2], 70: [1, 3],
                84: [1, 3], 90: [3], 97: [2], 119: [1],
                140: [2, 3], 172: [2, 3], 183: [2], 187: [2, 3],
                190: [2], 207: [2], 213: [1], 222: [2, 3], 250: [1],
                265: [2], 277: [1], 279: [2], 311: [1], 324: [2]}
DELTAS = {"Raumas": (1, [17, 31, 64, 68, 119, 213, 277, 311]),
          "Kaistar": (2, [68, 97, 190, 207, 265, 279, 324]),
          "Spawnsmite": (1, [70, 84, 250]),
          "Alema": (2, [140, 172, 183, 187, 222]),
          "Valiance": (3, [70, 84, 140, 172, 187, 222]),
          "Firefall": (3, [90])}

RNT_ALL = [13, 16, 21, 32, 34, 47, 57, 73, 89, 92, 102, 108, 111, 117,
           118, 128, 134, 142, 144, 148, 151, 156, 158, 161, 173, 178,
           198, 208, 228, 235, 241, 258, 261, 264, 272, 273, 291, 303,
           308, 318, 320, 329, 334, 346]
_PARITY = [("==", "1"), ("==", "3"), ("==", "5"), ("==", "7"), ("==", "9")]
RNT_BANDS = {
    13: ([("<=", "4")], [171, 320]),
    16: ([("<=", "4")], [104, 231]),
    21: ([("<=", "5")], [151, 251]),
    32: ([("<=", "6")], [91, 256]),
    34: ([("<=", "5")], [346, 224]),
    47: ([("<=", "5")], [154, 283]),
    57: ([("<=", "4")], [322, 27]),
    73: ([("<=", "4"), ("<=", "8")], [24, 344, 227]),
    89: ([("<=", "3")], [288, 19]),
    92: ([("<=", "5"), ("<=", "8")], [175, 80, 182]),
    102: ([("<=", "4")], [86, 320]),
    108: ([("<=", "5")], [82, 8]),
    111: ([("<=", "5")], [211, 244]),
    117: ([("<=", "4")], [332, 63]),
    118: ([("<=", "6")], [91, 256]),
    128: (_PARITY, [84]),
    134: ([("<=", "5"), ("<=", "8")], [193, 26, 323]),
    142: ([("<=", "5")], [346, 224]),
    144: ([("<=", "5")], [249, 94]),
    148: ([("<=", "5"), ("<=", "8")], [175, 80, 182]),
    151: (_PARITY, [129]),
    156: ([("<=", "3"), ("<=", "6")], [289, 40, 212]),
    158: ([("<=", "4")], [3, 284]),
    161: ([("<=", "4"), ("<=", "7")], [276, 158, 317]),
    173: ([("<=", "4")], [237, 39]),
    178: ([("<=", "3"), ("<=", "6")], [204, 7, 238]),
    198: ([("<=", "4"), ("<=", "7")], [276, 158, 317]),
    208: ([("<=", "5"), ("<=", "8")], [175, 80, 182]),
    228: ([("<=", "5")], [155, 18]),
    235: ([("<=", "3"), ("<=", "7")], [336, 103, 194]),
    241: ([("<=", "3"), ("<=", "8")], [297, 316, 114]),
    258: ([("<=", "4")], [15, 159]),
    261: ([("<=", "6")], [91, 256]),
    264: ([("<=", "3"), ("<=", "6")], [128, 54, 36]),
    272: ([("<=", "5")], [92, 280]),
    273: ([("<=", "3"), ("<=", "8")], [297, 316, 114]),
    291: ([("<=", "4")], [201, 242]),
    303: ([("<=", "4")], [104, 231]),
    308: ([("<=", "4")], [91, 256]),
    318: ([("<=", "4"), ("<=", "7")], [141, 247, 152]),
    320: ([("<=", "3"), ("<=", "6")], [137, 254, 46]),
    329: ([("<=", "4")], [249, 94]),
    334: ([("<=", "4"), ("<=", "8")], [49, 294, 132]),
    346: ([("<=", "3"), ("<=", "6")], [61, 265, 97]),
}
# Roll-mod lines (roll<SID> = roll<SID> +/- n) fragment-locked per sect.
RNT_MODS = {
    21: ["+ 2", "+ 1"], 34: ["+ 4", "+ 2"], 57: ["+ 3", "+ 1"],
    89: ["+ 1", "- 1"], 92: ["+ 1"], 108: ["+ 3", "+ 1"],
    111: ["+ 1"], 118: ["+ 2"], 142: ["+ 2"], 144: ["+ 2", "+ 1"],
    148: ["+ 1"], 161: ["+ 5"], 173: ["+ 3"], 198: ["+ 5"],
    208: ["+ 2", "+ 1"], 228: ["+ 2", "+ 1"], 235: ["+ 1", "- 1"],
    241: ["+ 2", "- 2"], 261: ["+ 2"], 264: ["+ 1"], 272: ["+ 5"],
    273: ["+ 2", "- 2"], 320: ["+ 2", "+ 1", "- 2"], 329: ["+ 2", "+ 1"],
    334: ["+ 2", "+ 1"], 346: ["+ 3", "+ 1"],
}

END_LOSSES = {7: [2], 10: [2], 13: [3], 23: [5], 26: [2], 36: [1],
              37: [1], 38: [2], 40: [15], 52: [3], 54: [2], 80: [2],
              86: [2], 88: [5], 102: [1], 103: [1], 112: [1],
              128: [5, 3], 137: [2], 138: [2], 151: [3, 5], 155: [3],
              156: [1], 159: [1], 164: [1], 171: [1], 179: [2],
              191: [3], 194: [1], 204: [3], 212: [2], 251: [2],
              254: [1], 258: [2], 275: [5], 283: [1], 285: [2],
              288: [3], 289: [2], 294: [1], 296: [3], 301: [4],
              309: [3], 310: [2], 312: [3], 314: [4], 316: [2], 328: [2],
              344: [2], 349: [2]}
END_RESTORES = {}
MEAL_EXEMPT = [83, 95, 154, 240]
MEAL_FORCED = [129, 251, 340]
GOLD_PAY_AMOUNTS = {}
GOLD_GAIN_AMOUNTS = {101: ["2"], 330: ["2"]}
BOW_GATE = ("b25_bow_held() == 1 and b25_has_quiver == 1 and "
            "b25_arrows >= 1")

# Gated-leg cond dict exact (116 legs: plain65/bow13/item10/newdisc8/
# duadon5/guardian4/asterisk2/outcome2/superior2/neither1/
# surgeorscreen1/defender1/sentinel1/sixth1), re-censused from
# post-P5 chunks. Combat-outcome legs (sect237 win_rounds x2) are
# post-combat gates, category outcome. Tunnel-loop gates (loot/
# hurl/forfeit/jars/decanters/gnallia/takes) divert to loop knots,
# not sects, locked separately.
def _g(disc):
    return "b25_has_gm(%s) == 1" % disc


GATED_COND = {}
for _s, _t, _c in [
        (9, 246, "b25_has_bardsmanship == 1"),
        (18, 138, _g("Deliverance")),
        (20, 58, _g("Assimilance")),
        (20, 205, _g("KaiAlchemy")),
        (20, 326, "b25_has_elementalism == 1 and b25_is_defender() == 1"),
        (29, 133, "b25_has_rope == 1"),
        (29, 270, _g("KaiAlchemy")),
        (35, 107, _g("Telegnosis")),
        (37, 78, _g("KaiAlchemy")),
        (41, 107, _g("Telegnosis")),
        (44, 278, _g("KaiAlchemy")),
        (44, 301, _g("MagiMagic")),
        (45, 99, BOW_GATE),
        (45, 331, "b25_has_elementalism == 1"),
        (48, 217, _g("GrandNexus")),
        (49, 255, "b25_visited_duadon == 1"),
        (51, 197, _g("KaiSurge").replace("== 1", "== 0") + " and "
         + _g("KaiScreen").replace("== 1", "== 0")),
        (51, 226, _g("KaiSurge") + " or " + _g("KaiScreen")),
        (55, 176, "b25_has_copper_key == 1"),
        (55, 273, "b25_has_iron_key == 1"),
        (56, 185, _g("KaiScreen")),
        (60, 147, _g("GrandNexus")),
        (62, 72, _g("MagiMagic")),
        (62, 146, _g("KaiAlchemy")),
        (67, 255, "b25_visited_duadon == 1"),
        (71, 31, _g("KaiAlchemy")),
        (71, 277, BOW_GATE),
        (71, 311, _g("MagiMagic")),
        (74, 164, _g("KaiScreen")),
        (80, 298, _g("Telegnosis")),
        (81, 202, "b25_has_herbmastery == 1"),
        (87, 186, _g("GrandHuntmastery") + " and b25_is_guardian() == 1"),
        (91, 348, _g("AnimalMastery") + " and b25_is_superior() == 1"),
        (96, 312, "has_disc(SixthSense)"),
        (100, 298, _g("Telegnosis")),
        (103, 221, _g("KaiAlchemy")),
        (113, 107, _g("Telegnosis")),
        (115, 286, _g("GrandPathsmanship")),
        (125, 338, "b25_has_copper_key == 1"),
        (126, 13, _g("Deliverance")),
        (132, 255, "b25_visited_duadon == 1"),
        (135, 99, BOW_GATE),
        (135, 331, "b25_has_elementalism == 1"),
        (135, 349, _g("KaiAlchemy")),
        (136, 309, _g("KaiScreen")),
        (139, 259, "b25_has_bardsmanship == 1 and b25_is_superior() == 1"),
        (145, 185, _g("KaiScreen")),
        (150, 33, _g("KaiAlchemy")),
        (150, 121, _g("MagiMagic")),
        (150, 210, "b25_has_elementalism == 1"),
        (150, 274, BOW_GATE),
        (152, 107, _g("Telegnosis")),
        (153, 225, "b25_kai_weapon_asterisk == 0"),
        (153, 341, "b25_kai_weapon_asterisk == 1"),
        (159, 133, "b25_has_rope == 1"),
        (159, 270, _g("KaiAlchemy")),
        (162, 85, "b25_has_iron_key == 1"),
        (167, 69, _g("MagiMagic")),
        (167, 245, _g("KaiAlchemy")),
        (167, 272, BOW_GATE),
        (168, 17, BOW_GATE),
        (168, 31, _g("KaiAlchemy")),
        (168, 311, _g("MagiMagic")),
        (169, 122, _g("KaiAlchemy")),
        (177, 234, "b25_has_herbmastery == 1"),
        (182, 298, _g("Telegnosis")),
        (188, 47, "b25_has_elementalism == 1"),
        (188, 127, _g("KaiAlchemy")),
        (194, 221, _g("KaiAlchemy")),
        (199, 286, _g("GrandPathsmanship")),
        (200, 230, "b25_has_dargorse_buds == 1"),
        (201, 161, BOW_GATE),
        (211, 268, BOW_GATE),
        (220, 117, _g("MagiMagic")),
        (220, 198, BOW_GATE),
        (220, 291, _g("KaiAlchemy")),
        (223, 4, _g("KaiSurge") + " and b25_is_guardian() == 1"),
        (223, 149, _g("Assimilance") + " and b25_is_guardian() == 1"),
        (224, 190, _g("MagiMagic")),
        (224, 207, BOW_GATE),
        (224, 324, _g("KaiAlchemy")),
        (230, 318, _g("AnimalMastery")),
        (237, 184, "b25_win_rounds >= 4"),
        (237, 293, "b25_win_rounds <= 3"),
        (238, 229, _g("GrandWeaponmastery") + " and b25_is_sentinel() == 1"),
        (243, 156, "b25_has_black_amulet == 1"),
        (247, 113, _g("Assimilance")),
        (248, 65, _g("MagiMagic")),
        (248, 214, _g("KaiAlchemy")),
        (252, 107, _g("Telegnosis")),
        (255, 59, _g("KaiScreen")),
        (260, 44, _g("KaiAlchemy")),
        (260, 248, BOW_GATE),
        (260, 347, _g("MagiMagic")),
        (262, 163, "b25_has_herbmastery == 1"),
        (263, 345, _g("GrandPathsmanship")),
        (276, 98, BOW_GATE),
        (280, 298, _g("Telegnosis")),
        (281, 107, _g("Telegnosis")),
        (283, 221, _g("KaiAlchemy")),
        (286, 319, _g("KaiScreen")),
        (287, 185, _g("KaiScreen")),
        (294, 255, "b25_visited_duadon == 1"),
        (299, 72, _g("MagiMagic")),
        (299, 146, _g("KaiAlchemy")),
        (302, 169, _g("Telegnosis")),
        (304, 170, "b25_has_elementalism == 1 and b25_is_guardian() == 1"),
        (305, 93, "b25_has_iron_key == 1"),
        (307, 123, _g("Deliverance")),
        (319, 190, _g("MagiMagic")),
        (319, 207, BOW_GATE),
        (319, 324, _g("KaiAlchemy")),
        (321, 138, _g("Deliverance")),
        (325, 255, "b25_visited_duadon == 1"),
        (345, 139, "b25_has_kraan_pipe == 1"),
        (347, 185, _g("KaiScreen")),
]:
    GATED_COND[(_s, _t)] = _c
GUARDIAN_LEGS = [(87, 186), (223, 4), (223, 149), (304, 170)]
DEFENDER_LEGS = [(20, 326)]
SENTINEL_LEGS = [(238, 229)]
SUPERIOR_LEGS = [(91, 348), (139, 259)]
NEITHER_LEGS = [(51, 197)]
SURGEORSCREEN_LEGS = [(51, 226)]
ASTERISK_LEGS = [(153, 225), (153, 341)]
DUADON_LEGS = [(49, 255), (67, 255), (132, 255), (294, 255), (325, 255)]
SIXTH_LEGS = [(96, 312)]
BOW_LEGS = [(45, 99), (71, 277), (135, 99), (150, 274), (167, 272),
            (168, 17), (201, 161), (211, 268), (220, 198), (224, 207),
            (260, 248), (276, 98), (319, 207)]
OUTCOME_LEGS = [(237, 184), (237, 293)]
NEWDISC_LEGS = [(9, 246), (45, 331), (81, 202), (135, 331), (150, 210),
                (177, 234), (188, 47), (262, 163)]
ITEM_LEGS = [(29, 133), (55, 176), (55, 273), (125, 338), (159, 133),
             (162, 85), (200, 230), (243, 156), (305, 93), (345, 139)]
GM16 = ["GrandWeaponmastery", "AnimalMastery", "Deliverance",
        "Assimilance", "GrandHuntmastery", "GrandPathsmanship",
        "KaiSurge", "KaiScreen", "GrandNexus", "Telegnosis",
        "MagiMagic", "KaiAlchemy", "Astrology", "Herbmastery",
        "Elementalism", "Bardsmanship"]
TUNNEL_CONDS = {
    101: ['has_backpack == 1 and pack_used() < pack_cap and b25_has_iron_key == 0',
          'weapons ? Sword == 0 and b25_weapons_total() < 2',
          'weapons ? Spear == 0 and b25_weapons_total() < 2',
          'b25_took101_arrows == 0',
          'b25_took101_meals == 0 and pack_used() < pack_cap',
          'b25_took101_gc == 0 and gold < 50'],
    330: ['has_backpack == 1 and pack_used() < pack_cap and b25_has_iron_key == 0',
          'weapons ? Sword == 0 and b25_weapons_total() < 2',
          'weapons ? Spear == 0 and b25_weapons_total() < 2',
          'b25_took330_arrows == 0',
          'b25_took330_meals == 0 and pack_used() < pack_cap',
          'b25_took330_gc == 0 and gold < 50'],
    109: ['has_backpack == 1 and pack_used() < pack_cap and b25_has_copper_key == 0',
          'has_backpack == 1 and pack_used() < pack_cap and b25_has_rope == 0',
          'has_backpack == 1 and pack_used() < pack_cap and b25_has_tinderbox == 0',
          'b25_has_black_amulet == 0',
          'has_backpack == 1 and pack_used() < pack_cap and pack ? Torch == 0',
          'weapons ? Sword == 0 and b25_weapons_total() < 2',
          'weapons ? Axe == 0 and b25_weapons_total() < 2',
          'weapons ? Dagger == 0 and b25_weapons_total() < 2',
          'b25_took109_arrows == 0'],
    333: ['has_backpack == 1 and pack_used() < pack_cap and b25_has_pewter_goblet == 0',
          'has_backpack == 1 and pack_used() < pack_cap and pack ? Torch == 0',
          'weapons ? Sword == 0 and b25_weapons_total() < 2',
          'weapons ? Axe == 0 and b25_weapons_total() < 2',
          'weapons ? Dagger == 0 and b25_weapons_total() < 2',
          'b25_took333_arrows == 0',
          'b25_took333_meals == 0 and pack_used() < pack_cap'],
    181: ['b25_has_iron_key == 1', 'b25_has_copper_key == 1',
          'b25_has_kraan_pipe == 1', 'b25_has_dargorse_buds == 1',
          'b25_has_finglas_potion == 1', 'b25_has_rope == 1', 'b25_has_flute == 1',
          'b25_has_tinderbox == 1', 'b25_has_pewter_goblet == 1',
          'b25_has_spike == 1', 'b25_obhanthor_doses > 0',
          'b25_venell_doses > 0', 'b25_satchwort_doses > 0',
          'b25_tortwich_doses > 0', 'pack ? Torch',
          'laumspur > 0', 'meals > 0'],
    185: ['grand_master ? %s' % _d for _d in GM16],
    296: ['grand_master ? %s' % _d for _d in GM16],
    12: ['b25_gnallia_meals == 0 and pack_used() < pack_cap'],
    53: ['b25_took53_decanter == 0 and (laumspur > 0 or pack_used() < pack_cap)'],
    116: ['b25_took116_decanter == 0 and (laumspur > 0 or pack_used() < pack_cap)'],
    79: ['pack_used() < pack_cap and b25_obhanthor_doses == 0'],
    130: ['pack_used() < pack_cap and b25_tortwich_doses == 0'],
    163: ['pack_used() < pack_cap and b25_obhanthor_doses == 0',
          'pack_used() < pack_cap and b25_satchwort_doses == 0'],
    234: ['pack_used() < pack_cap and b25_venell_doses == 0',
          'pack_used() < pack_cap and b25_tortwich_doses == 0'],
    14: ['has_backpack == 1 and pack_used() < pack_cap and b25_has_iron_key == 0'],
    202: ['has_backpack == 1 and pack_used() < pack_cap and b25_has_dargorse_buds == 0'],
    209: ['has_backpack == 1 and pack_used() < pack_cap and b25_has_finglas_potion == 0'],
    246: ['has_backpack == 1 and pack_used() < pack_cap and b25_has_kraan_pipe == 0'],
}

LOUD_EXPECT = {r"\*\*Took": (43, 16), r"\*\*Leave": (17, 17),
               r"\*\*Fired": (10, 10),
               r"\*\*Starved": (7, 7), r"\*\*Ate": (7, 7),
               r"\*\*Hunted": (4, 4),
               r"\*\*Lost": (50, 44), r"\*\*Paid": (0, 0),
               r"\*\*Recorded": (3, 3), r"\*\*Used": (5, 5),
               r"\*\*Placed": (1, 1)}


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
                              draft_hint="run draft.py --book 25 first (then enrich_p1..p5)")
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
    # R3: frag/pool locks run on comment-stripped rules (a commented-out
    # fragment must fail, R2 pack_used class); raw rules kept for TODO lock.
    rules_clean = "\n".join(strip_ink_comment(ln) for ln in rules.splitlines())
    blob = "\n".join(sblob.values())
    raw_blob = "\n".join(tables.values())
    qa = _load_mod("b25_qa_config", BOOK25 / "qa_config.py")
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
    chk(len(pairs) == 566 and len(set(pairs)) == 566,
        f"diverts occ/distinct {len(pairs)}/{len(set(pairs))} (want 566/566)")
    inbound = {t for _s, t in pairs}
    chk(sorted(set(tables) - inbound) == [1, 38],
        "orphans raw != [1, 38] (sect38 documented unreachable, fn7)")
    chk(38 not in inbound and divs_of(38) == [287] and divs_of(301) == [287],
        "sect38 orphan/equivalence drift (want no inbound, ->287 like sect301)")
    noedge = sorted(s for s in tables if not divs_of(s))
    chk(noedge == NOEDGE_TERMS, f"no-edge terminals {noedge} (want {NOEDGE_TERMS})")
    for s, t in sorted(PUZZLE_EXTRA):
        chk(t in divs_of(s), f"puzzle edge {s}->{t} missing")
    chk(divs_of(219) == [12, 261]
        and all(divs_of(s) == [20, 195] for s in (39, 256, 293, 348))
        and all(divs_of(s) == [105, 183] for s in (11, 300)),
        "puzzle routing divs drift (219->[12,261], 39/256/293/348->[20,195], 11/300->[105,183])")
    for sid in qacfg["readability_focus"]:
        chk(tables[sid].count("// P2: split long") >= 1,
            f"sect{sid} P2 split marker missing")
    chk(sum(counts.values()) == 0, f"TODO total {dict(counts)} (want 0)")
    chk("TODO" not in raw_blob, "raw chunk text contains TODO marker (want 0)")
    chk("TODO" not in rules, "rules.ink contains TODO marker (want 0)")

    # --- Combat39 + setters ------------------------------------------------
    chk(sorted(COMBAT_TUPLES) == qacfg["expected_combat_list"], "combat tuple census drift vs qa_config")
    for sid, (name, cs, en, allow, evr, immune) in sorted(COMBAT_TUPLES.items()):
        chk(f'-> combat("{name}", {cs}, {en}, {allow}, {evr}, {immune})' in sblob[sid],
            f"sect{sid} combat tuple drift ({name} {cs}/{en} allow={allow} ev={evr} immune={immune})")
    chk("combat_temp(" not in blob, "combat_temp caller present (want 0 in B25)")
    for sid, (_n, _cs, _en, allow, evr, _im) in sorted(COMBAT_TUPLES.items()):
        want = (1, EVADE_AFTER[sid]) if sid in EVADE_AFTER else (0, 0)
        chk((allow, evr) == want, f"sect{sid} evade tuple drift (want {want})")
    for sid, after in sorted(EVADE_AFTER.items()):
        chk(sblob[sid].count("combat_result == \"evaded\"") == 1,
            f"sect{sid} evaded-exit branch drift (evade after {after})")
    immune_sids = sorted(s for s in COMBAT_TUPLES
                         if re.search(r'->\s*combat\w*\("[^"]*",\s*\d+,\s*\d+,\s*\d+,\s*\d+,\s*1[,\ )]', sblob[s]))
    chk(immune_sids == sorted(F1_IMMUNE + F3_IMMUNE),
        f"immune_mb=1 call census drift {immune_sids} (want F1 x1 [84] + F3 x5 = 6)")
    chk(setter_census("~ b25_psychic_double = 1") == [], "psychic_double setter present (want 0)")
    chk(setter_census("b25_cs_mod_value") == [], "timed cs_mod_value setter present (want 0 in B25)")
    chk(setter_census("~ b25_unarmed_rounds") == [], "unarmed_rounds setter present (want 0)")
    chk(setter_census("~ b25_eloss_half = 1") == [], "eloss_half setter present (want 0 in B25)")
    chk(setter_census("~ b25_force_unarmed = 1") == [], "force_unarmed setter present (want 0 in B25)")
    chk(setter_census("~ b25_ignore_rounds =") == [], "ignore_rounds setter present (want 0 in B25)")
    chk(setter_census("~ b25_allbutkai_immune = 1") == [], "allbutkai setter present (want 0: no F2 sect in B25)")
    for sid in F3_IMMUNE:
        chk(sblob[sid].count("~ b25_kai_immune = 1") == 1 and setter_ok(sid, "~ b25_kai_immune = 1"),
            f"sect{sid} kai_immune setter drift (F3)")
    chk(setter_census("~ b25_kai_immune = 1") == F3_IMMUNE, "kai_immune census drift (want F3 x5)")
    chk(sblob[84].count("~ b25_kai_immune = 1") == 0,
        "sect84 kai_immune setter present (want 0: F1 Mindblast-only via immune_mb arg)")
    got_csmod = {}
    for sid in tables:
        vs = [int(x) for x in re.findall(r"b25_combat_cs_mod\s*=\s*(-?\d+)", sblob[sid])]
        if vs:
            got_csmod[sid] = vs
    chk(got_csmod == CS_MOD, f"combat_cs_mod census drift {got_csmod}")
    for sid, vals in sorted(CS_MOD.items()):
        for v in vals:
            chk(setter_ok(sid, "~ b25_combat_cs_mod = %d" % v),
                f"sect{sid} cs_mod={v} setter not before call")
    for sid in ZOMBIES:
        chk("{ b25_has_gm(KaiScreen) == 0:" in sblob[sid],
            f"sect{sid} KaiScreen-absent -3 guard drift (zombie)")
        chk("{ b25_has_platinum_amulet == 1:" in sblob[sid],
            f"sect{sid} Platinum lloss_reduce guard drift (zombie)")
    got_reduce = {}
    for sid in tables:
        vs = [int(x) for x in re.findall(r"b25_lloss_reduce\s*=\s*(-?\d+)", sblob[sid])]
        if vs:
            got_reduce[sid] = vs
    chk(got_reduce == LLOSS_REDUCE, f"lloss_reduce census drift {got_reduce} (want zombies x5)")
    for sid in SURVIVE3:
        chk(sblob[sid].count("~ b25_survive_rounds = 3") == 1 and setter_ok(sid, "~ b25_survive_rounds = 3"),
            f"sect{sid} survive_rounds=3 setter drift (zombie)")
    chk(setter_census("~ b25_survive_rounds") == SURVIVE3,
        "survive_rounds census drift (want zombie survive-3 x4 only)")
    chk(all(divs_of(s) == [260] for s in (140, 172, 187, 222)) and divs_of(183) == [266],
        "zombie routing divs drift (survive-3 ->260; sect183 F3 ->266)")
    got_ign_e = {}
    for sid in tables:
        vs = re.findall(r"b25_ignore_eloss_rounds\s*=\s*(\d+)", sblob[sid])
        if vs:
            got_ign_e[sid] = [int(x) for x in vs]
    chk(got_ign_e == IGNORE_ELOSS, f"ignore_eloss_rounds census drift {got_ign_e} (want sect265 =1)")
    got_dbl = {}
    for sid in tables:
        vs = re.findall(r"b25_lloss_double_rounds\s*=\s*(\d+)", sblob[sid])
        if vs:
            got_dbl[sid] = [int(x) for x in vs]
    chk(got_dbl == LLOSS_DOUBLE, f"lloss_double_rounds census drift {got_dbl} (want sect265 =1)")
    chk(setter_ok(265, "~ b25_ignore_eloss_rounds = 1") and setter_ok(265, "~ b25_lloss_double_rounds = 1"),
        "sect265 double-bind setters not before call")
    chk(divs_of(237) == [293, 184]
        and "b25_win_rounds <= 3" in sblob[237] and "b25_win_rounds >= 4" in sblob[237],
        "sect237 win-rounds partition drift (want <=3->293 / >=4->184)")
    got_deltas = {}
    for sid in tables:
        vs = re.findall(r"b25_kai_named_delta\s*=\s*(-?\d+)", sblob[sid])
        if vs:
            got_deltas[sid] = [int(x) for x in vs]
    chk(got_deltas == NAMED_DELTAS, f"kai_named_delta census drift {got_deltas}")
    for wname, (_delta, _sids) in sorted(DELTAS.items()):
        chk(setter_census('{ b25_kai_weapon == "%s" and b25_kai_weapon_asterisk == 0:' % wname) == _sids,
            f"{wname} named-block sect census drift (want x{len(_sids)}, asterisk-gated)")
        for _sid in _sids:
            chk(setter_ok(_sid, '~ b25_kai_named_delta = %d' % _delta),
                f"sect{_sid} {wname} delta setter not before call")
    for wname in ("Magnara", "Sunstrike", "Ulnarias", "Illuminatus"):
        chk(blob.count('b25_kai_weapon == "%s"' % wname) == 0,
            f"{wname} combat trigger present (want 0: named-triggers-only ruling C)")
    chk(setter_census("-> b25_offer_alether ->") == [],
        "Alether offer present (want 0 in B25: inert parity)")

    # --- Asterisk lifecycle + Duadon gates ---------------------------------
    chk(setter_census("~ b25_kai_weapon_asterisk = 1") == [49],
        "asterisk set census drift (want sect49 only)")
    chk(setter_census("~ b25_kai_weapon_asterisk = 0") == [132, 229, 294, 341],
        "asterisk clear census drift (want sects132/229/294/341 clear-if-set)")
    chk("~ b25_visited_duadon =" not in blob,
        "visited_duadon chunk setter present (want 0: rules wizard owns it)")

    # --- RNT44 ---------------------------------------------------------------
    roll_sects = sorted(s for s in tables if "roll_rnt()" in sblob[s])
    chk(roll_sects == RNT_ALL and roll_sects == qacfg["expected_rnt_list"],
        "roll_rnt census drift (want RNT44 == expected_rnt_list)")
    for sid, (conds, divs) in sorted(RNT_BANDS.items()):
        got_conds = re.findall(r"(?:roll|pick|tot)\d*\s*(<=|>=|>|<|==)\s*(\d+)", sblob[sid])
        chk(got_conds == conds and divs_of(sid) == divs,
            f"sect{sid} RNT band drift conds={got_conds} divs={divs_of(sid)} (want {conds} {divs})")
    for sid, mods in sorted(RNT_MODS.items()):
        for mfrag in mods:
            chk(f"~ roll{sid} = roll{sid} {mfrag}" in sblob[sid],
                f"sect{sid} RNT roll-mod {mfrag} drift")
    chk("~ roll47 = roll47 + (b25_rank_level - 6)" in sblob[47]
        and "{ b25_rank_level > 6:" in sblob[47],
        "sect47 rank mod drift (roll + (rank_level - 6) above Superior)")
    chk("~ roll318 = roll318 + (b25_rank_level - 7)" in sblob[318]
        and "{ b25_rank_level > 7:" in sblob[318],
        "sect318 rank mod drift (roll + (rank_level - 7) above Sentinel)")
    for sid in (128, 151):
        chk("(roll == 1 or roll == 3 or roll == 5 or roll == 7 or roll == 9)" in sblob[sid],
            f"sect{sid} parity band drift (single continuation)")

    # --- END losses / restores / meals / Gold -----------------------------------
    got_losses = {}
    for sid in tables:
        ll = [int(x) for x in re.findall(r"lw_end\s*=\s*lw_end\s*-\s*(\d+)", sblob[sid])]
        if ll:
            got_losses[sid] = ll
    chk(got_losses == END_LOSSES,
        f"digit END-loss dict drift (got {len(got_losses)} sids, want 50 sects/52 occ)")
    got_restores = {}
    for sid in tables:
        ll = [int(x) for x in re.findall(r"lw_end\s*=\s*lw_end\s*\+\s*(\d+)", sblob[sid])]
        if ll:
            got_restores[sid] = ll
    chk(got_restores == END_RESTORES,
        f"digit END-restore dict drift (got {got_restores}, want {{}}: no sect digit restore in B25)")
    chk(setter_census("~ lw_end = lw_end_max") == [],
        "restore-to-original sect census drift (want [] in B25)")
    for sid in MEAL_EXEMPT:
        chk(sblob[sid].count("= b25_require_meal()") == 1, f"sect{sid} forced-meal call != 1x")
        chk("**Hunted a meal (Grand Huntmastery). (END: {lw_end})**" in sblob[sid],
            f"sect{sid} hunted loud print drift")
        chk("**Ate 1 Meal." in sblob[sid], f"sect{sid} ate loud print drift")
        chk("**Starved" in sblob[sid], f"sect{sid} starved loud print drift")
    for sid in MEAL_FORCED:
        chk(sblob[sid].count("= b25_require_meal_forced()") == 1
            and "**Ate 1 Meal." in sblob[sid] and "**Hunted" not in sblob[sid],
            f"sect{sid} forced-meal (no GH exemption) drift")
    got_pay = {}
    for sid in tables:
        aa = re.findall(r"b25_pay_gold\(([^)]*)\)", sblob[sid])
        if aa:
            got_pay[sid] = aa
    chk(got_pay == GOLD_PAY_AMOUNTS, f"GC pay census drift {got_pay} (want occ0: ruling B no shops)")
    got_gain = {}
    for sid in tables:
        aa = re.findall(r"b25_gain_gold\(([^)]*)\)", sblob[sid])
        if aa:
            got_gain[sid] = aa
    chk(got_gain == GOLD_GAIN_AMOUNTS, f"GC gain census drift {got_gain} (want sects101/330 +2 loot)")

    # --- Danger / notice / gated116 ---------------------------------------------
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
    chk(len(GATED_COND) == 116, "GATED_COND table != 116 (internal census bug)")
    chk(got_cond == GATED_COND, "generated gated116 cond dict drift vs GATED_COND")

    def classify(cond):
        if "b25_bow_held()" in cond:
            return "bow"
        if "b25_win_rounds" in cond or "b25_last_" in cond:
            return "outcome"
        if "b25_is_guardian()" in cond:
            return "guardian"
        if "b25_is_defender()" in cond:
            return "defender"
        if "b25_is_sentinel()" in cond:
            return "sentinel"
        if "b25_is_superior()" in cond:
            return "superior"
        if "b25_has_gm(KaiSurge) == 0" in cond and "b25_has_gm(KaiScreen) == 0" in cond:
            return "neither"
        if "b25_kai_weapon_asterisk" in cond:
            return "asterisk"
        if "b25_visited_duadon" in cond:
            return "duadon"
        if "has_disc(SixthSense)" in cond:
            return "sixth"
        if "KaiSurge) == 1 or" in cond:
            return "surgeorscreen"
        if re.search(r"\bgold\b", cond):
            return "gold"
        if "b25_has_gm" in cond:
            return "plain"
        if any(("b25_has_" + low) in cond
               for low in ("elementalism", "astrology", "herbmastery", "bardsmanship")):
            return "newdisc"
        return "item"

    cls = {}
    for leg, cond in got_cond.items():
        cls.setdefault(classify(cond), []).append(leg)
    chk({k: len(v) for k, v in cls.items()} == {"plain": 65, "bow": 13,
                                                "item": 10, "newdisc": 8,
                                                "duadon": 5, "guardian": 4,
                                                "asterisk": 2, "outcome": 2,
                                                "superior": 2, "neither": 1,
                                                "surgeorscreen": 1,
                                                "defender": 1, "sentinel": 1,
                                                "sixth": 1},
        f"gated category census drift {{k: len(v) for k, v in cls.items()}}")
    chk(sorted(cls["plain"]) == sorted(set(GATED_COND) - set(GUARDIAN_LEGS)
        - set(DEFENDER_LEGS) - set(SENTINEL_LEGS) - set(SUPERIOR_LEGS)
        - set(NEITHER_LEGS) - set(SURGEORSCREEN_LEGS) - set(ASTERISK_LEGS)
        - set(DUADON_LEGS) - set(SIXTH_LEGS) - set(BOW_LEGS)
        - set(OUTCOME_LEGS) - set(NEWDISC_LEGS) - set(ITEM_LEGS)),
        "plain leg census drift (want x65 residual)")
    chk(sorted(cls["guardian"]) == sorted(GUARDIAN_LEGS), "guardian leg census drift (want x4: 87/223x2/304)")
    chk(sorted(cls["defender"]) == sorted(DEFENDER_LEGS), "defender leg census drift (want sect20)")
    chk(sorted(cls["sentinel"]) == sorted(SENTINEL_LEGS), "sentinel leg census drift (want sect238)")
    chk(sorted(cls["superior"]) == sorted(SUPERIOR_LEGS), "superior leg census drift (want x2 sects91/139)")
    chk(sorted(cls["neither"]) == sorted(NEITHER_LEGS), "neither leg census drift (want sect51->197)")
    chk(sorted(cls["surgeorscreen"]) == sorted(SURGEORSCREEN_LEGS), "surgeorscreen leg census drift (want sect51->226)")
    chk(sorted(cls["asterisk"]) == sorted(ASTERISK_LEGS), "asterisk leg census drift (want sect153 x2)")
    chk(sorted(cls["duadon"]) == sorted(DUADON_LEGS), "duadon leg census drift (want x5 ->255)")
    chk(sorted(cls["sixth"]) == sorted(SIXTH_LEGS), "sixth leg census drift (want sect96->312)")
    chk(sorted(cls["bow"]) == sorted(BOW_LEGS), "bow leg census drift (want x13: 12 fire + 276 second shot)")
    chk(sorted(cls["outcome"]) == sorted(OUTCOME_LEGS), "outcome leg census drift (want sect237 x2)")
    chk(sorted(cls["newdisc"]) == sorted(NEWDISC_LEGS), "newdisc leg census drift (want x8 pure toggles)")
    chk(sorted(cls["item"]) == sorted(ITEM_LEGS), "item leg census drift (want x10)")
    gated_terms = sorted(leg for leg in got_cond if leg[1] in NOEDGE_TERMS)
    chk(gated_terms == [],
        f"gated legs into no-edge terminals {gated_terms} (want []: B25 has no gated death/victory leg)")
    fully_gated = sorted(s for s, ch in all_choices.items()
                         if ch and all(c is not None for c, _t in ch))
    chk(fully_gated == [51, 153, 237],
        f"fully-gated knots {fully_gated} (want [51,153,237]: surge/screen + asterisk + win-rounds partitions)")
    chk(blob.count("(Danger!)") == 0, "danger suffix census drift (want 0 mentions in B25)")
    # Tunnel-loop gates (divert to loop knots, not sects): exact conds.
    for sid, want in sorted(TUNNEL_CONDS.items()):
        got_t = []
        for ln in sblob[sid].splitlines():
            mm = CC.search(ln)
            if mm:
                got_t.append(mm.group(1).strip())
        chk(got_t == want, f"sect{sid} tunnel conds drift {got_t} (want {want})")
    # Audit-only discharge: rank/asterisk/duadon complements stay open.
    for _s, _t in ((87, 29), (223, 25), (304, 258), (20, 111), (238, 334), (91, 173), (139, 213)):
        chk(any(c is None and t == _t for c, t in all_choices[_s]),
            f"sect{_s} complement leg gated (want open ->{_t})")
    chk(all(any(c is None and t == 136 for c, t in all_choices[s])
            for s in (49, 67, 132, 294, 325)),
        "Duadon complement legs gated (want open ->136 at all 5 sects)")
    chk(divs_of(51) == [226, 197] and divs_of(153) == [225, 341],
        "partitions sect51/153 routing divs drift")

    # --- P5 gate locks (enrich_p5 LEGS x3) -------------------------------------
    _p5mod = _load_mod("b25_enrich_p5", HERE / "enrich_p5.py")
    chk(len(_p5mod.LEGS) == 3, "enrich_p5 LEGS != 3 (internal census bug)")
    for _sid, _old, _gate, _newlabel in _p5mod.LEGS:
        _dest = int(re.search(r"-> sect(\d+)", _old).group(1))
        chk(got_cond.get((_sid, _dest)) == _gate,
            f"sect{_sid} P5 gate cond drift for ->{_dest} (want {_gate!r})")
        if _newlabel is not None:
            chk(f"[{_newlabel}] **{_newlabel}**" in sblob.get(_sid, ""),
                f"sect{_sid} P5 renamed label missing {_newlabel!r}")

    # --- Bow + inert families + rank ----------------------------------------------
    chk(setter_census("b25_use_arrow()") == [17, 98, 99, 161, 198, 207, 248, 268, 272, 277],
        "b25_use_arrow caller census drift (want x10 entry erases)")
    chk(all(sblob[s].count("b25_use_arrow()") == 1
            for s in (17, 98, 99, 161, 198, 207, 248, 268, 272, 277)),
        "b25_use_arrow per-sect count drift (want x1ea)")
    chk(setter_census("b25_bow_held()") == [45, 71, 135, 150, 167, 168, 201, 211, 220, 224, 260, 276, 319],
        "bow-gate sect census drift (want 13 legs: 12 fire + 276 second shot)")
    chk("b25_arrows >= 2" not in blob and "b25_arrows >= 3" not in blob,
        "multi-arrow gate present (want 0: no simultaneous two-arrow sentence in B25)")
    chk(setter_census("~ b25_gear_confiscated = 1") == []
        and setter_census("~ b25_gear_confiscated = 0") == [],
        "gear-confiscated chunk setter present (want 0: no confiscation asterisk in B25)")
    chk("~ b25_rank_level" not in blob,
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
        ("~ b25_disc_quota = 5", 1),
        ("~ b25_disc_quota = 6", 1),
        ("~ b25_disc_quota = 7", 1),
        ("~ b25_disc_quota = 8", 1),
        ("~ b25_disc_quota = 9", 1),
        ("~ b25_gwm_quota = 1", 1),
        ("~ b25_gwm_quota = 2", 1),
        ("~ b25_gwm_quota = 3", 1),
        ("~ b25_gwm_quota = 4", 1),
        ("~ b25_gwm_quota = 5", 1),
        ("~ b25_rank_level = 5", 1),
        ("~ b25_rank_level = 6", 1),
        ("~ b25_rank_level = 7", 1),
        ("~ b25_rank_level = 8", 1),
        ("~ b25_rank_level = 9", 1),
        ("~ b25_wiz_completions = 0", 1),
        ("~ b25_wiz_completions = 1", 1),
        ("~ b25_wiz_completions = 2", 1),
        ("~ b25_wiz_completions = 3", 1),
        ("~ b25_wiz_completions = 4", 1),
        ("Grand Weaponmastery: choose 1 weapon (Senior mastery)", 1),
        ("{1 - LIST_COUNT(b25_gwm)}", 1),
        ("LIST_COUNT(b25_gwm) >= b25_gwm_quota", 1),
        ("kit_picks >= 5", 1),
        ("choose 5 items, only two of which may be Weapons", 1),
        ("~ pack_cap = 10", 2),
        ("~ b25_arrows = 6", 2),
        ("roll_rnt() + 25", 2), ("roll_rnt() + 30", 2), ("roll_rnt() + 20", 3),
        ("function b25_curing_tick", 1),
        ("b25_curing_used >= 10", 1),
        ("-> b25_offer_laumspur ->", 2),
        ("[Use Kai-ray.]", 3),
        ("foe_end = foe_end - 15", 3),
        ("[Swallow Cowana dose.]", 1),
        ("[Use Pouch of Seota Dust.]", 1),
        ('~ combat_result = "survived"', 3),
        ('{ b25_kai_weapon != "" and b25_force_unarmed == 0 and b25_gear_confiscated == 0 and b25_kai_weapon_asterisk == 0:', 1),
        ("{ b25_kai_named_delta != 0 and b25_force_unarmed == 0 and b25_gear_confiscated == 0 and b25_kai_weapon_asterisk == 0:", 1),
        ("{ b25_combat_cs_mod != 0:", 1),
        ("{ b25_has_talisman_defiance == 1:", 3),
        ("[Broadsword (Weapons)]", 1),
        ("[Quarterstaff (Weapons)]", 0),
        ("[Lute (Backpack)]", 0),
        ("~ b25_has_lute = 1", 0),
        ("~ b25_has_flute = 1", 2),
    ]:
        chk(rules_clean.count(frag) == want, f"rules fragment {frag!r} count {rules_clean.count(frag)} (want {want})")
    ray_guard = ("+ { b25_is_sun_prince() == 1 and b25_has_gm(KaiSurge) == 1 and "
                 "b25_kai_ray_used == 0 and lw_end > 10 and b25_kai_immune == 0 }")
    chk(rules_clean.count(ray_guard) == 3, "kai-ray guard fragment != 3 clones (unreachable at quotas 5-9)")
    chk("~ b25_has_sommerswerd = 1" not in blob and "~ b25_has_sommerswerd = 1" not in rules_clean,
        "Sommerswerd setter present (want 0: narrative prose mentions Lone Wolf's blade only)")
    chk("~ b25_has_skarn_ska = 1" not in blob and "~ b25_has_skarn_ska = 1" not in rules_clean,
        "Skarn chunk/rules setter present (want 0: inert parity)")
    chk(setter_census("~ b25_has_platinum_amulet = 1") == [1],
        "Platinum setter census drift (want sect1 only: LIVE in B25)")
    chk("~ b25_has_moonstone = 1" not in blob and "~ b25_has_moonstone = 1" not in rules_clean,
        "moonstone setter present (want 0: excluded from B25 carry, 0 sects)")
    chk("b25_has_cowana" not in blob, "chunk Cowana toggle present (want 0 in B25)")
    _vet = rules_clean[rules_clean.find("=== veteran_character ==="):rules_clean.find("=== new_character_new ===")]
    chk("kit_picks" not in _vet and "armoury_pick" not in _vet and "kai_gen" not in _vet,
        "veteran slice contains kit repick/generate (want none: NO new kit selection)")
    chk("~ veteran_mode = 1" in _vet
        and all(_vet.count("~ b25_rank_level = %d" % n) == 1 for n in (6, 7, 8, 9)),
        "veteran entry setters drift (mode/rank6/7/8/9 x1ea)")
    chk(all(_vet.count("~ b25_disc_quota = %d" % n) == 1 for n in (6, 7, 8, 9))
        and all(_vet.count("~ b25_gwm_quota = %d" % n) == 1 for n in (2, 3, 4, 5))
        and all(_vet.count("~ b25_wiz_completions = %d" % n) == 1 for n in (1, 2, 3, 4)),
        "veteran quota/completion setters drift (disc6-9/gwm2-5/completions1-4 x1ea)")
    _new_slice = rules_clean[rules_clean.find("=== new_character_new ==="):]
    kit_labels = ["[Axe (Weapons)]", "[Sword (Weapons)]",
                  "[Quiver (6 Arrows, Special)]", "[Flute (Backpack)]",
                  "[Dagger (Weapons)]", "[Bow (Weapons)]", "[2 Meals]",
                  "[Rope (Backpack)]", "[Laumspur Potion (1 dose)]",
                  "[Broadsword (Weapons)]"]
    kit_pos = [_new_slice.find(x) for x in kit_labels]
    chk(all(p >= 0 for p in kit_pos) and kit_pos == sorted(kit_pos),
        f"kit 5-of-10 equipmnt order drift {kit_pos}")
    _p3mod = _load_mod("b25_enrich_p3", HERE / "enrich_p3.py")
    chk(len(_p3mod.IMP_VARS) == 14
        and all(rules_clean.count("~ %s =" % _v) == 3 for _v in _p3mod.IMP_VARS),
        "imp_* flags-only sync census drift (want x14 vars, assignments x3ea incl reset)")
    nvar = len(re.findall(r"^VAR ", rules, re.M))
    nb25 = len(re.findall(r"^VAR b25_", rules, re.M))
    nb25has = len(re.findall(r"^VAR b25_has_", rules, re.M))
    chk((nvar, nb25, nb25has) == (263, 261, 129), f"VAR census {nvar}/{nb25}/{nb25has} (want 263/261/129)")
    _rg = rules[rules.find("=== function b25_reset_gear() ==="):rules.find("=== function b25_wiz_weapons_total() ===")]
    for v in sorted(set(re.findall(r"VAR (\w+)", rules))):
        if v.startswith("b25_") or v in ("grand_master", "retained"):
            chk((("~ %s =" % v) in _rg), f"VAR {v} not reset in reset_gear+wiz_reset+sync union")
    _clr_start = rules.find("=== function b25_clear_combat_flags() ===")
    _clr_end = rules.find("\n===", _clr_start + 10)
    _clr = rules[_clr_start:_clr_end]
    for frag in ("~ b25_psi_immune = 0", "~ b25_kai_immune = 0", "~ b25_ray_only = 0",
                 "~ b25_allbutkai_immune = 0", "~ b25_alether_active = 0",
                 "~ b25_kai_named_delta = 0", "~ b25_combat_cs_mod = 0",
                 "~ b25_cs_mod_value = 0", "~ b25_cs_mod_from_round = 0",
                 "~ b25_cs_mod_to_round = 0", "~ b25_survive_rounds = 0",
                 "~ b25_kai_ray_used = 0", "~ b25_force_unarmed = 0",
                 "~ b25_unarmed_rounds = 0", "~ b25_psychic_double = 0",
                 "~ b25_ignore_rounds = 0", "~ b25_eloss_half = 0",
                 "~ b25_ignore_eloss_rounds = 0", "~ b25_lloss_reduce = 0",
                 "~ b25_lloss_double_rounds = 0", "~ b25_somm_barred = 0",
                 "~ b25_twohand_gate = 0"):
        chk(frag in _clr, f"clear_combat_flags missing {frag}")
    chk(rules.count("~ b25_kai_ray_used = 0") == 5,
        "kai_ray_used resets != 5 (clear + clone entries + wiz_reset)")
    chk("~ b25_last_lloss = 0" not in _clr and "~ b25_last_eloss = 0" not in _clr,
        "clear_combat_flags still clears last-loss (caller reads it after return)")
    chk(rules.count("~ b25_last_lloss = 0") == 8 and rules.count("~ b25_last_eloss = 0") == 8,
        "last-loss resets != 8 (3 clone entries + 3 clone dead-entries + reset_gear/wiz_reset)")
    _rec = "~ b25_last_lloss = lloss + kai_loss + psi_loss"
    chk(rules.count(_rec) == 3, "surge-inclusive last-loss record != 3 clones")
    _pos = 0
    for _ in range(3):
        _ri = rules.find(_rec, _pos)
        _kai_a = rules.rfind("~ kai_loss = b25_kai_cost", 0, _ri)
        _psi_a = rules.rfind("~ psi_loss = 2", 0, _ri)
        chk(0 <= _kai_a < _psi_a < _ri, "clone surge-assign order drift (kai < psi < record)")
        _pos = _ri + 1
    for _frag in ("~ lloss = lloss - b25_lloss_reduce",
                  "b25_lloss_double_rounds > 0 and round <= b25_lloss_double_rounds",
                  "round <= b25_ignore_eloss_rounds",
                  "round >= b25_survive_rounds", "~ eloss = eloss / 2"):
        chk(rules.count(_frag) == 3,
            "combat reader boundary frag drift %r (want x3 clones)" % _frag)
    chk(rules.count("~ gold = 50") == 2 and rules.count("{ gold > 50:") == 2
        and rules.count("{ gold < 0:") == 2,
        "GC cap50/floor0 helper frags drift (gain+pay; ruling B)")
    chk(rules.count("~ b25_last_starve = 3") == 3 and rules.count("~ meals = meals - 1") == 7,
        "require_meal starve-3/eat-1 frags drift (want x3/x7 census incl jar/offer eat sites)")
    chk("~ lw_end = lw_end + 1\n~ b25_curing_used = b25_curing_used + 1" in rules,
        "curing tick +1 END/+1 used drift")

    # Pool completeness (B24 R3 pattern, B25-adapted): counted+settable
    # toggles must be losable. B25 exceptions are deliberate: Platinum
    # Amulet cap-exempt (not in special_count, never in lose pool),
    # Gnallia meals are Meals-section (not in pack pool), jars lose
    # whole-jar via dose branches.
    def _fn_slice(fname, src=None):
        src = rules_clean if src is None else src
        _i = src.find("=== function %s" % fname)
        _j = src.find("=== function", _i + 10)
        return src[_i:_j] if _i >= 0 else ""
    _setters = set(re.findall(r"~ (b25_has_\w+) = 1", rules_clean + blob))
    _sp_counted = set(re.findall(r"\{ (b25_has_\w+) == 1:", _fn_slice("b25_special_count()")))
    _sp_pool = set(re.findall(r"\{ (b25_has_\w+) == 1:", _fn_slice("b25_lose_one_special()")))
    chk(not ((_setters & _sp_counted) - _sp_pool),
        "special pool incomplete: %s counted+settable but unlosable" % sorted((_setters & _sp_counted) - _sp_pool))
    chk("b25_has_platinum_amulet" not in _sp_counted
        and "b25_has_platinum_amulet" not in _sp_pool,
        "Platinum pool drift (want cap-exempt: excluded from special_count + lose pool)")
    _pu_line = [ln for ln in _fn_slice("pack_used()", rules).splitlines() if "return LIST_COUNT" in ln]
    chk(bool(_pu_line) and "//" not in _pu_line[0],
        "pack_used return line carries a // comment (R2: Ink truncates the expression; tail terms silently dead)")
    _pack_vars = set(re.findall(r"\b(b25_has_\w+|b25_cowana|b25_liera)\b", _pu_line[0].split("//")[0])) if _pu_line else set()
    _pack_pool = set(re.findall(r"\{ (b25_has_\w+|b25_cowana|b25_liera) [=>]", _fn_slice("b25_lose_one_pack_item()")))
    chk(((_setters & _pack_vars) - _pack_pool) == set(),
        "pack pool incomplete: %s counted+settable but unlosable" % sorted((_setters & _pack_vars) - _pack_pool))
    chk(all(frag in _fn_slice("b25_lose_one_pack_item()") for frag in
            ("b25_obhanthor_doses > 0", "b25_venell_doses > 0",
             "b25_satchwort_doses > 0", "b25_tortwich_doses > 0")),
        "pack pool jar branches missing (want whole-jar lose x4)")
    _w_pool = set(re.findall(r"\{ (b25_has_\w+) == 1:", _fn_slice("b25_lose_one_weapon()")))
    chk(_w_pool == set() and _fn_slice("b25_lose_one_weapon()").count("weapons ?") == 9,
        "hand-weapon pool drift (want 0 b25_has branches [Bow/Silver excluded], 9 hand branches)")
    # R1 locks (Dec 11 review): pool completions + guards + labels.
    _last_pool = set(re.findall(r"\{ (b25_has_\w+) == 1:", _fn_slice("b25_lose_last_pack_item()")))
    chk({"b25_has_rope", "b25_has_flute", "b25_has_tinderbox",
         "b25_has_pewter_goblet", "b25_has_spike"} <= _last_pool,
        "lose_last pool incomplete (R1: want rope/flute/tinderbox/pewter/spike terms)")
    _off_pool = set(re.findall(r"\{ (b25_has_\w+) == 1:", _fn_slice("b25_has_offerable_special()")))
    chk({"b25_has_black_amulet", "b25_has_wolf_brooch"} <= _off_pool,
        "offerable-special pool incomplete (R1: want black_amulet/wolf_brooch)")
    for _frag, _want in (
            ('b25_kai_weapon_type == "Axe" and b25_gwm ? GWM_Axe and b25_kai_weapon_asterisk == 0', 2),
            ('b25_kai_weapon_type == "Sword" and b25_gwm ? GWM_Sword and b25_kai_weapon_asterisk == 0', 2),
            ('b25_kai_weapon_type == "Sword" and b25_gwm ? GWM_ShortSword and b25_kai_weapon_asterisk == 0', 2),
            ('b25_kai_weapon_type == "Broadsword" and b25_gwm ? GWM_Broadsword and b25_kai_weapon_asterisk == 0', 1),
            ('b25_kai_weapon_type == "Axe" and b25_kai_weapon_asterisk == 0', 1),
            ('b25_kai_weapon_type == "Sword" and b25_kai_weapon_asterisk == 0', 1),
            ('b25_kai_weapon != "" and b25_kai_weapon_asterisk == 0', 1),
            ("~ b25_lloss_reduce = b25_lloss_reduce - lloss", 3),
            ("b25_has_gm(GrandHuntmastery) == 0", 2),
            ("(meals > 0 or b25_has_gm(GrandHuntmastery) == 1)", 2),
            ("-> vet_pack_spike", 3),
            ("- (vet_pack_spike)", 1)):
        chk(rules_clean.count(_frag) == _want,
            "R1 rules frag drift %r want x%d got x%d" % (_frag, _want, rules_clean.count(_frag)))
    chk("b25_has_kai_clothes + b25_has_kai_clothes" not in rules_clean,
        "pack_used duplicate kai_clothes term residue (R1 dedupe)")
    chk("Hurtled" not in blob and "Hurtled" not in rules_clean,
        "Hurtled print residue (R1 spelling fix)")
    for _bad in ("[Use it.]", "[Use it (2).]", "[Use it (3).]", "[Use it (4).]",
                 "Do not possess this Discipline", "Do not possess this Backpack Item",
                 "Do not possess this Special Item", "Do not presses this Discipline",
                 "[Yet to attain", "[Fire again.]", "[Should choose not to fire at the Drakkar again.]"):
        chk(_bad not in blob, "R1 label residue %r in chunks" % _bad)
    chk("[You possess your Kai Weapon.]" in sblob[153] and "[You have lost your Kai Weapon.]" in sblob[153],
        "sect153 asterisk labels drift (R1)")
    # R2 locks (Dec 11 review): sect265 literal doubling, wizard Back chain,
    # generic-complement residue, lose_last Laumspur print order.
    chk(rules_clean.count("~ lloss = lloss * 2") == 3 and rules_clean.count("~ kai_loss = kai_loss * 2") == 3
        and rules_clean.count("{ b25_lloss_double_rounds > 0 and round <= b25_lloss_double_rounds and lloss < 999 and lloss > 0:") == 0,
        "sect265 lloss_double reader drift (R2: post-surge literal x3, early CRT-only form absent)")
    # R3: per-stitch Back-chain table (R2 lock was existence-only over 23
    # veteran targets: a wrong predecessor on one page still passed).
    # Every wizard Back must land on its immediate predecessor stitch
    # (armoury_pick conditional pair both -> review).
    def _stitch_span(knot, stitch):
        _ks = rules_clean.find("=== %s ===" % knot)
        _ke = rules_clean.find("\n=== ", _ks + 10)
        _seg = rules_clean[_ks:_ke if _ke >= 0 else len(rules_clean)]
        _ms = re.search(r"^- \(%s\)" % re.escape(stitch), _seg, re.M)
        if _ks < 0 or not _ms:
            return ""
        _me = re.search(r"^- \(", _seg[_ms.end():], re.M)
        _end = _ms.end() + _me.start() if _me else len(_seg)
        return _seg[_ms.start():_end]
    for _knot, _stitch, _tgt in (
            ("veteran_character", "vet_completions", "choose_path"),
            ("veteran_character", "vet_cs", "choose_path"),
            ("veteran_character", "vet_end", "vet_cs"),
            ("veteran_character", "vet_gold", "vet_end"),
            ("veteran_character", "vet_disc", "vet_gold"),
            ("veteran_character", "vet_disc_review", "vet_gold"),
            ("veteran_character", "vet_gwm_pick", "vet_disc_review"),
            ("veteran_character", "vet_gwm_review", "vet_disc_review"),
            ("veteran_character", "vet_kai_pick", "vet_disc_review"),
            ("veteran_character", "vet_weapons", "vet_kai_review"),
            ("veteran_character", "vet_bow", "vet_weapons"),
            ("veteran_character", "vet_quiver", "vet_bow"),
            ("veteran_character", "vet_sp_temujun", "vet_quiver"),
            ("veteran_character", "vet_sp_ironskull", "vet_sp_temujun"),
            ("veteran_character", "vet_sp_siyen", "vet_sp_ironskull"),
            ("veteran_character", "vet_sp_kutyan", "vet_sp_siyen"),
            ("veteran_character", "vet_sp_silverclasp", "vet_sp_kutyan"),
            ("veteran_character", "vet_sp_emerald", "vet_sp_silverclasp"),
            ("veteran_character", "vet_sp_seota", "vet_sp_emerald"),
            ("veteran_character", "vet_sp_talisman", "vet_sp_seota"),
            ("veteran_character", "vet_sp_eye", "vet_sp_talisman"),
            ("veteran_character", "vet_sp_crystal", "vet_sp_eye"),
            ("veteran_character", "vet_pack_rope", "vet_sp_crystal"),
            ("veteran_character", "vet_pack_flute", "vet_pack_rope"),
            ("veteran_character", "vet_pack_spike", "vet_pack_flute"),
            ("veteran_character", "vet_pack_laumspur", "vet_pack_spike"),
            ("veteran_character", "vet_meals", "vet_pack_laumspur"),
            ("veteran_character", "vet_review", "vet_meals"),
            ("new_character_new", "stats_stage", "choose_path"),
            ("new_character_new", "pick", "stats_stage"),
            ("new_character_new", "review", "stats_stage"),
            ("new_character_new", "wm_pick", "review"),
            ("new_character_new", "wm_review", "review"),
            ("new_character_new", "armoury_pick", "review")):
        chk(re.search(r"\[Back[^\]]*\][^\n]*-> %s\b" % _tgt,
                      _stitch_span(_knot, _stitch)) is not None,
            "wizard Back-chain drift (R3 per-stitch): %s.%s -> %s" % (_knot, _stitch, _tgt))
    for _bad2 in ("[Do not.]", "[Not.]", "[Choose not to use it.]", "[Choose not to use them.]",
                  "[Choose not to use any of them.]", "[Choose not to use either of them.]",
                  "[Nor a Bow, or if you choose not to use", "[Nor a Bow, or if you should choose not to use",
                  "[Nor a Rope, or if you do not wish to use"):
        chk(_bad2 not in blob, "R2 generic-complement label residue %r in chunks" % _bad2)
    chk("it (2)" not in blob and "it (3)" not in blob and "[Use it.]" not in blob,
        "numbered/ungated Use-it stem residue in chunks (R2 derivation)")
    # R3 locks: generic-complement survivors + bare-Continue/pronoun labels.
    for _bad3 in ("Attempt to pick this lock or do not.",
                  "Search the Hammerlanders before you cover them or do not.",
                  "Nor either of these Disciplines", "Nor any of these Disciplines",
                  "Use neither of them.", "[Avoid them.]", "[Attack them.]",
                  "**Continue.** -> sect232"):
        chk(_bad3 not in blob, "R3 label residue %r in chunks" % _bad3)
    chk("[Do not attempt to pick this lock.]" in sblob[203]
        and "[Do not attempt to pick this lock.]" in sblob[271]
        and "[Cover them without searching them.]" in sblob[253]
        and "[Do not examine it; continue on.]" in sblob[43]
        and "[Do not examine it; continue on.]" in sblob[124]
        and "[Choose not to use your Bow or Kai-alchemy or Magi-magic.]" in sblob[167]
        and "[Choose not to use your Bow or Kai-alchemy or Magi-magic.]" in sblob[220]
        and "[Choose not to use your Bow or Kai-alchemy or Magi-magic.]" in sblob[224]
        and "[Choose not to use Kai-alchemy or the Rope.]" in sblob[29]
        and "[Avoid the flying creatures.]" in sblob[215]
        and "[Avoid the flying creatures.]" in sblob[295]
        and "[Avoid the flying creatures.]" in sblob[335]
        and "[Attack the bandits.]" in sblob[327],
        "R3 label renames drift (sects29/43/124/167/203/215/220/224/253/271/295/327/335)")
    _ll_slice = _fn_slice("b25_lose_last_pack_item()")
    chk(0 <= _ll_slice.find("{ laumspur > 0:") < _ll_slice.find("{ remove_one_pack_item() == 1:"),
        "lose_last Laumspur branch must precede generic remove (R2 print parity)")
    chk("[Fire another Arrow.]" in sblob[276] and "[Do not fire another Arrow.]" in sblob[276],
        "sect276 second-shot labels drift (R1)")
    chk("[Hurl the Flute.]" in sblob[181], "sect181 Flute hurl choice missing (R1)")
    chk("b25_gwm_bow() == 1 and b25_has_bow == 1" in sblob[161]
        and "b25_gwm_bow() == 1 and b25_has_bow == 1" in sblob[198]
        and "b25_gwm_bow() == 1 and b25_has_bow == 1" in sblob[272],
        "GW-with-Bow proficiency cond drift (R1; want b25_gwm_bow in 161/198/272)")
    _l312 = sblob[312]
    chk("~ lw_end = lw_end - 3" in _l312 and _l312.find("~ lw_end = lw_end - 3") < _l312.find("Hammerland Bandits"),
        "sect312 explosion -3 loss missing/misplaced (R1; want coded loss before combat)")
    _s251 = sblob[251]
    chk(_s251.find("~ lw_end = lw_end - 2") < _s251.find("~ temp ate251"),
        "sect251 loss-before-meal order drift (R1)")
    _s296 = sblob[296]
    chk(_s296.find("~ lw_end = lw_end - 3") < _s296.find("- (forfeit296)"),
        "sect296 loss-before-forfeit order drift (R1)")
    chk("Quiver, Rope, 3 Arrows, Bow, Sword, Axe, Spear, Leather Tunic, Blanket (this item occupies 2 places in a Backpack)." in sblob[30],
        "sect30 source list print drift (R1 restore)")
    for _fn in ("b25_require_meal()", "b25_require_meal_forced()"):
        chk("{ lw_dead == 1:" in _fn_slice(_fn),
            "meal helper dead guard missing in %s" % _fn)
    chk(rules.count("~ b25_has_seota_dust = 1") == 1
        and rules.count("[Use Pouch of Seota Dust.]") == 1
        and blob.count("~ b25_has_seota_dust = 1") == 0,
        "seota lock drift (rules setter x1 + use choice x1 + 0 chunk setters, inert parity)")

    # --- Curing wired (P3) ------------------------------------------------------------
    h0 = sum(sblob[s].count("~ end_section_healing(0)") for s in tables)
    h1 = sum(sblob[s].count("~ end_section_healing(1)") for s in tables)
    ntick = blob.count("~ b25_curing_tick(0)")
    chk((h0, h1, ntick) == (311, 39, 311), f"healing/curing census {h0}/{h1}/{ntick} (want 311/39/311)")
    for sid in tables:
        want = 1 if "~ end_section_healing(0)" in sblob[sid] else 0
        chk(sblob[sid].count("~ b25_curing_tick(0)") == want, f"sect{sid} curing tick count drift")

    # --- Media47 + frontmatter disposition ----------------------------------------------
    p4mod = _load_mod("b25_enrich_p4", HERE / "enrich_p4.py")
    chk(len(p4mod.LARGE_MAP) == 20
        and sum(len(v) for v in p4mod.INSERT_MAP.values()) == 27
        and len(p4mod.INSERT_MAP) == 27,
        "media map census drift (want 20 ill + 27 small placements/27 sects =47)")
    img_lines = re.findall(r"# IMAGE: (\S+)", blob)
    chk(len(img_lines) == 47 and len(set(img_lines)) == 32,
        f"IMAGE lines {len(img_lines)}/distinct {len(set(img_lines))} (want 47/32)")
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

    # --- R5/tunnel-sweep: tunnel-return crash lock ---------------------------
    # Section knots are entered by normal divert; a bare tunnel-return
    # in a weave branch pops an empty frame stack and crashes inkcpp_cl
    # at runtime (B21 R2 / B29 R5 class). Legit tunnels live in
    # rules.ink/engine, never in chunks. Audit-only (PATCHES stays {}).
    chk(blob.count("->->") == 0,
        f"chunk tunnel-return lines {blob.count('->->')} (want 0; R5/tunnel-sweep book25 crash lock)")

    # --- qa_config FINAL locks --------------------------------------------------------------
    chk(qacfg["expected_combat_knots"] == 39 and qacfg["expected_combat_blocks"] == 39
        and qacfg["expected_rnt_knots"] == 44, "qa expects drift (want 39/39/44)")
    chk(qacfg["expected_combat_list"] == sorted(COMBAT_TUPLES) and qacfg["expected_rnt_list"] == RNT_ALL,
        "qa expected lists drift")
    chk(qacfg["orphan_allow"] == [38],
        "orphan_allow drift (want [38]: documented unreachable sect38, fn7)")
    chk(qacfg["danger_choices"] == {}, "danger_choices drift (want {} P4 lock unmoved)")
    chk(qacfg["notice_texts"] == {}, "notice_texts drift (want {} P4 lock unmoved)")
    chk(qacfg["mech_untodoed_allow"] == [] and qacfg["mech_nodigit_allow"] == [],
        "mech allows drift (want []/[])")
    chk(qacfg["readability_focus"] == [282], "readability_focus drift (want [282])")
    chk(qacfg["rnt_mix_skip"] == [] and qacfg["rnt_bespoke_skip"] == []
        and qacfg["rnt_unit_loop_skip"] == [],
        "rnt skips drift (want []/[]/[]: every RNT knot partitions clean under bare-roll check; parity sects128/151 single-dest auto-pass; rank-mod sects47/318 bands partition)")
    chk(qacfg["directed_test"] == "directed_b25", "directed_test drift (want directed_b25)")
    chk(qacfg["montecarlo_enabled"] is True, "montecarlo_enabled drift (want True)")
    chk(qacfg["mc_expect"] == {"blocks": 39, "knots": 39, "evAllow": 7, "drain": 0,
                               "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0,
                               "ally": 0, "carry": 0, "temp": 0, "breath": 0, "oneround": 0,
                               "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0,
                               "winbranch": 0, "thresh": 0}, "mc_expect drift")
    chk(qacfg["mc_allow_midlow"] == [2, 4, 17, 25, 31, 64, 68, 70, 76, 78, 84, 90,
                                    94, 97, 119, 127, 140, 172, 180, 183, 184, 187,
                                    190, 195, 207, 213, 216, 221, 222, 250, 265, 277,
                                    279, 311, 312, 324, 343],
        "mc_allow_midlow drift (want FAILMID37 measured N2000)")
    chk(qacfg["mc_check_timeouts_zero"] is True, "mc_check_timeouts_zero drift (want True)")
    chk(qacfg["mc_check_evdead_zero"] is False and qacfg["mc_check_sword"] is False
        and qacfg["mc_dbl_rules_cond"] is False and qacfg["mc_check_shield"] is False
        and qacfg["mc_check_helm"] is False and qacfg["mc_check_waist"] is False
        and qacfg["mc_helm_cs"] == 0 and qacfg["mc_helm_end"] == 0,
        "MC held-False flags drift (want evdead/sword/dbl/shield/helm/waist False, helm 0/0)")

    print(f"p6: patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p6: audit checks={gen} errors={len(errors)}")
    if errors:
        for e in errors:
            print("ERROR: %s" % e, file=sys.stderr)
        return 1
    print("p6: PASS all final-locks audits (gated116/combat39/RNT44/VAR263/media47)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
