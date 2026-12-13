#!/usr/bin/env python3
"""P6 final audit + evade lock for Book 19.

Re-derived for B19 (Dec 10; see decisions.log p6-*). Pattern follows
book18/tools/enrich_p6.py (B18 initial P6 at bea29f4, audited against
B18-final R1-R3 deltas and excluded from this pass), with every sect
number/stat/cond re-censused from the post-P5 generated chunks.

ONE coded patch (the last TODO):
- sect311 evade-rounds: draft already coded the call correctly
  (allow_e=1, evade_rounds=4, evaded->144, win->186 per source "You
  may evade this combat after four rounds"); P1 left a
  // TODO(evade-rounds) marker on it. P6 replaces that marker with a
  // P6: coded note. No call/divert change.

Everything else is audit-only (PATCHES holds only sect311; the pass
writes nothing else and FAILS LOUD exit 1 on any invariant break):
- Structure: 350 knots / 532 sect diverts (532 distinct) / 10
  terminals (death9 pure 89/93/158/221/222/242/269/301/303 +
  victory350 -> END). Orphans raw [1] (qa orphan_allow []).
  Generated-vs-ingest extra edges exactly the 6 P1 puzzle-answer
  diverts {18:[23],177:[130],210:[10],251:[64],252:[60],320:[23]};
  reverse ingest-only exactly the 9 dropped footnote edges
  {3:[98],10:[210],23:[18,320],60:[252],64:[251],130:[177],
  162:[98],201:[98]} (532 ingest edges after Dec 11 cross-book guard) .
  Readability splits // P2: split long x1 sects80/112/238/251/300/323.
- TODO: total recount 0 (evade-rounds was the last, sect311).
- Combat32: plain22 / temp5 (Somm+4 sects3/162/201, player sect237
  -5, sect276 -4-unless-GWM+GrandCrown) / capped3 sects75/116/340
  (1-round loss branches, R1) / win_branch2 sects217/241 (timed
  wins, R1) + duel sect304 bespoke combat_duel outside qa
  combat_call_re (32/32 census held); 0 surprise/rnt_trap/threshold.
  Psychic setters:
  psi_immune x10 except-family, kai_immune x6 all-family; all other
  combat-flag setters 0 (somm_barred/twohand/undead/psychic_double/
  kai_half/force_unarmed/double_eloss).
- Evade (item 1): source census of exact tokens \\b(evade|flee)\\b in
  maintext = primary 15 sects [93,110,117,132,166,193,199,255,261,
  264,284,291,311,320,329] (approved scope). Expanded substring
  sects 141 (enemy "evading" blows), 167 (enemy evading party),
  238 (fleece FP), 246 (enemy fleeing) are descriptive only, no
  player evade coded. Of the primary 15 only sects193/311 are
  in-combat: 193 cannot-evade allow=0 (P5-confirmed, audit only),
  311 evade-after-4-rounds (above). The other 13 are narrative /
  pre-combat choice evades (117/132/264/284 choice legs, 110
  face-vs-portcullis choice) and MUST carry no in-combat evade.
  Duel sect304 states no evade (audit only, P5). All 32 combat
  calls parsed: allow/evade_rounds == (1,4) only sect311, else (0,0).
- RNT46: silent39 (2-way bands + 3-way sects83/190/232 + 4-way
  sect120) + loud7 (single-divert 45/65/72/228/286, pre-choice
  17/284). Sect72 final lock (item 2): loud pick-as-loss stanza
  (raw pick printed before 0=10 remap, loss=pick+5, death guard,
  sole divert ->13) asserted fragment-exact (B18 sect72 analog was
  a silent 2-way RNT in its RNT_ALL list; B19 lock = expected_rnt_list
  membership + this stanza assert, no new qa_config key).
  Sect120 coverage (item 3): 4-way bands <=3/<=6/<=9 fall through
  qa_full rnt_partition by shape (handles only 1/2/3 divs) and the
  else band (>9) is mods-only-positive (GH+2 and/or rank-above-
  SunKnight) so raw 0-9 sim misses it in qa_fuzz RNT_UNIT too.
  Mechanism: qa_config rnt_mix_skip [87,120,122] (B17 [56,206] /
  B18-final [297] mods-only-top-band precedent) enrolls sect120 in
  both harnesses' explicit skip lists, and THIS pass performs the
  manual verification enumeration with mods (raw 0-9 x GH 0/+2 x
  rank-add 0..4 hits all 4 targets; raw-only hits exactly 3).
  Pre-choice loud sects17/284 (RNT is the loss amount, branches are
  player choices) fall through RNT_UNIT the same way; enrolled in
  rnt_unit_loop_skip [17,284] per B14 sect284 / B15 sect147 /
  B16 sects121/330 precedent, shapes asserted here.
- END/gold/meals: digit-loss dict exact (52 occ / 51 sids, R1 +sect265) +
  variable losses x7 loud sects; restores sect30 full-out +
  sects104/216/341 actual-delta; forced meals x5 (GH-exempt
  sects12/21/239/268/339) + gains sects27/188 (+3 partial);
  gold transactions 0 book-wide in knots (B19 dropped the whole
  B18 gold/shop/Lune-confiscation layer at P2; helpers inert).
- Danger3 exact {18:242,177:269,252:303} ungated (Danger!) legs
  (P4 locks; R1: sects75/340 became capped forced branches) +
  gated->death 0 +
  fully-gated knots 0; notice {} 0. Gated94 exact EXPECTED_COND
  (plain29 / tier-positive33 G2+SK6+SL1+ST3+GT9+GC12 / below-comp6
  / combo6 / Somm5 / item4 / weapon3 / pure-bow8; BOW1 x6 + BOW2 x2).
- Bow57 (P4 census): erases at targets 87/106/136x2/138/196/209
  (positions before roll/divert), GWM-Bow knot call x1 sect87,
  picker [Bow (RNT +5)] x2 in rules.
- Loud census exact (Took/Left/Leave/Fired/Starved/Restored/Lost
  counts+sids below).
- WIZ/Veteran/Somm final audit (item 4): rules fragments asserted
  (Grand Crown n=6 any-10/GWM8, CS31-40/END42-51 steppers+clamps,
  New 4/2, kit Broadsword-in/Quarterstaff-out of armoury_pick
  slice, Platinum Vet-only Yes step x1, pack_cap=10 x2, retained
  all-10, arrows=6 grants x2, rank helpers >=5..>=10, VAR census
  94 decl / 92 b19_ / 47 b19_has_*, GC no-auto-term in
  b19_effective_cs, tagazin reset, kika 0, laumspur tunnels x9 (R1 +duel) +
  drink +4); Somm coding (gates x5 in EXPECTED_COND, +4 temps
  sects3/162/201, barred/two-handed setters 0 in knots+rules).
- Curing (item 5): WIRED at R1 (generic_curing_pass x317, sect304
  duel excluded), healing(0) 318 knots / healing(1) 32 disjoint held.
  Supersedes the P6 dormancy disposition (p6-curing-deferred-R) per
  B18 R1 precedent (7b706aa, "superseding P3 dormancy").
- Media41: placements derived at runtime from enrich_p4
  LARGE_MAP (20 ill) + INSERT_MAP (21 small, disjoint keys) = 41
  IMAGE lines / 34 distinct PNGs present nonempty in build/full +
  cover 480x800, 0 map/action/crt/random IMAGE lines.
- qa_config final locks (item 7): expects 32/32/46 + lists,
  orphan [], danger/notice, mech allows [], readability focus,
  Directed/MC fields ENABLED at QA-GATE (after P6; this assert updated
  at QA-GATE per B18 pattern: B18 enrich_p6 asserts the final enabled
  locks exact): directed_test "b19_gm" (directed_b19 in shared
  tools/qa/qa_fuzz.py), montecarlo_enabled True with mc_expect exact
  (blocks32/knots32/evAllow1/capped3/temp5/winbranch2) + mc_allow_midlow ALLOW31 exact
  (all parsed sects harness-mid<=5 except sect141) from the QA-GATE
  N2000 probes; mc_check_timeouts_zero False at R1 (capped3 faithful timeouts tot_t=14397; QA-GATE True on tot_t=0 pre-capped),
  all other MC check flags False held, helm 0/0.
  See decisions.log qa-* entries.

Idempotent: sect311 patched once; standalone rerun patched=[]
skipped=[311], audits stable.
"""
import csv
import importlib.util
import re
import struct
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, book_paths, strip_ink_comment
from lw_ops import explicit_split_pass, todo_counts

