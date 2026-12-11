#!/usr/bin/env python3
"""P5 combat specials + formal gate audit for Book 23 (idempotent).

Re-derived for B23 from B23 source maintext (Dec 11; see decisions.log
p5-*). Mechanism mirrors book22/tools/enrich_p5.py (sect-side setters
immediately before each combat call, cleared at every clone exit by
b23_clear_combat_flags, formal gate audit), with every sect
number/stat/target/amount B23-censused from Materials XHTML maintext.
Combat base stats (CS/END) are the P1-locked census and are NOT
changed here; P2/P4 pre-combat blocks (sect107 -3 END wound) sit
before the combat calls and are preserved untouched (P5 setters are
inserted at the call line, after those blocks).

Psychic immunity, TWO B23 combat families (source combat-block
sentences; draft TODO(immunity) x7 consumed):
- Mindblast-only-not-Kai-surge x4 [10,83,103,301] (F1): immune_mb=1
  at the call (draft arg already 1, kept). GM Mindblast +4 branch and
  retained Mindblast +2 blocked (both test immune_mb); Kai-surge +8
  toggle stays open and retained Psi-surge stays open (psi_active
  Mindblast-precedence test fails open when immune_mb=1).
- Immune-to-all-forms x2 [217,244] (F3, sorcerous blades): setter
  b23_kai_immune=1 sect-side before the call + immune_mb 0->1.
  Every psychic form blocked. No all-but-Kai-surge (F2) family
  exists in B23: the clone allbutkai reader stays inert parity
  (0 setters, asserted below). No Kai-ray tier is reachable at
  quotas 5/6/7 (>=11 helper, clone choices x3 inert).
- Sect81 is the seventh immunity TODO but a NON-combat shape (see
  below): consumed as a source-verified FP shape, not forced into
  either combat family.

Temp CS mods (draft TODO(temp-mods) x12 consumed). B23 forms are
sect-side VAR setters read in b23_effective_cs / clone loops
(cleared at combat exit):
- Karvas whole-combat +5 x8 [10,34,103,128,159,254,284,301]:
  b23_combat_cs_mod=5 sect-side. (Binding-list whole-sect set
  [10,103,159,254,301] corrected against source: the three Bandits
  clones sects34/128/284 carry the identical Karvas-assist sentence
  and temp-mods TODOs -- source wins.)
- Karvas after-3-rounds sect25: timed setters b23_cs_mod_value=5 +
  b23_cs_mod_from_round=4 (clone-loop gate writes
  b23_combat_cs_mod=5 from round 4 on; rounds 1-3 unmodified).
- Guard first-round -5 sect107: timed setters value=-5, from=1,
  to=1 (first round only).
- Valiance/Kaistar/Raumas named triggers (below) account for the
  TODOs at sects10/103/217/244/301 overlaps.
Sect203/275 Karvas-unarmed sentences are negations (no temp setter);
sect216 whole-fight unarmed (below) is player-side, distinct. R1:
sects203/275 are also player-side whole-fight unarmed (both sit in
the sect130 gear-confiscated window; b23_force_unarmed setters).

Cannot-evade x3 [25,159,254]: source sentences explicit; draft
combat() calls already carry allow_evade=0 at all 17 combats, so no
evade choice can ever be offered there (tuples asserted below).
Sect60 also allow_evade=0 (single-round stop ends it regardless).

Sect60 single-round loss-comparison shape: survive_rounds=1
sect-side (clone stop after round 1; win/dead same-round exits take
precedence, losses recorded by the clones in b23_last_lloss/
b23_last_eloss after the surge deductions -- R2: lloss includes
Kai-surge/Psi-surge costs, Deliverance gain excluded). Caller sect60's three draft legs are
gated on those VARs (lloss>eloss ->40 / eloss>lloss ->297 / equal
->143, source dests verified).

Bandits win-rounds thresholds (sects34/128/284, source-verified,
not in the binding list beyond the Karvas sentence): draft post-
combat legs gated on b23_win_rounds (34 <=3->215/>=4->103, 128
<=5/>=6, 284 <=4/>=5).

Sect216 whole-fight unarmed: b23_force_unarmed=1 sect-side (ignore
all weapon bonuses; source parenthetical, no draft TODO existed --
caught by the P5 source scan of all 17 combat blocks). R1 adds
sects203/275 (gaolers in the sect130 confiscated-gear window: the
player springs unarmed from a locked cell; Karvas-unarmed already
coded at P5, player side missed).

Sect81 non-combat shape (source-verified): no combat block, no
CS/END or psychic-bonus rolls; the Flute counter to the psychic
assault is narrated and the hunters flee; single divert ->144.
Immunity word in sect81 is enemy-side narrative (immune to their
own horn's sound). Possession is already conditioned at the origin
legs (sect335 Bard+Flute+Sentinel P2-coded; sect73 Bard+Sentinel
per its own source sentence, which names no Flute). TODO consumed
as FP shape with this evidence; no combat setter coded.

Kai Weapon NAMED triggers only (ruling C; full situational table
in equipmnt.htm stays INERT). Amounts are TOTAL CS bonuses from
the equipmnt Kai Weapon table, coded as the extra over the P3 +5
base via b23_kai_named_delta sect-side (suppressed while forced
unarmed, as a weapon bonus):
- Raumas (Broadsword, +6 vs winged) extra +1 at sects10/301
  (Winged Agarashi foes, source sentences name Raumas).
- Kaistar (Sword, +7 at night) extra +2 at sect159 (night bonus
  sentence) and sect103 (either-weapon sentence).
- Valiance (Sword, +8 vs magicians/born-of-magic) extra +3 at
  sect60 (warrior-mage Zhakka), sects217/244 (explicit versus-
  magicians sentences) and sect103 (either-weapon sentence: source
  says Kaistar OR Valiance both benefit -- both blocks coded,
  delta from each weapon's printed total; the single b23_kai_weapon
  VAR means only one can match).
- Alema (total +7 vs undead) appears only as the sect178 puzzle
  clue digit: 0 combat triggers coded (asserted). The other six
  table weapons (Spawnsmite/Magnara/Sunstrike/Ulnarias/
  Illuminatus/Firefall) have 0 B23 maintext sect hits (asserted).

Evade audit: bookwide evade-word census x8 [25,156,157,159,171,
235,249,254]. True offers only sects171 (stand->93 / evade->277)
and 249 (bow-fire->278 P4-gated / evade->133): pre-combat wish
branches, no in-sect combat, no evade rounds priced anywhere
(allow_evade=0 on all 17 calls). Sect249 evade leg kept open;
sect171 both legs kept open. Sects156/235 evade is NPC ship
handling narrative; sect157 evade is a blocked-exit narration;
sects25/159/254 are the cannot-evade combat sentences. P2
evade-deferred comments replaced with P5-confirmed comments.

Alether hook: sole mention is the sect166 shop list (12 Lune,
increases CS by 2 for one combat only; take coded P2). Generic
pre-combat offer b23_offer_alether (rules knot from P3 clone,
entry confiscation-guarded; single-shot knot, no loop) inserted
before every combat call x17 (no potion-ban combat exists in B23,
asserted). Drink erases the toggle, sets b23_alether_active
(+2 CS this combat, cleared at exit); Keep passes.

Formal gate audit (B21/B22 P5 method): bookwide source scan for
possess sentences (97 sects) cross-checked against the post-P4
generated leg graph. P2/P4 coded almost all positive legs; exactly
four genuine missed legs coded here (sect17 Kai-alchemy->309,
sect44 Seal->252, sect116 Seal->264, sect277 Golden Hunting
Horn->164); complements kept open. All other possess sentences are
already gated, RNT mods, meal unless-clauses, or deterministic
non-leg effects (sect-by-sect dispositions in decisions p5-gates).
Sect266 all-choice-gated stage-local knot {266} verified against
source: both legs are the two currency tender options for the same
8-Lune ale price (no decline leg exists in source) -- stage-local
reading stands, no leg invented. Rank-sentence sects are exactly
the seven P2 Sentinel gates [63,73,184,198,200,292,335].

Clone sets (stats draft/P1-coded, unchanged here): Bandits
34/128/284 (Karvas whole + differing win-rounds thresholds),
Gaolers 203/275 (Karvas unable; player force_unarmed at R1), Guards 107/216
(-5 first round vs whole-fight unarmed), Blades 217/244 (F3 +
Valiance, stats differ), Bavazanur 10/301 (F1 + Karvas + Raumas,
END 30/35 differ).

Inert clone readers held honestly (0 B23 setters, asserted):
allbutkai/ray_only/psychic_double/guardian_double/kai_half paths,
combat_temp 0 callers, Seota/Cowana tunnel choices (0 B23
mentions), Sommerswerd/Skarn readers, Talisman reader (toggle only
via the P3 veteran carryover builder; 0 B23 sect setters).

Idempotent: explicit ops skip knots containing `// P5:` (flags=re.M
per B22 P2 norm). Fails loudly (exit 1) if any anchor/census
drifts. TODO at P5: immunity7 + temp-mods12 all consumed -> 0.
"""
import html
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, book_paths
from lw_ops import explicit_split_pass, todo_counts

