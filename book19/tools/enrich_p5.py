#!/usr/bin/env python3
"""P5 formal discipline-gate audit + deferred combat mechanics for Book 19
(idempotent).

Re-derived for B19 from B19 source maintext/footnotes (Dec 10; see
decisions.log p5-*). Mirrors B18 enrich_p5 (formal gate audit; B17
enrich_p5 pattern) for the gate census, B18 P1 for the combat-temp /
psi-immune setter shapes and B18 R3 for the final b18_bonus_psychic
semantics; every sect number/stat/target/GM pairing below is
B19-censused, never copied from B18. Visibility-only gates with open
declinable fallbacks kept in every knot; labels captured by regex,
never copied (renames touch only generic labels on legs gated here).
0 diverts changed by the gate ops.

Formal census (source choice-paragraph scan over all 350 sects incl.
anchor text, cross-checked against the generated leg graph; every
generated sect leg classified exactly once, 532 generated = 526
source legs + 6 P1 puzzle-answer extras):
- gated sect-choice legs post-P5: 94 = plain-discipline 29 (9 P2-kept
  + 20 new incl. dual GP+GH sect258) + discipline+rank tier-positive
  33 (Guardian 2 / SunKnight 6 / SunLord 1 / SunThane 3 / GrandThane 9
  / GrandCrown 12; 3 P2-kept + 30 new) + tier-below complements 6
  (below-SunKnight 4 / below-GrandCrown 2, all new) + combo bow 6
  (all new) + Sommerswerd possession 5 (all new) + item possession 4
  (P2-kept) + bladed-weapon 3 (P2-kept) + pure bow 8 (P4-kept:
  BOW1 x6 + BOW2 x2); price 0, rank-only 0.
- ruled-open choice legs: history 5 (sects35/78/160/298->182 +
  sect151->263) + danger locks 3 (sects18/177/252, P4 locks,
  ungated-coded) = 8. (R1: sects75/340 danger legs became capped
  forced branches coded at P1.)
- plain-open choice legs 145.
- plain diverts 285: forced single-leg knots 188 + coded-branch
  (RNT bands / combat tunnels / capped+win_branch branches) 97 in
  47 knots.
  94 + 8 + 145 + 188 + 97 = 532.

Grand Crown improved tier (frontmatter imprvdsc GC section; gates-only
per approved ruling, B16-B18 improved-tier precedent): "Grand Crown"
occurs in exactly 13 source sects [40,51,62,68,90,128,131,220,225,
257,276,334,338] (14 occurrences, sect334 x2). 12 are choice gates
(sect90 P2-coded GP+GC kept; 11 new here) and sect276 is the temp-CS
exception leg (item 3 below). Tier amounts are NOT coded as combat or
stat bonuses (bare-handed +3CS, predator-image, clear-growth, aura
mask/falsify, Power Word, Teleport/See Illusion mentions all stay
narrative prose at their target sects -- Teleport/See Illusion target
sects 26/290/329, aura targets 184/280, clear-growth target 246,
predator-image target 61, Power Word target 43; frontmatter states no
amounts for battle effects). Sect276 temp exception interplay is
coded in the TEMP ops below (GWM+GrandCrown = no -4).

Psychic immunity, TWO families coded distinctly (approved; B18 R3
semantics replicated in the pre-existing b19_bonus_psychic helper):
- family (a) "except Kai-surge/Kai-blast" x10 [2,27,168,169,181,188,
  213,265,306,311] -> ~ b19_psi_immune = 1: Kai-surge toggle +8 and GM
  Kai-blast +4 stay UNBLOCKED (their branches never test psi_immune),
  retained Psi-surge blocked (psi_active) and retained Mindblast +2
  blocked (branch tests psi_immune) -- B18 R3 retained.
- family (b) "immune to all psychic" x6 [14,44,127,141,299,322] ->
  ~ b19_kai_immune = 1: Kai-surge blocked (kai_active tests kai_immune),
  GM Kai-blast +4 blocked (branch tests kai_immune), Psi-surge blocked
  (psi_active), Mindblast +2 blocked (branch tests both flags).
Deliverance (+20 heal self) is unaffected by either flag, per B18
precedent (it is not a psychic attack bonus in bonus_psychic).

Temp CS mods (combat_temp whole-fight form, B18 P1 precedent):
sect237 -5 for the duration of the fight (oxygen); sect276 -4 for the
duration unless Grand Weaponmastery AND Grand Crown (conditional
delta276, B18 sect39/253 conditional-delta shape).

Sommerswerd (approved: code +4 despite tentative footnote): sects
3/162/201 +4 whole-fight via conditional delta + combat_temp
(B18 sect98/344 shape, stacks toolkit +8). Possession gates: sect37
->118 (P2 left open) + arrival sect100->341 + sects282/318/343 crossed
in the audit sweep (all 5 source Somm choice legs). sect341 +3
restore stays possession-conditional (P2/P3). No two-handed penalty
anywhere (0 setters asserted; no source section states one -- Sun
Knight improved GWM one-hand rule is narrative only here).

Duel sect304 (bespoke, no precedent in B1-B18 for a stated-ratio duel
with dynamic enemy END): coded minimally via a new combat_duel clone
in rules.ink (combat_threshold forced-stop shape + combat_temp delta
shape): foe END starts at current lw_end minus 4 if Bronze Disc held
(sect-side wb_end), duel ratio = effective CS - 4 - base lw_cs (the
-4 takes account of bonuses, which still apply via effective CS),
forced stop at foe END <= 10 -> sect151. combat_duel is deliberately
outside qa_config combat_call_re: sect304 has no p.combat block in
source, so the P1 32/32 census locks hold. LOUD judgment logged in
decisions.log p5-duel. (R1: laumspur tunnels added at duel exits,
see r1-duel-laumspur; ratio judgment kept.)

Combo bow legs (P4 left code-open; erases at targets 138/209 already
arrival-coded at P4): sects6/312->209 (Bow+Magi+SunLord) and
sects62/220/257/338->138 (Bow+Magi+Kai Grand Guardian [= Guardian
>=5]) gated BOW1-strict + MagiMagic + rank. Discipline siblings at
the pure hubs coded from source: 17/172 (Magi+GrandThane->81,
KaiAlchemy->319), 51/68 (GrandNexus+GrandCrown->43, GC census),
70/309 (KaiAlchemy->277, MagiMagic->219).

Non-TODO gate audit (item 7, bounded sweep): every source choice
paragraph over all 350 sects was scanned for condition wording
("If you possess/have a Bow/wish to use..." positives; negatives are
complements). Positive legs == gated set exactly (94, fail-loud
source scan below). The sweep found, beyond the named GC/combo/Somm
lists: plain KA legs sects61/63/121/153/179/235/275, TE sects101/337,
KS sects109/150, AM sect135, MM sect153, dual GP+GH sect258, tier
legs sects36/47/52/108/145/153/165/171/175/200/218/243/262/272/317/
326 and below-rank complements sects36/47/108/128/317/334 -- all coded
here. Ruled open with reasons: history positives x5 (+ complements),
danger locks x3 at final (R1: sects75/340 capped branches), and every plain-open complement (do-not-possess /
choose-not / yet-to-attain-without-discipline) stays the open
fallback. Rank-only legs 0, END-band choice legs 0, mind-discipline
choice legs 0 (fail-loud scans below).

Sect193 cannot-evade CONFIRM (item 8, confirm-only): source states
the fight must be finished with no evade; generated call already
allow_e=0 with sole win exit ->325. Verified + comment updated here;
no general evade pass (P6 owns evade audits).

Section numbers and Ink code templates only. Emitted Ink uses bare
**bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P5:` skip explicit ops.
Fails loudly (exit 1) if missing.
"""
import html
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK19 = HERE.parent
FULL = BOOK19 / "build" / "full"
CHUNKS = book_paths(BOOK19).chunks
RULES = BOOK19 / "rules.ink"

MARKER = "// P5:"

BOW1 = "b19_bow_held() == 1 and b19_has_quiver == 1 and b19_arrows >= 1"
BOW2 = "b19_bow_held() == 1 and b19_has_quiver == 1 and b19_arrows >= 2"


def _gm(d):
    return "b19_has_gm(%s) == 1" % d