HERE = Path(__file__).resolve().parent
BOOK19 = HERE.parent
FULL = BOOK19 / "build" / "full"
CHUNKS = book_paths(BOOK19).chunks
RULES = BOOK19 / "rules.ink"
TOOLKIT = Path(__file__).resolve().parents[2] / "engine" / "toolkit.ink"
INGEST_GRAPH = BOOK19 / "ingest_output" / "link_graph.tsv"

MARKER = "// P6:"

PATCHES = {
    311: [("str", "// TODO(evade-rounds)\n",
           "// P6: evade after 4 rounds coded (allow_e=1, evade_rounds=4"
           " per source 'after four rounds'; evaded->144, win->186)\n")],
}

DEATH_TERMS = [89, 93, 158, 221, 222, 242, 269, 301, 303]
TERMINALS = DEATH_TERMS + [350]
DANGER = {18: 242, 177: 269, 252: 303}
PUZZLE_EXTRA = {18: [23], 177: [130], 210: [10], 251: [64], 252: [60],
                320: [23]}
# Dec 11: 3/162/201:[98] dropped -- cross-book hrefs to 18dotd sect98,
# skipped by ingest local_sect_id guard (were basename FPs).
REVERSE_INGEST_ONLY = {10: [210], 23: [18, 320], 60: [252],
                       64: [251], 130: [177]}

COMBAT_PLAIN = [2, 14, 27, 44, 111, 123, 127, 141, 147, 168,
                169, 181, 188, 193, 194, 213, 265, 283, 299,
                306, 311, 322]
COMBAT_TEMP = [3, 162, 201, 237, 276]
# R3: exact plain-combat tuples (name/CS/END/allow/evade); plain22
# was membership-only before -- later tuple drift now trips p6.
COMBAT_TUPLES = {
    2: ("Ukara (chained)", 44, 45, 0, 0), 14: ("Mech-wulf", 40, 36, 0, 0),
    27: ("Rahjaz", 48, 41, 0, 0), 44: ("Mech-wulf", 44, 40, 0, 0),
    111: ("2 Cryopedeans", 38, 32, 0, 0),
    123: ("Crypt Spawn Horde", 50, 36, 0, 0),
    127: ("Mech-wulf", 50, 45, 0, 0), 141: ("Caq", 32, 20, 0, 0),
    147: ("Crypt Spawn Horde", 50, 36, 0, 0), 168: ("Kataka", 42, 40, 0, 0),
    169: ("Ukara (chained)", 44, 45, 0, 0),
    181: ("Meghanic", 48, 48, 0, 0), 188: ("Rahjaz", 48, 41, 0, 0),
    193: ("6 Avarosi", 44, 48, 0, 0), 194: ("Ekmakon", 40, 25, 0, 0),
    213: ("2 Knoarcs", 48, 41, 0, 0), 265: ("Meghanic", 48, 48, 0, 0),
    283: ("Temple Portal", 50, 50, 0, 0),
    299: ("Mech-wulf", 38, 35, 0, 0), 306: ("Rahjaz", 48, 41, 0, 0),
    311: ("Solyx", 45, 40, 1, 4), 322: ("Mech-wulf", 50, 45, 0, 0),
}
COMBAT_CAPPED = [75, 116, 340]
COMBAT_WINBRANCH = [217, 241]
COMBAT_ALL32 = sorted(COMBAT_PLAIN + COMBAT_TEMP + COMBAT_CAPPED
                      + COMBAT_WINBRANCH)
PSI_A = [2, 27, 168, 169, 181, 188, 213, 265, 306, 311]
PSI_B = [14, 44, 127, 141, 299, 322]

EVADE_PRIMARY15 = [93, 110, 117, 132, 166, 193, 199, 255, 261, 264,
                   284, 291, 311, 320, 329]
EVADE_NONCOMBAT13 = [s for s in EVADE_PRIMARY15 if s not in (193, 311)]
EVADE_PRECHOICE_LEGS = [(110, 171), (117, 91), (132, 162), (264, 214),
                        (284, 91)]

RNT_ALL = [17, 25, 26, 28, 41, 43, 45, 48, 50, 65, 69, 71, 72, 79, 83,
           87, 94, 98, 105, 114, 119, 120, 122, 139, 146, 156, 173, 176,
           184, 190, 208, 212, 214, 226, 228, 231, 232, 256, 280, 284,
           286, 294, 313, 314, 324, 329]
RNT_LOUD_SINGLE = [45, 65, 72, 228, 286]
RNT_LOUD_PRECHOICE = [17, 284]

END_LOSSES = {2: [4], 4: [4], 8: [6], 11: [4], 15: [3], 16: [5], 20: [1],
              27: [1], 33: [1], 34: [4], 36: [3], 53: [2], 54: [4],
              67: [4], 81: [1], 82: [2], 96: [3], 97: [4], 99: [3],
              102: [5], 126: [2, 4], 155: [10], 166: [1], 185: [2],
              188: [1], 197: [4], 198: [4], 205: [4], 215: [3], 218: [3],
              233: [1], 245: [4], 248: [2], 257: [4], 259: [6], 273: [2],
              278: [2], 279: [5], 281: [5], 283: [3], 291: [6], 293: [5],
              265: [3], 295: [3], 312: [5], 315: [1], 321: [8], 327: [1], 329: [4],
              332: [2], 342: [5]}
VAR_LOSS_SECTS = [17, 45, 65, 72, 228, 284, 286]

MEAL_FORCED = [12, 21, 239, 268, 339]
MEAL_GAINS = {27: 3, 188: 3}

BOW1_LEGS = [(9, 106), (17, 106), (172, 106), (51, 196), (68, 196),
             (134, 87)]
BOW2_LEGS = [(70, 136), (309, 136)]
BOW1_TERMS = ("b19_bow_held() == 1 and b19_has_quiver == 1 "
              "and b19_arrows >= 1")
BOW2_TERMS = ("b19_bow_held() == 1 and b19_has_quiver == 1 "
              "and b19_arrows >= 2")
COMBO_LEGS = [(6, 209), (62, 138), (220, 138), (257, 138), (312, 209),
              (338, 138)]
ARROW_ERASES = {87: 1, 106: 1, 136: 2, 138: 1, 196: 1, 209: 1}