HERE = Path(__file__).resolve().parent
BOOK23 = HERE.parent
FULL = BOOK23 / "build" / "full"
CHUNKS = book_paths(BOOK23).chunks
RULES = BOOK23 / "rules.ink"

MARKER = "// P5:"

# ---------------------------------------------------------------- combat
# (name, ecs, eend, allow_evade, evade_rounds, draft immune_mb) per sect.
COMBAT_CALLS = {
    10: ("Bavazanur (Winged Agarashi\u2014wounded)", 38, 30, 0, 0, 1),
    25: ("Hunting party", 47, 40, 0, 0, 0),
    34: ("Cavalian Bandits", 40, 36, 0, 0, 0),
    60: ("Zhakka (warrior-mage)", 42, 36, 0, 0, 0),
    83: ("Baron Sadanzo (with Gem of Naar)", 54, 36, 0, 0, 1),
    103: ("Peutrimax (with magical sword)", 53, 38, 0, 0, 1),
    107: ("Tehda Stables Guard", 24, 24, 0, 0, 0),
    128: ("Cavalian Bandits", 40, 36, 0, 0, 0),
    159: ("Sadanzo\u2019s knights", 45, 38, 0, 0, 0),
    203: ("Knight Bachelor & 6 Citadel Gaolers", 43, 38, 0, 0, 0),
    216: ("Tehda Stables Guard", 24, 24, 0, 0, 0),
    217: ("Sadanzo\u2019s sorcerous blades", 40, 20, 0, 0, 0),
    244: ("Sadanzo\u2019s sorcerous blades", 46, 20, 0, 0, 0),
    254: ("Robber Knights of Voshno", 47, 50, 0, 0, 0),
    275: ("Knight Bachelor & 6 Citadel Gaolers", 43, 38, 0, 0, 0),
    284: ("Cavalian Bandits", 40, 36, 0, 0, 0),
    301: ("Bavazanur (Winged Agarashi)", 38, 35, 0, 0, 1),
}

F1 = [10, 83, 103, 301]                    # Mindblast-only-not-Kai-surge
F3 = [217, 244]                            # immune-to-all-forms
KARVAS_WHOLE = [10, 34, 103, 128, 159, 254, 284, 301]  # +5 whole combat
CANNOT_EVADE = [25, 159, 254]
RAUMAS = [10, 301]                         # delta +1 (total +6)
KAISTAR_PLAIN = [159]                      # delta +2 (total +7, night)
VALIANCE_PLAIN = [60, 217, 244]            # delta +3 (total +8)
TODO_TEMP = [10, 25, 34, 103, 107, 128, 159, 217, 244, 254, 284, 301]
TODO_IMMUNE = [10, 81, 83, 103, 217, 244, 301]
TODO_IMMUNE_COMBAT = [10, 83, 103, 217, 244, 301]
BANDIT_THRESHOLDS = {34: 3, 128: 5, 284: 4}  # win <= thr ->215 else ->103

RAUMAS_BLOCK = ('{ b23_kai_weapon == "Raumas":\n'
                '    ~ b23_kai_named_delta = 1\n'
                '}\n')
KAISTAR_BLOCK = ('{ b23_kai_weapon == "Kaistar":\n'
                 '    ~ b23_kai_named_delta = 2\n'
                 '}\n')