AM = _gm("AnimalMastery")
KS = _gm("KaiScreen")
TE = _gm("Telegnosis")
GP = _gm("GrandPathsmanship")
KA = _gm("KaiAlchemy")
MM = _gm("MagiMagic")
KSU = _gm("KaiSurge")
DEL = _gm("Deliverance")
ASS = _gm("Assimilance")
GH = _gm("GrandHuntmastery")
GN = _gm("GrandNexus")
GWM = _gm("GrandWeaponmastery")
GUARD = "b19_is_guardian() == 1"
SK = "b19_is_sun_knight() == 1"
SL = "b19_is_sun_lord() == 1"
ST = "b19_is_sun_thane() == 1"
GT = "b19_is_grand_thane() == 1"
GC = "b19_is_grand_crown() == 1"
SOMM = "has_sommerswerd() == 1"

# Gate legs formalized at P5: (sid, target, condition, kind).
# kind: gm / gm-dual / gm-guardian / gm-sunknight / gm-sunlord /
# gm-sunthane / gm-grandthane / gm-grandcrown / gm-below-sunknight /
# gm-below-grandcrown / somm / combo-sunlord / combo-guardian.
LEGS = [
    # combo bow legs (item 6): BOW1-strict + MagiMagic + rank.
    (6, 209, BOW1 + " and " + MM + " and " + SL, "combo-sunlord"),
    (62, 138, BOW1 + " and " + MM + " and " + GUARD, "combo-guardian"),
    (220, 138, BOW1 + " and " + MM + " and " + GUARD, "combo-guardian"),
    (257, 138, BOW1 + " and " + MM + " and " + GUARD, "combo-guardian"),
    (312, 209, BOW1 + " and " + MM + " and " + SL, "combo-sunlord"),
    (338, 138, BOW1 + " and " + MM + " and " + GUARD, "combo-guardian"),
    # Grand Crown tier choice gates (item 1; sect90 pre-coded at P2).
    (40, 280, KS + " and " + GC, "gm-grandcrown"),
    (51, 43, GN + " and " + GC, "gm-grandcrown"),
    (62, 26, KA + " and " + GC, "gm-grandcrown"),
    (68, 43, GN + " and " + GC, "gm-grandcrown"),
    (128, 61, AM + " and " + GC, "gm-grandcrown"),
    (131, 290, KA + " and " + GC, "gm-grandcrown"),
    (220, 26, KA + " and " + GC, "gm-grandcrown"),
    (225, 184, KS + " and " + GC, "gm-grandcrown"),
    (257, 26, KA + " and " + GC, "gm-grandcrown"),
    (334, 329, KA + " and " + GC, "gm-grandcrown"),
    (338, 26, KA + " and " + GC, "gm-grandcrown"),
    # Sommerswerd possession gates (item 4).
    (37, 118, SOMM, "somm"),
    (100, 341, SOMM, "somm"),
    (282, 3, SOMM, "somm"),
    (318, 28, SOMM, "somm"),
    (343, 132, SOMM, "somm"),
    # Plain discipline gates (audit sweep incl. pure-hub siblings).
    (17, 319, KA, "gm"),
    (61, 293, KA, "gm"),
    (63, 39, KA, "gm"),
    (70, 219, MM, "gm"),
    (70, 277, KA, "gm"),
    (101, 51, TE, "gm"),
    (109, 181, KS, "gm"),
    (121, 292, KA, "gm"),
    (135, 178, AM, "gm"),
    (150, 122, KS, "gm"),
    (153, 58, KA, "gm"),
    (153, 113, MM, "gm"),
    (172, 319, KA, "gm"),
    (179, 198, KA, "gm"),
    (235, 164, KA, "gm"),
    (275, 66, KA, "gm"),
    (309, 219, MM, "gm"),
    (309, 277, KA, "gm"),
    (337, 256, TE, "gm"),
    # Dual-discipline gate (single possess-both sentence, sect258).
    (258, 68, GP + " and " + GH, "gm-dual"),
    # Discipline+rank tier gates (audit sweep incl. pure-hub siblings).
    (17, 81, MM + " and " + GT, "gm-grandthane"),
    (36, 152, KA + " and " + SK, "gm-sunknight"),
    (47, 152, KA + " and " + SK, "gm-sunknight"),
    (52, 172, GP + " and " + ST, "gm-sunthane"),
    (108, 152, KA + " and " + SK, "gm-sunknight"),
    (145, 194, KA + " and " + ST, "gm-sunthane"),
    (153, 176, ASS + " and " + SL, "gm-sunlord"),
    (153, 212, GH + " and " + ST, "gm-sunthane"),
    (165, 234, MM + " and " + GT, "gm-grandthane"),
    (171, 272, KA + " and " + SK, "gm-sunknight"),
    (172, 81, MM + " and " + GT, "gm-grandthane"),
    (175, 234, MM + " and " + GT, "gm-grandthane"),
    (200, 229, GN + " and " + GT, "gm-grandthane"),
    (218, 76, DEL + " and " + SK, "gm-sunknight"),
    (243, 73, TE + " and " + GT, "gm-grandthane"),
    (262, 94, ASS + " and " + GUARD, "gm-guardian"),
    (272, 94, ASS + " and " + GUARD, "gm-guardian"),
    (317, 152, KA + " and " + SK, "gm-sunknight"),
    (326, 234, MM + " and " + GT, "gm-grandthane"),
    # Below-rank complements (discipline held, rank not yet attained).
    (36, 270, KA + " and b19_is_sun_knight() == 0", "gm-below-sunknight"),
    (47, 270, KA + " and b19_is_sun_knight() == 0", "gm-below-sunknight"),
    (108, 270, KA + " and b19_is_sun_knight() == 0", "gm-below-sunknight"),
    (128, 208, AM + " and b19_is_grand_crown() == 0", "gm-below-grandcrown"),
    (317, 270, KA + " and b19_is_sun_knight() == 0", "gm-below-sunknight"),
    (334, 146, KA + " and b19_is_grand_crown() == 0", "gm-below-grandcrown"),
]

# Generic/anaphoric draft labels on legs gated here -> named labels
# (applied before the regex gate ops capture the label; B18 P5 pattern).
RENAMES = [
    (17, "Use your skill).", "Use Magi-magic (Grand Thane or higher).", 81),
    (17, "Use it (2).", "Use Kai-alchemy.", 319),
    (51, "Use your mastery).", "Use Grand Nexus (Grand Crown).", 43),
    (62, "Use it).", "Use Kai-alchemy (Grand Crown).", 26),
    (68, "Use your mastery).", "Use Grand Nexus (Grand Crown).", 43),
    (70, "Use it.", "Use Kai-alchemy.", 277),
    (70, "Use it (2).", "Use Magi-magic.", 219),
    (153, "Use it.", "Use Kai-alchemy.", 58),
    (153, "Use it (2).", "Use Magi-magic.", 113),
    (153, "Use this Discipline).", "Use Assimilance (Sun Lord or higher).", 176),
    (153, "Use this Discipline) (2).", "Use Grand Huntmastery (Sun Thane or higher).", 212),
    (172, "Use your skill).", "Use Magi-magic (Grand Thane or higher).", 81),
    (172, "Use it (2).", "Use Kai-alchemy.", 319),
    (220, "Use it).", "Use Kai-alchemy (Grand Crown).", 26),
    (257, "Use it).", "Use Kai-alchemy (Grand Crown).", 26),
    (275, "Use it.", "Use Kai-alchemy.", 66),
    (309, "Use it.", "Use Kai-alchemy.", 277),
    (309, "Use it (2).", "Use Magi-magic.", 219),
    (338, "Use it).", "Use Kai-alchemy (Grand Crown).", 26),
]