EXPECTED_COND = {
    (1, 195): 'b19_has_platinum_amulet == 1',
    (6, 209): 'b19_bow_held() == 1 and b19_has_quiver == 1 and b19_arrows >= 1 and b19_has_gm(MagiMagic) == 1 and b19_is_sun_lord() == 1',
    (9, 81): 'b19_has_gm(MagiMagic) == 1 and b19_is_grand_thane() == 1',
    (9, 106): 'b19_bow_held() == 1 and b19_has_quiver == 1 and b19_arrows >= 1',
    (9, 319): 'b19_has_gm(KaiAlchemy) == 1',
    (17, 81): 'b19_has_gm(MagiMagic) == 1 and b19_is_grand_thane() == 1',
    (17, 106): 'b19_bow_held() == 1 and b19_has_quiver == 1 and b19_arrows >= 1',
    (17, 319): 'b19_has_gm(KaiAlchemy) == 1',
    (36, 152): 'b19_has_gm(KaiAlchemy) == 1 and b19_is_sun_knight() == 1',
    (36, 270): 'b19_has_gm(KaiAlchemy) == 1 and b19_is_sun_knight() == 0',
    (37, 118): 'has_sommerswerd() == 1',
    (37, 233): 'b19_has_gm(KaiAlchemy) == 1',
    (37, 187): 'b19_has_gm(GrandWeaponmastery) == 1 and b19_is_sun_lord() == 1 and (weapons ? Sword or weapons ? Broadsword or weapons ? Axe or weapons ? Dagger)',
    (40, 280): 'b19_has_gm(KaiScreen) == 1 and b19_is_grand_crown() == 1',
    (47, 152): 'b19_has_gm(KaiAlchemy) == 1 and b19_is_sun_knight() == 1',
    (47, 270): 'b19_has_gm(KaiAlchemy) == 1 and b19_is_sun_knight() == 0',
    (51, 196): 'b19_bow_held() == 1 and b19_has_quiver == 1 and b19_arrows >= 1',
    (51, 43): 'b19_has_gm(GrandNexus) == 1 and b19_is_grand_crown() == 1',
    (52, 172): 'b19_has_gm(GrandPathsmanship) == 1 and b19_is_sun_thane() == 1',
    (55, 234): 'b19_has_gm(MagiMagic) == 1 and b19_is_grand_thane() == 1',
    (61, 293): 'b19_has_gm(KaiAlchemy) == 1',
    (62, 138): 'b19_bow_held() == 1 and b19_has_quiver == 1 and b19_arrows >= 1 and b19_has_gm(MagiMagic) == 1 and b19_is_guardian() == 1',
    (62, 26): 'b19_has_gm(KaiAlchemy) == 1 and b19_is_grand_crown() == 1',
    (63, 39): 'b19_has_gm(KaiAlchemy) == 1',
    (68, 196): 'b19_bow_held() == 1 and b19_has_quiver == 1 and b19_arrows >= 1',
    (68, 43): 'b19_has_gm(GrandNexus) == 1 and b19_is_grand_crown() == 1',
    (70, 277): 'b19_has_gm(KaiAlchemy) == 1',
    (70, 219): 'b19_has_gm(MagiMagic) == 1',
    (70, 136): 'b19_bow_held() == 1 and b19_has_quiver == 1 and b19_arrows >= 2',
    (82, 288): 'b19_has_naphtha_bomb == 1',
    (90, 246): 'b19_has_gm(GrandPathsmanship) == 1 and b19_is_grand_crown() == 1',
    (95, 159): 'b19_has_iron_disc == 1',
    (100, 341): 'has_sommerswerd() == 1',
    (101, 51): 'b19_has_gm(Telegnosis) == 1',
    (103, 332): '(weapons ? Sword or weapons ? Broadsword or weapons ? Axe or weapons ? Dagger or special ? Sommerswerd or b19_has_helshezag == 1 or b19_has_vashna == 1)',
    (103, 279): 'b19_has_gm(KaiAlchemy) == 1',
    (103, 57): 'b19_has_gm(MagiMagic) == 1',
    (107, 139): 'b19_has_gm(AnimalMastery) == 1',
    (108, 152): 'b19_has_gm(KaiAlchemy) == 1 and b19_is_sun_knight() == 1',
    (108, 270): 'b19_has_gm(KaiAlchemy) == 1 and b19_is_sun_knight() == 0',
    (109, 181): 'b19_has_gm(KaiScreen) == 1',
    (112, 183): 'b19_has_gm(KaiScreen) == 1',
    (121, 292): 'b19_has_gm(KaiAlchemy) == 1',
    (128, 61): 'b19_has_gm(AnimalMastery) == 1 and b19_is_grand_crown() == 1',
    (128, 208): 'b19_has_gm(AnimalMastery) == 1 and b19_is_grand_crown() == 0',
    (131, 290): 'b19_has_gm(KaiAlchemy) == 1 and b19_is_grand_crown() == 1',
    (134, 87): 'b19_bow_held() == 1 and b19_has_quiver == 1 and b19_arrows >= 1',
    (134, 14): 'b19_has_gm(KaiAlchemy) == 1',
    (135, 178): 'b19_has_gm(AnimalMastery) == 1',
    (144, 332): '(weapons ? Sword or weapons ? Broadsword or weapons ? Axe or weapons ? Dagger or special ? Sommerswerd or b19_has_helshezag == 1 or b19_has_vashna == 1)',
    (144, 279): 'b19_has_gm(KaiAlchemy) == 1',
    (144, 57): 'b19_has_gm(MagiMagic) == 1',
    (145, 194): 'b19_has_gm(KaiAlchemy) == 1 and b19_is_sun_thane() == 1',
    (150, 122): 'b19_has_gm(KaiScreen) == 1',
    (153, 58): 'b19_has_gm(KaiAlchemy) == 1',
    (153, 113): 'b19_has_gm(MagiMagic) == 1',
    (153, 176): 'b19_has_gm(Assimilance) == 1 and b19_is_sun_lord() == 1',
    (153, 212): 'b19_has_gm(GrandHuntmastery) == 1 and b19_is_sun_thane() == 1',
    (165, 234): 'b19_has_gm(MagiMagic) == 1 and b19_is_grand_thane() == 1',
    (171, 272): 'b19_has_gm(KaiAlchemy) == 1 and b19_is_sun_knight() == 1',
    (172, 81): 'b19_has_gm(MagiMagic) == 1 and b19_is_grand_thane() == 1',
    (172, 106): 'b19_bow_held() == 1 and b19_has_quiver == 1 and b19_arrows >= 1',
    (172, 319): 'b19_has_gm(KaiAlchemy) == 1',
    (175, 234): 'b19_has_gm(MagiMagic) == 1 and b19_is_grand_thane() == 1',
    (179, 198): 'b19_has_gm(KaiAlchemy) == 1',
    (199, 261): 'b19_has_iron_disc == 1',
    (200, 229): 'b19_has_gm(GrandNexus) == 1 and b19_is_grand_thane() == 1',
    (218, 76): 'b19_has_gm(Deliverance) == 1 and b19_is_sun_knight() == 1',
    (220, 138): 'b19_bow_held() == 1 and b19_has_quiver == 1 and b19_arrows >= 1 and b19_has_gm(MagiMagic) == 1 and b19_is_guardian() == 1',
    (220, 26): 'b19_has_gm(KaiAlchemy) == 1 and b19_is_grand_crown() == 1',
    (225, 184): 'b19_has_gm(KaiScreen) == 1 and b19_is_grand_crown() == 1',
    (235, 164): 'b19_has_gm(KaiAlchemy) == 1',
    (243, 73): 'b19_has_gm(Telegnosis) == 1 and b19_is_grand_thane() == 1',
    (257, 138): 'b19_bow_held() == 1 and b19_has_quiver == 1 and b19_arrows >= 1 and b19_has_gm(MagiMagic) == 1 and b19_is_guardian() == 1',
    (257, 26): 'b19_has_gm(KaiAlchemy) == 1 and b19_is_grand_crown() == 1',
    (258, 68): 'b19_has_gm(GrandPathsmanship) == 1 and b19_has_gm(GrandHuntmastery) == 1',
    (262, 94): 'b19_has_gm(Assimilance) == 1 and b19_is_guardian() == 1',
    (272, 94): 'b19_has_gm(Assimilance) == 1 and b19_is_guardian() == 1',
    (275, 66): 'b19_has_gm(KaiAlchemy) == 1',
    (282, 3): 'has_sommerswerd() == 1',
    (309, 277): 'b19_has_gm(KaiAlchemy) == 1',
    (309, 219): 'b19_has_gm(MagiMagic) == 1',
    (309, 136): 'b19_bow_held() == 1 and b19_has_quiver == 1 and b19_arrows >= 2',
    (312, 209): 'b19_bow_held() == 1 and b19_has_quiver == 1 and b19_arrows >= 1 and b19_has_gm(MagiMagic) == 1 and b19_is_sun_lord() == 1',
    (317, 152): 'b19_has_gm(KaiAlchemy) == 1 and b19_is_sun_knight() == 1',
    (317, 270): 'b19_has_gm(KaiAlchemy) == 1 and b19_is_sun_knight() == 0',
    (318, 28): 'has_sommerswerd() == 1',
    (326, 234): 'b19_has_gm(MagiMagic) == 1 and b19_is_grand_thane() == 1',
    (334, 329): 'b19_has_gm(KaiAlchemy) == 1 and b19_is_grand_crown() == 1',
    (334, 146): 'b19_has_gm(KaiAlchemy) == 1 and b19_is_grand_crown() == 0',
    (337, 256): 'b19_has_gm(Telegnosis) == 1',
    (338, 138): 'b19_bow_held() == 1 and b19_has_quiver == 1 and b19_arrows >= 1 and b19_has_gm(MagiMagic) == 1 and b19_is_guardian() == 1',
    (338, 26): 'b19_has_gm(KaiAlchemy) == 1 and b19_is_grand_crown() == 1',
    (343, 132): 'has_sommerswerd() == 1',
}

