#!/usr/bin/env python3
"""P5 deferred combat mechanics + formal gate audit for Book 21 (idempotent).

Re-derived for B21 from B21 source maintext (Dec 10; see decisions.log
p5-*). Mirrors book20 enrich_p5 mechanism (sect-side setters before
combat calls cleared at clone exits, whole-fight/first-round
combat_temp, formal gate audit with generic-label renames, danger
locks held) with every sect number/stat/target/amount B21-censused
from Materials XHTML maintext. B21 deltas vs B20: series reset (no
Sommerswerd/Skarn/Platinum, no Veteran Sun Prince tier, no Kai-ray);
immunity families are the three B21 source wordings below.

Psychic immunity, THREE families (source combat-block sentences,
verified per sect Dec 10; setters sect-side immediately before each
combat call, all flags cleared by b21_clear_combat_flags at every
clone exit):
- F1 immune-to-Mindblast (but not Kai-surge) x9 [43,60,94,120,204,
  248,266,279,300] -> immune_mb=1 at the call (draft-coded arg kept):
  GM Mindblast +4 branch and retained Mindblast +2 blocked (both test
  immune_mb); Kai-surge +8 toggle stays open (kai_active ignores
  immune_mb) and retained Psi-surge stays open (psi_active Mindblast
  precedence test fails open when immune_mb=1). No setter needed.
- F2 immune-to-all-forms-of-psychic-attack-except-Kai-surge x3
  [162,210,303] -> setter b21_allbutkai_immune=1 + immune_mb 0->1:
  Psi-surge blocked (psi_active flag test, so no +4 stack on the
  Kai-surge round and no cost charged), Mindblast forms blocked via
  immune_mb; Kai-surge +8 toggle stays open.
- F3 immune-to-all-forms-of-psychic-attack x1 [sect50] -> setter
  b21_kai_immune=1 + immune_mb 0->1: every psychic form blocked.
Psi+Kai stacking is P3-coded (+8/+4 both charged): F2/F3 block the
stack per the wordings above; F1 leaves both surges open.
Deliverance (+20 heal) is unaffected by every flag (not in
b21_bonus_psychic). No Kai-blast/Kai-ray form exists in B21 (0 hits
bookwide; the clone Kai-ray choices stay unreachable at the Senior
5-of-16 quota, is_sun_prince >=11 -- rank audit below).

Temp CS mods (combat_temp first-N-rounds form; whole-fight = 99):
- sect44 -3 CS first two rounds (also handled TODO(temp-mods)).
- sect162 -3 CS for the duration of the fight (restricted movement).
- sects192/257/261 +2 CS in the first round only (attack momentum;
  "may add" = player option, coded as the standing delta per the
  B19/B20 whole-fight/temp precedent for may-add sentences).
Adjacent combat-shape items (no draft TODO carried them):
- sect94 b21_ignore_rounds=1 (ignore END losses in round 1).
- sects5/230 b21_unarmed_rounds=1 (first round empty-handed; a
  close-combat weapon may be used from round 2).
- sect31 win-in-rounds legs gated on b21_win_rounds (<=4 ->289 /
  >=5 ->195; combat sets win_rounds on every exit, dead->game_over
  precedes the choices so the partition is exhaustive).
Evade: sects21/331 draft calls already carry allow_evade=1,
evade_rounds=3 (source "evade after three rounds"); P5 confirms the
arg + evaded->13 wiring and clears the TODO. Sect295 re-audited: the
source conditions are wish-based pre-combat branches (obey/evade),
no combat and no rounds -- legs stay open, no code (FP section of
the audit asserts the chunk shape). No "cannot evade after round N"
threshold-stop wording exists in B21 (bookwide evade census).

Formal gate audit (B20 P5 method): every source choice paragraph
scanned for "If you possess ..." condition sentences (bookwide
census Dec 10), cross-checked vs the generated leg graph. Positive
legs gated (complements kept open/declinable per P2/P4 precedent);
generic labels on newly gated legs renamed. Danger lock {187:18}
unmoved: sect187 discipline siblings gated, the danger leg itself
stays ungated with its (Danger!) suffix (qa_config held).

R1 review (decisions.log r1-*): label-honesty sweep as an idempotent
post-pass (R1_RENAMES in this file) over pre-P5 gated legs -- generic
"this Discipline/skill" complements, bare "Do not." legs, decliner-only
multi-gate complements and garbled sale labels renamed to name their
discipline/item/amount (<=85 chars, digit-free, asserted in the pass).

Sect33 bow ruling: source confiscates "all normal Weapons" keeping
only the Kai Weapon; equipmnt lists Bow under (Weapons) and Quiver
under (Special Items), so the Bow is deleted permanently at sect33
(no return sect in source; contrast sect82 confiscation +268
return). Quiver/Arrows (Special) are kept per the wording.

Alether/Cowana (shop/use census Dec 10):
- Alether mentions: sects7/324 shop lists only ("increases COMBAT
  SKILL by 2 when swallowed before combat (one use only)" sect7;
  sect324 same amount, undated). No dedicated use-sect exists, so
  the drink service is generic: b21_offer_alether inserted before
  every combat call (Drink erases the toggle, sets b21_alether_active
  for +2 CS this combat, cleared at every combat exit; Keep passes).
- Cowana mentions: sects80 (gate), 243 (rub-in erase, no amount),
  317 (identify + keep doses; "restore 4 ENDURANCE when swallowed
  after combat"). No immediate-swallow offer exists at sect317 (the
  text offers keeping doses; the swallow timing is after combat),
  so the voluntary dose service lives in the post-combat tunnel
  b21_offer_laumspur (plain+temp win exits): Swallow choice decrements
  b21_cowana, +4 END capped at lw_end_max with actual-delta print,
  loops. Cowana restore is an item restore, not the Curing tick --
  the cap-10-per-adventure Curing accumulator is not touched.
- Mustow/Sebaris/Gallowbrush: shop-list mentions only, 0 use-sects
  (inert takes, held from P2).

Kai Weapon situational census: "Kai Weapon" maintext mentions are
exactly sects33/82/118/143/302, all generic (confiscation/keep/
detect/barter prose); named-weapon scan (Spawnsmite/Alema/Magnara/
Sunstrike/Kaistar/Valiance/Ulnarias/Raumas/Illuminatus/Firefall)
0 hits in 350 sects. Situational bonuses stay INERT per P0 ruling
(only the P3 +5 base is coded); asserted fail-loud below.

Rank/Sommerswerd negative census: B21 wizard picks exactly 5 GM
disciplines, so b21_is_sun_knight/lord/thane/grand_thane/
grand_crown/sun_prince (>=6..>=11) can never fire and the 3 clone
Kai-ray choices (sun_prince-gated) are unreachable; the two live
readers of the lower helpers need setters that do not exist
(guardian_double/twohand_gate assign-1 x0 in chunks+rules, asserted
below). Sommerswerd: 0 sect hits, 0 grants (special ? Sommerswerd
readers in rules/toolkit stay inert; assert 0 setters/grants).
Skarn-Ska/Platinum toggles likewise 0 setters (held from P3).

Idempotent: explicit ops skip knots containing `// P5:` (flags=re.M
per B21 P2/P3/P4 form); generic Alether insertion is part of each
combat sid's ops (one combat call per knot, asserted). Fails loudly
(exit 1) if any anchor/census drifts. TODO at P5: immunity13 /
temp-mods5 / evade-rounds2 all consumed -> 0 asserted.
"""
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
BOOK21 = HERE.parent
FULL = BOOK21 / "build" / "full"
CHUNKS = book_paths(BOOK21).chunks
RULES = BOOK21 / "rules.ink"

