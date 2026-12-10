#!/usr/bin/env python3
"""P5 deferred combat mechanics + formal gate audit for Book 20 (idempotent).

Re-derived for B20 from B20 source maintext/intra-sect sentences
(Dec 10; see decisions.log p5-*). Mirrors book19 enrich_p5 (B18 R3
psychic semantics, combat_temp whole-fight form, conditional-delta
shape, formal gate audit with generic-label renames, danger locks
held) for every shared shape; every sect number/stat/target/amount
below is B20-censused from Materials XHTML maintext, never copied
from B19. B20-new vs B19: a third immunity family (except-Kai-ray
only), the Sun Prince tier (11 disciplines) with Kai-ray as the one
mechanically coded tier power, Skarn-Ska's general +5 (sect50 record
sentence), and rank-band exhaustive knots sects21/59.

Psychic immunity, THREE distinct families (source combat-block
sentences, verified per sect Dec 10; setters sect-side immediately
before each combat call, all flags cleared by b20_clear_combat_flags
at every clone exit):
- family-A except-Kai-blast/Kai-ray x11 [24,46,64,74,185,193,226,
  234,299,304,345] -> ~ b20_psi_immune = 1: Kai-surge +8 toggle
  blocked (b20_kai_active tests psi_immune), retained Psi-surge
  blocked, retained Mindblast +2 blocked; GM Kai-blast +4 branch
  stays open (source excepts Kai-blast; B18 R3/B19 form) and Kai-ray
  stays open (combat-clone guard tests kai_immune only).
- family-C except-Kai-ray-only x3 [30,94,197] (Avagnids) ->
  ~ b20_ray_only = 1: additionally blocks the GM Kai-blast +4 branch;
  Kai-ray remains usable. Coded distinctly, never merged with A.
- family-B immune-to-all x4 [32,147,254,310] -> ~ b20_kai_immune = 1:
  Kai-surge, Kai-blast, Psi-surge, Mindblast AND Kai-ray all blocked.
- sect45 non-combat: ruled narrative (no coded psychic mechanic in
  the knot to suppress; the immunity failure outcome is the drafted
  divert ->161; sect62 RNT band kept as coded at P1).
Deliverance (+20 heal self) is unaffected by every flag (not a
psychic attack bonus in b20_bonus_psychic; B19 precedent).

Kai-ray (imprvdsc Sun Prince Kai-surge improvement; Sun Prince =
11 GM disciplines + KaiSurge discipline): once per combat, foe -15
END, self -4 END, barred at END <= 10 (guard lw_end > 10), blocked
only by the family-B kai_immune flag. Coded as a loop-gather choice
in all three combat clones (plain/temp/threshold): using it takes
the place of a combat round, so it is never combined with another
psychic form in the same round (source conjunction clause). Ray
kill -> win exit; self-loss death guard; used-flag reset at every
combat entry. Ray-kill/threshold exits are deliberately NOT
laumspur-tunnelled (tunnel census stays x2 at the plain+temp win
exits per enrich_p3; B19 duel-omission precedent).

Temp CS mods (whole-fight combat_temp form, B19 P5; deltas summed
sect-side where sentences stack):
- AnimalMastery +2 conditional x10 [24,30,46,94,193,197,226,299,
  304,345] (in 193 stacked under the blade +2; in 299 under the
  unconditional +3).
- BlueDiamond +3 conditional sects64/185 (stacked into the P1 Skarn
  delta64/delta185 blocks) + Skarn-Ska +2 (P1, kept).
- sect193 magical-blade +2 conditional on Sommerswerd-or-Skarn-Ska
  possession (sole inbound sect35, gated here on either sword).
- sect299 +3 unconditional (burning improved-mastery edge; sole
  inbound sect61 gated GWM+SunLord here).
- sects254/310 sword sentences: NO sect delta -- the "appropriate
  bonus whilst using your magical sword" is the global Sommerswerd
  bonus (toolkit +8 + P1 +4 = +12) / Skarn-Ska +5 (audit below),
  already in b20_effective_cs. TODOs cleared by that ruling."""

# (docstring continued in module body comments below)
import html
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK20 = HERE.parent
FULL = BOOK20 / "build" / "full"
CHUNKS = book_paths(BOOK20).chunks
RULES = BOOK20 / "rules.ink"

MARKER = "// P5:"

BOW1 = "b20_bow_held() == 1 and b20_has_quiver == 1 and b20_arrows >= 1"
BOW2F = ("b20_bow_held() == 1 and b20_has_quiver == 1 and b20_arrows >= 2")


def _gm(d):
    return "b20_has_gm(%s) == 1" % d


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
GUARD = "b20_is_guardian() == 1"
SK = "b20_is_sun_knight() == 1"
SL = "b20_is_sun_lord() == 1"
ST = "b20_is_sun_thane() == 1"
GT = "b20_is_grand_thane() == 1"
GC = "b20_is_grand_crown() == 1"
SP = "b20_is_sun_prince() == 1"
SOMM = "has_sommerswerd() == 1"
SKARN = "b20_has_skarn_ska == 1"
SWORD_OR = "(" + SOMM + " or " + SKARN + ")"
EDGED = ("(weapons ? Sword or weapons ? Broadsword or weapons ? Axe"
         " or weapons ? Dagger or weapons ? BoneSword or special ? Sommerswerd or"
         " b20_has_skarn_ska == 1)")
SUM57 = ("b20_has_nzapok_amulet == 1 and b20_has_kunae_ring == 1"
         " and b20_has_scarab_wingless_dragon == 1")

# Sub-docstring (census continued; kept as data comments for brevity
# in the header above -- see decisions.log p5-* for the full tables):
# - Markers (P1 marker-notes, no draft TODO): sect121 undead double
#   via double_eloss (Sommerswerd-gated in-clone; sole inbounds are
#   the Somm legs coded here); sects212/318 psychic double via
#   b20_psychic_double; sect282 ignore first 2 rounds via
#   b20_ignore_rounds = 2; threshold-stop sects64->344 / 185->70 via
#   the new combat_threshold clone (foe END <= 20 forced stop,
#   B19 form, result "win" falls through to the same win leg);
#   sect64 evade_rounds=3 CONFIRMED (after first three rounds,
#   evade ->155 wiring kept).
# - sect76: draft unconditional -2 corrected to the source Sun-Lord
#   conditional (lose 2 unless Sun Lord or higher).
# - sect48: Deliverance print corrected to the actual (cap-aware)
#   delta (B19 P3 restore-print form). Combat-clone Deliverance
#   prints held at the fixed +20 form per B19-final precedent.
# - Sun Prince tier gates-only (imprvdsc Sun Prince section:
#   AnimalMastery guise / Deliverance regeneration / Assimilance
#   illusory double / KaiSurge Kai-ray / KaiScreen sanctuary /
#   GrandHuntmastery movement control; all narrative except Kai-ray
#   above). Source "Sun Prince" choice legs: sect146 GrandNexus+
#   SunPrince->225, sect228 Assimilance+SunPrince->273 (P2-coded,
#   re-verified), sect329 GrandHuntmastery+SunPrince->16.
# - Formal gate audit (B19 P5 method): every source choice paragraph
#   scanned for possession/rank wording; positive legs gated,
#   complements kept open. NEW gates x81 coded here (plain
#   discipline, discipline+rank all tiers Guardian..SunPrince,
#   below-GrandCrown complements x5, Sommerswerd x8 legs incl.
#   Somm-or-Skarn x7 routes, rank-band partitions sects21/59 x3
#   each -- exhaustive, joining sects186/261). Pre-gated P2/P4
#   divert legs x44 re-verified exact, not double-coded (incl.
#   sect283 GC/rope/bow chain and sect336 trio, re-derived from
#   source at P5). Ruled open: history legs (sects47/48/63 previous-
#   book visits; no completed-books state exists) + danger locks
#   x25 (P4, unmoved; sect276 discipline siblings gated here, its
#   danger leg stays ungated) + notice leg sect239->172 + every
#   plain complement fallback.
# - Sommerswerd audit (p1-somm re-verified): +4 stacking in
#   b20_effective_cs held (gamerulz fn3 / sect90 fn8 wording; B18/
#   B19 stacking precedents). Source Somm census 15 sects classified
#   in decisions p5-somm-audit; Skarn-Ska general +5 coded at P5
#   from the sect50 record sentence (sect temps stack on it).
# - Rank-form verdict (sects57/247): "for every level above Kai
#   Grand Guardian" = gm_count - 5 for count > 5 (Guardian = 5
#   disciplines per imprvdsc/levels); P1 gc-5 form CONFIRMED.

