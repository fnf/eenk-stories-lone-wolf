#!/usr/bin/env python3
"""P9 review (Bow strict/label/loud audit) for Book 13 (idempotent).

Fixes P1/P2 deferred bow strictness (source-proven, fuzz-safe via open
fallbacks / 0-safe consumes / 0-divert loud), B11/B12-P9 pattern re-derived.
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid body prose (choice lines + divert targets + markers).

Bow census: signal bow=42 sects, all accounted (disjoint, union asserted):
- FIRE_SOURCE 10 knots: 72,96,132,172,184,187,190,210,276,314 (11 legs;
  187 has both fire legs, no source fallback leg there).
- ERASE_TARGET 9 knots: 31,39,43,104,157,176,221,225,303 (43 fires 2;
  104/176/303 are forced-RNT entries, 0-safe leniency kept).
- TAKE 3: 21,227,340 (arrows takes; cap6 verified, see below).
- RESULT 7: 99,167,232,235,250,297,317 (shot results/retrieve; the
  arrow was consumed at the firing/RNT source knot, no erase here).
- FP 13: 29,42,98,145,147,192,220,231,260,278,293,305,326 (enemy
  bows/arrows or signpost/bow-lantern mentions; no player bow txn).
Bow strict held+quiver+arrow (source conditionals + equipmnt Quiver
rule; fallbacks open, 0 diverts changed):
- 72->176, 96->225, 132->221, 172->176, 184->39, 187->31, 187->157,
  190->104, 276->187, 314->39 gated BOW1; 210->43 gated BOW2
  (minimum-two-Arrows source leg). Fire-verb labels on the five
  generic Use-them bow legs (72/132/172/190/276); condition labels
  kept at 96/184/210/314 (they state the coded gate exactly).
- 187 has no source fallback leg: sole inbound is the gated 276 leg
  (asserted below), so bow+quiver+arrow>=1 is guaranteed in-engine
  on legit arrival (B12 sect12 invariant pattern); both 187 fire
  legs gated BOW1, erases at sole-inbound targets 31/157.
Arrow erases added (0-safe b13_use_arrow, loud) at fire targets:
31,39,43x2,104,157,176,221,225,303 (sole-inbound sets asserted;
221 erase runs before the P2 bow-loss code while the Bow is still
held). Aim/result/FP/take knots get no erase (no double-deduct).
Forced-RNT leniency kept: 104/176 entry erases are 0-safe and the
RNT runs regardless; 303 is the forced second shot after the 104
miss chain (167 win), so its entry erase is likewise 0-safe (a
1-arrow player who missed at 104 still gets the forced 303 RNT,
no negative arrows; source gives no conditional at 303).
GWM-Bow +3 kept exactly as P1-logged (sect numbers win over the
frontmatter general +5): 104/176/303 roll+3 gated on
b13_gwm_bow(), thresholds/targets preserved. Picker labels in
rules.ink corrected +5->+3 at P9 (verify below).
Silver Bow of Duadon (Vet Special carry-over): counts as held via
b13_bow_held() (P1 rules design kept), so it satisfies the fire
gates and its shots consume arrows incl. at 221; the P2 bow-loss
at 221 clears only the normal Bow (b13_has_bow), so a silver-only
shooter retains the Silver Bow after 221 (logged divergence,
revisit P10; no permanent-loss ruling invented at P9).
Quiver cap CORRECTED 10->6 at P9: equipmnt states the Quiver
contains six Arrows (B11/B12 cap6 precedent); no source max-10
arrow statement exists. enrich_p2 takes (21/227/340) + rules VAR
comment fixed with the P9 log correction; wizard grants set
exactly 6 (full Quiver) and are unchanged. Verify below asserts
cap6 coding at 21/227/340 and no cap10 arrow remnant in knots.
Invariant: arrows>=1 implies quiver==1 in every reachable state
(all arrow-granting paths set/gate the Quiver), so the quiver
term of the gate never hides a legitimately available shot.
Loud audit: fixed-loss census 34 knots, every coded number
raw-verified at P9 (lose-N sentences); 5 already loud (3/131/185/
243/272 pre-combat prints kept), 29 silent fixed losses get loud
prints added here (LOUD_NEW). Variable loss 52 loud kept; gains
10/199/230 (+3) + 259 (+8) loud kept; starve prints at the 12 GH
meal sects kept; combat-round/dose prints live in rules helpers.
Curing tick +1/section stays silent (B12 parity, 299 sites).
Label audit: numeral labels checked (48 Answer146/26 riddle
numbers match diverts; 96/184/314 one-Arrow labels match BOW1;
210 two-Arrows label matches BOW2 + 2 consumed; Use-it-(2)
suffixes are disambiguators, not stats; Take-Arrows labels are
numeral-free with actual-count prints; potion-dose labels in
rules are numeral-free, prints match coded doses 5/4/2/2/3/1).
Touched-knot labels verified <=85, no Turn-to/Section digits,
distinct. Danger 12/70/268->30 preserved (P5; no bow leg is one).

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
BOOK13 = HERE.parent
FULL = BOOK13 / "build" / "full"
CHUNKS = book_paths(BOOK13).chunks

MARKER = "// P9:"

BOW1 = "{b13_bow_held() == 1 and b13_has_quiver == 1 and b13_arrows >= 1}"
BOW2 = "{b13_bow_held() == 1 and b13_has_quiver == 1 and b13_arrows >= 2}"

# Bow census (signal bow=42; disjoint sets, union asserted in main).
BOW42 = [21, 29, 31, 39, 42, 43, 72, 96, 98, 99, 104, 132, 145, 147, 157,
         167, 172, 176, 184, 187, 190, 192, 210, 220, 221, 225, 227, 231,
         232, 235, 250, 260, 276, 278, 293, 297, 303, 305, 314, 317, 326,
         340]
FIRE_SOURCE = [72, 96, 132, 172, 184, 187, 190, 210, 276, 314]
ERASE_TARGET = [31, 39, 43, 104, 157, 176, 221, 225, 303]
TAKE_SECTS = [21, 227, 340]
RESULT_SECTS = [99, 167, 232, 235, 250, 297, 317]
FP_SECTS = [29, 42, 98, 145, 147, 192, 220, 231, 260, 278, 293, 305, 326]

# Fire legs: (source sid, target, gate, old choice line, new label or None=keep)
FIRE_LEGS = [
    (72, 176, BOW1, "+ [Use them.] **Use them.** -> sect176", "Fire your Bow."),
    (96, 225, BOW1, "+ [A Bow and at least one Arrow.] **A Bow and at least one Arrow.** -> sect225", None),
    (132, 221, BOW1, "+ [Use them.] **Use them.** -> sect221", "Fire your Bow."),
    (172, 176, BOW1, "+ [Use them.] **Use them.** -> sect176", "Fire your Bow."),
    (184, 39, BOW1, "+ [A Bow and at least one Arrow.] **A Bow and at least one Arrow.** -> sect39", None),
    (187, 31, BOW1, "+ [Fire your Bow at the growling dog-like creature.] **Fire your Bow at the growling dog-like creature.** -> sect31", None),
    (187, 157, BOW1, "+ [Fire at the Vazhag instead.] **Fire at the Vazhag instead.** -> sect157", None),
    (190, 104, BOW1, "+ [Use them.] **Use them.** -> sect104", "Fire your Bow."),
    (210, 43, BOW2, "+ [A Bow and a minimum of two Arrows.] **A Bow and a minimum of two Arrows.** -> sect43", None),
    (276, 187, BOW1, "+ [Use them.] **Use them.** -> sect187", "Fire your Bow."),
    (314, 39, BOW1, "+ [A Bow and at least one Arrow.] **A Bow and at least one Arrow.** -> sect39", None),
]

# Sole-inbound sets for erase targets + the 187 hub invariant (graph scan).
EXPECTED_INBOUND = {31: [187], 39: [184, 314], 43: [210], 104: [190],
                    157: [187], 176: [72, 172], 187: [276], 221: [132],
                    225: [96], 303: [167]}

# Fixed END losses: sid -> N. LOUD_NEW get prints added at P9; the
# other five already carry P1 pre-combat loud prints (kept).
LOUD_NEW = {2: 1, 6: 3, 16: 2, 22: 4, 26: 2, 48: 2, 51: 6, 65: 12, 92: 5,
            111: 6, 136: 8, 145: 3, 152: 8, 159: 2, 180: 4, 191: 3,
            211: 3, 217: 5, 231: 5, 264: 2, 267: 2, 269: 5, 293: 2,
            298: 4, 299: 4, 316: 6, 329: 8, 343: 6, 344: 10}
LOUD_KEPT = {3: 2, 131: 6, 185: 2, 243: 4, 272: 5}
LOUD_ALL = dict(LOUD_NEW)
LOUD_ALL.update(LOUD_KEPT)

MEAL_SECTS = [76, 83, 87, 106, 133, 198, 209, 217, 246, 254, 332, 346]
DANGER = {12: 30, 70: 30, 268: 30}


def erase_block(sid, suffix, note):
    tmp = "fired%d%s" % (sid, suffix)
    return ("// P9: arrow erase entry (%s; 0-safe)\n" % note
            + "~ temp %s = b13_use_arrow()\n" % tmp
            + "{ %s == 1:\n" % tmp
            + "    **Fired 1 Arrow. Arrows: {b13_arrows}.**\n"
            + "}\n")


def build_patches():
    patches = {}

    def add(sid, op):
        patches.setdefault(sid, []).append(op)

    seen_knots = set()
    for sid, tgt, gate, old_line, label in FIRE_LEGS:
        if label:
            new_line = "+ %s [%s] **%s** -> sect%d" % (gate, label, label, tgt)
        else:
            lab = old_line.split("[", 1)[1].split("]", 1)[0]
            new_line = "+ %s [%s] **%s** -> sect%d" % (gate, lab, lab, tgt)
        if sid not in seen_knots:
            seen_knots.add(sid)
            note = ("Bow strict held+quiver+arrow; fallbacks open"
                    if gate == BOW1 else
                    "Bow strict held+quiver+arrows>=2; fallback open")
            if sid == 187:
                note = ("Bow strict held+quiver+arrow; sole inbound gated 276, "
                        "no source fallback leg")
            new = "// P9: %s\n%s" % (note, new_line)
        else:
            new = new_line
        add(sid, ("str", old_line, new))
    # Erases at non-combat knots (after the P3 curing tick line).
    for sid, note in ((39, "sole 184/314 Fire inbound"),
                      (104, "forced-RNT entry via gated 190 Fire leg"),
                      (176, "forced-RNT entry via gated 72/172 Fire legs"),
                      (303, "forced second shot via 167 win; sole inbound")):
        add(sid, ("str", "~ b13_curing_tick(0)\n",
                  "~ b13_curing_tick(0)\n" + erase_block(sid, "", note)))
    # 43 fires two Arrows (raw two-Arrows shot via gated 210 leg).
    add(43, ("str", "~ b13_curing_tick(0)\n",
             "~ b13_curing_tick(0)\n"
             + erase_block(43, "a", "sole 210 Fire inbound, shot 1 of 2")
             + erase_block(43, "b", "sole 210 Fire inbound, shot 2 of 2")))
    # Erases before combat at the shot-target combat knots.
    for sid, note in ((31, "sole 187 Fire inbound"),
                      (157, "sole 187 Fire inbound")):
        add(sid, ("str", "~ b13_psi_immune = 1\n",
                  "~ b13_psi_immune = 1\n" + erase_block(sid, "", note)))
    add(225, ("str", "// P1: verified plain (win->142)\n",
              "// P1: verified plain (win->142)\n"
              + erase_block(225, "", "sole 96 Fire inbound")))
    # 221: shot fired, then the Bow is dropped (P2 loss code after).
    add(221, ("str", "// P2: Bow lost if held before P1 combat (had-guarded)\n",
              erase_block(221, "", "sole 132 Fire inbound; before P2 Bow loss")
              + "// P2: Bow lost if held before P1 combat (had-guarded)\n"))
    # Loud prints for the 29 silent fixed losses.
    for sid, n in sorted(LOUD_NEW.items()):
        anch = ("~ lw_end = lw_end - %d\n~ check_death()\n{lw_dead:\n"
                "    -> game_over\n}\n" % n)
        add(sid, ("str", anch,
                  anch + "// P9: loud fixed-loss print (was silent)\n"
                  + "{\"\"}**Lost %d END. (END: {lw_end})**\n" % n))
    return patches


PATCHES = build_patches()


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P9 marker (bug)",
                              draft_hint="run draft.py --book 13 first")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # Bow census partition asserted complete + disjoint.
    census = FIRE_SOURCE + ERASE_TARGET + TAKE_SECTS + RESULT_SECTS + FP_SECTS
    if sorted(census) != BOW42 or len(census) != len(set(census)):
        errors.append("bow census partition != signal42 (bug)")
    for sid in BOW42:
        if sid not in tables:
            errors.append(f"sect{sid} bow-census knot missing")
    # Sole-inbound graph invariants (erase targets + 187 hub).
    inbound = {}
    for sid, k in tables.items():
        for m in re.finditer(r"-> sect(\d+)", k):
            inbound.setdefault(int(m.group(1)), set()).add(sid)
    for tgt, want in sorted(EXPECTED_INBOUND.items()):
        if sorted(inbound.get(tgt, ())) != want:
            errors.append(f"sect{tgt} inbound want {want}, got {sorted(inbound.get(tgt, ())) }")
    # Bow strict verify (gate + divert preserved, 0-divert rule).
    for sid, tgt, gate, _old, _lab in FIRE_LEGS:
        k = tables.get(sid, "")
        need = "arrows >= 2" if gate == BOW2 else "arrows >= 1"
        if "b13_bow_held() == 1" not in k or "b13_has_quiver == 1" not in k or need not in k:
            errors.append(f"sect{sid} Bow strict gate missing (->sect{tgt})")
        if f"-> sect{tgt}" not in k:
            errors.append(f"sect{sid} divert {tgt} missing (no-divert rule)")
    for sid in (72, 132, 172, 190, 276):
        k = tables.get(sid, "")
        if "[Fire your Bow.]" not in k:
            errors.append(f"sect{sid} Fire verb label missing")
        if "[Use them.]" in k:
            errors.append(f"sect{sid} [Use them.] remains on Bow leg (want Fire verb)")
    # Arrow erases (0-safe + loud) at fire targets; counts exact.
    want_erases = {31: ("fired31 =", 1), 39: ("fired39 =", 1),
                   43: ("fired43a =", 2), 104: ("fired104 =", 1),
                   157: ("fired157 =", 1), 176: ("fired176 =", 1),
                   221: ("fired221 =", 1), 225: ("fired225 =", 1),
                   303: ("fired303 =", 1)}
    for sid, (tmp, cnt) in sorted(want_erases.items()):
        k = tables.get(sid, "")
        if k.count("b13_use_arrow()") != cnt or "Fired 1 Arrow. Arrows:" not in k or tmp not in k:
            errors.append(f"sect{sid} arrow erase want {cnt}x {tmp} 0-safe loud")
    # No erase at aim/result/FP/take knots (no double-deduct).
    for sid in [187] + RESULT_SECTS + FP_SECTS + TAKE_SECTS:
        if "b13_use_arrow()" in tables.get(sid, ""):
            errors.append(f"sect{sid} unexpected arrow erase (aim/result/FP/take knot)")
    # 221 erase must run before the P2 bow-loss code.
    k221 = tables.get(221, "")
    if not (0 <= k221.find("fired221 =") < k221.find("had221 =")):
        errors.append("sect221 arrow erase not before Bow-loss code")
    # GWM-Bow +3 preserved at the three RNT fire sects (sect wins).
    for sid, thr, t1, t2 in ((104, "roll <= 5", 167, 235),
                             (176, "roll <= 5", 232, 317),
                             (303, "roll <= 4", 99, 250)):
        k = tables.get(sid, "")
        if "b13_gwm_bow() == 1" not in k or "~ roll = roll + 3" not in k or thr not in k:
            errors.append(f"sect{sid} GWM-Bow+3 trigger/threshold missing")
        if f"-> sect{t1}" not in k or f"-> sect{t2}" not in k:
            errors.append(f"sect{sid} RNT divert {t1}/{t2} missing (no-divert rule)")
    # Result-knot diverts preserved.
    for sid, tgt in ((39, 23), (43, 12), (31, 297), (157, 297), (225, 142)):
        if f"-> sect{tgt}" not in tables.get(sid, ""):
            errors.append(f"sect{sid} divert {tgt} missing (no-divert rule)")
    # Quiver cap6 everywhere (correction of P2 cap10; see docstring).
    for sid in TAKE_SECTS:
        k = tables.get(sid, "")
        if "6 - b13_arrows" not in k or "> 6:" not in k:
            errors.append(f"sect{sid} arrows cap6 coding missing")
        if "10 - b13_arrows" in k or "b13_arrows < 10" in k or "sp%d > 10" % sid in k:
            errors.append(f"sect{sid} cap10 arrow remnant (want cap6)")
    for sid in (227, 340):
        if "b13_arrows < 6" not in tables.get(sid, ""):
            errors.append(f"sect{sid} arrows take gate want <6")
    rules = read_text(BOOK13 / "rules.ink")
    if "arrows cap 6" not in rules:
        errors.append("rules.ink quiver cap6 comment missing")
    if rules.count("[Bow (RNT +3)]") != 2 or "Bow (RNT +5)" in rules:
        errors.append("rules.ink Bow picker label want RNT +3 x2, no +5 label")
    if rules.count("b13_arrows = 6") != 2:
        errors.append(f"rules.ink wizard arrows=6 grants want 2, got {rules.count('b13_arrows = 6')}")
    if BOW1 not in tables.get(72, ""):
        errors.append("sect72 canonical gate fragment missing")
    # Loud verify: all 34 fixed losses loud + variable/gains/starve kept.
    for sid, n in sorted(LOUD_ALL.items()):
        if "**Lost %d END. (END:" % n not in tables.get(sid, ""):
            errors.append(f"sect{sid} loud Lost {n} END missing")
    if "**Lost {roll} END. (END:" not in tables.get(52, ""):
        errors.append("sect52 variable RNT-cost loud missing")
    for sid in (10, 199, 230):
        if "**Restored {lw_end - r3b" not in tables.get(sid, ""):
            errors.append(f"sect{sid} restore+3 loud missing")
    if "**Restored {lw_end - r259b} END." not in tables.get(259, ""):
        errors.append("sect259 restore+8 loud missing")
    for sid in MEAL_SECTS:
        k = tables.get(sid, "")
        if "b13_require_meal()" not in k or "Starved. Lost {b13_last_starve} END." not in k:
            errors.append(f"sect{sid} starve loud missing (GH meal sites)")
    # Silent-loss sweep: every literal fixed loss must be a loud sid.
    for sid, k in sorted(tables.items()):
        for m in re.finditer(r"lw_end = lw_end - (\d+)\n", k):
            n = int(m.group(1))
            if LOUD_ALL.get(sid) != n:
                errors.append(f"sect{sid} silent/unexpected fixed loss -{n} (want loud34 only)")
    # Danger preserved (P5 3 legs; no bow leg is a danger leg).
    for sid, tgt in sorted(DANGER.items()):
        k = tables.get(sid, "")
        if f"-> sect{tgt}" not in k or "(Danger!)" not in k:
            errors.append(f"sect{sid} danger leg {tgt} missing (P9 must preserve)")
    # Numeral-label honesty spot checks (unchanged riddle/condition labels).
    k48 = tables.get(48, "")
    if "[Answer 146.]" not in k48 or "-> sect146" not in k48 or "[Answer 26.]" not in k48 or "-> sect26" not in k48:
        errors.append("sect48 riddle numeral labels/diverts mismatch")
    for sid in (96, 184, 314):
        if "[A Bow and at least one Arrow.]" not in tables.get(sid, ""):
            errors.append(f"sect{sid} one-Arrow condition label missing")
    if "[A Bow and a minimum of two Arrows.]" not in tables.get(210, ""):
        errors.append("sect210 two-Arrows condition label missing")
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
    print(f"p9: bow census42 fire-source={len(FIRE_SOURCE)} erase-target={len(ERASE_TARGET)} "
          f"take={len(TAKE_SECTS)} result={len(RESULT_SECTS)} fp={len(FP_SECTS)}")
    print(f"p9: loud fixed34 (new29 kept5) meal-starve12")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p9: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