MARKER = "// P5:"

# ---------------------------------------------------------------- combat
# (name, ecs, eend, allow_evade, evade_rounds, draft immune_mb) per sect.
COMBAT_CALLS = {
    5: ("Dar-Isun", 39, 38, 0, 0, 0),
    21: ("Shadakine Raiders", 36, 40, 1, 3, 0),
    31: ("Slave trader\u2019s henchmen", 33, 36, 0, 0, 0),
    43: ("Deathstalker (mate)", 42, 40, 0, 0, 1),
    44: ("Svolta", 37, 36, 0, 0, 0),
    50: ("Dromodon", 44, 39, 0, 0, 0),
    60: ("Deathstalker (mate)", 42, 40, 0, 0, 1),
    94: ("Deathstalker (stunned)", 38, 38, 0, 0, 1),
    120: ("Deathstalker (mate)", 42, 40, 0, 0, 1),
    135: ("City Guards", 33, 35, 0, 0, 0),
    162: ("Otokh", 40, 40, 0, 0, 0),
    192: ("Svolta", 37, 36, 0, 0, 0),
    204: ("Deathstalker", 40, 40, 0, 0, 1),
    210: ("Otokh", 40, 40, 0, 0, 0),
    230: ("Dar-Isun", 39, 38, 0, 0, 0),
    248: ("Deathstalker", 40, 40, 0, 0, 1),
    257: ("Svolta", 37, 36, 0, 0, 0),
    261: ("Svolta", 37, 36, 0, 0, 0),
    266: ("Deathstalker (grazed)", 39, 38, 0, 0, 1),
    279: ("Deathstalker (wounded)", 38, 36, 0, 0, 1),
    300: ("Deathstalker (mate)", 42, 40, 0, 0, 1),
    303: ("Otokh", 40, 40, 0, 0, 0),
    331: ("Shadakine Raiders", 36, 40, 1, 3, 0),
}

# Immunity families (source wordings; see docstring).
F1_MIND = [43, 60, 94, 120, 204, 248, 266, 279, 300]  # immune to Mindblast (but not Kai-surge)
F2_ALLBUTKAI = [162, 210, 303]  # immune to all psychic attack except Kai-surge
F3_ALL = [50]  # immune to all forms of psychic attack

# Temp CS mods: sid -> (cs_delta, rounds, source note).
TEMPS = {
    44: (-3, 2, "reduce COMBAT SKILL by 3 for the first two rounds"),
    162: (-3, 99, "reduce COMBAT SKILL by 3 for the duration (restricted movement)"),
    192: (2, 1, "add 2 COMBAT SKILL in the first round (attack momentum)"),
    257: (2, 1, "add 2 COMBAT SKILL in the first round (attack momentum)"),
    261: (2, 1, "add 2 COMBAT SKILL in the first round (attack momentum)"),
}

