#!/usr/bin/env python3
"""P9 review (Bow strict/label/loud audit) for Book 15 (idempotent).

Fixes P1/P2 deferred bow strictness (source-proven, fuzz-safe via open
fallbacks / 0-safe consumes), B14-P9 pattern re-derived for B15 numbers.
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid body prose (choice lines + divert targets + markers;
discriminating aim/return labels are captured by regex, never copied).

Bow census (word-boundary bow/bows/arrow/arrows/quiver raw sect scan;
56 sects; draft-knot generic legs included), disjoint, union asserted:
- FIRE_SOURCE 10 knots (12 legs): 20,47,69,101,118,147,180,182,280,343.
  Sect241 is dual-role: classified ERASE_TARGET below (its entry pays
  the first arrow) and is also the source of the second-arrow leg
  counted in FIRE_LEGS (241->321); disjointness is by primary class.
- ERASE_TARGET 9 knots: 38,76,111,170,228,241,270,278,321 (1 arrow
  each, 0-safe entry erase, loud; inbound asserted below). Sect180 is
  dual-role aim hub: entry spends 2 arrows (R1), aim shot paid at the
  aim-target entry (total 3, source erase-3 instruction).
- TAKE 9: 10,12,23,46,213,247,299,311,344 (Bow/Quiver + Arrows cap6,
  P2-coded; quiver-free arrow takes set quiver).
- RESULT 3: 183,201,258 (sect270/sect76 branch results; no erase
  here, spend already paid at 270/76 entries, no double-deduct).
- FP 25: 17,29,31,36,77,81,84,86,93,108,123,140,141,158,169,199,203,
  226,262,269,276,287,323,345,348 (enemy bows/arrows; sect203 is the
  plain-Bow loss sect, P2-coded, semantics untouched at P9).
Bow strict held+quiver+arrow (equipmnt rule: at least 1 Arrow with
Quiver, erase 1 per Bow use; raw leg conditions are Bow possession):
- Generic Use-it Bow legs relabelled Fire your Bow. at
  20/47/101/118/147/182/280/343; discriminating labels kept (captured
  by regex) at 69 (return fire), 180 (three aim legs), 241 (second
  arrow). Fallback/divert siblings kept open in every case except
  sect180 (below).
- Sect180 R1 correction (supersedes P9 BOW3-at-111 ruling): the
  source erase-3 instruction at sect180 is the TOTAL spend for the
  sequence (2 opening arrows + 1 aim arrow), not a head-leg-only
  >=3 gate. Coded: sole inbound fire legs 47/343->180 are BOW3
  (arrows>=3 guaranteed on legit arrival), sect180 entry spends 2
  loud, all three aim legs are BOW1 evaluated after that spend, and
  the aim-target entry erase pays the third arrow (total 3).
- Sect241 dual-role: entry erase pays the first arrow (sole inbound
  101/147/182 Fire legs); the second-arrow leg is gated BOW1 at this
  knot (evaluated after the entry erase, so firing twice costs 2 in
  total); the not-again fallback to sect15 stays open.
- Sect270: GWM-Bow +5 auto-mod added at the RNT branch gated on
  b15_gwm_bow() and the entry erase (fired270), thresholds/targets
  preserved (<=5 ->183 else ->201). Sect76 verified plain (no bow
  mod stated), left plain. Sect147: P1 pick-loss code kept exactly;
  its bow leg gated BOW1 here (RNT is the loss amount, not a branch;
  rnt_unit_loop_skip [147] unchanged).
Arrow erases added at ERASE_TARGET entries only (0-safe b15_use_arrow,
loud): 111/228 before the combat calls, the other seven after the
curing tick (270 before its RNT roll/mod). Aim hub 180 entry spends 2
(R1, above); RESULT/FP/TAKE knots get none.
Silver Bow of Duadon: 0 in-sect offers/swaps in B15 raw (silver+bow
same-sentence scan 0; frontmatter-only Vet carry-over like B14), so
no narrative offer helper is added. Rules sync was already done at
WIZ: b15_bow_held() reads bow-or-silver-bow, b15_weapons_total() and
b15_wiz_weapons_total() both count the Silver Bow, Swap Silver Bow
legs x2 in the offers, picker labels [Bow (RNT +5)] x2 with no +3
bow label; verified here, no rules.ink change at P9. Silver-only
shooters satisfy all fire gates and spend arrows; the P2 Bow-loss
code at sect203 clears only the plain Bow (P10-owned retention
ruling, unchanged here).
Quiver cap6 verified everywhere: take knots clamp 6 - arrows, wizard
grants set quiver+arrows=6 together (x2 in rules). Invariant
arrows>=1 implies quiver==1: in-sect arrow takes set quiver when
missing (P2), wizard paths set both together or neither.
Loud audit (bow scope): 9 new fired-arrow prints at erase targets;
takes already loud at P2. Danger 209->181 + 291->334 preserved; no
bow-gated leg targets a pure-death terminal {82,128,181,210,288,334}.
Discipline legs beside bow legs stay open for the P10 formal gate
audit; only bow conditions coded here.

Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P9:` skip explicit ops.
Fails loudly (exit 1) if missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK15 = HERE.parent
FULL = BOOK15 / "build" / "full"
CHUNKS = book_paths(BOOK15).chunks

MARKER = "// P9:"

BOW1 = "{b15_bow_held() == 1 and b15_has_quiver == 1 and b15_arrows >= 1}"
BOW3 = "{b15_bow_held() == 1 and b15_has_quiver == 1 and b15_arrows >= 3}"

# Bow census (raw word-boundary scan = 56 sects; disjoint, union asserted).
BOW56 = [10, 12, 17, 20, 23, 29, 31, 36, 38, 46, 47, 69, 76, 77, 81, 84,
         86, 93, 101, 108, 111, 118, 123, 140, 141, 147, 158, 169, 170,
         180, 182, 183, 199, 201, 203, 213, 226, 228, 241, 247, 258, 262,
         269, 270, 276, 278, 280, 287, 299, 311, 321, 323, 343, 344, 345, 348]
FIRE_SOURCE = [20, 47, 69, 101, 118, 147, 180, 182, 280, 343]
ERASE_TARGET = [38, 76, 111, 170, 228, 241, 270, 278, 321]
TAKE_SECTS = [10, 12, 23, 46, 213, 247, 299, 311, 344]
RESULT_SECTS = [183, 201, 258]
FP_SECTS = [17, 29, 31, 36, 77, 81, 84, 86, 93, 108, 123, 140, 141, 158,
            169, 199, 203, 226, 262, 269, 276, 287, 323, 345, 348]

# Fire legs gated at P9: (source sid, target). 11x BOW1 + 2x BOW3
# (R1: inbound 47/343->180 total-3 chain), BOW2 count 0. Sect241 is dual-role
# (ERASE_TARGET primary, source of the second-arrow leg).
FIRE_LEGS = [(20, 76), (47, 180), (69, 278), (101, 241), (118, 270),
             (147, 241), (182, 241), (180, 111), (180, 38), (180, 228),
             (241, 321), (280, 170), (343, 180)]
BOW3_LEGS = [(47, 180), (343, 180)]  # R1: inbound chain legs (total spend 3 at sect180)

# Sole/gated inbound sets for erase targets + aim hub (graph scan).
EXPECTED_INBOUND = {76: [20], 111: [180], 38: [180], 228: [180],
                    241: [101, 147, 182], 321: [241], 278: [69],
                    270: [118], 170: [280], 180: [47, 343]}

# Open fallback sibling (target) kept ungated at every fire source
# except sect180 (proven sole-inbound chain, asserted above).
FALLBACKS = {20: 217, 47: 7, 69: 158, 101: 113, 118: 85, 147: 113,
             182: 113, 241: 15, 280: 34, 343: 7}

DANGER = {209: 181, 291: 334}
PURE_DEATH = {82, 128, 181, 210, 288, 334}


def erase_block(sid, note):
    return ("// P9: arrow erase entry (%s; 0-safe)\n" % note
            + "~ temp fired%d = b15_use_arrow()\n" % sid
            + "{ fired%d == 1:\n" % sid
            + "    **Fired 1 Arrow. Arrows: {b15_arrows}.**\n"
            + "}\n")


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    # Generic Use-it Bow legs -> Fire your Bow. (all BOW1).
    generic = [
        (20, 76, 217, "Bow strict held+quiver+arrow; fallback 217 open"),
        (47, 180, 7, "Bow strict held+quiver+3arrows (R1 total-3 chain); fallback 7 open; hub entry spends 2 @180, aim 1 downstream"),
        (101, 241, 113, "Bow strict held+quiver+arrow; fallback 113 open"),
        (118, 270, 85, "Bow strict held+quiver+arrow; fallback 85 open"),
        (147, 241, 113, "Bow strict held+quiver+arrow; P1 pick-loss code kept; fallback 113 open"),
        (182, 241, 113, "Bow strict held+quiver+arrow; fallback 113 open"),
        (280, 170, 34, "Bow strict held+quiver+arrow; fallback 34 open"),
        (343, 180, 7, "Bow strict held+quiver+3arrows (R1 total-3 chain); fallback 7 open; hub entry spends 2 @180, aim 1 downstream"),
    ]
    for sid, tgt, fb, note in generic:
        old = "+ [Use it.] **Use it.** -> sect%d" % tgt
        gate = BOW3 if (sid, tgt) in BOW3_LEGS else BOW1
        new = ("// P9: %s\n" % note
               + "+ %s [Fire your Bow.] **Fire your Bow.** -> sect%d" % (gate, tgt))
        add(sid, ("str", old, new))
    # Sect69 return-fire leg (discriminating label captured, kept).
    add(69, ("regex", r"\+ \[([^\]]+)\] \*\*\1\*\* -> sect278",
             "// P9: Bow strict held+quiver+arrow; fallback 158 open; discipline legs beside bow legs stay open (P10)\n"
             "+ " + BOW1 + r" [\1] **\1** -> sect278"))
    # Sect180 aim legs (labels captured, kept): all BOW1, evaluated
    # AFTER the sect180 entry spend of 2 (R1 total-3 chain). No fallback
    # leg; sole inbound BOW3-gated 47/343 asserted in tool, so >=1
    # arrow remains for every aim leg on legit arrival; aim-target
    # entry erase pays the third arrow.
    add(180, ("regex", r"\+ \[([^\]]+)\] \*\*\1\*\* -> sect111",
              "// P9: R1 Bow strict aim legs all BOW1 after hub entry spend of 2 (total 3 with aim entry erase); no fallback leg (sole inbound BOW3-gated 47/343, asserted)\n"
              "+ " + BOW1 + r" [\1] **\1** -> sect111"))
    add(180, ("regex", r"\+ \[([^\]]+)\] \*\*\1\*\* -> sect38",
              "+ " + BOW1 + r" [\1] **\1** -> sect38"))
    add(180, ("regex", r"\+ \[([^\]]+)\] \*\*\1\*\* -> sect228",
              "+ " + BOW1 + r" [\1] **\1** -> sect228"))
    # Sect180 entry spend: 2 opening arrows, loud, 0-safe (inbound
    # BOW3 guarantees both on legit arrival; partial-case print keeps
    # the 0-safe path honest if reached otherwise).
    add(180, ("str", "~ b15_curing_tick(0)\n",
              "~ b15_curing_tick(0)\n"
              "// P9: R1 hub entry spends 2 arrows (opening shots; aim shot paid at target entry, total 3)\n"
              "~ temp fired180a = b15_use_arrow()\n"
              "~ temp fired180b = b15_use_arrow()\n"
              "{ fired180a == 1 and fired180b == 1:\n"
              "    **Fired 2 Arrows. Arrows: {b15_arrows}.**\n"
              "}\n"
              "{ fired180a + fired180b == 1:\n"
              "    **Fired 1 Arrow. Arrows: {b15_arrows}.**\n"
              "}\n"))
    # Sect241 second-arrow leg (label captured, kept): BOW1 evaluated
    # after this knot entry erase (first arrow); fallback 15 open.
    add(241, ("regex", r"\+ \[([^\]]+)\] \*\*\1\*\* -> sect321",
              "// P9: Bow strict second-arrow leg held+quiver+arrow (entry erase at this knot pays first arrow); fallback 15 open\n"
              "+ " + BOW1 + r" [\1] **\1** -> sect321"))
    # Erases after curing tick at shot entries.
    for sid, note in ((38, "sole 180 aim inbound"),
                      (76, "sole 20 Fire inbound; plain RNT shot, no bow mod stated"),
                      (170, "sole 280 Fire inbound"),
                      (241, "sole 101/147/182 Fire inbound; first arrow, dual-role hub"),
                      (270, "sole 118 Fire inbound; before RNT roll/mod"),
                      (278, "sole 69 return-fire inbound"),
                      (321, "sole 241 second-arrow inbound")):
        add(sid, ("str", "~ b15_curing_tick(0)\n",
                  "~ b15_curing_tick(0)\n" + erase_block(sid, note)))
    # 111/228: before P1 combat code (no curing tick line there).
    add(111, ("str",
              "// P1: verified plain (win->349)\n",
              erase_block(111, "sole 180 BOW3 aim inbound; before combat")
              + "// P1: verified plain (win->349)\n"))
    add(228, ("str",
              "// P1: verified plain (win->185)\n",
              erase_block(228, "sole 180 aim inbound; before combat")
              + "// P1: verified plain (win->185)\n"))
    # Sect270 GWM-Bow +5 auto-mod (after roll, gated on entry erase).
    add(270, ("str", "~ temp roll = roll_rnt()\n",
              "~ temp roll = roll_rnt()\n"
              "{ b15_gwm_bow() == 1 and fired270 == 1:\n"
              "    ~ roll = roll + 5\n"
              "}\n"))
    # R1 hygiene: P1 deferral marker above is superseded by the +5 block.
    add(270, ("str", "// P1: GWM-Bow+5 deferred P9 <=5->183 else->201 (boring silent)\n",
              "// P1: GWM-Bow+5 deferred P9 <=5->183 else->201 (boring silent) [superseded at P9/R1: coded below]\n"))
    return patches


PATCHES = build_patches()


def choice_line(knot, tgt):
    for ln in knot.splitlines():
        if ("-> sect%d" % tgt) in ln and ln.strip().startswith("+"):
            return ln
    return ""


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P9 marker (bug)",
                              draft_hint="run draft.py --book 15 first")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # Bow census partition asserted complete + disjoint (56 raw).
    census = FIRE_SOURCE + ERASE_TARGET + TAKE_SECTS + RESULT_SECTS + FP_SECTS
    if sorted(census) != BOW56 or len(census) != len(set(census)):
        errors.append("bow census partition != raw56 (bug)")
    for sid in BOW56:
        if sid not in tables:
            errors.append(f"sect{sid} bow-census knot missing")
    # Sole/gated inbound graph invariants (erase targets + aim hub).
    inbound = {}
    for sid, k in tables.items():
        for m in re.finditer(r"-> sect(\d+)", k):
            inbound.setdefault(int(m.group(1)), set()).add(sid)
    for tgt, want in sorted(EXPECTED_INBOUND.items()):
        if sorted(inbound.get(tgt, ())) != want:
            errors.append(f"sect{tgt} inbound want {want}, got {sorted(inbound.get(tgt, ())) }")
    # Bow strict verify: gate terms on the exact fire choice lines.
    for sid, tgt in FIRE_LEGS:
        ln = choice_line(tables.get(sid, ""), tgt)
        if not ln:
            errors.append(f"sect{sid} fire divert {tgt} missing (no-divert rule)")
            continue
        want_arrows = ">= 3" if (sid, tgt) in BOW3_LEGS else ">= 1"
        if ("b15_bow_held() == 1" not in ln or "b15_has_quiver == 1" not in ln
                or ("b15_arrows " + want_arrows) not in ln):
            errors.append(f"sect{sid} Bow strict gate missing on line (->sect{tgt})")
        if "b15_arrows >= 2" in ln:
            errors.append(f"sect{sid} unexpected BOW2 gate (->sect{tgt})")
    # Exactly two >=3 gates in the census (R1 inbound 47/343->180), zero >=2.
    n3 = sum(tables.get(s, "").count("b15_arrows >= 3") for s in BOW56)
    n2 = sum(tables.get(s, "").count("b15_arrows >= 2") for s in BOW56)
    if n3 != 2 or n2 != 0:
        errors.append(f"bow gates want >=3 x2 (47/343->180 R1) and >=2 x0, got >=3 x{n3} >=2 x{n2}")
    # Fire verb labels on the eight generic Use-it bow legs.
    for sid, tgt in ((20, 76), (47, 180), (101, 241), (118, 270), (147, 241),
                     (182, 241), (280, 170), (343, 180)):
        k = tables.get(sid, "")
        if "[Fire your Bow.]" not in k:
            errors.append(f"sect{sid} Fire verb label missing")
        if f"[Use it.] **Use it.** -> sect{tgt}" in k:
            errors.append(f"sect{sid} generic Use-it bow leg remains unlabelled")
    # Fallback siblings stay open (ungated) at every hub except 180.
    for sid, fb in sorted(FALLBACKS.items()):
        ln = choice_line(tables.get(sid, ""), fb)
        if not ln:
            errors.append(f"sect{sid} fallback divert {fb} missing (P9 must keep open)")
        elif "b15_bow_held" in ln:
            errors.append(f"sect{sid} fallback leg {fb} gated (want open)")
    # Arrow erases (0-safe + loud) at fire targets; counts exact.
    for sid in ERASE_TARGET:
        k = tables.get(sid, "")
        if k.count("b15_use_arrow()") != 1 or "Fired 1 Arrow. Arrows:" not in k or f"fired{sid} =" not in k:
            errors.append(f"sect{sid} arrow erase want 1x fired{sid} 0-safe loud")
    # No erase at fire-source/result/FP/take knots (no double-deduct),
    # except sect180 hub entry (R1: exactly 2 calls, after curing tick,
    # before the first aim choice; aim legs BOW1 after the spend).
    for sid in [s for s in FIRE_SOURCE if s != 180] + RESULT_SECTS + FP_SECTS + TAKE_SECTS:
        if "b15_use_arrow()" in tables.get(sid, ""):
            errors.append(f"sect{sid} unexpected arrow erase (aim/result/FP/take knot)")
    k180 = tables.get(180, "")
    if (k180.count("b15_use_arrow()") != 2 or "fired180a = b15_use_arrow()" not in k180
            or "fired180b = b15_use_arrow()" not in k180
            or "**Fired 2 Arrows. Arrows:" not in k180
            or not (0 <= k180.find("~ b15_curing_tick(0)") < k180.find("fired180a =")
                    < k180.find("fired180b =") < k180.find("+ {b15_bow_held()"))):
        errors.append("sect180 hub entry want 2x 0-safe loud spends after curing tick, before aim choices (R1)")
    if "b15_arrows >= 3" in k180:
        errors.append("sect180 aim legs want BOW1 post-spend (R1: >=3 moved to inbound 47/343)")
    # Erase positions: after curing tick; 111/228 before combat call;
    # 270 erase before roll, +5 mod after roll.
    for sid in (38, 76, 170, 241, 270, 278, 321):
        k = tables.get(sid, "")
        if not (0 <= k.find("~ b15_curing_tick(0)") < k.find(f"fired{sid} =")):
            errors.append(f"sect{sid} arrow erase not after curing tick")
    for sid in (111, 228):
        k = tables.get(sid, "")
        if not (0 <= k.find(f"fired{sid} =") < k.find("-> combat(")):
            errors.append(f"sect{sid} arrow erase not before combat call")
    k270 = tables.get(270, "")
    if not (0 <= k270.find("fired270 =") < k270.find("~ temp roll = roll_rnt()")
            < k270.find("~ roll = roll + 5")):
        errors.append("sect270 want erase before roll, +5 mod after roll")
    # Sect270 GWM-Bow +5 shape preserved (threshold/targets unchanged).
    if ("b15_gwm_bow() == 1 and fired270 == 1" not in k270
            or "~ roll = roll + 5" not in k270 or "roll <= 5" not in k270
            or "-> sect183" not in k270 or "-> sect201" not in k270):
        errors.append("sect270 GWM-Bow+5 trigger/threshold/diverts missing")
    # Sect76 plain verified: no bow mod coded there.
    k76 = tables.get(76, "")
    if "b15_gwm_bow" in k76 or "roll = roll + 5" in k76 or "roll <= 4" not in k76:
        errors.append("sect76 want plain RNT (no bow mod stated in source)")
    # Sect147: P1 pick-loss code kept; bow leg gated (line checks above).
    k147 = tables.get(147, "")
    if "pick147 == 0" not in k147 or "lw_end = lw_end - pick147" not in k147:
        errors.append("sect147 P1 pick-loss code missing (P9 must preserve)")
    # Result-knot diverts preserved.
    for sid, tgt in ((183, 254), (201, 336), (258, 192), (76, 174), (76, 258)):
        if f"-> sect{tgt}" not in tables.get(sid, ""):
            errors.append(f"sect{sid} divert {tgt} missing (no-divert rule)")
    # Sect203 plain-Bow loss untouched at P9 (P10 retention ruling).
    k203 = tables.get(203, "")
    if "[Sacrifice Bow.]" not in k203 or MARKER in k203 or "b15_use_arrow()" in k203:
        errors.append("sect203 Bow-loss want P2 code untouched, no P9 marker/erase")
    # Quiver cap6 at every take knot; quiver set on take; no cap10 remnant.
    for sid in TAKE_SECTS:
        k = tables.get(sid, "")
        if "6 - b15_arrows" not in k or "{ b15_arrows < 6 }" not in k:
            errors.append(f"sect{sid} arrows cap6 coding missing")
        if "10 - b15_arrows" in k or "b15_arrows < 10" in k:
            errors.append(f"sect{sid} cap10 arrow remnant (want cap6)")
        if "~ b15_has_quiver = 1" not in k or "**Took {sp" not in k:
            errors.append(f"sect{sid} arrows take want quiver set + loud actual count")
    rules = read_text(BOOK15 / "rules.ink")
    if "Arrows cap 6" not in rules:
        errors.append("rules.ink quiver cap6 comment missing")
    if rules.count("[Bow (RNT +5)]") != 2 or "[Bow (RNT +3)]" in rules:
        errors.append("rules.ink Bow picker label want RNT +5 x2, no +3 bow label")
    if rules.count("b15_arrows = 6") != 2:
        errors.append(f"rules.ink wizard arrows=6 grants want 2, got {rules.count('b15_arrows = 6')}")
    if len(re.findall(r"b15_has_quiver = 1\s*\n\s*~ b15_arrows = 6", rules)) != 2:
        errors.append("rules.ink wizard quiver+arrows=6 grants want paired x2 (invariant)")
    # Silver Bow sync (already coded at WIZ; verified at P9, no change).
    if rules.count("~ return LIST_COUNT(weapons) + b15_has_bow + b15_has_silver_bow") != 2:
        errors.append("rules.ink weapons_total/wiz_total silver sync want identical formula x2")
    if rules.count("[Swap Silver Bow.]") != 2:
        errors.append(f"rules.ink Swap Silver Bow legs want 2, got {rules.count('[Swap Silver Bow.]')}")
    hb = rules[rules.find("=== function b15_bow_held() ==="):rules.find("=== function b15_use_arrow() ===")]
    if "b15_has_silver_bow == 1" not in hb:
        errors.append("rules.ink b15_bow_held silver-bow term missing")
    if rules.count("VAR b15_has_silver_bow = 0") != 1:
        errors.append("rules.ink b15_has_silver_bow VAR want exactly 1 declaration")
    # No in-sect Silver Bow offer/swap choice lines in any sect knot.
    n_silver_choices = 0
    for k in tables.values():
        for ln in k.splitlines():
            if ln.strip().startswith("+") and "Silver Bow" in ln:
                n_silver_choices += 1
    if n_silver_choices != 0:
        errors.append(f"sect-knot Silver Bow choice lines want 0, got {n_silver_choices}")
    # Danger preserved; no bow-gated leg targets a pure-death terminal.
    for sid, tgt in sorted(DANGER.items()):
        k = tables.get(sid, "")
        if f"-> sect{tgt}" not in k or "(Danger!)" not in k or "b15_bow_held" in k:
            errors.append(f"sect{sid} danger leg {tgt} missing/altered (P9 must preserve)")
    for sid, tgt in FIRE_LEGS:
        if tgt in PURE_DEATH:
            errors.append(f"sect{sid} bow-gated leg targets pure-death sect{tgt} (P10 conflict)")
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
    print(f"p9: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p9: bow census56 fire-source={len(FIRE_SOURCE)} erase-target={len(ERASE_TARGET)} "
          f"take={len(TAKE_SECTS)} result={len(RESULT_SECTS)} fp={len(FP_SECTS)}")
    print(f"p9: fire legs gated={len(FIRE_LEGS)} (BOW1=11 BOW3=2 BOW2=0) "
          f"loud spend prints new9 + hub180x2 (sect241 dual-role counted in ERASE_TARGET)")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p9: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
