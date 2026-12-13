#!/usr/bin/env python3
"""P6 final audit for Book 29 (idempotent, AUDIT-ONLY).

Re-derived for B29 (Dec 12; see decisions.log p6-*). Pattern follows
book28/tools/enrich_p6.py (QA-GATE final form), with every
sect number/stat/cond re-censused from the B29 source XHTML, the
post-P5 generated chunks, rules.ink and ingest signals.
PATCHES is EMPTY: P6 coded NO chunk or rules change (except the
ruled Kai-blast amendment, which landed in enrich_p5 + rules P5
region at P6 entry -- decisions p6-kaiblast-fix; P6 itself
patches nothing). If a future audit finds a genuine live defect
it must fail loud here for a parent ruling, never silently patch
in P6. Everything FAILS LOUD (exit 1) on any invariant break,
including the qa_config FINAL locks (QA-GATE): directed_b29 + MC-on
asserts are the shipped finals.

Census families locked (each number re-derived Dec 12; source scan
wins on conflict):

- Structure: 350 sect knots / 549 sect diverts (parser occ; R3 +sects48/194 winround legs x2);
  BFS-from-1 350/350, indegree-0 [1]; terminals [253, 350]
  (sect253 -> game_over death, sect350 -> END victory).
- Combat41 tuples exact (name/CS/END, plain combat() x41,
  evade args 0/0 x41, immune_mb 1 sect100 only); temp setters
  (flat x9 digits, first-round x4, surge-cond x3, companion
  sect131, sect101 -2 in flat set, verb-only-consume forms),
  ignore-L x9 / ignore-E x2 / kai-loss sect257 / named either-or
  x5 (+1/+3) / psychic modes / onset spends / winround legs /
  abort / r7 frags as coded per sect; 0 combat_* variants.
- Kai-blast (P6 amendment): sect100 gated entry leg exact,
  roll_rnt() x1 at sect100, damage = pick+1, foe_end_delta
  setter sect100 only before the call, mode 2 blast path /
  mode 3 surge path, -4 cost loud with death routing, clone
  entry eend+delta reader + foe<=0 win branch, clear x6 exits.
- RNT26: roll census incl sect100 blast, silent x10 + mixed
  sect120 + loud x14 + blast sect100 partition; band diverts
  exact (RNTDIVS), band boundaries exact (RNT_BANDS), mod
  guard/delta frags exact (RNT_MODS), loud frags per sect.
- Gated122 legs / 83 sects (P2 subset 66 = plain26 + rank
  classes grand10/sunthane5/sunlord2/sunknight6/guardian4/
  sentinel1/sunthane_eq3 + item9; plus bow12 P4, gold10,
  winround20 P5+R3, rollband14 RNT choices): cond-class census
  exact, GM token occ exact, classifier precedence shared
  with directed_b29; gated->death legs: sect253 x0.
- Bow: strict gate x12 fire legs cond exact; generic spends
  x11 sects (P4) + onset sects83/121/328 (P5, counts 2/1/2);
  draw sects91/189 spend-free; no >=2 gate.
- Danger {} + notice {35} P5 locks; meals x7 forms; healing(0)
  309 + tick x309, healing(1) 41 disjoint; gold gain/pay sect
  censuses, shop tunnels x16 + sell-only sect95, wager
  steppers x4 + clear sects x11, Wardstone chain sect225->241.
- Media0: IMAGE lines 0/0, source sect figures x0 (P4 maps
  empty), cover 480x800.
- Wizard tiers: completions 0-8 quotas/bounds tilde assigns
  x1ea in rules; rank helpers >=6..>=13 counts; Back-chain
  x26 single-line in order (R1 Back-to-first multi-line locked separately; bold census x28 in p3); VAR coverage 135/135 written in reset span (R4: b29_ring_active removed).
- Signals: 28-signal ingest column sums exact (SIGNALS28,
  header order == book.json signals); rnt signal == RNT26.
- TODO 0 in chunks.
- qa_config FINAL locks (QA-GATE): expects 41/41/44 coded + lists,
  orphan [], danger {}, notice {35: ...}, mech allows
  [50,119,329]/[], readability_allow [347], readability_focus
  [], rnt skips [120,185]/[]/loop [100,260], directed
  "directed_b29", MC on (mc_expect exact, mc_allow_midlow
  FAILMID list, timeouts True, all other check flags False,
  helm 0/0).

Dual-stage note: P6 runs before fix_bold_cond in the pipeline;
fix only prefixes indented ** lines and never touches choice
labels, combat calls or IMAGE lines, so the scan passes
identically pre- and post-fix (standalone rerun stays green).

Idempotent: PATCHES={} (audit-only), standalone rerun stable.
"""
import csv
import html
import importlib.util
import json
import os
import re
import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, book_paths, strip_ink_comment
from lw_ops import explicit_split_pass, todo_counts

HERE = Path(__file__).resolve().parent
BOOK29 = HERE.parent
FULL = BOOK29 / "build" / "full"
CHUNKS = book_paths(BOOK29).chunks
RULES = BOOK29 / "rules.ink"

MARKER = "// P6:"
PATCHES = {}
assert PATCHES == {}, "P6 must stay audit-only (PATCHES empty)"

COMBAT_TUPLES = {2: ('Xaol the Necromancer (reconstructed undead, with Serpent Rod)', 50, 50, 0), 23: ('Chagarashi Scout', 40, 40, 0), 28: ('5 Nagah Ghouls', 45, 57, 0), 48: ('Doomwolf', 30, 26, 0), 51: ('Xaol the Necromancer (reconstructed undead, with Serpent Rod)', 50, 50, 0), 54: ('Nagah Ghoul', 38, 38, 0), 60: ('Klüz (armed with Zukgudrak)', 45, 42, 0), 66: ('Large Chagarashi', 42, 37, 0), 70: ('Spectral Entity', 45, 34, 0), 83: ('Skarad', 41, 42, 0), 100: ('Zashnor (in Ice Dragon form)', 54, 52, 1), 101: ('Tkukoma Estuary', 34, 50, 0), 109: ('Mooldor (wounded)', 34, 30, 0), 116: ('Spectral Entity', 45, 40, 0), 118: ('2 Skarada (in combat frenzy)', 45, 45, 0), 121: ('Skarad Leader (wounded)', 42, 40, 0), 131: ('Wounded Chagarashi', 38, 33, 0), 150: ('Anseng (undead)', 48, 50, 0), 157: ('Chagarashi Scout', 38, 38, 0), 158: ('Mooldor', 36, 32, 0), 161: ('Skarad', 42, 40, 0), 174: ('5 Nagah Ghouls', 45, 57, 0), 194: ('Doomwolf', 30, 26, 0), 195: ('Chagarashi', 44, 40, 0), 207: ('5 Nagah Ghouls', 45, 59, 0), 222: ('Spectral Entity', 45, 38, 0), 230: ('Xaol the Necromancer (reconstructed undead, with Serpent Rod)', 50, 50, 0), 242: ('2 Chagarashi Scouts', 45, 45, 0), 256: ('Skarad Leader (wounded)', 42, 40, 0), 257: ('Doomwolf', 32, 30, 0), 262: ('Nagah Ghouls', 44, 44, 0), 265: ('Large Chagarashi', 42, 38, 0), 268: ('2 Chagarashi Scouts', 45, 45, 0), 296: ('Skarad', 41, 42, 0), 304: ('5 Nagah Ghouls', 45, 60, 0), 307: ('2 Chagarashi Scouts', 45, 45, 0), 319: ('Xaol the Necromancer (reconstructed undead, with Serpent Rod)', 50, 50, 0), 324: ('Chagarashi Scout (stunned)', 34, 36, 0), 328: ('Skarad', 42, 40, 0), 342: ('Klüz (armed with Zukgudrak)', 48, 48, 0), 347: ('Wild Guanza Herd', 42, 38, 0)}
TEMP_FLAT = {23: -4, 28: 6, 101: -2, 174: 6, 207: 6, 242: -4,
             268: -4, 304: 6, 307: -4, 347: 2}
FIRST_ROUND_MOD = {83: 3, 161: 3, 296: 3, 328: 3}
IGNORE_LLOSS = {28: 1, 83: 1, 109: 1, 158: 1, 161: 1,
                174: 2, 207: 1, 296: 1, 328: 1}
IGNORE_ELOSS = {54: 1, 257: 2}
NAMED_SECTS = [2, 51, 100, 230, 319]
UNDEAD_FOE = [2, 28, 51, 150, 174, 207, 230, 262, 304, 319]
RNT_ALL = [18, 37, 38, 57, 72, 75, 81, 88, 91, 100, 117, 120, 145,
           159, 169, 185, 189, 200, 210, 211, 228, 234, 290, 323,
           333, 339]
RNT_SILENT = [18, 91, 159, 169, 189, 211, 228, 234, 290, 333]
RNT_MIXED = [120]
RNT_LOUD = [37, 38, 57, 72, 75, 81, 88, 117, 145, 185, 200, 210,
            323, 339]
RNT_BLAST = [100]
CODED_DRAIN_ROLL = [20, 28, 29, 42, 46, 86, 134, 136, 150, 151, 174, 207,
                    235, 236, 260, 275, 287, 304, 340]
RNTDIVS = {18: [235, 219], 37: [20], 38: [144], 57: [190], 72: [293], 75: [190], 81: [20], 88: [99], 91: [331, 134], 100: [312, 50], 117: [20], 120: [281, 306, 6], 145: [162], 159: [66, 234], 169: [37, 81, 117], 185: [126, 251], 189: [121, 198], 200: [144], 210: [162], 211: [307, 23], 228: [35, 182], 234: [131, 243], 290: [206, 129], 323: [101], 333: [109, 217], 339: [144]}
RNT_BANDS = {18: [6], 91: [5], 120: [5], 159: [5], 169: [2, 6],
             189: [5], 211: [5], 228: [4], 234: [5], 290: [4],
             333: [4]}
