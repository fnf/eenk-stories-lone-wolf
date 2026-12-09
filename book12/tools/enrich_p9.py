#!/usr/bin/env python3
"""P9 review (Bow strict/label/loud audit) for Book 12 (idempotent).

Fixes P1/P2 deferred bow strictness (source-proven, fuzz-safe via open
fallbacks / 0-safe consumes / 0-divert loud), B11-P9 pattern re-derived.
Section numbers, stat numbers and Ink code templates only. Match
patterns avoid body prose (choice lines + divert targets + markers).

Bow strict held+arrow (ungated Fire choice legs, fallbacks open):
- 18->264, 48->324, 49->107, 103->276, 113->131, 118->231, 146->99,
  163->119, 60->270 (Bow leg), 309->77 (Bow leg): gated
  {b12_bow_held() == 1 and b12_arrows >= 1}; Use-it legs relabelled
  to the Fire verb (18/48/118/146/60/309).
- 12->82/236/135: all three Fire legs gated held+arrow (no source
  fallback leg; reachability invariant: sole inbound 270, sole entry
  to 270 is the now-gated 60 Bow leg, no consume between 60 and 12,
  so arrows>=1 is guaranteed in-engine; erases at targets below).
- 131->259: gated held + arrows>=2 (raw at-least-two-Arrows leg;
  259 entry already fires 2 arrows P2-coded).
- 240->310: already gated held+arrows>0 (P2); normalised to the
  canonical held+arrow>=1 gate + Fire verb label.
Bow held-only (aim/attempt legs, fallbacks open, no erase):
- 315->103 (aim hub), 327->49 (attempt leg; fire gate lives at 49).
Arrow erases added at sole-inbound fire targets (0-safe
b12_use_arrow, loud): 82 (12), 236 (12), 119 (163), 131 (113),
276 (103). Already coded and kept: RNT entry erases 99/107/135/186/
324 (P1) + pre-shots 231/259x2/264/310 + bow-loss 5 (P2).
Aim/draw hubs with no erase (fire consumes downstream):
270, 77, 315, 327.
Forced-RNT leniency kept (0-safe entry erases run regardless):
99/107/135/186 auto + 324 hand RNT targets; 270 disc leg stays
open (plain-disc doctrine, P10), so 186 entry stays 0-safe.
Loud END audit (0 new sids): raw fixed-loss scan reconciles fully
to coded prints - loud18 (9/12/16/42/44/53/67/136/220/226/237/244/13/183/
267/276/288/333) + variable 258 + starve prints at 8 meal sites
(36/137/157/174/271/284 Hunt + 144/338 plain) + RNT cost louds
1/145/172/180. P9 verifies by sweep (fail-loud on any silent
fixed section loss), adds no prints, changes no divert.
END-first order verified clean (no take-first loss sid).
Danger: P5 16 legs verified preserved; no bow leg is a danger leg.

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
BOOK12 = HERE.parent
FULL = BOOK12 / "build" / "full"
CHUNKS = book_paths(BOOK12).chunks

MARKER = "// P9:"

BOW1 = "{b12_bow_held() == 1 and b12_arrows >= 1}"
BOW2 = "{b12_bow_held() == 1 and b12_arrows >= 2}"
HELD = "{b12_bow_held() == 1}"


def erase1(sid, note):
    return ("// P9: arrow erase entry (%s; 0-safe)\n" % note
            + "~ temp fired%d = b12_use_arrow()\n" % sid
            + "{ fired%d == 1:\n" % sid
            + "    **Fired 1 Arrow. Arrows: {b12_arrows}.**\n"
            + "}\n")


def fire_patch(old_line, tgt, cond, label, others):
    return ("str", old_line,
            "// P9: Bow strict held+arrow + Fire verb (%s open)\n" % others
            + "+ " + cond + " [" + label + "] **" + label + "** -> sect%d" % tgt)


PATCHES = {
    12: [("str",
          "+ [Fire at the creature's eye.] **Fire at the creature's eye.** -> sect82",
          "// P9: Bow strict held+arrow (sole inbound via gated 60 Bow leg; no source fallback)\n"
          "+ " + BOW1 + " [Fire at the creature's eye.] **Fire at the creature's eye.** -> sect82"),
         ("str",
          "+ [Fire into the creature's mouth.] **Fire into the creature's mouth.** -> sect236",
          "+ " + BOW1 + " [Fire into the creature's mouth.] **Fire into the creature's mouth.** -> sect236"),
         ("str",
          "+ [Fire at the creature's ear.] **Fire at the creature's ear.** -> sect135",
          "+ " + BOW1 + " [Fire at the creature's ear.] **Fire at the creature's ear.** -> sect135")],
    18: [fire_patch("+ [Use it.] **Use it.** -> sect264", 264, BOW1,
                   "Fire your Bow.", "Do-not leg")],
    48: [fire_patch("+ [Use it.] **Use it.** -> sect324", 324, BOW1,
                   "Fire your Bow.", "Do-not leg")],
    49: [("str",
          "+ [Fire at your feathered attacker.] **Fire at your feathered attacker.** -> sect107",
          "// P9: Bow strict held+arrow (hand-weapon leg open)\n"
          "+ " + BOW1 + " [Fire at your feathered attacker.] **Fire at your feathered attacker.** -> sect107")],
    60: [fire_patch("+ [Use it.] **Use it.** -> sect270", 270, BOW1,
                   "Fire your Bow.", "Somm/hand legs")],
    82: [("str", "~ end_section_healing(0)\n",
          "~ end_section_healing(0)\n" + erase1(82, "sole 12 Fire inbound"))],
    103: [("str",
           "+ [Fire at the snaky limb.] **Fire at the snaky limb.** -> sect276",
           "// P9: Bow strict held+arrow (hold-fire leg open)\n"
           "+ " + BOW1 + " [Fire at the snaky limb.] **Fire at the snaky limb.** -> sect276")],
    113: [("str",
           "+ [Fire at the captain to prevent him from murdering your fellow countrymen.] **Fire at the captain to prevent him from murdering your fellow countrymen.** -> sect131",
           "// P9: Bow strict held+arrow (do-not-have-Bow leg open)\n"
           "+ " + BOW1 + " [Fire at the captain to prevent him from murdering your fellow countrymen.] **Fire at the captain to prevent him from murdering your fellow countrymen.** -> sect131")],
    118: [fire_patch("+ [Use it.] **Use it.** -> sect231", 231, BOW1,
                    "Fire your Bow.", "do-not-have-Bow leg")],
    119: [("str", "~ end_section_healing(0)\n",
           "~ end_section_healing(0)\n" + erase1(119, "sole 163 aim-switch inbound"))],
    131: [("str",
           "+ [Silence these Drakkarim.] **Silence these Drakkarim.** -> sect259",
           "// P9: Bow strict held+arrows>=2 (hand-weapon leg open)\n"
           "+ " + BOW2 + " [Silence these Drakkarim.] **Silence these Drakkarim.** -> sect259"),
          ("str", "~ end_section_healing(0)\n",
           "~ end_section_healing(0)\n" + erase1(131, "sole 113 Fire inbound"))],
    146: [fire_patch("+ [Use it.] **Use it.** -> sect99", 99, BOW1,
                    "Fire your Bow.", "leap leg")],
    163: [("str",
           "+ [Switch targets and aim instead at his head.] **Switch targets and aim instead at his head.** -> sect119",
           "// P9: Bow strict held+arrow (shoulder-Bow leg open)\n"
           "+ " + BOW1 + " [Switch targets and aim instead at his head.] **Switch targets and aim instead at his head.** -> sect119"),
         ("str",
          "+ [Shoulder your Bow and meet his attack with a hand weapon.] **Shoulder your Bow and meet his attack with a hand weapon.** -> sect213",
          "+ [Meet his attack with a hand weapon.] **Meet his attack with a hand weapon.** -> sect213")],
    236: [("str", "~ end_section_healing(0)\n",
           "~ end_section_healing(0)\n" + erase1(236, "sole 12 Fire inbound"))],
    240: [("str",
           "+ {b12_bow_held() == 1 and b12_arrows > 0} [Use it.] **Use it.** -> sect310",
           "// P9: Bow strict normalised held+arrow + Fire verb (92/178 open)\n"
           "+ " + BOW1 + " [Fire your Bow.] **Fire your Bow.** -> sect310")],
    276: [("str",
           "// P1: pre-3 + unarmed R1-2 + wound+1 unless Nexus+Archmaster (win->343)\n",
           erase1(276, "sole 103 Fire inbound")
           + "// P1: pre-3 + unarmed R1-2 + wound+1 unless Nexus+Archmaster (win->343)\n")],
    309: [fire_patch("+ [Use it.] **Use it.** -> sect77", 77, BOW1,
                    "Fire your Bow.", "Somm/hand legs")],
    315: [("str",
           "+ [Take aim at the crevasse.] **Take aim at the crevasse.** -> sect103",
           "// P9: Bow aim held-only (226/206 open; fire gate at 103)\n"
           "+ " + HELD + " [Take aim at the crevasse.] **Take aim at the crevasse.** -> sect103")],
    327: [("str",
           "+ [Attempt to defend yourself with a Bow.] **Attempt to defend yourself with a Bow.** -> sect49",
           "// P9: Bow attempt held-only (207/337 open; fire gate at 49)\n"
           "+ " + HELD + " [Attempt to defend yourself with a Bow.] **Attempt to defend yourself with a Bow.** -> sect49")],
}

LOUD_FIXED = {9: 3, 12: 2, 16: 3, 42: 4, 44: 6, 53: 3, 67: 3, 136: 4,
              220: 2, 226: 3, 237: 1, 244: 4, 267: 8, 276: 3, 288: 2, 333: 4, 13: 5, 183: 4}
DANGER = [(25, 208), (54, 40), (56, 208), (120, 38), (121, 331), (141, 40),
          (176, 208), (176, 340), (190, 208), (193, 208), (210, 345),
          (233, 73), (252, 132), (306, 3), (320, 19), (344, 277)]


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P9 marker (bug)",
                              draft_hint="run draft.py --book 12 first")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # Bow strict verify (gate + divert preserved, 0-divert rule).
    strict = [(18, 264), (48, 324), (49, 107), (103, 276), (113, 131),
              (118, 231), (146, 99), (163, 119), (60, 270), (309, 77),
              (240, 310), (12, 82), (12, 236), (12, 135)]
    for sid, tgt in strict:
        k = tables.get(sid, "")
        if "b12_bow_held() == 1 and b12_arrows >= 1" not in k:
            errors.append(f"sect{sid} Bow strict held+arrow missing (->sect{tgt})")
        if f"-> sect{tgt}" not in k:
            errors.append(f"sect{sid} divert {tgt} missing (no-divert rule)")
    if "b12_bow_held() == 1 and b12_arrows >= 2" not in tables.get(131, ""):
        errors.append("sect131 arrows>=2 gate missing")
    if "-> sect259" not in tables.get(131, ""):
        errors.append("sect131 divert 259 missing (no-divert rule)")
    for sid, tgt in ((315, 103), (327, 49)):
        k = tables.get(sid, "")
        if "+ {b12_bow_held() == 1} [" not in k:
            errors.append(f"sect{sid} Bow held-only gate missing (->sect{tgt})")
        if f"-> sect{tgt}" not in k:
            errors.append(f"sect{sid} divert {tgt} missing (no-divert rule)")
    for sid in (18, 48, 118, 146, 60, 309, 240):
        k = tables.get(sid, "")
        if "[Fire your Bow.]" not in k:
            errors.append(f"sect{sid} Fire verb label missing")
        if "[Use it.]" in k:
            errors.append(f"sect{sid} [Use it.] remains on Bow leg (want Fire verb)")
    # Arrow erases added (0-safe + loud) at sole-inbound targets.
    for sid, tmp in ((82, "fired82"), (236, "fired236"), (119, "fired119"),
                     (131, "fired131"), (276, "fired276")):
        k = tables.get(sid, "")
        if "b12_use_arrow()" not in k or "Fired 1 Arrow. Arrows:" not in k or tmp not in k:
            errors.append(f"sect{sid} arrow erase missing (want {tmp} 0-safe loud)")
    # RNT + pre-shot erases preserved (leniency kept, no double-deduct).
    for sid, tmp in ((99, "fired99"), (107, "fired107"), (135, "fired135"),
                     (186, "fired186"), (324, "fired324"), (231, "fired231"),
                     (264, "fired264"), (310, "fired310"), (5, "fired5")):
        k = tables.get(sid, "")
        if "b12_use_arrow()" not in k or tmp not in k:
            errors.append(f"sect{sid} P1/P2 arrow erase missing (P9 must preserve)")
    if tables.get(259, "").count("b12_use_arrow()") != 2:
        errors.append("sect259 arrow erases !=2 (P9 must preserve P2 x2)")
    # Aim/draw hubs: no erase (fire consumes downstream).
    for sid in (270, 77, 315, 327):
        if "b12_use_arrow()" in tables.get(sid, ""):
            errors.append(f"sect{sid} unexpected arrow erase (aim/draw hub)")
    # Loud END verify: fixed16 + variable 258 + starve 8 + RNT cost 4.
    for sid, n in sorted(LOUD_FIXED.items()):
        if "Lost %d END. (END:" % n not in tables.get(sid, ""):
            errors.append(f"sect{sid} loud Lost {n} END missing")
    if "Lost {loss258} END." not in tables.get(258, ""):
        errors.append("sect258 variable loud missing")
    for sid in (36, 137, 157, 174, 271, 284):
        k = tables.get(sid, "")
        if "b12_require_meal()" not in k or "No Meal: Lost 3 END." not in k:
            errors.append(f"sect{sid} starve loud missing (Hunt sites)")
    for sid in (144, 338):
        k = tables.get(sid, "")
        if "b12_require_meal_plain()" not in k or "No Meal: Lost 3 END." not in k:
            errors.append(f"sect{sid} starve loud missing (plain sites)")
    for sid, frag in ((1, "Lost {roll} END."), (172, "Lost {loss172} END."),
                      (180, "Lost {roll} END."), (145, "Addicted: permanent -4 END.")):
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} RNT cost loud missing ({frag})")
    # Silent-loss sweep: every numeric section loss must be a loud sid.
    allowed = dict(LOUD_FIXED)
    allowed[145] = 4  # lw_end_max-4 + loud Addicted print (P1)
    for sid, k in sorted(tables.items()):
        for m in re.finditer(r"lw_end = lw_end - (\d+)\n", k):
            n = int(m.group(1))
            if allowed.get(sid) != n:
                errors.append(f"sect{sid} silent/unexpected fixed loss -{n} (want loud18/145 only)")
    # END-first: no loss sid has a Take choice before its loss code.
    for sid in list(LOUD_FIXED) + [258]:
        k = tables.get(sid, "")
        lp = k.find("lw_end = lw_end -")
        tp = k.find("[Take")
        if tp >= 0 and 0 <= lp < tp or (tp >= 0 and lp == -1):
            errors.append(f"sect{sid} END-first order wrong")
    # Danger preserved (16 legs, ungated at P9 stage: safe-leg gates are P10).
    for sid, tgt in DANGER:
        k = tables.get(sid, "")
        if f"-> sect{tgt}" not in k or "(Danger!)" not in k:
            errors.append(f"sect{sid} danger leg {tgt} missing (P9 must preserve)")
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
                        errors.append(f"sect{sid} label has digits: {m.group(1)[:60]}")
        if len(labs) != len(set(labs)):
            errors.append(f"sect{sid} duplicate nav labels: {labs}")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p9: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p9: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
