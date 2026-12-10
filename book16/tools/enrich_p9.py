#!/usr/bin/env python3
"""P9 review (Bow strict/label/loud audit) for Book 16 (idempotent).

Fixes P1/P2 deferred bow strictness (source-proven, fuzz-safe via open
fallbacks / 0-safe consumes), B15-P9 pattern re-derived for B16 numbers.
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid body prose (choice lines + divert targets + markers;
discriminating fire labels are captured by regex, never copied).

Bow census (word-boundary bow/bows/arrow/arrows/quiver raw sect scan;
43 sects maintext==full-text, diff 0; draft-knot scan included),
disjoint, union asserted:
- FIRE_SOURCE 14 knots (14 legs): 5,29,56,88,106,136,165,167,200,241,
  253,259,338,348. Sect167 is dual-role noted: also the result of the
  sect330 spend branch (arrows remain); classified FIRE_SOURCE primary.
- ERASE_TARGET 8 knots: 109,120,183,198,227,254,301,304 (1 arrow
  each, 0-safe entry erase, loud; inbound asserted below). Sect183
  was P2-coded manual clamp; upgraded here to the standard helper
  form (P2 marker line retained/superseded note so the p2 rerun
  stays all-skipped).
- SPECIAL_FIRE_TARGET 1: 330 (pick-count arrow spend coded at P1,
  loud; inbound fire legs gated BOW1 here, NO entry erase added --
  the pick spend inside the knot is the spend).
- TAKE 5: 24,188,247,289 coded at P2 (cap6, asserted) + 329 gap
  (discovered at this census: list sect with Bow/Quiver+4Arrows items
  but no take code in the knot, no TODO carried it at P2; left
  untouched at P9 -- bow gains are not fire/spend semantics -- and
  asserted uncoded so the gap stays loud; see decisions.log p9-take;
  takes coded at P10, and the assert below accepts either state on
  rerun so enrich_p10 owns the coded form).
- RESULT 5: 48,139,251,272,328 (shot-result branches of the RNT
  erase targets 198/120/301; no erase, spend paid at the parent entry).
- FP 10: 55,82,129,180,215,236,243,255,294,323 (enemy/boat/flavour
  mentions; sect82 Bow-retention beside the P2 hand-weapon erase,
  sect180 explicit bow-dismissed combat, sect236 wielding-class leg
  with no fire/spend semantics -- held untouched for the P10 formal
  gate audit, asserted marker-free here).
Bow strict held+quiver+arrow (equipmnt rule: possess Quiver and at
least 1 Arrow to use a Bow, erase 1 Arrow per use):
- Generic Use-it bow legs relabelled Fire your Bow. at
  5/56/106/165/200/253/259/338 (sect338 bow leg is the second Use-it
  leg; sect106 P2 bow-only gate upgraded, sibling 152 stays open).
  Discriminating labels kept (captured by regex) at
  29/88/136/167/241/348. Fallback/divert siblings kept open in every
  case (14/14; no all-gated hub -- sect304 inbound is 4 gated fire
  legs but every source keeps its own open siblings).
- BOW3 legs 0, BOW2 legs 0 (proof: number-near-arrow sentence scan
  over all 43 bow sects hits only the take lists, the sect183
  erase-one instruction, and the sect330 branch condition; no
  >=2-arrow requirement sentence exists in B16. The B15 R1 total-3
  chain shape has no B16 analogue: no hub sect spends arrows across
  inbound legs plus an aim leg -- the only multi-arrow spend is the
  sect330 pick-count spend, coded at P1 and held exactly).
- Sect330 special shape held: P1 pick(0=10) spend kept byte-exact
  (pick>=arrows erase-all ->268 else deduct ->167); rnt_unit_loop_skip
  [121,330] unchanged; only its inbound legs gain the BOW1 gate.
Arrow erases coded at ERASE_TARGET entries only (0-safe
b16_use_arrow, loud): 254/304 before the combat calls, the other
six after the curing tick (120/198/301 before their RNT rolls).
RESULT/FP/TAKE/special/fire-source knots get none (no double-deduct).
GWM-Bow +5 audit (sects120/198/301): source amount +5 at all three
(P1 coding held), thresholds/targets preserved (120 roll<=6
->139 else->328; 198 roll<=4 ->48 else->272; 301 roll<=6 ->27
else->251). At P9 the +5 block gains the fired<sid>==1 term (bow
held enforced upstream by the BOW1 inbound leg + 0-safe entry
erase), thresholds/targets unchanged, so the RNT partitions survive.
Silver Bow of Duadon: 0 in-sect offers/swaps in B16 raw (phrase
scan 0/350, silver+bow same-sentence scan 0, within-3-tokens scan
0; frontmatter carry-over list token x1 in gamerulz only), so no
narrative offer helper is added. Rules sync was already done at
WIZ and is verified here, no rules.ink change at P9: b16_bow_held()
reads bow-or-silver-bow, b16_weapons_total() and
b16_wiz_weapons_total() both count the Silver Bow, picker labels
[Bow (RNT +5)] x2 with no +3 bow label, wizard quiver+arrows=6
grants paired x2, b16_has_silver_bow VAR x1. Silver-only shooters
therefore satisfy every BOW1 gate and spend arrows through
b16_use_arrow() (which itself checks b16_bow_held()). Deviation
from B15 verified-as-coded: Swap Silver Bow legs are x0 in B16
offer tunnels (plain-Bow swap only, silver toggle is wizard-set);
no source sect instructs a silver swap (0 mentions), held at P9.
Quiver cap6 verified at the 4 P2-coded take knots (+ sect329 at P10) (take knots clamp
6 - arrows, wizard grants set quiver+arrows=6 together x2).
Invariant arrows>=1 implies quiver==1: coded arrow takes set
quiver when missing (P2), wizard paths set both together.
Sect329 take gap (above) was the one census knot with no coded
gain at P9; asserted as the gap state then, post-P10 coded state
accepted on rerun (see the sect329 assert in main).
Loud audit (bow scope): 7 new fired-arrow prints at erase targets
+ sect183 print standardised (P2 form replaced); takes already
loud at P2; sect330 spend already loud at P1. Danger {235:141}
preserved ungated-by-bow; no bow-gated leg targets a pure-death
terminal {43,96,134,141,160,313,322}.
Discipline legs beside bow legs stay open for the P10 formal gate
audit; only bow conditions coded here. Rules.ink unchanged at P9
(b16_use_arrow/b16_bow_held already present from P1/WIZ).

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
BOOK16 = HERE.parent
FULL = BOOK16 / "build" / "full"
CHUNKS = book_paths(BOOK16).chunks

MARKER = "// P9:"

BOW1 = "{b16_bow_held() == 1 and b16_has_quiver == 1 and b16_arrows >= 1}"

# Bow census (raw word-boundary scan = 43 sects; disjoint, union asserted).
BOW43 = [5, 24, 29, 48, 55, 56, 82, 88, 106, 109, 120, 129, 136, 139, 165,
         167, 180, 183, 188, 198, 200, 215, 227, 236, 241, 243, 247, 251,
         253, 254, 255, 259, 272, 289, 294, 301, 304, 323, 328, 329, 330,
         338, 348]
FIRE_SOURCE = [5, 29, 56, 88, 106, 136, 165, 167, 200, 241, 253, 259, 338, 348]
ERASE_TARGET = [109, 120, 183, 198, 227, 254, 301, 304]
SPECIAL_TARGET = [330]
TAKE_CODED = [24, 188, 247, 289]
TAKE_GAP = [329]
RESULT_SECTS = [48, 139, 251, 272, 328]
FP_SECTS = [55, 82, 129, 180, 215, 236, 243, 255, 294, 323]

# Fire legs gated at P9: (source sid, target). 14x BOW1, BOW3/BOW2 x0.
# Sect167 dual-role noted in docstring (FIRE_SOURCE primary).
FIRE_LEGS = [(5, 330), (29, 109), (56, 120), (88, 227), (106, 254),
             (136, 304), (165, 330), (167, 304), (200, 183), (241, 304),
             (253, 330), (259, 301), (338, 198), (348, 304)]

# Sole/gated inbound sets for erase targets + special + result branches.
EXPECTED_INBOUND = {109: [29], 120: [56], 183: [200], 198: [338],
                    227: [88], 254: [106], 301: [259],
                    304: [136, 167, 241, 348], 330: [5, 165, 253],
                    139: [120], 328: [120], 48: [198], 272: [198],
                    251: [301]}

# Open fallback sibling (target) kept ungated at every fire source.
FALLBACKS = {5: 136, 29: 252, 56: 274, 88: 320, 106: 152, 136: 98,
             165: 136, 167: 98, 200: 40, 241: 98, 253: 136, 259: 197,
             338: 15, 348: 98}

# GWM-Bow RNT shapes held at P9: sid -> (threshold, low target, high target).
GWM_RNT = {120: (6, 139, 328), 198: (4, 48, 272), 301: (6, 27, 251)}

DANGER = {235: 141}
PURE_DEATH = {43, 96, 134, 141, 160, 313, 322}


def erase_block(sid, note):
    return ("// P9: arrow erase entry (%s; 0-safe)\n" % note
            + "~ temp fired%d = b16_use_arrow()\n" % sid
            + "{ fired%d == 1:\n" % sid
            + "    **Fired 1 Arrow. Arrows: {b16_arrows}.**\n"
            + "}\n")


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    # Generic Use-it Bow legs -> Fire your Bow. (all BOW1).
    generic = [
        (5, 330, 136, "Bow strict held+quiver+arrow; fallback 136 open; spend is the pick-count spend inside sect330 (no entry erase there)"),
        (56, 120, 274, "Bow strict held+quiver+arrow; fallback 274 open"),
        (106, 254, 152, "Bow strict upgraded from P2 bow-only gate to held+quiver+arrow; fallback 152 open"),
        (165, 330, 136, "Bow strict held+quiver+arrow; fallback 136 open; spend is the pick-count spend inside sect330 (no entry erase there)"),
        (200, 183, 40, "Bow strict held+quiver+arrow; sibling Use-it legs 40/288 and none-leg 140 stay open"),
        (253, 330, 136, "Bow strict held+quiver+arrow; fallback 136 open; spend is the pick-count spend inside sect330 (no entry erase there)"),
        (259, 301, 197, "Bow strict held+quiver+arrow; fallback 197 open"),
        (338, 198, 15, "Bow strict held+quiver+arrow (second Use-it leg is the bow leg); siblings 15/257 stay open"),
    ]
    for sid, tgt, fb, note in generic:
        if sid == 106:
            old = "+ {b16_has_bow == 1} [Use it.] **Use it.** -> sect%d" % tgt
        elif sid == 338:
            old = "+ [Use it (2).] **Use it (2).** -> sect%d" % tgt
        else:
            old = "+ [Use it.] **Use it.** -> sect%d" % tgt
        new = ("// P9: %s\n" % note
               + "+ %s [Fire your Bow.] **Fire your Bow.** -> sect%d" % (BOW1, tgt))
        add(sid, ("str", old, new))
    # Discriminating fire legs (labels captured, kept): gate only.
    for sid, tgt in ((29, 109), (88, 227), (136, 304), (167, 304),
                     (241, 304), (348, 304)):
        add(sid, ("regex", r"\+ \[([^\]]+)\] \*\*\1\*\* -> sect%d" % tgt,
                  "// P9: Bow strict held+quiver+arrow on the discriminating fire leg (label kept); fallback siblings stay open; discipline legs beside bow legs stay open (P10)\n"
                  "+ " + BOW1 + r" [\1] **\1** -> sect%d" % tgt))
    # Erases after curing tick at shot entries (120/198/301 before rolls).
    for sid, note in ((109, "sole 29 fire inbound; before the END-loss code"),
                      (120, "sole 56 fire inbound; before RNT roll/mod"),
                      (198, "sole 338 bow-leg inbound; before RNT roll/mod"),
                      (227, "sole 88 fire inbound"),
                      (301, "sole 259 fire inbound; before RNT roll/mod")):
        add(sid, ("str", "~ b16_curing_tick(0)\n",
                  "~ b16_curing_tick(0)\n" + erase_block(sid, note)))
    # R1: sect109 Bow bursts into flames (source-named; plain Bow only,
    # Silver Bow retained per p10-silver ruling as amended at R1).
    add(109, ("str", erase_block(109, "sole 29 fire inbound; before the END-loss code"),
              erase_block(109, "sole 29 fire inbound; before the END-loss code")
              + "// P9: R1 Bow bursts into flames (plain Bow only; Silver Bow retained)\n"
              + "{ b16_has_bow == 1:\n"
              + "    ~ b16_has_bow = 0\n"
              + "    {\"\"}**Lost Bow (burst into flames).**\n"
              + "}\n"))
    # Sect183: P2 manual clamp upgraded to the standard helper form
    # (P2 marker retained with superseded note, p2 rerun stays skipped).
    add(183, ("str",
              "// P2: erase 1 Arrow coded (clamped at 0; single ->325 kept)\n"
              "~ temp ab183 = b16_arrows\n"
              "{ ab183 > 0:\n"
              "    ~ b16_arrows = b16_arrows - 1\n"
              "    {\"\"}**Erased 1 Arrow. Arrows: {b16_arrows}.**\n"
              "}\n"
              "{ ab183 == 0:\n"
              "    {\"\"}**No Arrows to erase.**\n"
              "}\n",
              "// P2: erase 1 Arrow coded (clamped at 0; single ->325 kept) [superseded at P9: standard 0-safe loud helper form below]\n"
              + erase_block(183, "sole 200 bow-leg inbound; source erase-one instruction")))
    # 254/304: before P1 combat code (no curing tick line there).
    add(254, ("str",
              "// P1: verified plain (win->90)\n",
              erase_block(254, "sole 106 fire inbound; before combat")
              + "// P1: verified plain (win->90)\n"))
    add(254, ("str",
              "// P2: FP no txn (Platinum-Amulet/bow narrative flavour; combat coded P1, win->90 kept)\n",
              "// P2: FP no txn (Platinum-Amulet/bow narrative flavour; combat coded P1, win->90 kept) [superseded at P9: entry arrow erase coded below; combat code kept]\n"))
    add(304, ("str",
              "// P1: verified plain evade6 (win->188 evade->35)\n",
              erase_block(304, "sole 136/167/241/348 fire inbound; before combat")
              + "// P1: verified plain evade6 (win->188 evade->35)\n"))
    # GWM-Bow +5 blocks (after roll, gated on entry erase; thresholds held).
    for sid in (120, 198, 301):
        add(sid, ("str", "{ b16_gwm_bow() == 1:\n    ~ roll = roll + 5\n}\n",
                  "{ b16_gwm_bow() == 1 and fired%d == 1:\n    ~ roll = roll + 5\n}\n" % sid))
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
                              draft_hint="run draft.py --book 16 first")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # Bow census partition asserted complete + disjoint (43 raw).
    census = (FIRE_SOURCE + ERASE_TARGET + SPECIAL_TARGET + TAKE_CODED
              + TAKE_GAP + RESULT_SECTS + FP_SECTS)
    if sorted(census) != BOW43 or len(census) != len(set(census)):
        errors.append("bow census partition != raw43 (bug)")
    for sid in BOW43:
        if sid not in tables:
            errors.append(f"sect{sid} bow-census knot missing")
    # Sole/gated inbound graph invariants (erase targets + special + results).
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
        if ("b16_bow_held() == 1" not in ln or "b16_has_quiver == 1" not in ln
                or "b16_arrows >= 1" not in ln):
            errors.append(f"sect{sid} Bow strict gate missing on line (->sect{tgt})")
    # Zero >=3 / >=2 bow gates book-wide in the census (no source leg).
    n3 = sum(tables.get(s, "").count("b16_arrows >= 3") for s in BOW43)
    n2 = sum(tables.get(s, "").count("b16_arrows >= 2") for s in BOW43)
    if n3 != 0 or n2 != 0:
        errors.append(f"bow gates want >=3 x0 and >=2 x0 (no >=2 source leg in B16), got >=3 x{n3} >=2 x{n2}")
    # Fire verb labels on the eight generic Use-it bow legs.
    for sid, tgt in ((5, 330), (56, 120), (106, 254), (165, 330),
                     (200, 183), (253, 330), (259, 301), (338, 198)):
        k = tables.get(sid, "")
        if "[Fire your Bow.]" not in k:
            errors.append(f"sect{sid} Fire verb label missing")
        if f"[Use it.] **Use it.** -> sect{tgt}" in k or f"[Use it (2).] **Use it (2).** -> sect{tgt}" in k:
            errors.append(f"sect{sid} generic Use-it bow leg remains unlabelled")
    if "{b16_has_bow == 1} [Use it.]" in tables.get(106, ""):
        errors.append("sect106 P2 bow-only gate remnant (want full BOW1)")
    # Fallback siblings stay open (ungated) at every fire source.
    for sid, fb in sorted(FALLBACKS.items()):
        ln = choice_line(tables.get(sid, ""), fb)
        if not ln:
            errors.append(f"sect{sid} fallback divert {fb} missing (P9 must keep open)")
        elif "b16_bow_held" in ln or "b16_has_bow" in ln:
            errors.append(f"sect{sid} fallback leg {fb} gated (want open)")
    # Arrow erases (0-safe + loud) at erase targets; counts exact.
    for sid in ERASE_TARGET:
        k = tables.get(sid, "")
        if k.count("b16_use_arrow()") != 1 or "Fired 1 Arrow. Arrows:" not in k or f"fired{sid} =" not in k:
            errors.append(f"sect{sid} arrow erase want 1x fired{sid} 0-safe loud")
    # No erase at fire-source/result/FP/take/special knots (no double-deduct).
    for sid in FIRE_SOURCE + RESULT_SECTS + FP_SECTS + TAKE_CODED + TAKE_GAP + SPECIAL_TARGET:
        if "b16_use_arrow()" in tables.get(sid, ""):
            errors.append(f"sect{sid} unexpected arrow erase (fire/result/FP/take/special knot)")
    # Sect183 manual P2 form fully superseded.
    k183 = tables.get(183, "")
    if "ab183" in k183 or "Erased 1 Arrow" in k183 or "**No Arrows to erase.**" in k183:
        errors.append("sect183 P2 manual clamp remnant (want standard helper form)")
    if "// P2: erase 1 Arrow coded" not in k183:
        errors.append("sect183 P2 marker line missing (p2 idempotence anchor)")
    # Sect330 special spend held exactly (no entry erase, P1 code intact).
    k330 = tables.get(330, "")
    if ("pick330 >= b16_arrows" not in k330 or "Arrows spent:" not in k330
            or "-> sect268" not in k330 or "-> sect167" not in k330
            or MARKER in k330):
        errors.append("sect330 pick-spend shape altered (P9 must preserve, gate inbound legs only)")
    # Erase positions: after curing tick; 254/304 before combat call;
    # 120/198/301 erase before roll, +5 mod after roll.
    for sid in (109, 120, 183, 198, 227, 301):
        k = tables.get(sid, "")
        if not (0 <= k.find("~ b16_curing_tick(0)") < k.find(f"fired{sid} =")):
            errors.append(f"sect{sid} arrow erase not after curing tick")
    for sid in (254, 304):
        k = tables.get(sid, "")
        if not (0 <= k.find(f"fired{sid} =") < k.find("-> combat(")):
            errors.append(f"sect{sid} arrow erase not before combat call")
    for sid, (thr, low, high) in sorted(GWM_RNT.items()):
        k = tables.get(sid, "")
        if not (0 <= k.find(f"fired{sid} =") < k.find("~ temp roll = roll_rnt()")
                < k.find("~ roll = roll + 5")):
            errors.append(f"sect{sid} want erase before roll, +5 mod after roll")
        # GWM-Bow +5 shape preserved (amount/threshold/targets unchanged).
        if (f"b16_gwm_bow() == 1 and fired{sid} == 1" not in k
                or "~ roll = roll + 5" not in k or f"roll <= {thr}" not in k
                or f"-> sect{low}" not in k or f"-> sect{high}" not in k):
            errors.append(f"sect{sid} GWM-Bow+5 trigger/threshold/diverts missing")
    # Result-knot diverts preserved.
    for sid, tgt in ((139, 95), (328, 95), (272, 300)):
        if f"-> sect{tgt}" not in tables.get(sid, ""):
            errors.append(f"sect{sid} divert {tgt} missing (no-divert rule)")
    if "-> combat_temp(" not in tables.get(48, ""):
        errors.append("sect48 combat call missing (result knot, P1 code held)")
    # Sect236 wielding-class leg untouched at P9 (P10 formal gate audit).
    k236 = tables.get(236, "")
    if MARKER in k236 or "b16_bow_held" in k236 or "-> sect308" not in k236 or "-> sect131" not in k236:
        errors.append("sect236 wielding leg want untouched at P9 (no fire/spend semantics)")
    # Sect329 take gap asserted as coded state at P9 (no bow gain coded,
    # no marker). P10 coded the takes: accept either the uncoded gap
    # state (fresh pipeline before enrich_p10) or the post-P10 coded
    # state (standalone rerun) -- cross-phase maintenance precedent
    # (enrich_p2 sect106 maintenance at P9); enrich_p9's own ink output
    # is unchanged either way.
    k329 = tables.get(329, "")
    if "// P10:" in k329:
        if "b16_arrows" not in k329 or "b16_offer_bow" not in k329 or MARKER in k329 or "-> sect163" not in k329:
            errors.append("sect329 post-P10 coded state drifted (want coded takes + ->163 kept; see p10-takes log)")
    elif "b16_arrows" in k329 or "b16_offer_bow" in k329 or MARKER in k329 or "-> sect163" not in k329:
        errors.append("sect329 take-gap state drifted (want uncoded P2 gap, asserted; see p9-take log)")
    # Quiver cap6 at every coded take knot; quiver set on take; no cap10 remnant.
    for sid in TAKE_CODED:
        k = tables.get(sid, "")
        if "6 - b16_arrows" not in k or "{ b16_arrows < 6 }" not in k:
            errors.append(f"sect{sid} arrows cap6 coding missing")
        if "10 - b16_arrows" in k or "b16_arrows < 10" in k:
            errors.append(f"sect{sid} cap10 arrow remnant (want cap6)")
        if "~ b16_has_quiver = 1" not in k or "**Took {sp" not in k:
            errors.append(f"sect{sid} arrows take want quiver set + loud actual count")
    rules = read_text(BOOK16 / "rules.ink")
    if "Arrows cap 6" not in rules:
        errors.append("rules.ink quiver cap6 comment missing")
    if rules.count("[Bow (RNT +5)]") != 2 or "[Bow (RNT +3)]" in rules:
        errors.append("rules.ink Bow picker label want RNT +5 x2, no +3 bow label")
    if rules.count("b16_arrows = 6") != 2:
        errors.append(f"rules.ink wizard arrows=6 grants want 2, got {rules.count('b16_arrows = 6')}")
    if len(re.findall(r"b16_has_quiver = 1\s*\n\s*~ b16_arrows = 6", rules)) != 2:
        errors.append("rules.ink wizard quiver+arrows=6 grants want paired x2 (invariant)")
    # Silver Bow sync (already coded at WIZ; verified at P9, no change).
    if rules.count("~ return LIST_COUNT(weapons) + b16_has_bow + b16_has_silver_bow") != 2:
        errors.append("rules.ink weapons_total/wiz_total silver sync want identical formula x2")
    if rules.count("[Swap Silver Bow.]") != 0:
        errors.append(f"rules.ink Swap Silver Bow legs want 0 (B16 as-coded deviation from B15 x2), got {rules.count('[Swap Silver Bow.]')}")
    hb = rules[rules.find("=== function b16_bow_held() ==="):rules.find("=== function b16_use_arrow() ===")]
    if "b16_has_silver_bow == 1" not in hb:
        errors.append("rules.ink b16_bow_held silver-bow term missing")
    if rules.count("VAR b16_has_silver_bow = 0") != 1:
        errors.append("rules.ink b16_has_silver_bow VAR want exactly 1 declaration")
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
        if f"-> sect{tgt}" not in k or "(Danger!)" not in k or "b16_bow_held" in k:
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
    print(f"p9: bow census43 fire-source={len(FIRE_SOURCE)} erase-target={len(ERASE_TARGET)} "
          f"special={len(SPECIAL_TARGET)} take-coded={len(TAKE_CODED)} take-gap={len(TAKE_GAP)} "
          f"result={len(RESULT_SECTS)} fp={len(FP_SECTS)}")
    print(f"p9: fire legs gated={len(FIRE_LEGS)} (BOW1=14 BOW3=0 BOW2=0) "
          f"loud spend prints new7 + sect183 standardised (sect330 pick-spend held)")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p9: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