RNT_MODS = {
    18: ['{ b29_gwm_bow() == 1:', '~ roll18 = roll18 + 3'],
    91: ['{ b29_gwm_bow() == 1:', '~ roll91 = roll91 + 3'],
    120: ['{ b29_has_gm(GrandHuntmastery) == 1:',
          '~ roll120 = roll120 + 3'],
    159: ['{ b29_gwm_bow() == 1:', '~ roll159 = roll159 + 2',
          '{ b29_is_sun_knight() == 1:', '~ roll159 = roll159 + 2'],
    189: ['{ b29_gwm_bow() == 1:', '~ roll189 = roll189 + 5'],
    211: ['{ b29_gwm_bow() == 1:', '~ roll211 = roll211 + 5'],
    228: ['{ b29_has_gm(GrandHuntmastery) == 1:',
          '~ roll228 = roll228 + 2'],
    234: ['{ b29_gwm_bow() == 1:', '~ roll234 = roll234 + 2',
          '{ b29_is_defender() == 1:', '~ roll234 = roll234 + 2'],
    290: ['{ b29_has_gm(GrandHuntmastery) == 1:',
          '~ roll290 = roll290 + 3', '{ lw_end <= 20:',
          '~ roll290 = roll290 - 1'],
    333: ['{ b29_gwm_bow() == 1:', '~ roll333 = roll333 + 5'],
}
GATED_GROUPS = {'bow': [(56, 115), (84, 333), (99, 189), (103, 211), (104, 83), (139, 159), (153, 74), (165, 91), (177, 328), (182, 333), (250, 18), (263, 301)], 'defender': [], 'gold': [(39, 156), (94, 190), (110, 229), (191, 156), (215, 156), (225, 241), (254, 200), (303, 215), (317, 154), (345, 156)], 'grandthane': [(3, 252), (25, 319), (85, 61), (90, 61), (103, 268), (250, 80), (269, 305), (243, 61), (293, 63), (313, 61)], 'guardian': [(1, 166), (165, 31), (196, 122), (261, 122)], 'item': [(35, 84), (130, 321), (140, 342), (155, 231), (160, 188), (179, 128), (212, 231), (289, 231), (334, 232)], 'plain': [(8, 22), (47, 96), (47, 178), (58, 322), (69, 25), (74, 24), (102, 298), (106, 275), (120, 281), (138, 269), (153, 24), (156, 255), (181, 92), (237, 85), (238, 78), (250, 173), (250, 271), (252, 92), (263, 197), (263, 249), (264, 92), (273, 25), (293, 164), (293, 311), (294, 226), (310, 22)], 'rollband': [(91, 134), (91, 331), (120, 6), (120, 306), (189, 121), (189, 198), (211, 23), (211, 307), (228, 35), (228, 182), (290, 129), (290, 206), (333, 109), (333, 217)], 'sentinel': [(326, 214)], 'sunknight': [(16, 282), (181, 14), (238, 170), (252, 14), (264, 14), (295, 19)], 'sunlord': [(298, 70), (302, 278)], 'sunthane': [(137, 324), (144, 52), (166, 79), (272, 79), (334, 167)], 'sunthane_eq': [(25, 51), (56, 233), (269, 67)], 'superior': [], 'winround': [(66, 49), (66, 313), (100, 50), (100, 312), (101, 136), (101, 294), (157, 88), (157, 142), (157, 267), (265, 49), (265, 313), (324, 88), (324, 142), (324, 267), (48, 141), (48, 141), (48, 32), (194, 283), (194, 283), (194, 315)]}
EXP_OCC = {'Elementalism': 6, 'MagiMagic': 9, 'AnimalMastery': 6, 'Telegnosis': 1, 'KaiAlchemy': 10, 'Assimilance': 3, 'KaiScreen': 8, 'KaiSurge': 2, 'GrandPathsmanship': 2, 'GrandNexus': 2, 'GrandHuntmastery': 2, 'Deliverance': 1}
COND_LOCK = {(1, 166): 'b29_has_gm(Elementalism) == 1 and b29_is_guardian() == 1', (3, 252): 'b29_has_gm(MagiMagic) == 1 and b29_is_grand_thane() == 1', (8, 22): 'b29_has_gm(AnimalMastery) == 1', (16, 282): 'b29_has_gm(Telegnosis) == 1 and b29_is_sun_knight() == 1', (25, 51): 'b29_rank_level == 12', (25, 319): 'b29_is_grand_thane() == 1', (35, 84): 'b29_tazheng_doses > 0', (39, 156): 'gold >= 2', (47, 178): 'b29_has_gm(MagiMagic) == 1', (47, 96): 'b29_has_gm(KaiAlchemy) == 1', (48, 141): ['combat_result == "win" and b29_win_rounds == 1', 'combat_result == "aborted" and b29_r1_lloss <= b29_r1_eloss'], (48, 32): 'combat_result == "aborted" and b29_r1_lloss > b29_r1_eloss', (56, 115): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (56, 233): 'b29_has_gm(AnimalMastery) == 1 and b29_rank_level == 12', (58, 322): 'b29_has_gm(Assimilance) == 1', (66, 313): 'combat_result == "win" and b29_win_rounds <= 3', (66, 49): 'combat_result == "aborted"', (69, 25): 'b29_has_gm(KaiScreen) == 1', (74, 24): 'b29_has_gm(MagiMagic) == 1', (84, 333): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (85, 61): 'b29_has_gm(KaiScreen) == 1 and b29_is_grand_thane() == 1', (90, 61): 'b29_has_gm(KaiScreen) == 1 and b29_is_grand_thane() == 1', (91, 331): 'roll91 <= 5', (91, 134): 'roll91 >= 6', (94, 190): 'gold >= 1', (99, 189): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (100, 312): 'combat_result == "win" and b29_win_rounds <= 6', (100, 50): 'combat_result == "win" and b29_win_rounds >= 7', (101, 294): 'combat_result == "win" and b29_win_rounds <= 6', (101, 136): 'combat_result == "win" and b29_win_rounds >= 7', (102, 298): 'b29_has_gm(KaiSurge) == 1', (103, 211): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (103, 268): 'b29_has_gm(AnimalMastery) == 1 and b29_is_grand_thane() == 1', (104, 83): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (106, 275): 'b29_has_gm(KaiScreen) == 1', (110, 229): 'gold >= 10', (120, 281): 'b29_has_gm(MagiMagic) == 1', (120, 306): 'roll120 <= 5', (120, 6): 'roll120 >= 6', (130, 321): 'b29_has_kirusami == 1', (137, 324): 'b29_has_gm(AnimalMastery) == 1 and b29_is_sun_thane() == 1', (138, 269): 'b29_has_gm(KaiScreen) == 1', (139, 159): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (140, 342): 'b29_has_kirusami == 1', (144, 52): 'b29_has_gm(GrandPathsmanship) == 1 and b29_is_sun_thane() == 1', (153, 74): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (153, 24): 'b29_has_gm(MagiMagic) == 1', (155, 231): 'b29_has_consulate_pass == 1', (156, 255): 'b29_has_gm(Assimilance) == 1', (157, 267): 'combat_result == "win" and b29_win_rounds == 1', (157, 142): 'combat_result == "aborted" and b29_r1_lloss <= b29_r1_eloss', (157, 88): 'combat_result == "aborted" and b29_r1_lloss > b29_r1_eloss', (160, 188): 'b29_has_kirusami == 1', (165, 91): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (165, 31): 'b29_has_gm(Assimilance) == 1 and b29_is_guardian() == 1', (166, 79): 'b29_has_gm(KaiAlchemy) == 1 and b29_is_sun_thane() == 1', (177, 328): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (179, 128): 'b29_has_samor_queen == 1', (181, 92): 'b29_has_gm(Elementalism) == 1', (194, 283): ['combat_result == "win" and b29_win_rounds == 1', 'combat_result == "aborted" and b29_r1_lloss <= b29_r1_eloss'], (194, 315): 'combat_result == "aborted" and b29_r1_lloss > b29_r1_eloss', (181, 14): 'b29_has_gm(KaiAlchemy) == 1 and b29_is_sun_knight() == 1', (182, 333): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (189, 121): 'roll189 <= 5', (189, 198): 'roll189 >= 6', (191, 156): 'gold >= 2', (196, 122): 'b29_has_gm(Elementalism) == 1 and b29_is_guardian() == 1', (211, 307): 'roll211 <= 5', (211, 23): 'roll211 >= 6', (212, 231): 'b29_has_consulate_pass == 1', (215, 156): 'gold >= 2', (225, 241): 'gold >= 20', (228, 35): 'roll228 <= 4', (228, 182): 'roll228 >= 5', (237, 85): 'b29_has_gm(AnimalMastery) == 1', (238, 78): 'b29_has_gm(MagiMagic) == 1', (238, 170): 'b29_has_gm(KaiAlchemy) == 1 and b29_is_sun_knight() == 1', (243, 61): 'b29_has_gm(KaiScreen) == 1 and b29_is_grand_thane() == 1', (250, 18): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (250, 80): 'b29_has_gm(GrandNexus) == 1 and b29_is_grand_thane() == 1', (250, 173): 'b29_has_gm(MagiMagic) == 1', (250, 271): 'b29_has_gm(KaiAlchemy) == 1', (252, 92): 'b29_has_gm(Elementalism) == 1', (252, 14): 'b29_has_gm(KaiAlchemy) == 1 and b29_is_sun_knight() == 1', (254, 200): 'gold >= 3', (261, 122): 'b29_has_gm(Elementalism) == 1 and b29_is_guardian() == 1', (263, 249): 'b29_has_gm(MagiMagic) == 1', (263, 197): 'b29_has_gm(KaiAlchemy) == 1', (263, 301): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (264, 92): 'b29_has_gm(Elementalism) == 1', (264, 14): 'b29_has_gm(KaiAlchemy) == 1 and b29_is_sun_knight() == 1', (265, 313): 'combat_result == "win" and b29_win_rounds <= 3', (265, 49): 'combat_result == "aborted"', (269, 67): 'b29_rank_level == 12', (269, 305): 'b29_is_grand_thane() == 1', (272, 79): 'b29_has_gm(KaiAlchemy) == 1 and b29_is_sun_thane() == 1', (273, 25): 'b29_has_gm(KaiScreen) == 1', (289, 231): 'b29_has_consulate_pass == 1', (290, 206): 'roll290 <= 4', (290, 129): 'roll290 >= 5', (293, 311): 'b29_has_gm(MagiMagic) == 1', (293, 164): 'b29_has_gm(KaiSurge) == 1', (293, 63): 'b29_has_gm(GrandNexus) == 1 and b29_is_grand_thane() == 1', (294, 226): 'b29_has_gm(GrandHuntmastery) == 1', (295, 19): 'b29_has_gm(Deliverance) == 1 and b29_is_sun_knight() == 1', (298, 70): 'b29_is_sun_lord() == 1', (302, 278): 'b29_has_gm(GrandHuntmastery) == 1 and b29_is_sun_lord() == 1', (303, 215): 'gold >= 1', (310, 22): 'b29_has_gm(AnimalMastery) == 1', (313, 61): 'b29_has_gm(KaiScreen) == 1 and b29_is_grand_thane() == 1', (317, 154): 'gold >= 4', (324, 267): 'combat_result == "win" and b29_win_rounds == 1', (324, 142): 'combat_result == "aborted" and b29_r1_lloss <= b29_r1_eloss', (324, 88): 'combat_result == "aborted" and b29_r1_lloss > b29_r1_eloss', (326, 214): 'b29_has_gm(GrandPathsmanship) == 1 and b29_is_sentinel() == 1', (333, 109): 'roll333 <= 4', (333, 217): 'roll333 >= 5', (334, 167): 'b29_has_gm(KaiAlchemy) == 1 and b29_is_sun_thane() == 1', (334, 232): 'b29_sabito_doses > 0', (345, 156): 'gold >= 2'}
BOW_GATE = ("b29_bow_held() == 1 and b29_has_quiver == 1 and "
            "b29_arrows >= 1")