# Sect-side setters inserted immediately before the combat call.
SETTERS = {
    5: ["~ b21_unarmed_rounds = 1"],
    50: ["~ b21_kai_immune = 1"],
    94: ["~ b21_ignore_rounds = 1"],
    162: ["~ b21_allbutkai_immune = 1"],
    210: ["~ b21_allbutkai_immune = 1"],
    230: ["~ b21_unarmed_rounds = 1"],
    303: ["~ b21_allbutkai_immune = 1"],
}

# ---------------------------------------------------------------- gates
KA = "b21_has_gm(KaiAlchemy) == 1"
AM = "b21_has_gm(AnimalMastery) == 1"
KS = "b21_has_gm(KaiScreen) == 1"
TE = "b21_has_gm(Telegnosis) == 1"
GH = "b21_has_gm(GrandHuntmastery) == 1"
GP = "b21_has_gm(GrandPathsmanship) == 1"
GN = "b21_has_gm(GrandNexus) == 1"
MM = "b21_has_gm(MagiMagic) == 1"
DEL = "b21_has_gm(Deliverance) == 1"
ELEM = "b21_has_elementalism == 1"
ASTRO = "b21_has_astrology == 1"

# Positive possession legs newly gated at P5: (sid, exact old line,
# gate expr, new label or None to keep the draft label). Complements
# stay open. Bookwide "If you possess ..." census Dec 10 (see
# docstring); P2/P4-gated legs are re-verified in the audit, not here.
LEGS = [
    (14, "+ [Kai-alchemy.] **Kai-alchemy.** -> sect85", KA, None),
    (27, "+ [Kai-alchemy.] **Kai-alchemy.** -> sect158", KA, None),
    (48, "+ [Kai-screen.] **Kai-screen.** -> sect199", KS, None),
    (53, "+ [Kai-alchemy.] **Kai-alchemy.** -> sect107", KA, None),
    (66, "+ [Use it.] **Use it.** -> sect229", TE, "Use Telegnosis."),
    (66, "+ [Use it (2).] **Use it (2).** -> sect339", GH, "Use Grand Huntmastery."),
    (67, "+ [Elementalism.] **Elementalism.** -> sect226", ELEM, None),
    (68, "+ [Use it.] **Use it.** -> sect141", KA, "Use Kai-alchemy."),
    (68, "+ [Use it (2).] **Use it (2).** -> sect168", AM, "Use Animal Mastery."),
    (78, "+ [Use this Discipline.] **Use this Discipline.** -> sect192", MM, "Use Magi-magic."),
    (78, "+ [Use this Discipline (2).] **Use this Discipline (2).** -> sect257", KA, "Use Kai-alchemy."),
    (78, "+ [Use this Discipline (3).] **Use this Discipline (3).** -> sect308", ELEM, "Use Elementalism."),
    (87, "+ [Kai-alchemy.] **Kai-alchemy.** -> sect107", KA, None),
    (111, "+ [Kai-alchemy.] **Kai-alchemy.** -> sect85", KA, None),
    (119, "+ [Grand Pathsmanship and Telegnosis.] **Grand Pathsmanship and Telegnosis.** -> sect288", GP + " and " + TE, None),
    (125, "+ [Kai-alchemy.] **Kai-alchemy.** -> sect215", KA, None),
    (150, "+ [The Discipline of Astrology.] **The Discipline of Astrology.** -> sect133", ASTRO, None),
    (160, "+ [The Grand Master Discipline of Deliverance.] **The Grand Master Discipline of Deliverance.** -> sect265", DEL, None),
    (165, "+ [Kai-screen.] **Kai-screen.** -> sect202", KS, None),
    (168, "+ [Kai-alchemy.] **Kai-alchemy.** -> sect107", KA, None),
    (177, "+ [The Discipline of Grand Huntmastery or Telegnosis.] **The Discipline of Grand Huntmastery or Telegnosis.** -> sect72", "(" + GH + " or " + TE + ")", None),
    (187, "+ [Use your mastery of this Discipline.] **Use your mastery of this Discipline.** -> sect123", MM, "Use Magi-magic."),
    (187, "+ [Use it.] **Use it.** -> sect47", KA, "Use Kai-alchemy."),
    (189, "+ [The Grand Master Discipline of Deliverance.] **The Grand Master Discipline of Deliverance.** -> sect169", DEL, None),
    (200, "+ [Use it.] **Use it.** -> sect3", KA, "Use Kai-alchemy."),
    (200, "+ [Use it (2).] **Use it (2).** -> sect147", ELEM, "Use Elementalism."),
    (205, "+ [Kai-alchemy.] **Kai-alchemy.** -> sect158", KA, None),
    (211, "+ [Use it.] **Use it.** -> sect157", ELEM, "Use Elementalism."),
    (211, "+ [Use it (2).] **Use it (2).** -> sect283", GN, "Use Grand Nexus."),
    (218, "+ [Kai-alchemy.] **Kai-alchemy.** -> sect107", KA, None),
    (220, "+ [Use it.] **Use it.** -> sect141", KA, "Use Kai-alchemy."),
    (220, "+ [Use it (2).] **Use it (2).** -> sect168", AM, "Use Animal Mastery."),
    (256, "+ [Kai-alchemy.] **Kai-alchemy.** -> sect85", KA, None),
    (278, "+ [The Discipline of Grand Huntmastery.] **The Discipline of Grand Huntmastery.** -> sect42", GH, None),
    (288, "+ [Use the Brotherhood Spell Mind Charm to make Kol turn back to Bir Rabalou.] **Use the Brotherhood Spell Mind Charm to make Kol turn back to Bir Rabalou.** -> sect46", KA, None),
    (326, "+ [Kai-alchemy.] **Kai-alchemy.** -> sect107", KA, None),
    (335, "+ [Kai-alchemy.] **Kai-alchemy.** -> sect158", KA, None),
]


