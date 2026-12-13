#!/usr/bin/env python3
"""P6 final audit + QA-GATE locks for Book 23 (idempotent, AUDIT-ONLY).

Re-derived for B23 (Dec 11; see decisions.log p6-*/qa-*). Pattern
follows book22/tools/enrich_p6.py (B22 P6 + QA-GATE final form), with
every sect number/stat/cond re-censused from the post-P5 generated
chunks. PATCHES is EMPTY: the P6 audit coded NO chunk change. The
B22 analogue (a genuine residual gate coded at P6, sect174) does not
exist in B23 -- the source possess-turn audit (85 hits) found every
positive possession leg already gated at P2/P4/P5 (67 legs); the
remaining hits are neither/none/yet-to-attain/never-visited
complements (correctly open) plus the sect49 survival narrative
(non-actionable). Everything below FAILS LOUD (exit 1) on any
invariant break, including the QA-GATE locks:

- Structure: 350 knots / 524 sect diverts (524 distinct pairs) /
  orphans raw [1]; no-edge terminals 8 [36,147,162,225,319,339,343
  death + 350 victory]; puzzle edges 113->240, 178->75, 306->211
  present (+ sect184->306 gated / ->113 complement); P2 readability
  splits x20.
- TODO total 0 in chunks AND raw chunk text AND rules.ink (held
  from P5). Healing(0)=333 / healing(1)=17 disjoint; Curing tick
  WIRED x333 (P3 capped tick x10/adventure; every healing(0) knot
  carries exactly one b23_curing_tick(0)).
- Combat17 exact tuples: plain combat() x17 (0 combat_temp callers
  -- B23 temp/named mods are conditional sect-side setters);
  evade (allow,evade_rounds)==(0,0) on all 17 (no in-combat evade
  in B23; cannot-evade sects25/159/254 covered by the same lock);
  immunity immune_mb arg ==1 exactly on F1 Mindblast-only x4
  [10,83,103,301] + F3 immune-to-all x2 [217,244] (kai_immune
  setters [217,244], 6 immune args total); NO all-but-Kai /
  psychic_double / ignore / unarmed_rounds families (0 setters);
  setters before the call: kai_immune x2, Karvas cs_mod=5 x8
  [10,34,103,128,159,254,284,301], timed sect25 (+5 from round 4)
  + sect107 (-5 rounds 1-1 only), force_unarmed sects203/216/275 (R1 gaolers),
  survive_rounds=1 sect60 (loss legs ->40/297/143; R2 surge-inclusive record), Bandits
  win_rounds gates sects34/128/284, Kai Weapon named deltas
  (Raumas +1 [10,301]; Kaistar +2 [103,159]; Valiance +3
  [60,103,217,244]; Alema/other-six 0 triggers), Alether offers
  x17 (every combat, before the call; no potion-ban combat).
- RNT40: roll_rnt() presence == expected list; band conds/divs
  exact x40 (roll<SID> / roll shapes; parity sects117/122/239/
  314/330 lock their ==1/3/5/7/9 conds + single continuation);
  roll-mod lines fragment-locked on the 20 mod sects (+ bribe
  tunnels sects112/209 counter form); sect102 arrow spend before
  the roll.
- END digit-loss dict exact (43 sects / 48 occ) + digit restores
  sects46/77/131/329 (+ sect314 KaiScreen +2 reduction x2) +
  restore-to-original sects46/77/131/329 (lw_end = lw_end_max);
  forced meals x25 (24 GH-exempt hunted + sect245 forced);
  Lune pays occ18/10 sects + gains occ9/6 sects (amounts exact; R2 farm32 pay-all + dead Tinderbox sell leg dropped).
- Danger {} / notice {118} P4 locks unmoved; gated81 cond dict
  exact (plain37/sentinel7/newdisc5/bow5/gold6/item12/
  combat-outcome9), gated->terminal only (55,36), fully-gated
  knots [34,60,128,266,284] exact (4 combat-outcome partitions +
  sect266 both-legs-gold stage reading, no decline leg in source).
  Tunnel gates locked separately (shop166 buys x7, sell120 x4,
  loot246 x3, exch37 x1, bribe init/increment/clear x2/x2/x4;
  R2 conds sects4/32/132/171/259/325).
- Bow: gate legs x5 (canonical 3-term cond), b23_use_arrow sects
  [102,135,278,286,345], arrows>=2 absent (0).
- Confiscation family: gear_confiscated setters sects130/247 +
  terminal chains 36/162, clears sects39/131/150/211/324 (R2 arrows
  snapshot at setters, additive restore at clears); rank
  VAR b23_rank_sentinel setter x1 rules-only (both-books choice),
  0 chunk setters, clears x3 rules.
- Loud census exact (Took37/11, Left2/1, Leave12/12, Fired5/5,
  Starved25/25, Ate25/25, Hunted24/24, Restored4/4, Lost52/39 (R2 sect314 conditional prints),
  Paid14/8, Recorded6/6).
- Wizard (final audit, Senior + variable Veteran): LIST order
  exact, Senior 5-of-16 + disc_quota 5/6/7 assignments, GWM
  quotas 1/2/3, CS RNT+25 / END RNT+30 x2ea + Gold RNT+20 x4,
  kit 5-of-10 in equipmnt order (new_character_new slice), NO
  kit_picks/armoury_pick in the veteran slice, pack_cap=10 x2,
  arrows=6 x2, Kai Weapon +5 block + named-delta/combat_cs_mod/
  Talisman blocks in b23_effective_cs, survived assignment x3
  clones, Seota choice + Cowana choice (inert parity, 0 chunk
  setters), kai-ray guard x3 clones (unreachable: sun_prince
  >=11 vs quotas 5/6/7), VAR census 206/204/101 (rules ^VAR
  declarations, re-measured post-R2), full reset coverage
  (reset_gear+wiz_reset+sync_new_discs union), clear_combat_flags
  frags incl. P5 additions, Sommerswerd/Skarn/Platinum chunk
  setters 0 (series reset), inert-parity setters 0.
- Media56: 56 IMAGE lines (ill1..ill20 x1 each + small1..12
  reuses x36) / 32 distinct / all PNGs present nonempty + cover
  480x800; all frontmatter PNGs UNPACKED (0 IMAGE warrant).
- Labels: every choice label <=85 chars, 0 digit-leak labels.
- qa_config FINAL locks (QA-GATE): expects 17/17/40 + lists,
  orphan [], danger {}/notice {118} unmoved, mech allows []/[],
  readability focus [70,170,55,187,280,132,162,331,12,174,226,
  124,220,35,340,323,283,48,90,325], rnt skips []/[]/[] held,
  directed_test "directed_b23" (directed_b23 in shared
  tools/qa/qa_fuzz.py), MC enabled with mc_expect exact
  (blocks17/knots17/evAllow0/temp0/all-else 0) +
  mc_allow_midlow FAILMID13 + timeouts True / all other check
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
BOOK23 = HERE.parent
FULL = BOOK23 / "build" / "full"
CHUNKS = book_paths(BOOK23).chunks
RULES = BOOK23 / "rules.ink"

MARKER = "// P6:"

PATCHES = {}

NOEDGE_TERMS = [36, 147, 162, 225, 319, 339, 343, 350]
PUZZLE_EXTRA = {(113, 240), (178, 75), (306, 211), (184, 306), (184, 113)}

# sid -> (name, ecs, eend, immune_mb); all plain combat(), allow=ev=0.
COMBAT_TUPLES = {
    10: ("Bavazanur (Winged Agarashi—wounded)", 38, 30, 1),
    25: ("Hunting party", 47, 40, 0),
    34: ("Cavalian Bandits", 40, 36, 0),
    60: ("Zhakka (warrior-mage)", 42, 36, 0),
    83: ("Baron Sadanzo (with Gem of Naar)", 54, 36, 1),
    103: ("Peutrimax (with magical sword)", 53, 38, 1),
    107: ("Tehda Stables Guard", 24, 24, 0),
    128: ("Cavalian Bandits", 40, 36, 0),
    159: ("Sadanzo’s knights", 45, 38, 0),
    203: ("Knight Bachelor & 6 Citadel Gaolers", 43, 38, 0),
    216: ("Tehda Stables Guard", 24, 24, 0),
    217: ("Sadanzo’s sorcerous blades", 40, 20, 1),
    244: ("Sadanzo’s sorcerous blades", 46, 20, 1),
    254: ("Robber Knights of Voshno", 47, 50, 0),
    275: ("Knight Bachelor & 6 Citadel Gaolers", 43, 38, 0),
    284: ("Cavalian Bandits", 40, 36, 0),
    301: ("Bavazanur (Winged Agarashi)", 38, 35, 1),
}
F1_IMMUNE = [10, 83, 103, 301]
F3_IMMUNE = [217, 244]
KARVAS_WHOLE = [10, 34, 103, 128, 159, 254, 284, 301]
NAMED_DELTAS = {10: [1], 60: [3], 103: [2, 3], 159: [2], 217: [3],
                244: [3], 301: [1]}

RNT_ALL = [20, 28, 40, 51, 66, 70, 72, 76, 98, 100, 102, 106, 109, 112,
           114, 117, 119, 122, 124, 175, 179, 182, 189, 197, 199, 201,
           204, 206, 209, 210, 235, 238, 239, 289, 290, 313, 314, 315,
           326, 330]
_PARITY = [("==", "1"), ("==", "3"), ("==", "5"), ("==", "7"), ("==", "9")]
RNT_BANDS = {
    20: ([("<=", "3"), ("<=", "8")], [268, 149, 341]),
    28: ([("<=", "4")], [96, 269]),
    40: ([("<=", "3"), ("<=", "7")], [343, 117, 263]),
    51: ([("<=", "2"), ("<=", "7")], [201, 179, 42]),
    66: ([("<=", "3")], [233, 279]),
    70: ([("<=", "4")], [261, 6]),
    72: ([("<=", "3")], [289, 64]),
    76: ([("<=", "5")], [163, 231]),
    98: ([("<=", "3")], [119, 20]),
    100: ([("<=", "4"), ("<=", "7")], [24, 223, 307]),
    102: ([("<=", "4")], [96, 269]),
    106: ([("<=", "1"), ("<=", "6")], [312, 15, 224]),
    109: ([("<=", "4")], [257, 45]),
    112: ([("<=", "5")], [105, 26]),
    114: ([("<=", "1"), ("<=", "7")], [339, 212, 3]),
    117: (_PARITY, [251]),
    119: ([("<=", "2"), ("<=", "7")], [201, 179, 42]),
    122: (_PARITY, [69]),
    124: ([("<=", "4")], [35, 220]),
    175: ([("<=", "4")], [168, 294]),
    179: ([("<=", "2")], [152, 338]),
    182: ([("<=", "3")], [29, 248]),
    189: ([("<=", "4")], [281, 99]),
    197: ([("<=", "5")], [21, 4]),
    199: ([("<=", "4")], [68, 328]),
    201: ([("<=", "5")], [38, 7]),
    204: ([("<=", "1"), ("<=", "6")], [319, 158, 5]),
    206: ([("<=", "4")], [29, 160]),
    209: ([("<=", "7")], [141, 347]),
    210: ([("<=", "4")], [96, 269]),
    235: ([("<=", "3"), ("<=", "6")], [268, 149, 341]),
    238: ([("<=", "4")], [72, 310]),
    239: (_PARITY, [121]),
    289: ([("<=", "3"), ("<=", "8")], [195, 8, 147]),
    290: ([("<=", "2"), ("<=", "7")], [268, 149, 341]),
    313: ([("<=", "4")], [255, 33]),
    314: (_PARITY, [250]),
    315: ([("<=", "3")], [57, 134]),
    326: ([("<=", "0"), ("<=", "5")], [225, 333, 219]),
    330: (_PARITY, [69]),
}
# Roll-mod lines (roll<SID> = roll<SID> +/- n) fragment-locked per sect.
RNT_MODS = {
    28: ["+ 1"], 40: ["+ 3", "+ 2", "+ 1"], 51: ["+ 2"], 66: ["+ 2"],
    70: ["+ 3", "+ 1"], 72: ["+ 3"], 76: ["+ 2", "+ 1"],
    100: ["+ 3", "+ 2", "+ 1"], 102: ["+ 1"], 109: ["+ 3"], 114: ["+ 1"],
    119: ["+ 2"], 175: ["+ 2", "- 1"], 182: ["+ 2"], 197: ["+ 2"],
    199: ["+ 1"], 204: ["+ 2", "+ 1"], 206: ["+ 2"], 210: ["+ 1"],
    326: ["+ 3"],
}

END_LOSSES = {7: [3], 8: [1], 9: [2], 15: [1], 24: [5], 33: [3], 38: [5],
              40: [2], 49: [10], 57: [3], 68: [5], 79: [1], 85: [2],
              96: [3], 99: [2], 105: [2], 107: [3], 117: [2, 4],
              122: [4, 2], 143: [3], 146: [3], 149: [3], 152: [6],
              158: [2], 168: [3], 172: [1], 195: [3], 196: [4], 212: [2],
              223: [2], 239: [3, 5], 255: [2], 261: [3], 262: [2],
              269: [1], 273: [2], 312: [3], 314: [4, 7], 328: [3],
              330: [3, 1], 338: [4], 341: [5], 344: [1]}
# Digit restores incl. sect314 KaiScreen -loss reduction (+2 x2 blocks).
END_RESTORES = {46: [3], 77: [6], 131: [3], 314: [2, 2], 329: [3]}
MEAL24 = [32, 33, 35, 45, 67, 82, 115, 121, 129, 132, 160, 172, 174, 176,
          193, 215, 220, 221, 248, 255, 295, 304, 325, 329]
GOLD_PAY_AMOUNTS = {26: ["b23_bribe_gc * 4"], 32: ["8", "gold"], 37: ["8", "4"],
                    74: ["4"], 141: ["b23_bribe_gc * 4"],
                    166: ["4", "4", "8", "8", "12", "20", "32"], 193: ["8"],
                    221: ["40"], 241: ["8"], 347: ["b23_bribe_gc * 4"]}
GOLD_GAIN_AMOUNTS = {4: ["40"], 37: ["5"], 120: ["8", "10", "20", "24"],
                     132: ["12"], 246: ["8"], 325: ["12"]}
BOW_GATE = ("b23_bow_held() == 1 and b23_has_quiver == 1 and "
            "b23_arrows >= 1")

# Gated-leg cond dict exact (81 legs: plain37/sentinel7/newdisc5/bow5/
# gold6/item12/combat-outcome9), re-censused from post-P5 chunks.
# Combat-outcome legs (Bandits win_rounds x6, sect60 loss comparison
# x3) are post-combat gates, category outcome. Tunnel-loop gates
# (shop166/sell120/loot246/exch37/bribe-increment) divert to loop
# knots, not sects, and are locked separately below.
GATED_COND = {
    (1, 165): 'b23_visited_caeno == 1',
    (12, 97): 'b23_has_gm(KaiAlchemy) == 1',
    (12, 135): BOW_GATE,
    (12, 205): 'b23_has_gm(MagiMagic) == 1',
    (16, 172): 'b23_has_gm(KaiSurge) == 1',
    (17, 309): 'b23_has_gm(KaiAlchemy) == 1',
    (19, 262): 'b23_has_gm(KaiAlchemy) == 1',
    (21, 228): 'b23_has_gm(KaiAlchemy) == 1',
    (34, 103): 'b23_win_rounds >= 4',
    (34, 215): 'b23_win_rounds <= 3',
    (44, 252): 'b23_has_seal == 1',
    (46, 153): 'b23_has_ticket == 1',
    (48, 192): 'b23_has_gm(KaiAlchemy) == 1',
    (52, 193): 'gold >= 8',
    (53, 28): 'b23_has_gm(MagiMagic) == 1',
    (53, 102): BOW_GATE,
    (53, 210): 'b23_has_gm(KaiAlchemy) == 1',
    (55, 36): 'b23_has_stone_dagger == 1',
    (60, 40): 'b23_last_lloss > b23_last_eloss',
    (60, 143): 'b23_last_lloss == b23_last_eloss',
    (60, 297): 'b23_last_eloss > b23_last_lloss',
    (63, 156): 'b23_has_gm(GrandPathsmanship) == 1 and b23_is_sentinel() == 1',
    (73, 81): 'b23_has_bardsmanship == 1 and b23_is_sentinel() == 1',
    (73, 344): 'b23_has_gm(KaiSurge) == 1',
    (86, 217): 'b23_has_gm(KaiAlchemy) == 1',
    (88, 138): 'b23_has_gm(MagiMagic) == 1',
    (88, 242): 'b23_has_gm(KaiAlchemy) == 1',
    (88, 291): 'b23_has_elementalism == 1',
    (88, 345): BOW_GATE,
    (94, 71): 'b23_has_gm(MagiMagic) == 1',
    (94, 213): 'b23_has_elementalism == 1',
    (101, 11): 'b23_has_elementalism == 1',
    (101, 265): 'b23_has_gm(GrandNexus) == 1',
    (108, 234): 'b23_has_gm(KaiAlchemy) == 1',
    (108, 337): 'b23_has_gm(MagiMagic) == 1',
    (116, 264): 'b23_has_seal == 1',
    (118, 83): 'b23_has_scroll == 1',
    (128, 103): 'b23_win_rounds >= 6',
    (128, 215): 'b23_win_rounds <= 5',
    (139, 208): 'b23_has_gm(AnimalMastery) == 1',
    (151, 22): 'b23_has_elementalism == 1',
    (151, 87): 'b23_has_gm(KaiAlchemy) == 1',
    (154, 66): 'b23_has_gm(GrandNexus) == 1',
    (155, 221): 'gold >= 40',
    (157, 191): 'b23_has_gm(KaiAlchemy) == 1',
    (157, 286): BOW_GATE,
    (157, 305): 'b23_has_gm(MagiMagic) == 1',
    (161, 236): 'b23_torqs > 0',
    (163, 216): 'b23_has_gm(MagiMagic) == 1',
    (169, 91): 'b23_has_gm(KaiAlchemy) == 1',
    (169, 349): 'b23_has_gm(GrandPathsmanship) == 1 and b23_has_gm(Telegnosis) == 1',
    (177, 13): 'b23_has_rope == 1',
    (177, 110): 'b23_has_gm(KaiAlchemy) == 1',
    (180, 136): 'b23_has_tehda_key == 1',
    (184, 306): 'b23_has_gm(GrandWeaponmastery) == 1 and b23_is_sentinel() == 1',
    (187, 214): 'b23_has_gm(GrandPathsmanship) == 1',
    (190, 172): 'b23_has_gm(KaiSurge) == 1',
    (198, 23): 'b23_has_elementalism == 1 and b23_is_sentinel() == 1',
    (198, 188): 'b23_has_gm(KaiAlchemy) == 1',
    (200, 259): 'b23_has_herbmastery == 1 and b23_is_sentinel() == 1',
    (222, 65): 'b23_has_gm(KaiAlchemy) == 1',
    (226, 14): 'b23_has_gm(KaiAlchemy) == 1',
    (233, 228): 'b23_has_gm(KaiAlchemy) == 1',
    (243, 112): 'gold >= 8',
    (249, 278): BOW_GATE,
    (250, 61): 'b23_has_scroll == 1',
    (260, 209): 'gold >= 8',
    (266, 37): 'gold >= 8',
    (266, 241): 'gold >= 8',
    (271, 228): 'b23_has_gm(KaiAlchemy) == 1',
    (274, 336): 'b23_has_gm(KaiAlchemy) == 1',
    (277, 164): 'b23_has_golden_horn == 1',
    (284, 103): 'b23_win_rounds >= 5',
    (284, 215): 'b23_win_rounds <= 4',
    (292, 348): 'b23_has_gm(GrandPathsmanship) == 1 and b23_is_sentinel() == 1',
    (293, 126): 'b23_has_scroll == 1',
    (300, 218): 'b23_has_gm(KaiScreen) == 1',
    (311, 182): 'b23_has_elementalism == 1',
    (316, 172): 'b23_has_gm(KaiSurge) == 1',
    (335, 81): 'b23_has_bardsmanship == 1 and b23_has_flute == 1 and b23_is_sentinel() == 1',
    (335, 344): 'b23_has_gm(KaiSurge) == 1',
}
SENTINEL_LEGS = [(63, 156), (73, 81), (184, 306), (198, 23), (200, 259),
                 (292, 348), (335, 81)]
BOW_LEGS = [(12, 135), (53, 102), (88, 345), (157, 286), (249, 278)]
GOLD_LEGS = [(52, 193), (155, 221), (243, 112), (260, 209), (266, 37),
             (266, 241)]
NEWDISC_LEGS = [(88, 291), (94, 213), (101, 11), (151, 22), (311, 182)]
ITEM_LEGS = [(1, 165), (44, 252), (46, 153), (55, 36), (116, 264),
             (118, 83), (161, 236), (177, 13), (180, 136), (250, 61),
             (277, 164), (293, 126)]
OUTCOME_LEGS = [(34, 103), (34, 215), (60, 40), (60, 143), (60, 297),
                (128, 103), (128, 215), (284, 103), (284, 215)]
TUNNEL_CONDS = {
    166: ['gold >= 4 and has_backpack == 1 and pack_used() < pack_cap', 'gold >= 4',
          'gold >= 8 and has_backpack == 1 and pack_used() < pack_cap and b23_has_rope == 0',
          'gold >= 8 and has_backpack == 1 and pack_used() < pack_cap and b23_has_lantern == 0',
          'gold >= 12 and has_backpack == 1 and pack_used() < pack_cap and b23_has_alether == 0',
          'gold >= 20 and weapons ? Quarterstaff == 0 and b23_weapons_total() < 2',
          'gold >= 32 and b23_has_bow == 0 and b23_weapons_total() < 2'],
    120: ['b23_has_rice_wine == 1',
          'b23_has_ivory_comb == 1', 'b23_has_jewelled_knife == 1',
          'b23_has_silver_signet_ring == 1'],
    246: ['gold < 200 and b23_took_ren246 == 0',
          'weapons ? Dagger == 0 and b23_weapons_total() < 2',
          'has_backpack == 1 and b23_took_laum246 == 0 and (pack ? Herbs or pack_used() < pack_cap)'],
    37: ['gold >= 4 and b23_exch37_left > 0'],
    112: ['gold >= (b23_bribe_gc + 1) * 4'],
    209: ['gold >= (b23_bribe_gc + 1) * 4'],
    4: ['gold < 200 and b23_took_ren4 == 0',
        'has_backpack == 1 and pack_used() < pack_cap and b23_has_jewelled_knife == 0',
        'has_backpack == 1 and pack_used() < pack_cap and b23_has_silver_signet_ring == 0'],
    32: ['gold >= 8', 'b23_weapons_total() > 0', 'pack_used() > 0',
         'gold < 8 and b23_weapons_total() == 0 and pack_used() == 0'],
    132: ['gold < 200 and b23_took_ren132 == 0',
          'weapons ? Spear == 0 and b23_weapons_total() < 2',
          'weapons ? Dagger == 0 and b23_weapons_total() < 2',
          'has_backpack == 1 and pack_used() < pack_cap and b23_took_meal132 == 0',
          'b23_has_tehda_key == 0'],
    171: ['has_backpack == 1 and pack_used() + 2 <= pack_cap',
          'has_backpack == 1 and pack_used() < pack_cap'],
    259: ['has_backpack == 1 and pack_used() < pack_cap'],
    325: ['gold < 200 and b23_took_ren325 == 0',
          'weapons ? Spear == 0 and b23_weapons_total() < 2',
          'weapons ? Sword == 0 and b23_weapons_total() < 2',
          'weapons ? Dagger == 0 and b23_weapons_total() < 2',
          'has_backpack == 1 and pack_used() < pack_cap and b23_has_rice_wine == 0',
          'has_backpack == 1 and pack_used() < pack_cap and b23_took_meal325 == 0',
          'has_backpack == 1 and pack_used() < pack_cap and b23_has_ivory_comb == 0'],
    74: ['gold >= 4'],
    185: ['b23_has_stone_dagger == 0'],
    288: ['has_backpack == 1 and pack_used() < pack_cap and b23_has_golden_horn == 0',
          'has_backpack == 1 and pack_used() < pack_cap and b23_has_jewelled_tankard == 0',
          'has_backpack == 1 and pack_used() < pack_cap and b23_has_seal == 0'],
}

LOUD_EXPECT = {r"\*\*Took": (37, 11), r"\*\*Left": (2, 1),
               r"\*\*Leave": (12, 12), r"\*\*Fired": (5, 5),
               r"\*\*Starved": (25, 25), r"\*\*Ate": (25, 25),
               r"\*\*Hunted": (24, 24), r"\*\*Restored": (4, 4),
               r"\*\*Lost": (52, 39), r"\*\*Paid": (14, 8),
               r"\*\*Recorded": (6, 6)}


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
                              draft_hint="run draft.py --book 23 first (then enrich_p1..p5)")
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
    qa = _load_mod("b23_qa_config", BOOK23 / "qa_config.py")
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
    chk(len(pairs) == 524 and len(set(pairs)) == 524,
        f"diverts occ/distinct {len(pairs)}/{len(set(pairs))} (want 524/524)")
    inbound = {t for _s, t in pairs}
    chk(sorted(set(tables) - inbound) == [1], "orphans raw != [1]")
    noedge = sorted(s for s in tables if not divs_of(s))
    chk(noedge == NOEDGE_TERMS, f"no-edge terminals {noedge} (want {NOEDGE_TERMS})")
    for s, t in sorted(PUZZLE_EXTRA):
        chk(t in divs_of(s), f"puzzle edge {s}->{t} missing")
    for sid in qacfg["readability_focus"]:
        chk(tables[sid].count("// P2: split long") >= 1,
            f"sect{sid} P2 split marker missing")
    chk(sum(counts.values()) == 0, f"TODO total {dict(counts)} (want 0)")
    chk("TODO" not in raw_blob, "raw chunk text contains TODO marker (want 0)")
    chk("TODO" not in rules, "rules.ink contains TODO marker (want 0)")

    # --- Combat17 + setters ------------------------------------------------
    chk(sorted(COMBAT_TUPLES) == qacfg["expected_combat_list"], "combat tuple census drift vs qa_config")
    for sid, (name, cs, en, immune) in sorted(COMBAT_TUPLES.items()):
        chk(f'-> combat("{name}", {cs}, {en}, 0, 0, {immune})' in sblob[sid],
            f"sect{sid} combat tuple drift ({name} {cs}/{en} immune={immune})")
    chk("combat_temp(" not in blob, "combat_temp caller present (want 0 in B23)")
    for sid in COMBAT_TUPLES:
        m = re.search(r'->\s*combat\w*\("[^"]*",\s*\d+,\s*\d+,\s*(\d+),\s*(\d+)', sblob[sid])
        chk(m is not None and (int(m.group(1)), int(m.group(2))) == (0, 0),
            f"sect{sid} evade tuple drift (want (0,0): cannot-evade x3 sects25/159/254 held)")
    immune_sids = sorted(s for s in COMBAT_TUPLES
                         if re.search(r'->\s*combat\w*\("[^"]*",\s*\d+,\s*\d+,\s*\d+,\s*\d+,\s*1[,\ )]', sblob[s]))
    chk(immune_sids == sorted(F1_IMMUNE + F3_IMMUNE),
        f"immune_mb=1 call census drift {immune_sids} (want F1 x4 + F3 x2 = 6)")
    chk("~ b23_allbutkai_immune = 1" not in blob, "allbutkai setter present (want 0 in B23)")
    chk(setter_census("~ b23_psychic_double = 1") == [], "psychic_double setter present (want 0)")
    chk(setter_census("~ b23_ignore_rounds") == [], "ignore_rounds setter present (want 0)")
    chk(setter_census("~ b23_unarmed_rounds") == [], "unarmed_rounds setter present (want 0)")
    for sid in F3_IMMUNE:
        chk(sblob[sid].count("~ b23_kai_immune = 1") == 1 and setter_ok(sid, "~ b23_kai_immune = 1"),
            f"sect{sid} kai_immune setter drift (F3)")
    chk(setter_census("~ b23_kai_immune = 1") == F3_IMMUNE, "kai_immune census drift (want [217,244])")
    for sid in KARVAS_WHOLE:
        chk(sblob[sid].count("~ b23_combat_cs_mod = 5") == 1 and setter_ok(sid, "~ b23_combat_cs_mod = 5"),
            f"sect{sid} Karvas cs_mod=5 setter drift")
    chk(setter_census("~ b23_combat_cs_mod = 5") == KARVAS_WHOLE, "Karvas whole census drift (want x8)")
    chk(sblob[25].count("~ b23_cs_mod_value = 5") == 1
        and sblob[25].count("~ b23_cs_mod_from_round = 4") == 1
        and setter_ok(25, "~ b23_cs_mod_from_round = 4"),
        "sect25 timed Karvas (+5 from round 4) setter drift")
    chk(sblob[107].count("~ b23_cs_mod_value = -5") == 1
        and sblob[107].count("~ b23_cs_mod_from_round = 1") == 1
        and sblob[107].count("~ b23_cs_mod_to_round = 1") == 1
        and setter_ok(107, "~ b23_cs_mod_to_round = 1"),
        "sect107 timed guard (-5 round 1 only) setter drift")
    chk(setter_census("b23_cs_mod_value") == [25, 107], "timed cs_mod census drift (want [25,107])")
    chk(sblob[216].count("~ b23_force_unarmed = 1") == 1 and setter_ok(216, "~ b23_force_unarmed = 1"),
        "sect216 force_unarmed setter drift")
    for _gsid in (203, 275):
        chk(sblob[_gsid].count("~ b23_force_unarmed = 1") == 1 and setter_ok(_gsid, "~ b23_force_unarmed = 1"),
            f"sect{_gsid} gaoler force_unarmed setter drift (R2: count+before-call lock, was census-only)")
    chk(setter_census("~ b23_force_unarmed = 1") == [203, 216, 275], "force_unarmed census drift (want [203, 216, 275]; R1 gaolers)")
    chk(sblob[60].count("~ b23_survive_rounds = 1") == 1 and setter_ok(60, "~ b23_survive_rounds = 1"),
        "sect60 survive_rounds=1 setter drift")
    chk(divs_of(60) == [40, 297, 143],
        f"sect60 loss-leg routing divs {divs_of(60)} (want [40,297,143])")
    for frag in ("+ {b23_last_lloss > b23_last_eloss}", "+ {b23_last_eloss > b23_last_lloss}",
                 "+ {b23_last_lloss == b23_last_eloss}"):
        chk(frag in sblob[60], f"sect60 loss cond {frag} drift")
    for sid, lo, dests in ((34, "3", [215, 103]), (128, "5", [215, 103]), (284, "4", [215, 103])):
        chk(divs_of(sid) == dests, f"sect{sid} Bandits win_rounds routing divs drift")
        chk(("b23_win_rounds <= %s" % lo) in sblob[sid], f"sect{sid} win_rounds <= {lo} cond drift")
        chk("b23_win_rounds >= " in sblob[sid], f"sect{sid} win_rounds high cond drift")
    got_deltas = {}
    for sid in tables:
        vs = re.findall(r"b23_kai_named_delta\s*=\s*(-?\d+)", sblob[sid])
        if vs:
            got_deltas[sid] = [int(x) for x in vs]
    chk(got_deltas == NAMED_DELTAS, f"kai_named_delta census drift {got_deltas}")
    for sid, wname in ((10, "Raumas"), (301, "Raumas"), (103, "Kaistar"),
                       (103, "Valiance"), (159, "Kaistar"), (60, "Valiance"),
                       (217, "Valiance"), (244, "Valiance")):
        chk('{ b23_kai_weapon == "%s":' % wname in sblob[sid],
            f"sect{sid} {wname} named block drift")
    for wname in ("Alema", "Spawnsmite", "Magnara", "Sunstrike", "Ulnarias",
                  "Illuminatus", "Firefall"):
        chk(blob.count('b23_kai_weapon == "%s"' % wname) == 0,
            f"{wname} combat trigger present (want 0: named-triggers-only ruling C)")
    alether_sects = setter_census("-> b23_offer_alether ->")
    chk(alether_sects == sorted(COMBAT_TUPLES),
        f"Alether offer census drift {alether_sects} (want all 17 combats)")
    for sid in alether_sects:
        chk(sblob[sid].count("-> b23_offer_alether ->") == 1
            and setter_ok(sid, "-> b23_offer_alether ->"),
            f"sect{sid} Alether offer not 1x-before-call")

    # --- RNT40 ---------------------------------------------------------------
    roll_sects = sorted(s for s in tables if "roll_rnt()" in sblob[s])
    chk(roll_sects == RNT_ALL and roll_sects == qacfg["expected_rnt_list"],
        "roll_rnt census drift (want RNT40 == expected_rnt_list)")
    for sid, (conds, divs) in sorted(RNT_BANDS.items()):
        got_conds = re.findall(r"(?:roll|pick|tot)\d*\s*(<=|>=|>|<|==)\s*(\d+)", sblob[sid])
        chk(got_conds == conds and divs_of(sid) == divs,
            f"sect{sid} RNT band drift conds={got_conds} divs={divs_of(sid)} (want {conds} {divs})")
    for sid, mods in sorted(RNT_MODS.items()):
        for mfrag in mods:
            chk(f"~ roll{sid} = roll{sid} {mfrag}" in sblob[sid],
                f"sect{sid} RNT roll-mod {mfrag} drift")
    chk("{ lw_end >= 20:" in sblob[100] and "{ lw_end <= 15:" in sblob[175],
        "RNT END-mod conds drift (sects100/175)")
    for sid in (112, 209):
        chk(f"~ roll{sid} = roll{sid} + b23_bribe_gc - 2" in sblob[sid],
            f"sect{sid} bribe-counter roll-mod drift")
    chk(sblob[102].find("b23_use_arrow()") < sblob[102].find("roll_rnt()"),
        "sect102 arrow spend not before RNT roll")
    chk("{ b23_has_gm(KaiScreen) == 1:" in sblob[314]
        and sblob[314].count("~ lw_end = lw_end + 2") == 2,
        "sect314 KaiScreen -2 reduction blocks drift (x2 parity arms)")

    # --- END losses / restores / meals / Lune -----------------------------------
    got_losses = {}
    for sid in tables:
        ll = [int(x) for x in re.findall(r"lw_end\s*=\s*lw_end\s*-\s*(\d+)", sblob[sid])]
        if ll:
            got_losses[sid] = ll
    chk(got_losses == END_LOSSES,
        f"digit END-loss dict drift (got {len(got_losses)} sids, want 43 sects/48 occ)")
    got_restores = {}
    for sid in tables:
        ll = [int(x) for x in re.findall(r"lw_end\s*=\s*lw_end\s*\+\s*(\d+)", sblob[sid])]
        if ll:
            got_restores[sid] = ll
    chk(got_restores == END_RESTORES,
        f"digit END-restore dict drift (got {got_restores}, want 46+3/77+6/131+3/314+2x2/329+3)")
    chk(setter_census("~ lw_end = lw_end_max") == [46, 77, 131, 329],
        "restore-to-original sect census drift (want [46,77,131,329])")
    for sid in MEAL24:
        chk(sblob[sid].count("= b23_require_meal()") == 1, f"sect{sid} forced-meal call != 1x")
        chk("**Hunted a meal (Grand Huntmastery). (END: {lw_end})**" in sblob[sid],
            f"sect{sid} hunted loud print drift")
        chk("**Ate 1 Meal." in sblob[sid], f"sect{sid} ate loud print drift")
        chk("**Starved" in sblob[sid], f"sect{sid} starved loud print drift")
    chk(sblob[245].count("= b23_require_meal_forced()") == 1
        and "**Ate 1 Meal." in sblob[245] and "**Hunted" not in sblob[245],
        "sect245 forced-meal (no GH exemption) drift")
    got_pay = {}
    for sid in tables:
        aa = re.findall(r"b23_pay_lune\(([^)]*)\)", sblob[sid])
        if aa:
            got_pay[sid] = aa
    chk(got_pay == GOLD_PAY_AMOUNTS, f"Lune pay census drift {got_pay} (want occ18/10 sects)")
    got_gain = {}
    for sid in tables:
        aa = re.findall(r"b23_gain_lune\(([^)]*)\)", sblob[sid])
        if aa:
            got_gain[sid] = aa
    chk(got_gain == GOLD_GAIN_AMOUNTS, f"Lune gain census drift {got_gain} (want occ9/6 sects)")

    # --- Danger / notice / gated81 ---------------------------------------------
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
    chk(len(GATED_COND) == 81, "GATED_COND table != 81 (internal census bug)")
    chk(got_cond == GATED_COND, "generated gated81 cond dict drift vs GATED_COND")

    def classify(cond):
        if "b23_bow_held()" in cond:
            return "bow"
        if "b23_win_rounds" in cond or "b23_last_" in cond:
            return "outcome"
        if "b23_is_sentinel()" in cond:
            return "sentinel"
        if re.search(r"\bgold\b", cond):
            return "gold"
        if "b23_has_gm" in cond:
            return "plain"
        if any(("b23_has_" + low) in cond
               for low in ("elementalism", "astrology", "herbmastery", "bardsmanship")):
            return "newdisc"
        return "item"

    cls = {}
    for leg, cond in got_cond.items():
        cls.setdefault(classify(cond), []).append(leg)
    chk({k: len(v) for k, v in cls.items()} == {"plain": 37, "sentinel": 7,
                                                "newdisc": 5, "bow": 5, "gold": 6,
                                                "item": 12, "outcome": 9},
        f"gated category census drift {{k: len(v) for k, v in cls.items()}}")
    chk(sorted(cls["sentinel"]) == sorted(SENTINEL_LEGS), "sentinel leg census drift (want x7)")
    chk(sorted(cls["bow"]) == sorted(BOW_LEGS), "bow leg census drift (want x5)")
    chk(sorted(cls["gold"]) == sorted(GOLD_LEGS), "gold leg census drift (want x6 sect-divert)")
    chk(sorted(cls["newdisc"]) == sorted(NEWDISC_LEGS), "newdisc leg census drift (want x5 pure)")
    chk(sorted(cls["item"]) == sorted(ITEM_LEGS), "item leg census drift (want x12)")
    chk(sorted(cls["outcome"]) == sorted(OUTCOME_LEGS), "outcome leg census drift (want x9)")
    gated_terms = sorted(leg for leg in got_cond if leg[1] in NOEDGE_TERMS)
    chk(gated_terms == [(55, 36)],
        f"gated legs into no-edge terminals {gated_terms} (want only (55,36) Stone Dagger)")
    fully_gated = sorted(s for s, ch in all_choices.items()
                         if ch and all(c is not None for c, _t in ch))
    chk(fully_gated == [34, 60, 128, 266, 284],
        f"fully-gated knots {fully_gated} (want [34,60,128,266,284]: outcome partitions + sect266; divert-choice census -- tunnel-inclusive census in enrich_p4 is [32,266], different definition)")
    chk(blob.count("(Danger!)") == 0, "danger leg present (want 0: danger_choices {} lock)")
    chk("without the Sadanzo Scroll" in sblob[118],
        "sect118 notice warning print drift (notice lock {118})")
    chk(any(c is None and t == 162 for c, t in all_choices[118])
        and (118, 83) in got_cond,
        "sect118 legs drift (want ->162 ungated notice leg, ->83 Scroll-gated)")
    # Tunnel-loop gates (divert to loop knots, not sects): exact conds.
    for sid, want in sorted(TUNNEL_CONDS.items()):
        got_t = []
        for ln in sblob[sid].splitlines():
            mm = CC.search(ln)
            if mm:
                got_t.append(mm.group(1).strip())
        chk(got_t == want, f"sect{sid} tunnel conds drift {got_t} (want {want})")
    # Audit-only discharge: every positive possess-turn leg is gated
    # (source scan in decisions p6-audit); complements stay open.
    chk(all(c is None for c, t in all_choices[63] if t == 235)
        and all(c is None for c, t in all_choices[184] if t == 113),
        "Sentinel complement legs gated (want open: sects63->235, 184->113)")

    # --- Bow + confiscation + rank -----------------------------------------------
    chk(setter_census("b23_use_arrow()") == [102, 135, 278, 286, 345],
        "b23_use_arrow caller census drift (want x5 release sects)")
    chk(setter_census("b23_bow_held()") == [12, 53, 88, 157, 249],
        "bow-gate sect census drift (want 5 legs)")
    chk("b23_arrows >= 2" not in blob and "b23_arrows >= 3" not in blob,
        "multi-arrow gate present (want 0: no two-arrow sentence in B23)")
    for sid in (130, 247, 36, 162):
        chk(sblob[sid].count("~ b23_gear_confiscated = 1") == 1
            and "**Weapons, Kai Weapon, Backpack Items and Special Items confiscated (asterisk-held). Belt Pouch kept.**" in sblob[sid],
            f"sect{sid} confiscation setter/print drift")
    chk(setter_census("~ b23_gear_confiscated = 1") == [36, 130, 162, 247],
        "gear-confiscated setter census drift (want setters130/247 + terminals36/162)")
    for sid in (39, 131, 150, 211, 324):
        chk(sblob[sid].count("~ b23_gear_confiscated = 0") == 1
            and sblob[sid].count("**Confiscated equipment restored (asterisks erased).**") == 1,
            f"sect{sid} confiscation clear/retrieved print drift")
    chk(setter_census("~ b23_gear_confiscated = 0") == [39, 131, 150, 211, 324],
        "gear-confiscated clear census drift (want x5 recoveries)")
    chk("~ b23_rank_sentinel" not in blob,
        "rank_sentinel chunk setter present (want 0: rules wizard owns it)")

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
        ("~ b23_disc_quota = 6", 2),
        ("~ b23_disc_quota = 7", 1),
        ("~ b23_gwm_quota = 1", 1),
        ("~ b23_gwm_quota = 2", 2),
        ("~ b23_gwm_quota = 3", 1),
        ("Grand Weaponmastery: choose 1 weapon (Senior mastery)", 1),
        ("{1 - LIST_COUNT(b23_gwm)}", 1),
        ("LIST_COUNT(b23_gwm) >= b23_gwm_quota", 1),
        ("kit_picks >= 5", 1),
        ("choose 5 items, only two of which may be Weapons", 1),
        ("~ pack_cap = 10", 2),
        ("~ b23_arrows = 6", 2),
        ("roll_rnt() + 25", 2), ("roll_rnt() + 30", 2), ("roll_rnt() + 20", 4),
        ("function b23_curing_tick", 1),
        ("b23_curing_used >= 10", 1),
        ("-> b23_offer_laumspur ->", 2),
        ("[Use Kai-ray.]", 3),
        ("foe_end = foe_end - 15", 3),
        ("[Swallow Cowana dose.]", 1),
        ("[Use Pouch of Seota Dust.]", 1),
        ("~ b23_rank_sentinel = 1", 1),
        ("~ b23_rank_sentinel = 0", 3),
        ("~ return b23_rank_sentinel", 1),
        ('~ combat_result = "survived"', 3),
        ('{ b23_kai_weapon != "" and b23_force_unarmed == 0 and b23_gear_confiscated == 0:\n    ~ cs = cs + 5\n}', 1),
        ("{ b23_kai_named_delta != 0 and b23_force_unarmed == 0 and b23_gear_confiscated == 0:", 1),
        ("{ b23_combat_cs_mod != 0:", 1),
        ("{ b23_has_talisman_defiance == 1:", 3),  # R3: special_count + offerable pool + lose pool (reader carries extra guard terms, not this frag)
        ("[Broadsword (Weapons)]", 0),
    ]:
        chk(rules.count(frag) == want, f"rules fragment {frag!r} count {rules.count(frag)} (want {want})")
    ray_guard = ("+ { b23_is_sun_prince() == 1 and b23_has_gm(KaiSurge) == 1 and "
                 "b23_kai_ray_used == 0 and lw_end > 10 and b23_kai_immune == 0 }")
    chk(rules.count(ray_guard) == 3, "kai-ray guard fragment != 3 clones (unreachable at quotas 5/6/7)")
    _offer = rules.split("=== b23_offer_laumspur ===")[1].split("=== b23_offer_alether ===")[0]
    chk(_offer.count("{ b23_gear_confiscated == 1") == 2
        and _offer.count("{ b23_all_confiscated == 1:") == 2
        and "+ { b23_has_seota_dust == 1 and b23_gear_confiscated == 0 and b23_all_confiscated == 0 }" in _offer
        and "+ { b23_cowana > 0 and b23_gear_confiscated == 0 and b23_all_confiscated == 0 }" in _offer,
        "laumspur offer guards/choices drift (entry+loop gear x2, all x2, Seota+Cowana inert parity)")
    _ale = rules.split("=== b23_offer_alether ===")[1].split("===")[0]
    chk(_ale.count("{ b23_gear_confiscated == 1:") == 1
        and _ale.count("{ b23_all_confiscated == 1:") == 1,
        "Alether offer confiscation guards drift (want gear x1 + all x1 entry guard)")
    chk("Sommerswerd" not in blob, "chunks Sommerswerd hits present (want 0: series reset)")
    chk("~ b23_has_skarn_ska = 1" not in blob and "~ b23_has_platinum_amulet = 1" not in blob,
        "Skarn/Platinum chunk setter present (want 0: series reset)")
    chk("~ b23_allbutkai_immune = 1" not in blob and "~ b23_psychic_double = 1" not in blob
        and "~ b23_guardian_double = 1" not in blob and "~ b23_twohand_gate = 1" not in blob
        and "~ b23_ray_only = 1" not in blob and "~ b23_has_cowana = 1" not in blob,
        "inert-parity setter present in chunks (want 0)")
    chk("b23_has_cowana" not in blob, "chunk Cowana toggle present (want 0 in B23)")
    _vet = rules[rules.find("=== veteran_character ==="):rules.find("=== new_character_new ===")]
    chk("kit_picks" not in _vet and "armoury_pick" not in _vet,
        "veteran slice contains kit repick (want none: NO new kit selection)")
    chk("~ veteran_mode = 1" in _vet and _vet.count("~ b23_rank_sentinel = 1") == 1
        and _vet.count("~ b23_visited_caeno = 1") == 2,
        "veteran entry setters drift (mode/rank x1/caeno x2)")
    _new_slice = rules[rules.find("=== new_character_new ==="):]
    kit_labels = ["[Quarterstaff (Weapons)]", "[Bow (Weapons)]",
                  "[Quiver (6 Arrows, Special)]", "[Flute (Backpack)]",
                  "[Dagger (Weapons)]", "[Sword (Weapons)]", "[2 Meals]",
                  "[Rope (Backpack)]", "[Laumspur Potion (1 dose)]",
                  "[Axe (Weapons)]"]
    kit_pos = [_new_slice.find(x) for x in kit_labels]
    chk(all(p >= 0 for p in kit_pos) and kit_pos == sorted(kit_pos),
        f"kit 5-of-10 equipmnt order drift {kit_pos}")
    nvar = len(re.findall(r"^VAR ", rules, re.M))
    nb23 = len(re.findall(r"^VAR b23_", rules, re.M))
    nb23has = len(re.findall(r"^VAR b23_has_", rules, re.M))
    chk((nvar, nb23, nb23has) == (206, 204, 101), f"VAR census {nvar}/{nb23}/{nb23has} (want 206/204/101; R3 +1 vet_pouch_raw VAR)")
    _rg = rules[rules.find("=== function b23_reset_gear() ==="):rules.find("=== function b23_wiz_weapons_total() ===")]
    for v in sorted(set(re.findall(r"VAR (\w+)", rules))):
        if v.startswith("b23_") or v in ("grand_master", "retained"):
            chk((("~ %s =" % v) in _rg), f"VAR {v} not reset in reset_gear+wiz_reset+sync union")
    _clr_start = rules.find("=== function b23_clear_combat_flags() ===")
    _clr_end = rules.find("\n===", _clr_start + 10)
    _clr = rules[_clr_start:_clr_end]
    for frag in ("~ b23_psi_immune = 0", "~ b23_kai_immune = 0", "~ b23_ray_only = 0",
                 "~ b23_allbutkai_immune = 0", "~ b23_alether_active = 0",
                 "~ b23_kai_named_delta = 0", "~ b23_combat_cs_mod = 0",
                 "~ b23_cs_mod_value = 0", "~ b23_cs_mod_from_round = 0",
                 "~ b23_cs_mod_to_round = 0", "~ b23_survive_rounds = 0",
                 "~ b23_kai_ray_used = 0", "~ b23_force_unarmed = 0",
                 "~ b23_unarmed_rounds = 0", "~ b23_psychic_double = 0",
                 "~ b23_ignore_rounds = 0", "~ b23_somm_barred = 0",
                 "~ b23_twohand_gate = 0"):
        chk(frag in _clr, f"clear_combat_flags missing {frag}")
    chk(rules.count("~ b23_kai_ray_used = 0") == 5,
        "kai_ray_used resets != 5 (clear + clone entries + wiz_reset)")
    # R1: last-loss record must NOT be cleared at combat exit (sect60
    # caller reads it after return); reset at clone entries instead.
    chk("~ b23_last_lloss = 0" not in _clr and "~ b23_last_eloss = 0" not in _clr,
        "clear_combat_flags still clears last-loss (sect60 tie-only bug)")
    chk(rules.count("~ b23_last_lloss = 0") == 5 and rules.count("~ b23_last_eloss = 0") == 5,
        "last-loss resets != 5 (3 clone entries + reset_gear/wiz_reset)")

    # --- R1 review locks (tunnel one-shots / exch37 budget / farm32
    # complement gate / confiscation arrows / gaolers unarmed ----------
    for _sid, _frag in (
            (4, "b23_took_ren4 == 0"), (4, "~ b23_took_ren4 = 1"),
            (132, "b23_took_ren132 == 0"), (132, "~ b23_took_ren132 = 1"),
            (132, "b23_took_meal132 == 0"), (132, "~ b23_took_meal132 = 1"),
            (246, "b23_took_ren246 == 0"), (246, "~ b23_took_ren246 = 1"),
            (246, "b23_took_laum246 == 0"), (246, "~ b23_took_laum246 = 1"),
            (325, "b23_took_ren325 == 0"), (325, "~ b23_took_ren325 = 1"),
            (325, "b23_took_meal325 == 0"), (325, "~ b23_took_meal325 = 1"),
            (37, "b23_exch37_left = (gold - (gold % 4)) / 4"),
            (37, "b23_exch37_left > 0"), (37, "~ b23_exch37_left = b23_exch37_left - 1"),
            (32, "{ gold < 8 and b23_weapons_total() == 0 and pack_used() == 0 } [Give him what you can.]"),
            (130, "~ b23_arrows = 0"), (247, "~ b23_arrows = 0"),
            (203, "~ b23_force_unarmed = 1"), (275, "~ b23_force_unarmed = 1"),
            (171, "pack_used() + 2 <= pack_cap"),
            (259, "has_backpack == 1 and pack_used() < pack_cap"),
            (166, "{ gold >= 4 and has_backpack == 1 and pack_used() < pack_cap }")):
        chk(_frag in sblob.get(_sid, ""), f"sect{_sid} R1 lock missing {_frag!r}")
    _p5mod = _load_mod("b23_enrich_p5", HERE / "enrich_p5.py")
    for _sid, _old, _new in _p5mod.R1_RENAMES:
        chk(f"[{_new}] **{_new}**" in sblob.get(_sid, ""),
            f"sect{_sid} R1 rename label missing {_new!r}")
    chk("[Use it.]" not in blob and "[Use it (" not in blob
        and "+ [Do not.]" not in blob and "Do not possess this " not in blob
        and "[Yet to attain" not in blob,
        "R1 rename residue in chunks (unnamed/bare/possess-claim label survives)")

    # --- R2 review locks -------------------------------------------------------
    chk(setter_census("~ b23_arrows_saved = b23_arrows") == [36, 130, 162, 247],
        "arrows snapshot census drift (want confiscation setters [36,130,162,247])")
    chk(setter_census("~ b23_arrows = b23_arrows + b23_arrows_saved") == [39, 131, 150, 211, 324],
        "arrows restore census drift (want recoveries [39,131,150,211,324])")
    for _sid in (36, 130, 162, 247):
        _b = sblob[_sid]
        chk(0 <= _b.find("~ b23_arrows_saved = b23_arrows") < _b.find("~ b23_arrows = 0"),
            f"sect{_sid} arrows snapshot not before seize-zero")
    for _sid in (39, 131, 150, 211, 324):
        chk(sblob[_sid].count("~ b23_arrows_saved = 0") == 1,
            f"sect{_sid} arrows snapshot clear != 1")
    chk("+ { b23_has_tinderbox == 1 }" not in blob,
        "dead Tinderbox sell leg present (want 0: no setter exists in book)")
    _rec = "~ b23_last_lloss = lloss + kai_loss + psi_loss"
    chk(rules.count(_rec) == 3, "sect60 surge-inclusive record != 3 clones")
    _pos = 0
    for _ in range(3):
        _ri = rules.find(_rec, _pos)
        _psi = rules.rfind("{ psi_now == 1 and lw_dead == 0:", 0, _ri)
        _kai_assign = rules.rfind("~ kai_loss = b23_kai_cost", 0, _ri)
        chk(0 <= _psi < _ri and 0 <= _kai_assign < _ri,
            "sect60 record not after surge blocks (clone order drift)")
        _pos = _ri + 1
    chk("{ b23_has_talisman_defiance == 1 and b23_gear_confiscated == 0:\n    ~ cs = cs + 2\n}" in rules,
        "talisman confiscated guard drift")
    chk("{ b23_force_unarmed == 1 or b23_gear_confiscated == 1:\n    { suppress_unarmed == 0 and LIST_COUNT(weapons) > 0" in rules,
        "confiscated bare-handed -4 block drift")
    chk("LIST_COUNT(weapons) > 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0 and (b23_force_unarmed == 1 or b23_gear_confiscated == 1):\n    ~ cs = cs + 4" in rules,
        "RetWeaponmastery confiscated undo drift")
    chk(rules.count("~ gold = 200") == 2 and rules.count("{ gold > 200:") == 2
        and rules.count("{ gold < 0:") == 2,
        "Lune cap200/floor0 helper frags drift (gain+pay)")
    chk(rules.count("~ b23_last_starve = 3") == 3 and rules.count("~ meals = meals - 1") == 4,
        "require_meal starve-3/eat-1 frags drift (want x3/x4 incl reset + offer eat sites)")
    chk("~ lw_end = lw_end + 1\n~ b23_curing_used = b23_curing_used + 1" in rules,
        "curing tick +1 END/+1 used drift")
    chk("{ b23_force_unarmed == 1 or b23_gear_confiscated == 1: // R1(B23): confiscated gear = unarmed (gaolers sects203/275; sect-side force_unarmed setters also coded)\n    ~ return 0\n}\n{ b23_twohand_gate == 1:" in rules,
        "weaponmastery root guard drift (gaolers would fight armed)")
    chk("~ temp paid32c = b23_pay_lune(gold)" in sblob[32] and "**Nothing to give or pay.**" in sblob[32],
        "farm32 pay-what-you-can body drift")
    chk(sblob[314].count("(Kai-screen reduction applied)") == 2
        and "{ b23_has_gm(KaiScreen) == 1:" in sblob[314]
        and "{ b23_has_gm(KaiScreen) == 0:" in sblob[314],
        "sect314 Kai-screen conditional print drift")
    for _sid, _frag in ((113, "+ [Answer 240.] **Answer 240.** -> sect240"),
                        (113, "+ [Incorrect or cannot answer.] **Incorrect or cannot answer.** -> sect203"),
                        (178, "+ [Answer 75.] **Answer 75.** -> sect75"),
                        (178, "+ [Incorrect or cannot answer.] **Incorrect or cannot answer.** -> sect258"),
                        (306, "+ [Answer 211.] **Answer 211.** -> sect211"),
                        (306, "+ [Incorrect or cannot answer.] **Incorrect or cannot answer.** -> sect275")):
        chk(_frag in sblob[_sid], f"sect{_sid} puzzle pair {_frag!r} drift")
    _GH = "b23_has_gm(GrandHuntmastery) == 1"
    for _sid, _guards in (
            (28, (_GH,)), (40, ("b23_has_gm(GrandWeaponmastery) == 1", _GH, "b23_has_gm(Assimilance) == 1")),
            (51, (_GH + " or b23_has_elementalism == 1",)), (66, ("weapons ? Dagger",)),
            (70, (_GH, "b23_has_gm(Assimilance) == 1")), (72, ("b23_has_gm(AnimalMastery) == 1",)),
            (76, (_GH, "b23_has_rope == 1")), (100, (_GH, "b23_has_gm(Assimilance) == 1", "lw_end >= 20")),
            (102, (_GH,)), (109, (_GH,)), (114, (_GH,)),
            (119, (_GH + " or b23_has_elementalism == 1",)),
            (175, (_GH, "lw_end <= 15")), (182, (_GH,)), (197, ("weapons ? Dagger",)),
            (199, (_GH,)), (204, ("b23_has_gm(AnimalMastery) == 1", "b23_has_gm(GrandNexus) == 1")),
            (206, (_GH,)), (210, (_GH,)), (326, (_GH,))):
        for _g in _guards:
            chk(f"{{ {_g}:" in sblob[_sid], f"sect{_sid} RNT mod guard {_g!r} drift")
    chk(blob.count("~ b23_bribe_gc = 2") == 2 and blob.count("~ b23_bribe_gc = b23_bribe_gc + 1") == 2
        and blob.count("~ b23_bribe_gc = 0") == 4,
        "bribe_gc init/increment/clear census drift (want 2/2/4)")
    chk(sblob[37].count("~ b23_exch37_left = (gold - (gold % 4)) / 4") == 1
        and 0 <= sblob[37].find("~ b23_exch37_left = (gold - (gold % 4)) / 4") < sblob[37].find("- (exch37)"),
        "sect37 budget setter position/count drift (loop re-entry would re-mint)")
    for _var in ("b23_has_seal", "b23_has_ticket", "b23_has_stone_dagger", "b23_has_scroll",
                 "b23_has_rope", "b23_has_tehda_key", "b23_has_golden_horn"):
        chk(setter_census(f"~ {_var} = 1") != [],
            f"item setter missing for {_var} (its gate would be dead in real play)")
    chk("~ b23_has_flute = 1" in rules, "flute kit setter missing in rules wizard")
    chk(setter_census("~ b23_torqs = b23_torqs + 4") != [], "torqs grant setter missing in chunks")

    # --- R3 review locks -------------------------------------------------------
    def _fn_slice(fname):
        _i = rules.find("=== function %s" % fname)
        _j = rules.find("=== function", _i + 10)
        return rules[_i:_j] if _i >= 0 else ""
    _setters = set(re.findall(r"~ (b23_has_\w+) = 1", rules + blob))
    _sp_counted = set(re.findall(r"\{ (b23_has_\w+) == 1:\n    ~ sc20", _fn_slice("b23_special_count()")))
    _sp_pool = set(re.findall(r"\{ (b23_has_\w+) == 1:", _fn_slice("b23_lose_one_special()")))
    chk(not ((_setters & _sp_counted) - _sp_pool),
        "special pool incomplete: %s counted+settable but unlosable (R3 sect212 loss-evasion)" % sorted((_setters & _sp_counted) - _sp_pool))
    chk({"b23_has_tehda_key", "b23_has_ticket", "b23_has_scroll"} <= _sp_pool,
        "cap-exception Specials dropped from lose pool (tehda/ticket/scroll)")
    _pu_line = [ln for ln in _fn_slice("pack_used()").splitlines() if "return LIST_COUNT" in ln]
    _pack_vars = set(re.findall(r"\b(b23_has_\w+|b23_cowana|b23_liera)\b", _pu_line[0])) if _pu_line else set()
    _pack_pool = set(re.findall(r"\{ (b23_has_\w+|b23_cowana|b23_liera) [=>]", _fn_slice("b23_lose_one_pack_item()")))
    chk(not ((_setters & _pack_vars) - _pack_pool),
        "pack pool incomplete: %s pack_used+settable but unlosable (R3 pool-completeness)" % sorted((_setters & _pack_vars) - _pack_pool))
    _w_vars = set(re.findall(r"\b(b23_has_\w+)\b", _fn_slice("b23_weapons_total()")))
    _w_pool = set(re.findall(r"\{ (b23_has_\w+) == 1:", _fn_slice("b23_lose_one_weapon()")))
    chk(not ((_setters & _w_vars) - _w_pool),
        "weapon pool incomplete: %s counted+settable but unlosable (R3 pool-completeness)" % sorted((_setters & _w_vars) - _w_pool))
    for _j, (_var, _price) in enumerate((("b23_has_rice_wine", 8), ("b23_has_ivory_comb", 10), ("b23_has_jewelled_knife", 20), ("b23_has_silver_signet_ring", 24))):
        chk(("~ temp sg120_%d = b23_gain_lune(%d)\n    ~ %s = 0" % (_j, _price, _var)) in sblob[120],
            "sell120 leg %s gain not followed by toggle clear (re-sell mint)" % _var)
    chk("~ temp gotw32 = b23_lose_one_weapon()" in sblob[32] and "~ temp got32 = b23_lose_one_pack_item()" in sblob[32],
        "farm32 give-leg bodies drift (free crossing with item kept)")
    for _sid in (39, 131, 150, 211, 324):
        chk(0 <= sblob[_sid].find("~ b23_arrows = b23_arrows + b23_arrows_saved") < sblob[_sid].find("~ b23_arrows_saved = 0"),
            "sect%d arrows restore not before snapshot clear (R3 order lock)" % _sid)
    _pos = 0
    for _ in range(3):
        _ri = rules.find(_rec, _pos)
        _kai_a = rules.rfind("~ kai_loss = b23_kai_cost", 0, _ri)
        _psi_a = rules.rfind("~ psi_loss = 2", 0, _ri)
        chk(0 <= _kai_a < _psi_a < _ri, "sect60 clone surge-assign order drift (kai < psi < record)")
        _pos = _ri + 1
    chk("(b23_carried_gc + b23_fresh_gc) != b23_vet_pouch_raw" in rules
        and "~ b23_vet_pouch_raw = b23_carried_gc + b23_fresh_gc" in rules
        and rules.count("~ b23_vet_pouch_raw = -1") == 1,
        "vet_pouch raw-sum reprint key drift (R2 capped-total key missed above-cap carried changes)")
    chk("+ [Back] **Back** -> vet_sp_crystal\n- (vet_pack_flute)" in rules,
        "vet_pack_rope Back target drift (want vet_sp_crystal predecessor)")
    chk("{ has_sommerswerd() == 1 and b23_force_unarmed == 0 and b23_gear_confiscated == 0 and b23_somm_barred == 0:" in rules
        and "{ b23_has_skarn_ska == 1 and b23_force_unarmed == 0 and b23_gear_confiscated == 0:" in rules,
        "Sommerswerd/Skarn confiscated guard drift (R3 latent uniformity)")
    chk("and b23_psi_immune == 0 and b23_ray_only == 0 and b23_allbutkai_immune == 0:\n    ~ base = 4" in rules,
        "GM Mindblast psi_immune guard drift (R3 latent uniformity)")
    chk("{ b23_has_ticket == 1:" in sblob[153] and "~ b23_has_ticket = 0" in sblob[153]
        and setter_census("~ b23_has_ticket = 0") == [153],
        "sect153 ticket erase drift (want guard-takes-ticket single site)")
    for _frag in ("~ temp mg166 = add_meals_partial(1)", "~ b23_arrows = b23_arrows + 1",
                  "~ b23_has_rope = 1", "~ b23_has_lantern = 1", "~ b23_has_alether = 1",
                  "~ add_weapon(Quarterstaff)", "~ b23_has_bow = 1"):
        chk(_frag in sblob[166], "shop166 grant %r missing (pay without grant)" % _frag)
    _adj = {}
    for _s, _t in pairs:
        _adj.setdefault(_s, []).append(_t)
    _color = {s: 0 for s in tables}
    _cyc = []
    def _dfs(_u):
        _color[_u] = 1
        for _v in _adj.get(_u, ()):
            if _color.get(_v) == 1:
                _cyc.append((_u, _v))
            elif _color.get(_v) == 0:
                _dfs(_v)
        _color[_u] = 2
    for _s in tables:
        if _color[_s] == 0:
            _dfs(_s)
    chk(not _cyc, "sect graph cycle present %s (want DAG: single-visit gains rely on it)" % _cyc[:5])
    _clears = {39, 131, 150, 211, 324}
    _window = set()
    _stack = [130, 247]
    while _stack:
        _u = _stack.pop()
        if _u in _window or _u in _clears:
            continue
        _window.add(_u)
        _stack.extend(_adj.get(_u, ()))
    for _sid in sorted(_window):
        chk("b23_require_meal" not in sblob[_sid] and "b23_use_arrow" not in sblob[_sid] and "b23_bow_held" not in sblob[_sid],
            "sect%d inside confiscation window uses seized gear (window lock)" % _sid)

    # --- Curing wired (P3) ------------------------------------------------------------
    h0 = sum(sblob[s].count("~ end_section_healing(0)") for s in tables)
    h1 = sum(sblob[s].count("~ end_section_healing(1)") for s in tables)
    ntick = blob.count("~ b23_curing_tick(0)")
    chk((h0, h1, ntick) == (333, 17, 333), f"healing/curing census {h0}/{h1}/{ntick} (want 333/17/333)")
    for sid in tables:
        want = 1 if "~ end_section_healing(0)" in sblob[sid] else 0
        chk(sblob[sid].count("~ b23_curing_tick(0)") == want, f"sect{sid} curing tick count drift")

    # --- Media56 + frontmatter disposition ----------------------------------------------
    p4mod = _load_mod("b23_enrich_p4", HERE / "enrich_p4.py")
    chk(len(p4mod.LARGE_MAP) == 20 and len(p4mod.INSERT_MAP) == 36, "media map census drift (want 20+36=56)")
    img_lines = re.findall(r"# IMAGE: (\S+)", blob)
    chk(len(img_lines) == 56 and len(set(img_lines)) == 32,
        f"IMAGE lines {len(img_lines)}/distinct {len(set(img_lines))} (want 56/32)")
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

    # --- R5/tunnel-sweep: tunnel-return crash lock (book23) -------------------------
    # Sect knots are entered by normal divert; a bare ->-> (tunnel return)
    # in a sect-knot gather pops an empty frame stack. Exit branches now
    # fall through their "-" gather; the chunk count must stay 0.
    chk(blob.count("->->") == 0,
        f"chunk tunnel-return lines {blob.count('->->')} (want 0; R5/tunnel-sweep crash lock)")

    # --- qa_config FINAL locks --------------------------------------------------------------
    chk(qacfg["expected_combat_knots"] == 17 and qacfg["expected_combat_blocks"] == 17
        and qacfg["expected_rnt_knots"] == 40, "qa expects drift (want 17/17/40)")
    chk(qacfg["expected_combat_list"] == sorted(COMBAT_TUPLES) and qacfg["expected_rnt_list"] == RNT_ALL,
        "qa expected lists drift")
    chk(qacfg["orphan_allow"] == [], "orphan_allow drift (want [])")
    chk(qacfg["danger_choices"] == {}, "danger_choices drift (want {} P4 lock unmoved)")
    chk(qacfg["notice_texts"] == {118: "without the Sadanzo Scroll"}, "notice_texts drift (want {118} P4 lock unmoved)")
    chk(qacfg["mech_untodoed_allow"] == [] and qacfg["mech_nodigit_allow"] == [],
        "mech allows drift (want []/[])")
    chk(qacfg["readability_focus"] == [70, 170, 55, 187, 280, 132, 162, 331, 12, 174, 226, 124, 220, 35, 340, 323, 283, 48, 90, 325],
        "readability_focus drift")
    chk(qacfg["rnt_mix_skip"] == [] and qacfg["rnt_bespoke_skip"] == []
        and qacfg["rnt_unit_loop_skip"] == [],
        "rnt skips drift (want []/[]/[]: every RNT sect partitions clean)")
    chk(qacfg["directed_test"] == "directed_b23", "directed_test drift (want directed_b23)")
    chk(qacfg["montecarlo_enabled"] is True, "montecarlo_enabled drift (want True)")
    chk(qacfg["mc_expect"] == {"blocks": 17, "knots": 17, "evAllow": 0, "drain": 0,
                               "surprise": 0, "capped": 0, "r1": 0, "double": 0, "javek": 0,
                               "ally": 0, "carry": 0, "temp": 0, "breath": 0, "oneround": 0,
                               "doubleUncond": 0, "rntTrap": 0, "parry": 0, "cap2ev": 0,
                               "winbranch": 0, "thresh": 0}, "mc_expect drift")
    chk(qacfg["mc_allow_midlow"] == [10, 25, 34, 60, 83, 103, 128, 159, 203, 254, 275, 284, 301],
        "mc_allow_midlow drift (want FAILMID13 measured N2000)")
    chk(qacfg["mc_check_timeouts_zero"] is True, "mc_check_timeouts_zero drift (want True)")
    chk(qacfg["mc_check_evdead_zero"] is False and qacfg["mc_check_sword"] is False
        and qacfg["mc_dbl_rules_cond"] is False and qacfg["mc_check_shield"] is False
        and qacfg["mc_check_helm"] is False and qacfg["mc_check_waist"] is False
        and qacfg["mc_helm_cs"] == 0 and qacfg["mc_helm_end"] == 0,
        "MC held-False flags drift (want evdead/sword/dbl/shield/helm/waist False, helm 0/0)")

    seen = set(patched) | set(skipped)
    print(f"p6: patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p6: audit checks={gen} errors={len(errors)}")
    if errors:
        for e in errors:
            print("ERROR: %s" % e, file=sys.stderr)
        return 1
    print("p6: PASS all final-locks audits (gated81/combat17/RNT40/VAR206/media56)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
