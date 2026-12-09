#!/usr/bin/env python3
"""P9 review (Bow strict/label/loud audit) for Book 14 (idempotent).

Fixes P1/P2/WIZ deferred bow strictness (source-proven, fuzz-safe via open
fallbacks / 0-safe consumes), B13-P9 pattern re-derived for B14 numbers.
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid body prose (choice lines + divert targets + markers).

Bow census: signal bow=53 sects (word-boundary bow/bows/arrow/arrows/
quiver on raw maintext; draft-knot labels show 45 because 8 raw Bow
legs collapsed to generic Use-it labels at sects106/111/139/146/215/
226/258/293, all included below), disjoint, union asserted:
- FIRE_SOURCE 14 knots (16 legs): 11,23,46,50,106,111,139,146,215,226,
  243,258,293,320.
- ERASE_TARGET 9 knots: 62,73,99,159,199,227,245,335,345 (1 arrow each,
  0-safe entry erase, loud; sole/gated inbound asserted below).
- TAKE 1: 20 (Quiver take + 4 Arrows cap6, P2-coded; R1 quiver-free take sets quiver).
- RESULT 16: 17,34,91,94,102,125,131,135,143,158,221,231,251,305,334,346
  (shot results + arrow-replace retrieves 94/125 + bow-transfer 346;
  no erase here, no double-deduct).
- FP 13: 1,2,36,71,84,147,203,236,248,269,275,283,316 (enemy bows/arrows,
  ship-prow sect1, bow-legged sect84; no player bow transaction).
Bow strict held+quiver+arrow (equipmnt rule: Quiver + at least 1 Arrow,
erase 1 per Bow use; raw leg condition in every case is Bow possession,
no at-least-two-Arrows source leg exists in B14, so all 16 legs BOW1,
BOW2 count 0):
- Generic Use-it Bow legs relabelled Fire your Bow. at 23/50/106/111/
  139/146/215/226/258/293/320; fallback/divert siblings kept open in
  every case except sect11 (below). Aim labels kept at 46 (shell/head)
  and condition labels kept at 11.
- Sect11: both legs gated BOW1 (227 leg conjunct with its P2
  MagiMagic+Guardian condition). No sect-specific arrow deduction is
  stated at sects11/227 (contrast fn13 at sect243); the spend coded at
  P9 is the generic 1-per-use erase at the 73/227 entries, identical to
  the other RNT shots 335/345. No fallback leg exists at sect11, but
  sole inbound is the BOW1-gated 46 aim leg, whose sole inbound is the
  BOW1-gated 293 leg, with no spend between, so arrows>=1 is guaranteed
  on legit arrival (B13 sect187 precedent, asserted by inbound sets).
  Sect46 shoulder leg ->125 stays open (arrow replaced there, no spend).
- Sect243 fn13 Flameshaft leg normalised from arrows>0 to canonical
  held+quiver+>=1 (P2 condition + strict terms); its P2-coded spend
  (-1 in choice body, loud) is kept exactly. Arrival at 243 via gated
  139/258 legs spends nothing at entry: KaiAlchemy leg ->346 and
  fallback ->94 fire no arrow, so no double charge vs sect11->227.
Arrow erases added at ERASE_TARGET entries only (0-safe b14_use_arrow,
loud): 62 (before P1 combat), 199 (before P2 Bow loss), 73/99/159/227/
245/335/345 (after curing tick). Aim hubs 46/11 get no erase (spend at
their shot targets), result/FP/take knots get none.
GWM-Bow +5 kept exactly as P1-logged (B14 number vs B13 +3): auto-mod
+5 at RNT knots 73/227/335/345 gated on b14_gwm_bow(), thresholds and
targets preserved; held-Bow requirement is enforced by the gated source
legs plus the 0-safe entry erase (requires b14_bow_held()). Picker
labels in rules.ink verified [Bow (RNT +5)] x2, no +3 bow label (B13
P9 picker correction analogue; B14 number already correct).
Silver Bow of Duadon: frontmatter-only in B14 (gamerulz carry-over list;
sect114 hit is Silver Bowl false positive; 0 in-sect offers/swaps), so
no narrative offer_silver_bow helper is added. P9 rules sync instead:
b14_bow_held() reads bow-or-silver-bow, b14_weapons_total() counts the
Silver Bow (formula now identical to b14_wiz_weapons_total), and
Swap Silver Bow legs added to b14_offer_weapon/b14_offer_bow (B13
pattern). Silver-only shooters satisfy all fire gates and spend arrows;
P2 Bow-loss code at 102/199 clears only the plain Bow, so a silver-only
shooter retains the Silver Bow after those losses (logged, P10-owned).
Quiver cap6 verified everywhere: sect20 take clamps 6 - arrows, wizard
grants set exactly 6 (x2 in rules), VAR comment cap 6. Invariant
arrows>=1 implies quiver==1: sole in-sect arrow grant (sect20) sets
quiver on take when missing (R1 quiver-free gate), wizard paths set
quiver+arrows together or neither (census-proven, logged).
Loud audit (bow scope): 9 new fired-arrow prints at erase targets + 1
kept fn13 spend print at 243; takes already loud at P2 (Took Quiver /
Took {n} Arrows actual count at sect20, Bow take/swap prints in rules).
Danger 85->153 + 328->15 and notice 239 preserved (P5); no bow-gated
leg targets a pure-death terminal (153/15 absent from fire targets).
Discipline legs beside bow legs (226->81/307, 243->346, election legs)
stay open for the P10 formal gate audit; only bow conditions coded here.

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
BOOK14 = HERE.parent
FULL = BOOK14 / "build" / "full"
CHUNKS = book_paths(BOOK14).chunks

MARKER = "// P9:"

BOW1 = "{b14_bow_held() == 1 and b14_has_quiver == 1 and b14_arrows >= 1}"

# Bow census (signal bow=53 raw; disjoint sets, union asserted in main).
BOW53 = [1, 2, 11, 17, 20, 23, 34, 36, 46, 50, 62, 71, 73, 84, 91, 94, 99,
         102, 106, 111, 125, 131, 135, 139, 143, 146, 147, 158, 159, 199,
         203, 215, 221, 226, 227, 231, 236, 243, 245, 248, 251, 258, 269,
         275, 283, 293, 305, 316, 320, 334, 335, 345, 346]
FIRE_SOURCE = [11, 23, 46, 50, 106, 111, 139, 146, 215, 226, 243, 258, 293, 320]
ERASE_TARGET = [62, 73, 99, 159, 199, 227, 245, 335, 345]
TAKE_SECTS = [20]
RESULT_SECTS = [17, 34, 91, 94, 102, 125, 131, 135, 143, 158, 221, 231, 251,
                305, 334, 346]
FP_SECTS = [1, 2, 36, 71, 84, 147, 203, 236, 248, 269, 275, 283, 316]

# Fire legs gated at P9: (source sid, target). All BOW1 (no BOW2 source leg).
FIRE_LEGS = [(11, 73), (11, 227), (23, 245), (46, 11), (46, 345), (50, 245),
             (106, 62), (111, 159), (139, 243), (146, 335), (215, 99),
             (226, 199), (243, 52), (258, 243), (293, 46), (320, 245)]

# Sole/gated inbound sets for erase targets + aim chain (graph scan).
EXPECTED_INBOUND = {62: [106], 73: [11], 99: [215], 159: [111], 199: [226],
                    227: [11], 245: [23, 50, 320], 335: [146], 345: [46],
                    46: [293], 11: [46], 243: [139, 258]}

DANGER = {85: 153, 328: 15}


def erase_block(sid, note):
    return ("// P9: arrow erase entry (%s; 0-safe)\n" % note
            + "~ temp fired%d = b14_use_arrow()\n" % sid
            + "{ fired%d == 1:\n" % sid
            + "    **Fired 1 Arrow. Arrows: {b14_arrows}.**\n"
            + "}\n")


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    # Generic Use-it Bow legs -> Fire your Bow. (all BOW1).
    generic = [
        (23, 245, "Bow strict held+quiver+arrow; election legs + fallback 338 open"),
        (50, 245, "Bow strict held+quiver+arrow; election legs + fallback 338 open"),
        (106, 62, "Bow strict held+quiver+arrow; fallback 263 open"),
        (111, 159, "Bow strict held+quiver+arrow; fallback 25 open"),
        (139, 243, "Bow strict held+quiver+arrow; fallback 192 open; no entry spend at 243"),
        (146, 335, "Bow strict held+quiver+arrow; fallback 89 open"),
        (215, 99, "Bow strict held+quiver+arrow; fallback 286 open"),
        (226, 199, "Bow strict held+quiver+arrow; discipline legs 81/307 + fallback 214 open (P10)"),
        (258, 243, "Bow strict held+quiver+arrow; fallback 192 open; no entry spend at 243"),
        (293, 46, "Bow strict held+quiver+arrow; fallback 173 open; aim hub 46, spend downstream"),
        (320, 245, "Bow strict held+quiver+arrow; election leg + fallback 338 open"),
    ]
    for sid, tgt, note in generic:
        old = "+ [Use it.] **Use it.** -> sect%d" % tgt
        new = ("// P9: %s\n" % note
               + "+ %s [Fire your Bow.] **Fire your Bow.** -> sect%d" % (BOW1, tgt))
        add(sid, ("str", old, new))
    # Sect46 aim legs (labels kept); shoulder leg ->125 stays open.
    add(46, ("str",
             "+ [Aim your Arrow at the creature's shell.] **Aim your Arrow at the creature's shell.** -> sect11",
             "// P9: Bow strict aim legs held+quiver+arrow; shoulder leg 125 open; spend at 73/227/345 entries\n"
             "+ %s [Aim your Arrow at the creature's shell.] **Aim your Arrow at the creature's shell.** -> sect11" % BOW1))
    add(46, ("str",
             "+ [Aim at its head.] **Aim at its head.** -> sect345",
             "+ %s [Aim at its head.] **Aim at its head.** -> sect345" % BOW1))
    # Sect11: both legs gated BOW1 (227 conjunct with P2 MagiMagic+Guardian).
    add(11, ("str",
             "+ {b14_has_gm(MagiMagic) == 1 and b14_is_guardian() == 1} [Magi-magic and have reached the rank of Kai Grand Guardian.] **Magi-magic and have reached the rank of Kai Grand Guardian.** -> sect227",
             "// P9: Bow strict both legs (sole inbound gated 46 aim, no spend between); spend at 73/227 entries\n"
             "+ {b14_has_gm(MagiMagic) == 1 and b14_is_guardian() == 1 and b14_bow_held() == 1 and b14_has_quiver == 1 and b14_arrows >= 1} [Magi-magic and have reached the rank of Kai Grand Guardian.] **Magi-magic and have reached the rank of Kai Grand Guardian.** -> sect227"))
    add(11, ("str",
             "+ [Do not possess this skill or have not yet reached this Kai rank.] **Do not possess this skill or have not yet reached this Kai rank.** -> sect73",
             "+ %s [Fire your Bow.] **Fire your Bow.** -> sect73" % BOW1))
    # Sect243 fn13 leg: normalise arrows>0 to canonical strict terms; P2 spend body kept.
    add(243, ("str",
              "+ { b14_has_gm(MagiMagic) == 1 and b14_is_guardian() == 1 and b14_arrows > 0 } [Use Flameshaft as Magi-magic Guardian.] **Use Flameshaft as Magi-magic Guardian.**",
              "// P9: Bow strict fn13 leg normalised (P2 spend kept: -1 in body, loud); KaiAlchemy leg 346 + fallback 94 open\n"
              "+ {b14_has_gm(MagiMagic) == 1 and b14_is_guardian() == 1 and b14_bow_held() == 1 and b14_has_quiver == 1 and b14_arrows >= 1} [Use Flameshaft as Magi-magic Guardian.] **Use Flameshaft as Magi-magic Guardian.**"))
    # Erases after curing tick at RNT/narrative shot entries.
    for sid, note in ((73, "sole 11 BOW1 inbound, plain shot"),
                      (99, "sole 215 Fire inbound"),
                      (159, "sole 111 Fire inbound; before P2 takes"),
                      (227, "sole 11 BOW1 inbound, Flameshaft shot (generic erase rule)"),
                      (245, "sole 23/50/320 Fire inbound"),
                      (335, "sole 146 Fire inbound"),
                      (345, "sole 46 aim inbound")):
        add(sid, ("str", "~ b14_curing_tick(0)\n",
                  "~ b14_curing_tick(0)\n" + erase_block(sid, note)))
    # 62: before P1 combat code. 199: before P2 Bow-loss code.
    add(62, ("str",
             "// P1: Somm power doubled +16 total: temp +8 extra whole if Somm (win->276)\n",
             erase_block(62, "sole 106 Fire inbound; before P1 combat")
             + "// P1: Somm power doubled +16 total: temp +8 extra whole if Somm (win->276)\n"))
    add(199, ("str",
              "// P2: Bow lost if held before combat sect (had-guarded; arrow pulp is P9 bow-strict)\n",
              erase_block(199, "sole 226 Fire inbound; before P2 Bow loss")
              + "// P2: Bow lost if held before combat sect (had-guarded; arrow pulp is P9 bow-strict)\n"))
    return patches


PATCHES = build_patches()


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P9 marker (bug)",
                              draft_hint="run draft.py --book 14 first")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # Bow census partition asserted complete + disjoint (53 raw).
    census = FIRE_SOURCE + ERASE_TARGET + TAKE_SECTS + RESULT_SECTS + FP_SECTS
    if sorted(census) != BOW53 or len(census) != len(set(census)):
        errors.append("bow census partition != signal53 (bug)")
    for sid in BOW53:
        if sid not in tables:
            errors.append(f"sect{sid} bow-census knot missing")
    # Sole/gated inbound graph invariants (erase targets + aim chain).
    inbound = {}
    for sid, k in tables.items():
        for m in re.finditer(r"-> sect(\d+)", k):
            inbound.setdefault(int(m.group(1)), set()).add(sid)
    for tgt, want in sorted(EXPECTED_INBOUND.items()):
        if sorted(inbound.get(tgt, ())) != want:
            errors.append(f"sect{tgt} inbound want {want}, got {sorted(inbound.get(tgt, ())) }")
    # Bow strict verify (gate terms + divert preserved, all BOW1).
    for sid, tgt in FIRE_LEGS:
        k = tables.get(sid, "")
        if ("b14_bow_held() == 1" not in k or "b14_has_quiver == 1" not in k
                or "b14_arrows >= 1" not in k):
            errors.append(f"sect{sid} Bow strict gate missing (->sect{tgt})")
        if f"-> sect{tgt}" not in k:
            errors.append(f"sect{sid} divert {tgt} missing (no-divert rule)")
    for sid in FIRE_SOURCE:
        if "b14_arrows >= 2" in tables.get(sid, ""):
            errors.append(f"sect{sid} unexpected BOW2 gate (B14 has no >=2 source leg)")
    # Fire verb labels on the eleven generic Use-it bow legs.
    for sid, tgt in ((23, 245), (50, 245), (106, 62), (111, 159), (139, 243),
                     (146, 335), (215, 99), (226, 199), (258, 243), (293, 46),
                     (320, 245)):
        k = tables.get(sid, "")
        if "[Fire your Bow.]" not in k:
            errors.append(f"sect{sid} Fire verb label missing")
        if f"[Use it.] **Use it.** -> sect{tgt}" in k:
            errors.append(f"sect{sid} generic Use-it bow leg remains unlabelled")
    if "-> sect81" not in tables.get(226, "") or "-> sect307" not in tables.get(226, ""):
        errors.append("sect226 discipline legs 81/307 missing (P10-owned, keep open)")
    # Sect46 shoulder leg stays open (no gate on that line).
    for ln in tables.get(46, "").splitlines():
        if "-> sect125" in ln and "b14_bow_held" in ln:
            errors.append("sect46 shoulder leg gated (want open, arrow replaced at 125)")
    if BOW1 not in tables.get(106, ""):
        errors.append("sect106 canonical gate fragment missing")
    # Arrow erases (0-safe + loud) at fire targets; counts exact.
    for sid in ERASE_TARGET:
        k = tables.get(sid, "")
        if k.count("b14_use_arrow()") != 1 or "Fired 1 Arrow. Arrows:" not in k or f"fired{sid} =" not in k:
            errors.append(f"sect{sid} arrow erase want 1x fired{sid} 0-safe loud")
    # No erase at aim/result/FP/take knots (no double-deduct).
    for sid in [11, 23, 46, 50, 106, 111, 139, 146, 215, 226, 258, 293, 320] + RESULT_SECTS + FP_SECTS + TAKE_SECTS:
        if "b14_use_arrow()" in tables.get(sid, ""):
            errors.append(f"sect{sid} unexpected arrow erase (aim/result/FP/take knot)")
    # Sect243: no entry erase; P2 fn13 body spend kept exactly once.
    k243 = tables.get(243, "")
    if "b14_use_arrow()" in k243 or k243.count("~ b14_arrows = b14_arrows - 1") != 1:
        errors.append("sect243 fn13 spend want P2 body -1 x1 only (no double charge)")
    if "**Used 1 Arrow (Flameshaft). Arrows:" not in k243:
        errors.append("sect243 fn13 loud spend print missing")
    # 199 erase before Bow loss; 62 erase before combat call.
    k199 = tables.get(199, "")
    if not (0 <= k199.find("fired199 =") < k199.find("had199 =")):
        errors.append("sect199 arrow erase not before Bow-loss code")
    k62 = tables.get(62, "")
    if not (0 <= k62.find("fired62 =") < k62.find("combat_temp")):
        errors.append("sect62 arrow erase not before combat call")
    # GWM-Bow +5 preserved at the four RNT shot sects (auto-mod, B14 number).
    for sid, thr, tgts in ((73, "roll <= 8", (251, 231)),
                           (227, "roll <= 6", (91, 158)),
                           (335, "roll <= 11", (102, 221, 34)),
                           (345, "roll <= 6", (17, 305))):
        k = tables.get(sid, "")
        if "b14_gwm_bow() == 1 and fired" + str(sid) + " == 1" not in k or "~ roll = roll + 5" not in k or thr not in k:
            errors.append(f"sect{sid} GWM-Bow+5 trigger/threshold missing")
        for t in tgts:
            if f"-> sect{t}" not in k:
                errors.append(f"sect{sid} RNT divert {t} missing (no-divert rule)")
    # Result-knot diverts preserved.
    for sid, tgt in ((102, 247), (221, 247), (34, 247), (158, 150), (143, 188),
                     (346, 52), (94, 223), (17, 333), (91, 333), (251, 333),
                     (231, 333), (305, 333), (125, 333)):
        if f"-> sect{tgt}" not in tables.get(sid, ""):
            errors.append(f"sect{sid} divert {tgt} missing (no-divert rule)")
    # Quiver cap6 at the sole in-sect take; no cap10 arrow remnant.
    k20 = tables.get(20, "")
    if "6 - b14_arrows" not in k20 or "> 6:" not in k20:
        errors.append("sect20 arrows cap6 coding missing")
    if "10 - b14_arrows" in k20 or "b14_arrows < 10" in k20:
        errors.append("sect20 cap10 arrow remnant (want cap6)")
    if "{ b14_arrows < 6 }" not in k20 or "~ b14_has_quiver = 1" not in k20 or "**Took {sp20} Arrows. Arrows:" not in k20:
        errors.append("sect20 arrows take want R1 quiver-free gate + quiver set + loud actual count")
    rules = read_text(BOOK14 / "rules.ink")
    if "Arrows cap 6" not in rules:
        errors.append("rules.ink quiver cap6 comment missing")
    if rules.count("[Bow (RNT +5)]") != 2 or "[Bow (RNT +3)]" in rules:
        errors.append("rules.ink Bow picker label want RNT +5 x2, no +3 bow label")
    if rules.count("b14_arrows = 6") != 2:
        errors.append(f"rules.ink wizard arrows=6 grants want 2, got {rules.count('b14_arrows = 6')}")
    # Silver Bow sync (P9 rules fixes): bow_held + totals + offer swaps x2.
    if rules.count("~ return LIST_COUNT(weapons) + b14_has_bow + b14_has_silver_bow") != 2:
        errors.append("rules.ink weapons_total/wiz_total silver sync want identical formula x2")
    if rules.count("[Swap Silver Bow.]") != 2:
        errors.append(f"rules.ink Swap Silver Bow legs want 2, got {rules.count('[Swap Silver Bow.]')}")
    hb = rules[rules.find("=== function b14_bow_held() ==="):rules.find("=== function b14_use_arrow() ===")]
    if "b14_has_silver_bow == 1" not in hb:
        errors.append("rules.ink b14_bow_held silver-bow term missing")
    if rules.count("VAR b14_has_silver_bow = 0") != 1:
        errors.append("rules.ink b14_has_silver_bow VAR want exactly 1 declaration")
    # Danger preserved; no bow-gated leg targets a pure-death terminal.
    for sid, tgt in sorted(DANGER.items()):
        k = tables.get(sid, "")
        if f"-> sect{tgt}" not in k or "(Danger!)" not in k:
            errors.append(f"sect{sid} danger leg {tgt} missing (P9 must preserve)")
    for sid, tgt in FIRE_LEGS:
        if tgt in (153, 15):
            errors.append(f"sect{sid} bow-gated leg targets pure-death sect{tgt} (P10 conflict)")
    if "without the Dagger of Vashna or Helshezag" not in tables.get(239, ""):
        errors.append("sect239 notice text missing (P9 must preserve)")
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
    print(f"p9: bow census53 fire-source={len(FIRE_SOURCE)} erase-target={len(ERASE_TARGET)} "
          f"take={len(TAKE_SECTS)} result={len(RESULT_SECTS)} fp={len(FP_SECTS)}")
    print(f"p9: fire legs gated={len(FIRE_LEGS)} (BOW1={len(FIRE_LEGS)} BOW2=0) "
          f"loud spend prints new9 kept1 fn13")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p9: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