VALIANCE_BLOCK = ('{ b23_kai_weapon == "Valiance":\n'
                  '    ~ b23_kai_named_delta = 3\n'
                  '}\n')

# Sect-side setters inserted immediately before the combat call
# (after the Alether offer).
SETTERS = {}
for _sid in F3:
    SETTERS[_sid] = ["~ b23_kai_immune = 1"]
for _sid in KARVAS_WHOLE:
    SETTERS.setdefault(_sid, []).append("~ b23_combat_cs_mod = 5")
SETTERS[25] = ["~ b23_cs_mod_value = 5", "~ b23_cs_mod_from_round = 4"]
SETTERS[107] = ["~ b23_cs_mod_value = -5", "~ b23_cs_mod_from_round = 1",
                "~ b23_cs_mod_to_round = 1"]
SETTERS[60] = ["~ b23_survive_rounds = 1"]
SETTERS[216] = ["~ b23_force_unarmed = 1"]
SETTERS[203] = ["~ b23_force_unarmed = 1"]  # R1(B23): gaolers combat inside sect130 confiscated window -- player springs unarmed (was fought fully armed)
SETTERS[275] = ["~ b23_force_unarmed = 1"]  # R1(B23): gaolers combat inside sect130 confiscated window
for _sid in RAUMAS:
    SETTERS.setdefault(_sid, []).append(RAUMAS_BLOCK.rstrip("\n"))
for _sid in KAISTAR_PLAIN:
    SETTERS.setdefault(_sid, []).append(KAISTAR_BLOCK.rstrip("\n"))
for _sid in VALIANCE_PLAIN:
    SETTERS.setdefault(_sid, []).append(VALIANCE_BLOCK.rstrip("\n"))
SETTERS[103].append(KAISTAR_BLOCK.rstrip("\n"))
SETTERS[103].append(VALIANCE_BLOCK.rstrip("\n"))

# Sect60 loss-comparison legs (old draft lines -> gated lines).
SECT60_GATES = [
    ("+ [Sustain a higher ENDURANCE loss than your enemy in this single round of combat.] **Sustain a higher ENDURANCE loss than your enemy in this single round of combat.** -> sect40\n",
     "+ {b23_last_lloss > b23_last_eloss} [Sustain a higher ENDURANCE loss than your enemy in this single round of combat.] **Sustain a higher ENDURANCE loss than your enemy in this single round of combat.** -> sect40\n"),
    ("+ [If your enemy sustains a higher ENDURANCE points loss than you.] **If your enemy sustains a higher ENDURANCE points loss than you.** -> sect297\n",
     "+ {b23_last_eloss > b23_last_lloss} [If your enemy sustains a higher ENDURANCE points loss than you.] **If your enemy sustains a higher ENDURANCE points loss than you.** -> sect297\n"),
    ("+ [Should both sustain identical ENDURANCE point losses.] **Should both sustain identical ENDURANCE point losses.** -> sect143\n",
     "+ {b23_last_lloss == b23_last_eloss} [Should both sustain identical ENDURANCE point losses.] **Should both sustain identical ENDURANCE point losses.** -> sect143\n"),
]

# Bandits win-rounds legs per sect: (fast old, fast new, slow old, slow new).
# Exact draft wordings (sect34 slow leg uniquely reads "takes you four").
BANDIT_FAST = {34: "Win the combat in three rounds or less.",
               128: "Win the combat in five rounds or less.",
               284: "Win the combat in four rounds or less."}
BANDIT_SLOW = {34: "If it takes you four rounds or more to win this combat.",
               128: "If it takes six rounds or more to win this combat.",
               284: "If it takes five rounds or more to win this combat."}


def _bandit_lines(sid):
    thr = BANDIT_THRESHOLDS[sid]
    fast = BANDIT_FAST[sid]
    slow = BANDIT_SLOW[sid]
    fast_old = "+ [%s] **%s** -> sect215\n" % (fast, fast)
    fast_new = "+ {b23_win_rounds <= %d} [%s] **%s** -> sect215\n" % (thr, fast, fast)
    slow_old = "+ [%s] **%s** -> sect103\n" % (slow, slow)
    slow_new = "+ {b23_win_rounds >= %d} [%s] **%s** -> sect103\n" % (thr + 1, slow, slow)
    return [(fast_old, fast_new), (slow_old, slow_new)]

# ---------------------------------------------------------------- gates
KA = "b23_has_gm(KaiAlchemy) == 1"
SEAL = "b23_has_seal == 1"
HORN = "b23_has_golden_horn == 1"

# Positive legs newly gated at P5 (the only genuine misses in the
# 97-sect possess census; all other positive legs were P2/P4-coded):
# (sid, exact old line, gate expr, new label or None to keep label).
LEGS = [
    (17, "+ [Use it.] **Use it.** -> sect309", KA, "Use Kai-alchemy."),
    (44, "+ [Sadanzo's Seal.] **Sadanzo's Seal.** -> sect252", SEAL, None),
    (116, "+ [Sadanzo's Seal.] **Sadanzo's Seal.** -> sect264", SEAL, None),
    (277, "+ [A Golden Hunting Horn.] **A Golden Hunting Horn.** -> sect164", HORN, None),
]