BLAST_GATE = ("b29_has_gm(KaiSurge) == 1 and "
              "b29_is_sun_lord() == 1")
BOW_GENERIC_SPEND = [18, 74, 115, 134, 159, 198, 211, 234, 301,
                     331, 333]
ONSET_SPEND = {83: 2, 121: 1, 328: 2}
SIGNALS28 = {'combat': 136, 'dis_grand_weaponmastery': 10, 'dis_animal_mastery': 10, 'dis_deliverance': 1, 'dis_assimilance': 5, 'dis_grand_huntmastery': 8, 'dis_grand_pathsmanship': 3, 'dis_kai_surge': 12, 'dis_kai_screen': 15, 'dis_grand_nexus': 7, 'dis_telegnosis': 1, 'dis_magi_magic': 9, 'dis_kai_alchemy': 10, 'dis_curing': 13, 'dis_invisibility': 2, 'dis_psi_surge': 5, 'dis_psi_screen': 4, 'dis_divination': 4, 'rnt': 26, 'meal': 27, 'gold': 47, 'item': 138, 'evade': 17, 'death': 15, 'sommerswerd': 0, 'bow': 79, 'shield': 5, 'laumspur': 19}
BACK_TARGETS = ["choose_path", "vet_cs", "vet_end",
  "vet_gold", "vet_gold", "vet_disc_review", "vet_disc_review",
  "vet_disc_review", "vet_kai_review", "vet_weapons", "vet_bow",
  "vet_quiver", "vet_pack_rope", "vet_pack_flute", "vet_pack_laumspur",
  "vet_meals", "choose_path", "stats_stage", "name_stage",
  "stats_stage", "stats_stage", "review", "review", "review",
  "review", "review"]
TIERS = [(c, 5 + c, 1 + c, 5 + c, 25 + c, 34 + c, 30 + 2 * c, 39 + 2 * c)
         for c in range(9)]  # completions/disc/gwm/rank/csmin/csmax/endmin/endmax
MC_EXPECT = {"blocks": 41, "knots": 41, "evAllow": 0, "drain": 0,
             "surprise": 0, "capped": 0, "r1": 0, "double": 0,
             "javek": 0, "ally": 0, "carry": 0, "temp": 0,
             "breath": 0, "oneround": 0, "doubleUncond": 0,
             "rntTrap": 0, "parry": 0, "cap2ev": 0, "winbranch": 0,
             "thresh": 0}
MC_ALLOW = [2, 23, 28, 48, 51, 54, 60, 66, 70, 83, 100, 101, 109, 116, 118, 121, 131, 150, 157, 158, 161, 174, 194, 195, 207, 222, 230, 242, 256, 257, 262, 265, 268, 296, 304, 307, 319, 324, 328, 342, 347]