# Gate legs newly gated at P5: (sid, target, condition, kind).
RANK_LOW = "b20_gm_count() <= 6"
RANK_MID = "b20_gm_count() >= 7 and b20_gm_count() <= 9"
LEGS = [
    (4, 92, AM, "gm"),
    (18, 249, KS, "gm"),
    (19, 76, TE, "gm"),
    (21, 187, RANK_LOW, "rank-band"),
    (21, 219, RANK_MID, "rank-band"),
    (21, 82, GC, "rank-band"),
    (22, 267, KSU + " and " + GUARD, "gm-guardian"),
    (26, 98, GN + " and " + GC, "gm-grandcrown"),
    (26, 294, MM, "gm"),
    (26, 135, KA, "gm"),
    (29, 108, SWORD_OR, "somm-or-skarn"),
    (35, 193, SWORD_OR, "somm-or-skarn"),
    (38, 247, KSU + " and " + SL, "gm-sunlord"),
    (38, 178, AM + " and " + ST, "gm-sunthane"),
    (40, 192, TE + " and " + SK, "gm-sunknight"),
    (49, 269, TE + " and " + GT, "gm-grandthane"),
    (58, 44, SWORD_OR, "somm-or-skarn"),
    (59, 187, RANK_LOW, "rank-band"),
    (59, 219, RANK_MID, "rank-band"),
    (59, 82, GC, "rank-band"),
    (61, 299, GWM + " and " + SL, "gm-sunlord"),
    (65, 208, KA, "gm"),
    (67, 263, GP, "gm"),
    (68, 121, SOMM, "somm"),
    (78, 49, "(" + TE + " and " + SL + ") or " + GP, "gm-or"),
    (81, 121, SOMM, "somm"),
    (85, 115, GP + " and " + GC, "gm-grandcrown"),
    (85, 334, GP + " and b20_is_grand_crown() == 0", "gm-below-grandcrown"),
    (97, 242, KS, "gm"),
    (98, 310, SWORD_OR, "somm-or-skarn"),
    (120, 76, TE, "gm"),
    (122, 73, KA + " and " + GC, "gm-grandcrown"),
    (122, 251, KA + " and b20_is_grand_crown() == 0", "gm-below-grandcrown"),
    (123, 269, TE + " and " + GT, "gm-grandthane"),
    (125, 245, KA + " and " + GC, "gm-grandcrown"),
    (125, 165, TE + " and " + SL, "gm-sunlord"),
    (125, 230, GH + " and " + GUARD, "gm-guardian"),
    (127, 163, DEL + " and " + ST, "gm-sunthane"),
    (132, 11, KA, "gm"),
    (132, 349, MM, "gm"),
    (134, 238, ASS + " and " + GUARD, "gm-guardian"),
    (135, 254, SWORD_OR, "somm-or-skarn"),
    (141, 73, KA + " and " + GC, "gm-grandcrown"),
    (141, 251, KA + " and b20_is_grand_crown() == 0", "gm-below-grandcrown"),
    (146, 225, GN + " and " + SP, "gm-sunprince"),
    (146, 99, TE, "gm"),
    (170, 297, KS + " and " + GC, "gm-grandcrown"),
    (170, 133, KS + " and b20_is_grand_crown() == 0", "gm-below-grandcrown"),
    (175, 137, AM, "gm"),
    (179, 149, AM, "gm"),
    (179, 62, KSU, "gm"),
    (179, 205, KS, "gm"),
    (202, 123, GH + " and " + GUARD, "gm-guardian"),
    (215, 245, KA + " and " + GC, "gm-grandcrown"),
    (215, 165, TE + " and " + SL, "gm-sunlord"),
    (215, 230, GH + " and " + GUARD, "gm-guardian"),
    (216, 162, GH + " and " + GUARD, "gm-guardian"),
    (216, 240, TE + " and " + SL, "gm-sunlord"),
    (216, 283, KA, "gm"),
    (222, 76, TE, "gm"),
    (223, 27, SOMM, "somm"),
    (224, 254, SWORD_OR, "somm-or-skarn"),
    (227, 267, KSU + " and " + GUARD, "gm-guardian"),
    (228, 188, SOMM, "somm"),
    (237, 121, SOMM, "somm"),
    (246, 76, TE, "gm"),
    (259, 264, AM + " and " + GC, "gm-grandcrown"),
    (259, 66, KSU + " and " + GT, "gm-grandthane"),
    (266, 73, KA + " and " + GC, "gm-grandcrown"),
    (266, 251, KA + " and b20_is_grand_crown() == 0", "gm-below-grandcrown"),
    (276, 281, KA, "gm"),
    (276, 48, DEL, "gm"),
    (278, 131, GN, "gm"),
    (279, 298, KA + " and " + GC, "gm-grandcrown"),
    (280, 337, GN, "gm"),
    (287, 80, AM, "gm"),
    (290, 43, MM, "gm"),
    (290, 184, KA, "gm"),
    (291, 76, TE, "gm"),
    (293, 326, KA, "gm"),
    (293, 182, MM, "gm"),
    (294, 254, SWORD_OR, "somm-or-skarn"),
    (301, 21, KS, "gm"),
    (316, 76, TE, "gm"),
    (320, 249, KS, "gm"),
    (329, 16, GH + " and " + SP, "gm-sunprince"),
]

# Generic/anaphoric draft labels on legs gated here -> named labels
# (B19 P5 pattern; complements untouched at P5 -- label honesty for
# complements is R-phase scope, coded at R1 below).
RENAMES = [
    (26, "Use it.", "Use Magi-magic.", 294),
    (26, "Use it (2).", "Use Kai-alchemy.", 135),
    (78, "The Discipline of Grand Pathsmanship.",
     "Telegnosis (Sun Lord or higher) or Grand Pathsmanship.", 49),
    (132, "Use it.", "Use Kai-alchemy.", 11),
    (132, "Use it (2).", "Use Magi-magic.", 349),
    (134, "The Discipline of Assimilance.",
     "Assimilance and have attained the rank of Kai Grand Guardian or higher.", 238),
    (146, "Use it.", "Use Telegnosis.", 99),
    (179, "Use it.", "Use Animal Mastery.", 149),
    (179, "Use it (2).", "Use Kai-surge.", 62),
    (179, "Use it (3).", "Use Kai-screen.", 205),
    (202, "The Discipline of Grand Huntmastery.",
     "Grand Huntmastery and have attained the rank of Kai Grand Guardian or higher.", 123),
    (216, "Use this skill.", "Use Grand Huntmastery (Guardian or higher).", 162),
    (216, "Make use of this skill.", "Use Telegnosis (Sun Lord or higher).", 240),
    (216, "Use it.", "Use Kai-alchemy.", 283),
    (228, "Use it.", "Use the Sommerswerd.", 188),
    (290, "Use it.", "Use Magi-magic.", 43),
    (290, "Use it (2).", "Use Kai-alchemy.", 184),
    (293, "Use it.", "Use Kai-alchemy.", 326),
    (293, "Use it (2).", "Use Magi-magic.", 182),
]