# R1 label-honesty sweep (audit vs gated94 conditions): complements of
# P5 gates named (discipline/rank/bow terms + decline clause), generic
# positives named, rank positives gain "or higher" where gated >=tier.
# P2-gated legs' renames live in enrich_p2 RENAMES (updated in place).
# R2: sects153/179/258 targets corrected rename-on-rename (sect258
# De Morgan complement; sect179 possess-or-decline; sect153 cap-lump
# naming all 4 routes).
R1_RENAMES = [
    (36, "Do not possess this Grand Master Discipline.", "Do not possess Kai-alchemy or choose not to use it.", 232),
    (47, "Do not possess this Grand Master Discipline.", "Do not possess Kai-alchemy or choose not to use it.", 232),
    (108, "Do not possess this Grand Master Discipline.", "Do not possess Kai-alchemy or choose not to use it.", 232),
    (317, "Do not possess this Grand Master Discipline.", "Do not possess Kai-alchemy or choose not to use it.", 232),
    (61, "Do not possess this skill.", "Do not possess Kai-alchemy or choose not to use it.", 326),
    (63, "Do not possess this Grand Master Discipline.", "Do not possess Kai-alchemy or choose not to use it.", 349),
    (235, "Do not possess this Grand Master Discipline.", "Do not possess Kai-alchemy or choose not to use it.", 48),
    (101, "Do not possess this Grand Master Discipline.", "Do not possess Telegnosis or choose not to use it.", 258),
    (109, "Do not possess this Grand Master Discipline.", "Do not possess Kai-screen or choose not to use it.", 265),
    (150, "Do not possess this Discipline.", "Do not possess Kai-screen or choose not to use it.", 45),
    (100, "Do not possess this Special Item.", "Do not possess the Sommerswerd or choose not to use it.", 153),
    (282, "Do not possess this Special Item.", "Do not possess the Sommerswerd or choose not to use it.", 123),
    (318, "Do not possess this Special Item.", "Do not possess the Sommerswerd or choose not to use it.", 167),
    (343, "Do not possess this Special Item.", "Do not possess the Sommerswerd or choose not to use it.", 147),
    (128, "Do not possess Animal Mastery.", "Do not possess Animal Mastery or choose not to use it.", 110),
    (6, "Yet to attain the rank of Sun Lord.", "No Bow shot, Magi-magic as a Sun Lord or higher, or decline it.", 156),
    (312, "This skill, or if you have yet to attain the rank of Sun Lord.", "No Bow shot, Magi-magic as a Sun Lord or higher, or decline it.", 156),
    (40, "Yet to attain this level of Kai Mastery.", "Do not possess Kai-screen as a Grand Crown, or choose not to use it.", 98),
    (225, "Yet to attain this level of Kai Mastery.", "Do not possess Kai-screen as a Grand Crown, or choose not to use it.", 105),
    (51, "Yet to attain this higher level of Kai Mastery.", "No Bow shot, or Grand Nexus as Grand Crown, or decline.", 114),
    (68, "Yet to attain this higher level of Kai Mastery, or if you do not wish to use any.", "No Bow shot, or Grand Nexus as Grand Crown, or decline.", 114),
    (52, "Yet to attain this level of Kai Mastery.", "Do not possess Grand Pathsmanship as a Sun Thane or higher, or decline it.", 17),
    (62, "Yet to attain the required levels of Kai Mastery.", "No Bow shot/Magi-magic (Guardian or higher) or Kai-alchemy (Grand Crown), or decline.", 121),
    (220, "A Bow, or if you have yet to attain the required levels of Kai Mastery, or if you.", "No Bow shot/Magi-magic (Guardian or higher) or Kai-alchemy (Grand Crown), or decline.", 121),
    (257, "A Bow, or if you have yet to attain the required levels of Kai Mastery, or if you.", "No Bow shot/Magi-magic (Guardian or higher) or Kai-alchemy (Grand Crown), or decline.", 121),
    (338, "A Bow, or if you have yet to attain the required levels of Kai Mastery, or if you.", "No Bow shot/Magi-magic (Guardian or higher) or Kai-alchemy (Grand Crown), or decline.", 121),
    (131, "Yet to attain this level of Kai Grand Mastery.", "Do not possess Kai-alchemy as a Grand Crown, or choose not to use it.", 125),
    (145, "Yet to attain this level of Kai Mastery.", "Do not possess Kai-alchemy as a Sun Thane or higher, or decline it.", 237),
    (200, "Yet to attain this level of Kai Mastery.", "Do not possess Grand Nexus as a Grand Thane or higher, or decline it.", 281),
    (218, "Yet to attain this level of Kai Mastery.", "Do not possess Deliverance as a Sun Knight or higher, or decline it.", 226),
    (243, "Yet to attain this level of Kai Mastery.", "Do not possess Telegnosis as a Grand Thane or higher, or decline it.", 347),
    (262, "Yet to attain this level of Kai Mastery.", "Do not possess Assimilance as a Guardian or higher, or choose not to use it.", 225),
    (272, "Yet to attain this level of Kai Mastery.", "Do not possess Assimilance as a Guardian or higher, or choose not to use it.", 225),
    (9, "Have yet to reach the required level of Kai rank, or simply choose not to use them.", "No Magi-magic (Grand Thane+), Bow shot or Kai-alchemy, or decline all.", 20),
    (17, "Have yet to reach the required level of Kai rank, or simply choose not to use them.", "No Magi-magic (Grand Thane+), Bow shot or Kai-alchemy, or decline all.", 20),
    (172, "Have yet to reach the required level of Kai rank, or simply choose not to use them.", "No Magi-magic (Grand Thane+), Bow shot or Kai-alchemy, or decline all.", 20),
    (70, "Use none of them.", "Have no Bow shot (2 Arrows), Kai-alchemy or Magi-magic, or decline all.", 82),
    (309, "Use none of them.", "Have no Bow shot (2 Arrows), Kai-alchemy or Magi-magic, or decline all.", 82),
    (121, "Choose not to use it.", "Do not possess Kai-alchemy or choose not to use it.", 314),
    (275, "Choose not to use it.", "Do not possess Kai-alchemy or choose not to use it.", 247),
    (135, "Choose not to use it.", "Do not possess Animal Mastery or choose not to use it.", 311),
    (334, "Choose not to use it.", "Do not possess Kai-alchemy or choose not to use it.", 116),
    (153, "None of these skills or do not yet possess the necessary level of Kai rank.", "No Kai-alchemy/Magi-magic, Assimilance or Grand Huntmastery at rank, or decline all.", 259),
    (165, "Do not possess this Grand Master Discipline or have yet to attain this level of Kai.", "Do not possess Magi-magic as a Grand Thane or higher, or choose not to use it.", 25),
    (175, "Do not possess this Grand Master Discipline or have yet to attain this level of Kai.", "Do not possess Magi-magic as a Grand Thane or higher, or choose not to use it.", 25),
    (326, "Do not possess this Grand Master Discipline or have yet to attain this level of Kai.", "Do not possess Magi-magic as a Grand Thane or higher, or choose not to use it.", 25),
    (171, "Do not possess this Grand Master Discipline or have yet to attain this level of Kai.", "Do not possess Kai-alchemy as a Sun Knight or higher, or choose not to use it.", 55),
    (179, "Do not.", "Do not possess Kai-alchemy or choose not to use it again.", 231),
    (337, "Do not.", "Do not possess Telegnosis or choose not to use it.", 318),
    (258, "Do not possess both of these Grand Master Disciplines.", "Do not possess both Grand Pathsmanship and Grand Huntmastery, or decline both.", 317),
    (35, "Never visited this place.", "Never visited the Graveyard of the Ancients.", 206),
    (78, "Never visited this place.", "Never visited the Graveyard of the Ancients.", 206),
    (298, "Never visited this place.", "Never visited the Graveyard of the Ancients.", 206),
    (160, "Never visited this forbidden place.", "Never visited the Graveyard of the Ancients.", 206),
    (151, "Never encountered this creature.", "Never encountered the Demoness Shamath.", 74),
    (9, "Use your skill).", "Use Magi-magic (Grand Thane or higher).", 81),
    (9, "Use it (2).", "Use Kai-alchemy.", 319),
    (134, "Use it (2).", "Use Kai-alchemy.", 14),
    (37, "Use it.", "Use Kai-alchemy.", 233),
    (103, "Use it.", "Use Kai-alchemy.", 279),
    (144, "Use it.", "Use Kai-alchemy.", 279),
    (103, "Use it (2).", "Use Magi-magic.", 57),
    (144, "Use it (2).", "Use Magi-magic.", 57),
    (135, "Use it in an attempt to repel this creature's imminent attack.", "Use Animal Mastery to repel this creature's attack.", 178),
    (334, "Use it) and have attained the rank of Kai Grand Crown.", "Use Kai-alchemy (Grand Crown).", 329),
    (334, "Use it) but have yet to attain the rank of Kai Grand Crown.", "Use Kai-alchemy below Grand Crown rank.", 146),
    (6, "A Bow and the Discipline of Magi-magic and have attained the Kai rank of Sun Lord.", "Bow shot, Magi-magic as a Sun Lord or higher.", 209),
    (312, "A Bow and the Discipline of Magi-magic and have attained the Kai rank of Sun Lord.", "Bow shot, Magi-magic as a Sun Lord or higher.", 209),
    (37, "Have attained the Kai rank of Sun Lord, and possess a bladed Weapon.", "Grand Weaponmastery as Sun Lord or higher with a bladed Weapon.", 187),
    (52, "Grand Pathsmanship and have attained the rank of Sun Thane.", "Grand Pathsmanship and have attained the rank of Sun Thane or higher.", 172),
    (62, "A Bow and the Discipline of Magi-magic and have attained the rank of Kai Grand.", "Bow shot, Magi-magic as a Guardian or higher.", 138),
    (220, "A Bow and the Discipline of Magi-magic and have attained the rank of Kai Grand.", "Bow shot, Magi-magic as a Guardian or higher.", 138),
    (257, "A Bow and the Discipline of Magi-magic and have attained the rank of Kai Grand.", "Bow shot, Magi-magic as a Guardian or higher.", 138),
    (338, "A Bow and the Discipline of Magi-magic and have attained the rank of Kai Grand.", "Bow shot, Magi-magic as a Guardian or higher.", 138),
    (200, "Grand Nexus and have attained the rank of Grand Thane.", "Grand Nexus and have attained the rank of Grand Thane or higher.", 229),
    (218, "Deliverance and have attained the rank of Sun Knight.", "Deliverance and have attained the rank of Sun Knight or higher.", 76),
    (243, "Telegnosis and have attained the rank of Grand Thane.", "Telegnosis and have attained the rank of Grand Thane or higher.", 73),
    (262, "The Discipline of Assimilance.", "Assimilance and have attained the rank of Guardian or higher.", 94),
    (272, "The Discipline of Assimilance.", "Assimilance and have attained the rank of Guardian or higher.", 94),
    (36, "Kai-alchemy but have yet to reach this level of Kai Mastery.", "Kai-alchemy but have not reached the rank of Sun Knight or higher.", 270),
    (47, "Kai-alchemy but have yet to reach this level of Kai Mastery.", "Kai-alchemy but have not reached the rank of Sun Knight or higher.", 270),
    (108, "Kai-alchemy but have yet to reach this level of Kai Mastery.", "Kai-alchemy but have not reached the rank of Sun Knight or higher.", 270),
    (317, "Kai-alchemy but have yet to reach this level of Kai Mastery.", "Kai-alchemy but have not reached the rank of Sun Knight or higher.", 270),
    (128, "Animal Mastery but have yet to attain this rank.", "Animal Mastery but have not attained the rank of Grand Crown.", 208),
]
RENAMES = RENAMES + R1_RENAMES