def _load_mod(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _source_dir():
    cfg = json.loads((BOOK29 / "book.json").read_text(encoding="utf-8"))
    mat_env = os.environ.get("LONEWOLF_MATERIALS", "").strip()
    mat = Path(mat_env) if mat_env else HERE.parents[1] / "Materials"
    return mat / cfg["materials_dir"] / cfg["source_subdir"]


def _maintext(src_dir, sid):
    p = src_dir / ("sect%d.htm" % sid)
    if not p.exists():
        return ""
    s = p.read_text(encoding="utf-8", errors="ignore")
    i = s.find("maintext")
    seg = s[i:] if i >= 0 else s
    j = seg.find("Table of Contents")
    t = seg[:j] if j >= 0 else seg
    t = re.sub(r'<a href="sect(\d+)\.htm"[^>]*>(.*?)</a>', r"\2 [->\1]", t,
               flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


def _source_combat_stats(src_dir):
    out = {}
    for sid in range(1, 351):
        p = src_dir / ("sect%d.htm" % sid)
        if not p.exists():
            continue
        s = p.read_text(encoding="utf-8", errors="ignore")
        for bm in re.finditer(r'<p class="combat"[^>]*>(.*?)</p>', s, flags=re.S):
            plain = re.sub(r"\s+",
                           " ",
                           html.unescape(re.sub(r"<[^>]+>", " ", bm.group(1))))
            cs = re.search(r"COMBAT\s*SKILL[^0-9]*(\d+)", plain, re.I)
            en = re.search(r"ENDURANCE[^0-9]*(\d+)", plain, re.I)
            if cs and en:
                out[sid] = (int(cs.group(1)), int(en.group(1)))
    return out


def _classify(c):
    # Shared precedence with directed_b29 (first match wins).
    if "b29_bow_held()" in c:
        return "bow"
    if "combat_result" in c:
        return "winround"
    if c.startswith("roll"):
        return "rollband"
    if "b29_is_grand_thane()" in c:
        return "grandthane"
    if "b29_is_sun_thane()" in c:
        return "sunthane"
    if "b29_is_sun_lord()" in c:
        return "sunlord"
    if "b29_is_sun_knight()" in c:
        return "sunknight"
    if "b29_is_guardian()" in c:
        return "guardian"
    if "b29_is_sentinel()" in c:
        return "sentinel"
    if "b29_is_defender()" in c:
        return "defender"
    if "b29_is_superior()" in c:
        return "superior"
    if "b29_rank_level ==" in c:
        return "sunthane_eq"
    if c.startswith("gold >="):
        return "gold"
    if "b29_has_gm(" in c:
        return "plain"
    return "item"


def _setter_dict(sblob, var):
    out = {}
    for s in sorted(sblob):
        vs = re.findall(re.escape(var) + r"\s*=\s*(-?\d+)", sblob[s])
        if vs:
            out[s] = [int(x) if re.fullmatch(r"-?\d+", x) else x for x in vs]
    return out


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P6 marker (bug)",
                              draft_hint="run draft.py --book 29 first (then enrich_p1..p5)")
    if res is None:
        return 1
    patched, skipped = res
    chk_patches = (PATCHES == {})
    if not chk_patches:
        errors.append("PATCHES non-empty (P6 must be audit-only)")

    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            if sid in tables:
                errors.append(f"duplicate knot sect{sid} (missing-section fail-loud)")
            tables[sid] = text[s:e]
    if sorted(tables) != list(range(1, 351)):
        errors.append(f"missing/extra sect knots {sorted(set(range(1, 351)) - set(tables))} "
                      f"{sorted(set(tables) - set(range(1, 351)))} (want 1..350)")
        for e in errors:
            print("ERROR: %s" % e, file=sys.stderr)
        return 1
    sblob = {sid: "\n".join(strip_ink_comment(ln) for ln in txt.splitlines())
             for sid, txt in tables.items()}
    blob = "\n".join(sblob[s] for s in sorted(sblob))
    rules = read_text(RULES)
    rules_clean = "\n".join(strip_ink_comment(ln) for ln in rules.splitlines())
    qacfg = _load_mod("b29_qa_config_p6", BOOK29 / "qa_config.py").QA

    gen = [0]

    def chk(cond, msg):
        gen[0] += 1
        if not cond:
            errors.append(msg)

    def sects_with(frag):
        return sorted(s for s in sblob if frag in sblob[s])

    chk(chk_patches, "PATCHES empty assert drift (want {})")

    # --- Edge / gated parser (census parser; >3-line pending drops) -----
    DIV = re.compile(r"->\s*sect(\d+)")
    edges, gated = {}, []
    for sid in sorted(sblob):
        edges[sid] = []
        pending = None
        for ln in sblob[sid].splitlines():
            m = re.search(r"\+\s*\{([^}]*)\}\s*\[.*?->\s*sect(\d+)", ln)
            if m:
                edges[sid].append((int(m.group(2)), m.group(1).strip()))
                gated.append((sid, m.group(1).strip(), int(m.group(2))))
                pending = None
                continue
            cm = re.search(r"\+\s*\{([^}]*)\}\s*\[", ln)
            if cm:
                pending = (cm.group(1), 0)
                continue
            if pending is not None:
                pending = (pending[0], pending[1] + 1)
                dm = DIV.search(ln)
                if dm and pending[1] <= 3:
                    edges[sid].append((int(dm.group(1)), pending[0].strip()))
                    gated.append((sid, pending[0].strip(), int(dm.group(1))))
                    pending = None
                    continue
                if pending[1] > 3:
                    pending = None
                continue
            for dm in DIV.finditer(ln):
                edges[sid].append((int(dm.group(1)), None))

    # --- Structure ---------------------------------------------------------
    chk(len(tables) == 350 and sorted(tables) == list(range(1, 351)),
        f"knot census {len(tables)} (want 350 sects 1..350)")
    occ_edges = sum(len(v) for v in edges.values())
    # parser occ (3-line pending window) vs raw ->sect occ: census-definition diff only (R4 note; both BFS 350)
    chk(occ_edges == 549, f"sect divert occ {occ_edges} (want 549; R3 +2 doomwolf legs)")
    seen, stack = {1}, [1]
    while stack:
        cur = stack.pop()
        for tgt, _c in edges.get(cur, []):
            if tgt not in seen:
                seen.add(tgt)
                stack.append(tgt)
    chk(len(seen) == 350 and sorted(set(tables) - seen) == [],
        f"BFS-from-1 {len(seen)} unreach {sorted(set(tables) - seen)} (want 350/[])")
    indeg0 = sorted(s for s in tables
                    if all(s != t for v in edges.values() for t, _c in v))
    chk(indeg0 == [1], f"indegree-0 {indeg0} (want [1])")
    chk(sorted(s for s in tables if not edges.get(s)) == [253, 350],
        "terminal census drift (want [253,350])")
    chk("game_over" in sblob[253] and not edges.get(253)
        and sblob[253].count("-> END") == 0,
        "sect253 death-terminal form drift (want ->game_over only)")
    chk(not edges.get(350) and sblob[350].count("-> END") == 1
        and "Press BACK" in sblob[350],
        "sect350 victory form drift (want ->END x1 + BACK, no sect edges)")
    chk(all((FULL / f).exists() for f in CHUNKS), "chunk list present")
    _fullink = read_text(FULL / "book29_full.ink")
    chk(all(_fullink.count("INCLUDE %s" % _inc) == 1 for _inc in
            ("../../../engine/crt.ink", "../../../engine/toolkit.ink",
             "../../rules.ink", "sections_001_120.ink",
             "sections_121_240.ink", "sections_241_350.ink")),
        "full.ink INCLUDE drift (want engine x2 + rules + chunks x1ea)")

    # --- Source cross-checks ----------------------------------------------
    src = _source_dir()
    want_stats = {s: (v[1], v[2]) for s, v in COMBAT_TUPLES.items()}
    got_stats = _source_combat_stats(src)
    chk(got_stats == want_stats,
        f"source combat CS/END census drift got {sorted(got_stats.items())} "
        f"want {sorted(want_stats.items())}")
    pick = sorted(s for s in range(1, 351)
                  if "pick a number" in _maintext(src, s).lower()
                  or "random number" in _maintext(src, s).lower())
    chk(pick == RNT_ALL, f"source RNT pick-set drift {pick} (want RNT26)")

    # --- Combat41 ------------------------------------------------------------
    call_re = re.compile(r'->\s*(combat\w*)\("([^"]*)",\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\)')
    got_calls = {}
    variant_calls = []
    for sid in sorted(sblob):
        for m in call_re.finditer(sblob[sid]):
            if m.group(1) != "combat":
                variant_calls.append((sid, m.group(1)))
            got_calls[sid] = (m.group(2), int(m.group(3)), int(m.group(4)),
                              int(m.group(7)))
            chk((int(m.group(5)), int(m.group(6))) == (0, 0),
                f"sect{sid} evade args drift (want 0/0)")
    chk(got_calls == COMBAT_TUPLES and len(got_calls) == 41,
        f"combat tuple census drift {sorted(got_calls)} (want combat41 exact)")
    chk(not variant_calls, f"combat_* variant calls present {variant_calls} (want 0)")
    chk({s: v[3] for s, v in got_calls.items() if v[3]} == {100: 1},
        "immune_mb census drift (want {100:1} only)")
    chk(_setter_dict(sblob, "b29_combat_cs_mod")
        == {k: [v] for k, v in TEMP_FLAT.items()},
        "flat cs_mod setter census drift (want x9 digits + sect347 cond +2)")
    chk("{ b29_has_gm(AnimalMastery) == 1:" in sblob[347]
        and "~ b29_combat_cs_mod = 2" in sblob[347],
        "sect347 Animal conditional temp drift")
    chk(_setter_dict(sblob, "b29_first_round_mod")
        == {k: [v] for k, v in FIRST_ROUND_MOD.items()},
        "first-round mod census drift (want x4 +3)")
    chk(_setter_dict(sblob, "b29_round2_mod") == {131: [5]},
        "companion round-2 setter drift (want {131:[5]})")
    chk(_setter_dict(sblob, "b29_ignore_lloss_rounds")
        == {k: [v] for k, v in IGNORE_LLOSS.items()},
        "ignore-lloss census drift (want x9)")
    chk(_setter_dict(sblob, "b29_ignore_eloss_rounds")
        == {k: [v] for k, v in IGNORE_ELOSS.items()},
        "ignore-eloss census drift (want {54:1,257:2})")
    chk(_setter_dict(sblob, "b29_kai_weapon_loss") == {257: [1]},
        "kai-loss census drift (want {257:[1]})")
    chk(_setter_dict(sblob, "b29_kai_named_delta")
        == {k: [1, 3] for k in NAMED_SECTS},
        "named-delta census drift (want x5 sects [1,3]ea)")
    chk(sects_with('b29_kai_weapon == "Spawnsmite"') == NAMED_SECTS
        and sects_with('b29_kai_weapon == "Valiance"') == NAMED_SECTS,
        "named either-or compare census drift (want Spawnsmite/Valiance x5ea)")
    chk(_setter_dict(sblob, "b29_foe_cs_mod")
        == {k: [-3] for k in UNDEAD_FOE}
        and sects_with("{ b29_has_wardstone == 1:") == UNDEAD_FOE
        and _setter_dict(sblob, "b29_foe_undead")
        == {k: [1] for k in UNDEAD_FOE},
        "Wardstone/undead foe setter census drift (want x10 sects)")
    chk(_setter_dict(sblob, "b29_psychic_mode")
        == {70: [3], 100: [2, 3], 101: [2], 116: [1], 121: [3],
            222: [3], 256: [3]},
        "psychic mode setter census drift (want modes incl sect100 blast-2/surge-3)")
    chk(_setter_dict(sblob, "b29_surge_bonus")
        == {100: [4], 121: [3], 256: [3]}
        and _setter_dict(sblob, "b29_surge_cost") == {70: [0]}
        and _setter_dict(sblob, "b29_psi_bonus") == {116: [6]}
        and _setter_dict(sblob, "b29_suppress_terms")
        == {k: [1] for k in (70, 101, 116, 222)},
        "surge/psi/suppress setter census drift")
    chk(_setter_dict(sblob, "b29_round_drain") == {60: [1], 100: [1]}
        and "{ b29_has_eye == 1:" in sblob[100]
        and _setter_dict(sblob, "b29_big_hit_bonus") == {342: [1]}
        and _setter_dict(sblob, "b29_r1_extra_lloss") == {54: [1]},
        "round-drain/big-hit/r1-extra setter drift (want sects60/100,342,54)")
    chk(_setter_dict(sblob, "b29_r7_foe_cs") == {100: [5]}
        and _setter_dict(sblob, "b29_r7_foe_end") == {100: [5]},
        "sect100 r7 setter drift (want +5/+5 x100 only)")
    chk(_setter_dict(sblob, "b29_abort_after_rounds")
        == {66: [3], 157: [1], 265: [3], 324: [1], 48: [1], 194: [1]},
        "abort setter census drift (want 66/265=3, 48/157/194/324=1)")
    for sid, n in ((2, 1), (54, 2), (70, 5), (116, 7), (222, 5), (230, 4)):
        chk(("~ temp loss%d = %d" % (sid, n)) in sblob[sid],
            f"sect{sid} entry-loss frag drift (want loss {n})")
    chk("~ temp drain150 = 4" in sblob[150]
        and "~ temp bef319 = lw_end" in sblob[319]
        and all("~ temp drain%d = 3" % s in sblob[s]
                and 'combat_result == "win" and b29_has_eye == 1' in sblob[s]
                for s in (28, 174, 207, 304)),
        "Eye entry/postwin + sect319 gain frag drift")
    chk("combat_temp(" not in blob and "combat_threshold(" not in blob
        and "combat_capped(" not in blob and "combat_surprise(" not in blob
        and "combat_rnt_trap(" not in blob
        and "combat_win_branch(" not in blob,
        "combat_* variant callers present (want 0)")
    chk(rules_clean.count("=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===") == 1
        and rules_clean.count("=== function b29_clear_combat_flags() ===") == 1
        and rules_clean.count("=== function b29_effective_cs(immune_mb) ===") == 1
        and rules_clean.count("=== b29_offer_potions ===") == 1
        and rules_clean.count("=== b29_offer_elixirs ===") == 1,
        "rules combat clone frag drift (want combat/clear/effective/offer x1ea)")
    chk(rules_clean.count("~ b29_clear_combat_flags()") == 6
        and rules_clean.count("~ b29_win_rounds = 0") == 4
        and rules_clean.count("-> b29_offer_potions ->") == 2
        and rules_clean.count("~ b29_win_rounds = round\n") == 3,
        "clone exit census drift (want clear x6, win_rounds0 x4, offer x2, win_rounds=round x3)")
    _ci = rules_clean.find("=== function b29_clear_combat_flags() ===")
    _cj = rules_clean.find("=== function b29_kai_active", _ci) if _ci >= 0 else -1
    _clr = rules_clean[_ci:_cj] if _ci >= 0 and _cj > _ci else ""
    chk("~ b29_foe_end_delta = 0" in _clr and "~ b29_foe_cs_mod = 0" in _clr
        and "~ b29_psychic_mode = 0" in _clr,
        "clear-flags segment drift (want foe_end_delta/foe_cs/mode clears)")

    # --- Kai-blast (P6 amendment) -------------------------------------------
    chk(sects_with("+ { " + BLAST_GATE + " } [Use Kai-blast.]") == [100]
        and sblob[100].count("[Use Kai-blast.]") == 1
        and sblob[100].count("[Do not use Kai-blast.]") == 1,
        "sect100 blast leg gate/label census drift (want gated x1 + open x1 at 100)")
    chk(sblob[100].count("roll_rnt()") == 1
        and "~ temp blast_pick100 = roll_rnt()" in sblob[100]
        and "~ temp dmg100 = blast_pick100" in sblob[100]
        and "{ blast_pick100 == 0:" in sblob[100]
        and sblob[100].count("last_rnt") == 0
        and sects_with("b29_foe_end_delta = 0 - dmg100") == [100]
        and 0 <= sblob[100].find("b29_foe_end_delta = 0 - dmg100")
        < sblob[100].find("-> combat("),
        "sect100 blast roll/damage/setter drift (want roll x1, setter before call, sect100 only)")
    chk(sblob[100].count("Kai-blast pick {blast_pick100}, damage {dmg100}") == 1
        and sblob[100].count("Kai-blast cost 4 ENDURANCE.") == 2
        and "- (blast100)" in sblob[100] and "- (surge100)" in sblob[100]
        and "- (fight100)" in sblob[100]
        and 0 <= sblob[100].find("b29_foe_end_delta = 0 - dmg100")
        < sblob[100].find("-> game_over") < sblob[100].find("-> combat("),
        "sect100 blast loud/cost/death-routing frag drift")
    chk(rules_clean.count("VAR b29_foe_end_delta = 0") == 1
        and rules_clean.count("~ temp foe_end = eend + b29_foe_end_delta") == 1
        and "Kai-blast damage fells {name}" in rules_clean,
        "rules foe_end_delta reader drift (want decl/entry/fell-print x1ea)")
    _imp = None
    _imp_p = src / "imprvdsc.htm"
    if _imp_p.exists():
        _imp = re.sub(r"\s+", " ",
                      html.unescape(re.sub(r"<[^>]+>", " ",
                                           _imp_p.read_text(
                                               encoding="utf-8",
                                               errors="ignore")))).lower()
    chk(_imp is not None
        and "sun lord if you are a new order kai who has attained "
            "the rank of sun lord" in _imp
        and "kai-surge sun lords who possess mastery of this "
            "discipline are able to launch a kai-blast" in _imp
        and "lose between 2 and 18 endurance points" in _imp
        and "cannot be used in conjunction with any other form of "
            "psychic attack" in _imp,
        "imprvdsc Sun Lord Kai-blast tier print drift")
    chk("{ b29_rank_level >= 11:" in rules_clean
        and "function b29_is_sun_lord()" in rules_clean,
        "b29_is_sun_lord >=11 helper drift")

    # --- RNT26 -----------------------------------------------------------------
    roll_sects = sorted(s for s in sblob if "roll_rnt()" in sblob[s])
    _coded_roll = sorted((set(RNT_ALL) - {72}) | set(CODED_DRAIN_ROLL))
    chk(roll_sects == _coded_roll, f"roll_rnt census drift {roll_sects} (want coded44: source26 minus sect72 entry roll plus 19 per-drain ring-roll sects)")
    chk(sorted(RNT_SILENT + RNT_MIXED + RNT_LOUD + RNT_BLAST) == RNT_ALL
        and len(RNT_SILENT) == 10 and len(RNT_MIXED) == 1
        and len(RNT_LOUD) == 14 and len(RNT_BLAST) == 1,
        "silent10/mixed1/loud14/blast1 partition drift (want 26 disjoint)")
    for sid in _coded_roll:
        chk(sblob[sid].count("roll_rnt()") == 1,
            f"sect{sid} roll_rnt() call count drift (want x1 coded44)")
    for sid in RNT_ALL:
        chk([int(x) for x in DIV.findall(sblob[sid])] == RNTDIVS[sid],
            f"sect{sid} RNT diverts drift (want {RNTDIVS[sid]})")
    for sid, want_bands in sorted(RNT_BANDS.items()):
        chk([int(x) for x in re.findall(r"roll\d*\s*<=\s*(\d+)", sblob[sid])] == want_bands,
            f"sect{sid} RNT band boundaries drift (want {want_bands})")
    for sid in RNT_LOUD:
        if sid != 72:
            chk(not re.findall(r"roll\d*\s*<=\s*\d+", sblob[sid]),
                f"loud sect{sid} band present (want 0: picked-number form)")
    chk("roll_rnt()" not in sblob[72] and "b29_ring_active" not in sblob[72]
        and "draft sect72 entry roll removed" in tables[72],
        "sect72 ring frag drift (want no entry roll/arm, per-drain coded)")
    for sid in CODED_DRAIN_ROLL:
        chk(("~ temp rring%d = roll_rnt()" % sid) in sblob[sid]
            and ("{ rring%d >= 6:" % sid) in sblob[sid]
            and ("{ rring%d <= 5:" % sid) in sblob[sid],
            f"sect{sid} R4 per-drain ring frag drift (want rring roll + >=6 reduce / <=5 no-effect)")
    chk(blob.count("b29_ring_active") == 0,
        "ring_active residue present (want 0; VAR + readers removed R4)")
    for sid, frags in sorted(RNT_MODS.items()):
        chk(all(f in sblob[sid] for f in frags),
            f"sect{sid} RNT mod frags drift (want {frags})")
    chk(not re.findall(r"(?m)^\s*~ roll169\s*=\s*roll169\s*[+-]", sblob[169]),
        "sect169 bare RNT mod present (want 0)")
    chk("{ b29_has_gm(KaiScreen) == 1:" in sblob[37]
        and "~ loss37 = loss37 - 2" in sblob[37]
        and "Kai-blast" not in sblob[37],
        "sect37 loud KaiScreen frag drift")
    chk("~ temp loss88 = roll88" in sblob[88]
        and "{ loss88 == 0:" in sblob[88]
        and "~ lw_end = lw_end - 2" in sblob[88]
        and "Lost 2 ENDURANCE" in sblob[88]
        and 0 <= sblob[88].find("~ lw_end = lw_end - 2")
        < sblob[88].find("~ temp roll88 = roll_rnt()"),
        "sect88 R1 fall-loss frag drift (want deterministic -2 before RNT)")
    chk("{ pack_used() >= 6:" in sblob[323]
        and "~ loss323 = loss323 + 2" in sblob[323],
        "sect323 loud pack frag drift")
    for sid in (145, 210):
        chk(("~ temp loss%d = 3" % sid) in sblob[sid]
            and ("~ loss%d = 5" % sid) in sblob[sid]
            and ("~ loss%d = 7" % sid) in sblob[sid]
            and ("~ loss%d = lw_end" % sid) in sblob[sid],
            f"sect{sid} loud band frag drift (want 3/5/7/death-all)")
    for sid in (38, 185, 200, 339):
        chk(("+ { b29_karmo_doses > 0 and b29_karmo_active == 0 } [Drink Karmo.]" in sblob[sid])
            and (("(karmo_drink%d)" % sid) in sblob[sid])
            and (("~ temp roll%d = roll_rnt()" % sid) in sblob[sid])
            and (("~ lw_end = lw_end - roll%d" % sid) in sblob[sid])
            and ("~ b29_karmo_active = 1" in sblob[sid])
            and (("{ karmo%d > 0:" % sid) not in sblob[sid])
            and (sblob[sid].count("roll_rnt()") == 1),
            f"sect{sid} R1+R3 Karmo drink-tunnel frag drift (want tunnel x1 gated active==0, shop-exit roll 0)")
    for sid in (13, 45, 245):
        _b = sblob[sid]
        chk(_b.count("{ b29_shop%d_page == 0 and gold" % sid) == 4
            and _b.count("{ b29_shop%d_page == 1 and gold" % sid) == 3
            and _b.count("{ b29_shop%d_page == 1 and pack_used() > meals }" % sid) == 1
            and _b.count("[Turn the page.]") == 1
            and _b.count("[Turn back a page.]") == 1
            and _b.count("[Buy nothing more and leave.]") == 1,
            f"sect{sid} R1+R2 shop paging drift (want page0 buys x4+turn+leave, page1 buys x3+sell+turnback+leave; R2 sell paged to page1)")
        _ex = _b.find("- (shop%d_exit)" % sid)
        _ss = _b.find("- (shop%d)" % sid)
        _exseg = _b[_ex:] if _ex >= 0 else ""
        _sseg = _b[_ss:_ex] if 0 <= _ss < _ex else ""
        _p0 = (_b.count("{ b29_shop%d_page == 0 and gold" % sid)
               + _b.count("[Turn the page.]") + _b.count("[Buy nothing more and leave.]"))
        _p1 = (_b.count("{ b29_shop%d_page == 1 and gold" % sid)
               + _b.count("{ b29_shop%d_page == 1 and pack_used() > meals }" % sid)
               + _b.count("[Turn back a page.]") + _b.count("[Buy nothing more and leave.]"))
        chk(_ex >= 0 and _b.count("- (shop%d_exit)" % sid) == 1
            and sum(1 for _ln in _exseg.splitlines() if _ln.startswith("+ ")) == 2
            and sum(1 for _ln in _sseg.splitlines() if _ln.startswith("+ ")) == 11
            and _p0 == 6 and _p1 == 6 and _p0 + 2 <= 8 and _p1 + 2 <= 8,
            f"sect{sid} R2 shop projection drift (want shop gather x11 choice lines, shop_exit gather x2, per-page visible x6 + exits x2 = 8 max even merged)")
    _amb = [(s, ln.strip()[:60]) for s in (47, 238, 250, 263, 293)
            for ln in sblob[s].splitlines()
            if re.match(r"\+\s*\{[^}]*\}\s*\[(Use it(\(\d+\))?\.|Use your advanced skill\.)\]", ln)]
    chk(_amb == []
        and sum(sblob[s].count("[Use Magi-magic.]") for s in (47, 238, 250, 263, 293)) == 5
        and sum(sblob[s].count("[Use Kai-alchemy.]") for s in (47, 238, 250, 263, 293)) == 4
        and sblob[293].count("[Use Kai-surge.]") == 1
        and sblob[250].count("[Use Grand Nexus.]") == 1,
        f"R1 ambiguous-positive rename drift {_amb} (want Use-it x9 + advanced x2 named)")
    chk("~ b29_kirusami_enhanced = 1" in sblob[119]
        and "{ b29_has_kirusami == 1:" in sblob[119],
        "sect119 R1 Kirusami enhancement setter drift")
    for sid in (57, 75):
        chk(("~ temp slot%d = roll%d" % (sid, sid)) in sblob[sid]
            and ("{ slot%d == 0:" % sid) in sblob[sid],
            f"sect{sid} slot frag drift (want slot=picked 0=10)")

    # --- Gated122 (R1: +sect243->61 grandthane; R3: +sects48/194 winround x6) ------------------------------
    cond_of = {}
    for s, c, t in gated:
        cond_of.setdefault((s, t), []).append(c)
    chk(len(gated) == 122 and len(set(s for s, _c, _t in gated)) == 83,
        f"gated census {len(gated)} legs/{len(set(s for s, _c, _t in gated))} sects (want 122/83)")
    chk(sum(len(v) for v in GATED_GROUPS.values()) == 122,
        "gated groups partition drift (want sum 122)")
    for gname, glegs in sorted(GATED_GROUPS.items()):
        got = sorted((s, t) for s, c, t in gated if _classify(c) == gname)
        chk(got == sorted(glegs),
            f"gated class {gname} drift got {got} want {sorted(glegs)}")
    _p2n = sum(len(GATED_GROUPS[g]) for g in
               ("plain", "grandthane", "sunthane", "sunlord", "sunknight",
                "guardian", "sentinel", "sunthane_eq", "item"))
    chk(_p2n == 66, f"P2 gated subset {_p2n} (want 66 = plain26+rank31+item9)")
    _occ = {}
    for _s, c, _t in gated:
        for tok in re.findall(r"b29_has_gm\((\w+)\)", c):
            _occ[tok] = _occ.get(tok, 0) + 1
    chk(_occ == EXP_OCC, f"GM token occ drift {_occ} (want {EXP_OCC})")
    for leg, cwant in sorted(COND_LOCK.items()):
        _want = cwant if isinstance(cwant, list) else [cwant]
        chk(cond_of.get(leg) == _want,
            f"gated cond lock {leg} drift {cond_of.get(leg)} (want {_want!r})")
    chk(len(COND_LOCK) == 120,
        f"COND_LOCK keys {len(COND_LOCK)} (want 120 keys = 122 legs; (48,141)/(194,283) list-valued x2 conds ea)")
    _gated_death = [(s, t) for s, _c, t in gated if t == 253]
    chk(_gated_death == [],
        f"gated->death census {_gated_death} (want []: sole leg 35->253 ungated)")
    _fully = sorted(s for s in tables if edges.get(s) and all(c is not None for _t, c in edges[s]))
    chk(_fully == [48, 66, 91, 100, 101, 120, 157, 189, 194, 211, 228, 265, 290, 324, 333],
        f"fully-gated knots {_fully} (want winround/rollband knots x15)")

    # --- Bow ----------------------------------------------------------------------
    chk(sorted((s, t) for s, _c, t in gated if _classify(_c) == "bow")
        == sorted(GATED_GROUPS["bow"]),
        "bow fire legs drift (want x12)")
    chk(all(cond_of.get(leg) == [BOW_GATE] for leg in GATED_GROUPS["bow"]),
        "bow strict gate cond drift (want strict triple x12 exact)")
    _use = {s: sblob[s].count("b29_use_arrow()") for s in sects_with("b29_use_arrow()")}
    _want_use = {s: 1 for s in BOW_GENERIC_SPEND}
    _want_use.update(ONSET_SPEND)
    chk(_use == _want_use,
        f"bow spend census drift {_use} (want generic x11 + onset 83:2/121:1/328:2)")
    chk(all(("~ temp fired%d = b29_use_arrow()" % s) in sblob[s]
            for s in (83, 121, 328))
        and all(0 <= sblob[s].find("b29_use_arrow()") < sblob[s].find("-> combat(")
                for s in ONSET_SPEND),
        "onset spend order drift (want spends83/121/328 before calls)")
    chk("b29_use_arrow()" not in sblob[91] and "b29_use_arrow()" not in sblob[189],
        "draw sects91/189 spend present (want 0 here)")
    chk("b29_arrows >= 2" not in blob, "BOW >=2 gate present (want 0 in B29)")
    chk(rules_clean.count("function b29_bow_held()") == 1
        and rules_clean.count("function b29_use_arrow()") == 1
        and rules_clean.count("~ b29_arrows = b29_arrows - 1") == 1,
        "rules bow helper defs drift (want x1ea + decrement x1)")

    # --- Danger / notice / meals / healing ------------------------------------------
    chk(sects_with("(Danger!)") == [],
        "danger (Danger!) present (want 0: danger_contents census-empty)")
    chk(sects_with("Without a dose of Tazheng") == [35]
        and sblob[35].count("Without a dose of Tazheng") == 1
        and (35, 253) not in cond_of
        and sorted(t for t, _c in edges[35]) == [84, 253],
        "notice sect35 drift (want warning x1, leg ->253 ungated, sibling ->84 gated)")
    chk(sects_with("b29_require_meal") == [55]
        and "~ temp ate55 = b29_require_meal(3)" in sblob[55]
        and sblob[55].count("Hunted a meal (Grand Huntmastery). (END: {lw_end})") == 1,
        "meal sect55 drift (want require_meal(3) + loud hunted x1)")
    chk(all(sblob[s].count("**Ate a meal (provided).**") == 1
            for s in (97, 184, 216, 299, 308)),
        "provided-meal prints drift (want sects97/184/216/299/308 x1ea)")
    chk("~ lw_end = lw_end - 2" in sblob[184]
        and "**Lost 2 ENDURANCE. (END: {lw_end})**" in sblob[184]
        and "~ temp mg299 = add_meals_partial(1)" in sblob[299]
        and "~ temp ate347 = b29_eat_meal()" in sblob[347]
        and "**Foraged a meal (Kai Hunting).**" in sblob[347],
        "meal184/299/347 forms drift (want lose2 / parcel-gain / eat-vs-forage)")
    h0 = sum(sblob[s].count("~ end_section_healing(0)") for s in sblob)
    h1 = sum(sblob[s].count("~ end_section_healing(1)") for s in sblob)
    ntick = blob.count("~ b29_curing_tick(0)")
    chk((h0, h1, ntick) == (309, 41, 309),
        f"healing/curing census {h0}/{h1}/{ntick} (want 309/41/309)")
    _h0s = {s for s in sblob if "~ end_section_healing(0)" in sblob[s]}
    _h1s = {s for s in sblob if "~ end_section_healing(1)" in sblob[s]}
    chk(not (_h0s & _h1s), "healing(0)/healing(1) overlap present (want disjoint)")
    for sid in sorted(sblob):
        want = 1 if "~ end_section_healing(0)" in sblob[sid] else 0
        chk(sblob[sid].count("~ b29_curing_tick(0)") == want,
            f"sect{sid} curing tick count drift")

    # --- Gold / shops / wagers --------------------------------------------------------
    chk(sects_with("- (shop") == [13, 38, 43, 45, 71, 73, 95, 105, 124,
                                  171, 185, 200, 245, 258, 325, 336, 339],
        "shop tunnel census drift (want x16 shops + sect95 sell-only = x17)")
    chk("~ temp gain95 = b29_gain_gold(2)" in sblob[95]
        and "~ temp sold95 = b29_lose_one_pack()" in sblob[95]
        and sblob[95].count("-> shop95") >= 1,
        "sect95 sell-only drift (want 2GC sell tunnel)")
    chk(sects_with("- (wager") == [62, 114, 291, 314]
        and all(("~ b29_wager = stake%d" % s) in sblob[s]
                and ("~ temp paid%d = b29_pay_gold(stake%d)" % (s, s)) in sblob[s]
                for s in (62, 114, 291, 314)),
        "wager stepper census drift (want entries62/114/291/314 stake+pay)")
    _w114 = sblob[114]
    _wb114 = _w114.find("- (wager114_box)")
    _ww114 = _w114.find("- (wager114)")
    _wseg114 = _w114[_ww114:_wb114] if 0 <= _ww114 < _wb114 else ""
    _bseg114 = _w114[_wb114:] if _wb114 >= 0 else ""
    chk(_wb114 >= 0 and _w114.count("- (wager114_box)") == 1
        and sum(1 for _ln in _wseg114.splitlines() if _ln.startswith("+ ")) == 6
        and sum(1 for _ln in _bseg114.splitlines() if _ln.startswith("+ ")) == 3
        and "-> sect320" in _bseg114 and "-> sect147" in _bseg114
        and "-> sect5" in _bseg114
        and "Decide that the answer is the Gold Box" not in _wseg114,
        "sect114 R2 wager projection drift (want wager gather x6 stepper/confirm/no-wager, wager114_box gather x3 Gold320/Silver147/Bronze5)")
    chk(sects_with("~ b29_wager = 0") == [5, 12, 41, 62, 114, 132, 147,
                                         187, 291, 314, 320],
        "wager-clear sect census drift (want x11)")
    chk(sects_with("b29_gain_gold(") == [12, 13, 41, 45, 95, 105, 114,
                                        171, 245, 320]
        and sects_with("b29_pay_gold(")
        == [13, 33, 38, 39, 43, 45, 62, 71, 73, 94, 105, 114, 124, 171,
            172, 185, 191, 200, 209, 215, 241, 245, 254, 258, 291, 303,
            314, 317, 325, 336, 339, 345],
        "gold gain/pay sect census drift (want gain x10 / pay x32)")
    chk(sects_with("b29_ren") == []
        and rules_clean.count("{ gold > 50:") == 2
        and rules_clean.count("~ gold = 50") == 2
        and rules_clean.count("{ gold < 0:") == 2,
        "gold clamp/Ren drift (want cap50 x2 + floor0 x2, no ren VAR)")
    chk(cond_of.get((225, 241)) == ["gold >= 20"]
        and "~ temp paid241 = b29_pay_gold(20)" in sblob[241]
        and "~ b29_has_wardstone = 1" in sblob[241],
        "Wardstone chain drift (want gate225 gold>=20 + pay20 sect241)")
    chk("~ temp paid200 = b29_pay_gold(3)" in sblob[200]
        and 0 <= sblob[200].find("~ temp paid200 = b29_pay_gold(3)")
        < sblob[200].find("- (shop200)"),
        "sect200 entry-pay drift (want paid200=3 before shop tunnel)")
    chk(all("{ b29_laumspur_doses > 0 or pack_used() < pack_cap:" in sblob[s] for s in (186, 288)),
        "sects186/288 dose-take drift (want existing-slot allowance at pack-full)")
    chk("{ b29_armoury_page == 1 and b29_has_quiver == 1 and b29_arrows < 12 }" in sblob[344],
        "sect344 arrow-fill drift (want quiver gate)")
    chk(all("Lost wager {b29_wager} Gold Crowns." in sblob[s] for s in (62, 314)),
        "sects62/314 wager-leave drift (want loud stake loss on leave)")
    chk("[Choose not to fire your Bow.]" in sblob[99]
        and "[Should decide not to fire your Bow.]" in sblob[104]
        and "[Should decide not to fire your Bow.]" in sblob[177]
        and "[Win this combat in 7 rounds or more.]" in sblob[100]
        and "[Do not continue.]" not in sblob[100]
        and "[Choose not to use it.]" not in sblob[99],
        "R4 label rename drift (want bow complements named x3 + sect100 rounds leg)")
    chk(rules_clean.count("{ b29_rank_level >= 12:") == 1
        and rules_clean.count("{ b29_rank_level == 12:") == 4,
        "rank print drift (want Sun Thane print ==12 only, no GT double-print)")

    # --- Media0 ----------------------------------------------------------------------
    p4mod = _load_mod("b29_enrich_p4_p6", HERE / "enrich_p4.py")
    chk(p4mod.LARGE_MAP == {} and p4mod.INSERT_MAP == {},
        "media map census drift (want 0 ill + 0 small placements)")
    img_lines = re.findall(r"# IMAGE: (\S+)", blob)
    chk(len(img_lines) == 0 and len(set(img_lines)) == 0,
        f"IMAGE lines {len(img_lines)}/distinct {len(set(img_lines))} (want 0/0)")
    _fig = 0
    for sid in range(1, 351):
        _p = src / ("sect%d.htm" % sid)
        if _p.exists():
            _t = _p.read_text(encoding="utf-8", errors="ignore")
            _i = _t.find("maintext")
            _fig += len(re.findall(r"<figure", _t[_i:] if _i >= 0 else _t, re.I))
    chk(_fig == 0, f"source sect maintext figures {_fig} (want x0)")
    _pngs = sorted(p.name for p in src.glob("*.png"))
    chk(len(_pngs) == 30
        and not [n for n in _pngs if re.fullmatch(r"(ill|small)\d+\.png", n)],
        f"source PNG census drift (want x30, ill/small x0)")
    cov = FULL / "cover.jpg"
    chk(cov.exists() and cov.stat().st_size > 0, "cover.jpg missing in build/full")
    if cov.exists():
        data = cov.read_bytes()
        dims = None
        if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) >= 24:
            dims = struct.unpack(">II", data[16:24])
        elif data[:2] == b"\xff\xd8":
            i = 2
            while i + 9 < len(data):
                if data[i] != 0xFF:
                    break
                mk = data[i + 1]
                if mk in (0xC0, 0xC2):
                    dims = (struct.unpack(">H", data[i + 5:i + 7])[0],
                            struct.unpack(">H", data[i + 7:i + 9])[0])
                    break
                i += 2 + struct.unpack(">H", data[i + 2:i + 4])[0]
            if dims is not None:
                dims = (dims[1], dims[0])
        chk(dims == (480, 800), f"cover dims {dims} (want 480x800)")

    # --- Wizard tiers (rules) ------------------------------------------------------------
    for _c, _disc, _gwm, _rank, _csmin, _csmax, _endmin, _endmax in TIERS:
        chk(rules_clean.count(f"~ b29_wiz_completions = {_c}") == 1,
            f"wiz_completions={_c} tilde assign drift (want x1)")
        chk(rules_clean.count(f"~ b29_disc_quota = {_disc}") == 1,
            f"disc_quota={_disc} tilde assign drift (want x1)")
        chk(rules_clean.count(f"~ b29_gwm_quota = {_gwm}") == 1,
            f"gwm_quota={_gwm} tilde assign drift (want x1)")
        chk(rules_clean.count(f"~ b29_rank_level = {_rank}") == 1,
            f"rank_level={_rank} tilde assign drift (want x1)")
        chk(rules_clean.count(f"~ b29_cs_min = {_csmin}") == 1,
            f"cs_min={_csmin} tilde assign drift (want x1)")
        chk(rules_clean.count(f"~ b29_cs_max = {_csmax}") == 1,
            f"cs_max={_csmax} tilde assign drift (want x1)")
        chk(rules_clean.count(f"~ b29_end_min = {_endmin}") == 1,
            f"end_min={_endmin} tilde assign drift (want x1)")
        chk(rules_clean.count(f"~ b29_end_max = {_endmax}") == 1,
            f"end_max={_endmax} tilde assign drift (want x1)")
    chk("VAR b29_rank_level = 5" in rules_clean
        and "VAR b29_wiz_completions = 0" in rules_clean
        and "VAR b29_disc_quota = 5" in rules_clean
        and "VAR b29_gwm_quota = 1" in rules_clean
        and "VAR b29_cs_min = 25" in rules_clean
        and "VAR b29_cs_max = 34" in rules_clean
        and "VAR b29_end_min = 30" in rules_clean,
        "wizard VAR defaults drift")
    for frag, _want in ((6, 1), (7, 1), (8, 1), (9, 1), (10, 1),
                        (11, 1), (12, 1), (13, 5)):  # R4: >=12 prints now ==12 x4 (helper only remains)
        chk(rules_clean.count("{ b29_rank_level >= %d:" % frag) == _want,
            f"rank helper frag >={frag} drift (want x{_want})")
    chk(all(rules_clean.count("function b29_is_%s()" % h) == 1 for h in
            ("superior", "sentinel", "defender", "guardian", "sun_knight",
             "sun_lord", "sun_thane", "grand_thane")),
        "rank helper defs drift (want x1ea superior..grand_thane)")
    chk("~ b29_rank_level" not in blob and "~ b29_disc_quota" not in blob
        and "~ b29_gwm_quota" not in blob,
        "chunk wizard-state setter present (want 0: rules wizard owns it)")
    chk(re.findall(r"\[Back[^\]]*\][^\n]*->\s*(\w+)", rules_clean) == BACK_TARGETS,
        "wizard Back-chain targets drift (want x26 single-line in order; R1 Back-to-first + R2 vet_cs-Back-to-completions are multi-line page-reset blocks, locked by paging/page-reset chks)")
    _vet_seg = ""
    if "- (vet_completions)" in rules_clean:
        _vet_i = rules_clean.index("- (vet_completions)")
        if "- (vet_cs)" in rules_clean[_vet_i:]:
            _vet_seg = rules_clean[_vet_i:rules_clean.index("- (vet_cs)", _vet_i)]
    chk(_vet_seg.count("LIST_COUNT(grand_master) > b29_disc_quota") == 8
        and _vet_seg.count("~ grand_master = ()") == 8
        and len(re.findall(r"~ b29_undo\d+ = \(\)", _vet_seg)) == 104,
        "wizard vet_completions disc shrink drift (want guard/clear x8 + undo x104)")
    chk(_vet_seg.count("LIST_COUNT(b29_gwm) > b29_gwm_quota") == 8
        and _vet_seg.count("~ b29_gwm = ()") == 8
        and len(re.findall(r"~ b29_gwm_undo\d+ = \(\)", _vet_seg)) == 72
        and _vet_seg.count("~ b29_sync_new_discs()") == 8,
        "wizard vet_completions GWM shrink+sync drift (want x8 + undo x72)")
    chk(_vet_seg.count("+ { page == 0 } [Completed") == 5
        and _vet_seg.count("+ { page == 1 } [Completed") == 3
        and _vet_seg.count("[More completions...]") == 1
        and _vet_seg.count("[Back to first completions.]") == 1
        and _vet_seg.count("[Back to path]") == 1,
        "wizard vet_completions R1 paging drift (want page0 tiers x5+More+Back=7 max / page1 tiers x3+BackFirst+Back=5 max)")
    chk(rules_clean.count("    ~ page = 0\n    -> vet_completions") == 2
        and rules_clean.count("    ~ page = 1\n    -> vet_completions") == 1
        and rules_clean.count("-> vet_completions") == 4
        and rules_clean.count("    ~ page = 0\n    -> vet_cs") == 8
        and len(re.findall(r"\[Back[^\]]*\][^\n]*-> vet_completions", rules_clean)) == 0,
        "wizard R2 page-reset census drift (want vet_completions legs x4 = init/page1-More/page0-BackFirst/page0-vet_csBack, tier page0->vet_cs x8, inline Back->vet_completions x0)")
    chk(rules_clean.count("~ karmo_rest = b29_karmo_restore()") == 4
        and rules_clean.count("=== function b29_karmo_restore() ===") == 1
        and len(re.findall(r"~ karmo_rest = b29_karmo_restore\(\)\s+\{ karmo_rest == 1:\s+-> game_over\s+\}\s+-> b29_offer_potions ->", rules_clean)) == 2
        and len(re.findall(r"-> b29_offer_potions ->\s+~ karmo_rest = b29_karmo_restore\(\)", rules_clean)) == 0
        and rules_clean.count("~ eloss = eloss * 3") == 1
        and rules_clean.count("~ extra_loss = extra_loss + 4") == 1
        and rules_clean.count("{ b29_has_kirusami == 1 and b29_suppress_terms == 0:") == 2,
        "rules R1+R2 Karmo-restore/Kirusami-enhanced reader drift (want restore x4 alive exits; R2 win exits restore->game_over->offer x2, offer-first x0)")
    _declared = set(re.findall(r"^VAR (b29_\w+|grand_master|retained)\b",
                               rules, re.M))
    _ra = rules.find("=== function b29_reset_gear() ===")
    _rb = rules.find("=== function b29_sync_new_discs() ===")
    _span = rules[_ra:_rb] if 0 <= _ra < _rb else ""
    _written = {v for v in _declared if f"~ {v} =" in _span}
    chk(len(_declared) == 135 and _written == _declared,
        f"VAR coverage declared={len(_declared)} written={len(_written)} "
        f"missing={sorted(_declared - _written)} (want 135/135)")

    # --- Signals28 --------------------------------------------------------------------------
    sig_path = BOOK29 / "ingest_output" / "signals.tsv"
    chk(sig_path.exists(), "ingest signals.tsv missing (run ingest first)")
    if sig_path.exists():
        rows = list(csv.DictReader(read_text(str(sig_path)).splitlines(),
                                   delimiter="\t"))
        book_sig_names = [s["name"] for s in
                          json.loads((BOOK29 / "book.json").read_text(
                              encoding="utf-8"))["signals"]]
        chk(list(rows[0].keys())[1:] == book_sig_names,
            "signals.tsv header != book.json 28-signal order")
        for _name, _want in SIGNALS28.items():
            _got = sum(int(r[_name]) for r in rows)
            chk(_got == _want, f"signal {_name} sum {_got} (want {_want})")
        chk([int(r["id"]) for r in rows if r["rnt"] == "1"] == RNT_ALL,
            "ingest rnt signal list drift (want RNT26)")

    # --- Labels -------------------------------------------------------------------------------
    _long, _digit = [], []
    for sid in sorted(sblob):
        for ln in sblob[sid].splitlines():
            st = ln.strip()
            if not st.startswith("+"):
                continue
            bm = re.search(r"\[([^\]]*)\]", st)
            if not bm:
                continue
            lab = bm.group(1).strip()
            if len(lab) > 85:
                _long.append(sid)
            if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", lab):
                _digit.append(sid)
    chk(not _long, f"choice label >85 chars at sects {sorted(set(_long))}")
    chk(not _digit, f"choice digit-leak label at sects {sorted(set(_digit))}")

    # --- TODO 0 ----------------------------------------------------------------------------------
    tot = todo_counts(FULL, CHUNKS)
    chk(sum(tot.values()) == 0, f"TODO census {tot} (want 0)")
    raw_blob = "\n".join(tables[s] for s in sorted(tables))
    chk(raw_blob.count("// TODO(") == 0, "raw // TODO( marker present (want 0)")

    # --- Decisions presence --------------------------------------------------------------------------
    decisions = read_text(BOOK29 / "decisions.log")
    for _tok in ("p1-graph", "p2-gates", "p4-bow", "p5-danger",
                 "p6-kaiblast-fix"):
        chk(_tok in decisions, f"decisions.log {_tok} record missing")

    # --- R5: tunnel-return crash lock ----------------------------------------------------
    # Section knots are entered by normal divert; a bare tunnel-return
    # in a weave branch pops an empty frame stack and crashes inkcpp_cl
    # at runtime (harness finding sect291; B21 R2 class; minimal repro
    # rc1 pop_frame -> fallthrough rc0). Legit tunnels live in
    # rules.ink/engine function calls, never in section chunks. Karmo
    # shop leave legs divert to shop{sid}_done gathers after the drink
    # stitch (p2 _shop_tunnel), so fallthrough never runs drink code.
    chk(blob.count("->->") == 0,
        f"chunk tunnel-return lines {blob.count('->->')} (want 0; R5 crash lock)")

    # --- qa_config FINAL locks (QA-GATE) -------------------------------------------------------------
    chk(qacfg["expected_combat_knots"] == 41 and qacfg["expected_combat_blocks"] == 41
        and qacfg["expected_rnt_knots"] == 44, "qa expects drift (want 41/41/44 coded)")
    chk(qacfg["expected_combat_list"] == sorted(COMBAT_TUPLES)
        and qacfg["expected_rnt_list"] == sorted((set(RNT_ALL) - {72}) | set(CODED_DRAIN_ROLL)), "qa expected lists drift")
    chk(qacfg["orphan_allow"] == [], "orphan_allow drift (want [])")
    chk(qacfg["danger_choices"] == {}, "danger_choices drift (want {})")
    chk(qacfg["notice_texts"] == {35: "Without a dose of Tazheng"},
        "notice_texts drift (want sect35 lock)")
    chk(qacfg["mech_untodoed_allow"] == [50, 119, 329]
        and qacfg["mech_nodigit_allow"] == [],
        "mech allows drift (want [50,119,329]/[])")
    chk(qacfg["readability_allow"] == [347]
        and qacfg["readability_focus"] == [],
        "readability locks drift (want allow[347]/focus[])")
    chk(qacfg["rnt_mix_skip"] == [120, 185]
        and qacfg["rnt_bespoke_skip"] == []
        and qacfg["rnt_unit_loop_skip"] == [100, 260],
        "rnt skips drift (want [120,185]/[]/[100,260])")
    chk(qacfg["healing_overlap_skip"] == [], "healing_overlap_skip drift (want [])")
    chk(qacfg["directed_test"] == "directed_b29", "directed_test drift (want directed_b29)")
    chk(qacfg["montecarlo_enabled"] is True, "montecarlo_enabled drift (want True)")
    chk(qacfg["mc_expect"] == MC_EXPECT, "mc_expect drift")
    chk(qacfg["mc_allow_midlow"] == MC_ALLOW,
        "mc_allow_midlow drift (want FAILMID list measured N2000)")
    chk(qacfg["mc_check_timeouts_zero"] is True, "mc_check_timeouts_zero drift (want True)")
    chk(qacfg["mc_check_evdead_zero"] is False and qacfg["mc_check_sword"] is False
        and qacfg["mc_dbl_rules_cond"] is False and qacfg["mc_check_shield"] is False
        and qacfg["mc_check_helm"] is False and qacfg["mc_check_waist"] is False
        and qacfg["mc_helm_cs"] == 0 and qacfg["mc_helm_end"] == 0,
        "MC held-False flags drift (want evdead/sword/dbl/shield/helm/waist False, helm 0/0)")

    print(f"p6: patched={sorted(patched)} skipped={sorted(skipped)} PATCHES=0")
    print(f"p6: audit checks={gen[0]} errors={len(errors)}")
    if errors:
        for e in errors:
            print("ERROR: %s" % e, file=sys.stderr)
        return 1
    print("p6: PASS audit-only final locks (gated122/combat41/RNT26/media0/signals28/TODO0/tunnel0)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