# R1: label-honesty sweep (B19 R1 pattern): generic complements on
# gated knots now name the gated discipline/rank/item + decline clause;
# history complements name the place (positive sibling wording); plus
# missed generic positives sects330/336. All labels <=85, 0 digits.
R1_RENAMES = [
    (4, 'Do not possess this skill.', 'Do not possess Animal Mastery or choose not to use it.', 69),
    (8, 'Yet to attain this level of Kai Mastery.', 'Do not possess Telegnosis as a Grand Thane or higher, or decline it.', 348),
    (18, 'Do not possess this Grand Master Discipline.', 'Do not possess Kai-screen or choose not to use it.', 4),
    (19, 'Do not possess this skill or choose not to use it.', 'Do not possess Telegnosis or choose not to use it.', 177),
    (22, 'Yet to attain this level of Kai Mastery.', 'Do not possess Kai-surge as a Kai Grand Guardian or higher, or decline it.', 335),
    (26, 'Yet to attain the required level of Kai Mastery.', 'No Grand Nexus as Grand Crown, Magi-magic, Kai-alchemy, or decline.', 224),
    (27, 'Do not possess this Special Item.', 'Do not possess a Korlinium Scabbard or decline it.', 341),
    (38, 'Yet to attain the required level of Kai Mastery.', 'No Kai-surge as Sun Lord, Animal Mastery as Sun Thane, or decline.', 101),
    (40, 'Yet to attain this level of Kai Mastery.', 'Do not possess Telegnosis as a Sun Knight or higher, or decline it.', 324),
    (49, 'Yet to attain this level of Kai Mastery.', 'Do not possess Telegnosis as a Grand Thane or higher, or decline it.', 348),
    (50, 'Do not possess this Special Item.', 'Do not possess a Platinum Amulet or decline it.', 296),
    (60, 'Do not possess this item.', "Do not possess Shamath's Potion or decline it.", 218),
    (61, 'Yet to attain this level of Kai Mastery.', 'Do not possess Grand Weaponmastery as a Sun Lord or higher, or decline it.', 226),
    (65, 'Do not possess this Discipline.', 'Do not possess Kai-alchemy or choose not to use it.', 190),
    (68, 'Do not possess either of these Special Items.', 'Do not possess the Sommerswerd or Skarn-Ska, or decline both.', 282),
    (78, 'Yet to attain the required level of Kai Mastery.', 'No Telegnosis as Sun Lord, Grand Pathsmanship, or decline.', 8),
    (81, 'Do not possess either of these Special Items.', 'Do not possess the Sommerswerd or Skarn-Ska, or decline both.', 282),
    (85, 'Do not possess this Grand Master Discipline.', 'Do not possess Grand Pathsmanship or choose not to use it.', 255),
    (97, 'Do not possess this Discipline.', 'Do not possess Kai-screen or choose not to use it.', 59),
    (100, 'Do not possess this Discipline.', 'Do not possess Grand Huntmastery or choose not to use it.', 7),
    (111, 'Do not possess this skill or choose not to use it.', 'Do not possess Telegnosis or choose not to use it.', 177),
    (120, 'Do not possess this skill or choose not to use it.', 'Do not possess Telegnosis or choose not to use it.', 177),
    (123, 'Yet to attain this level of Kai Mastery.', 'Do not possess Telegnosis as a Grand Thane or higher, or decline it.', 348),
    (125, 'Yet to attain the required level of Kai Mastery.', 'No Kai-alchemy (Grand Crown), Telegnosis (Sun Lord), Huntmastery (Guardian), decline.', 144),
    (127, 'Yet to attain this level of Kai Mastery.', 'Do not possess Deliverance as a Sun Thane or higher, or decline it.', 138),
    (132, 'Choose not to use them.', 'Do not possess Kai-alchemy or Magi-magic, or choose not to use them.', 234),
    (134, 'Yet to attain this level of Kai Mastery.', 'Do not possess Assimilance as a Kai Grand Guardian or higher, or decline it.', 156),
    (146, 'Yet to attain the required level of Kai Mastery.', 'No Grand Nexus as Sun Prince, Telegnosis, or decline.', 313),
    (170, 'Do not possess this skill.', 'Do not possess Kai-screen or choose not to use it.', 37),
    (175, 'Do not possess this Grand Master Discipline.', 'Do not possess Animal Mastery or choose not to use it.', 293),
    (179, 'Choose not to use them.', 'Do not possess Animal Mastery, Kai-surge or Kai-screen, or decline.', 42),
    (201, 'Do not possess this Discipline.', 'Do not possess Telegnosis or choose not to use it.', 198),
    (202, 'Yet to attain this level of Kai Mastery.', 'Do not possess Grand Huntmastery as a Kai Grand Guardian or higher, or decline it.', 78),
    (215, 'Yet to attain the required level of Kai Mastery.', 'No Kai-alchemy (Grand Crown), Telegnosis (Sun Lord), Huntmastery (Guardian), decline.', 144),
    (220, 'Do not possess this Special Item.', 'Do not possess a Blue Diamond or decline it.', 239),
    (222, 'Do not possess this skill or choose not to use it.', 'Do not possess Telegnosis or choose not to use it.', 177),
    (223, 'Do not possess this Special Item.', 'Do not possess the Sommerswerd or choose not to use it.', 307),
    (227, 'Yet to attain this level of Kai Mastery.', 'Do not possess Kai-surge as a Kai Grand Guardian or higher, or decline it.', 335),
    (237, 'Do not possess either of these Special Items.', 'Do not possess the Sommerswerd or Skarn-Ska, or decline both.', 282),
    (258, 'Do not possess this Special Item.', 'Do not possess a Platinum Amulet or decline it.', 296),
    (259, 'Yet to attain the required level of Kai Mastery.', 'No Animal Mastery as Grand Crown, Kai-surge as Grand Thane, or decline.', 142),
    (268, 'Do not possess this Backpack Item.', 'Do not possess Muntaag Honey or decline it.', 321),
    (272, 'Do not possess this potion.', "Do not possess Shamath's Potion or decline it.", 146),
    (276, 'Choose not to use them (Danger!).', 'Do not possess Kai-alchemy or Deliverance, or decline (Danger!).', 325),
    (278, 'Do not possess this Grand Master Discipline.', 'Do not possess Grand Nexus or choose not to use it.', 288),
    (279, 'Yet to attain this level of Kai Mastery.', 'Do not possess Kai-alchemy as a Grand Crown or higher, or decline it.', 333),
    (280, 'Do not possess this Grand Master Discipline.', 'Do not possess Grand Nexus or choose not to use it.', 229),
    (283, 'Yet to attain this level of Kai rank and possess neither of these items.', 'Not Grand Crown, no Rope, and no Bow shot, or decline.', 30),
    (287, 'Do not possess this Grand Master Discipline.', 'Do not possess Animal Mastery or choose not to use it.', 132),
    (291, 'Do not possess this skill or choose not to use it.', 'Do not possess Telegnosis or choose not to use it.', 177),
    (293, 'Choose not to use them.', 'Do not possess Kai-alchemy or Magi-magic, or choose not to use them.', 74),
    (301, 'Do not possess this Discipline.', 'Do not possess Kai-screen or choose not to use it.', 118),
    (316, 'Do not possess this skill or choose not to use it.', 'Do not possess Telegnosis or choose not to use it.', 177),
    (320, 'Do not possess this Grand Master Discipline.', 'Do not possess Kai-screen or choose not to use it.', 4),
    (329, 'Yet to attain this level of Kai Mastery.', 'Do not possess Grand Huntmastery as a Sun Prince or higher, or decline it.', 274),
    (330, 'Yet to attain this level of Kai Mastery.', 'Do not possess Grand Huntmastery as a Kai Grand Guardian or higher, or decline it.', 78),
    (331, 'Do not possess this Special Item.', 'Do not possess a Blue Diamond or decline it.', 106),
    (336, 'Use it.', 'Use Magi-magic.', 294),
    (336, 'Use it (2).', 'Use Kai-alchemy.', 135),
    (336, 'Yet to attain the required level of Kai Mastery.', 'No Grand Nexus as Grand Crown, Magi-magic, Kai-alchemy, or decline.', 224),
    (330, 'The Discipline of Grand Huntmastery.', 'Grand Huntmastery and have attained the rank of Kai Grand Guardian or higher.', 123),
    (341, 'Do not possess this Special Item.', 'Do not possess a Platinum Amulet or decline it.', 296),
    (47, 'Never visited this city.', 'Never visited the city of Torgar in a previous adventure.', 91),
    (48, 'Never visited this town.', 'Never visited the Palmyrion town of Scade.', 215),
    (281, 'Never visited this town.', 'Never visited the Palmyrion town of Scade.', 215),
    (303, 'Never visited this town.', 'Never visited the Palmyrion town of Scade.', 215),
    (86, 'Never visited this city.', 'Never visited the city of Tahou in a previous adventure.', 339),
    (112, 'Never visited this place.', 'Never visited the Ruins of Maaken in a previous adventure.', 252),
    (191, 'Never visited this place.', 'Never visited the Ruins of Maaken in a previous adventure.', 252),
    (236, 'Never visited this place.', 'Never visited the Ruins of Maaken in a previous adventure.', 252),
    (269, 'Never visited this place.', 'Never visited the Ruins of Maaken in a previous adventure.', 252),
    (285, 'Never visited this place.', 'Never visited the Ruins of Maaken in a previous adventure.', 252),
    (348, 'Never visited this place.', 'Never visited the Ruins of Maaken in a previous adventure.', 252),
    (155, 'Never visited this place.', 'Never visited the city of Helgor in a previous adventure.', 124),
    (210, 'Never visited this place.', 'Never visited Mogaruith in a previous adventure.', 41),
    (218, 'Never visited this place.', 'Never visited the Shining City in a previous adventure.', 47),
    (248, 'Never visited this place.', 'Never visited the Isle of Khor in a previous adventure.', 207),
    (275, 'Never visited this place.', 'Never visited Lake Vorndarol in a previous adventure.', 183),
    (343, 'Never visited any of these places.', 'Never visited Kaag or Helgor in a previous adventure.', 320),
]