DANGER = {18: 242, 177: 269, 252: 303}  # P4 locks (R1: 75/340 now capped forced branches)
PURE_DEATH = {89, 93, 158, 221, 222, 242, 269, 301, 303}

# Already-gated sect-choice legs preserved exact (P2 disc/rank/item/
# weapon + P4 pure bow).
PRE_GATED = [
    (1, 195, "b19_has_platinum_amulet == 1"),
    (9, 81, MM + " and " + GT),
    (9, 106, BOW1),
    (9, 319, KA),
    (17, 106, BOW1),
    (37, 187, GWM + " and " + SL +
     " and (weapons ? Sword or weapons ? Broadsword or weapons ? Axe"
     " or weapons ? Dagger)"),
    (37, 233, KA),
    (51, 196, BOW1),
    (55, 234, MM + " and " + GT),
    (68, 196, BOW1),
    (70, 136, BOW2),
    (82, 288, "b19_has_naphtha_bomb == 1"),
    (90, 246, GP + " and " + GC),
    (95, 159, "b19_has_iron_disc == 1"),
    (103, 57, MM),
    (103, 279, KA),
    (103, 332, "(weapons ? Sword or weapons ? Broadsword or weapons ? Axe"
     " or weapons ? Dagger or special ? Sommerswerd or"
     " b19_has_helshezag == 1 or b19_has_vashna == 1)"),
    (107, 139, AM),
    (112, 183, KS),
    (134, 14, KA),
    (134, 87, BOW1),
    (144, 57, MM),
    (144, 279, KA),
    (144, 332, "(weapons ? Sword or weapons ? Broadsword or weapons ? Axe"
     " or weapons ? Dagger or special ? Sommerswerd or"
     " b19_has_helshezag == 1 or b19_has_vashna == 1)"),
    (172, 106, BOW1),
    (199, 261, "b19_has_iron_disc == 1"),
    (309, 136, BOW2),
]
FIRE_LEGS = [(9, 106), (17, 106), (51, 196), (68, 196), (70, 136),
             (134, 87), (172, 106), (309, 136)]
ERASE_TARGETS = {87: 1, 106: 1, 136: 2, 138: 1, 196: 1, 209: 1}

# History positive legs ruled open (no completed-books state).
HISTORY_LEGS = [(35, 182), (78, 182), (151, 263), (160, 182), (298, 182)]
# Generated-extra legs vs source: P1 puzzle-answer diverts.
PUZZLE_EXTRA = {(210, 10), (18, 23), (320, 23), (252, 60), (251, 64),
                (177, 130)}
# Plain-divert branch knots (multi-leg knots carrying plain legs).
BRANCH_KNOTS = [25, 26, 28, 41, 43, 48, 50, 69, 71, 75, 79, 83, 87, 94, 98,
                105, 114, 116, 119, 120, 122, 139, 146, 156, 173, 176, 184,
                190, 208, 212, 214, 217, 226, 231, 232, 241, 256, 280, 294,
                311, 313, 314, 324, 329, 340]

# Psychic immunity families (sid, win target, combat line).
PSI_A = [
    (2, 348, '-> combat("Ukara (chained)", 44, 45, 0, 0, 0) ->\n'),
    (27, 249, '-> combat("Rahjaz", 48, 41, 0, 0, 0) ->\n'),
    (168, 333, '-> combat("Kataka", 42, 40, 0, 0, 0) ->\n'),
    (169, 348, '-> combat("Ukara (chained)", 44, 45, 0, 0, 0) ->\n'),
    (181, 338, '-> combat("Meghanic", 48, 48, 0, 0, 0) ->\n'),
    (188, 249, '-> combat("Rahjaz", 48, 41, 0, 0, 0) ->\n'),
    (213, 129, '-> combat("2 Knoarcs", 48, 41, 0, 0, 0) ->\n'),
    (265, 338, '-> combat("Meghanic", 48, 48, 0, 0, 0) ->\n'),
    (306, 249, '-> combat("Rahjaz", 48, 41, 0, 0, 0) ->\n'),
    (311, 186, '-> combat("Solyx", 45, 40, 1, 4, 0) ->\n'),
]
PSI_B = [
    (14, 5, '-> combat("Mech-wulf", 40, 36, 0, 0, 0) ->\n'),
    (44, 5, '-> combat("Mech-wulf", 44, 40, 0, 0, 0) ->\n'),
    (127, 5, '-> combat("Mech-wulf", 50, 45, 0, 0, 0) ->\n'),
    (141, 328, '-> combat("Caq", 32, 20, 0, 0, 0) ->\n'),
    (299, 5, '-> combat("Mech-wulf", 38, 35, 0, 0, 0) ->\n'),
    (322, 5, '-> combat("Mech-wulf", 50, 45, 0, 0, 0) ->\n'),
]
# Player temp mods: (sid, win, liberated-combat line)
TEMP237_LINE = '-> combat("Ekmakon", 40, 25, 0, 0, 0) ->\n'
TEMP276_LINE = '-> combat("Manoyd (with power gloves)", 40, 40, 0, 0, 0) ->\n'
# Somm +4 footnote combats: (sid, win, combat line, delta var)
SOMM4 = [
    (3, 350, '-> combat("Crypt Spawn Horde", 55, 40, 0, 0, 0) ->\n', "delta3"),
    (162, 350, '-> combat("2 Cryopedeans", 38, 32, 0, 0, 0) ->\n', "delta162"),
    (201, 350, '-> combat("Cryopedeans", 45, 40, 0, 0, 0) ->\n', "delta201"),
]
SECT193_LINE = '-> combat("6 Avarosi", 44, 48, 0, 0, 0) ->\n'

