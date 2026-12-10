#!/usr/bin/env python3
"""P5 formal discipline-gate audit for Book 17 (idempotent).

Mirrors Book 16 enrich_p10 (its formal gate-audit pass; B17 numbering
reserves P5 for this audit, B16 danger/media/bow landed at B17 P4).
Visibility-only gates with open declinable fallbacks kept in every
knot; labels captured by regex, never copied (renames touch draft-generic
labels on gated legs + R1 honesty sweep complements, B16 P10/R-phase pattern).
Safe-leg-only gating: danger leg 90->215 stays ungated-coded (P4 lock);
sect64->238 gated on the Sommerswerd at R1 (source possession-conditional,
supersedes the P6 judgment-(a) KEEP), 0 diverts changed.

Formal gate census (choice-paragraph scan over source incl. anchor
text, cross-checked against generated choice labels; GM discipline /
rank / item name + link in one choice paragraph, positive polarity
only -- do-not/yet siblings are the kept-open fallbacks):
- NEW plain GM legs 24: KaiScreen 9->325/122->325, KaiAlchemy
  20/32/143/203->136, 59->176, 117->61, 139->217, 170->121,
  Assimilance 37/58/163/247->208, 205/227->347, Telegnosis 54->262/
  249->333, AnimalMastery 59->337, GrandNexus 71->175,
  GrandPathsmanship 95->229, GrandHuntmastery 105->272,
  MagiMagic 139->81, 170->92.
- NEW tier conjunctions 12: KaiSurge+Guardian 2->279 / 330-kept,
  KaiScreen+Guardian 26->267, Telegnosis+SunLord 59->15 / 196->326,
  GrandHuntmastery+SunLord 117->39, KaiAlchemy+SunKnight 241->53,
  KaiSurge+SunLord 254->123, KaiSurge-below-SunLord complement
  254->216 (P2 sect300 below-tier shape), KaiAlchemy+SunThane
  161->133 / 196->29, rank-only SunThane 136->273, Deliverance+
  SunThane 332->155.
- NEW Sommerswerd possession legs 9: 28->219, 40->164, 57->339,
  78->346, 90->113, 115->160, 221->167, 261->160, 294->341.
  R1: sect64->238 added as the 10th Somm leg (gated danger leg).
- NEW item possession legs 2: PowerSpike 90->296, Korlinium
  Scabbard 339->101.
Post-P5 gated sect-choice legs 82 = GM plain 33 (24 new + 9 P2-kept)
+ GM tier conjunctions 21 (Guardian 3 / SunKnight 2 / SunLord 8 /
SunThane 5 / rank-only-SunThane 1 / below-tier complements 2;
12 new + 9 P2-kept) + Somm 10 (9 + sect64 R1) + item possession 9
(7 P2-kept + 2 new) + bow 9 (P4 BOW1, preserved). Fully-gated knots
post-P5: [] (asserted). Gated choice legs -> pure-death terminals:
1 exact (sect64->238 R1 gated danger leg, asserted).

Rulings with no code (anchor-proven, logged in decisions.log):
- History legs 5 OPEN final (22->305 Cetza/Darke, 149/160/349->311
  Isle, 150->205 Plane): no completed-books state exists in rules
  (0 setters; veteran_mode is the New/Vet wizard-path flag with
  GM-series semantics, not per-book history) -- B16 sect93 Scion-kai
  no-hook precedent mirrored; no VAR invented.
- Retained mind legs 5 OPEN final (174/222/258/262/306->336):
  frontmatter + wizard state make the full retained x10 set
  universal-true for every Grand Master character, so a gate would
  be tautological (B16 retained census-0 ruling).
- Sun Thane tier: coded ONLY as the entry gates above (sole inbounds
  to the invocation sects 273 Slow Fall / 133 Breathe Water / 29
  Slow Fall / 312 electrical protection / 223 Mindfort / 155 Kai
  Exorcism asserted); no in-sect election hooks invented. Amounts
  Slow Fall 3 ft/sec + Breathe Water 10 min recorded, 0 sect
  mechanics; Animal command-sleep + GP water-temperature
  invocations 0; Kai-blast player invocations 0 (enemy-side scope
  sentences only). Sect155 stays unconditional in-sect (its sole
  inbound is the gated sect332 leg).
- Two-handed gate sects67/137: P1 setter flag kept, bonus form
  REWRITTEN at R1 (qualified GWM+SunKnight+ normal bonus incl
  two-handed; unqualified bonus only via a held 1H weapon).
- Sommerswerd-bar sects23/50/239/242/275 + win branches sects
  35/281->173, 96/287->238: setters/win branches kept after full-book
  Sommerswerd scan (bar census exact; sect303 Plane +4 fn ruled
  deferred-no-hook, B16 sect60 precedent); Somm bonus terms while
  barred suppressed at R1.
- Psi/Kai immunity setter shapes (30 psi / 5 kai / 2 double /
  0 kai-half) re-verified vs source wording; helper shapes stand.

Section numbers and Ink code templates only. Emitted Ink uses bare
**bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P5:` skip explicit ops.
Fails loudly (exit 1) if missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK17 = HERE.parent
FULL = BOOK17 / "build" / "full"
CHUNKS = book_paths(BOOK17).chunks
RULES = BOOK17 / "rules.ink"

MARKER = "// P5:"

BOW1 = "b17_bow_held() == 1 and b17_has_quiver == 1 and b17_arrows >= 1"


def _gm(d):
    return "b17_has_gm(%s) == 1" % d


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
GUARD = "b17_is_guardian() == 1"
SK = "b17_is_sun_knight() == 1"
SL = "b17_is_sun_lord() == 1"
ST = "b17_is_sun_thane() == 1"
SOMM = "has_sommerswerd() == 1"

# Gate legs formalized at P5: (sid, target, condition, kind).
# kind: gm / gm-guardian / gm-sunknight / gm-sunlord / gm-sunthane /
# rank-sunthane / gm-below-sunlord / somm / item.
LEGS = [
    (2, 279, KSU + " and " + GUARD, "gm-guardian"),
    (9, 325, KS, "gm"),
    (20, 136, KA, "gm"),
    (26, 267, KS + " and " + GUARD, "gm-guardian"),
    (28, 219, SOMM, "somm"),
    (32, 136, KA, "gm"),
    (37, 208, ASS, "gm"),
    (40, 164, SOMM, "somm"),
    (54, 262, TE, "gm"),
    (57, 339, SOMM, "somm"),
    (58, 208, ASS, "gm"),
    (59, 15, TE + " and " + SL, "gm-sunlord"),
    (59, 176, KA, "gm"),
    (59, 337, AM, "gm"),
    (71, 175, GN, "gm"),
    (78, 346, SOMM, "somm"),
    (90, 113, SOMM, "somm"),
    (90, 296, "b17_has_power_spike == 1", "item"),
    (95, 229, GP, "gm"),
    (105, 272, GH, "gm"),
    (115, 160, SOMM, "somm"),
    (117, 39, GH + " and " + SL, "gm-sunlord"),
    (117, 61, KA, "gm"),
    (122, 325, KS, "gm"),
    (136, 273, ST, "rank-sunthane"),
    (139, 217, KA, "gm"),
    (139, 81, MM, "gm"),
    (143, 136, KA, "gm"),
    (161, 133, KA + " and " + ST, "gm-sunthane"),
    (163, 208, ASS, "gm"),
    (170, 92, MM, "gm"),
    (170, 121, KA, "gm"),
    (196, 29, KA + " and " + ST, "gm-sunthane"),
    (196, 326, TE + " and " + SL, "gm-sunlord"),
    (203, 136, KA, "gm"),
    (205, 347, ASS, "gm"),
    (221, 167, SOMM, "somm"),
    (227, 347, ASS, "gm"),
    (241, 53, KA + " and " + SK, "gm-sunknight"),
    (247, 208, ASS, "gm"),
    (249, 333, TE, "gm"),
    (254, 123, KSU + " and " + SL, "gm-sunlord"),
    (254, 216, KSU + " and b17_is_sun_lord() == 0", "gm-below-sunlord"),
    (261, 160, SOMM, "somm"),
    (294, 341, SOMM, "somm"),
    (332, 155, DEL + " and " + ST, "gm-sunthane"),
    (64, 238, SOMM, "somm"),
    (339, 101, "b17_has_korlinium == 1", "item"),
]

# Generic draft Use-it labels on P5-gated legs -> named labels
# (applied before the regex gate ops capture the label; B16 P10 pattern).
RENAMES = [
    (20, "Use it.", "Use Kai-alchemy.", 136),
    (32, "Use it.", "Use Kai-alchemy.", 136),
    (59, "Use it.", "Use Kai-alchemy.", 176),
    (59, "Use it (2).", "Use Animal Mastery.", 337),
    (71, "Use it.", "Use Grand Nexus.", 175),
    (117, "Use it.", "Use Kai-alchemy.", 61),
    (139, "Use it.", "Use Kai-alchemy.", 217),
    (139, "Use it (2).", "Use Magi-magic.", 81),
    (143, "Use it.", "Use Kai-alchemy.", 136),
    (170, "Use it.", "Use Magi-magic.", 92),
    (170, "Use it (2).", "Use Kai-alchemy.", 121),
    (203, "Use it.", "Use Kai-alchemy.", 136),
    (221, "Use it.", "Use the Sommerswerd.", 167),
    # R1 honesty sweep (B16 R1/R3 pattern): bare [Do not.]/[Not.] complements,
# R2: decliner clauses on the named complements lacking them (x17) +
# sect330 rank-named gated/complement pair + sect254 below-leg rank
# named + sects300/309 complements (sect136 rank leg kept at R2,
# elective Slow Fall disjunct added at R3).
    # unnamed possession complements, rank-vague complements, anaphoric
    # Use-it legs on P2-kept gates, vague neither/choose-not complements.
    (6, "Do not.", "Do not fire your Bow.", 64),
    (103, "Do not.", "Do not fire your Bow.", 64),
    (120, "Do not.", "Do not fire your Bow.", 64),
    (225, "Do not.", "Do not possess a Rope or choose not to use it.", 344),
    (149, "Not.", "Never been to the Isle of Ghosts in a previous Lone Wolf adventure.", 80),
    (160, "Not.", "Never been to the Isle of Ghosts in a previous Lone Wolf adventure.", 80),
    (349, "Not.", "Never been to the Isle of Ghosts in a previous Lone Wolf adventure.", 80),
    (150, "Not.", "Never been to the Plane of Darkness in a previous Lone Wolf adventure.", 227),
    (22, "Did not.", "Did not take part in the Battle of Cetza or visit Darke in a previous adventure.", 129),
    (22, "Took part in the Battle of Cetza or have visited the city of Darke in any previous.", "Took part in the Battle of Cetza or visited Darke in a previous adventure.", 305),
    (1, "Do not possess this Special Item.", "Do not possess the Platinum Amulet or choose not to use it.", 282),
    (40, "Do not possess this Special Item.", "Do not possess the Sommerswerd or choose not to use it.", 128),
    (57, "Do not possess this Special Item.", "Do not possess the Sommerswerd or choose not to use it.", 220),
    (78, "Do not possess this Special Item.", "Do not possess the Sommerswerd or choose not to use it.", 170),
    (115, "Do not possess this Special Item.", "Do not possess the Sommerswerd or choose not to use it.", 43),
    (261, "Do not possess this Special Item.", "Do not possess the Sommerswerd or choose not to use it.", 43),
    (294, "Do not possess this Special Item.", "Do not possess the Sommerswerd or choose not to use it.", 75),
    (98, "Do not possess this Special Item.", "Do not possess the Green Gem or choose not to use it.", 237),
    (199, "Do not possess this Special Item.", "Do not possess the Onyx Key or choose not to use it.", 71),
    (339, "Do not possess this Special Item.", "Do not possess the Korlinium Scabbard or choose not to use it.", 194),
    (28, "Do not possess this Special Item or choose not to use it.", "Do not possess the Sommerswerd or choose not to use it.", 89),
    (221, "Do not possess this Special Item or choose not to use it.", "Do not possess the Sommerswerd or choose not to use it.", 130),
    (64, "Do not possess this Special Item or choose not to use it.", "Do not possess the Sommerswerd or choose not to use it.", 125),
    (54, "Do not possess this Discipline.", "Do not possess Telegnosis or choose not to use it.", 25),
    (249, "Do not possess this Discipline.", "Do not possess Telegnosis or choose not to use it.", 17),
    (105, "Do not possess this Discipline.", "Do not possess Grand Huntmastery or choose not to use it.", 241),
    (205, "Do not possess this Discipline.", "Do not possess Assimilance or choose not to use it.", 38),
    (227, "Do not possess this Discipline.", "Do not possess Assimilance or choose not to use it.", 38),
    (266, "Do not possess this Discipline.", "Do not possess Grand Pathsmanship or choose not to use it.", 107),
    (37, "Do not possess this skill.", "Do not possess Assimilance or choose not to use it.", 26),
    (58, "Do not possess this skill.", "Do not possess Assimilance or choose not to use it.", 26),
    (163, "Do not possess this skill.", "Do not possess Assimilance or choose not to use it.", 26),
    (247, "Do not possess this skill.", "Do not possess Assimilance or choose not to use it.", 26),
    (9, "Do not possess this Grand Master Discipline.", "Do not possess Kai-screen or choose not to use it.", 245),
    (122, "Do not possess this Grand Master Discipline.", "Do not possess Kai-screen or choose not to use it.", 245),
    (95, "Do not possess mastery of this Discipline.", "Do not possess Grand Pathsmanship or choose not to use it.", 278),
    (141, "Do not possess mastery of this Discipline.", "Do not possess Telegnosis or choose not to use it.", 226),
    (15, "Do not possess this Backpack Item.", "Do not possess a Rope or choose not to use it.", 210),
    (26, "Do not possess this skill or have yet to reach this level of Kai Mastery.", "Do not possess Kai-screen as a Guardian or higher, or choose not to use it.", 2),
    (117, "Do not possess these Disciplines or choose not to use them.", "Do not possess Grand Huntmastery (Sun Lord) or Kai-alchemy or decline either.", 233),
    (2, "Yet to attain this level of Kai Mastery.", "Do not possess Kai-surge as a Guardian or higher, or choose not to use it.", 31),
    (106, "Yet to attain this level of Kai Mastery.", "Do not possess Grand Huntmastery as a Sun Lord or higher, or choose not to use it.", 127),
    (136, "Yet to attain this level of Kai Mastery.", "Have not reached the rank of Sun Thane or choose not to use Slow Fall.", 49),
    (152, "Yet to reach this level of Kai Mastery.", "Do not possess Grand Huntmastery as a Sun Lord or higher, or choose not to use it.", 122),
    (165, "Yet to reach this level of Kai Mastery.", "Do not possess Grand Huntmastery as a Sun Lord or higher, or choose not to use it.", 122),
    (254, "Kai-surge but have yet to attain this level of Kai Mastery.", "Kai-surge but have yet to attain the rank of Sun Lord or higher.", 216),
    (300, "Do not possess the Discipline of Kai-screen.", "Do not possess the Discipline of Kai-screen or choose not to use it.", 24),
    (309, "Do not possess any Sabito.", "Do not possess any Sabito or choose not to use it.", 274),
    (161, "Yet to attain this level of Kai Mastery.", "Do not possess Kai-alchemy as a Sun Thane, or choose not to use it.", 309),
    (196, "Yet to attain the relevant levels of Kai Mastery.", "Do not possess Kai-alchemy (Sun Thane) or Telegnosis (Sun Lord), or decline either.", 225),
    (241, "Yet to attain this level of Kai Mastery.", "Do not possess Kai-alchemy as a Sun Knight or higher, or choose not to use it.", 185),
    (272, "Yet to attain this level of Kai Mastery.", "Do not possess Kai-alchemy as a Sun Knight or higher, or choose not to use it.", 3),
    (253, "Yet to attain this level of Kai Mastery.", "Do not possess Grand Huntmastery as a Sun Thane, or choose not to use it.", 184),
    (332, "Yet to attain this level of Kai Mastery.", "Do not possess Deliverance as a Sun Thane, or choose not to use it.", 291),
    (343, "Yet to reach his level of Kai Mastery.", "Do not possess Grand Huntmastery as a Sun Lord or higher, or choose not to use it.", 122),
    (171, "Use it.", "Use Kai-alchemy.", 112),
    (192, "Use it.", "Use Kai-alchemy.", 136),
    (8, "Use it (2).", "Use Kai-surge.", 96),
    (52, "Use it (2).", "Use Kai-surge.", 96),
    (265, "Use it (2).", "Use Kai-surge.", 96),
    (171, "Use it (2).", "Use Magi-magic.", 46),
    (28, "Use it in your defence.", "Use the Sommerswerd in your defence.", 219),
    (64, "Use it (Danger!).", "Use the Sommerswerd (Danger!).", 238),
    (71, "Choose not to use it.", "Do not possess Grand Nexus or choose not to use it.", 19),
    (170, "Choose not to use them.", "Do not possess Kai-alchemy or Magi-magic or choose not to use either.", 135),
    (171, "Choose not to use them.", "Do not possess Kai-alchemy or Magi-magic or choose not to use either.", 148),
    (8, "Choose not to use either of the above.", "Do not possess a Bow, Quiver and Arrow or Kai-surge, or choose not to use either.", 64),
    (52, "Choose not to use either of the above.", "Do not possess a Bow, Quiver and Arrow or Kai-surge, or choose not to use either.", 64),
    (265, "Use neither of the above.", "Do not fire your Bow or use Kai-surge.", 64),
    (330, "Use neither.", "Do not fire your Bow or use Kai-surge as a Guardian or higher, or decline either.", 60),
    (90, "Neither of these Special Items (Danger!).", "Do not possess the Sommerswerd or the Power Spike or decline either (Danger!).", 215),
    (139, "Neither of these Disciplines or choose not to use them.", "Do not possess Kai-alchemy or Magi-magic or choose not to use either.", 74),
    (180, "Do not have or choose not to use the Disciplines.", "Do not possess the Onyx Key, Kai-alchemy or Grand Nexus, or decline any.", 268),
    (59, "Choose not to use any of the above Disciplines.", "Do not possess Telegnosis (Sun Lord), Kai-alchemy or Animal Mastery or decline them.", 27),
    (330, "Make use of this Discipline.", "Kai-surge and have reached the rank of Kai Grand Guardian or higher.", 234),
    (180, "Use one of these Disciplines.", "Use Kai-alchemy or Grand Nexus.", 86),
    # R3: sect136 elective Slow Fall disjunct (destination edit above,
    # supersedes R2 kept rank leg; B16 R3 rank-complement pattern);
    # sects24/283 draft bow complements promised a Bow shot to sect115;
    # sect254 complement standardised; sect117 Sun Lord-or-higher;
    # sects85/234 sibling-resolved anaphora; retained mind legs named
    # Psi-surge (sect336 narration) x5.
    (24, "Choose not to evade them or make use of a Bow.", "Neither evade them nor fire your Bow.", 115),
    (283, "Choose not to evade them or make use of a Bow.", "Neither evade them nor fire your Bow.", 115),
    (254, "Do not possess Kai-surge or decide against using this Discipline.", "Do not possess Kai-surge or choose not to use it.", 294),
    (117, "The Discipline of Grand Huntmastery and have reached the rank of Sun Lord.", "The Discipline of Grand Huntmastery and have reached the rank of Sun Lord or higher.", 39),
    (85, "Evade them.", "Evade these undead foes.", 247),
    (234, "Stand and fight them.", "Stand and fight these ghoulish attackers.", 35),
    (174, "Choose instead to use your Magnakai mind Disciplines upon the guards.", "Use Psi-surge upon the guards.", 336),
    (222, "Choose instead to use your Magnakai mind Disciplines upon the guards.", "Use Psi-surge upon the guards.", 336),
    (258, "Choose instead to use your Magnakai mind Disciplines upon the guards.", "Use Psi-surge upon the guards.", 336),
    (262, "Choose instead to use your Magnakai mind Disciplines upon the guards.", "Use Psi-surge upon the guards.", 336),
    (306, "Choose instead to use your Magnakai mind Disciplines upon the guards.", "Use Psi-surge upon the guards.", 336),
]

DANGER = {90: 215}  # R1: sect64->238 gated at P5, sole ungated-coded danger leg
PURE_DEATH = {5, 55, 65, 72, 99, 134, 173, 178, 212, 215, 238, 257,
              269, 316, 319, 328}

# Already-gated legs preserved (P2 discipline/tier + item possession).
ALREADY_GATED = [
    (8, "b17_has_gm(KaiSurge) == 1"),
    (52, "b17_has_gm(KaiSurge) == 1"),
    (106, "b17_has_gm(GrandHuntmastery) == 1 and b17_is_sun_lord() == 1"),
    (141, "b17_has_gm(Telegnosis) == 1"),
    (152, "b17_has_gm(GrandHuntmastery) == 1 and b17_is_sun_lord() == 1"),
    (165, "b17_has_gm(GrandHuntmastery) == 1 and b17_is_sun_lord() == 1"),
    (171, "b17_has_gm(KaiAlchemy) == 1"),
    (171, "b17_has_gm(MagiMagic) == 1"),
    (180, "b17_has_gm(KaiAlchemy) == 1 or b17_has_gm(GrandNexus) == 1"),
    (192, "b17_has_gm(KaiAlchemy) == 1"),
    (253, "b17_has_gm(GrandHuntmastery) == 1 and b17_is_sun_thane() == 1"),
    (265, "b17_has_gm(KaiSurge) == 1"),
    (266, "b17_has_gm(GrandPathsmanship) == 1"),
    (272, "b17_has_gm(KaiAlchemy) == 1 and b17_is_sun_knight() == 1"),
    (300, "b17_has_gm(KaiScreen) == 1 and b17_is_sun_thane() == 1"),
    (300, "b17_has_gm(KaiScreen) == 1 and b17_is_sun_thane() == 0"),
    (330, "b17_has_gm(KaiSurge) == 1 and b17_is_guardian() == 1"),
    (343, "b17_has_gm(GrandHuntmastery) == 1 and b17_is_sun_lord() == 1"),
    (1, "b17_has_platinum_amulet == 1"),
    (15, "b17_has_rope == 1"),
    (98, "b17_has_green_gem == 1"),
    (180, "b17_has_onyx_key == 1"),
    (199, "b17_has_onyx_key == 1"),
    (225, "b17_has_rope == 1"),
    (309, "b17_has_sabito == 1"),
]

# P4 fire legs + erases preserved.
FIRE_LEGS = [(6, 287), (8, 287), (24, 244), (52, 287), (103, 287),
             (120, 287), (265, 287), (283, 244), (330, 281)]
ERASE_TARGETS = [244, 281, 287]

# Discipline legs beside bow legs (P2-kept, P5-audited preserved).
BOW_SIBLING_LEGS = [(8, 96, "b17_has_gm(KaiSurge) == 1"),
                    (52, 96, "b17_has_gm(KaiSurge) == 1"),
                    (265, 96, "b17_has_gm(KaiSurge) == 1"),
                    (330, 234, "b17_has_gm(KaiSurge) == 1 and b17_is_guardian() == 1")]

# History positive legs ruled open (no completed-books state).
HISTORY_LEGS = [(22, 305), (149, 311), (150, 205), (160, 311), (349, 311)]
# Retained mind-discipline legs ruled open (universal-true).
MIND_LEGS = [(174, 336), (222, 336), (258, 336), (262, 336), (306, 336)]
# Sun Thane invocation targets: sole inbound = the tier gate sid.
SUN_THANE_INBOUND = {29: [196], 133: [161], 155: [332], 223: [300],
                     273: [136], 312: [253]}


def _note(cond, kind):
    if kind == "gm-guardian":
        return "discipline+Guardian gate (open fallback kept)"
    if kind == "gm-sunknight":
        return "discipline+SunKnight gate (open fallback kept)"
    if kind == "gm-sunlord":
        return "discipline+SunLord gate (open fallback kept)"
    if kind == "gm-sunthane":
        return "discipline+SunThane gate (open fallback kept)"
    if kind == "rank-sunthane":
        return "SunThane rank-only gate (open fallback kept)"
    if kind == "gm-below-sunlord":
        return "discipline-below-SunLord gate (open fallback kept)"
    if kind == "somm":
        return "Sommerswerd possession gate (open sibling kept)"
    if kind == "item":
        return "item possession gate (open sibling kept)"
    m = re.search(r"b17_has_gm\((\w+)\)", cond)
    return "discipline gate %s (open fallback kept)" % (m.group(1) if m else cond)


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    for sid, old, new, tgt in RENAMES:
        # R1: regex op tolerates an optional P2 gate prefix on the leg
        # (renames on already-gated legs, e.g. sects8/171/180/330).
        pat = r"\+ (\{[^}]*\} )?\[" + re.escape(old) + r"\] \*\*" + re.escape(old) + r"\*\* -> sect%d" % tgt
        repl = r"+ \1[" + new + r"] **" + new + r"** -> sect%d" % tgt
        add(sid, ("regex", pat, repl))
    _legs_sids = {sid for sid, _t, _c, _k in LEGS}
    for sid in sorted({s for s, _o, _n, _t in RENAMES} - _legs_sids):
        patches.setdefault(sid, []).insert(0, ("str", "=== sect%d ===\n" % sid,
            "=== sect%d ===\n// P5: R1 label honesty renames (open fallbacks kept)\n" % sid))
    seen = set()
    for sid, tgt, cond, kind in LEGS:
        pat = r"\+ \[([^\]]+)\] \*\*\1\*\* -> sect%d" % tgt
        head = ""
        if sid not in seen:
            seen.add(sid)
            head = "// P5: %s\n" % _note(cond, kind)
        repl = head + r"+ {%s} [\1] **\1** -> sect%d" % (cond, tgt)
        add(sid, ("regex", pat, repl))
    return patches


PATCHES = build_patches()
GATE_SIDS = sorted({sid for sid, _t, _c, _k in LEGS})


def _target_of(line):
    m = re.search(r"->\s*sect(\d+)", line)
    return int(m.group(1)) if m else -1


def choice_line(knot, tgt):
    for ln in knot.splitlines():
        s = ln.strip()
        if s.startswith("+") and _target_of(s) == tgt:
            return s
    return ""


def sect_choices(knot):
    return [ln.strip() for ln in knot.splitlines()
            if ln.strip().startswith("+") and "-> sect" in ln.strip()]


def _seg(text, start_marker, end_marker="===",):
    i = text.find(start_marker)
    if i < 0:
        return ""
    j = text.find(end_marker, i + len(start_marker))
    return text[i:j if j >= 0 else len(text)]


def _inbound(tables, tgt):
    out = []
    for sid, k in sorted(tables.items()):
        for ln in k.splitlines():
            m = re.search(r"->\s*sect(\d+)\b", ln)
            if m and int(m.group(1)) == tgt:
                out.append(sid)
                break
    return out


def main():
    errors = []
    gen = 0
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P5 marker (bug)",
                              draft_hint="run draft.py --book 17 first (then enrich_p1..p4)")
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
    # Gate verify: gate + divert preserved per leg.
    for sid, tgt, cond, _kind in LEGS:
        gen += 1
        cl = choice_line(tables.get(sid, ""), tgt)
        if not cl.startswith("+ {%s} [" % cond):
            errors.append(f"sect{sid} gate missing (->sect{tgt}: {cond})")
        if _target_of(cl) != tgt:
            errors.append(f"sect{sid} divert {tgt} missing (no-divert rule)")
    # Open fallback kept in every P5-gated knot.
    for sid in GATE_SIDS:
        gen += 1
        choices = sect_choices(tables.get(sid, ""))
        if choices and all(re.match(r"\+\s*\{", c) for c in choices):
            errors.append(f"sect{sid} fallback gated (want open fallback)")
        if not any(c.startswith("+ [") for c in choices):
            errors.append(f"sect{sid} no ungated open choice remains (safe-leg rule)")
    # Renames landed (generic labels gone on renamed legs).
    for sid, _old, new, tgt in RENAMES:
        gen += 1
        if ("[%s]" % new) not in choice_line(tables.get(sid, ""), tgt):
            errors.append(f"sect{sid} named label {new} missing on ->sect{tgt}")
    # Already-gated legs preserved (P2 discipline/tier + item).
    for sid, frag in ALREADY_GATED:
        gen += 1
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} already-gated leg missing ({frag}; P5 must preserve)")
    # Bow-sibling discipline legs preserved exact.
    for sid, tgt, cond in BOW_SIBLING_LEGS:
        gen += 1
        cl = choice_line(tables.get(sid, ""), tgt)
        if not cl.startswith("+ {%s} [" % cond):
            errors.append(f"sect{sid}->{tgt} bow-sibling discipline gate drift ({cond})")
    # Retained never gates a choice (census: ruled universal-true);
    # END never gates a choice (census 0).
    for sid, k in sorted(tables.items()):
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+ {") and "-> sect" in s:
                gen += 1
                if "b17_has_retained" in s:
                    errors.append(f"sect{sid} retained-gated choice found (want none)")
                if "lw_end" in s:
                    errors.append(f"sect{sid} END-gated choice found (census 0, want none)")
                if "b17_use_arrow" in s or "b17_pay_gold" in s or "b17_lose_" in s:
                    errors.append(f"sect{sid} consume in gated choice line (want visibility-only)")
    # History legs kept open (no completed-books hook); no state invented.
    for sid, tgt in HISTORY_LEGS:
        gen += 1
        if not choice_line(tables.get(sid, ""), tgt).startswith("+ ["):
            errors.append(f"sect{sid} history leg ->sect{tgt} gated (want open no-hook ruling)")
    gen += 1
    for banned in ("b17_completed_books", "b17_history", "b17_plane",
                   "b17_isle_of_ghosts", "b17_cetza", "b17_ever_been",
                   "b17_has_been"):
        if banned in rules:
            errors.append(f"completed-books history state {banned} found in rules (want none)")
    if "veteran_mode == 1" in rules and "b17_has_gm" not in _seg(rules, "=== function b17_wiz_reset() ==="):
        gen += 1  # veteran_mode is the wizard-path flag only (no gate use below)
    # Retained mind legs kept open; retained set universal-true in rules.
    for sid, tgt in MIND_LEGS:
        gen += 1
        if not choice_line(tables.get(sid, ""), tgt).startswith("+ ["):
            errors.append(f"sect{sid} mind leg ->sect{tgt} gated (want retained open ruling)")
        if not choice_line(tables.get(sid, ""), 243).startswith("+ ["):
            errors.append(f"sect{sid} bare-hands sibling 243 gated/missing (want open)")
    seg = _seg(rules, "VAR retained = (")
    gen += 1
    if seg.count("Ret") < 10 or "RetPsiSurge" not in seg or "RetNexus" not in seg:
        errors.append("rules retained x10 VAR not full (mind-leg ruling depends on it)")
    # Sun Thane: sole-inbound entry gates; sect155 unconditional in-sect.
    for tgt, want in sorted(SUN_THANE_INBOUND.items()):
        gen += 1
        got = _inbound(tables, tgt)
        if got != want:
            errors.append(f"sect{tgt} inbound {got} (want sole tier-gate inbound {want})")
    gen += 1
    k155 = tables.get(155, "")
    if ("Restored {lw_end_max - r17155} ENDURANCE to original level." not in k155
            or "b17_is_sun_thane()" in k155):
        errors.append("sect155 restore shape drifted or in-sect SunThane gate found (want unconditional P3 coding, entry-gated only)")
    # Sun Thane elections: no coded helpers/choice lines (census 0 in-sect invocations).
    gen += 1
    for banned in ("b17_kai_blast", "b17_mindfort", "b17_slow_fall",
                   "b17_breathe_water", "b17_command_sleep"):
        if banned in rules:
            errors.append(f"Sun Thane election helper {banned} found (want no-code, entry gates only)")
    for sid, k in sorted(tables.items()):
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+") and "blast" in s.lower():
                gen += 1
                errors.append(f"sect{sid} blast election choice found (census 0)")
    # Two-handed R1 shape: qualified (GWM+SunKnight+) normal bonus incl 2H;
    # unqualified bonus only via held 1H (gwm_has_1h / has_1h). Setters old.
    gen += 1
    seg = _seg(rules, "=== function b17_bonus_weaponmastery() ===")
    for frag in ("b17_twohand_gate == 1:",
                 "b17_has_gm(GrandWeaponmastery) == 1 and b17_is_sun_knight() == 1",
                 "b17_gwm_has_melee() == 1", "b17_gwm_has_1h() == 1",
                 "b17_has_1h() == 1"):
        if frag not in seg:
            errors.append(f"two-handed R1 clause missing ({frag})")
    segg1h = _seg(rules, "=== function b17_gwm_has_1h() ===")
    for frag in ("weapons ? Axe", "weapons ? Sword", "weapons ? Dagger",
                 "weapons ? Mace", "weapons ? Warhammer", "weapons ? BoneSword",
                 "b17_somm_barred == 0", "b17_spike_dagger == 1"):  # R3 parity terms
        if frag not in segg1h:
            errors.append(f"b17_gwm_has_1h token missing ({frag}; R1 shape)")
    for frag in ("weapons ? Broadsword", "weapons ? Quarterstaff", "weapons ? Spear"):
        if frag in segg1h:
            errors.append(f"b17_gwm_has_1h wrongly counts 2H token ({frag}; R1 shape)")
    seg1h = _seg(rules, "=== function b17_has_1h() ===")
    for frag in ("weapons ? Axe", "weapons ? Sword", "weapons ? Dagger",
                 "weapons ? Mace", "weapons ? Warhammer", "weapons ? BoneSword",
                 "has_sommerswerd() == 1 and b17_somm_barred == 0", "b17_spike_dagger == 1", "special ? MagicSpear",  # R3 parity terms
                 "GWM_Broadsword"):
        if frag == "GWM_Broadsword":
            if frag not in rules:
                errors.append("rules GWM_Broadsword slot missing (2H kit check)")
        elif frag not in seg1h:
            errors.append(f"b17_has_1h token missing ({frag}; P5 token audit)")
    for frag in ("weapons ? Broadsword", "weapons ? Quarterstaff", "weapons ? Spear"):
        if frag in seg1h:
            errors.append(f"b17_has_1h wrongly counts 2H token ({frag})")
    for sid in (67, 137):
        gen += 1
        if tables.get(sid, "").count("~ b17_twohand_gate = 1") != 1:
            errors.append(f"sect{sid} twohand setter want x1 (P1 drift)")
    if rules.count("~ b17_twohand_gate = 0") != 2:
        errors.append(f"rules twohand clears {rules.count('~ b17_twohand_gate = 0')}x (want 2: combat exit + reset)")
    # Sommerswerd-bar held: setters, suppression term, win branches.
    for sid in (23, 50, 77, 239, 242, 275):  # R3: +77 conditional spike-fight bar
        gen += 1
        if tables.get(sid, "").count("~ b17_somm_barred = 1") != 1:
            errors.append(f"sect{sid} somm-bar setter want x1 (P1 drift)")
    if rules.count("~ b17_somm_barred = 0") != 2:
        errors.append(f"rules somm-bar clears {rules.count('~ b17_somm_barred = 0')}x (want 2)")
    seg = _seg(rules, "=== function b17_effective_cs(immune_mb) ===")
    gen += 1
    if "b17_somm_barred == 1" not in seg or "cs = cs - 8" not in seg:
        errors.append("rules somm-bar -8 suppression term missing (P1 drift)")
    for sid in (35, 281):
        gen += 1
        k = tables.get(sid, "")
        if ("{ has_sommerswerd() == 1:" not in k or "-> sect173" not in k
                or "-> sect293" not in k
                or k.find("-> sect173") > k.find("-> sect293")):
            errors.append(f"sect{sid} Somm win-branch shape drifted (P5 kept ruling)")
    for sid in (96, 287):
        gen += 1
        k = tables.get(sid, "")
        if ("{ has_sommerswerd() == 1:" not in k or "-> sect238" not in k
                or "b17_win_rounds" not in k
                or k.find("-> sect238") > k.find("b17_win_rounds")):
            errors.append(f"sect{sid} Somm-used precedence drifted (want 238 before win-rounds split)")
    # Sect303 Somm Plane +4: deferred-no-hook (non-combat knot, no term coded).
    gen += 1
    if "-> combat" in tables.get(303, "") or "-> sect95" not in tables.get(303, ""):
        errors.append("sect303 shape drifted (want non-combat transit ->95, Plane fn no-hook)")
    if "b17_somm_plane" in rules or "plane_of_darkness" in rules:
        errors.append("Somm Plane term found in rules (want deferred-no-hook)")
    # Immunity setter shapes stand (P1 census re-verified).
    gen += 1
    def _setters(frag):
        return sorted(sid for sid, k in tables.items() if frag in k)
    if _setters("~ b17_psi_immune = 1") != [35, 42, 43, 45, 53, 77, 96, 111, 121, 125, 130, 132, 142, 145, 154, 167, 214, 216, 230, 237, 260, 264, 277, 278, 281, 287, 288, 308, 310, 341]:
        errors.append("psi_immune setter census drift (want P1 30 sects)")
    if _setters("~ b17_kai_immune = 1") != [35, 130, 167, 264, 281]:
        errors.append("kai_immune setter census drift (want P1 5 sects)")
    if _setters("~ b17_psychic_double = 1") != [31, 279]:
        errors.append("psychic_double setter census drift (want [31, 279])")
    if _setters("b17_kai_half = 1") != []:
        errors.append("kai_half setter found (want 0, source halve census 0)")
    seg = _seg(rules, "=== function b17_psi_active(immune_mb) ===")
    if "b17_psi_immune == 1" not in seg or "b17_kai_immune == 1" not in seg:
        errors.append("rules psi_active immunity terms missing (P1 shape drift)")
    seg = _seg(rules, "=== function b17_kai_active(immune_mb) ===")
    gen += 1
    if "b17_kai_immune == 1" not in seg:
        errors.append("rules kai_active immunity term missing (P1 shape drift)")
    # Danger final: sect90 ungated-coded (sole final danger leg); sect64->238
    # R1 gated on the Sommerswerd with (Danger!) suffix kept (source
    # possession-conditional; supersedes P6 judgment-(a) KEEP).
    for sid, tgt in sorted(DANGER.items()):
        gen += 1
        cl = choice_line(tables.get(sid, ""), tgt)
        if not cl or cl.startswith("+ {"):
            errors.append(f"sect{sid} danger leg {tgt} gated/missing (want ungated-coded)")
        if "(Danger!)" not in cl:
            errors.append(f"sect{sid} danger suffix missing")
    gen += 1
    if not choice_line(tables.get(64, ""), 125).startswith("+ ["):
        errors.append("sect64 sibling 125 gated/missing (want open)")
    cl64 = choice_line(tables.get(64, ""), 238)
    if not cl64.startswith("+ {has_sommerswerd() == 1} [") or "(Danger!)" not in cl64:
        errors.append(f"sect64 R1 Somm gate missing on ->238 ({cl64[:60]}; want gated Danger! leg)")
    # No gated choice leg targets a pure-death terminal except R1 sect64->238.
    for sid, k in sorted(tables.items()):
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+ {") and "-> sect" in s:
                gen += 1
                if _target_of(s) in PURE_DEATH and not (sid == 64 and _target_of(s) == 238):
                    errors.append(f"sect{sid} gated leg ->sect{_target_of(s)} pure-death (census drift)")
    # Fully-gated scan: none justified in B17.
    gated_only = []
    for sid, k in sorted(tables.items()):
        choices = sect_choices(k)
        if choices and all(re.match(r"\+\s*\{", c) for c in choices):
            gated_only.append(sid)
    gen += 1
    if gated_only != []:
        errors.append(f"fully-gated knots {gated_only} (want [] in B17)")
    # Census reconciliation: gated sect-choice legs by class == 82 (R1: +sect64 Somm).
    n_bow = n_somm = n_item = n_disc = 0
    item_frags = ("b17_has_platinum_amulet == 1", "b17_has_rope == 1",
                  "b17_has_green_gem == 1", "b17_has_onyx_key == 1",
                  "b17_has_sabito == 1", "b17_has_power_spike == 1",
                  "b17_has_korlinium == 1")
    for sid, k in sorted(tables.items()):
        for ln in k.splitlines():
            s = ln.strip()
            if s.startswith("+ {") and "-> sect" in s:
                gen += 1
                if BOW1 in s:
                    n_bow += 1
                elif s.startswith("+ {%s}" % SOMM):
                    n_somm += 1
                elif any(f in s for f in item_frags):
                    n_item += 1
                else:
                    n_disc += 1
    if (n_bow, n_somm, n_item, n_disc) != (9, 10, 9, 54):
        errors.append(f"gated census bow/somm/item/disc = {(n_bow, n_somm, n_item, n_disc)} (want (9, 10, 9, 54) = 82)")
    # P4 bow preserved: fire-leg gates + 1 arrow erase per target.
    for sid, tgt in FIRE_LEGS:
        gen += 1
        cl = choice_line(tables.get(sid, ""), tgt)
        if not cl.startswith("+ {%s} [" % BOW1):
            errors.append(f"sect{sid}->{tgt} bow gate missing/drift (P5 must preserve P4)")
    for sid in ERASE_TARGETS:
        gen += 1
        if tables.get(sid, "").count("b17_use_arrow()") != 1:
            errors.append(f"sect{sid} arrow erase want 1x (P4 drift)")
    # P4 terminals preserved.
    for sid in sorted(PURE_DEATH):
        gen += 1
        k = tables.get(sid, "")
        if not re.search(r"->\s*game_over", k) or re.search(r"->\s*sect\d+", k):
            errors.append(f"sect{sid} pure-death terminal changed (P4 drift)")
    # Consumes audit (light): existing 0-safe meal guard kept; no new consume.
    gen += 1
    seg = _seg(rules, "=== function b17_require_meal() ===")
    if "~ meals = meals - 1" not in seg or "meals > 0" not in seg:
        errors.append("rules require_meal decrement/guard missing (P2 drift)")
    # Label audit for touched sids (<=85, no sect numbers, distinct).
    for sid in sorted(PATCHES):
        txt = tables.get(sid, "")
        labs = []
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+") and "[" in s and "->" in s:
                m = re.search(r"\[([^\]]*)\]", s)
                if m:
                    if m.group(1) != "Continue.":
                        labs.append(m.group(1))
                    if len(m.group(1)) > 85:
                        errors.append(f"sect{sid} label exceeds 85: {m.group(1)[:60]}...")
                    if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", m.group(1)):
                        errors.append(f"sect{sid} label has sect digits: {m.group(1)[:60]}")
        if len(labs) != len(set(labs)):
            errors.append(f"sect{sid} duplicate nav labels: {labs}")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p5: explicit patched={sorted(patched)} skipped={sorted(skipped)} generic={gen}")
    print("p5: gated census disc54 (plain33/tier21) somm10 item9 bow9 = 82; "
          "ruled-open history5 mind5 = 10; census total 92")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p5: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if sum(counts.values()) != 0:
        errors.append(f"P5 TODO remaining {sum(counts.values())} (want 0, P2 held)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