# R4: second label-honesty sweep (28 renames). Round-1 residuals found
# by independent re-audit: multi-route complements naming no route or
# a non-existent Bow route (sect216 Bow-to-283 downstream only; sect228
# OR-of-negations De Morgan error + unnamed "Use it (2)." Skarn-Ska
# positive missed at P5), bow-triad complements naming Bow only
# (sects200/321/142), generic decliners (sects246/321 "Choose not to
# use it.", sects67/142/307 "Do not."), non-edged label asserting a
# weapon at sect261 when weaponless satisfies NOT(edged), sect283
# Bow leg under-specifying Quiver+2 Arrows, missing decline clauses
# (sects122/141/266 Kai-alchemy, sects29/35/98/135/224/294 sword-pair,
# sects106/157 "these skills", sect190, sect255), unnamed positives
# (sects58/255 "Use it ..."), rankband midpoint wording (sects21/59
# "between Grand Thane and Sun Lord" read exclusive). All <=85, 0 digits.
R4_RENAMES = [
    (216, 'Nor a Bow, do not wish to use them, or if you have yet to attain the required level.', 'No Grand Huntmastery as Guardian, Telegnosis as Sun Lord, Kai-alchemy, or decline.', 197),
    (228, 'Have yet to attain the required level of Kai rank, or do not possess either Special.', 'No Assimilance as Sun Prince, Sommerswerd, or Skarn-Ska, or decline.', 306),
    (228, 'Use it (2).', 'Use Skarn-Ska.', 347),
    (200, 'Do not possess a Bow or choose not to use it.', 'Do not possess a Bow shot or choose not to fire your Bow.', 26),
    (246, 'Choose not to use it.', 'Do not possess Telegnosis or choose not to use it.', 177),
    (321, 'Choose not to use it.', 'Do not possess a Bow shot or choose not to fire your Bow.', 287),
    (67, 'Do not.', 'Do not possess Grand Pathsmanship or choose not to use it.', 134),
    (142, 'Do not.', 'Do not possess a Bow shot or choose not to fire your Bow.', 9),
    (307, 'Do not.', 'Do not take this Special Item.', 89),
    (261, 'A non-edged Weapon (e.g. a Quarterstaff or a Mace).', 'No edged Weapon (unarmed, or a Quarterstaff or Mace).', 345),
    (283, 'But you do possess a Bow.', 'But you possess a Bow, a Quiver, and two or more Arrows.', 271),
    (122, 'Do not possess Kai-alchemy.', 'Do not possess Kai-alchemy or choose not to use it.', 166),
    (141, 'Do not possess Kai-alchemy.', 'Do not possess Kai-alchemy or choose not to use it.', 166),
    (266, 'Do not possess Kai-alchemy.', 'Do not possess Kai-alchemy or choose not to use it.', 166),
    (29, 'Neither of these Special Items.', 'Do not possess the Sommerswerd or Skarn-Ska, or decline both.', 6),
    (35, 'Neither of these Special Items.', 'Do not possess the Sommerswerd or Skarn-Ska, or decline both.', 261),
    (98, 'Neither of these Special Items.', 'Do not possess the Sommerswerd or Skarn-Ska, or decline both.', 147),
    (135, 'Neither of these Special Items.', 'Do not possess the Sommerswerd or Skarn-Ska, or decline both.', 147),
    (224, 'Neither of these Special Items.', 'Do not possess the Sommerswerd or Skarn-Ska, or decline both.', 147),
    (294, 'Neither of these Special Items.', 'Do not possess the Sommerswerd or Skarn-Ska, or decline both.', 147),
    (106, 'Do not possess these skills.', 'Do not possess Assimilance or Grand Huntmastery, or decline both.', 140),
    (157, 'Do not possess these skills.', 'Do not possess Assimilance or Grand Huntmastery, or decline both.', 140),
    (190, 'Neither of these Weapons.', 'Have neither a Dagger nor any Arrows, or decline both.', 199),
    (255, 'Do not possess an edged Weapon.', 'Do not possess an edged Weapon or choose not to use it.', 24),
    (255, 'Use it to cut a path through this undergrowth.', 'Use an edged Weapon to cut a path through this undergrowth.', 304),
    (58, 'Use it in an attempt to deflect this onrushing column of fire.', 'Use the Sommerswerd or Skarn-Ska to deflect this column of fire.', 44),
    (21, 'If your current level of Kai rank is between Grand Thane and Sun Lord.', 'If your Kai rank is from Sun Lord to Grand Thane.', 219),
    (59, 'If your current level of Kai rank is between Grand Thane and Sun Lord.', 'If your Kai rank is from Sun Lord to Grand Thane.', 219),
]

# R5: third label-honesty sweep (6 renames). Round-2 residuals from
# independent re-audit (4 parallel read-only audits at HEAD e2bd7b1;
# numeric/prints/clone/wizard categories clean): sect63 bare "Not."
# history complement (only history knot R1 missed -- its draft label
# was not the usual "Never visited this place."); sects58/290 generic
# "Neither of these ..." complements on P5-gated knots (positives
# renamed at P5/R4, complements missed); sects41/265 "No Gold Crowns."
# pure state assertion on a plain leg visible to gold holders too
# (false for a holder choosing the bypass); sect261 R4 non-edged
# parenthetical read exhaustive -- Spear/Warhammer/Bow-only also
# satisfy NOT(edged), sibling positive already uses "e.g.".
# All <=85, 0 digits.
R5_RENAMES = [
    (63, 'Not.', 'Never visited the icy realm of Ixia in a previous adventure.', 301),
    (58, 'Neither of these Special Items or choose not to use them.', 'Do not possess the Sommerswerd or Skarn-Ska, or choose not to use them.', 173),
    (290, 'Neither of these Disciplines or choose not to use them.', 'Do not possess Magi-magic or Kai-alchemy, or choose not to use them.', 71),
    (41, 'No Gold Crowns.', 'Do not spend any Gold Crowns, or decline.', 65),
    (265, 'No Gold Crowns.', 'Do not spend any Gold Crowns, or decline.', 65),
    (261, 'No edged Weapon (unarmed, or a Quarterstaff or Mace).', 'No edged Weapon (e.g. unarmed, Quarterstaff or Mace).', 345),
]

# R6: fourth label sweep (2 renames). Audit-C residuals at HEAD ed7ebcc:
# sect243 complement "Never encountered this being before." never names
# Demoness Shamath (sibling positive + prose name her; R1 history-place
# pattern, missed because draft wording is "encountered this being");
# sect77 "Attempt to find a place." truncated (purpose unnamed; cf.
# sect7 "find somewhere you can hide" form). All <=85, 0 digits.
R6_RENAMES = [
    (243, 'Never encountered this being before.', 'Never encountered Demoness Shamath in a previous Lone Wolf adventure.', 227),
    (77, 'Attempt to find a place.', 'Attempt to find a place to hide.', 185),
]

RENAMES = RENAMES + R1_RENAMES + R4_RENAMES + R5_RENAMES + R6_RENAMES

DANGER = {5: [171, 56], 15: [96, 289], 28: 128, 39: [96, 289],
          44: [96, 289], 70: 209, 71: [171, 56], 77: 209,
          83: [96, 289], 105: [13, 126], 153: [96, 289], 249: 128,
          276: 325, 319: [96, 289], 328: [96, 289]}
PURE_DEATH = {25, 55, 56, 96, 126, 128, 136, 171, 172, 189, 209, 231,
              241, 262, 289, 325, 346}