def _call_line(name, cs, end, allow, evade, immune):
    return '-> combat("%s", %d, %d, %d, %d, %d) ->' % (name, cs, end, allow, evade, immune)


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    for sid, (name, cs, end, allow, evade, immune) in sorted(COMBAT_CALLS.items()):
        immune_new = 1 if sid in F2_ALLBUTKAI + F3_ALL else immune
        if sid == 162:
            add(sid, ("str", "// TODO(temp-mods)\n// TODO(immunity)\n",
                      "// P5: temp mod -3 CS whole fight (restricted movement; combat_temp rounds=99)\n"
                      "// P5: F2 immune to all psychic attack except Kai-surge; allbutkai setter + immune_mb=1 (Kai-surge open, Psi/Mindblast blocked)\n"))
        elif sid in F1_MIND:
            note = "// P5: F1 immune to Mindblast (but not Kai-surge); immune_mb=1 at call blocks Mindblast forms, Kai-surge/Psi-surge open\n"
            if sid == 94:
                note += "// P5: ignore ENDURANCE losses in round 1 (b21_ignore_rounds=1 setter below)\n"
            add(sid, ("str", "// TODO(immunity)\n", note))
        elif sid in F2_ALLBUTKAI:
            add(sid, ("str", "// TODO(immunity)\n",
                      "// P5: F2 immune to all psychic attack except Kai-surge; allbutkai setter + immune_mb=1 (Kai-surge open, Psi/Mindblast blocked)\n"))
        elif sid in F3_ALL:
            add(sid, ("str", "// TODO(immunity)\n",
                      "// P5: F3 immune to all forms of psychic attack; kai_immune setter + immune_mb=1 (every psychic form blocked)\n"))
        if sid in TEMPS and sid != 162:
            delta, rounds, note = TEMPS[sid]
            add(sid, ("str", "// TODO(temp-mods)\n",
                      "// P5: temp mod %+d CS rounds=%d (%s; combat_temp)\n" % (delta, rounds, note)))
        if sid in (21, 331):
            add(sid, ("str", "// TODO(evade-rounds)\n",
                      "// P5: evade after three rounds CONFIRMED (source wording; draft allow_evade=1 evade_rounds=3 kept, evaded->13 wiring asserted)\n"))
        old_call = _call_line(name, cs, end, allow, evade, immune)
        head = ("// P5: Alether pre-combat drink offer (generic service; shops sects7/324 wording, erased on drink, +2 CS this combat)\n"
                "-> b21_offer_alether ->\n")
        for setter in SETTERS.get(sid, []):
            head += setter + "\n"
        if sid in TEMPS:
            delta, rounds, _note = TEMPS[sid]
            new_call = ('-> combat_temp("%s", %d, %d, %d, %d, %d, %d, %d) ->'
                        % (name, cs, end, allow, evade, immune_new, delta, rounds))
        else:
            new_call = _call_line(name, cs, end, allow, evade, immune_new)
        add(sid, ("str", old_call, head + new_call))
    add(31, ("str", "+ [Win this combat in four rounds or less.] **Win this combat in four rounds or less.** -> sect289",
             "+ {b21_win_rounds <= 4} [Win this combat in four rounds or less.] **Win this combat in four rounds or less.** -> sect289"))
    add(31, ("str", "+ [Win the combat in five rounds or more.] **Win the combat in five rounds or more.** -> sect195",
             "+ {b21_win_rounds >= 5} [Win the combat in five rounds or more.] **Win the combat in five rounds or more.** -> sect195"))
    add(33, ("str", "-> sect255",
             "// P5: Bow handed over too -- equipmnt lists Bow under (Weapons) and sect33 deletes all normal Weapons keeping only the Kai Weapon; deleted permanently (no return sect; contrast sect82/268); Quiver/Arrows are Special Items and are kept\n"
             "{ b21_has_bow == 1:\n"
             "    ~ b21_has_bow = 0\n"
             "    {\"\"}**Bow handed over (deleted).**\n"
             "}\n"
             "-> sect255"))
    seen_gate = set()
    for sid, old_line, expr, new_label in LEGS:
        tgt = re.search(r"-> sect(\d+)$", old_line).group(1)
        label = new_label or re.search(r"\[([^\]]*)\] \*\*", old_line).group(1)
        new_line = "+ {%s} [%s] **%s** -> sect%s" % (expr, label, label, tgt)
        if sid not in seen_gate:
            new_line = "// P5: discipline gate audit (positive leg gated; complement kept open)\n" + new_line
            seen_gate.add(sid)
        add(sid, ("str", old_line, new_line))
    return patches


PATCHES = build_patches()


def source_dir():
    """Materials subdir holding sect*.htm (B21 P4 pattern)."""
    cfg = json.loads((BOOK21 / "book.json").read_text(encoding="utf-8"))
    mat_env = os.environ.get("LONEWOLF_MATERIALS", "").strip()
    if mat_env:
        mat = Path(mat_env)
    else:
        mat = HERE.parents[1] / "Materials"
    return mat / cfg["materials_dir"] / cfg["source_subdir"]