GC_SOURCE_SECTS = [40, 51, 62, 68, 90, 128, 131, 220, 225, 257, 276, 334, 338]
GC_GATED_LEGS = [(40, 280), (51, 43), (62, 26), (68, 43), (90, 246),
                 (128, 61), (131, 290), (220, 26), (225, 184), (257, 26),
                 (334, 329), (338, 26)]
COMBO_LEGS = [(6, 209, SL), (62, 138, GUARD), (220, 138, GUARD),
              (257, 138, GUARD), (312, 209, SL), (338, 138, GUARD)]


def _note(cond, kind):
    if kind == "gm-guardian":
        return "discipline+Guardian gate (open fallback kept)"
    if kind == "gm-sunknight":
        return "discipline+SunKnight gate (open fallback kept)"
    if kind == "gm-sunlord":
        return "discipline+SunLord gate (open fallback kept)"
    if kind == "gm-sunthane":
        return "discipline+SunThane gate (open fallback kept)"
    if kind == "gm-grandthane":
        return "discipline+GrandThane gate (open fallback kept)"
    if kind == "gm-grandcrown":
        return "discipline+GrandCrown gate, tier gates-only (open fallback kept)"
    if kind == "gm-below-sunknight":
        return "discipline-below-SunKnight gate (open fallback kept)"
    if kind == "gm-below-grandcrown":
        return "discipline-below-GrandCrown gate (open fallback kept)"
    if kind == "gm-dual":
        return "dual-discipline gate (open fallback kept)"
    if kind == "combo-sunlord":
        return "combo Bow+MagiMagic+SunLord gate (open fallback kept)"
    if kind == "combo-guardian":
        return "combo Bow+MagiMagic+GrandGuardian gate (open fallback kept)"
    if kind == "somm":
        return "Sommerswerd possession gate (open sibling kept)"
    m = re.search(r"b19_has_gm\((\w+)\)", cond)
    return "discipline gate %s (open fallback kept)" % (m.group(1) if m else cond)


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    for sid, old, new, tgt in RENAMES:
        pat = r"\+ (\{[^}]*\} )?\[%s\] \*\*%s\*\* -> sect%d" % (
            re.escape(old), re.escape(old), tgt)
        repl = r"+ \1[%s] **%s** -> sect%d" % (new, new, tgt)
        add(sid, ("regex", pat, repl))
    # R1: rename-only knots (no P5 LEGS header) need the // P5: marker
    # or apply_patch_dict discards their renames.
    _legs_sids = {sid for sid, _t, _c, _k in LEGS}
    for _sid in sorted({s for s, _o, _n, _t in R1_RENAMES} - _legs_sids):
        add(_sid, ("str", "=== sect%d ===\n" % _sid,
                   "=== sect%d ===\n// P5: label honesty renames coded below (R1)\n" % _sid))
    seen = set()
    for sid, tgt, cond, kind in LEGS:
        pat = r"\+ \[([^\]]+)\] \*\*\1\*\* -> sect%d" % tgt
        head = ""
        if sid not in seen:
            seen.add(sid)
            head = "// P5: %s\n" % _note(cond, kind)
        repl = head + r"+ {%s} [\1] **\1** -> sect%d" % (cond, tgt)
        add(sid, ("regex", pat, repl))
    # Psychic family (a): psi_immune setter (Kai-surge/Kai-blast open).
    for sid, win, line in PSI_A:
        add(sid, ("str", "// TODO(immunity)\n",
                  "// P5: immune-except Kai-surge/Kai-blast (win->%d);"
                  " Kai-surge/Kai-blast unblocked, Mindblast retained-blocked"
                  " (B18 R3)\n" % win))
        add(sid, ("str", line, "~ b19_psi_immune = 1\n" + line))
    # Psychic family (b): kai_immune setter (all psychic blocked).
    for sid, win, line in PSI_B:
        add(sid, ("str", "// TODO(immunity)\n",
                  "// P5: immune-all psychic incl Kai-surge/Kai-blast/"
                  "Mindblast (win->%d)\n" % win))
        add(sid, ("str", line, "~ b19_kai_immune = 1\n" + line))
    # Temp sect237: -5 whole fight.
    add(237, ("str", "// TODO(temp-mods)\n",
              "// P5: player temp -5 CS whole fight (oxygen; win->9)\n"))
    add(237, ("str", TEMP237_LINE,
              '-> combat_temp("Ekmakon", 40, 25, 0, 0, 0, -5, 99) ->\n'))
    # Temp sect276: -4 whole unless GWM + Grand Crown.
    add(276, ("str", "// TODO(temp-mods)\n",
              "// P5: player temp -4 CS whole fight unless Grand"
              " Weaponmastery + Grand Crown (win->289)\n"))
    add(276, ("str", TEMP276_LINE,
              "~ temp delta276 = 0\n"
              "{ b19_has_gm(GrandWeaponmastery) == 0 or"
              " b19_is_grand_crown() == 0:\n"
              "    ~ delta276 = -4\n"
              "}\n"
              '-> combat_temp("Manoyd (with power gloves)", 40, 40, 0, 0, 0,'
              " delta276, 99) ->\n"))
    # Somm +4 footnote combats (conditional delta, stacks toolkit +8).
    for sid, win, line, dv in SOMM4:
        newline = line.replace("combat(", "combat_temp(")[:-5] + \
            ", %s, 99) ->\n" % dv
        add(sid, ("str", line,
                  "// P5: Sommerswerd +4 whole if possessed (footnote,"
                  " win->%d; stacks toolkit +8)\n" % win
                  + "~ temp %s = 0\n" % dv
                  + "{ has_sommerswerd() == 1:\n"
                  + "    ~ %s = 4\n" % dv
                  + "}\n"
                  + newline))
    # Sect193 cannot-evade confirm (comment only; call unchanged).
    add(193, ("regex",
              r"// P1: verified combat CS44 END48 \(win->325\); count-prefix"
              r" label verified; cannot-evade P5 confirm \(allow=0 already\)\n",
              "// P5: cannot-evade CONFIRMED vs source (allow_e=0 correct,"
              " win->325 sole exit; count-prefix label verified P1)\n"
              # R1: re-emit the P1 line (was consumed, breaking p1
              # standalone-rerun idempotency on final chunks).
              "// P1: verified combat CS44 END48 (win->325); count-prefix"
              " label verified; cannot-evade P5 confirm (allow=0 already)\n"))
    # Duel sect304: wb_end computation replaces the P2 deferral comment;
    # the drafted single ->151 becomes the combat_duel tunnel + exit.
    add(304, ("regex", r"// P2: DEFERRED duel mechanics[^\n]*\n",
              "// P5: bespoke duel coded (foe END = current END, Bronze"
              " Disc -4 pre-combat if held, -4 ratio via combat_duel,"
              " <=10 early exit ->151; see decisions p5-duel)\n"
              "~ temp wb_end = lw_end\n"
              "~ temp wb_before = wb_end\n"
              "{ b19_has_bronze_disc == 1:\n"
              "    ~ wb_end = wb_end - 4\n"
              "    { wb_end < 0:\n"
              "        ~ wb_end = 0\n"
              "    }\n"
              "    {\"\"}**Bronze Disc: foe END -{wb_before - wb_end} (to {wb_end}).**\n"
              "}\n"
              # R3: print actual clamped delta (wb_before - wb_end);
              # at lw_end 1..3 the fixed "-4" overprinted by 1..3.
              # R2: wb_end clamped at 0 (lw_end 1..3 + disc displayed a
              # negative foe END; entry-threshold branch unchanged).
              # R1: re-emit the consumed P2 line (p2 standalone-rerun
              # idempotency on final chunks; comment only).
              "// P2: DEFERRED duel mechanics (bespoke duel combat with dynamic Wolf's Bane END = current END, -4 combat ratio and Bronze Disc -4 pre-combat reduction with the <=10 early exit to 151 -- a combat-temp/duel shape for P5; Bronze Disc take/pro possession coded at sect207 in this pass; no combat knot added at P2 so the P1 32/32 locks hold; drafted single ->151 kept as the duel-outcome placeholder)\n"))
    add(304, ("str", "-> sect151\n",
              '-> combat_duel("Wolf\'s Bane (duel)", wb_end, 0, 10) ->\n'
              "~ check_death()\n"
              "{lw_dead:\n"
              "    -> game_over\n"
              "}\n"
              "{\n"
              "- combat_result == \"dead\":\n"
              "    -> game_over\n"
              "}\n"
              "-> sect151\n"))
    return patches