# Already-gated sect-choice legs preserved exact (P2 disc/rank/item/
# weapon/puzzle + P4 pure/combo bow). Re-verified at P5, not recoded.
PRE_GATED = [
    (8, 269, TE + " and " + GT),
    (27, 258, "b20_has_korlinium == 1"),
    (41, 109, "gold > 0"),
    (143, 195, "gold >= 1"),
    (143, 103, "gold >= 2"),
    (257, 195, "gold >= 1"),
    (257, 309, "gold >= 2"),
    (50, 180, "b20_has_platinum_amulet == 1"),
    (60, 315, "b20_has_shamath_potion == 1"),
    (68, 211, SKARN),
    (81, 211, SKARN),
    (100, 113, GH),
    (106, 72, ASS + " and " + GUARD),
    (106, 174, ASS + " or " + GH),
    (111, 76, TE),
    (142, 317, BOW1),
    (157, 72, ASS + " and " + GUARD),
    (157, 174, ASS + " or " + GH),
    (186, 276, "lw_end <= 4"),
    (186, 303, "lw_end >= 5"),
    (190, 164, "weapons ? Dagger"),
    (190, 244, "b20_arrows > 0"),
    (200, 336, BOW1),
    (201, 104, TE),
    (220, 295, "b20_has_blue_diamond == 1"),
    (228, 273, ASS + " and " + SP),
    (228, 347, SKARN),
    (237, 211, SKARN),
    (239, 10, "b20_has_kunae_ring == 1"),
    (255, 304, EDGED),
    (258, 53, "b20_has_platinum_amulet == 1"),
    (261, 61, EDGED),
    (261, 345, "not " + EDGED),
    (265, 109, "gold > 0"),
    (268, 159, "b20_has_muntaag_honey == 1"),
    (272, 256, "b20_has_shamath_potion == 1"),
    (283, 246, GC),
    (283, 111, GC.replace("== 1", "== 0") + " and (b20_has_rope == 1 or pack ? Rope)"),
    (283, 271, "b20_is_grand_crown() == 0 and b20_has_rope == 0 and not (pack ? Rope) and " + BOW2F),
    (297, 57, SUM57),
    (321, 51, BOW1),
    (330, 123, GH + " and " + GUARD),
    (331, 157, "b20_has_blue_diamond == 1"),
    (336, 98, GN + " and " + GC),
    (336, 294, MM),
    (336, 135, KA),
    (338, 57, SUM57),
    (341, 53, "b20_has_platinum_amulet == 1"),
]

# --- combat sect specs (P5 conversions) ---
HN = "Huan\u2019zhor the Dragonlord"
ORIG_LINES = {
    24: '-> combat("Haemodyls", 49, 45, 0, 0, 0) ->\n',
    30: '-> combat("Avagnids", 48, 40, 0, 0, 0) ->\n',
    32: '-> combat("Chaos-mutants", 45, 37, 0, 0, 0) ->\n',
    46: '-> combat("Haemodyls", 49, 42, 0, 0, 0) ->\n',
    64: '-> combat_temp("%s", 56, 60, 1, 3, 0, delta64, 99) ->\n' % HN,
    74: '-> combat("Ghazoul", 50, 38, 0, 0, 0) ->\n',
    94: '-> combat("Avagnids", 50, 40, 0, 0, 0) ->\n',
    121: '-> combat("Kekataag the Avenger", 60, 58, 0, 0, 0) ->\n',
    147: '-> combat("Zantaz", 52, 50, 0, 0, 0) ->\n',
    185: '-> combat_temp("%s", 56, 60, 0, 0, 0, delta185, 99) ->\n' % HN,
    193: '-> combat("Haemodyls", 47, 47, 0, 0, 0) ->\n',
    197: '-> combat("Avagnids", 48, 40, 0, 0, 0) ->\n',
    212: '-> combat("Muntaag swarm", 47, 40, 0, 0, 0) ->\n',
    226: '-> combat("Haemodyls", 49, 47, 0, 0, 0) ->\n',
    234: '-> combat("Ghazoul", 50, 40, 0, 0, 0) ->\n',
    254: '-> combat("Zantaz", 52, 52, 0, 0, 0) ->\n',
    282: '-> combat("Kekataag the Avenger", 60, 58, 0, 0, 0) ->\n',
    299: '-> combat("Haemodyls", 47, 47, 0, 0, 0) ->\n',
    304: '-> combat("Haemodyls", 49, 47, 0, 0, 0) ->\n',
    310: '-> combat("Zantaz", 50, 46, 0, 0, 0) ->\n',
    318: '-> combat("Muntaag swarm", 47, 40, 0, 0, 0) ->\n',
    345: '-> combat("Haemodyls", 49, 47, 0, 0, 0) ->\n',
}
# family per sect: A (psi), C (ray-only), B (all), plus marker sects
PSI_A = [24, 46, 64, 74, 185, 193, 226, 234, 299, 304, 345]
RAY_ONLY_SECTS = [30, 94, 197]
PSI_ALL = [32, 147, 254, 310]
WINS = {24: 19, 30: 316, 32: 129, 46: 19, 64: 344, 74: 36, 94: 316,
        121: 29, 147: 186, 185: 70, 193: 19, 197: 316, 212: 285,
        226: 19, 234: 36, 254: 186, 282: 29, 299: 19, 304: 19,
        310: 186, 318: 285, 345: 19}
SETTER = {
    "A": "~ b20_psi_immune = 1\n",
    "C": "~ b20_ray_only = 1\n",
    "B": "~ b20_kai_immune = 1\n",
    "double": "~ double_eloss = 1\n",
    "psychicdouble": "~ b20_psychic_double = 1\n",
    "ignore2": "~ b20_ignore_rounds = 2\n",
}
FAMILY = {}
for _s in PSI_A:
    FAMILY[_s] = "A"
for _s in RAY_ONLY_SECTS:
    FAMILY[_s] = "C"
for _s in PSI_ALL:
    FAMILY[_s] = "B"
FAMILY[121] = "double"
FAMILY[212] = "psychicdouble"
FAMILY[318] = "psychicdouble"
FAMILY[282] = "ignore2"
AM_SECTS = [24, 30, 46, 94, 197, 226, 304, 345]
# plain-call sects keeping the plain combat() call (setter only)
PLAIN_SECTS = [32, 74, 121, 147, 212, 234, 254, 282, 310, 318]
TEMP_SECTS = [24, 30, 46, 94, 193, 197, 211, 226, 299, 304, 345]
THRESH_SECTS = [64, 185]


def _am_block(sid):
    return ("~ temp delta%d = 0\n" % sid
            + "{ b20_has_gm(AnimalMastery) == 1:\n"
            + "    ~ delta%d = 2\n" % sid
            + "}\n")