def maintext_of(src_dir, sid):
    """Stripped maintext of one source sect (tags removed, links kept
    as [->N]); empty string if the sect file is missing."""
    p = src_dir / ("sect%d.htm" % sid)
    if not p.exists():
        return ""
    s = p.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r'<div class="maintext[^>]*>(.*?)<p id="page-navigation"', s, re.S)
    t = m.group(1) if m else s
    t = re.sub(r'<a href="sect(\d+)\.htm"[^>]*>(.*?)</a>', r"\2 [->\1]", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", html.unescape(t)).strip()


def source_sects_with(src_dir, needle):
    return [n for n in range(1, 351) if needle in maintext_of(src_dir, n).lower()]


# R1 review label-honesty sweep (decisions.log r1-labels):
# generic/pre-P5 complement and gated-leg labels renamed to name
# their discipline/item/amount (<=85 chars, digit-free). Applied as
# an idempotent per-knot post-pass in main() (B19 R1_RENAMES form).
R1_RENAMES = [
    (13, 'Use this Discipline.', 'Use Magi-magic.'),
    (13, 'Use it.', 'Use Elementalism.'),
    (97, 'Use this Discipline now.', 'Use Magi-magic.'),
    (97, 'Use it.', 'Use Elementalism.'),
    (121, 'Use this Discipline now.', 'Use Magi-magic.'),
    (121, 'Use it.', 'Use Elementalism.'),
    (299, 'Use this Discipline now.', 'Use Magi-magic.'),
    (299, 'Use it.', 'Use Elementalism.'),
    (83, 'Use it.', 'Use Kai-alchemy.'),
    (83, 'Use it (2).', 'Use Bardsmanship.'),
    (96, 'Do not.', 'Do not possess three Gold Crowns, or do not wish to stay.'),
    (96, 'Stay here for the night.', 'Stay here for the night (pay three Gold Crowns).'),
    (189, 'Do not.', 'Do not possess Deliverance, or decline to use it.'),
    (232, 'Do not.', 'Do not possess Telegnosis, or decline to use it.'),
    (238, 'Do not.', 'Do not possess a Bow shot or choose not to fire your Bow.'),
    (72, 'Choose not to use it.', 'Do not possess a Bow shot or choose not to fire your Bow.'),
    (75, 'Choose not to use it.', 'Do not possess a Bow shot or choose not to fire your Bow.'),
    (315, 'Choose not to use it.', 'Do not possess a Bow shot or choose not to fire your Bow.'),
    (13, 'Choose not to use either of them.', 'Do not possess Elementalism or Magi-magic, or choose not to use them.'),
    (97, 'Choose not to use either of them.', 'Do not possess Elementalism or Magi-magic, or choose not to use them.'),
    (121, 'Choose not to use either of them.', 'Do not possess Elementalism or Magi-magic, or choose not to use them.'),
    (299, 'Choose not to use either of them.', 'Do not possess Elementalism or Magi-magic, or choose not to use them.'),
    (66, 'Choose not to use them.', 'Do not possess Grand Huntmastery or Telegnosis, or choose not to use them.'),
    (83, 'Choose not to use them.', 'Do not possess Kai-alchemy or Bardsmanship, or choose not to use them.'),
    (187, 'Choose not to use them (Danger!).', 'Do not possess Kai-alchemy or Magi-magic, or decline them (Danger!).'),
    (211, 'Choose not to use them.', 'Do not possess Elementalism or Grand Nexus, or choose not to use them.'),
    (78, 'Chosen not to make use of them.', 'No Magi-magic, Kai-alchemy, or Elementalism, or decline them.'),
    (68, 'Nor a Bow, or if you choose not to use any of them.', 'No Kai-alchemy, Animal Mastery, or Bow shot, or decline them.'),
    (220, 'Nor a Bow, or if you choose not to use any of them.', 'No Kai-alchemy, Animal Mastery, or Bow shot, or decline them.'),
    (200, 'Nor a Bow, or if you choose not to use them.', 'No Kai-alchemy, Elementalism, or Bow shot, or decline them.'),
    (37, 'Do not have a musical instrument.', 'Do not possess both Bardsmanship and a musical instrument, or decline.'),
    (152, 'Amend your Action Chart accordingly.', 'Pay twenty Gold Crowns to cross the bridge.'),
    (152, 'Simply refuse to pay this sum.', 'Do not have enough Gold Crowns, or refuse to pay.'),
    (77, '7 Gold Crowns.', 'Pay seven Gold Crowns for the fare.'),
    (77, 'Do not possess 7 Gold Crowns.', 'Do not possess seven Gold Crowns, or decline to pay it.'),
    (14, 'Do not possess this Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (27, 'Do not possess this Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (48, 'Do not possess this Discipline.', 'Do not possess Kai-screen or choose not to use it.'),
    (53, 'Do not possess this Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (65, 'Do not possess this Discipline.', 'Do not possess Herbmastery or choose not to use it.'),
    (67, 'Do not possess this Grand Master Discipline.', 'Do not possess Elementalism or choose not to use it.'),
    (87, 'Do not possess this Grand Master Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (92, 'Do not possess this Grand Master Discipline.', 'Do not possess Animal Mastery or choose not to use it.'),
    (111, 'Do not possess this Grand Master Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (125, 'Do not possess this Grand Master Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (129, 'Do not possess this skill.', 'Do not possess Elementalism or choose not to use it.'),
    (150, 'Do not possess this skill.', 'Do not possess Astrology or choose not to use it.'),
    (160, 'Do not possess this Discipline.', 'Do not possess Deliverance or choose not to use it.'),
    (165, 'Do not possess this Discipline.', 'Do not possess Kai-screen or choose not to use it.'),
    (168, 'Do not possess this Grand Master Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (181, 'Do not possess this skill.', 'Do not possess Animal Mastery or choose not to use it.'),
    (190, 'Do not possess this Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (194, 'Do not possess this Grand Master Discipline.', 'Do not possess Animal Mastery or choose not to use it.'),
    (205, 'Do not possess this Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (218, 'Do not possess this Grand Master Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (224, 'Do not possess this Grand Master Discipline.', 'Do not possess Herbmastery or choose not to use it.'),
    (233, 'Do not possess this Grand Master Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (256, 'Do not possess this Grand Master Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (269, 'Do not possess this skill.', 'Do not possess Elementalism or choose not to use it.'),
    (278, 'Do not possess this skill.', 'Do not possess Grand Huntmastery or choose not to use it.'),
    (326, 'Do not possess this Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (335, 'Do not possess this Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (80, 'Do not possess this healing herb.', 'Do not possess Cowana or decline it.'),
    (89, 'Do not possess this Special Item.', 'Do not possess an Iron Skull or decline it.'),
    (302, 'Do not possess this Special Item.', "Do not possess Temujun's Ring or decline it."),
    (119, 'Do not possess both of these Grand Master Disciplines.', 'Do not possess both Grand Pathsmanship and Telegnosis, or decline both.'),
    (179, 'Do not possess both of these skills.', 'Do not possess both Grand Huntmastery and Telegnosis, or decline both.'),
    (177, 'Neither of these skills.', 'Do not possess Grand Huntmastery or Telegnosis, or decline them.'),
    (8, 'Do not wish to pay.', 'Have no Gold Crown, or do not wish to pay.'),
    (172, 'Do not wish to pay the balance.', 'Do not have six Gold Crowns, or do not wish to pay the balance.'),
    (310, 'Do not want to sell any of them.', 'Possess none of these items, or do not want to sell any of them.'),
    (251, 'Have nothing to offer.', 'Have nothing to offer, or choose to offer nothing.'),
    (54, 'Sell is the Iron Skull.', 'Sell the Iron Skull.'),
    (54, 'If it is the Siyen Crown.', 'Sell the Siyen Crown.'),
    (54, 'If it is the Kutyan Emerald.', 'Sell the Kutyan Emerald.'),
]


def apply_r1_renames(errors):
    """R1 label sweep: per-knot fragment renames over chunk files.

    Idempotent: a knot already carrying the new fragment (and not the
    old) is skipped on standalone reruns; any other state fails loud.
    """
    by_sid = {}
    for sid, old, new in R1_RENAMES:
        by_sid.setdefault(sid, []).append((old, new))
    for fname in CHUNKS:
        path = FULL / fname
        text = read_text(path)
        _head, spans = split_knots(text)
        segs = {}
        for sid, s, e in spans:
            if sid not in by_sid:
                continue
            seg = text[s:e]
            for old, new in by_sid[sid]:
                frag_old = "[%s] **%s**" % (old, old)
                frag_new = "[%s] **%s**" % (new, new)
                co, cn = seg.count(frag_old), seg.count(frag_new)
                if co == 1 and cn == 0:
                    seg = seg.replace(frag_old, frag_new)
                elif co == 0 and cn == 1:
                    pass
                else:
                    errors.append("sect%d R1 rename %r want old x1/new x0 or old x0/new x1, got old x%d new x%d" % (sid, old, co, cn))
            segs[sid] = seg
        if segs:
            out, last = [], 0
            for sid, s, e in spans:
                out.append(text[last:s])
                out.append(segs.get(sid, text[s:e]))
                last = e
            out.append(text[last:])
            new_text = "".join(out)
            if new_text != text:
                path.write_text(new_text, encoding="utf-8")


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.M,
                              no_marker_msg="sect{sid}: patched but no P5 marker (bug)",
                              draft_hint="run draft.py --book 21 first (then enrich_p1..p4)")
    if res is None:
        return 1
    patched, skipped = res
    apply_r1_renames(errors)
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    all_chunks = "\n".join(tables[s] for s in sorted(tables))
    rules = read_text(RULES) if RULES.exists() else ""

    # ---- rules.ink P5 additions -------------------------------------
    if rules.count("=== b21_offer_alether ===") != 1:
        errors.append("rules.ink b21_offer_alether knot want x1")
    if rules.count("VAR b21_allbutkai_immune = 0") != 1:
        errors.append("rules.ink b21_allbutkai_immune VAR want x1")
    if rules.count("VAR b21_alether_active = 0") != 1:
        errors.append("rules.ink b21_alether_active VAR want x1")
    if rules.count("b21_allbutkai_immune == 1") != 1 or rules.count("b21_allbutkai_immune == 0") != 2:
        errors.append("rules.ink allbutkai readers want x1 ==1 (psi_active) + x2 ==0 (bonus branches)")
    if rules.count("b21_alether_active == 1") != 2:
        errors.append("rules.ink alether_active readers want x2 (effective_cs + offer guard)")
    clr = rules[rules.find("=== function b21_clear_combat_flags() ==="):]
    clr = clr[:clr.find("~ return 1")]
    for var in ("b21_allbutkai_immune", "b21_alether_active"):
        if ("~ %s = 0" % var) not in clr:
            errors.append("rules.ink clear_combat_flags missing ~ %s = 0" % var)
    if rules.count("laumspur <= 0 and b21_cowana <= 0") != 2:
        errors.append("rules.ink tunnel Cowana guards want x2 (entry + loop)")
    if rules.count("[Swallow Cowana dose.]") != 1:
        errors.append("rules.ink Swallow Cowana choice want x1")
    if rules.count("-> b21_offer_laumspur ->") != 2:
        errors.append("rules.ink laumspur win-exit offers want x2 (plain + temp, P3-held)")

    # ---- chunk audits: Alether offer / setters / calls ---------------
    if all_chunks.count("-> b21_offer_alether ->") != 23:
        errors.append("chunks b21_offer_alether calls want x23 (one per combat sect), got %d"
                      % all_chunks.count("-> b21_offer_alether ->"))
    for sid in COMBAT_CALLS:
        knot = tables.get(sid, "")
        if knot.count("-> b21_offer_alether ->") != 1:
            errors.append("sect%d Alether offer want x1" % sid)
        elif knot.find("-> b21_offer_alether ->") > min(
                [knot.find(c) for c in ("-> combat(", "-> combat_temp(") if c in knot] or [0]):
            errors.append("sect%d Alether offer must precede the combat call" % sid)
    for var, want in (("b21_allbutkai_immune", 3), ("b21_kai_immune", 1),
                      ("b21_ignore_rounds", 1), ("b21_unarmed_rounds", 2)):
        got = all_chunks.count("~ %s = 1" % var)
        if got != want:
            errors.append("chunks setter ~ %s = 1 want x%d got x%d" % (var, want, got))
    # Immunity call args by family.
    call_re = re.compile(r'-> combat(?:_temp)?\("([^"]+)",\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)')
    for sid, (name, cs, end, allow, evade, immune) in sorted(COMBAT_CALLS.items()):
        m = call_re.search(tables.get(sid, ""))
        if not m:
            errors.append("sect%d combat call missing/unparseable" % sid)
            continue
        want_immune = 1 if sid in F1_MIND + F2_ALLBUTKAI + F3_ALL else 0
        if int(m.group(6)) != want_immune:
            errors.append("sect%d immune_mb want %d got %s" % (sid, want_immune, m.group(6)))
        if (m.group(1), int(m.group(2)), int(m.group(3))) != (name, cs, end):
            errors.append("sect%d combat stats drift %s" % (sid, m.groups()[:3]))
    # Temp calls exact.
    for sid, (delta, rounds, _note) in sorted(TEMPS.items()):
        name, cs, end, allow, evade, _im = COMBAT_CALLS[sid]
        want_immune = 1 if sid in F2_ALLBUTKAI else _im
        want = ('-> combat_temp("%s", %d, %d, %d, %d, %d, %d, %d) ->'
                % (name, cs, end, allow, evade, want_immune, delta, rounds))
        if want not in tables.get(sid, ""):
            errors.append("sect%d temp call want %s" % (sid, want))
    # Evade sects21/331 wiring.
    for sid in (21, 331):
        knot = tables.get(sid, "")
        if 'combat("Shadakine Raiders", 36, 40, 1, 3, 0)' not in knot:
            errors.append("sect%d evade-rounds call (allow1 evade3) missing" % sid)
        if 'combat_result == "evaded"' not in knot or "-> sect13" not in knot:
            errors.append("sect%d evaded->13 wiring missing" % sid)
    # Sect31 win-rounds partition.
    k31 = tables.get(31, "")
    if "+ {b21_win_rounds <= 4}" not in k31 or "-> sect289" not in k31:
        errors.append("sect31 win<=4 leg missing")
    if "+ {b21_win_rounds >= 5}" not in k31 or "-> sect195" not in k31:
        errors.append("sect31 win>=5 leg missing")
    # Sect295 FP shape held (wish-based branches, both open).
    k295 = tables.get(295, "")
    for want in ("+ [Obey the militiamen and remain standing where you are.]",
                 "+ [Attempt to evade them.] **Attempt to evade them.** -> sect36"):
        if want not in k295:
            errors.append("sect295 open leg missing: %s" % want[:50])

    # ---- gate audit ---------------------------------------------------
    for sid, old_line, expr, new_label in LEGS:
        tgt = re.search(r"-> sect(\d+)$", old_line).group(1)
        label = new_label or re.search(r"\[([^\]]*)\] \*\*", old_line).group(1)
        want = "+ {%s} [%s] **%s** -> sect%s" % (expr, label, label, tgt)
        if want not in tables.get(sid, ""):
            errors.append("sect%d gated leg missing: %s" % (sid, want[:70]))
    gate_sids = sorted({sid for sid, _o, _e, _l in LEGS})
    for sid in gate_sids:
        open_legs = [ln for ln in tables.get(sid, "").splitlines()
                     if ln.startswith("+") and "{" not in ln.split("[")[0]]
        if not open_legs:
            errors.append("sect%d all legs gated (complement must stay open)" % sid)
    # Danger lock unmoved: sect187 danger leg ungated + suffix held.
    k187 = tables.get(187, "")
    danger_line = "+ [Do not possess Kai-alchemy or Magi-magic, or decline them (Danger!).] **Do not possess Kai-alchemy or Magi-magic, or decline them (Danger!).** -> sect18"
    if danger_line not in k187:
        errors.append("sect187 danger leg (ungated, (Danger!)) missing/moved")
    # Label audit on touched gate sids (<=85, no sect digits, distinct).
    for sid in gate_sids:
        labs = []
        for ln in tables.get(sid, "").splitlines():
            s = ln.strip()
            if s.startswith("+") and "[" in s and "->" in s:
                m = re.search(r"\[([^\]]*)\]", s)
                if m:
                    if m.group(1) != "Continue.":
                        labs.append(m.group(1))
                    if len(m.group(1)) > 85:
                        errors.append("sect%d label exceeds 85: %s" % (sid, m.group(1)[:60]))
                    if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", m.group(1)):
                        errors.append("sect%d label has sect digits: %s" % (sid, m.group(1)[:60]))
        if len(labs) != len(set(labs)):
            errors.append("sect%d duplicate nav labels: %s" % (sid, labs))

    # ---- sect33 bow ruling -------------------------------------------
    k33 = tables.get(33, "")
    if "~ b21_has_bow = 0" not in k33 or "Bow handed over (deleted)." not in k33:
        errors.append("sect33 Bow-delete block missing")
    if "weapons = ()" not in k33:
        errors.append("sect33 P2 weapons=() block must be retained")
    if "~ b21_bow_confiscated = 1" not in tables.get(82, ""):
        errors.append("sect82 confiscation block must be retained (contrast)")

    # ---- rank / Sommerswerd negative census --------------------------
    for var in ("b21_guardian_double", "b21_twohand_gate", "b21_ray_only"):
        if ("~ %s = 1" % var) in all_chunks or ("~ %s = 1" % var) in rules:
            errors.append("inert-parity setter ~ %s = 1 must have 0 sites" % var)
    if "LIST_COUNT(grand_master) >= 11" not in rules:
        errors.append("rules sun_prince >=11 helper missing (rank inert audit)")
    if rules.count("[Use Kai-ray.]") != 3:
        errors.append("rules Kai-ray choices want x3 clone parity (unreachable at quota 5)")
    if "Sommerswerd" in all_chunks:
        errors.append("chunks Sommerswerd hits want 0 (series reset)")
    if "special += Sommerswerd" in all_chunks or "special += Sommerswerd" in rules:
        errors.append("Sommerswerd grants want 0")
    if "has_sommerswerd() == 1" not in rules:
        errors.append("rules Sommerswerd inert readers missing (parity census)")
    for var in ("b21_has_skarn_ska", "b21_has_platinum_ingot"):
        if ("~ %s = 1" % var) in all_chunks:
            errors.append("chunk setter ~ %s = 1 want 0 (absent in B21)" % var)

    # ---- source censuses (Kai Weapon / Alether / Cowana) -------------
    src_dir = source_dir()
    kai_sects = source_sects_with(src_dir, "kai weapon")
    if kai_sects != [33, 82, 118, 143, 302]:
        errors.append("source Kai Weapon mentions want [33,82,118,143,302], got %s" % kai_sects)
    named = ["spawnsmite", "alema", "magnara", "sunstrike", "kaistar",
             "valiance", "ulnarias", "raumas", "illuminatus", "firefall"]
    named_hits = []
    for n in range(1, 351):
        low = maintext_of(src_dir, n).lower()
        for nm in named:
            if re.search(r"\b" + nm + r"\b", low):
                named_hits.append((n, nm))
    if named_hits:
        errors.append("P0-RULING CONFLICT: named Kai Weapon sects found %s (situational census)" % named_hits)
    alether_sects = source_sects_with(src_dir, "alether")
    if alether_sects != [7, 324]:
        errors.append("source Alether mentions want [7,324], got %s" % alether_sects)
    cowana_sects = source_sects_with(src_dir, "cowana")
    if cowana_sects != [80, 243, 317]:
        errors.append("source Cowana mentions want [80,243,317], got %s" % cowana_sects)
    for kw in ("mustow", "sebaris", "gallowbrush"):
        hits = source_sects_with(src_dir, kw)
        if len(hits) != 1:
            errors.append("source %s mentions want exactly 1 shop sect, got %s" % (kw, hits))

    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print("p5: patched=%s" % sorted(patched))
    print("p5: skipped=%s" % sorted(skipped))
    print("p5: immunity F1=%s F2=%s F3=%s" % (F1_MIND, F2_ALLBUTKAI, F3_ALL))
    print("p5: temps=%s" % {s: TEMPS[s][:2] for s in sorted(TEMPS)})
    print("p5: gate legs=%d across %d sects" % (len(LEGS), len(gate_sids)))
    print("p5: Alether offer calls=23 Cowana choice x1 KaiWeapon mentions=%s named=%s"
          % (kai_sects, named_hits))
    counts = todo_counts(FULL, CHUNKS)
    print("p5: TODO remaining: %s total=%d" % (dict(sorted(counts.items())), sum(counts.values())))
    if counts:
        errors.append("P5 TODO remaining %s (want 0: immunity13/temp5/evade2 consumed)" % counts)
    if errors:
        for e in errors:
            print("ERROR: %s" % e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