PATCHES = build_patches()
GATE_SIDS = sorted({sid for sid, _t, _c, _k in LEGS})


def parse_knot(body):
    """Sect legs of one knot: (kind, tgt, cond, label).

    kind choice = '+ [...] -> sectN' same line; tunnel = choice line
    ending in '->' whose block diverts to a sect; plain = bare
    '-> sectN' divert (forced / coded branch). Inline gather choices
    (take/leave/shop menus) carry no sect target and are not legs.
    Combat tunnels (`-> combat... ->`) are not choice lines.
    """
    legs = []
    pending = None
    for ln in body.splitlines():
        s = ln.strip()
        if s.startswith("+"):
            pending = None
            mcond = re.match(r"\+\s*\{([^}]*)\}", s)
            cond = mcond.group(1).strip() if mcond else None
            mlabel = re.search(r"\[([^\]]*)\]", s)
            label = mlabel.group(1) if mlabel else ""
            mtgt = re.search(r"->\s*sect(\d+)\b", s)
            if mtgt:
                legs.append(("choice", int(mtgt.group(1)), cond, label))
            elif s.rstrip().endswith("->") and not s.rstrip().endswith("->->"):
                pending = (cond, label)
            continue
        if re.fullmatch(r"-(\s*\(.*\))?\s*", s):
            # R5/tunnel-sweep (book19): gather ends the weave, so a
            # pending trailing "->" expectation expires here (formerly
            # cleared by the exit branch's bare ->-> line, now removed
            # in p2 templates so branches fall through their gather).
            # A sect divert after the gather is plain continuation,
            # not a tunnel leg of the last choice.
            pending = None
            continue
        if s == "->->":
            pending = None
            continue
        mdiv = re.match(r"->\s*sect(\d+)\b", s)
        if mdiv:
            tgt = int(mdiv.group(1))
            if pending is not None:
                legs.append(("tunnel", tgt, pending[0], pending[1]))
                pending = None
            else:
                legs.append(("plain", tgt, None, ""))
    return legs


def _seg(text, start_marker, end_marker="==="):
    i = text.find(start_marker)
    if i < 0:
        return ""
    j = text.find(end_marker, i + len(start_marker))
    return text[i:j if j >= 0 else len(text)]


def source_dir():
    """Materials subdir holding sect*.htm (enrich_p4 pattern)."""
    cfg = json.loads((BOOK19 / "book.json").read_text(encoding="utf-8"))
    mat_env = os.environ.get("LONEWOLF_MATERIALS", "").strip()
    mat = Path(mat_env) if mat_env else HERE.parents[1] / "Materials"
    return mat / cfg["materials_dir"] / cfg["source_subdir"]


def _strip_tags(s):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip()


def source_legs(src):
    """[(sid, tgt, para_text)] over maintext paras bearing sect links."""
    out = []
    for sid in range(1, 351):
        t = (src / ("sect%d.htm" % sid)).read_text(encoding="utf-8",
                                                   errors="replace")
        m = re.search(r'<div class="maintext[^"]*">(.*?)</div>\s*'
                      r'<p id="page-navigation"', t, re.S)
        body = m.group(1) if m else t
        for _attrs, inner in re.findall(r"<p([^>]*)>(.*?)</p>", body, re.S):
            links = re.findall(r'href="sect(\d+)\.htm"', inner)
            if links:
                txt = _strip_tags(inner)
                for tg in links:
                    out.append((sid, int(tg), txt))
    return out