LOUD_COUNTS = {"**Took": (18, [5, 27, 90, 99, 129, 149, 154, 159, 182,
                              188, 206, 249, 271, 274, 333, 345]),
               "**Left": (24, [5, 99, 129, 149, 154, 159, 249, 271, 274,
                               333, 345]),
               "[Leave": (19, [5, 27, 90, 99, 115, 129, 149, 154, 159,
                               182, 188, 206, 249, 271, 274, 333, 345]),
               "**Fired": (7, [87, 106, 136, 138, 196, 209]),
               "**Starved": (5, [12, 21, 239, 268, 339]),
               "**Restored": (4, [30, 104, 216, 341]),
               "**Lost ": (73, [2, 4, 8, 11, 15, 16, 17, 20, 27, 33, 34,  # R3: +6 Vet pool prints at sect321 (sids unchanged)
                                36, 45, 53, 54, 65, 67, 72, 81, 82, 96, 97,
                                99, 102, 126, 155, 166, 185, 188, 197, 198,
                                205, 215, 218, 228, 233, 245, 248, 257, 259,
                                265, 273, 278, 279, 281, 283, 284, 286, 291,
                                293, 295, 312, 315, 321, 327, 329, 332, 342]),
               "**Lost {": (7, [17, 45, 65, 72, 228, 284, 286]),
               "Lost {": (12, [12, 17, 21, 45, 65, 72, 228, 239, 268, 284,
                               286, 339]),
               "You pick": (9, [17, 45, 65, 72, 115, 177, 228, 284, 286])}

VAR_HAS_EXPECTED = sorted([
    "b19_has_black_clasp", "b19_has_blanket", "b19_has_boar_whip",
    "b19_has_bow", "b19_has_breastplate", "b19_has_bronze_disc",
    "b19_has_coil_rope", "b19_has_crystal_tiara", "b19_has_dessi",
    "b19_has_flask_of_aquas", "b19_has_gold_cup", "b19_has_green_gem",
    "b19_has_hammer", "b19_has_helmet", "b19_has_helshezag",
    "b19_has_iron_disc", "b19_has_iron_key", "b19_has_jewelled_mace",
    "b19_has_kagonite", "b19_has_korlinium", "b19_has_lantern",
    "b19_has_map_palmyrion", "b19_has_matho_potion", "b19_has_military_pass",
    "b19_has_mirror", "b19_has_naphtha_bomb", "b19_has_oede",
    "b19_has_onyx_key", "b19_has_platinum_amulet", "b19_has_platinum_ingot",
    "b19_has_power_spike", "b19_has_quiver", "b19_has_rope",
    "b19_has_ruby_ring", "b19_has_sabito", "b19_has_silver_bow",
    "b19_has_silver_bracers", "b19_has_silver_seal", "b19_has_small_sack",
    "b19_has_spyglass", "b19_has_stone_bowl", "b19_has_sun_crystal",
    "b19_has_talisman_of_ishir", "b19_has_tinderbox", "b19_has_tobacco",
    "b19_has_vashna", "b19_has_wolfs_bane_amulet"])

RETAINED_ALL10 = ("(RetWeaponmastery, RetAnimalControl, RetCuring, "
                  "RetInvisibility, RetHuntmastery, RetPathsmanship, "
                  "RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)")


def sdivs(stripped):
    return [int(x) for x in re.findall(r"->\s*sect(\d+)", stripped)]


def gated_nav(sblob):
    """Same-line gated sect choice legs (all 94 B19 gated legs)."""
    out = []
    for sid, v in sorted(sblob.items()):
        for ln in v.splitlines():
            s = ln.strip()
            if not s.startswith("+ {"):
                continue
            m = re.search(r"->\s*sect(\d+)", s)
            if not m:
                continue
            cm = re.match(r"\+\s*\{\s*(.*)\}\s*\[", s)
            cond = " ".join(cm.group(1).split()) if cm else ""
            out.append((sid, int(m.group(1)), cond))
    return out


def jpeg_dims(path):
    """(w, h) from JPEG SOF marker via stdlib only, else None."""
    try:
        data = path.read_bytes()
    except OSError:
        return None
    if len(data) < 4 or data[:2] != b"\xff\xd8":
        return None
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack_from(">HH", data, i + 5)
            return (w, h)
        if marker == 0xDA:
            break
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        seglen = struct.unpack_from(">H", data, i + 2)[0]
        if seglen < 2:
            return None
        i += 2 + seglen
    return None