def _temp_call(sid, name, ecs, eend):
    return ('-> combat_temp("%s", %d, %d, 0, 0, 0, delta%d, 99) ->\n'
            % (name, ecs, eend, sid))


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
    if kind == "gm-sunprince":
        return "discipline+SunPrince gate, tier gates-only (open fallback kept)"
    if kind == "gm-below-grandcrown":
        return "discipline-below-GrandCrown gate (open fallback kept)"
    if kind == "gm-or":
        return "discipline-or gate (open fallback kept)"
    if kind == "somm":
        return "Sommerswerd possession gate (open sibling kept)"
    if kind == "somm-or-skarn":
        return "Sommerswerd-or-Skarn-Ska possession gate (open fallback kept)"
    if kind == "rank-band":
        return "rank-band gate (exhaustive partition sects21/59)"
    m = re.search(r"b20_has_gm\((\w+)\)", cond)
    return "discipline gate %s (open fallback kept)" % (m.group(1) if m else cond)


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    for sid, old, new, tgt in RENAMES:
        pat = r"\+ (\{[^}]*\} )?\[" + re.escape(old) + r"\] \*\*" + re.escape(old) + r"\*\* -> sect%d" % tgt
        repl = r"+ \1[" + new + r"] **" + new + r"** -> sect%d" % tgt
        add(sid, ("regex", pat, repl))
    # R1: rename-only knots (no P5 LEGS header) need the // P5: marker
    # or apply_patch_dict discards their renames (B19 R1 pattern).
    _legs_sids = {sid for sid, _t, _c, _k in LEGS}
    _r1_sids = {s for s, _o, _n, _t in R1_RENAMES}
    _r4_sids = {s for s, _o, _n, _t in R4_RENAMES}
    _r5_sids = {s for s, _o, _n, _t in R5_RENAMES}
    _r6_sids = {s for s, _o, _n, _t in R6_RENAMES}
    for _sid in sorted((_r1_sids | _r4_sids | _r5_sids | _r6_sids) - _legs_sids):
        _tag = "(" + "/".join(x for x, u in (("R1", _r1_sids), ("R4", _r4_sids), ("R5", _r5_sids), ("R6", _r6_sids)) if _sid in u) + ")"
        add(_sid, ("str", "=== sect%d ===\n" % _sid,
                   "=== sect%d ===\n// P5: label honesty renames coded below %s\n" % (_sid, _tag)))
    seen = set()
    for sid, tgt, cond, kind in LEGS:
        pat = r"\+ \[([^\]]+)\] \*\*\1\*\* -> sect%d" % tgt
        head = ""
        if sid not in seen:
            seen.add(sid)
            head = "// P5: %s\n" % _note(cond, kind)
        repl = head + r"+ {%s} [\1] **\1** -> sect%d" % (cond, tgt)
        add(sid, ("regex", pat, repl))

    fam_comment = {
        "A": "// P5: immune-except Kai-blast/Kai-ray (win->%d); Kai-surge blocked, Kai-blast +4 and Kai-ray open, retained Psi-surge/Mindblast blocked\n",
        "C": "// P5: immune-except Kai-ray only (Avagnids; win->%d); Kai-surge/Kai-blast/Psi-surge/Mindblast blocked, Kai-ray open\n",
        "B": "// P5: immune-to-all psychic incl Kai-blast/Kai-ray (win->%d)\n",
    }
    for sid in PSI_A + RAY_ONLY_SECTS + PSI_ALL:
        add(sid, ("str", "// TODO(immunity)\n",
                  fam_comment[FAMILY[sid]] % WINS[sid]))

    temp_comment = {
        193: "// P5: magical-blade +2 (Somm-or-Skarn) + AnimalMastery +2 whole fight (delta193; win->19)\n",
        299: "// P5: burning-edge +3 whole fight + AnimalMastery +2 (delta299; win->19)\n",
        254: "// P5: sword sentence satisfied by global sword bonuses (Somm +12 / Skarn +5 in effective_cs); no sect delta (win->186)\n",
        310: "// P5: sword sentence satisfied by global sword bonuses (Somm +12 / Skarn +5 in effective_cs); no sect delta (win->186)\n",
        64: "// P5: Blue Diamond +3 stacked into delta64 (win/threshold->344)\n",
        185: "// P5: Blue Diamond +3 stacked into delta185 (win/threshold->70)\n",
    }
    for sid in [24, 30, 46, 64, 94, 185, 193, 197, 226, 254, 299, 304, 310, 345]:
        add(sid, ("str", "// TODO(temp-mods)\n",
                  temp_comment.get(sid, "// P5: AnimalMastery +2 whole fight (delta%d; win->%d)\n" % (sid, WINS[sid]))))

    # sects64/185: stack Blue Diamond +3 into the P1 Skarn delta block
    for sid in (64, 185):
        old = ("~ temp delta%d = 0\n" % sid
               + "{ b20_has_skarn_ska == 1:\n"
               + "    ~ delta%d = 2\n" % sid
               + "}\n")
        new = ("~ temp delta%d = 0\n" % sid
               + "{ b20_has_skarn_ska == 1:\n"
               + "    ~ delta%d = 2\n" % sid
               + "}\n"
               + "{ b20_has_blue_diamond == 1:\n"
               + "    ~ delta%d = delta%d + 3\n" % (sid, sid)
               + "}\n")
        add(sid, ("str", old, new))

    # combat call conversions (setter + delta block + new call)
    for sid in PLAIN_SECTS:
        head = {"double": "// P5: undead double-inflicted-loss (Sommerswerd route)",
                "psychicdouble": "// P5: psychic-susceptible double all appropriate bonuses",
                "ignore2": "// P5: ignore END losses first 2 rounds only"}.get(FAMILY[sid], "")
        blk = (head + "\n" if head else "") + SETTER[FAMILY[sid]] + ORIG_LINES[sid]
        add(sid, ("str", ORIG_LINES[sid], blk))
    for sid in AM_SECTS:
        line = ORIG_LINES[sid]
        m = re.match(r'-> combat\("([^"]+)", (\d+), (\d+),', line)
        blk = _am_block(sid) + SETTER[FAMILY[sid]] + _temp_call(sid, m.group(1), int(m.group(2)), int(m.group(3)))
        add(sid, ("str", line, blk))
    # sect193: blade +2 (Somm-or-Skarn) + AM +2
    add(193, ("str", ORIG_LINES[193],
              "~ temp delta193 = 0\n"
              "{ has_sommerswerd() == 1 or b20_has_skarn_ska == 1:\n"
              "    ~ delta193 = delta193 + 2\n"
              "}\n"
              "{ b20_has_gm(AnimalMastery) == 1:\n"
              "    ~ delta193 = delta193 + 2\n"
              "}\n"
              + SETTER["A"] + _temp_call(193, "Haemodyls", 47, 47)))
    # sect299: unconditional +3 + AM +2
    add(299, ("str", ORIG_LINES[299],
              "~ temp delta299 = 3\n"
              "{ b20_has_gm(AnimalMastery) == 1:\n"
              "    ~ delta299 = delta299 + 2\n"
              "}\n"
              + SETTER["A"] + _temp_call(299, "Haemodyls", 47, 47)))
    # sects64/185: threshold clone (evade3 confirmed sect64)
    add(64, ("str", ORIG_LINES[64],
             "// P5: threshold-stop foe END<=20 ->344 (win also ->344); evade3 CONFIRMED vs source (after first three rounds, evade->155 kept)\n"
             + SETTER["A"]
             + '-> combat_threshold("%s", 56, 60, 1, 3, 0, delta64, 99, 20) ->\n' % HN))
    add(185, ("str", ORIG_LINES[185],
              "// P5: threshold-stop foe END<=20 ->70 (win also ->70)\n"
              + SETTER["A"]
              + '-> combat_threshold("%s", 56, 60, 0, 0, 0, delta185, 99, 20) ->\n' % HN))

    # sect45 non-combat immunity ruling (comment only)
    add(45, ("str", "// TODO(immunity)\n",
             "// P5: non-combat immunity narrative ruled (no coded psychic mechanic in knot to suppress; failure outcome ->161 as drafted; sect62 RNT band kept)\n"))

    # sect76 Sun-Lord conditional loss fix
    add(76, ("str",
             "~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect268\n",
             "// P5: -2 unless Sun Lord or higher (source conditional; draft coded unconditional)\n"
             "{ b20_is_sun_lord() == 0:\n"
             "    ~ lw_end = lw_end - 2\n"
             "    ~ check_death()\n"
             "    {lw_dead == 0:\n"
             '        {""}**Lost 2 ENDURANCE. (END: {lw_end})**\n'
             "    }\n"
             "}\n"
             "{lw_dead:\n    -> game_over\n}\n-> sect268\n"))

    # sect48 Deliverance print -> actual delta
    add(48, ("str",
             "{ b20_has_gm(Deliverance) == 1 and b20_deliverance_used == 0:\n"
             "    ~ b20_deliverance_used = 1\n"
             "    ~ lw_end = lw_end + 20\n"
             "    { lw_end > lw_end_max:\n"
             "        ~ lw_end = lw_end_max\n"
             "    }\n"
             '    {""}**Deliverance restored 20 ENDURANCE. (END: {lw_end})**\n'
             "}\n",
             "// P5: print corrected to actual delta (cap-aware; B19 P3 restore form)\n"
             "{ b20_has_gm(Deliverance) == 1 and b20_deliverance_used == 0:\n"
             "    ~ b20_deliverance_used = 1\n"
             "    ~ temp del48_before = lw_end\n"
             "    ~ lw_end = lw_end + 20\n"
             "    { lw_end > lw_end_max:\n"
             "        ~ lw_end = lw_end_max\n"
             "    }\n"
             "    { lw_end - del48_before > 0:\n"
             '        {""}**Deliverance restored +{lw_end - del48_before} ENDURANCE. (END: {lw_end})**\n'
             "    }\n"
             "}\n"))
    return patches


PATCHES = build_patches()

EXPECTED_COMBAT_LIST = [24, 30, 32, 46, 64, 69, 74, 92, 93, 94, 121,
                        147, 185, 193, 197, 211, 212, 226, 234, 254,
                        282, 299, 304, 310, 318, 345]
