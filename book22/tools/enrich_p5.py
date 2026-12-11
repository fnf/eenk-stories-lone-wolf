#!/usr/bin/env python3
"""P5 combat specials + formal gate audit for Book 22 (idempotent).

Re-derived for B22 from B22 source maintext (Dec 11; see decisions.log
p5-*). Mechanism mirrors book21/tools/enrich_p5.py (sect-side setters
immediately before each combat call, cleared at every clone exit by
b22_clear_combat_flags, formal gate audit, danger locks held), with
every sect number/stat/target/amount B22-censused from Materials
XHTML maintext. Combat base stats (CS/END) are the P1-locked census
and are NOT changed here; P4 entry arrow spends at sects74/233 sit
before the combat calls and are preserved untouched (P5 setters are
inserted at the call line, after those blocks).

Psychic immunity, TWO B22 families (source combat-block sentences;
draft TODO(immunity) x7 consumed):
- Mindblast-only x5 [19,74,122,169,224] (Tzoog): immune to Mindblast
  but not Kai-surge -> immune_mb=1 at the call (draft arg already 1,
  kept). GM Mindblast +4 branch and retained Mindblast +2 blocked
  (both test immune_mb); Kai-surge +8 toggle stays open and retained
  Psi-surge stays open (psi_active Mindblast-precedence test fails
  open when immune_mb=1). No setter needed.
- Immune-to-all-forms x2 [67,166] (Nigumu-sa): setter
  b22_kai_immune=1 sect-side before the call + immune_mb 0->1.
  Every psychic form blocked (kai_active/psi_active flag tests).
  No all-but-Kai-surge (B21 F2) family exists in B22: the clone
  allbutkai reader stays inert parity (0 setters, asserted below).
  No Kai-ray/Kai-blast form exists in B22 either (clone Kai-ray
  choices unreachable at Senior 5 / Veteran 6 quotas).
Psi+Kai stacking is P3-coded (+8/+4 both charged where open);
Deliverance (+20 heal) is unaffected by every flag.

Temp CS mods (draft TODO(temp-mods) x6 consumed). B22 has NO
unconditional temp mods, so combat_temp has 0 B22 callers; the two
conditional forms are sect-side VAR setters read in
b22_effective_cs (cleared at combat exit):
- Valiance +8-instead-of-+5 at Tzoog x5 (the five temp-mods TODOs
  at sects19/74/122/169/224): conditional on wielding Valiance,
  coded as b22_kai_named_delta=3 sect-side (extra over +5 base).
- Sect67 oxygen -4 CS unless Grand Nexus (whole combat, no round
  limit stated): conditional setter b22_combat_cs_mod=-4 sect-side
  when Grand Nexus is NOT possessed. Sect166 (the other Nigumu-sa)
  has NO oxygen sentence and NO temp-mods TODO -- distinction held.
Sect67 is also the only potion-ban combat (unable to consume
potions prior to combat): no Alether offer is inserted there.

Kholo psychic susceptibility x2 [86,269] (NEW B22 family): source
sentence doubles Kai-surge (or Mindblast) bonuses when Kai-surge is
possessed and elected. Coded with the clone b22_psychic_double flag
sect-side before the call (reader in b22_bonus_psychic doubles the
summed psychic bonus; surge costs unchanged, B14/B15/B20 precedent).

Kai Weapon NAMED triggers only (user ruling; full situational table
in equipmnt.htm stays INERT). Amounts are TOTAL CS bonuses from the
equipmnt Kai Weapon table (unique-property column), coded as the
extra over the P3 +5 base via b22_kai_named_delta (suppressed while
forced unarmed, as a weapon bonus):
- Valiance (Sword, +8 vs magicians/creatures born of magic):
  * Tzoog x5 -- explicit "+8 instead of +5" at ALL five Tzoog sects
    (19/74/122/169/224), not only sect224. Extra +3.
  * Zhürc sects11/96/131/154/208/270 -- source sentence names
    Valiance and its unique-property bonus (amount +8 from the
    table). Extra +3. Sect176 (the seventh Zhürc combat) carries
    NO Kai Weapon sentence -- no trigger coded there. (Prior-audit
    "generic bonus vs Zhürc" hypothesis is contradicted: the
    trigger is Valiance-specific, source-verified per sect.)
- Nigumu-sa sects67/166: Ulnarias (Sword, +9 underwater) extra +4
  and Spawnsmite (Axe, +6 vs reptilian) extra +1. Ulnarias and
  Spawnsmite are DISTINCT Kai Weapons (Sword RN6 / Axe RN0 in the
  table), not aliases; both are named in both Nigumu-sa sentences.
- No other named Kai Weapon has a B22 combat trigger (other seven
  names: 0 maintext hits, asserted below). Generic weapon-skill /
  CWS base behaviour is unchanged.

Ignore-losses rounds (source scan of all 25 combat blocks):
sect11 first round, sect96 first two rounds, sect131 first round,
sect176 first round -> b22_ignore_rounds setter sect-side.
Unarmed: sect105 first round only (b22_unarmed_rounds=1; normal
weapon usable from round 2 per source) CONFIRMED; Gaolers
sects207/222 whole-fight unarmed (b22_force_unarmed=1 sect-side;
ignore all weapon bonuses).
Timed survival: Sesketera sects106/245 -- conduct combat for
2 rounds only, then break away to sect215 if still alive. Coded
via b22_survive_rounds=2 sect-side + a survived exit in the combat
clones (win/dead in the same round take precedence; caller routes
survived and win alike to sect215, draft-coded). The
"(with Medallion of Weaponskill)" foe title is descriptive only
(2 mentions bookwide, both Sesketera titles; the player item in
sect141 is the distinct Emerald Medallion).
No player evade exists inside any B22 combat (allow_evade=0 on all
25 calls): the four true evade offers [32,112,266,307] are
pre-combat wish branches (evade leg vs fight leg, both kept open),
audited at P5 by replacing the P2 evade-deferred comments -- there
are NO evade rounds in source for these sects (B21 sect295 pattern).

Alether / Seota Dust use hooks (B21 P5 precedent owned both):
- Alether: sole mention is the sect61 shop list (+2 CS when
  swallowed before combat). Generic pre-combat offer
  b22_offer_alether (rules knot held from P3) is inserted before
  every combat call x24 -- every combat except sect67 (potion ban
  above). Drink erases the toggle, sets b22_alether_active (+2 CS
  this combat, cleared at exit); Keep passes.
- Seota Dust: sect167 record sentence (restores 10 END, one use
  only; sold sect156, robbed sect223 -- both P2-coded). Use hook
  is the post-combat tunnel b22_offer_laumspur (plain+temp win
  exits): new Use choice erases the toggle, restores 10 END capped
  at lw_end_max with actual-delta print, loops. B22 has NO Cowana
  (0 mentions/setters; the clone Cowana tunnel choice stays inert
  parity). Talisman of Defiance (sect167: +2 CS) is coded in
  b22_effective_cs while possessed (Special-Item bonus, P2 handoff
  deferred its effect to P5); Eye of Lhaz has no use sect in B22
  (record/sell only, inert).

Formal gate audit (B21 P5 method): bookwide source scan for
"If you possess ..." sentences (350 sects), cross-checked against
the generated leg graph. Every remaining ungated POSITIVE
discipline leg is gated here (complements kept open); RNT-score
possess sentences were coded at P2 and are not legs. Danger lock
{2:303, 107:158, 133:236, 163:316, 292:27} unmoved: the sect133
Deliverance sibling ->46 is gated at P5 while its (Danger!) leg
->236 stays ungated with its suffix. Non-discipline possess legs
left open and documented: sect170 history leg (no setter exists;
wizard-history state is P3 scope) and sect174 Blanket item leg
(non-discipline audit scope; B21 P5 audited disciplines only).

Rank-helper / Sommerswerd negative census (held from P3): B22
quotas are 5 (Senior) / 6 (Veteran), so the >=11 Kai-ray tier can
never fire (clone choices stay unreachable parity); the two
setter-gated readers (guardian_double/twohand_gate) have 0
setters; Sommerswerd/Skarn/Platinum have 0 B22 setters/grants
(series reset). Asserted fail-loud below.

Idempotent: explicit ops skip knots containing `// P5:` (flags=re.M
per B22 P2/P3/P4 form). Fails loudly (exit 1) if any anchor/census
drifts. TODO at P5: immunity7 + temp-mods6 all consumed -> 0.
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
BOOK22 = HERE.parent
FULL = BOOK22 / "build" / "full"
CHUNKS = book_paths(BOOK22).chunks
RULES = BOOK22 / "rules.ink"

MARKER = "// P5:"

# ---------------------------------------------------------------- combat
# (name, ecs, eend, allow_evade, evade_rounds, draft immune_mb) per sect.
COMBAT_CALLS = {
    11: ("Zh\u00fcrc", 51, 39, 0, 0, 0),
    19: ("Tzoog", 45, 30, 0, 0, 1),
    67: ("Nigumu-sa", 40, 50, 0, 0, 0),
    74: ("Tzoog", 48, 32, 0, 0, 1),
    86: ("Kholo", 40, 28, 0, 0, 0),
    89: ("Wrok\u2019s Gate Guard", 30, 30, 0, 0, 0),
    96: ("Zh\u00fcrc", 52, 40, 0, 0, 0),
    105: ("Looters", 34, 29, 0, 0, 0),
    106: ("Sesketera (with Medallion of Weaponskill)", 53, 42, 0, 0, 0),
    110: ("6 Wrok\u2019s Henchmen", 38, 36, 0, 0, 0),
    122: ("Tzoog", 48, 32, 0, 0, 1),
    131: ("Zh\u00fcrc", 50, 38, 0, 0, 0),
    154: ("Zh\u00fcrc", 52, 40, 0, 0, 0),
    166: ("Nigumu-sa", 40, 50, 0, 0, 0),
    169: ("Tzoog", 48, 32, 0, 0, 1),
    176: ("Zh\u00fcrc", 51, 39, 0, 0, 0),
    207: ("Citadel Gaolers", 36, 36, 0, 0, 0),
    208: ("Zh\u00fcrc", 52, 40, 0, 0, 0),
    222: ("Citadel Gaolers", 36, 36, 0, 0, 0),
    224: ("Tzoog", 48, 32, 0, 0, 1),
    233: ("Looters", 34, 29, 0, 0, 0),
    245: ("Sesketera (with Medallion of Weaponskill)", 53, 42, 0, 0, 0),
    269: ("Kholo", 40, 28, 0, 0, 0),
    270: ("Zh\u00fcrc", 52, 40, 0, 0, 0),
    340: ("6 Masama Street-thugs", 38, 36, 0, 0, 0),
}

TZOOOG = [19, 74, 122, 169, 224]          # Mindblast-only immunity family
NIGUMU = [67, 166]                        # immune-to-all-forms family
KHOLO = [86, 269]                         # psychic-double susceptibility
IGNORE_ROUNDS = {11: 1, 96: 2, 131: 1, 176: 1}
ZHURC_VALIANCE = [11, 96, 131, 154, 208, 270]  # Valiance named trigger (not 176)
TODO_TEMP = [19, 67, 74, 122, 169, 224]
TODO_IMMUNE = [19, 67, 74, 122, 166, 169, 224]

VALIANCE_BLOCK = ('{ b22_kai_weapon == "Valiance":\n'
                  '    ~ b22_kai_named_delta = 3\n'
                  '}\n')
NIGUMU_BLOCK = ('{ b22_kai_weapon == "Ulnarias":\n'
                '    ~ b22_kai_named_delta = 4\n'
                '}\n'
                '{ b22_kai_weapon == "Spawnsmite":\n'
                '    ~ b22_kai_named_delta = 1\n'
                '}\n')
OXYGEN_BLOCK = ('{ b22_has_gm(GrandNexus) == 0:\n'
                '    ~ b22_combat_cs_mod = -4\n'
                '}\n')

# Sect-side setter blocks inserted immediately before the combat call
# (after the Alether offer, except sect67 which has no offer).
SETTERS = {}
for _sid in NIGUMU:
    SETTERS[_sid] = ["~ b22_kai_immune = 1"]
SETTERS[67] = SETTERS[67] + [OXYGEN_BLOCK.rstrip("\n")]
for _sid in KHOLO:
    SETTERS[_sid] = ["~ b22_psychic_double = 1"]
for _sid, _n in sorted(IGNORE_ROUNDS.items()):
    SETTERS[_sid] = ["~ b22_ignore_rounds = %d" % _n]
SETTERS[105] = ["~ b22_unarmed_rounds = 1"]
for _sid in (207, 222):
    SETTERS[_sid] = ["~ b22_force_unarmed = 1"]
for _sid in (106, 245):
    SETTERS[_sid] = ["~ b22_survive_rounds = 2"]
for _sid in TZOOOG + ZHURC_VALIANCE:
    SETTERS.setdefault(_sid, []).append(VALIANCE_BLOCK.rstrip("\n"))
for _sid in NIGUMU:
    SETTERS[_sid].append(NIGUMU_BLOCK.rstrip("\n"))

# ---------------------------------------------------------------- gates
GP = "b22_has_gm(GrandPathsmanship) == 1"
TE = "b22_has_gm(Telegnosis) == 1"
KA = "b22_has_gm(KaiAlchemy) == 1"
MM = "b22_has_gm(MagiMagic) == 1"
KSURGE = "b22_has_gm(KaiSurge) == 1"
DEL = "b22_has_gm(Deliverance) == 1"
ASSIM = "b22_has_gm(Assimilance) == 1"
ASSIM_SUP = ASSIM + " and b22_is_superior() == 1"
GN = "b22_has_gm(GrandNexus) == 1"
AM = "b22_has_gm(AnimalMastery) == 1"
ELEM = "b22_has_elementalism == 1"
BARD = "b22_has_bardsmanship == 1"
HERB = "b22_has_herbmastery == 1"

# Positive discipline legs newly gated at P5: (sid, exact old line,
# gate expr, new label or None to keep the draft label). Complements
# stay open. Bookwide "If you possess ..." census Dec 11 (see
# docstring); P2/P3/P4-gated legs are re-verified in the audit, not here.
LEGS = [
    (18, "+ [Grand Pathsmanship.] **Grand Pathsmanship.** -> sect72", GP, None),
    (35, "+ [The Grand Master Discipline of Telegnosis.] **The Grand Master Discipline of Telegnosis.** -> sect111", TE, None),
    (41, "+ [Use it.] **Use it.** -> sect19", KA, "Use Kai-alchemy."),
    (41, "+ [Use it (2).] **Use it (2).** -> sect122", MM, "Use Magi-magic."),
    (41, "+ [Use it (3).] **Use it (3).** -> sect169", KSURGE, "Use Kai-surge."),
    (50, "+ [Kai-alchemy.] **Kai-alchemy.** -> sect127", KA, None),
    (90, "+ [Use it.] **Use it.** -> sect19", KA, "Use Kai-alchemy."),
    (90, "+ [Use it (2).] **Use it (2).** -> sect122", MM, "Use Magi-magic."),
    (90, "+ [Use it (3).] **Use it (3).** -> sect169", KSURGE, "Use Kai-surge."),
    (113, "+ [The Discipline of Kai-surge.] **The Discipline of Kai-surge.** -> sect37", KSURGE, None),
    (133, "+ [The Grand Master Discipline of Deliverance.] **The Grand Master Discipline of Deliverance.** -> sect46", DEL, None),
    (145, "+ [Grand Pathsmanship.] **Grand Pathsmanship.** -> sect292", GP, None),
    (146, "+ [Use it.] **Use it.** -> sect48", ELEM, "Use Elementalism."),
    (149, "+ [Assimilance.] **Assimilance.** -> sect335", ASSIM, None),
    (155, "+ [Use it.] **Use it.** -> sect193", MM, "Use Magi-magic."),
    (155, "+ [Use it (2).] **Use it (2).** -> sect26", KA, "Use Kai-alchemy."),
    (173, "+ [Use it.] **Use it.** -> sect327", KSURGE, "Use Kai-surge."),
    (173, "+ [Use it (2).] **Use it (2).** -> sect14", BARD, "Use Bardsmanship."),
    (175, "+ [Assimilance and have attained the rank of Kai Grand Master Superior.] **Assimilance and have attained the rank of Kai Grand Master Superior.** -> sect234", ASSIM_SUP, None),
    (175, "+ [Use it.] **Use it.** -> sect302", GN, "Use Grand Nexus."),
    (177, "+ [The Discipline of Grand Nexus.] **The Discipline of Grand Nexus.** -> sect41", GN, None),
    (179, "+ [Elementalism.] **Elementalism.** -> sect318", ELEM, None),
    (209, "+ [Use it.] **Use it.** -> sect346", AM, "Use Animal Mastery."),
    (209, "+ [Use it (2).] **Use it (2).** -> sect185", KSURGE, "Use Kai-surge."),
    (209, "+ [Use it (3).] **Use it (3).** -> sect269", BARD, "Use Bardsmanship."),
    (215, "+ [Kai-alchemy.] **Kai-alchemy.** -> sect75", KA, None),
    (230, "+ [Use it (2).] **Use it (2).** -> sect47", MM, "Use Magi-magic."),
    (230, "+ [Use it (3).] **Use it (3).** -> sect313", KA, "Use Kai-alchemy."),
    (254, "+ [Assimilance and have attained the rank of Kai Grand Master Superior.] **Assimilance and have attained the rank of Kai Grand Master Superior.** -> sect96", ASSIM_SUP, None),
    (254, "+ [Use it.] **Use it.** -> sect131", KA, "Use Kai-alchemy."),
    (255, "+ [Use it.] **Use it.** -> sect192", KA, "Use Kai-alchemy."),
    (255, "+ [Use it (2).] **Use it (2).** -> sect70", MM, "Use Magi-magic."),
    (265, "+ [Use it.] **Use it.** -> sect182", ELEM, "Use Elementalism."),
    (265, "+ [Use it (2).] **Use it (2).** -> sect115", KSURGE, "Use Kai-surge."),
    (265, "+ [Use it (3).] **Use it (3).** -> sect65", GN, "Use Grand Nexus."),
    (285, "+ [Kai-alchemy.] **Kai-alchemy.** -> sect336", KA, None),
    (289, "+ [Herbmastery.] **Herbmastery.** -> sect104", HERB, None),
    (291, "+ [The Grand Master Discipline of Herbmastery.] **The Grand Master Discipline of Herbmastery.** -> sect212", HERB, None),
    (296, "+ [Grand Pathsmanship.] **Grand Pathsmanship.** -> sect273", GP, None),
    (338, "+ [Kai-alchemy.] **Kai-alchemy.** -> sect127", KA, None),
]

# Evade audit: P2 comments on the four pre-combat evade-branch sects are
# replaced with the P5-confirmed ruling (no chunk behaviour change).
EVADE_COMMENTS = {
    32: ("// P2: evade-deferred resolved as branch (evade-hide ->210 / stand ->52 kept open; gaol confiscation coded at dests; evade-rounds pricing is P5)",
         "// P5: evade audit CONFIRMED pre-combat branch (evade-hide ->210 / stand ->52 kept open; no in-sect combat and no evade rounds in source; gaol confiscation coded at dests P2)"),
    112: ("// P2: evade-deferred resolved as pre-combat branch (no in-sect combat; stand ->270 / evade-climb ->242 kept open; evade-rounds pricing is P5 at combat sects, B21 sect295 pattern)",
          "// P5: evade audit CONFIRMED pre-combat branch (stand ->270 / evade-climb ->242 kept open; no in-sect combat and no evade rounds in source; B21 sect295 pattern)"),
    266: ("// P2: evade-deferred resolved as branch (draft -3 END coded above with survivor print; attack ->82 / evade ->143 kept open; evade-rounds pricing is P5)",
          "// P5: evade audit CONFIRMED pre-combat branch (attack ->82 / evade ->143 kept open; no in-sect combat and no evade rounds in source)"),
    307: ("// P2: evade-deferred resolved as branch (attack ->82 / evade ->143 kept open; evade-rounds pricing is P5)",
          "// P5: evade audit CONFIRMED pre-combat branch (attack ->82 / evade ->143 kept open; no in-sect combat and no evade rounds in source)"),
}
# (evade target, fight target) per evade sect, source-verified.
EVADE_LEGS = {32: (210, 52), 112: (242, 270), 266: (143, 82), 307: (143, 82)}


def _call_line(name, cs, end, allow, evade, immune):
    return '-> combat("%s", %d, %d, %d, %d, %d) ->' % (name, cs, end, allow, evade, immune)


def _special_notes(sid):
    notes = []
    if sid in TZOOOG:
        notes.append("// P5: Mindblast-only immunity (immune_mb=1 at call; Kai-surge/Psi-surge open) + Valiance named trigger set below\n")
    if sid in ZHURC_VALIANCE:
        notes.append("// P5: Valiance named trigger set below (unique-property bonus, +8 total)\n")
    if sid in NIGUMU:
        notes.append("// P5: immune to all forms of psychic attack (kai_immune setter + immune_mb=1 at call) + Ulnarias/Spawnsmite named triggers set below\n")
    if sid == 67:
        notes.append("// P5: oxygen -4 CS unless Grand Nexus (b22_combat_cs_mod setter below); potions barred prior to combat -- NO Alether offer at this sect\n")
    if sid in KHOLO:
        notes.append("// P5: Kholo psychic susceptibility (b22_psychic_double setter below; Kai-surge/Mindblast bonuses doubled, costs unchanged)\n")
    if sid in IGNORE_ROUNDS:
        notes.append("// P5: ignore ENDURANCE losses in the first %d round(s) (b22_ignore_rounds setter below)\n" % IGNORE_ROUNDS[sid])
    if sid == 105:
        notes.append("// P5: unarmed first round only (b22_unarmed_rounds=1 setter below; normal weapon usable from round 2)\n")
    if sid in (207, 222):
        notes.append("// P5: whole-fight unarmed (b22_force_unarmed=1 setter below; ignore all weapon bonuses)\n")
    if sid in (106, 245):
        notes.append("// P5: timed survival -- 2 rounds only, then break away to sect215 if still alive (b22_survive_rounds=2 setter below); Medallion title is descriptive only\n")
    return notes


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    for sid, (name, cs, end, allow, evade, immune) in sorted(COMBAT_CALLS.items()):
        if sid in TODO_TEMP:
            if sid == 67:
                note = "// P5: temp-mods consumed -- oxygen -4 CS unless Grand Nexus coded below (b22_combat_cs_mod setter)\n"
            else:
                note = "// P5: temp-mods consumed -- Valiance named trigger (+8 total instead of +5) coded below (b22_kai_named_delta setter)\n"
            add(sid, ("str", "// TODO(temp-mods)\n", note))
        if sid in TODO_IMMUNE:
            if sid in TZOOOG:
                note = "// P5: immunity consumed -- Mindblast-only family (immune_mb=1 at call, draft arg kept; Kai-surge/Psi-surge open)\n"
            else:
                note = "// P5: immunity consumed -- immune-to-all-forms family (kai_immune setter below + immune_mb 0->1 at call)\n"
            add(sid, ("str", "// TODO(immunity)\n", note))
        immune_new = 1 if sid in NIGUMU else immune
        head = ""
        for note in _special_notes(sid):
            head += note
        if sid == 67:
            head += "// P5: NO Alether offer (source potion ban prior to combat)\n"
        else:
            head += ("// P5: Alether pre-combat drink offer (generic service; shop sect61 wording, erased on drink, +2 CS this combat)\n"
                     "-> b22_offer_alether ->\n")
        for setter in SETTERS.get(sid, []):
            head += setter + "\n"
        old_call = _call_line(name, cs, end, allow, evade, immune)
        new_call = _call_line(name, cs, end, allow, evade, immune_new)
        add(sid, ("str", old_call, head + new_call))

    for sid, (old, new) in sorted(EVADE_COMMENTS.items()):
        add(sid, ("str", old + "\n", new + "\n"))

    # R1: sect347 possess-Kai-alchemy leg gated (possess + do-not-possess
    # sentences verified in source maintext; missed by the gate audit
    # below at P5). Complement kept open (renamed in R1_RENAMES).
    add(347, ("str", "+ [Kai-alchemy.] **Kai-alchemy.** -> sect263\n",
              "// P5: discipline gate audit residual (R1) -- possess-Kai-alchemy leg gated here\n"
              "+ {b22_has_gm(KaiAlchemy) == 1} [Kai-alchemy.] **Kai-alchemy.** -> sect263\n"))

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
    """Materials subdir holding sect*.htm (B22 P4 pattern)."""
    cfg = json.loads((BOOK22 / "book.json").read_text(encoding="utf-8"))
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


# R1 label sweep (B21 R1_RENAMES mechanism): complements that claimed
# non-possession while code-open, unnamed gated "Use it." legs, the
# sect254 lumped complement and price-omitting labels renamed to name
# their discipline/item/amount (<=85 chars). Idempotent per-knot pass.
R1_RENAMES = [
    (18, 'Do not possess this skill.', 'Do not possess Grand Pathsmanship or choose not to use it.'),
    (35, 'Do not possess this skill.', 'Do not possess Telegnosis or choose not to use it.'),
    (145, 'Do not possess this Discipline.', 'Do not possess Grand Pathsmanship or choose not to use it.'),
    (149, 'Do not possess this Grand Master Discipline.', 'Do not possess Assimilance or choose not to use it.'),
    (153, 'Do not possess this Grand Master Discipline.', 'Do not possess Elementalism or choose not to use it.'),
    (156, 'Do not possess this skill.', 'Do not possess Deliverance or choose not to use it.'),
    (179, 'Do not possess this Grand Master Discipline.', 'Do not possess Elementalism or choose not to use it.'),
    (213, 'Do not possess this Grand Master Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (215, 'Do not possess this Grand Master Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (221, 'Do not possess this Grand Master Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (280, 'Do not possess this Special Item.', 'Do not possess the Siyen Crown or decline it.'),
    (289, 'Do not possess this Grand Master Discipline.', 'Do not possess Herbmastery or choose not to use it.'),
    (291, 'Do not possess this skill.', 'Do not possess Herbmastery or choose not to use it.'),
    (296, 'Do not possess this Grand Master Discipline.', 'Do not possess Grand Pathsmanship or choose not to use it.'),
    (317, 'Do not possess this Grand Master Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (347, 'Do not possess this Grand Master Discipline.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (20, 'Use it.', 'Use Assimilance.'),
    (20, 'Use it (2).', 'Use Kai-alchemy.'),
    (20, 'Use it (3).', 'Use Magi-magic.'),
    (24, 'Use it.', 'Use Grand Nexus.'),
    (196, 'Use it.', 'Use Kai-alchemy.'),
    (196, 'Use it (2).', 'Use Elementalism.'),
    (196, 'Use it (3).', 'Use Magi-magic.'),
    (220, 'Use it.', 'Use Elementalism.'),
    (264, 'Use it.', 'Use Telegnosis.'),
    (264, 'Use it (2).', 'Use Kai-alchemy.'),
    (267, 'Use it (2).', 'Use Kai-alchemy.'),
    (267, 'Use it (3).', 'Use Elementalism.'),
    (275, 'Use it.', 'Use Elementalism.'),
    (275, 'Use it (2).', 'Use Kai-alchemy.'),
    (66, 'Do not have 2 Nobles.', 'Do not have two Nobles, or choose not to pay for the crossing.'),
    (211, 'Do not have 2 Nobles.', 'Do not have two Nobles, or choose not to pay for the crossing.'),
    (341, 'Do not have 2 Nobles.', 'Do not have two Nobles, or choose not to pay for the crossing.'),
    (254, 'Yet to attain the required level of Kai Mastery.', 'No Assimilance of Superior rank, no Kai-alchemy, or decline them.'),
    (78, 'Not.', 'Have not visited Bisutan, or choose not to go there.'),
    (138, 'Enter the tavern.', 'Enter the tavern (pay two Nobles).'),
    (126, 'Buy the doll but would first like to barter.', 'Buy the doll but would first like to barter (pay seven Gold Crowns).'),
]


# R2 label sweep (R1 mechanism cloned): bare "Do not." complements,
# decliner-only truncations, lumped disjunctions and price-omitting
# gated labels the R1 sweep missed, renamed to sibling-named forms
# (<=85 chars, digit-free). Idempotent per-knot pass like R1.
R2_RENAMES = [
    (50, 'Do not.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (338, 'Do not.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (113, 'Do not.', 'Do not possess Kai-surge or choose not to use it.'),
    (133, 'Do not (Danger!).', 'Do not possess Deliverance or choose not to use it (Danger!).'),
    (174, 'Do not.', 'Do not possess a Blanket or decline it.'),
    (177, 'Do not.', 'Do not possess Grand Nexus or choose not to use it.'),
    (285, 'Do not.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (150, 'Do not.', 'Do not possess a Bow shot or choose not to fire your Bow.'),
    (349, 'Do not.', 'Do not possess a Bow shot or choose not to fire your Bow.'),
    (30, 'Do not.', 'Do not buy the man an ale.'),
    (232, 'Do not.', 'Do not buy the man an ale.'),
    (300, 'Do not.', 'Do not pay the innkeeper six Nobles.'),
    (43, 'Choose not to use it.', 'Do not possess a Bow shot or choose not to fire your Bow.'),
    (46, 'Choose not to use it.', 'Do not possess a Bow shot or choose not to fire your Bow.'),
    (87, 'Choose not to use it.', 'Do not possess a Bow shot or choose not to fire your Bow.'),
    (322, 'Choose not to use it.', 'Do not possess a Bow shot or choose not to fire your Bow.'),
    (140, 'Choose not to use it.', 'Do not possess a Bow shot or choose not to fire your Bow.'),
    (140, 'Fire your Bow.', 'Fire your Bow (two Arrows).'),
    (146, 'Choose not to use it.', 'Do not possess Elementalism or choose not to use it.'),
    (220, 'Choose not to use it.', 'Do not possess Elementalism or choose not to use it.'),
    (155, 'Choose not to use them.', 'Do not possess Magi-magic or Kai-alchemy, or choose not to use them.'),
    (173, 'Choose not to use them.', 'Do not possess Kai-surge or Bardsmanship, or choose not to use them.'),
    (255, 'Choose not to use them.', 'Do not possess Kai-alchemy or Magi-magic, or choose not to use them.'),
    (264, 'Choose not to use them.', 'Do not possess Telegnosis or Kai-alchemy, or choose not to use them.'),
    (265, 'Choose not to use them.', 'Do not possess Elementalism, Kai-surge, or Grand Nexus, or decline them.'),
    (275, 'Choose not to use them.', 'Do not possess Elementalism or Kai-alchemy, or choose not to use them.'),
    (20, 'Choose not to use any of them.', 'Do not possess Assimilance, Kai-alchemy, or Magi-magic, or decline them.'),
    (41, 'Choose not to use any of them.', 'Do not possess Kai-alchemy, Magi-magic, or Kai-surge, or decline them.'),
    (90, 'Choose not to use any of them.', 'Do not possess Kai-alchemy, Magi-magic, or Kai-surge, or decline them.'),
    (196, 'Choose not to use any of them.', 'Do not possess Kai-alchemy, Elementalism, or Magi-magic, or decline them.'),
    (209, 'Choose not to use any of them.', 'Do not possess Animal Mastery, Kai-surge, or Bardsmanship, or decline them.'),
    (24, 'Have yet to attain the required level of Kai Mastery, or choose not to use.', 'No Assimilance of Superior rank, no Grand Nexus, or decline them.'),
    (175, 'Have yet to attain the required level of Kai Mastery, or choose not to use.', 'No Assimilance of Superior rank, no Grand Nexus, or decline them.'),
    (230, 'Nor any of these skills, or if you choose not to use them.', 'No Bow shot, Magi-magic, or Kai-alchemy, or decline them.'),
    (267, 'Nor any of these skills, or if you decide not to use them.', 'No Bow shot, Kai-alchemy, or Elementalism, or decline them.'),
    (23, 'Buy some food and ale.', 'Buy some food and ale (pay two Nobles).'),
    (30, 'Buy the man an ale.', 'Buy the man an ale (pay one Noble).'),
    (232, 'Buy the man an ale.', 'Buy the man an ale (pay one Noble).'),
    (114, 'Buy a Meal here.', 'Buy a Meal here (pay four Nobles).'),
    (69, 'Do not.', 'Do not visit the shrine.'),  # R2 lock-caught: plain open pair, decline-only
]


# R3 label sweep (R1 mechanism cloned): the last bare "Not." complement
# (sect170 Barrakeesh history, gate stays documented-open), crossing
# positives that hid the fare their siblings name (sects66/211/341), and
# sect278's unconditional "Leave after selling." (<=85 chars, digit-free).
R3_RENAMES = [
    (170, 'Not.', 'Have not visited Barrakeesh in a previous Lone Wolf New Order adventure.'),
    (66, 'Can afford the price of the crossing.', 'Pay two Nobles for the crossing.'),
    (211, 'Can afford the price of the crossing.', 'Pay two Nobles for the crossing.'),
    (341, 'Can afford the price of the crossing.', 'Pay two Nobles for the crossing.'),
    (278, 'Leave after selling.', 'Leave the trader.'),
]


def apply_r2_renames(errors):
    """R2 label sweep: same per-knot idempotent pass as R1."""
    by_sid = {}
    for sid, old, new in R2_RENAMES:
        if len(new) > 85:
            errors.append("sect%d R2 rename new label >85 chars: %r" % (sid, new))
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
                    errors.append("sect%d R2 rename %r want old x1/new x0 or old x0/new x1, got old x%d new x%d" % (sid, old, co, cn))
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


def apply_r3_renames(errors):
    """R3 label sweep: same per-knot idempotent pass as R1."""
    by_sid = {}
    for sid, old, new in R3_RENAMES:
        if len(new) > 85:
            errors.append("sect%d R3 rename new label >85 chars: %r" % (sid, new))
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
                    errors.append("sect%d R3 rename %r want old x1/new x0 or old x0/new x1, got old x%d new x%d" % (sid, old, co, cn))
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


def apply_r1_renames(errors):
    """R1 label sweep: per-knot fragment renames over chunk files.

    Idempotent: a knot already carrying the new fragment (and not the
    old) is skipped on standalone reruns; any other state fails loud.
    """
    by_sid = {}
    for sid, old, new in R1_RENAMES:
        if len(new) > 85:
            errors.append("sect%d R1 rename new label >85 chars: %r" % (sid, new))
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
                              draft_hint="run draft.py --book 22 first (then enrich_p1..p4)")
    if res is None:
        return 1
    patched, skipped = res
    apply_r1_renames(errors)
    apply_r2_renames(errors)
    apply_r3_renames(errors)
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    all_chunks = "\n".join(tables[s] for s in sorted(tables))
    rules = read_text(RULES) if RULES.exists() else ""

    def err(cond, msg):
        if not cond:
            errors.append(msg)

    # ---- rules.ink P5 additions -------------------------------------
    err(rules.count("=== b22_offer_alether ===") == 1,
        "rules.ink b22_offer_alether knot want x1")
    for var in ("b22_allbutkai_immune", "b22_alether_active", "b22_kai_named_delta",
                "b22_combat_cs_mod", "b22_survive_rounds"):
        err(rules.count("VAR %s = 0" % var) == 1,
            "rules.ink VAR %s want x1" % var)
        want_clears = 2 if var == "b22_allbutkai_immune" else 3
        err(rules.count("~ %s = 0" % var) == want_clears,
            "rules.ink ~ %s = 0 clears want x%d (clear_combat_flags/reset_gear/wiz_reset; allbutkai clone-held x2), got %d"
            % (var, want_clears, rules.count("~ %s = 0" % var)))
    err(rules.count("b22_allbutkai_immune == 1") == 1 and rules.count("b22_allbutkai_immune == 0") == 2,
        "rules.ink allbutkai readers want x1 ==1 (psi_active) + x2 ==0 (bonus branches); B22 has no F2 family, reader inert")
    err(rules.count("b22_alether_active == 1") == 2,
        "rules.ink alether_active readers want x2 (effective_cs + offer guard)")
    err(rules.count("{ b22_kai_named_delta != 0 and b22_force_unarmed == 0:") == 1,
        "rules.ink kai_named_delta effective_cs reader want x1")
    err(rules.count("{ b22_combat_cs_mod != 0:") == 1,
        "rules.ink combat_cs_mod effective_cs reader want x1")
    err(rules.count("{ b22_has_talisman_defiance == 1:\n    ~ cs = cs + 2\n}") == 1,
        "rules.ink Talisman +2 block want x1")
    clr = rules[rules.find("=== function b22_clear_combat_flags() ==="):]
    clr = clr[:clr.find("~ return 1")]
    for var in ("b22_kai_immune", "b22_psychic_double", "b22_ignore_rounds",
                "b22_force_unarmed", "b22_unarmed_rounds", "b22_kai_named_delta",
                "b22_combat_cs_mod", "b22_survive_rounds", "b22_allbutkai_immune",
                "b22_alether_active"):
        err(("~ %s = 0" % var) in clr,
            "rules.ink clear_combat_flags missing ~ %s = 0" % var)
    err(rules.count('combat_result = "survived"') == 3,
        "rules.ink survived exits want x3 (combat/combat_temp/combat_threshold clones)")
    err(rules.count("{ b22_survive_rounds > 0 and round >= b22_survive_rounds and lw_dead == 0:") == 3,
        "rules.ink survive_rounds clone tests want x3")
    err(rules.count("laumspur <= 0 and b22_cowana <= 0 and b22_has_seota_dust == 0") == 2,
        "rules.ink tunnel guards want x2 widened with Seota (entry + loop)")
    err(rules.count("[Use Pouch of Seota Dust.]") == 1,
        "rules.ink Seota Dust use choice want x1")
    err(rules.count("[Swallow Cowana dose.]") == 1,
        "rules.ink Swallow Cowana choice want x1 (inert parity: 0 B22 setters, asserted below)")
    err(rules.count("-> b22_offer_laumspur ->") == 2,
        "rules.ink laumspur win-exit offers want x2 (plain + temp, threshold untunnelled)")

    # ---- chunk audits: Alether offer / setters / calls ---------------
    err(all_chunks.count("-> b22_offer_alether ->") == 24,
        "chunks b22_offer_alether calls want x24 (all combats except sect67 potion ban), got %d"
        % all_chunks.count("-> b22_offer_alether ->"))
    for sid in COMBAT_CALLS:
        knot = tables.get(sid, "")
        want_offer = 0 if sid == 67 else 1
        err(knot.count("-> b22_offer_alether ->") == want_offer,
            "sect%d Alether offer want x%d" % (sid, want_offer))
        call_at = knot.find("-> combat(")
        if want_offer:
            err(0 <= knot.find("-> b22_offer_alether ->") < call_at,
                "sect%d Alether offer must precede the combat call" % sid)
    # Sect67 potion ban: no offer, ban comment held.
    err("NO Alether offer (source potion ban" in tables.get(67, ""),
        "sect67 potion-ban comment missing")

    def setter_sids(fragment):
        return sorted(s for s in tables if fragment in tables[s])

    err(setter_sids("~ b22_kai_immune = 1") == NIGUMU,
        "kai_immune setters want %s, got %s" % (NIGUMU, setter_sids("~ b22_kai_immune = 1")))
    err(setter_sids("~ b22_psychic_double = 1") == KHOLO,
        "psychic_double setters want %s, got %s" % (KHOLO, setter_sids("~ b22_psychic_double = 1")))
    err(setter_sids("~ b22_unarmed_rounds = 1") == [105],
        "unarmed_rounds setters want [105], got %s" % setter_sids("~ b22_unarmed_rounds = 1"))
    err(setter_sids("~ b22_force_unarmed = 1") == [207, 222],
        "force_unarmed setters want [207,222], got %s" % setter_sids("~ b22_force_unarmed = 1"))
    err(setter_sids("~ b22_survive_rounds = 2") == [106, 245],
        "survive_rounds setters want [106,245], got %s" % setter_sids("~ b22_survive_rounds = 2"))
    err(setter_sids("~ b22_combat_cs_mod = -4") == [67],
        "combat_cs_mod setters want [67], got %s" % setter_sids("~ b22_combat_cs_mod = -4"))
    err(setter_sids("~ b22_kai_named_delta = 3") == sorted(TZOOOG + ZHURC_VALIANCE),
        "Valiance named-delta setters (+3) want %s, got %s"
        % (sorted(TZOOOG + ZHURC_VALIANCE), setter_sids("~ b22_kai_named_delta = 3")))
    err(setter_sids("~ b22_kai_named_delta = 4") == NIGUMU,
        "Ulnarias named-delta setters (+4) want %s, got %s" % (NIGUMU, setter_sids("~ b22_kai_named_delta = 4")))
    err(setter_sids("~ b22_kai_named_delta = 1") == NIGUMU,
        "Spawnsmite named-delta setters (+1) want %s, got %s" % (NIGUMU, setter_sids("~ b22_kai_named_delta = 1")))
    ignore_got = {}
    for sid in COMBAT_CALLS:
        m = re.search(r"~ b22_ignore_rounds = (\d)", tables.get(sid, ""))
        if m:
            ignore_got[sid] = int(m.group(1))
    err(ignore_got == IGNORE_ROUNDS,
        "ignore_rounds setters want %s, got %s" % (IGNORE_ROUNDS, ignore_got))
    # Setters must precede the combat call in their knot.
    for sid in sorted(SETTERS):
        knot = tables.get(sid, "")
        call_at = knot.find("-> combat(")
        for setter in SETTERS[sid]:
            first = setter.split("\n")[0][:40]
            err(0 <= knot.find(first) < call_at,
                "sect%d setter %r must precede the combat call" % (sid, first[:40]))
    # Combat call tuples exact (stats P1-locked; immune arg per family).
    call_re = re.compile(r'-> combat\("([^"]+)",\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\) ->')
    for sid, (name, cs, end, allow, evade, immune) in sorted(COMBAT_CALLS.items()):
        knot = tables.get(sid, "")
        found = call_re.findall(knot)
        err(len(found) == 1, "sect%d combat calls want x1 got %d" % (sid, len(found)))
        if found:
            g = found[0]
            want_immune = 1 if sid in NIGUMU else immune
            err((g[0], int(g[1]), int(g[2]), int(g[3]), int(g[4]), int(g[5]))
                == (name, cs, end, allow, evade, want_immune),
                "sect%d combat tuple drift %s want immune=%d" % (sid, g, want_immune))
    # No combat_temp callers in B22 chunks (conditional VAR temps instead).
    err("-> combat_temp(" not in all_chunks,
        "B22 chunks combat_temp callers want 0 (all B22 temps are conditional VAR setters)")
    # P4 entry spends at sects74/233 preserved before the combat call.
    for sid, fired in ((74, "fired74"), (233, "fired233")):
        knot = tables.get(sid, "")
        err("// P4: arrow erase entry" in knot and ("~ temp %s = b22_use_arrow()" % fired) in knot,
            "sect%d P4 arrow-spend block missing" % sid)
        err(0 <= knot.find("~ temp %s = b22_use_arrow()" % fired)
            < knot.find("-> b22_offer_alether ->")
            < knot.find("-> combat("),
            "sect%d P4 spend must precede Alether offer and combat call" % sid)
    # Evade sects: both legs present and ungated (pre-combat branches).
    for sid, (ev_tgt, fight_tgt) in sorted(EVADE_LEGS.items()):
        ungated = []
        for ln in tables.get(sid, "").splitlines():
            s = ln.strip()
            if s.startswith("+") and not s.startswith("+ {"):
                m = re.search(r"-> sect(\d+)$", s)
                if m:
                    ungated.append(int(m.group(1)))
        err(ev_tgt in ungated and fight_tgt in ungated,
            "sect%d evade/fight legs want ungated targets %s/%s, got %s"
            % (sid, ev_tgt, fight_tgt, ungated))
        err("// P5: evade audit CONFIRMED" in tables.get(sid, ""),
            "sect%d P5 evade audit comment missing" % sid)

    # ---- gate audit ---------------------------------------------------
    for sid, old_line, expr, new_label in LEGS:
        tgt = re.search(r"-> sect(\d+)$", old_line).group(1)
        label = new_label or re.search(r"\[([^\]]*)\] \*\*", old_line).group(1)
        want = "+ {%s} [%s] **%s** -> sect%s" % (expr, label, label, tgt)
        err(want in tables.get(sid, ""),
            "sect%d gated leg missing: %s" % (sid, want[:70]))
    gate_sids = sorted({sid for sid, _o, _e, _l in LEGS})
    for sid in gate_sids:
        open_legs = [ln for ln in tables.get(sid, "").splitlines()
                     if ln.startswith("+") and "{" not in ln.split("[")[0]]
        err(bool(open_legs),
            "sect%d all legs gated (complement must stay open)" % sid)
    # Danger lock unmoved: sect133 danger leg ungated + suffix held;
    # (Danger!) choice lines bookwide still x5 (P4 lock).
    danger133 = "+ [Do not possess Deliverance or choose not to use it (Danger!).] **Do not possess Deliverance or choose not to use it (Danger!).** -> sect236"  # R2 rename (Danger! suffix held)
    err(danger133 in tables.get(133, ""),
        "sect133 danger leg (ungated, (Danger!)) missing/moved")
    danger_lines = [ln for t in tables.values() for ln in t.splitlines()
                    if ln.strip().startswith("+") and "(Danger!)" in ln]
    err(len(danger_lines) == 5,
        "Danger! choice lines bookwide want x5 (P4 lock), got %d" % len(danger_lines))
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
                    err(len(m.group(1)) <= 85,
                        "sect%d label exceeds 85: %s" % (sid, m.group(1)[:60]))
                    err(not re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", m.group(1)),
                        "sect%d label has sect digits: %s" % (sid, m.group(1)[:60]))
        err(len(labs) == len(set(labs)),
            "sect%d duplicate nav labels: %s" % (sid, labs))

    # ---- TODO consumption ---------------------------------------------
    counts = todo_counts(FULL, CHUNKS)
    err(sum(counts.values()) == 0,
        "TODO total want 0 after P5, got %s" % dict(counts))

    # ---- rank / Sommerswerd negative census ---------------------------
    for var in ("b22_guardian_double", "b22_twohand_gate", "b22_ray_only",
                "b22_allbutkai_immune"):
        err(("~ %s = 1" % var) not in all_chunks and ("~ %s = 1" % var) not in rules,
            "inert-parity setter ~ %s = 1 must have 0 sites" % var)
    err("LIST_COUNT(grand_master) >= 11" in rules,
        "rules sun_prince >=11 helper missing (rank inert audit)")
    err(rules.count("[Use Kai-ray.]") == 3,
        "rules Kai-ray choices want x3 clone parity (unreachable at quotas 5/6)")
    err("Sommerswerd" not in all_chunks,
        "chunks Sommerswerd hits want 0 (series reset)")
    err("special += Sommerswerd" not in all_chunks and "special += Sommerswerd" not in rules,
        "Sommerswerd grants want 0")
    err("has_sommerswerd() == 1" in rules,
        "rules Sommerswerd inert readers missing (parity census)")
    for var in ("b22_has_skarn_ska", "b22_has_platinum_ingot"):
        err(("~ %s = 1" % var) not in all_chunks,
            "chunk setter ~ %s = 1 want 0 (absent in B22)" % var)
    err("~ b22_cowana = 1" not in all_chunks and all_chunks.count("b22_cowana") == 0,
        "B22 Cowana chunk mentions/setters want 0 (tunnel choice inert parity)")

    # ---- source censuses (fail-loud) ----------------------------------
    src_dir = source_dir()

    def want_sects(needle, want, label):
        got = source_sects_with(src_dir, needle)
        err(got == want, "source %s want %s got %s" % (label, want, got))

    want_sects("immune to mindblast", TZOOOG, "Mindblast-only immunity census")
    want_sects("immune to all forms of psychic attack", NIGUMU, "all-forms immunity census")
    want_sects("especially susceptible", KHOLO, "Kholo susceptibility census")
    want_sects("ignore any endurance point losses", [11, 96, 131, 176], "ignore-losses census")
    want_sects("you are unarmed", [207, 222], "whole-fight-unarmed census")
    want_sects("first round of this combat unarmed", [105], "first-round-unarmed census")
    want_sects("rounds only", [106, 245], "timed-survival census")
    want_sects("valiance", sorted(TZOOOG + ZHURC_VALIANCE), "Valiance census")
    want_sects("ulnarias", NIGUMU, "Ulnarias census")
    want_sects("spawnsmite", NIGUMU, "Spawnsmite census")
    for nm in ("alema", "magnara", "sunstrike", "kaistar", "raumas",
               "illuminatus", "firefall"):
        want_sects(nm, [], "named Kai Weapon %s (want no B22 trigger)" % nm)
    want_sects("alether", [61], "Alether census")
    want_sects("seota dust", [156, 167], "Seota Dust census")
    want_sects("cowana", [], "Cowana census (want none in B22)")
    want_sects("medallion of weaponskill", [106, 245], "Medallion of Weaponskill census")
    want_sects("unable to consume any potions prior", [67], "potion-ban census")
    want_sects("desperate lack of oxygen", [67], "oxygen-mod census")
    # Evade source legs (pre-combat branches; targets in maintext links).
    for sid, (ev_tgt, fight_tgt) in sorted(EVADE_LEGS.items()):
        t = maintext_of(src_dir, sid)
        err("[->%d]" % ev_tgt in t and "[->%d]" % fight_tgt in t,
            "source sect%d evade/fight targets %d/%d missing" % (sid, ev_tgt, fight_tgt))
    # Equipmnt Kai Weapon table carries the three named-trigger weapons.
    eq_p = src_dir / "equipmnt.htm"
    if eq_p.exists():
        eq = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", eq_p.read_text(encoding="utf-8", errors="ignore"))))
        for nm in ("Valiance", "Ulnarias", "Spawnsmite"):
            err(nm in eq, "equipmnt.htm Kai Weapon table missing %s" % nm)
    else:
        errors.append("equipmnt.htm missing in source dir (Kai Weapon table census)")

    if errors:
        for e in errors:
            print("ERROR", e)
        print("p5: FAIL patched=%d skipped=%d errors=%d" % (len(patched), len(skipped), len(errors)))
        return 1
    print("p5: patched=%s skipped=%s" % (patched, skipped))
    print("p5: TODO remaining: %s total=%d" % (dict(counts), sum(counts.values())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