def main():
    errors = []
    gen = 0
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P6 marker (bug)",
                              draft_hint="run draft.py --book 19 first (then enrich_p1..p5)")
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
    toolkit = read_text(TOOLKIT) if TOOLKIT.exists() else ""
    blob = "\n".join(sblob.values())
    spec = importlib.util.spec_from_file_location("b19_qa_config",
                                                  BOOK19 / "qa_config.py")
    qa = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(qa)
    qacfg = qa.QA
    counts = todo_counts(FULL, CHUNKS)

    def chk(cond, msg):
        nonlocal gen
        gen += 1
        if not cond:
            errors.append(msg)

    # --- sect311 patch landed / idempotent skip -------------------------
    chk(311 in patched or 311 in skipped,
        "sect311 P6 patch neither applied nor skipped (missing from chunks?)")
    chk(tables[311].count("// P6:") == 1,
        "sect311 // P6: marker count !=1")

    # --- Structure -------------------------------------------------------
    chk(sorted(tables) == list(range(1, 351)), "knots != 1..350")
    div_total = sum(len(sdivs(v)) for v in sblob.values())
    chk(div_total == 532, f"sect diverts {div_total} (want 532)")
    edges = {(sid, t) for sid, v in sblob.items() for t in sdivs(v)}
    chk(len(edges) == 532, f"distinct sect edges {len(edges)} (want 532)")
    terminals = sorted(sid for sid, v in sblob.items() if not sdivs(v))
    chk(terminals == TERMINALS, f"terminals {terminals} (want {TERMINALS})")
    for sid in DEATH_TERMS:
        k = sblob.get(sid, "")
        chk(bool(re.search(r"->\s*game_over", k)) and not sdivs(k)
            and not [ln for ln in k.splitlines() if ln.strip().startswith("+")],
            f"sect{sid} death terminal not pure (want game_over only)")
    k350 = sblob.get(350, "")
    chk(bool(re.search(r"->\s*END\b", k350)) and not sdivs(k350)
        and "game_over" not in k350,
        "sect350 victory terminal drift (want -> END only)")
    incoming = {}
    for sid, v in sblob.items():
        for tgt in sdivs(v):
            incoming.setdefault(tgt, set()).add(sid)
    orphans = sorted(set(tables) - set(incoming))
    chk(orphans == [1], f"orphans {orphans} (want [1] raw start only)")
    chk(qacfg.get("orphan_allow") == [],
        "qa orphan_allow drift (want [] held)")
    for _sid in (80, 112, 238, 251, 300, 323):
        chk(tables.get(_sid, "").count("// P2: split long") == 1,
            f"sect{_sid} P2 split marker drift (want x1)")
    if not INGEST_GRAPH.exists():
        errors.append("ingest link_graph.tsv missing (run ingest first)")
    else:
        raw = {}
        with INGEST_GRAPH.open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh, delimiter="\t"):
                try:
                    raw.setdefault(int(row["from"]), set()).add(int(row["to"]))
                except (KeyError, ValueError):
                    continue
        chk(sum(len(v) for v in raw.values()) == 532,
            "ingest edges !=532 (want 532; Dec 11 cross-book guard dropped 3x sect98 FPs)")
        extra = {}
        for sid, v in sblob.items():
            ex = sorted(set(sdivs(v)) - raw.get(sid, set()))
            if ex:
                extra[sid] = ex
        chk(extra == PUZZLE_EXTRA,
            f"generated-extra edges {extra} (want P1 puzzle x6)")
        reverse = {}
        for sid, tgts in raw.items():
            miss = sorted(tgts - set(sdivs(sblob.get(sid, ""))))
            if miss:
                reverse[sid] = miss
        chk(reverse == REVERSE_INGEST_ONLY,
            f"ingest-only reverse edges {reverse} (want {REVERSE_INGEST_ONLY})")

    # --- TODO recount 0 --------------------------------------------------
    chk(counts.get("evade-rounds", 0) == 0,
        f"TODO evade-rounds remaining {counts.get('evade-rounds', 0)} (want 0)")
    chk(sum(counts.values()) == 0,
        f"TODO total {sum(counts.values())} {counts} (want 0)")

    # --- Combat32 partition + evade audit (item 1) -----------------------
    def find_all(pat):
        out = []
        for sid, v in sorted(sblob.items()):
            out.extend([sid] * len(re.findall(pat, v)))
        return out
    chk(find_all(r"->\s*combat\(") == COMBAT_PLAIN, "combat plain22 set drift")
    chk(find_all(r"->\s*combat_temp\(") == COMBAT_TEMP,
        "combat temp5 set drift")
    chk(find_all(r"->\s*combat_duel\(") == [304], "combat_duel set drift")
    chk(find_all(r"->\s*combat_capped\(") == COMBAT_CAPPED
        and find_all(r"->\s*combat_win_branch\(") == COMBAT_WINBRANCH
        and find_all(r"combat_threshold\(|combat_surprise\(|combat_rnt_trap\(") == [],
        "capped3/win_branch2/threshold0 set drift (R1)")
    chk('-> combat_capped("Golasyx", 49, 45, 0, 0, 0, 1)' in sblob[75]
        and '-> combat_capped("Golasyx", 49, 45, 0, 0, 0, 1)' in sblob[340]
        and '-> combat_capped("Golasyx", 49, 45, 0, 0, 0, 1)' in sblob[116]
        and "{ b19_capped_lw_loss > b19_capped_foe_loss:" in sblob[75]
        and "-> sect221" in sblob[75] and "-> sect163" in sblob[75]
        and "-> sect38" in sblob[116] and "-> sect192" in sblob[116]
        and "-> sect163" in sblob[340] and "-> sect221" in sblob[340]
        and "+ [" not in sblob[75].split("combat_result")[-1],
        "capped sects75/116/340 call/branch drift (R1)")
    chk('-> combat_win_branch("Bangrol", 34, 30, 0, 3, 0, 0)' in sblob[217]
        and '-> combat_win_branch("Bangrol", 34, 30, 0, 2, 0, 0)' in sblob[241]
        and '- combat_result == "win":' in sblob[217]
        and "-> sect142" in sblob[217] and "-> sect19" in sblob[217]
        and "-> sect142" in sblob[241] and "-> sect19" in sblob[241],
        "win_branch sects217/241 call/branch drift (R1)")
    chk("~ b19_ignore_rounds = 2" in sblob[194],
        "sect194 ignore-rounds-2 setter drift (R1)")
    chk("{ loss17 < 0:" in sblob[17] and "{loss17 > 0:" in sblob[17],
        "sect17 loss clamp drift (R1)")
    call_re = re.compile(r'->\s*combat(?:_temp)?\("[^"]*",\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),')
    evaded, bad_calls = [], []
    for sid, v in sorted(sblob.items()):
        for m in call_re.finditer(v):
            if (m.group(1), m.group(2)) == ("1", "4"):
                evaded.append(sid)
            elif (m.group(1), m.group(2)) != ("0", "0"):
                bad_calls.append((sid, m.group(1), m.group(2)))
    chk(evaded == [311],
        f"in-combat evade sects {evaded} (want [311] allow1/evade_rounds4)")
    chk(bad_calls == [], f"combat calls with other allow/evade args {bad_calls}")
    chk('-> combat("Solyx", 45, 40, 1, 4, 0)' in sblob[311],
        "sect311 evade call drift (want Solyx 45/40 allow1 ev4)")
    chk('- combat_result == "evaded":' in sblob[311]
        and "-> sect144" in sblob[311] and "-> sect186" in sblob[311]
        and "TODO(evade-rounds)" not in tables[311],
        "sect311 evaded->144 / win->186 / TODO-clear drift")
    chk('-> combat("6 Avarosi", 44, 48, 0, 0, 0)' in sblob[193]
        and sdivs(sblob[193]) == [325],
        "sect193 cannot-evade drift (want allow0, sole win->325)")
    got_tuples = {}
    for sid, v in sorted(sblob.items()):
        for m in re.finditer(r'-> combat\("([^"]+)",\s*(\d+),\s*(\d+),'
                             r'\s*(\d+),\s*(\d+),', v):
            got_tuples[sid] = (m.group(1), int(m.group(2)), int(m.group(3)),
                               int(m.group(4)), int(m.group(5)))
    chk(got_tuples == COMBAT_TUPLES,
        f"plain combat tuple census drift (R3 exact tuples)")
    for sid in EVADE_NONCOMBAT13:
        chk("-> combat" not in sblob[sid],
            f"sect{sid} primary-evade noncombat sect carries a combat call")
    for sid, tgt in EVADE_PRECHOICE_LEGS:
        chk(tgt in sdivs(sblob[sid]),
            f"sect{sid} pre-combat evade leg ->{tgt} missing")
    for sid in (167, 238, 246):
        chk("-> combat" not in sblob[sid],
            f"sect{sid} expanded-evade descriptive sect carries a combat call")
    chk("evaded" not in sblob[304]
        and '-> combat_duel("Wolf\'s Bane (duel)", wb_end, 0, 10)' in sblob[304]
        and "{ b19_has_bronze_disc == 1:" in sblob[304]
        and sdivs(sblob[304]) == [151]
        and "end_section_healing(1)" not in sblob[304],
        "sect304 duel no-evade / shape drift (want duel->151 only, heal0 only)")
    chk(re.search(qacfg.get("combat_call_re", ""), '-> combat_duel("x", wb_end, 0, 10)') is None,
        "qa combat_call_re now matches combat_duel (32 census would drift)")
    # Temp / Somm fragments (item 4 coding side).
    chk('-> combat_temp("Ekmakon", 40, 25, 0, 0, 0, -5, 99)' in sblob[237],
        "sect237 temp -5 call drift")
    chk("{ b19_has_gm(GrandWeaponmastery) == 0 or b19_is_grand_crown() == 0:"
        in sblob[276] and "~ delta276 = -4" in sblob[276]
        and "delta276, 99" in sblob[276],
        "sect276 temp -4-unless-GWM+GC guard drift")
    for sid, dv, call in (
            (3, "delta3", '-> combat_temp("Crypt Spawn Horde", 55, 40, 0, 0, 0, delta3, 99)'),
            (162, "delta162", '-> combat_temp("2 Cryopedeans", 38, 32, 0, 0, 0, delta162, 99)'),
            (201, "delta201", '-> combat_temp("Cryopedeans", 45, 40, 0, 0, 0, delta201, 99)')):
        chk("{ has_sommerswerd() == 1:\n    ~ %s = 4\n}" % dv in sblob[sid]
            and call in sblob[sid],
            f"sect{sid} Somm +4 temp guard/call drift")
    for frag, want in (("b19_psi_immune = 1", PSI_A),
                       ("b19_kai_immune = 1", PSI_B),
                       ("b19_somm_barred = 1", []),
                       ("b19_twohand_gate = 1", []),
                       ("b19_undead_double = 1", []),
                       ("b19_psychic_double = 1", []),
                       ("b19_kai_half = 1", []),
                       ("b19_force_unarmed = 1", []),
                       ("double_eloss = 1", [])):
        got = sorted(sid for sid, v in sblob.items() if frag in v)
        chk(got == want, f"setter census {frag}: {got} (want {want})")
    chk("b19_somm_barred = 1" not in rules
        and "b19_twohand_gate = 1" not in rules,
        "rules carries a somm_barred/twohand setter (want readers only, 0)")

    # --- RNT46 + sect72 lock + sect120 coverage (items 2-3) --------------
    chk(sorted(sid for sid, v in sblob.items() if "roll_rnt()" in v) == RNT_ALL,
        "RNT roll knot set drift (want 46)")
    for sid in RNT_LOUD_SINGLE + RNT_LOUD_PRECHOICE:
        k = sblob[sid]
        chk("**You pick {pick%d}.**" % sid in k
            and "~ lw_end = lw_end - loss%d" % sid in k
            and "{lw_dead:" in k and "-> game_over" in k,
            f"sect{sid} loud loss stanza drift")
    for sid, add in ((45, 5), (72, 5), (286, 2)):
        k = sblob[sid]
        chk(k.index("**You pick") < k.index("{ pick%d == 0:" % sid)
            < k.index("~ temp loss%d = pick%d + %d" % (sid, sid, add)),
            f"sect{sid} raw-pick print before 0=10 remap drift")
    chk("~ temp loss65 = 2" in sblob[65] and "{ pick65 >= 5:" in sblob[65]
        and "~ loss65 = 4" in sblob[65], "sect65 loud band drift")
    chk("~ temp loss228 = 1" in sblob[228] and "{ pick228 >= 5:" in sblob[228]
        and "~ loss228 = 2" in sblob[228], "sect228 loud band drift")
    chk("{ b19_has_gm(GrandNexus) == 1:" in sblob[17]
        and "~ pick17 = pick17 - 2" in sblob[17]
        and sdivs(sblob[17]) == [81, 106, 319, 20],
        "sect17 pre-choice loud (GN-2 then choices) drift")
    chk(sdivs(sblob[284]) == [141, 91], "sect284 pre-choice loud legs drift")
    # sect72 final lock: fragment order + sole divert.
    k72 = sblob[72]
    order72 = ["**You pick {pick72}.**", "{ pick72 == 0:",
               "~ temp loss72 = pick72 + 5", "~ lw_end = lw_end - loss72",
               "~ check_death()", "**Lost {loss72} END."]
    pos72 = [k72.find(x) for x in order72]
    chk(all(p >= 0 for p in pos72) and pos72 == sorted(pos72)
        and "{lw_dead:" in k72 and sdivs(k72) == [13],
        "sect72 stanza order/guard/divert drift (want pick->remap->loss5->deduct->deathguard->print, ->13 only)")
    # sect120: bands + mods fragments + with-mods enumeration.
    k120 = sblob[120]
    chk("- roll <= 3:" in k120 and "-> sect222" in k120
        and "- roll <= 6:" in k120 and "-> sect321" in k120
        and "- roll <= 9:" in k120 and "-> sect205" in k120
        and "- else:" in k120 and "-> sect59" in k120
        and "{ b19_has_gm(GrandHuntmastery) == 1:" in k120
        and "~ roll = roll + 2" in k120
        and "~ temp gc120 = b19_gm_count()" in k120
        and "{ gc120 > 6:" in k120 and "~ roll = roll + gc120 - 6" in k120,
        "sect120 4-way bands/mods fragments drift")
    raw_only, with_mods = set(), set()
    for raw in range(10):
        for gh, rankadd in ((0, 0), (2, 0), (0, 4), (2, 4)):
            v = raw + gh + rankadd
            tgt = 222 if v <= 3 else 321 if v <= 6 else 205 if v <= 9 else 59
            with_mods.add(tgt)
            if gh == 0 and rankadd == 0:
                raw_only.add(tgt)
    chk(raw_only == {222, 321, 205} and with_mods == {222, 321, 205, 59},
        f"sect120 enumeration drift raw={sorted(raw_only)} mods={sorted(with_mods)}")
    chk(qacfg.get("rnt_mix_skip") == [87, 120, 122]
        and qacfg.get("rnt_unit_loop_skip") == [17, 284]
        and qacfg.get("rnt_bespoke_skip") == [],
        "rnt skips drift (want mix[87,120,122]/loop[17,284]/bespoke[])")
    # R3 locks: sect122 rank cap, rank-mod sects, sect69 bladed set,
    # sect321 pool completeness, BOW2 labels, sect304 delta print.
    k122 = sblob[122]
    chk("~ temp gc122 = b19_gm_count()" in k122
        and "{ gc122 > 5:" in k122 and "~ roll = roll + gc122 - 5" in k122
        and "{ gc122 > 10:" in k122 and "~ roll = roll - gc122 + 10" in k122
        and "- roll <= 3:" in k122 and "-> sect16" in k122
        and "- roll <= 9:" in k122 and "-> sect96" in k122
        and "-> sect315" in k122,
        "sect122 rank-cap/bands drift (R3: +1/level above Grand "
        "Guardian, cap +5; bands <=3->16 <=9->96 else->315)")
    for sid in (139, 176, 208, 212):
        chk("~ temp gc%d = b19_gm_count()" % sid in sblob[sid]
            and "{ gc%d > 5:" % sid in sblob[sid]
            and "~ roll = roll + gc%d - 5" % sid in sblob[sid],
            f"sect{sid} rank-above-Guardian mod drift (R3 lock)")
    chk("weapons ? Sword or weapons ? Broadsword or weapons ? Axe "
        "or weapons ? Dagger" in sblob[69],
        "sect69 bladed set drift (R3 lock: sect37 enumeration)")
    chk(all(("Lost %s (Special)." % lab) in sblob[321] for lab in (
        "Black Clasp", "Gold Cup", "Ruby Ring", "Bronze Disc", "Iron Disc",
        "Wolf's Bane's Amulet", "Platinum Amulet", "Quiver",
        "Korlinium Scabbard", "Dagger of Vashna", "Helshezag",
        "Silver Bracers", "Jewelled Mace", "Kagonite Chainmail")),
        "sect321 Special-pool labels drift (R3: pool incl. 6 Vet toggles)")
    chk("[Fire your Bow (2 Arrows).]" in sblob[70]
        and "[Fire your Bow (2 Arrows).]" in sblob[309],
        "sects70/309 BOW2 label drift (R3: names 2-Arrows cost)")
    chk("~ temp wb_before = wb_end" in sblob[304]
        and "foe END -{wb_before - wb_end}" in sblob[304],
        "sect304 Bronze Disc actual-delta print drift (R3)")

    # --- END losses / restores / meals / gold ----------------------------
    got_losses = {}
    for sid, v in sblob.items():
        amts = [int(x) for x in re.findall(r"lw_end\s*=\s*lw_end\s*-\s*(\d+)", v)]
        if amts:
            got_losses[sid] = amts
    chk(got_losses == END_LOSSES,
        f"END-loss digit dict drift (want {END_LOSSES}, got {got_losses})")
    varloss = sorted(sid for sid, v in sblob.items()
                     if re.search(r"lw_end\s*=\s*lw_end\s*-\s*loss\d+", v))
    _unpaired = []
    for _sid, _ns in sorted(END_LOSSES.items()):
        _k = sblob[_sid]
        for _n in _ns:
            _i = _k.find("~ lw_end = lw_end - %d" % _n)
            if _i < 0 or ("**Lost %d ENDURANCE." % _n) not in _k[_i:]:
                _unpaired.append((_sid, _n))
    chk(_unpaired == [],
        f"digit-loss sites without survivor Lost print {_unpaired} (want []: every digit loss paired with survivor print, R1)")
    chk(varloss == VAR_LOSS_SECTS,
        f"variable-loss sects {varloss} (want {VAR_LOSS_SECTS})")
    chk("~ lw_end = lw_end_max" in sblob[30] and "**Restored" in sblob[30],
        "sect30 full-restore drift")
    chk("~ lw_end = lw_end + 4" in sblob[104] and "**Restored" in sblob[104]
        and "~ lw_end = lw_end + 8" in sblob[216]
        and "**Restored" in sblob[216],
        "sects104/216 actual-delta restore drift")
    chk("{ has_sommerswerd() == 1 and lw_dead == 0:\n    ~ lw_end = lw_end + 3\n}" in sblob[341]
        and "**Restored" in sblob[341],
        "sect341 Somm-conditional +3 restore drift")
    # R2: sect154 wielded-proxy pool (Bow class incl. Silver Bow +
    # BoneSword Armory token), sect304 wb_end clamp, label fixes x4.
    chk("~ b19_has_silver_bow = 0" in sblob[154]
        and "**Silver Bow destroyed.**" in sblob[154]
        and "weapons ? BoneSword" in sblob[154]
        and "**BoneSword destroyed." in sblob[154],
        "sect154 wielded-proxy pool drift (want Silver Bow + BoneSword blocks, R2)")
    chk("wb_end < 0" in sblob[304] and "~ wb_end = 0" in sblob[304],
        "sect304 wb_end clamp drift (want >=0 clamp before print, R2)")
    chk("Do not possess both Grand Pathsmanship and Grand Huntmastery, or decline both." in sblob[258]
        and "Do not possess Kai-alchemy or choose not to use it again." in sblob[179]
        and "No Kai-alchemy/Magi-magic, Assimilance or Grand Huntmastery at rank, or decline all." in sblob[153]
        and "No Sommerswerd/Kai-alchemy/Grand Weaponmastery (Sun Lord+, bladed), or decline all." in sblob[37]
        and "Lack both Grand" not in blob and "Do not use Kai-alchemy again." not in blob,
        "R2 label corrections drift (sects37/153/179/258)")
    chk(find_all(r"b19_require_meal") == MEAL_FORCED,
        "require_meal knot set drift (want forced x5)")
    for sid, n in sorted(MEAL_GAINS.items()):
        chk(f"add_meals_partial({n})" in sblob[sid],
            f"sect{sid} meal gain drift (want +{n})")
    chk(blob.count("add_gold(") == 0 and blob.count("b19_pay_gold") == 0,
        "gold transactions found in knots (want 0; B19 p2-gold)")

    # --- Danger / gated94 census -----------------------------------------
    gated = gated_nav(sblob)
    got_cond = {(s, t): c for s, t, c in gated}
    chk(qacfg.get("danger_choices") == DANGER,
        "qa danger_choices drift (want P4 locks)")
    chk(qacfg.get("notice_texts") == {}, "qa notice_texts drift (want {})")
    chk(len(gated) == 94 and got_cond == EXPECTED_COND,
        f"gated94 census drift (n={len(gated)}, want exact EXPECTED_COND)")
    for sid, tgt in DANGER.items():
        line_ok = any(ln.strip().startswith("+ [") and f"-> sect{tgt}" in ln
                      and "(Danger!)" in ln
                      for ln in sblob[sid].splitlines())
        chk((sid, tgt) not in got_cond and line_ok,
            f"sect{sid} danger leg {tgt} drift (want ungated (Danger!) leg)")
    chk([(s, t) for s, t, _c in gated if t in DEATH_TERMS] == [],
        "gated legs to pure-death terminals found (want 0)")
    choice_knots = {}
    for sid, v in sblob.items():
        legs = [ln for ln in v.splitlines()
                if ln.strip().startswith("+") and re.search(r"->\s*sect\d+", ln)]
        if legs:
            choice_knots[sid] = legs
    fully_gated = [sid for sid, legs in choice_knots.items()
                   if all(ln.strip().startswith("+ {") for ln in legs)]
    chk(fully_gated == [], f"fully-gated knots {fully_gated} (want 0)")
    chk("(Notice" not in blob and "Notice!" not in blob,
        "notice label found in knots (want 0 coded)")

    # --- Bow legs / erases ------------------------------------------------
    for leg in BOW1_LEGS:
        chk(got_cond.get(leg) == BOW1_TERMS, f"BOW1 leg {leg} drift")
    for leg in BOW2_LEGS:
        chk(got_cond.get(leg) == BOW2_TERMS, f"BOW2 leg {leg} drift")
    for leg in COMBO_LEGS:
        chk((leg in got_cond and BOW1_TERMS in got_cond[leg]
             and "b19_has_gm(MagiMagic) == 1" in got_cond[leg]),
            f"combo bow leg {leg} drift")
    for sid, n in sorted(ARROW_ERASES.items()):
        chk(sblob[sid].count("b19_use_arrow") == n,
            f"sect{sid} arrow erase count drift (want x{n})")
    chk(sblob[87].index("b19_use_arrow") < sblob[87].index("roll_rnt()"),
        "sect87 erase-before-roll drift")
    for sid in (106, 136, 138, 196, 209):
        chk(sblob[sid].rindex("b19_use_arrow") < sblob[sid].index("-> sect"),
            f"sect{sid} erase-before-divert drift")
    chk(blob.count("b19_gwm_bow()") == 1 and "b19_gwm_bow()" in sblob[87],
        "GWM-Bow knot call sites drift (want x1 sect87)")
    chk(rules.count("[Bow (RNT +5)]") == 2 and rules.count("[Bow (RNT +3)]") == 0,
        "picker Bow RNT labels drift (want +5 x2, +3 x0)")

    # --- Loud census -------------------------------------------------------
    for pat, (occ, sids) in sorted(LOUD_COUNTS.items()):
        got_occ = sum(v.count(pat) for v in sblob.values())
        got_sids = [s for s, v in sorted(sblob.items()) if pat in v]
        chk(got_occ == occ and got_sids == sids,
            f"loud {pat!r} drift occ={got_occ} sids={got_sids} (want {occ}/{sids})")

    # --- WIZ / Veteran / VAR / curing / laumspur (item 4) -----------------
    chk("VAR pack_cap = 8" in toolkit and rules.count("pack_cap = 10") == 2,
        "pack_cap drift (want toolkit default 8 + rules =10 x2)")
    chk(rules.count("roll_rnt() + 25") == 2 and rules.count("roll_rnt() + 30") == 2
        and rules.count("roll_rnt() + 20") == 3,
        "creation roll ranges drift (want +25/+30 x2ea, +20 x3)")
    vet_i = rules.find("=== veteran_character")
    vet_seg = rules[vet_i:rules.find("- (vet_gold)", vet_i)] if vet_i >= 0 else ""
    chk("~ lw_cs = 31" in vet_seg and "~ lw_end_max = 42" in vet_seg
        and "~ lw_end = 42" in vet_seg,
        "veteran stepper init drift (want CS31 / END42)")
    chk(rules.count("lw_cs < 31") == 4 and rules.count("lw_cs > 40") == 4
        and rules.count("lw_end_max < 42") == 4
        and rules.count("lw_end_max > 51") == 4,
        "veteran stepper clamp counts drift (want CS31-40/END42-51 x4ea)")
    chk(rules.count("LIST_COUNT(grand_master) >= 10") == 2
        and rules.count("choose 10 Grand Master") == 1
        and rules.count("LIST_COUNT(b19_gwm) >= 8") == 1
        and rules.count("choose 8 weapons") == 1
        and rules.count("Choose 4 Grand Master") == 1
        and rules.count("LIST_COUNT(b19_gwm) >= 2") == 1
        and rules.count("choose 2 weapons") == 1,
        "wizard quotas drift (want Vet 10/8 + New 4/2)")
    for fn, n in (("guardian", 5), ("sun_knight", 6), ("sun_lord", 7),
                  ("sun_thane", 8), ("grand_thane", 9), ("grand_crown", 10)):
        chk(("=== function b19_is_%s() ===" % fn) in rules
            and ("LIST_COUNT(grand_master) >= %d:" % n) in rules,
            f"rank helper b19_is_{fn} >={n} drift")
    chk(("VAR retained = " + RETAINED_ALL10) in rules,
        "retained all-10 form drift")
    arm_i = rules.find("- (armoury_pick)")
    arm_seg = rules[arm_i:rules.find("- (armoury_done)", arm_i)] if arm_i >= 0 else ""
    chk("Broadsword" in arm_seg and "Quarterstaff" not in arm_seg
        and "kit_picks >= 4" in arm_seg and "choose exactly 4 of 9" in arm_seg,
        "armoury_pick slice drift (want Broadsword-in/Quarterstaff-out, 4-of-9)")
    chk(rules.count("[Yes Platinum Amulet]") == 1
        and rules.find("[Yes Platinum Amulet]") > vet_i
        and rules.count("~ b19_has_platinum_amulet = 1") == 1,
        "Platinum Amulet Vet-only step drift (want x1 Yes, veteran slice only)")
    chk(rules.count("b19_arrows = 6") == 2,
        "quiver arrows=6 grants drift (want x2 New+Vet)")
    eff_i = rules.find("=== function b19_effective_cs")
    eff_seg = rules[eff_i:rules.find("\n=== ", eff_i)] if eff_i >= 0 else ""
    chk(eff_i >= 0 and "grand_crown" not in eff_seg,
        "Grand Crown auto-term found in b19_effective_cs (want gates-only)")
    chk(rules.count("b19_tagazin_margin = 0") == 2 and "tagazin" not in blob,
        "tagazin reset drift (want rules x2, knots 0)")
    chk("kika" not in rules.lower(), "kika found in rules (want absent)")
    chk(rules.count("-> b19_offer_laumspur ->") == 9,
        "laumspur offer tunnels drift (want x9 incl. 3 duel exits, R1)")
    drink_i = rules.find("=== function drink_b19_laumspur() ===")
    chk(drink_i >= 0 and "~ lw_end = lw_end + 4" in rules[drink_i:drink_i + 600],
        "laumspur drink +4 form drift")
    chk("=== function b19_curing_tick(" in rules,
        "b19_curing_tick fn missing from rules")
    declared = re.findall(r"^VAR\s+(\w+)\s*=", rules, re.M)
    chk(len(declared) == 94
        and sum(1 for v in declared if v.startswith("b19_")) == 92
        and sorted(v for v in declared if not v.startswith("b19_"))
        == ["grand_master", "retained"],
        f"VAR census drift (want 94 decl / 92 b19_ / grand_master+retained)")
    chk(sorted(v for v in declared if v.startswith("b19_has_"))
        == VAR_HAS_EXPECTED,
        "b19_has_* VAR list drift (want exact 47)")
    heal0 = [s for s, v in sorted(sblob.items()) if "end_section_healing(0)" in v]
    heal1 = [s for s, v in sorted(sblob.items()) if "end_section_healing(1)" in v]
    chk(blob.count("~ b19_curing_tick(0)") == 317 and len(heal0) == 318
        and len(heal1) == 32 and not (set(heal0) & set(heal1))
        and "b19_curing_tick" not in sblob[304]
        and "end_section_healing(0)" in sblob[304],
        f"curing/healing census drift (want tick317 excl sect304, heal0=318/heal1=32 disjoint; "
        f"got tick={blob.count('~ b19_curing_tick(0)')} heal0={len(heal0)} heal1={len(heal1)})")

    # --- Media41 (runtime maps from enrich_p4) ----------------------------
    spec4 = importlib.util.spec_from_file_location(
        "b19_enrich_p4", BOOK19 / "tools" / "enrich_p4.py")
    p4 = importlib.util.module_from_spec(spec4)
    spec4.loader.exec_module(p4)
    large, insert = p4.LARGE_MAP, p4.INSERT_MAP
    chk(len(large) == 20 and len(insert) == 21
        and not (set(large.values()) & set(insert)),
        "enrich_p4 media map sizes/disjoint drift (want 20 ill + 21 small)")
    for ill, sid in sorted(large.items()):
        chk(f"# IMAGE: ill{ill}.png" in tables[sid],
            f"sect{sid} ill{ill} placement drift")
    for sid, (fname, _k, _kind) in sorted(insert.items()):
        chk(f"# IMAGE: {fname}" in tables[sid],
            f"sect{sid} small placement {fname} drift")
    images = re.findall(r"# IMAGE: (\S+)", blob)
    distinct = sorted(set(images))
    chk(len(images) == 41 and len(distinct) == 34,
        f"IMAGE census drift occ={len(images)} distinct={len(distinct)} (want 41/34)")
    chk(all(re.fullmatch(r"(ill\d+|small\d+)\.png", f) for f in distinct),
        f"unexpected IMAGE files {distinct} (want ill/small only)")
    for f in distinct:
        p = FULL / f
        chk(p.exists() and p.stat().st_size > 0,
            f"media file {f} missing/empty in build/full")
    chk(jpeg_dims(FULL / "cover.jpg") == (480, 800),
        "cover.jpg dims drift (want 480x800)")

    # --- R5/tunnel-sweep: tunnel-return crash lock ----------------------
    # Section knots are entered by normal divert; a bare ->-> (tunnel
    # return) in a weave branch pops an empty frame stack and crashes
    # inkcpp_cl at runtime (B21 R2/B29 R5 class). Exit branches now
    # fall through their "-" gather. Legit tunnels live in rules.ink,
    # never in section chunks (book19 R5/tunnel-sweep).
    chk(blob.count("->->") == 0,
        f"chunk tunnel-return lines {blob.count('->->')} (want 0; R5/tunnel-sweep book19 lock)")

    # --- qa_config final locks (item 7) -----------------------------------
    chk(qacfg.get("expected_combat_knots") == 32
        and qacfg.get("expected_combat_blocks") == 32
        and qacfg.get("expected_rnt_knots") == 46
        and qacfg.get("expected_combat_list") == COMBAT_ALL32
        and qacfg.get("expected_rnt_list") == RNT_ALL,
        "qa expects drift (want 32/32/46 + lists exact)")
    chk(qacfg.get("mech_untodoed_allow") == []
        and qacfg.get("mech_nodigit_allow") == []
        and qacfg.get("readability_focus") == [80, 112, 238, 251, 300, 323]
        and qacfg.get("healing_overlap_skip") == [],
        "qa mech/readability/healing locks drift")
    chk(qacfg.get("montecarlo_enabled") is True,
        "MC enabled drift (want True at QA-GATE)")
    chk(qacfg.get("mc_expect") == {"blocks": 32, "knots": 32, "evAllow": 1,
        "drain": 0, "surprise": 0, "capped": 3, "r1": 0, "double": 0,
        "javek": 0, "ally": 0, "carry": 0, "temp": 5, "breath": 0,
        "oneround": 0, "doubleUncond": 0, "rntTrap": 0, "parry": 0,
        "cap2ev": 0, "winbranch": 2, "thresh": 0},
        "mc_expect drift (want exact QA-GATE locks)")
    chk(qacfg.get("mc_allow_midlow") == [2, 3, 14, 27, 44, 75, 111, 116, 123,
        127, 147, 162, 168, 169, 181, 188, 193, 194, 201, 213, 217, 237, 241,
        265, 276, 283, 299, 306, 311, 322, 340],
        "mc_allow_midlow drift (want ALLOW31 QA-GATE locks)")
    chk(qacfg.get("mc_check_timeouts_zero") is False
        and qacfg.get("mc_check_evdead_zero") is False
        and qacfg.get("mc_check_sword") is False
        and qacfg.get("mc_dbl_rules_cond") is False
        and qacfg.get("mc_check_shield") is False
        and qacfg.get("mc_check_helm") is False
        and qacfg.get("mc_helm_cs") == 0
        and qacfg.get("mc_helm_end") == 0
        and qacfg.get("mc_check_waist") is False,
        "MC check flags drift (want timeouts False capped3 tot_t=14397 R1, all other checks False held)")
    chk(qacfg.get("directed_test") == "b19_gm",
        "directed_test drift (want b19_gm at QA-GATE)")

    print(f"P6 audit: {gen} checks, patched={patched} skipped={skipped}, "
          f"TODO={sum(counts.values())} evade-primary15={EVADE_PRIMARY15}")
    if errors:
        for e in errors:
            print(f"FAIL {e}", file=sys.stderr)
        print(f"P6 FAIL ({len(errors)} invariant breaks)")
        return 1
    print("P6 PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