SUNPRINCE_SECTS = [146, 228, 329]
KAIRAY_SECTS = [24, 30, 46, 64, 74, 94, 185, 193, 197, 226, 234, 299, 304, 345]
KAIBLAST_SECTS = [24, 46, 64, 74, 167, 185, 193, 226, 234, 247, 299, 304, 345]
SOMM_SECTS = [27, 29, 35, 58, 68, 81, 98, 121, 135, 223, 224, 228, 237, 258, 294]
SKARN_SECTS = [29, 35, 50, 58, 64, 68, 81, 98, 135, 185, 211, 224, 228, 237, 294, 307, 347]
ALL_GATED_WANT = {21, 59, 186, 261}


def parse_knot(body):
    """Sect legs of one knot: (kind, tgt, cond, label) -- B19 P5 form."""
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


def source_dir():
    cfg = json.loads((BOOK20 / "book.json").read_text(encoding="utf-8"))
    mat_env = os.environ.get("LONEWOLF_MATERIALS", "").strip()
    mat = Path(mat_env) if mat_env else HERE.parents[1] / "Materials"
    return mat / cfg["materials_dir"] / cfg["source_subdir"]


def _strip_tags(s):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", s))).strip()


def _maintext(src, sid):
    t = (src / ("sect%d.htm" % sid)).read_text(encoding="utf-8", errors="replace")
    m = re.search(r'class="maintext[^>]*>(.*?)<p id="page-navigation"', t, re.S)
    return _strip_tags(m.group(1)) if m else _strip_tags(t)


def source_choice_legs(src):
    """[(sid, tgt, para_text)] over maintext class=choice paras."""
    out = []
    for sid in range(1, 351):
        t = (src / ("sect%d.htm" % sid)).read_text(encoding="utf-8", errors="replace")
        m = re.search(r'class="maintext[^>]*>(.*?)<p id="page-navigation"', t, re.S)
        body = m.group(1) if m else t
        for pm in re.finditer(r'<p class="choice">(.*?)</p>', body, re.S):
            links = re.findall(r'href="sect(\d+)\.htm"', pm.group(1))
            txt = _strip_tags(pm.group(1))
            for tg in links:
                out.append((sid, int(tg), txt))
    return out


def _seg(text, start_marker, end_marker="==="):
    i = text.find(start_marker)
    if i < 0:
        return ""
    j = text.find(end_marker, i + len(start_marker))
    return text[i:j if j >= 0 else len(text)]


POS_WORDS = ("possess", "have attained", "have reached", "have achieved",
             "attained the", "reached the rank", "achieved the rank",
             "current level of kai rank")
