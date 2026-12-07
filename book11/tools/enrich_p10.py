#!/usr/bin/env python3
"""P10 review2 (item/rank gates + labels + consumes) for Book 11.

Closes P2-deferred open gates (source-proven, fuzz-safe via open
fallbacks / 0-safe consumes, no invented diverts):
- 168 minimum-4-Meals gate (meals+Senara>=4; Senara buds are Meals per
  raw "Each Meal of Senara"; 327 open) + 12 serpent consumes 4
  meals-first then Senara, loud (raw "stops to consume your food").
- 40 Sommerswerd gate 341 + Ironheart gate 204 (111 open death kept).
- 54 Sommerswerd gate 107 (221 open).
- 280 Silver Rod gate 39 (67 open; chain feeds 191 destroy).
- 285 Curing gate 36 (163 open, declinable).
- 190 Scion-kai rank gate 79 (336 open).
- Rank gates + short rank-honest labels (B10-P10 sect4 template, <=85):
  247 Path+Tutelary 59 (192 open), 26 Path+Scion 252 (280 open),
  165 Path+Tutelary 69 (196 open), 340 Div+Scion 83 (9 open),
  86 Psi-screen+Tutelary 311 (58 open), 14/88/125 Curing+Mentora 223
  (99 open), 65 Curing+Mentora 255 (324 open).
- R1 hidden-rank 10 (verified vs raws, fallbacks open, <=85):
  20 Div+Tutelary 145 (297 open), 48/275/348 Path+Tutelary 69/283/69
  (196/6/196 open), 117/228 Hunt+Principalin 48/64 (321/148 open),
  161 Animal+Primate 13 (271 open), 215/301/343 Path+Scion-or-Animal
  325/309/309 (337/108/108 open).
- 234 label fix (was "Laumwort, or Oede herb." omitting Laumspur, the
  only gated item; now raw list with Laumspur first).
- 338 Quiver loss clears arrows (slung together, B10-340 parity).

Kept OPEN (audited, B10 parity: declinable player-honest, honest
labels, open fallbacks, fuzz-safe): plain disc sids 29/33/38/43/79/
93/131/137/140/166/176/207/209/212/258/265/266/318/336 (no rank in
raw; rank gates above are the book-countable exceptions; R1 moved
20/48/117/161/215/228/275/301/343/348 to gated) + light 126/260
(P2 gated) + Rope 134 (P2 gated, P9 noun).

Pack edge audit: 73 halve+lose2 + 179 lose3 + 338 lose2 0-safe loud;
338 Special stepper 35-branch + No-Special net + Sommerswerd losable R2 + Fireseed losable R3.
Generic caps audit: 2 weapons incl Bow, 8 pack incl meals/Senara, 50GC
pouch, Quiver/arrow, stash/restore fns, no fully-gated (338 net
allowed), labels <=85 on touched sids.

Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + divert targets + markers).
Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P10:` skip explicit ops.
Fails loudly (exit 1) if missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK11 = HERE.parent
FULL = BOOK11 / "build" / "full"
CHUNKS = book_paths(BOOK11).chunks
RULES = BOOK11 / "rules.ink"

MARKER = "// P10:"

CUR_MENT = "The Magnakai Discipline of Curing and have reached the rank of Mentora."
PATH_SCION = "The Magnakai Discipline of Pathsmanship and have reached the rank of Scion-kai."
PATH_TUT = "The Magnakai Discipline of Pathsmanship and have reached the rank of Tutelary."
DIV_SCION = "The Magnakai Discipline of Divination and have reached the rank of Scion-kai."
PSI_TUT = "The Magnakai Discipline of Psi-screen and have reached the rank of Tutelary."
DIV_TUT = "The Magnakai Discipline of Divination and have reached the rank of Tutelary."
HUNT_PRIN = "The Magnakai Discipline of Huntmastery and have reached the rank of Principalin."
ANIMAL_PRIM = "The Magnakai Discipline of Animal Control and have reached the rank of Primate."
PATHSCION_OR_ANIMAL = "Pathsmanship Scion-kai or Animal Control."

PATCHES = {
    12: [("str",
          "-> sect70",
          "// P10: serpent eats 4 Meals (meals-first then Senara; 168-gated)\n"
          "~ temp eat12 = meals\n"
          "{ eat12 > 4:\n"
          "    ~ eat12 = 4\n"
          "}\n"
          "~ meals = meals - eat12\n"
          "~ temp need12 = 4 - eat12\n"
          "~ b11_senara_meals = b11_senara_meals - need12\n"
          "**Fed the serpent 4 Meals. Meals: {meals}, Senara: {b11_senara_meals}.**\n"
          "-> sect70")],
    14: [("str",
          "+ [The Magnakai Discipline of Curing and have reached the Kai rank of Mentora or higher.] **The Magnakai Discipline of Curing and have reached the Kai rank of Mentora or higher.** -> sect223",
          "// P10: Curing+Mentora rank gate (99 open)\n"
          "+ {b11_has_disc(Curing) and b11_is_mentora() == 1} [%s] **%s** -> sect223" % (CUR_MENT, CUR_MENT))],
    26: [("str",
          "+ [The Magnakai Discipline of Pathsmanship and have reached the rank of Scion-kai.] **The Magnakai Discipline of Pathsmanship and have reached the rank of Scion-kai.** -> sect252",
          "// P10: Path+Scion rank gate (280 open)\n"
          "+ {b11_has_disc(Pathsmanship) and b11_is_scion() == 1} [%s] **%s** -> sect252" % (PATH_SCION, PATH_SCION))],
    40: [("str",
          "+ [The Sommerswerd.] **The Sommerswerd.** -> sect341",
          "// P10: Sommerswerd possession gate (111 open)\n"
          "+ {has_sommerswerd() == 1} [The Sommerswerd.] **The Sommerswerd.** -> sect341"),
         ("str",
          "+ [The Ironheart Broadsword.] **The Ironheart Broadsword.** -> sect204",
          "// P10: Ironheart possession gate (111 open)\n"
          "+ {b11_has_ironheart == 1} [The Ironheart Broadsword.] **The Ironheart Broadsword.** -> sect204")],
    54: [("str",
          "+ [The Sommerswerd.] **The Sommerswerd.** -> sect107",
          "// P10: Sommerswerd possession gate (221 open)\n"
          "+ {has_sommerswerd() == 1} [The Sommerswerd.] **The Sommerswerd.** -> sect107")],
    65: [("str",
          "+ [The Magnakai Discipline of Curing and have reached the Kai rank of Mentora or higher.] **The Magnakai Discipline of Curing and have reached the Kai rank of Mentora or higher.** -> sect255",
          "// P10: Curing+Mentora rank gate (324 open)\n"
          "+ {b11_has_disc(Curing) and b11_is_mentora() == 1} [%s] **%s** -> sect255" % (CUR_MENT, CUR_MENT))],
    86: [("str",
          "+ [The Magnakai Discipline of Psi-screen.] **The Magnakai Discipline of Psi-screen.** -> sect311",
          "// P10: Psi-screen+Tutelary rank gate (58 open)\n"
          "+ {b11_has_disc(PsiScreen) and b11_is_tutelary() == 1} [%s] **%s** -> sect311" % (PSI_TUT, PSI_TUT))],
    88: [("str",
          "+ [The Magnakai Discipline of Curing and have reached the rank of Mentora or higher.] **The Magnakai Discipline of Curing and have reached the rank of Mentora or higher.** -> sect223",
          "// P10: Curing+Mentora rank gate (99 open)\n"
          "+ {b11_has_disc(Curing) and b11_is_mentora() == 1} [%s] **%s** -> sect223" % (CUR_MENT, CUR_MENT))],
    125: [("str",
           "+ [The Magnakai Discipline of Curing and have reached the rank of Mentora or higher.] **The Magnakai Discipline of Curing and have reached the rank of Mentora or higher.** -> sect223",
           "// P10: Curing+Mentora rank gate (99 open)\n"
           "+ {b11_has_disc(Curing) and b11_is_mentora() == 1} [%s] **%s** -> sect223" % (CUR_MENT, CUR_MENT))],
    165: [("str",
           "+ [The Magnakai Discipline of Pathsmanship and have reached the Kai rank of Tutelary.] **The Magnakai Discipline of Pathsmanship and have reached the Kai rank of Tutelary.** -> sect69",
           "// P10: Path+Tutelary rank gate (196 open)\n"
           "+ {b11_has_disc(Pathsmanship) and b11_is_tutelary() == 1} [%s] **%s** -> sect69" % (PATH_TUT, PATH_TUT))],
    168: [("str",
           "+ [A minimum of 4 Meals.] **A minimum of 4 Meals.** -> sect12",
           "// P10: minimum-4-Meals gate incl Senara buds (327 open)\n"
           "+ {meals + b11_senara_meals >= 4} [A minimum of 4 Meals.] **A minimum of 4 Meals.** -> sect12")],
    190: [("str",
           "+ [Reached the rank of Scion-kai.] **Reached the rank of Scion-kai.** -> sect79",
           "// P10: Scion-kai rank gate (336 open)\n"
           "+ {b11_is_scion() == 1} [Reached the rank of Scion-kai.] **Reached the rank of Scion-kai.** -> sect79")],
    234: [("str",
           "+ {pack ? LaumspurPotion} [Laumwort, or Oede herb.] **Laumwort, or Oede herb.** -> sect277",
           "// P10: label honesty (Laumspur is the gated item, raw list kept)\n"
           "+ {pack ? LaumspurPotion} [Laumspur, Laumwort, or Oede herb.] **Laumspur, Laumwort, or Oede herb.** -> sect277")],
    247: [("str",
           "+ [The Magnakai Discipline of Pathsmanship.] **The Magnakai Discipline of Pathsmanship.** -> sect59",
           "// P10: Path+Tutelary rank gate (192 open)\n"
           "+ {b11_has_disc(Pathsmanship) and b11_is_tutelary() == 1} [%s] **%s** -> sect59" % (PATH_TUT, PATH_TUT))],
    280: [("str",
           "+ [A Silver Rod.] **A Silver Rod.** -> sect39",
           "// P10: Silver Rod possession gate (67 open)\n"
           "+ {b11_has_rod == 1} [A Silver Rod.] **A Silver Rod.** -> sect39")],
    285: [("str",
           "+ [The Magnakai Discipline of Curing.] **The Magnakai Discipline of Curing.** -> sect36",
           "// P10: Curing gate (163 open, declinable)\n"
           "+ {b11_has_disc(Curing)} [The Magnakai Discipline of Curing.] **The Magnakai Discipline of Curing.** -> sect36")],
    338: [("str",
           "+ { b11_has_quiver == 1 } [Lose Quiver.] **Lose Quiver.**\n    ~ b11_has_quiver = 0\n    **Lost Quiver (Special).**",
           "// P10: Quiver loss clears arrows (slung together, B10-340 parity)\n"
           "+ { b11_has_quiver == 1 } [Lose Quiver.] **Lose Quiver.**\n    ~ b11_has_quiver = 0\n    ~ b11_arrows = 0\n    **Lost Quiver + Arrows (Special).**")],
    340: [("str",
           "+ [The Magnakai Discipline of Divination and have reached the rank of Scion-kai.] **The Magnakai Discipline of Divination and have reached the rank of Scion-kai.** -> sect83",
           "// P10: Div+Scion rank gate (9 open)\n"
           "+ {b11_has_disc(Divination) and b11_is_scion() == 1} [%s] **%s** -> sect83" % (DIV_SCION, DIV_SCION))],
    20: [("str",
           "+ [The Magnakai Discipline of Divination.] **The Magnakai Discipline of Divination.** -> sect145",
           "// P10: Div+Tutelary rank gate (297 open)\n"
           "+ {b11_has_disc(Divination) and b11_is_tutelary() == 1} [%s] **%s** -> sect145" % (DIV_TUT, DIV_TUT))],
    48: [("str",
           "+ [The Magnakai Discipline of Pathsmanship.] **The Magnakai Discipline of Pathsmanship.** -> sect69",
           "// P10: Path+Tutelary rank gate (196 open)\n"
           "+ {b11_has_disc(Pathsmanship) and b11_is_tutelary() == 1} [%s] **%s** -> sect69" % (PATH_TUT, PATH_TUT))],
    275: [("str",
           "+ [The Magnakai Discipline of Pathsmanship.] **The Magnakai Discipline of Pathsmanship.** -> sect283",
           "// P10: Path+Tutelary rank gate (6 open)\n"
           "+ {b11_has_disc(Pathsmanship) and b11_is_tutelary() == 1} [%s] **%s** -> sect283" % (PATH_TUT, PATH_TUT))],
    348: [("str",
           "+ [The Magnakai Discipline of Pathsmanship.] **The Magnakai Discipline of Pathsmanship.** -> sect69",
           "// P10: Path+Tutelary rank gate (196 open)\n"
           "+ {b11_has_disc(Pathsmanship) and b11_is_tutelary() == 1} [%s] **%s** -> sect69" % (PATH_TUT, PATH_TUT))],
    117: [("str",
           "+ [The Magnakai Discipline of Huntmastery.] **The Magnakai Discipline of Huntmastery.** -> sect48",
           "// P10: Hunt+Principalin rank gate (321 open)\n"
           "+ {b11_has_disc(Huntmastery) and b11_is_principalin() == 1} [%s] **%s** -> sect48" % (HUNT_PRIN, HUNT_PRIN))],
    228: [("str",
           "+ [The Magnakai Discipline of Huntmastery.] **The Magnakai Discipline of Huntmastery.** -> sect64",
           "// P10: Hunt+Principalin rank gate (148 open)\n"
           "+ {b11_has_disc(Huntmastery) and b11_is_principalin() == 1} [%s] **%s** -> sect64" % (HUNT_PRIN, HUNT_PRIN))],
    161: [("str",
           "+ [The Magnakai Discipline of Animal Control.] **The Magnakai Discipline of Animal Control.** -> sect13",
           "// P10: Animal+Primate rank gate (271 open)\n"
           "+ {b11_has_disc(AnimalControl) and b11_is_primate() == 1} [%s] **%s** -> sect13" % (ANIMAL_PRIM, ANIMAL_PRIM))],
    215: [("str",
           "+ [The Magnakai Discipline of Animal Control.] **The Magnakai Discipline of Animal Control.** -> sect325",
           "// P10: Path+Scion or Animal gate (337 open)\n"
           "+ {(b11_has_disc(Pathsmanship) and b11_is_scion() == 1) or b11_has_disc(AnimalControl)} [%s] **%s** -> sect325" % (PATHSCION_OR_ANIMAL, PATHSCION_OR_ANIMAL))],
    301: [("str",
           "+ [The Magnakai Discipline of Animal Control.] **The Magnakai Discipline of Animal Control.** -> sect309",
           "// P10: Path+Scion or Animal gate (108 open)\n"
           "+ {(b11_has_disc(Pathsmanship) and b11_is_scion() == 1) or b11_has_disc(AnimalControl)} [%s] **%s** -> sect309" % (PATHSCION_OR_ANIMAL, PATHSCION_OR_ANIMAL))],
    343: [("str",
           "+ [The Magnakai Discipline of Animal Control.] **The Magnakai Discipline of Animal Control.** -> sect309",
           "// P10: Path+Scion or Animal gate (108 open)\n"
           "+ {(b11_has_disc(Pathsmanship) and b11_is_scion() == 1) or b11_has_disc(AnimalControl)} [%s] **%s** -> sect309" % (PATHSCION_OR_ANIMAL, PATHSCION_OR_ANIMAL))],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P10 marker (bug)",
                              draft_hint="run draft.py --book 11 first")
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
    # Explicit verify: gates + diverts + open fallbacks.
    checks = [
        (168, "meals + b11_senara_meals >= 4", (12, 327)),
        (40, "has_sommerswerd() == 1", (341, 204, 111)),
        (40, "b11_has_ironheart == 1", (341, 204, 111)),
        (54, "has_sommerswerd() == 1", (107, 221)),
        (280, "b11_has_rod == 1", (39, 67)),
        (285, "b11_has_disc(Curing)", (36, 163)),
        (190, "b11_is_scion() == 1", (79, 336)),
        (247, "b11_has_disc(Pathsmanship) and b11_is_tutelary() == 1", (59, 192)),
        (26, "b11_has_disc(Pathsmanship) and b11_is_scion() == 1", (252, 280)),
        (165, "b11_has_disc(Pathsmanship) and b11_is_tutelary() == 1", (69, 196)),
        (340, "b11_has_disc(Divination) and b11_is_scion() == 1", (83, 9)),
        (86, "b11_has_disc(PsiScreen) and b11_is_tutelary() == 1", (311, 58)),
        (14, "b11_has_disc(Curing) and b11_is_mentora() == 1", (223, 99)),
        (88, "b11_has_disc(Curing) and b11_is_mentora() == 1", (223, 99)),
        (125, "b11_has_disc(Curing) and b11_is_mentora() == 1", (223, 99)),
        (65, "b11_has_disc(Curing) and b11_is_mentora() == 1", (255, 324)),
        (20, "b11_has_disc(Divination) and b11_is_tutelary() == 1", (145, 297)),
        (48, "b11_has_disc(Pathsmanship) and b11_is_tutelary() == 1", (69, 196)),
        (275, "b11_has_disc(Pathsmanship) and b11_is_tutelary() == 1", (283, 6)),
        (348, "b11_has_disc(Pathsmanship) and b11_is_tutelary() == 1", (69, 196)),
        (117, "b11_has_disc(Huntmastery) and b11_is_principalin() == 1", (48, 321)),
        (228, "b11_has_disc(Huntmastery) and b11_is_principalin() == 1", (64, 148)),
        (161, "b11_has_disc(AnimalControl) and b11_is_primate() == 1", (13, 271)),
        (215, "b11_has_disc(AnimalControl)", (325, 337)),
        (301, "b11_has_disc(AnimalControl)", (309, 108)),
        (343, "b11_has_disc(AnimalControl)", (309, 108)),
        (215, "b11_is_scion() == 1", (325, 337)),
        (301, "b11_is_scion() == 1", (309, 108)),
        (343, "b11_is_scion() == 1", (309, 108)),
    ]
    for sid, frag, divs in checks:
        k = tables.get(sid, "")
        if frag not in k:
            errors.append(f"sect{sid} gate missing ({frag})")
        for d in divs:
            if f"-> sect{d}" not in k:
                errors.append(f"sect{sid} divert {d} missing (no-divert rule)")
        # Fallback stays open (at least one ungated choice).
        choices = [ln.strip() for ln in k.splitlines()
                   if ln.strip().startswith("+ ") and "->" in ln]
        if choices and all(re.match(r"\+\s*\{", c) for c in choices):
            errors.append(f"sect{sid} fallback gated (want open fallback)")
    # Rank label honesty (short template, rank named).
    for sid, frag in ((14, CUR_MENT), (88, CUR_MENT), (125, CUR_MENT),
                      (65, CUR_MENT), (26, PATH_SCION), (165, PATH_TUT),
                      (247, PATH_TUT), (340, DIV_SCION), (86, PSI_TUT),
                      (20, DIV_TUT), (48, PATH_TUT), (275, PATH_TUT),
                      (348, PATH_TUT), (117, HUNT_PRIN), (228, HUNT_PRIN),
                      (161, ANIMAL_PRIM), (215, PATHSCION_OR_ANIMAL),
                      (301, PATHSCION_OR_ANIMAL), (343, PATHSCION_OR_ANIMAL)):
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} rank label missing ({frag[:40]}...)")
    # 12 consume verify.
    k12 = tables.get(12, "")
    for frag in ("eat12", "need12", "b11_senara_meals = b11_senara_meals - need12",
                 "Fed the serpent 4 Meals."):
        if frag not in k12:
            errors.append(f"sect12 consume missing ({frag})")
    if "-> sect70" not in k12:
        errors.append("sect12 divert 70 missing (no-divert rule)")
    # 234 label verify.
    if "[Laumspur, Laumwort, or Oede herb.]" not in tables.get(234, ""):
        errors.append("sect234 Laumspur-first label missing")
    # 338 quiver-arrows verify.
    k338 = tables.get(338, "")
    if "~ b11_arrows = 0" not in k338:
        errors.append("sect338 Quiver arrows clear missing")
    if "Lost Quiver + Arrows (Special)." not in k338:
        errors.append("sect338 Quiver+Arrows loud missing")
    if "[Lose Fireseed.]" not in k338:
        errors.append("sect338 Fireseed branch missing")
    if "[No Special Item.]" not in k338 or "No Special Item to lose." not in k338:
        errors.append("sect338 nothing-to-lose fallback missing")
    # P9 preserved (Bow strict + loud + Rod).
    for sid in (59, 92, 135, 141, 158, 184, 200, 271, 281, 294):
        if "b11_bow_held() == 1 and b11_arrows >= 1" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Bow strict missing (P10 must preserve P9)")
    if "~ b11_has_rod = 0" not in tables.get(191, ""):
        errors.append("sect191 Rod destroy missing (P10 must preserve P9)")
    # P2 gates preserved (light/Rope/Bow-hub/disc).
    for sid, frag in ((126, "b11_has_light() == 1"), (260, "b11_has_light() == 1"),
                      (134, "pack ? Rope"), (28, "b11_has_disc(Curing)"),
                      (170, "b11_has_disc(Curing)"), (183, "b11_has_disc(Divination)"),
                      (268, "b11_has_disc(PsiScreen)"),
                      (264, "b11_has_disc(Pathsmanship) and b11_is_scion() == 1")):
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} P2 gate missing ({frag})")
    # Pack edge audit (73 halve+lose2, 179 lose3, 338 lose2 0-safe loud).
    gen = 0
    for sid, n in ((73, 2), (179, 3), (338, 2)):
        gen += 1
        k = tables.get(sid, "")
        if k.count("b11_remove_one_pack_item()") != n:
            errors.append(f"sect{sid} pack removes {k.count('b11_remove_one_pack_item()')} (want {n}x)")
        gen += 1
        if "Lost {lost%d}" % sid not in k and "Lost " not in k:
            errors.append(f"sect{sid} pack loss loud missing")
    gen += 1
    if "INT(meals / 2)" not in tables.get(73, ""):
        errors.append("sect73 meals halve INT missing")
    if "INT(b11_senara_meals / 2)" not in tables.get(73, ""):
        errors.append("sect73 senara halve INT missing")
    # Generic caps audit (rules.ink Action Chart limits).
    for need in ("function b11_weapons_total", "pack_used() + 1 <= 8",
                 "pack_used() > 8", "b11_offer_weapon",
                 "=== b11_offer_bow ===", "function b11_bow_held",
                 "function b11_use_arrow", "function b11_stash_all",
                 "function b11_restore_all",
                 "function b11_remove_one_pack_item",
                 "function b11_remove_one_weapon",
                 "function b11_has_light"):
        gen += 1
        if need not in rules:
            errors.append(f"rules.ink caps/flags missing {need}")
    # Rank fns + P5 bonuses in rules.
    for need in ("function b11_is_mentora", "function b11_is_scion",
                 "function b11_is_tutelary", "function b11_is_principalin",
                 "function b11_is_primate", "function b11_has_fireseed",
                 "function b11_missile_bonus",
                 "function b11_bonus_weaponmastery", "~ mb11 = mb11 + 2",
                 "~ cs = cs + 3"):
        gen += 1
        if need not in rules:
            errors.append(f"rules.ink rank bonus missing {need}")
    # No fully-gated knots (338 stepper allowed via No-Special net).
    gated_only = []
    for sid, k in sorted(tables.items()):
        choices = [ln.strip() for ln in k.splitlines()
                   if ln.strip().startswith("+ ") and "->" in ln]
        if not choices:
            continue
        if all(re.match(r"\+\s*\{", c) for c in choices):
            if "roll_rnt()" in k:
                continue
            if sid == 338 and "[No Special Item.]" in k:
                continue
            # Take/Leave steppers: Leave leg may be conditional-room-gated.
            if any("[Leave" in c for c in choices):
                continue
            gated_only.append(sid)
    gen += 1
    if gated_only:
        errors.append(f"fully-gated knots (want none): {gated_only}")
    # Danger/notice preserved.
    for sid, tgt in ((67, 98), (126, 236), (132, 98)):
        if f"-> sect{tgt}" not in tables.get(sid, ""):
            errors.append(f"sect{sid} danger divert {tgt} missing (P10 must preserve)")
    # Label audit for touched sids.
    for sid in sorted(PATCHES):
        txt = tables.get(sid, "")
        labs = []
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+ ") and "[" in s and "->" in s:
                m = re.search(r"\[([^\]]*)\]", s)
                if m:
                    if m.group(1) != "Continue.":
                        labs.append(m.group(1))
                    if len(m.group(1)) > 85:
                        errors.append(f"sect{sid} label exceeds 85: {m.group(1)[:60]}...")
                    if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", m.group(1)):
                        errors.append(f"sect{sid} label has digits: {m.group(1)[:60]}")
        if len(labs) != len(set(labs)):
            errors.append(f"sect{sid} duplicate nav labels: {labs}")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p10: explicit patched={sorted(patched)} skipped={sorted(skipped)} generic={gen}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p10: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