# R1 label sweep (B22 R1_RENAMES mechanism): unnamed gated legs
# (`Use it.` x25) renamed to name their gate; possess-/rank-claiming
# open complements (x20 + x6) and bare `Do not.` (x3) renamed to honest
# open forms (gates unchanged, complements stay open); sect198
# Sentinel label completed; sect1 Caeno claim softened; price labels
# sects155/243/260 given their amounts. Applied by apply_r1_renames.
R1_RENAMES = [
    (12, 'Use it.', 'Use Kai-alchemy.'),
    (12, 'Use it (2).', 'Use Magi-magic.'),
    (19, 'Use it.', 'Use Kai-alchemy.'),
    (53, 'Use it (2).', 'Use Kai-alchemy.'),
    (53, 'Use it (3).', 'Use Magi-magic.'),
    (73, 'Use it.', 'Use Kai-surge.'),
    (86, 'Use it.', 'Use Kai-alchemy.'),
    (88, 'Use it (2).', 'Use Kai-alchemy.'),
    (88, 'Use it (3).', 'Use Magi-magic.'),
    (88, 'Use it (4).', 'Use Elementalism.'),
    (94, 'Use it.', 'Use Elementalism.'),
    (94, 'Use it (2).', 'Use Magi-magic.'),
    (108, 'Use it.', 'Use Kai-alchemy.'),
    (108, 'Use it (2).', 'Use Magi-magic.'),
    (151, 'Use it.', 'Use Kai-alchemy.'),
    (151, 'Use it (2).', 'Use Elementalism.'),
    (157, 'Use it.', 'Use Kai-alchemy.'),
    (157, 'Use it (2).', 'Use Magi-magic.'),
    (169, 'Use it.', 'Use Kai-alchemy.'),
    (177, 'Use it.', 'Use Kai-alchemy.'),
    (177, 'Use it (2).', 'Use the Rope.'),
    (198, 'Use it.', 'Use Kai-alchemy.'),
    (222, 'Use it.', 'Use Kai-alchemy.'),
    (226, 'Use it.', 'Use Kai-alchemy.'),
    (335, 'Use it.', 'Use Kai-surge.'),
    (16, 'Do not possess this Discipline.', 'Do not possess Kai-surge or choose not to use it.'),
    (21, 'Do not possess this skill.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (44, 'Do not possess this item.', 'Do not possess the Sadanzo Seal or choose not to use it.'),
    (46, 'Do not possess this Special Item.', 'Do not possess the Riverboat Ticket or choose not to use it.'),
    (55, 'Do not possess this Special Item.', 'Do not possess the Stone Dagger or choose not to use it.'),
    (116, 'Do not possess this item.', 'Do not possess the Sadanzo Seal or choose not to use it.'),
    (118, 'Do not possess this Special Item.', 'Do not possess the Sadanzo Scroll or choose not to use it.'),
    (154, 'Do not possess this skill.', 'Do not possess Grand Nexus or choose not to use it.'),
    (163, 'Do not possess this Discipline.', 'Do not possess Magi-magic or choose not to use it.'),
    (177, 'Do not possess this skill or this Backpack Item.', 'Do not possess Kai-alchemy or the Rope, or choose not to use either.'),
    (180, 'Do not possess this Special Item.', 'Do not possess the Tehda Key or choose not to use it.'),
    (187, 'Do not possess this Discipline.', 'Do not possess Grand Pathsmanship or choose not to use it.'),
    (190, 'Do not possess this Discipline.', 'Do not possess Kai-surge or choose not to use it.'),
    (233, 'Do not possess this skill.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (250, 'Do not possess this Special Item.', 'Do not possess the Sadanzo Scroll or choose not to use it.'),
    (271, 'Do not possess this skill.', 'Do not possess Kai-alchemy or choose not to use it.'),
    (277, 'Do not possess this item.', 'Do not possess the Golden Hunting Horn or choose not to use it.'),
    (293, 'Do not possess this Special Item.', 'Do not possess the Sadanzo Scroll or choose not to use it.'),
    (300, 'Do not possess this Grand Master Discipline.', 'Do not possess Kai-screen or choose not to use it.'),
    (316, 'Do not possess this Discipline.', 'Do not possess Kai-surge or choose not to use it.'),
    (139, 'Do not.', 'Do not possess Animal Mastery or choose not to use it.'),
    (161, 'Do not.', 'Do not possess any Torqs or choose not to use them.'),
    (336, 'Do not.', "Do not search the guard's pockets."),
    (63, 'Yet to attain this level of Kai Mastery.', 'No Grand Pathsmanship at Kai Grand Sentinel rank, or decline it.'),
    (73, 'Yet to attain the required level of Kai Mastery.', 'No Bardsmanship at Kai Grand Sentinel rank, or decline it.'),
    (184, 'Yet to attain this level of Kai Mastery.', 'No Grand Weaponmastery at Kai Grand Sentinel rank, or decline it.'),
    (200, 'Yet to attain this level of Kai Mastery.', 'No Herbmastery at Kai Grand Sentinel rank, or decline it.'),
    (292, 'Yet to attain this level of Kai Mastery.', 'No Grand Pathsmanship at Kai Grand Sentinel rank, or decline it.'),
    (335, 'Yet to attain the required level of Kai Mastery.', 'No Bardsmanship, Flute or Sentinel rank, or decline it.'),
    (1, 'Never visited the city of Caeno.', 'Have never visited the city of Caeno, or choose not to go there.'),
    (198, 'The Grand Master Discipline of Elementalism.', 'Elementalism and have attained the rank of Kai Grand Sentinel.'),
    (155, 'Pay this toll collector.', 'Pay the toll collector 40 Lune.'),
    (243, 'Offer some Gold Crowns to the trader in return for what he knows about Prince Karvas.', 'Offer 2 Gold Crowns to the trader in return for what he knows about Prince Karvas.'),
    (260, 'Offer some Gold Crowns to the blacksmith.', 'Offer 2 Gold Crowns to the blacksmith.'),
]

# Evade audit: P2 comments on the two true evade-offer sects are
# replaced with the P5-confirmed ruling (no behaviour change).
EVADE_COMMENTS = {
    171: ("// P2: evade-deferred resolved as branch (stand ->93 / attempt-evade ->277 kept open; evade-rounds pricing is P5)",
          "// P5: evade audit CONFIRMED pre-combat branch (stand ->93 / attempt-evade ->277 kept open; no in-sect combat and no evade rounds in source; bookwide evade-word census x8 audited, true offers sects171/249 only)"),
    249: ("// P2: evade-deferred resolved as branch (return-fire ->278 / attempt-evade ->133 kept open; arrow spend is P4 debt, evade-rounds pricing is P5)",
          "// P5: evade audit CONFIRMED pre-combat branch (return-fire ->278 P4-gated with P4 arrow spend / attempt-evade ->133 kept open; no in-sect combat and no evade rounds in source)"),
}


def _call_line(name, cs, end, allow, evade, immune):
    return '-> combat("%s", %d, %d, %d, %d, %d) ->' % (name, cs, end, allow, evade, immune)


def _special_notes(sid):
    notes = []
    if sid in F1:
        notes.append("// P5: Mindblast-only immunity (immune_mb=1 at call, draft arg kept; Kai-surge/Psi-surge open)\n")
    if sid in F3:
        notes.append("// P5: immune to all forms of psychic attack (kai_immune setter below + immune_mb 0->1 at call)\n")
    if sid in KARVAS_WHOLE:
        notes.append("// P5: Karvas assist +5 CS whole combat (b23_combat_cs_mod=5 setter below)\n")
    if sid == 25:
        notes.append("// P5: cannot evade (allow_evade=0 at call) + Karvas +5 from round 4 (timed setters below: value=5, from_round=4)\n")
    if sid in (159, 254):
        notes.append("// P5: cannot evade (allow_evade=0 at call)\n")
    if sid == 60:
        notes.append("// P5: single-round shape (survive_rounds=1 setter below; legs below gated on b23_last_lloss/b23_last_eloss recorded in round 1)\n")
    if sid in BANDIT_THRESHOLDS:
        notes.append("// P5: win-rounds threshold routing (legs below gated on b23_win_rounds <=%d ->215 / >=%d ->103)\n"
                     % (BANDIT_THRESHOLDS[sid], BANDIT_THRESHOLDS[sid] + 1))
    if sid == 107:
        notes.append("// P5: -5 CS first round only (timed setters below: value=-5, from_round=1, to_round=1)\n")
    if sid == 216:
        notes.append("// P5: whole-fight unarmed (b23_force_unarmed=1 setter below; ignore all weapon bonuses)\n")
    if sid in (203, 275):
        notes.append("// P5: Karvas unarmed and unable to assist (source negation -- no Karvas temp setter at this sect)\n")
        notes.append("// R1: player unarmed while gear-confiscated (b23_force_unarmed=1 setter below; ignore all weapon bonuses)\n")
    if sid in RAUMAS:
        notes.append("// P5: Raumas named trigger set below (equipmnt total +6 vs winged, extra +1 over base)\n")
    if sid in KAISTAR_PLAIN:
        notes.append("// P5: Kaistar named trigger set below (night total +7, extra +2 over base)\n")
    if sid == 103:
        notes.append("// P5: either-weapon named trigger set below (Kaistar total +7 extra +2 / Valiance total +8 extra +3, per source wording)\n")
    if sid in VALIANCE_PLAIN:
        notes.append("// P5: Valiance named trigger set below (total +8 vs magicians, extra +3 over base)\n")
    return notes


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    for sid, (name, cs, end, allow, evade, immune) in sorted(COMBAT_CALLS.items()):
        if sid in TODO_TEMP:
            if sid in KARVAS_WHOLE:
                note = "// P5: temp-mods consumed -- Karvas whole-combat +5 coded below (b23_combat_cs_mod setter)\n"
            elif sid == 25:
                note = "// P5: temp-mods consumed -- Karvas +5 after 3 rounds coded below (timed setters; applies from round 4)\n"
            elif sid == 107:
                note = "// P5: temp-mods consumed -- guard -5 CS first round coded below (timed setters value=-5/from=1/to=1)\n"
            else:
                note = "// P5: temp-mods consumed -- Valiance named trigger (+8 total) coded below (b23_kai_named_delta setter)\n"
            add(sid, ("str", "// TODO(temp-mods)\n", note))
        if sid in TODO_IMMUNE_COMBAT:
            if sid in F1:
                note = "// P5: immunity consumed -- Mindblast-only family (immune_mb=1 at call, draft arg kept; Kai-surge/Psi-surge open)\n"
            else:
                note = "// P5: immunity consumed -- immune-to-all-forms family (kai_immune setter below + immune_mb 0->1 at call)\n"
            add(sid, ("str", "// TODO(immunity)\n", note))
        immune_new = 1 if sid in F3 else immune
        head = ""
        for note in _special_notes(sid):
            head += note
        head += ("// P5: Alether pre-combat drink offer (generic service; shop sect166 wording, erased on drink, +2 CS this combat)\n"
                 "-> b23_offer_alether ->\n")
        for setter in SETTERS.get(sid, []):
            head += setter + "\n"
        old_call = _call_line(name, cs, end, allow, evade, immune)
        new_call = _call_line(name, cs, end, allow, evade, immune_new)
        add(sid, ("str", old_call, head + new_call))

    # Sect60 loss-comparison gates (first gated line carries the note).
    for idx, (old, new) in enumerate(SECT60_GATES):
        if idx == 0:
            new = "// P5: sect60 loss-comparison gates (round-1 CRT losses recorded by the combat clones)\n" + new
        add(60, ("str", old, new))

    # Bandits win-rounds gates.
    for sid in sorted(BANDIT_THRESHOLDS):
        for old, new in _bandit_lines(sid):
            add(sid, ("str", old, new))

    # Sect81 non-combat immunity shape (source-verified FP, see docstring).
    add(81, ("str", "// TODO(immunity)\n",
             "// P5: immunity consumed -- sect81 non-combat Flute shape (no combat block and no psychic-bonus rolls in source; enemy immunity is to their own horn's sound, the Flute counter is narrated, single divert ->sect144; Flute possession already gated at the sect335 origin leg, sect73 Bard+Sentinel leg per its own source sentence). No combat-family setter coded here.\n"))

    for sid, (old, new) in sorted(EVADE_COMMENTS.items()):
        add(sid, ("str", old + "\n", new + "\n"))

    seen_gate = set()
    for sid, old_line, expr, new_label in LEGS:
        tgt = re.search(r"-> sect(\d+)$", old_line).group(1)
        label = new_label or re.search(r"\[([^\]]*)\] \*\*", old_line).group(1)
        new_line = "+ {%s} [%s] **%s** -> sect%s" % (expr, label, label, tgt)
        if sid not in seen_gate:
            new_line = "// P5: gate audit (positive leg gated here at P5; complement kept open)\n" + new_line
            seen_gate.add(sid)
        add(sid, ("str", old_line, new_line))
    return patches


PATCHES = build_patches()


def source_dir():
    """Materials subdir holding sect*.htm (B22 P4 pattern)."""
    cfg = json.loads((BOOK23 / "book.json").read_text(encoding="utf-8"))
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
                              draft_hint="run draft.py --book 23 first (then enrich_p1..p4)")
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

    def err(cond, msg):
        if not cond:
            errors.append(msg)

    # ---- rules.ink P5 additions -------------------------------------
    err(rules.count("=== b23_offer_alether ===") == 1,
        "rules.ink b23_offer_alether knot want x1")
    for var in ("b23_cs_mod_value", "b23_cs_mod_from_round", "b23_cs_mod_to_round",
                "b23_last_lloss", "b23_last_eloss", "b23_kai_named_delta",
                "b23_combat_cs_mod", "b23_survive_rounds"):
        err(rules.count("VAR %s = 0" % var) == 1,
            "rules.ink VAR %s want x1" % var)
    for var in ("b23_cs_mod_value", "b23_cs_mod_from_round", "b23_cs_mod_to_round",
                "b23_kai_named_delta",
                "b23_survive_rounds"):
        err(rules.count("~ %s = 0" % var) == 3,
            "rules.ink ~ %s = 0 clears want x3 (clear_combat_flags/reset_gear/wiz_reset), got %d"
            % (var, rules.count("~ %s = 0" % var)))
    for var in ("b23_last_lloss", "b23_last_eloss"):
        err(rules.count("~ %s = 0" % var) == 5,
            "rules.ink ~ %s = 0 clears want x5 (3 clone entries R1 + reset_gear/wiz_reset; NOT clear_combat_flags -- sect60 reads after return), got %d"
            % (var, rules.count("~ %s = 0" % var)))
    err(rules.count("~ b23_combat_cs_mod = 0") == 6,
        "rules.ink ~ b23_combat_cs_mod = 0 want x6 (3 clears + 3 clone timed gates), got %d"
        % rules.count("~ b23_combat_cs_mod = 0"))
    err(rules.count("{ b23_cs_mod_from_round > 0:") == 3,
        "rules.ink timed-gate clone tests want x3, got %d" % rules.count("{ b23_cs_mod_from_round > 0:"))
    err(rules.count("~ b23_last_lloss = lloss") == 3 and rules.count("~ b23_last_eloss = eloss") == 3,
        "rules.ink last-loss clone records want x3/x3")
    err(rules.count("The charge carries you past your foe!") == 3,
        "rules.ink sect60 single-round print want x3")
    err(rules.count('combat_result = "survived"') == 3,
        "rules.ink survived exits want x3 (combat/combat_temp/combat_threshold clones)")
    err(rules.count("{ b23_survive_rounds > 0 and round >= b23_survive_rounds and lw_dead == 0:") == 3,
        "rules.ink survive_rounds clone tests want x3")
    err(rules.count("b23_allbutkai_immune == 1") == 1 and rules.count("b23_allbutkai_immune == 0") == 2,
        "rules.ink allbutkai readers want x1 ==1 (psi_active) + x2 ==0 (bonus branches); B23 has no F2 family, reader inert")
    err(rules.count("b23_alether_active == 1") == 2,
        "rules.ink alether_active readers want x2 (effective_cs + offer guard)")
    err(rules.count("{ b23_kai_named_delta != 0 and b23_force_unarmed == 0 and b23_gear_confiscated == 0:") == 1,
        "rules.ink kai_named_delta effective_cs reader want x1")
    err(rules.count("{ b23_combat_cs_mod != 0:") == 1,
        "rules.ink combat_cs_mod effective_cs reader want x1")
    err(rules.count("[Use Kai-ray.]") == 3,
        "rules.ink Kai-ray choices want x3 clone parity (unreachable at quotas 5/6/7)")
    err(rules.count("LIST_COUNT(grand_master) >= 11") == 1,
        "rules.ink sun_prince >=11 helper want x1 (rank inert audit)")
    clr = rules[rules.find("=== function b23_clear_combat_flags() ==="):]
    clr = clr[:clr.find("~ return 1")]
    for var in ("b23_kai_immune", "b23_allbutkai_immune", "b23_alether_active",
                "b23_kai_named_delta", "b23_combat_cs_mod", "b23_survive_rounds",
                "b23_cs_mod_value", "b23_cs_mod_from_round", "b23_cs_mod_to_round"):
        err(("~ %s = 0" % var) in clr,
            "rules.ink clear_combat_flags missing ~ %s = 0" % var)
    # R1: last-loss NOT cleared at exit (sect60 reads after return); clone entries reset.
    err("~ b23_last_lloss = 0" not in clr and "~ b23_last_eloss = 0" not in clr,
        "rules.ink clear_combat_flags must NOT clear last-loss (R1 sect60 fix)")
    # Confiscation guards: laumspur tunnel entry+loop x2; Alether offer
    # entry x1 (single-shot knot with no loop, see rules comment).
    laum = rules[rules.find("=== b23_offer_laumspur ==="):rules.find("=== b23_offer_alether ===")]
    err(laum.count("b23_gear_confiscated == 1") == 2,
        "rules.ink laumspur tunnel confiscation entry+loop guards want x2, got %d"
        % laum.count("b23_gear_confiscated == 1"))
    ale = rules[rules.find("=== b23_offer_alether ==="):]
    ale = ale[:ale.find("=== combat_temp")]
    err(ale.count("b23_gear_confiscated == 1") == 1,
        "rules.ink Alether offer confiscation entry guard want x1, got %d"
        % ale.count("b23_gear_confiscated == 1"))
    err(rules.count("-> b23_offer_laumspur ->") == 2,
        "rules.ink laumspur win-exit offers want x2 (plain + temp, threshold untunnelled)")
    # Inert-parity census: no B23 setters for clone-only shapes.
    for var in ("b23_psychic_double", "b23_guardian_double", "b23_ray_only",
                "b23_allbutkai_immune"):
        err(("~ %s = 1" % var) not in all_chunks and ("~ %s = 1" % var) not in rules,
            "inert-parity setter ~ %s = 1 must have 0 sites" % var)
    err("~ b23_has_talisman_defiance = 1" not in all_chunks,
        "chunk Talisman setters want 0 (B23 source has no Talisman sentence)")
    err("Sommerswerd" not in all_chunks,
        "chunks Sommerswerd hits want 0 (series reset)")
    err("has_sommerswerd() == 1" in rules,
        "rules Sommerswerd inert readers missing (parity census)")

    # ---- chunk audits: Alether offer / setters / calls ---------------
    err(all_chunks.count("-> b23_offer_alether ->") == 17,
        "chunks b23_offer_alether calls want x17 (every B23 combat; no potion-ban combat), got %d"
        % all_chunks.count("-> b23_offer_alether ->"))
    for sid in COMBAT_CALLS:
        knot = tables.get(sid, "")
        err(knot.count("-> b23_offer_alether ->") == 1,
            "sect%d Alether offer want x1" % sid)
        call_at = knot.find("-> combat(")
        err(0 <= knot.find("-> b23_offer_alether ->") < call_at,
            "sect%d Alether offer must precede the combat call" % sid)
    # Sect107 P2 -3 END wound block preserved before offer+call.
    k107 = tables.get(107, "")
    err(0 <= k107.find("~ lw_end = lw_end - 3") < k107.find("-> b23_offer_alether ->") < k107.find("-> combat("),
        "sect107 P2 wound block must precede Alether offer and combat call")

    def setter_sids(fragment):
        return sorted(s for s in tables if fragment in tables[s])

    err(setter_sids("~ b23_kai_immune = 1") == F3,
        "kai_immune setters want %s, got %s" % (F3, setter_sids("~ b23_kai_immune = 1")))
    err(setter_sids("~ b23_combat_cs_mod = 5\n") == KARVAS_WHOLE,
        "Karvas whole +5 setters want %s, got %s" % (KARVAS_WHOLE, setter_sids("~ b23_combat_cs_mod = 5\n")))
    err(setter_sids("~ b23_cs_mod_value = 5\n") == [25],
        "Karvas timed value setters want [25], got %s" % setter_sids("~ b23_cs_mod_value = 5\n"))
    err(setter_sids("~ b23_cs_mod_from_round = 4") == [25],
        "timed from_round=4 setters want [25], got %s" % setter_sids("~ b23_cs_mod_from_round = 4"))
    err(setter_sids("~ b23_cs_mod_value = -5") == [107],
        "guard timed value setters want [107], got %s" % setter_sids("~ b23_cs_mod_value = -5"))
    err(setter_sids("~ b23_cs_mod_from_round = 1") == [107],
        "timed from_round=1 setters want [107], got %s" % setter_sids("~ b23_cs_mod_from_round = 1"))
    err(setter_sids("~ b23_cs_mod_to_round = 1") == [107],
        "timed to_round=1 setters want [107], got %s" % setter_sids("~ b23_cs_mod_to_round = 1"))
    err(setter_sids("~ b23_survive_rounds = 1") == [60],
        "survive_rounds=1 setters want [60], got %s" % setter_sids("~ b23_survive_rounds = 1"))
    err(setter_sids("~ b23_force_unarmed = 1") == [203, 216, 275],
        "force_unarmed setters want [203, 216, 275] (R1 gaolers), got %s" % setter_sids("~ b23_force_unarmed = 1"))
    err(setter_sids("~ b23_ignore_rounds = 1") == [] and setter_sids("~ b23_unarmed_rounds = 1") == [],
        "B23 ignore/unarmed-rounds setters want [] (no B23 sect uses those shapes)")
    err(setter_sids("~ b23_kai_named_delta = 1") == RAUMAS,
        "Raumas named-delta setters (+1) want %s, got %s" % (RAUMAS, setter_sids("~ b23_kai_named_delta = 1")))
    err(setter_sids("~ b23_kai_named_delta = 2") == sorted(KAISTAR_PLAIN + [103]),
        "Kaistar named-delta setters (+2) want [103,159], got %s" % setter_sids("~ b23_kai_named_delta = 2"))
    err(setter_sids("~ b23_kai_named_delta = 3") == sorted(VALIANCE_PLAIN + [103]),
        "Valiance named-delta setters (+3) want [60,103,217,244], got %s" % setter_sids("~ b23_kai_named_delta = 3"))
    # Setters must precede the combat call in their knot.
    for sid in sorted(SETTERS):
        knot = tables.get(sid, "")
        call_at = knot.find("-> combat(")
        for setter in SETTERS[sid]:
            first = setter.split("\n")[0][:40]
            err(0 <= knot.find(first) < call_at,
                "sect%d setter %r must precede the combat call" % (sid, first[:40]))
    # Combat call tuples exact (stats P1-locked; immune arg per family;
    # allow_evade=0 everywhere -- cannot-evade sects25/159/254 held).
    call_re = re.compile(r'-> combat\("([^"]+)",\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\) ->')
    for sid, (name, cs, end, allow, evade, immune) in sorted(COMBAT_CALLS.items()):
        knot = tables.get(sid, "")
        found = call_re.findall(knot)
        err(len(found) == 1, "sect%d combat calls want x1 got %d" % (sid, len(found)))
        if found:
            g = found[0]
            want_immune = 1 if sid in F3 else immune
            err((g[0], int(g[1]), int(g[2]), int(g[3]), int(g[4]), int(g[5]))
                == (name, cs, end, allow, evade, want_immune),
                "sect%d combat tuple drift %s want immune=%d" % (sid, g, want_immune))
    err("-> combat_temp(" not in all_chunks,
        "B23 chunks combat_temp callers want 0 (all B23 temps are VAR setters)")
    for sid in CANNOT_EVADE:
        err("// P5: cannot evade (allow_evade=0 at call)" in tables.get(sid, ""),
            "sect%d cannot-evade P5 comment missing" % sid)
    # Sect60 gated legs exact.
    for _old, new in SECT60_GATES:
        want = new.strip()
        err(want in tables.get(60, ""),
            "sect60 gated leg missing: %s" % want[:70])
    # Bandits gated legs exact.
    for sid in sorted(BANDIT_THRESHOLDS):
        for _old, new in _bandit_lines(sid):
            err(new.strip() in tables.get(sid, ""),
                "sect%d bandit gated leg missing: %s" % (sid, new.strip()[:70]))
    # Sect81 non-combat shape held.
    k81 = tables.get(81, "")
    err("-> combat(" not in k81 and "-> sect144" in k81 and "// P5: immunity consumed -- sect81" in k81,
        "sect81 must carry no combat call, divert ->144, and the P5 FP-shape comment")
    # Evade sects: offer branches verified against source legs.
    def ungated_targets(sid):
        out = []
        for ln in tables.get(sid, "").splitlines():
            s = ln.strip()
            if s.startswith("+") and not s.startswith("+ {"):
                m = re.search(r"-> sect(\d+)$", s)
                if m:
                    out.append(int(m.group(1)))
        return out

    err(93 in ungated_targets(171) and 277 in ungated_targets(171),
        "sect171 evade/fight legs want ungated 93/277, got %s" % ungated_targets(171))
    err(133 in ungated_targets(249),
        "sect249 evade leg want ungated 133, got %s" % ungated_targets(249))
    err("+ {b23_bow_held() == 1 and b23_has_quiver == 1 and b23_arrows >= 1} [Fire your Bow.] **Fire your Bow.** -> sect278" in tables.get(249, ""),
        "sect249 bow-fire leg (P4-gated) missing/moved")
    for sid in (171, 249):
        err("// P5: evade audit CONFIRMED" in tables.get(sid, ""),
            "sect%d P5 evade audit comment missing" % sid)
    # Sect266 stage-local knot held: both tender legs gold-gated.
    k266 = tables.get(266, "")
    err(k266.count("{gold >= 8}") == 2 and "-> sect37" in k266 and "-> sect241" in k266,
        "sect266 both legs must stay gold>=8-gated (source tender pair; no decline leg exists)")

    # ---- gate audit ---------------------------------------------------
    for sid, old_line, expr, new_label in LEGS:
        tgt = re.search(r"-> sect(\d+)$", old_line).group(1)
        label = new_label or re.search(r"\[([^\]]*)\] \*\*", old_line).group(1)
        want = "+ {%s} [%s] **%s** -> sect%s" % (expr, label, label, tgt)
        err(want in tables.get(sid, ""),
            "sect%d gated leg missing: %s" % (sid, want[:70]))
    gate_sids = sorted({sid for sid, _o, _e, _l in LEGS})
    for sid in gate_sids:
        err(bool(ungated_targets(sid)),
            "sect%d all legs gated (complement must stay open)" % sid)
    # Label audit on touched gate sids (<=85, no sect digits, distinct).
    for sid in sorted(set(gate_sids) | {60} | set(BANDIT_THRESHOLDS)):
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
    # Danger lock held: B23 P4 coded 0 danger legs.
    danger_lines = [ln for t in tables.values() for ln in t.splitlines()
                    if ln.strip().startswith("+") and "(Danger!)" in ln]
    err(len(danger_lines) == 0,
        "(Danger!) choice lines bookwide want x0 (P4 lock: danger_choices {}), got %d" % len(danger_lines))

    # ---- TODO consumption ---------------------------------------------
    counts = todo_counts(FULL, CHUNKS)
    err(sum(counts.values()) == 0,
        "TODO total want 0 after P5, got %s" % dict(counts))

    # ---- source censuses (fail-loud) ----------------------------------
    src_dir = source_dir()

    def want_sects(needle, want, label):
        got = source_sects_with(src_dir, needle)
        err(got == want, "source %s want %s got %s" % (label, want, got))

    want_sects("immune to mindblast", F1, "F1 Mindblast-only immunity census")
    want_sects("immune to all forms of psychic attack", F3, "F3 all-forms immunity census")
    want_sects("immune", TODO_IMMUNE, "immune-word census (F1+F3+sect81 narrative)")
    want_sects("cannot evade this combat", [159, 254], "cannot-evade census (wording A)")
    want_sects("may not evade this combat", [25], "cannot-evade census (wording B)")
    want_sects("add 5 points to your combat skill for the duration", KARVAS_WHOLE, "Karvas whole-combat census")
    want_sects("after three rounds of combat", [25], "Karvas timed census")
    want_sects("reduce your combat skill by 5 for the first round", [107], "guard first-round census")
    want_sects("without weapons; ignore all weapon bonuses", [216], "whole-fight unarmed census")
    want_sects("one round of combat before the momentum", [60], "sect60 single-round census")
    want_sects("raumas", RAUMAS, "Raumas census")
    want_sects("kaistar", [103, 159], "Kaistar census")
    want_sects("valiance", [60, 103, 217, 244], "Valiance census")
    want_sects("alema", [178], "Alema census (clue only, 0 combat triggers)")
    for nm in ("spawnsmite", "magnara", "sunstrike", "ulnarias",
               "illuminatus", "firefall"):
        want_sects(nm, [], "named Kai Weapon %s (want no B23 trigger)" % nm)
    want_sects("alether", [166], "Alether census")
    want_sects("seota", [], "Seota census (want none in B23)")
    want_sects("cowana", [], "Cowana census (want none in B23)")
    want_sects("talisman", [], "Talisman census (want none in B23)")
    want_sects("unable to consume any potions", [], "potion-ban census (want none in B23)")
    want_sects("evade", [25, 156, 157, 159, 171, 235, 249, 254], "evade-word census x8")
    # Source leg targets for the shape sects.
    for sid, tgts in ((60, (40, 297, 143)), (171, (93, 277)), (249, (278, 133)),
                      (266, (37, 241)), (81, (144,))):
        t = maintext_of(src_dir, sid)
        for tg in tgts:
            err("[->%d]" % tg in t,
                "source sect%d target %d missing in maintext" % (sid, tg))
    err("flute" in maintext_of(src_dir, 81).lower(),
        "source sect81 Flute sentence missing")
    err("Kaistar" in maintext_of(src_dir, 103) and "Valiance" in maintext_of(src_dir, 103),
        "source sect103 either-weapon sentence missing Kaistar/Valiance")
    # Equipmnt Kai Weapon table printed totals (unique-property CS).
    eq_p = src_dir / "equipmnt.htm"
    if eq_p.exists():
        eq = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", eq_p.read_text(encoding="utf-8", errors="ignore"))))
        for frag, lab in (("+5 versus winged enemies +6", "Raumas total +6"),
                          ("+5 when used at night +7", "Kaistar total +7"),
                          ("+5 when used against magicians or creatures born of magic +8", "Valiance total +8"),
                          ("+5 versus undead enemies +7", "Alema total +7 (clue digit, sect178)")):
            err(frag in eq, "equipmnt.htm Kai Weapon table missing %s (%s)" % (lab, frag))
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