COMP_WORDS = ("do not", "neither", "never", "yet to attain", "have no",
              "not possess", "possess neither", "not yet attained")


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P5 marker (bug)",
                              draft_hint="run draft.py --book 20 first (then enrich_p1..p4)")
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
    legs_by_sid = {sid: parse_knot(tables.get(sid, "")) for sid in range(1, 351)}
    flat = [(sid, k, t, c, l) for sid in range(1, 351)
            for (k, t, c, l) in legs_by_sid[sid]]
    legmap = {}
    for sid, k, t, c, l in flat:
        legmap.setdefault((sid, t), []).append((k, c, l))

    def cond_of(sid, tgt):
        v = legmap.get((sid, tgt), [])
        return v[0][1] if len(v) == 1 else "MULTI"

    # --- gates exact (new + pre-gated) ---
    for sid, tgt, cond, kind in LEGS:
        if cond_of(sid, tgt) != cond:
            errors.append(f"sect{sid}->{tgt} P5 gate drift (want {cond!r}, got {cond_of(sid, tgt)!r})")
    for sid, tgt, cond in PRE_GATED:
        if cond_of(sid, tgt) != cond:
            errors.append(f"sect{sid}->{tgt} pre-gated drift (want {cond!r}, got {cond_of(sid, tgt)!r})")
    # danger legs stay ungated; notice leg stays ungated + print held
    for sid, tgts in DANGER.items():
        if not isinstance(tgts, list):
            tgts = [tgts]
        for tgt in tgts:
            v = legmap.get((sid, tgt), [])
            if not v or any(c is not None for (_k, c, _l) in v):
                errors.append(f"sect{sid}->{tgt} danger leg moved/gated (want ungated)")
    if cond_of(239, 172) is not None:
        errors.append("sect239->172 notice leg gated (want ungated)")
    if "without the Kunae Ring" not in tables.get(239, ""):
        errors.append("sect239 notice print missing (want P4 notice held)")
    # sect276 siblings gated, danger leg open (covered above)
    if cond_of(276, 281) != KA or cond_of(276, 48) != DEL:
        errors.append("sect276 discipline siblings not gated exact")
    # all-choice-gated knots exact (choice lines incl game_over targets)
    all_gated = set()
    for sid in range(1, 351):
        ch = []
        for line in tables.get(sid, "").splitlines():
            s = line.strip()
            if s.startswith("+"):
                if re.search(r"->\s*(sect\d+|game_over|cont\d+)", s):
                    ch.append(bool(re.match(r"\+\s*\{", s)))
        if ch and all(ch):
            all_gated.add(sid)
    if all_gated != ALL_GATED_WANT:
        errors.append(f"all-choice-gated knots {sorted(all_gated)} (want {sorted(ALL_GATED_WANT)})")
    # every new-gate knot except band partitions keeps an open choice
    for sid in sorted({s for s, _t, _c, _k in LEGS} - {21, 59}):
        ch = []
        for line in tables.get(sid, "").splitlines():
            s = line.strip()
            if s.startswith("+") and re.search(r"->\s*(sect\d+|game_over)", s):
                ch.append(bool(re.match(r"\+\s*\{", s)))
        if ch and all(ch):
            errors.append(f"sect{sid} new gates leave no open choice (want open complement)")

    # --- immunity setter census ---
    def knots_with(sub):
        return sorted(s for s in range(1, 351) if sub in tables.get(s, ""))
    if knots_with("~ b20_psi_immune = 1") != sorted(PSI_A):
        errors.append(f"psi_immune setters {knots_with('~ b20_psi_immune = 1')} (want {sorted(PSI_A)})")
    if knots_with("~ b20_ray_only = 1") != sorted(RAY_ONLY_SECTS):
        errors.append(f"ray_only setters {knots_with('~ b20_ray_only = 1')} (want {sorted(RAY_ONLY_SECTS)})")
    if knots_with("~ b20_kai_immune = 1") != sorted(PSI_ALL):
        errors.append(f"kai_immune setters {knots_with('~ b20_kai_immune = 1')} (want {sorted(PSI_ALL)})")
    if knots_with("~ double_eloss = 1") != [121]:
        errors.append(f"double_eloss setters {knots_with('~ double_eloss = 1')} (want [121])")
    if knots_with("~ b20_psychic_double = 1") != [212, 318]:
        errors.append("psychic_double setters drift (want [212, 318])")
    if knots_with("~ b20_ignore_rounds = 2") != [282]:
        errors.append("ignore_rounds setters drift (want [282])")
    if "~ b20_psi_immune = 1" in tables.get(45, "") or "TODO(immunity)" in tables.get(45, ""):
        errors.append("sect45 carries setter/TODO (want narrative ruling only)")

    # --- combat call census by clone ---
    def knots_call(pat):
        return sorted(s for s in range(1, 351)
                      if re.search(pat, tables.get(s, "")))
    plain_set = knots_call(r"-> combat\(")
    temp_set = knots_call(r"-> combat_temp\(")
    thr_set = knots_call(r"-> combat_threshold\(")
    all_set = sorted(set(plain_set) | set(temp_set) | set(thr_set))
    if all_set != EXPECTED_COMBAT_LIST:
        errors.append(f"combat knots {all_set} (want {EXPECTED_COMBAT_LIST})")
    if sorted(plain_set) != sorted(PLAIN_SECTS + [69, 92, 93]):
        errors.append(f"plain combat() knots {sorted(plain_set)} (want PLAIN+69/92/93)")
    if sorted(temp_set) != sorted(TEMP_SECTS):
        errors.append(f"combat_temp knots {sorted(temp_set)} (want {sorted(TEMP_SECTS)})")
    if sorted(thr_set) != sorted(THRESH_SECTS):
        errors.append(f"combat_threshold knots {sorted(thr_set)} (want {sorted(THRESH_SECTS)})")
    # sect64 evade3 confirm; sect185 no evade
    if 'combat_threshold("%s", 56, 60, 1, 3, 0, delta64, 99, 20)' % HN not in tables.get(64, ""):
        errors.append("sect64 threshold call/evade3 drift")
    if 'combat_result == "evaded"' not in tables.get(64, "") or "-> sect155" not in tables.get(64, ""):
        errors.append("sect64 evade leg ->155 wiring drift")
    if 'combat_threshold("%s", 56, 60, 0, 0, 0, delta185, 99, 20)' % HN not in tables.get(185, ""):
        errors.append("sect185 threshold call drift")
    # temp delta substance
    for sid in AM_SECTS:
        k = tables.get(sid, "")
        if ("delta%d" % sid) not in k or "b20_has_gm(AnimalMastery) == 1" not in k:
            errors.append(f"sect{sid} AM delta drift")
    for sid in (64, 185):
        k = tables.get(sid, "")
        if "b20_has_blue_diamond == 1" not in k or ("delta%d = delta%d + 3" % (sid, sid)) not in k:
            errors.append(f"sect{sid} Blue Diamond delta drift")
        if "b20_has_skarn_ska == 1" not in k:
            errors.append(f"sect{sid} Skarn delta block lost (P1 kept)")
    k193 = tables.get(193, "")
    if "{ has_sommerswerd() == 1 or b20_has_skarn_ska == 1:" not in k193 or "delta193 = delta193 + 2" not in k193:
        errors.append("sect193 blade delta drift")
    if "~ temp delta299 = 3" not in tables.get(299, ""):
        errors.append("sect299 +3 delta drift")
    if "delta211" not in tables.get(211, "") or "combat_temp(" not in tables.get(211, ""):
        errors.append("sect211 Skarn temp drift (P1 kept)")
    # sect76 / sect48 forms
    if "{ b20_is_sun_lord() == 0:" not in tables.get(76, ""):
        errors.append("sect76 Sun-Lord conditional missing")
    if "del48_before" not in tables.get(48, "") or "Deliverance restored 20 ENDURANCE" in tables.get(48, ""):
        errors.append("sect48 Deliverance actual-delta print drift")
    # rank-form sects57/247 (gc-5 form confirmed)
    if "{ gc57 > 5:" not in tables.get(57, "") or "~ roll = roll + gc57 - 5" not in tables.get(57, ""):
        errors.append("sect57 rank-above-Guardian form drift")
    if "{ gc247 > 5:" not in tables.get(247, "") or "~ roll = roll + gc247 - 5" not in tables.get(247, ""):
        errors.append("sect247 rank-above-Guardian form drift")
    # healing census held
    heal0 = sum(1 for s in range(1, 351) if "end_section_healing(0)" in tables.get(s, ""))
    heal1 = sum(1 for s in range(1, 351) if "healing(1)" in tables.get(s, ""))
    if (heal0, heal1) != (324, 26):
        errors.append(f"healing census {heal0}/{heal1} (want 324/26 held)")

    # --- rules.ink asserts ---
    clones = re.findall(r"^=== (combat\w*)\(", rules, re.M)
    if clones != ["combat", "combat_temp", "combat_threshold"]:
        errors.append(f"rules combat clones {clones} (want plain/temp/threshold)")
    if rules.count("-> b20_offer_laumspur ->") != 2:
        errors.append(f"laumspur tunnels {rules.count('-> b20_offer_laumspur ->')}x (want 2 held)")
    ray_guard = ("b20_is_sun_prince() == 1 and b20_has_gm(KaiSurge) == 1"
                 " and b20_kai_ray_used == 0 and lw_end > 10 and b20_kai_immune == 0")
    if rules.count(ray_guard) != 3:
        errors.append(f"Kai-ray guards {rules.count(ray_guard)}x (want 3 clones)")
    if rules.count("~ foe_end = foe_end - 15") != 3:
        errors.append("Kai-ray foe -15 lines drift (want 3)")
    if rules.count("~ lw_end = lw_end - 4") != 3:
        errors.append("Kai-ray self -4 lines drift (want 3)")
    if rules.count("~ b20_kai_ray_used = 0") != 5:
        errors.append(f"kai_ray_used resets {rules.count('~ b20_kai_ray_used = 0')}x (want 5: 3 entry + clear + wizard)")
    if rules.count("VAR b20_ray_only = 0") != 1 or rules.count("VAR b20_kai_ray_used = 0") != 1:
        errors.append("P5 VAR declarations drift")
    if rules.count("~ b20_ray_only = 0") != 2:
        errors.append("ray_only resets drift (want clear + wizard x2)")
    kai_seg = _seg(rules, "=== function b20_kai_active(", "\n=== function")
    if "{ b20_psi_immune == 1:" not in kai_seg or "{ b20_ray_only == 1:" not in kai_seg:
        errors.append("b20_kai_active family tests missing")
    psi_seg = _seg(rules, "=== function b20_psi_active(", "\n=== function")
    if "{ b20_ray_only == 1:" not in psi_seg:
        errors.append("b20_psi_active ray_only test missing")
    bon_seg = _seg(rules, "=== function b20_bonus_psychic(", "\n=== function")
    if bon_seg.count("and b20_ray_only == 0") != 2:
        errors.append("bonus_psychic ray_only branch terms drift (want GM +4 and retained MB)")
    eff_seg = _seg(rules, "=== function b20_effective_cs(", "\n=== function")
    if "{ has_sommerswerd() == 1 and b20_force_unarmed == 0 and b20_somm_barred == 0:" not in eff_seg:
        errors.append("Sommerswerd +4 block drift (p1-somm held)")
    if "{ b20_has_skarn_ska == 1 and b20_force_unarmed == 0:" not in eff_seg or "~ cs = cs + 5" not in eff_seg:
        errors.append("Skarn-Ska +5 block missing (sect50 audit)")
    thr_seg = rules[rules.find("=== combat_threshold("):]
    thr_seg = thr_seg[:thr_seg.find("// ---------- P3:")] if "// ---------- P3:" in thr_seg else thr_seg
    if thr_seg.count("foe_end <= threshold") != 2:
        errors.append("threshold clone break-off blocks drift (want main + ray)")
    if "-> b20_offer_laumspur ->" in thr_seg:
        errors.append("threshold clone tunnels laumspur (want untunnelled, census held)")
    if "=== combat_threshold(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds, threshold) ===" not in rules:
        errors.append("combat_threshold signature drift")
    barr = [s for s in range(1, 351) if "b20_somm_barred = 1" in tables.get(s, "")]
    if barr:
        errors.append(f"somm barred setters in chunks {barr} (want 0: no source sect bars either sword)")

    # --- source scans ---
    try:
        src = source_dir()
        def sects_with(pat):
            return [n for n in range(1, 351) if re.search(pat, _maintext(src, n))]
        for label, pat, want in [
            ("Sun Prince", r"Sun Prince", SUNPRINCE_SECTS),
            ("Kai-ray", r"Kai-ray", KAIRAY_SECTS),
            ("Kai-blast", r"Kai-blast", KAIBLAST_SECTS),
            ("Sommerswerd", r"Sommerswerd", SOMM_SECTS),
            ("Skarn-Ska", r"Skarn-Ska", SKARN_SECTS),
        ]:
            got = sects_with(pat)
            if got != want:
                errors.append(f"source {label} sects {got} (want {want})")
        # every source positive choice leg is gated in generated graph
        for sid, tgt, txt in source_choice_legs(src):
            low = txt.lower()
            if any(w in low for w in POS_WORDS) and not any(w in low for w in COMP_WORDS):
                if cond_of(sid, tgt) in (None, "MULTI"):
                    errors.append(f"source positive sect{sid}->{tgt} ungated in generated graph: {txt[:80]!r}")
        # below-GrandCrown complement legs source-verified
        below = {(85, 334), (122, 251), (141, 251), (266, 251), (170, 133)}
        smap = {(s, t): tx for (s, t, tx) in source_choice_legs(src)}
        for key in sorted(below):
            if "yet to attain" not in smap.get(key, "").lower():
                errors.append(f"source below-leg {key} wording drift")
    except FileNotFoundError as ex:
        errors.append(f"source scan failed: {ex}")

    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    counts = todo_counts(FULL, CHUNKS)
    print(f"p5: patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p5: gates new={len(LEGS)} pre_gated_verified={len(PRE_GATED)} renames={len(RENAMES)}")
    print(f"p5: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if counts:
        errors.append(f"P5 TODO remaining {dict(sorted(counts.items()))} (want 0)")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