def main():
    errors = []
    gen = 0
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P5 marker (bug)",
                              draft_hint="run draft.py --book 19 first (then enrich_p1..p4)")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    rules = read_text(RULES) if RULES.exists() else ""
    legs_by_sid = {sid: parse_knot(tables.get(sid, ""))
                   for sid in range(1, 351)}
    flat = [(sid, k, t, c, l) for sid in range(1, 351)
            for (k, t, c, l) in legs_by_sid[sid]]
    legmap = {}
    for sid, k, t, c, l in flat:
        legmap.setdefault((sid, t), []).append((k, c, l))

    def cond_of(sid, tgt):
        v = legmap.get((sid, tgt), [])
        return v[0][1] if len(v) == 1 else "MULTI"

    def label_of(sid, tgt):
        v = legmap.get((sid, tgt), [])
        return v[0][2] if len(v) == 1 else ""

    # New gates coded exact (cond + divert preserved).
    for sid, tgt, cond, _kind in LEGS:
        gen += 1
        if cond_of(sid, tgt) != cond:
            errors.append("sect%d gate missing (->sect%d: %s)"
                          % (sid, tgt, cond))
    # Pre-existing P2/P4 gates preserved exact (incl. sect90 GC gate).
    for sid, tgt, cond in PRE_GATED:
        gen += 1
        if cond_of(sid, tgt) != cond:
            errors.append("sect%d pre-gated leg drift (->sect%d: %s)"
                          % (sid, tgt, cond))
    # Open fallback kept in every newly gated knot.
    for sid in GATE_SIDS:
        gen += 1
        ch = [(k, t, c) for (k, t, c, _l) in legs_by_sid[sid]
              if k in ("choice", "tunnel")]
        if ch and all(c for (_k, _t, c) in ch):
            errors.append("sect%d fallback gated (want open fallback)" % sid)
    # Renames landed on newly gated legs.
    for sid, _old, new, tgt in RENAMES:
        gen += 1
        if label_of(sid, tgt) != new:
            errors.append("sect%d named label missing on ->sect%d" % (sid, tgt))
    # Full leg census partition (every generated sect leg exactly once).
    kinds = Counter(k for (_s, k, _t, _c, _l) in flat)
    gen += 1
    if len(flat) != 532 or kinds != {"choice": 247, "plain": 285}:
        errors.append("leg census %d %s (want 532 choice247/plain285; R1 capped/win_branch branches)"
                      % (len(flat), dict(kinds)))
    forced = branch = 0
    branch_knots = []
    for sid in range(1, 351):
        legs = legs_by_sid[sid]
        plains = [x for x in legs if x[0] == "plain"]
        if not plains:
            continue
        if len(legs) == 1:
            forced += len(plains)
        else:
            branch += len(plains)
            branch_knots.append(sid)
    gen += 1
    if (forced, branch, branch_knots) != (188, 97, BRANCH_KNOTS):
        errors.append("plain split forced/branch %d/%d knots %s (want 188/97)"
                      % (forced, branch, branch_knots))
    # Gated census by class.
    n_disc = n_tier = n_tiercomp = n_combo = n_item = n_somm = 0
    n_bow = n_weapon = n_price = n_rankonly = 0
    tier_sub = Counter()
    gated_set = set()
    for sid, k, t, c, _l in flat:
        if k not in ("choice", "tunnel") or not c:
            continue
        gated_set.add((sid, t))
        if BOW1 in c and "b19_has_gm(MagiMagic)" in c:
            n_combo += 1
        elif c in (BOW1, BOW2):
            n_bow += 1
        elif c == SOMM:
            n_somm += 1
        elif c.startswith("gold >="):
            n_price += 1
        elif "weapons ?" in c:
            n_weapon += 1
        elif "b19_has_gm" in c and ("b19_is_sun_knight() == 0" in c
                                    or "b19_is_grand_crown() == 0" in c):
            n_tiercomp += 1
        elif "b19_has_gm" in c and any(h in c for h in (
                "b19_is_guardian()", "b19_is_sun_knight()",
                "b19_is_sun_lord()", "b19_is_sun_thane()",
                "b19_is_grand_thane()", "b19_is_grand_crown()")):
            n_tier += 1
            if "b19_is_grand_crown" in c:
                tier_sub["grandcrown"] += 1
            elif "b19_is_grand_thane" in c:
                tier_sub["grandthane"] += 1
            elif "b19_is_sun_thane" in c:
                tier_sub["sunthane"] += 1
            elif "b19_is_sun_lord" in c:
                tier_sub["sunlord"] += 1
            elif "b19_is_sun_knight" in c:
                tier_sub["sunknight"] += 1
            else:
                tier_sub["guardian"] += 1
        elif "b19_has_gm" in c:
            n_disc += 1
        elif any(h in c for h in ("b19_is_guardian()", "b19_is_sun_knight()",
                                  "b19_is_sun_lord()", "b19_is_sun_thane()",
                                  "b19_is_grand_thane()",
                                  "b19_is_grand_crown()")):
            n_rankonly += 1
        elif "b19_has_" in c:
            n_item += 1
        else:
            errors.append("sect%d->%d gated leg unclassifiable (%s)"
                          % (sid, t, c))
    gen += 1
    if (n_disc, n_tier, n_tiercomp, n_combo, n_item, n_somm, n_bow,
            n_weapon, n_price, n_rankonly) != (29, 33, 6, 6, 4, 5, 8, 3, 0, 0):
        errors.append("gated census disc/tier/tiercomp/combo/item/somm/bow/"
                      "weapon/price/rankonly = %s (want (29,33,6,6,4,5,8,3,0,0) = 94)"
                      % ((n_disc, n_tier, n_tiercomp, n_combo, n_item, n_somm,
                          n_bow, n_weapon, n_price, n_rankonly),))
    if dict(tier_sub) != {"guardian": 2, "sunknight": 6, "sunlord": 1,
                          "sunthane": 3, "grandthane": 9, "grandcrown": 12}:
        errors.append("tier subcounts %s (want guardian2/sunknight6/sunlord1/"
                      "sunthane3/grandthane9/grandcrown12)" % dict(tier_sub))
    # Ungated choice partition: history/danger ruled-open + plain-open.
    ungated_choices = {(s, t) for (s, k, t, c, _l) in flat
                       if k in ("choice", "tunnel") and not c}
    gen += 1
    if len(ungated_choices) != 153:
        errors.append("ungated choice legs %d (want 153 = 247-94)"
                      % len(ungated_choices))
    for sid, tgt in HISTORY_LEGS:
        gen += 1
        if (sid, tgt) not in ungated_choices:
            errors.append("sect%d history leg ->%d gated/missing" % (sid, tgt))
    plain_open = ungated_choices - set(HISTORY_LEGS) - set(DANGER.items())
    gen += 1
    if len(plain_open) != 145:
        errors.append("plain-open choice legs %d (want 145)" % len(plain_open))
    # Danger locks held: all 3 ungated-coded with suffix (P4 locks; R1: 75/340 capped branches).
    for sid, tgt in sorted(DANGER.items()):
        gen += 1
        if (sid, tgt) not in ungated_choices or "(Danger!)" not in label_of(sid, tgt):
            errors.append("sect%d danger leg %d gated/missing (P4 lock moved)"
                          % (sid, tgt))
    # Fully-gated scan: none (every choice knot keeps an open leg).
    gated_only = []
    for sid in range(1, 351):
        ch = [(k, t, c) for (k, t, c, _l) in legs_by_sid[sid]
              if k in ("choice", "tunnel")]
        if ch and all(c for (_k, _t, c) in ch):
            gated_only.append(sid)
    gen += 1
    if gated_only != []:
        errors.append("fully-gated knots %s (want [])" % gated_only)
    # No gated leg targets a pure-death terminal.
    for sid, t in sorted(gated_set):
        gen += 1
        if t in PURE_DEATH:
            errors.append("sect%d gated leg ->sect%d pure-death" % (sid, t))
    # Visibility-only: no END/consume terms in any choice condition.
    for sid, k, t, c, _l in flat:
        if k in ("choice", "tunnel") and c:
            gen += 1
            if "lw_end" in c or "b19_use_arrow" in c or "b19_pay_gold" in c \
                    or "b19_lose_" in c:
                errors.append("sect%d consume/END in gated choice (want "
                              "visibility-only)" % sid)
    # P4 bow preserved: pure fire gates + erases at targets.
    for sid, tgt in FIRE_LEGS:
        gen += 1
        want = BOW2 if tgt == 136 else BOW1
        if cond_of(sid, tgt) != want:
            errors.append("sect%d->%d pure bow gate drift (%s)"
                          % (sid, tgt, want))
    for tgt, want_n in sorted(ERASE_TARGETS.items()):
        gen += 1
        if tables.get(tgt, "").count("b19_use_arrow()") != want_n:
            errors.append("sect%d arrow erase want %dx (P4 drift)" % (tgt, want_n))
    # Combo legs exact (BOW1 + MagiMagic + rank).
    for sid, tgt, rank in COMBO_LEGS:
        gen += 1
        if cond_of(sid, tgt) != BOW1 + " and " + MM + " and " + rank:
            errors.append("sect%d combo gate missing (->sect%d)" % (sid, tgt))
    # P4 terminals preserved.
    for sid in sorted(PURE_DEATH):
        gen += 1
        k = tables.get(sid, "")
        if not re.search(r"->\s*game_over", k) or re.search(r"->\s*sect\d+", k):
            errors.append("sect%d pure-death terminal changed (P4 drift)" % sid)
    gen += 1
    if re.search(r"->\s*sect\d+", tables.get(350, "")) or "-> END" not in tables.get(350, ""):
        errors.append("sect350 victory terminal changed (P4 drift)")
    # Grand Crown: gated legs exact x12 (sect90 P2-kept included, no
    # double-code); sect276 temp exception coded; no bare-handed term.
    gen += 1
    gc_legs = sorted((s, t) for (s, t) in gated_set
                     if "b19_is_grand_crown() == 1" in (cond_of(s, t) or ""))
    if gc_legs != sorted(GC_GATED_LEGS):
        errors.append("Grand Crown gated legs %s (want %s)"
                      % (gc_legs, sorted(GC_GATED_LEGS)))
    gen += 1
    if tables.get(276, "").count("delta276 = -4") != 1 \
            or tables.get(276, "").count("b19_is_grand_crown() == 0") != 1:
        errors.append("sect276 GC temp exception missing/drift")
    seg = _seg(rules, "=== function b19_effective_cs(immune_mb) ===")
    gen += 1
    if "grand_crown" in seg:
        errors.append("Grand Crown auto combat term found in effective_cs"
                      " (want gates-only, no bare-handed +3)")
    # Psychic families: setters exact by sect; TODO(immunity) cleared.
    for sid, _win, _line in PSI_A:
        gen += 1
        k = tables.get(sid, "")
        if k.count("~ b19_psi_immune = 1") != 1 or "b19_kai_immune = 1" in k:
            errors.append("sect%d psi_immune family-a setter drift" % sid)
    for sid, _win, _line in PSI_B:
        gen += 1
        k = tables.get(sid, "")
        if k.count("~ b19_kai_immune = 1") != 1 or "b19_psi_immune = 1" in k:
            errors.append("sect%d kai_immune family-b setter drift" % sid)
    gen += 1
    blob = "".join(tables[s] for s in range(1, 351))
    if blob.count("~ b19_psi_immune = 1") != 10 \
            or blob.count("~ b19_kai_immune = 1") != 6 \
            or "TODO(immunity)" in blob:
        errors.append("psychic setter/TODO census drift (want psi10/kai6/0)")
    # B18 R3 semantics in rules helper (branches exact).
    seg = _seg(rules, "=== function b19_bonus_psychic(immune_mb) ===")
    for frag, want in (
            ("b19_has_gm(KaiSurge) == 1 and immune_mb == 0 and"
             " b19_kai_immune == 0", "Kai-blast branch must test kai_immune only (R3)"),
            ("immune_mb == 0 and b19_kai_immune == 0 and b19_psi_immune == 0",
             "Mindblast branch must test both flags (retained-blocked)")):
        gen += 1
        if frag not in seg:
            errors.append("rules bonus_psychic %s missing (%s)" % (frag, want))
    gen += 1
    if "P5 family-a" not in rules or "P5 family-b" not in rules:
        errors.append("rules psi/kai VAR family comments missing")
    # Temps exact; TODO(temp-mods) cleared.
    gen += 1
    if 'combat_temp("Ekmakon", 40, 25, 0, 0, 0, -5, 99)' not in tables.get(237, ""):
        errors.append("sect237 temp -5 whole missing/drift")
    gen += 1
    if 'combat_temp("Manoyd (with power gloves)", 40, 40, 0, 0, 0, delta276, 99)' \
            not in tables.get(276, "") \
            or "b19_has_gm(GrandWeaponmastery) == 0" not in tables.get(276, ""):
        errors.append("sect276 temp -4 conditional missing/drift")
    gen += 1
    if "TODO(temp-mods)" in blob:
        errors.append("TODO(temp-mods) remains (want cleared x2 at P5)")
    # Somm +4 exact x3; barred/twohand setters 0 bookwide.
    for sid, _win, _line, dv in SOMM4:
        gen += 1
        k = tables.get(sid, "")
        if k.count("~ %s = 4" % dv) != 1 or "combat_temp(" not in k \
                or k.count("has_sommerswerd() == 1") < 1:
            errors.append("sect%d Somm+4 conditional missing/drift" % sid)
    gen += 1
    if blob.count("~ b19_somm_barred = 1") != 0 \
            or blob.count("~ b19_twohand_gate = 1") != 0:
        errors.append("Somm-barred/twohand setter found (want 0; no 2H penalty sect)")
    # Duel sect304 bespoke shape + rules clone present exactly once.
    k304 = tables.get(304, "")
    for frag, want in (
            ('-> combat_duel("Wolf\'s Bane (duel)", wb_end, 0, 10) ->', "duel call"),
            ("~ temp wb_end = lw_end", "wb_end init"),
            ("~ temp wb_before = wb_end", "wb_before snapshot (R3)"),
            ("foe END -{wb_before - wb_end}",
             "Bronze Disc actual-delta print (R3)"),
            ("~ wb_end = wb_end - 4", "Bronze Disc -4"),
            ("b19_has_bronze_disc == 1", "Bronze conditional"),
            ("-> sect151", "duel exit")):
        gen += 1
        if frag not in k304:
            errors.append("sect304 duel %s missing (%s)" % (frag, want))
    gen += 1
    gen += 1
    if k304.count("end_section_healing(0)") != 1 or "end_section_healing(1)" in k304:
        errors.append("sect304 healing census drift (want (0)x1 only, 318/32 held)")
    if k304.count("combat_duel(") != 1 or "// P5: bespoke duel coded" not in k304:
        errors.append("sect304 duel call count/bespoke comment drift")
    gen += 1
    if rules.count("=== combat_duel(") != 1:
        errors.append("rules combat_duel knot decl count drift (want 1)")
    seg = _seg(rules, "=== combat_duel(name, foe_end0, immune_mb, threshold) ===")
    gen += 1
    if seg.count("-> b19_offer_laumspur ->") != 3:
        errors.append("rules combat_duel laumspur tunnels %s (want x3 win exits, R1)"
                      % seg.count("-> b19_offer_laumspur ->"))
    for frag in ("foe_end <= threshold", "b19_effective_cs(immune_mb) - 4",
                 "cs_now - foe_cs", "~ temp foe_cs = lw_cs"):
        gen += 1
        if frag not in seg:
            errors.append("rules combat_duel missing %s" % frag)
    gen += 1
    if "TODO" in k304:
        errors.append("sect304 TODO remains after duel coding (want 0)")
    # Sect193 confirm: allow_e=0 call + P5 confirmed comment + sole exit.
    gen += 1
    k193 = tables.get(193, "")
    if SECT193_LINE.strip() not in k193 \
            or k193.count("// P5: cannot-evade CONFIRMED") != 1:
        errors.append("sect193 cannot-evade confirm missing/drift")
    gen += 1
    exits193 = sorted(t for (_k, t, _c, _l) in legs_by_sid[193] if _k == "plain")
    if exits193 != [325]:
        errors.append("sect193 plain exits %s (want [325] sole)" % exits193)
    # Rules helpers present; rank thresholds exact.
    gen += 1
    for fn in ("b19_has_gm", "b19_is_guardian", "b19_is_sun_knight",
               "b19_is_sun_lord", "b19_is_sun_thane", "b19_is_grand_thane",
               "b19_is_grand_crown", "b19_bonus_psychic", "b19_psi_active",
               "b19_kai_active"):
        if rules.count("=== function %s(" % fn) != 1:
            errors.append("rules helper %s decl count drift" % fn)
    for frag, want in (("LIST_COUNT(grand_master) >= 5", "b19_is_guardian()"),
                       ("LIST_COUNT(grand_master) >= 6", "b19_is_sun_knight()"),
                       ("LIST_COUNT(grand_master) >= 7", "b19_is_sun_lord()"),
                       ("LIST_COUNT(grand_master) >= 8", "b19_is_sun_thane()"),
                       ("LIST_COUNT(grand_master) >= 9", "b19_is_grand_thane()"),
                       ("LIST_COUNT(grand_master) >= 10", "b19_is_grand_crown()")):
        seg = _seg(rules, "=== function %s ===" % want)
        gen += 1
        if frag not in seg:
            errors.append("rules %s threshold missing (%s)" % (want, frag))
    # Source census (fail-loud): generated == source + puzzle extras;
    # positive-condition legs == gated set; history x5; GC sects x13;
    # mind/END-band choice legs 0.
    src = source_dir()
    slegs = source_legs(src)
    gen += 1
    if len(slegs) != 526:
        errors.append("source legs %d (want 526)" % len(slegs))
    gen_mult = Counter((s, t) for (s, _k, t, _c, _l) in flat)
    src_mult = Counter((s, t) for (s, t, _x) in slegs)
    extra = gen_mult - src_mult
    missing_src = src_mult - gen_mult
    gen += 1
    if dict(extra) != {k: 1 for k in PUZZLE_EXTRA} or missing_src:
        errors.append("source/generated leg diff extra=%s missing=%s"
                      " (want puzzle extras x6 only)"
                      % (sorted(extra), sorted(missing_src)))
    neg = ("do not possess", "possess neither", "possess none",
           "never visited", "have never", "have not,", "or if you do not")
    pos = {(s, t) for (s, t, x) in slegs
           if re.search(r"If you (possess|have a Bow|"
                        r"wish to use your Discipline of Kai-alchemy)", x)
           and not any(n in x.lower() for n in neg)}
    gen += 1
    if pos != gated_set:
        errors.append("source positive legs %s != gated set (miss %s extra %s)"
                      % (len(pos), sorted(gated_set - pos)[:12],
                         sorted(pos - gated_set)[:12]))
    hist = {(s, t) for (s, t, x) in slegs
            if "previous lone wolf adventure" in x.lower()}
    gen += 1
    if hist != set(HISTORY_LEGS):
        errors.append("source history legs %s (want %s)"
                      % (sorted(hist), HISTORY_LEGS))
    mind = [(s, t) for (s, t, x) in slegs
            if "mind discipline" in x.lower() or "psi-surge" in x.lower()
            or "mindblast" in x.lower() or "kai-surge" in x.lower()
            or "endurance points score is" in x.lower()]
    gen += 1
    if mind != []:
        errors.append("source mind/END-band choice legs %s (want 0 census)" % mind)
    gc_src = []
    for sid in range(1, 351):
        t = (src / ("sect%d.htm" % sid)).read_text(encoding="utf-8",
                                                   errors="replace")
        m = re.search(r'<div class="maintext[^"]*">(.*?)</div>\s*'
                      r'<p id="page-navigation"', t, re.S)
        body = m.group(1) if m else t
        if "Grand Crown" in _strip_tags(body):
            gc_src.append(sid)
    gen += 1
    if gc_src != GC_SOURCE_SECTS:
        errors.append("source Grand Crown sects %s (want %s)"
                      % (gc_src, GC_SOURCE_SECTS))
    # Label audit on renamed legs (<=85, no sect digits).
    for sid, _old, new, tgt in RENAMES:
        gen += 1
        if len(new) > 85:
            errors.append("sect%d rename label exceeds 85: %s" % (sid, new))
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print("p5: explicit patched=%s skipped=%s generic=%d"
          % (sorted(patched), sorted(skipped), gen))
    print("p5: gated94 plain29 tier33+comp6 combo6 somm5 item4 weapon3 bow8; "
          "ruled-open history5/danger3 plain-open145 forced188 branch97 = 532; "
          "psiA10 psiB6 temps2 somm4x3 duel304 combo6 gc12 sect193-confirmed")
    counts = todo_counts(FULL, CHUNKS)
    print("p5: TODO remaining: %s total=%d" % (dict(sorted(counts.items())),
                                              sum(counts.values())))
    if counts not in ({}, {"evade-rounds": 1}):
        errors.append("P5 TODO remaining %s (want evade-rounds1 at stage, 0 on final-chunk reruns)"
                      % dict(sorted(counts.items())))
    if errors:
        for e in errors:
            print("ERROR: %s" % e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
