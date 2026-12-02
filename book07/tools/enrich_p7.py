#!/usr/bin/env python3
"""P7 review2 (3-way audit fixes) for Book 7 (idempotent, stdlib only).

Fixes all High/Medium from P7 audits A/B/C (source-proven, fuzz-safe via
open fallbacks). Section numbers, stat numbers and Ink code templates only.
Match patterns avoid prose (Ink code context + divert targets + markers).

A (mechanics):
- 26 WM-sword-only gate (source with-sword; any-WM fixed).
- 27 Jewelled Mace +5 whole-combat via b7_mace_bonus (P2 temp-fold fixed).
- 214 allow Psi-surge (fn9; MB stays immune).
- 233 psychic choice (Psi +4/-2 vs MB +2 free, both double; auto if no Psi).
- 56 quiver cap 6 (equipmnt).
- BoneSword counts as sword (107/66/168/298/287/259 gates + 66 notice).
- Rules: b7_mace_bonus + b7_stashed_spear + Adgana check on evade/timeout/
  trapped (129 resolved-combat; win already, dead excluded).

B (content):
- 14 sids discipline gates (63/113/151/172/242/291/302/342/120/179/141/82/
  162/248; forced/exclusive per source, fallbacks open).
- 179 fallback dual (Have-no Psi-surge or not-Primate).
- 172 Animal+Primate relabel + Whistle verb (34 parity).
- Light noun labels 16/258/348 (short + Have-no fallback 16/348).
- Loud actual-delta generic (33 insertions; 59/104 already loud).

C (pipeline/QA/docs): rules-verify only (docs edited manually, not here).

Requires book07/rules.ink P7 (b7_mace_bonus/b7_stashed_spear/Adgana-check)
before inklecate. Emitted Ink uses {"''} guarded bold (BOLD-COND safe).

Idempotent: knots containing `// P7:` skip explicit ops; loud pass skips
losses already followed by loud. Fails loudly (exit 1) if missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). CHUNKS book-driven from book.json.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK07 = HERE.parent
FULL = BOOK07 / "build" / "full"
CHUNKS = book_paths(BOOK07).chunks
RULES = BOOK07 / "rules.ink"

MARKER = "// P7:"

PATCHES = {
    26: [("str",
          "// P1: cost roll+3 WM-sword-2 (single->151)\n~ temp roll = roll_rnt() + 3\n{ b7_has_disc(Weaponmastery):\n    ~ roll = roll - 2\n}",
          "// P1: cost roll+3 WM-sword-2 (single->151)\n// P7: sword-only gate (WMSword, source with-sword)\n~ temp roll = roll_rnt() + 3\n{ b7_has_disc(Weaponmastery) and b7_wm ? WMSword:\n    ~ roll = roll - 2\n}")],
    27: [("str",
          "// P2: Jewelled Mace +5 (B5 fn import, possession-gated)\n{ b7_has_jewelled_mace == 1:\n    ~ delta27 = delta27 + 5\n}\n-> combat_temp(\"Oudakon\", 20, 29, 0, 0, 0, delta27, 3) ->",
          "// P7: Jewelled Mace +5 whole-combat via b7_mace_bonus (B5-253 footnote, P2 temp-fold fixed)\n{ b7_has_jewelled_mace == 1:\n    ~ b7_mace_bonus = 5\n}\n-> combat_temp(\"Oudakon\", 20, 29, 0, 0, 0, delta27, 3) ->"),
         ("str",
          "// P2: post-combat Psi choice removed (pre-combat gate above)\n-> sect5",
          "// P2: post-combat Psi choice removed (pre-combat gate above)\n// P7: clear mace bonus\n~ b7_mace_bonus = 0\n-> sect5")],
    214: [("str",
           "~ b7_psi_immune = 1\n-> combat(\"Tunnel Door\", 19, 50, 1, 0, 1) ->",
           "// P7: allow Psi-surge (fn9, P1 both-immune fixed; MB stays immune)\n~ b7_psi_immune = 0\n-> combat(\"Tunnel Door\", 19, 50, 1, 0, 1) ->")],
    233: [("str",
           "// P1: psi/MB double-enemy (win->209)\n{ b7_bonus_psi(0) > 0:\n    ~ b7_double_enemy = 1\n}\n-> combat(\"Oudagorg\", 17, 17, 0, 0, 0) ->",
           "// P1: psi/MB double-enemy (win->209)\n// P7: psychic choice (both double; Psi +4/-2 vs MB +2 free; auto if no Psi)\n{ b7_has_disc(PsiSurge) == 1 and lw_end > 6:\n    -> psi233\n}\n{ b7_bonus_psi(0) > 0:\n    ~ b7_double_enemy = 1\n}\n-> cbt233\n- (psi233)\n+ [Use Psi-surge.] **Use Psi-surge.** ->\n    ~ b7_double_enemy = 1\n    ~ b7_psi_immune = 0\n    -> cbt233\n+ [Use Mindblast only.] **Use Mindblast only.** ->\n    ~ b7_double_enemy = 1\n    ~ b7_psi_immune = 1\n    -> cbt233\n- (cbt233)\n// P1: psi/MB double-enemy (win->209)\n-> combat(\"Oudagorg\", 17, 17, 0, 0, 0) ->")],
    56: [("str",
          "    ~ b7_has_quiver = 1\n    ~ b7_arrows = b7_arrows + 4\n    **Took Quiver +4 Arrows. Arrows: {b7_arrows}.**",
          "    ~ b7_has_quiver = 1\n    ~ b7_arrows = b7_arrows + 4\n// P7: quiver cap 6 (equipmnt)\n    { b7_arrows > 6:\n        ~ b7_arrows = 6\n    }\n    **Took Quiver +4 Arrows. Arrows: {b7_arrows}.**"),
         ("str",
          "+ { b7_has_quiver == 1 } [Take 4 Arrows.] **Take 4 Arrows.** ->\n    ~ b7_arrows = b7_arrows + 4\n    **Took 4 Arrows. Arrows: {b7_arrows}.**",
          "+ { b7_has_quiver == 1 } [Take 4 Arrows.] **Take 4 Arrows.** ->\n    ~ b7_arrows = b7_arrows + 4\n// P7: quiver cap 6 (equipmnt)\n    { b7_arrows > 6:\n        ~ b7_arrows = 6\n    }\n    **Took 4 Arrows. Arrows: {b7_arrows}.**")],
    107: [("str",
           "// P2: sword gate 26 (Sword or Sword-Special)\n+ {weapons ? Sword or has_sommerswerd() == 1} [Try to cut your way out of the bubble.]",
           "// P2: sword gate 26 (Sword or Sword-Special)\n// P7: BoneSword counts as sword\n+ {weapons ? Sword or weapons ? BoneSword or has_sommerswerd() == 1} [Try to cut your way out of the bubble.]")],
    66: [("str",
          "// P5: entry notice (!Sword, 0 divert)\n{ weapons ? Sword == 0 and has_sommerswerd() == 0:",
          "// P5: entry notice (!Sword, 0 divert)\n// P7: BoneSword counts as sword\n{ weapons ? Sword == 0 and weapons ? BoneSword == 0 and has_sommerswerd() == 0:"),
         ("str",
          "+ {weapons ? Sword or has_sommerswerd() == 1} [Use Sword.] **Use Sword.** -> sect252",
          "// P7: BoneSword counts as sword\n+ {weapons ? Sword or weapons ? BoneSword or has_sommerswerd() == 1} [Use Sword.] **Use Sword.** -> sect252")],
    168: [("str",
           "+ {weapons ? Sword or weapons ? Spear or has_sommerswerd() == 1} [Use Sword or Spear.]",
           "// P7: BoneSword counts as sword\n+ {weapons ? Sword or weapons ? BoneSword or weapons ? Spear or has_sommerswerd() == 1} [Use Sword or Spear.]")],
    298: [("str",
           "+ {weapons ? Sword or has_sommerswerd() == 1} [Strike out at them (with Sword).]",
           "// P7: BoneSword counts as sword\n+ {weapons ? Sword or weapons ? BoneSword or has_sommerswerd() == 1} [Strike out at them (with Sword).]")],
    287: [("str",
           "+ {weapons ? Sword or has_sommerswerd() == 1} [Cut your way through the bubbles with your sword.]",
           "// P7: BoneSword counts as sword\n+ {weapons ? Sword or weapons ? BoneSword or has_sommerswerd() == 1} [Cut your way through the bubbles with your sword.]")],
    259: [("str",
           "+ {weapons ? Sword or has_sommerswerd() == 1} [Cut a path through them with your sword.]",
           "// P7: BoneSword counts as sword\n+ {weapons ? Sword or weapons ? BoneSword or has_sommerswerd() == 1} [Cut a path through them with your sword.]")],
    63: [("str",
          "+ [The Magnakai Discipline of Invisibility.] **The Magnakai Discipline of Invisibility.** -> sect281\n+ [The Magnakai Discipline of Animal Control.] **The Magnakai Discipline of Animal Control.** -> sect210",
          "// P7: Invis gate 281 + Animal gate 210 (forced 3-way; 178 fallback open)\n+ {b7_has_disc(Invisibility)} [The Magnakai Discipline of Invisibility.] **The Magnakai Discipline of Invisibility.** -> sect281\n+ {b7_has_disc(AnimalControl)} [The Magnakai Discipline of Animal Control.] **The Magnakai Discipline of Animal Control.** -> sect210")],
    113: [("str",
           "+ [The Magnakai Discipline of Curing.] **The Magnakai Discipline of Curing.** -> sect192",
           "// P7: Curing gate 192 (forced 2-way; 247 fallback open)\n+ {b7_has_disc(Curing)} [The Magnakai Discipline of Curing.] **The Magnakai Discipline of Curing.** -> sect192")],
    151: [("str",
           "+ [The Magnakai Discipline of Psi-screen or Divination.] **The Magnakai Discipline of Psi-screen or Divination.** -> sect39",
           "// P7: Psi-screen/Div gate 39 (forced 2-way; 261 fallback open)\n+ {b7_has_disc(PsiScreen) or b7_has_disc(Divination)} [The Magnakai Discipline of Psi-screen or Divination.] **The Magnakai Discipline of Psi-screen or Divination.** -> sect39")],
    172: [("str",
           "+ [The Magnakai Discipline of Invisibility.] **The Magnakai Discipline of Invisibility.** -> sect86\n+ [The Magnakai Discipline of Animal Control.] **The Magnakai Discipline of Animal Control.** -> sect130\n+ [A Silver Whistle.] **A Silver Whistle.** -> sect347",
           "// P7: Invis gate 86 + Animal+Primate gate 130 + Whistle gate 347 (forced 4-way; 233 fallback open; 34 parity)\n+ {b7_has_disc(Invisibility)} [The Magnakai Discipline of Invisibility.] **The Magnakai Discipline of Invisibility.** -> sect86\n+ {b7_has_disc(AnimalControl) and b7_is_primate() == 1} [The Magnakai Discipline of Animal Control and have reached the Kai rank of Primate.] **The Magnakai Discipline of Animal Control and have reached the Kai rank of Primate.** -> sect130\n+ {b7_has_whistle == 1} [Use Silver Whistle.] **Use Silver Whistle.** -> sect347")],
    242: [("str",
           "+ [The Magnakai Discipline of Nexus.] **The Magnakai Discipline of Nexus.** -> sect327",
           "// P7: Nexus gate 327 (forced 2-way; 153 fallback open)\n+ {b7_has_disc(Nexus)} [The Magnakai Discipline of Nexus.] **The Magnakai Discipline of Nexus.** -> sect327")],
    291: [("str",
           "+ [The Magnakai Discipline of Curing.] **The Magnakai Discipline of Curing.** -> sect133",
           "// P7: Curing gate 133 (forced 2-way; 125 fallback open)\n+ {b7_has_disc(Curing)} [The Magnakai Discipline of Curing.] **The Magnakai Discipline of Curing.** -> sect133")],
    302: [("str",
           "+ [The Magnakai Discipline of Psi-screen.] **The Magnakai Discipline of Psi-screen.** -> sect179",
           "// P7: Psi-screen gate 179 (forced 2-way; 53 fallback open)\n+ {b7_has_disc(PsiScreen)} [The Magnakai Discipline of Psi-screen.] **The Magnakai Discipline of Psi-screen.** -> sect179")],
    342: [("str",
           "+ [The Magnakai Discipline of Psi-screen.] **The Magnakai Discipline of Psi-screen.** -> sect217\n+ [The Magnakai Discipline of Animal Control.] **The Magnakai Discipline of Animal Control.** -> sect35",
           "// P7: Psi-screen gate 217 + Animal gate 35 (forced 3-way; 143 fallback open)\n+ {b7_has_disc(PsiScreen)} [The Magnakai Discipline of Psi-screen.] **The Magnakai Discipline of Psi-screen.** -> sect217\n+ {b7_has_disc(AnimalControl)} [The Magnakai Discipline of Animal Control.] **The Magnakai Discipline of Animal Control.** -> sect35")],
    120: [("str",
           "+ [The Magnakai Discipline of Nexus.] **The Magnakai Discipline of Nexus.** -> sect72",
           "// P7: Nexus gate 72 (declinable; 126/204 wishes open)\n+ {b7_has_disc(Nexus)} [The Magnakai Discipline of Nexus.] **The Magnakai Discipline of Nexus.** -> sect72")],
    179: [("str",
           "+ [The Magnakai Discipline of Psi-surge and have also reached the Kai rank of Primate.] **The Magnakai Discipline of Psi-surge and have also reached the Kai rank of Primate.** -> sect134\n+ [Not yet reached the rank of Primate.] **Not yet reached the rank of Primate.** -> sect297",
           "// P7: Psi-surge+Primate gate 134 (forced 2-way; dual fallback open)\n+ {b7_has_disc(PsiSurge) and b7_is_primate() == 1} [The Magnakai Discipline of Psi-surge and have also reached the Kai rank of Primate.] **The Magnakai Discipline of Psi-surge and have also reached the Kai rank of Primate.** -> sect134\n+ [Have no Psi-surge, or not yet Primate.] **Have no Psi-surge, or not yet Primate.** -> sect297")],
    141: [("str",
           "+ [Completed the Lore-circle of the Spirit.] **Completed the Lore-circle of the Spirit.** -> sect25",
           "// P7: Spirit-circle gate 25 (4-disc; 223/308 wishes open)\n+ {b7_has_disc(PsiSurge) and b7_has_disc(PsiScreen) and b7_has_disc(Nexus) and b7_has_disc(Divination)} [Completed the Lore-circle of the Spirit.] **Completed the Lore-circle of the Spirit.** -> sect25")],
    82: [("str",
          "+ [The Magnakai Discipline of Pathsmanship.] **The Magnakai Discipline of Pathsmanship.** -> sect65",
          "// P7: Path gate 65 (declinable; 277/30 wishes open)\n+ {b7_has_disc(Pathsmanship)} [The Magnakai Discipline of Pathsmanship.] **The Magnakai Discipline of Pathsmanship.** -> sect65")],
    162: [("str",
           "+ [The Magnakai Discipline of Pathsmanship or Divination.] **The Magnakai Discipline of Pathsmanship or Divination.** -> sect171",
           "// P7: Path/Div gate 171 (declinable; 29/272 wishes open)\n+ {b7_has_disc(Pathsmanship) or b7_has_disc(Divination)} [The Magnakai Discipline of Pathsmanship or Divination.] **The Magnakai Discipline of Pathsmanship or Divination.** -> sect171")],
    248: [("str",
           "+ [The Magnakai Discipline of Pathsmanship or Divination.] **The Magnakai Discipline of Pathsmanship or Divination.** -> sect171",
           "// P7: Path/Div gate 171 (declinable; 29/272 wishes open)\n+ {b7_has_disc(Pathsmanship) or b7_has_disc(Divination)} [The Magnakai Discipline of Pathsmanship or Divination.] **The Magnakai Discipline of Pathsmanship or Divination.** -> sect171")],
    16: [("str",
          "+ {b7_has_light() == 1} [A Lantern, or a Torch and Tinderbox (Firesphere also serves).] **A Lantern, or a Torch and Tinderbox (Firesphere also serves).** -> sect61\n+ [Do not possess any of these items.] **Do not possess any of these items.** -> sect277",
          "// P7: light noun labels (short + Have-no fallback)\n+ {b7_has_light() == 1} [Use light (Firesphere, Lantern, or Torch).] **Use light (Firesphere, Lantern, or Torch).** -> sect61\n+ [Have no light.] **Have no light.** -> sect277")],
    258: [("str",
           "+ {b7_has_light() == 1} [A Lantern, or a Torch and Tinderbox (Firesphere also serves).] **A Lantern, or a Torch and Tinderbox (Firesphere also serves).** -> sect289",
           "// P7: light noun label (short; dark 277 / retreat 30 open)\n+ {b7_has_light() == 1} [Use light (Firesphere, Lantern, or Torch).] **Use light (Firesphere, Lantern, or Torch).** -> sect289")],
    348: [("str",
           "+ {b7_has_light() == 1} [A Lantern, or a Torch and Tinderbox (Firesphere also serves).] **A Lantern, or a Torch and Tinderbox (Firesphere also serves).** -> sect49\n+ [None of these items.] **None of these items.** -> sect277",
          "// P7: light noun labels (short + Have-no fallback)\n+ {b7_has_light() == 1} [Use light (Firesphere, Lantern, or Torch).] **Use light (Firesphere, Lantern, or Torch).** -> sect49\n+ [Have no light.] **Have no light.** -> sect277")],
}

LOUD_RE = re.compile(r"^(\s*)~ lw_end = lw_end - (\S+)\s*$")
LOUD_HINTS = ("**Lost ", "**Suffocating", "**Scorching", "**You pick", "**Fired")


def loud_pass(errors):
    patched, skipped = [], []
    inserted = 0
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, s, e in spans:
            knot = knots[sid]
            lines = knot.splitlines(keepends=True)
            out = []
            changed = False
            i = 0
            while i < len(lines):
                ln = lines[i]
                out.append(ln)
                m = LOUD_RE.match(ln.rstrip("\n"))
                if m:
                    indent, amt = m.group(1), m.group(2)
                    # look ahead: skip if loud already within next 2 lines
                    nxt = "".join(lines[i + 1:i + 3])
                    if any(h in nxt for h in LOUD_HINTS) or "// P7: loud" in nxt:
                        skipped.append(sid)
                    else:
                        if amt.startswith("{"):
                            amt_disp = amt
                        elif amt.lstrip("-").isdigit():
                            amt_disp = amt
                        else:
                            amt_disp = "{" + amt + "}"
                            if amt.startswith("roll") or amt.startswith("dmg"):
                                amt_disp = "{" + amt + "}"
                            else:
                                amt_disp = amt
                        # amt is bare var (roll/dmg103) or digits
                        if amt in ("roll", "dmg103", "dmg284"):
                            disp = "{" + amt + "}"
                        elif amt.lstrip("-").isdigit():
                            disp = amt
                        else:
                            disp = amt
                        out.append(f"{indent}// P7: loud actual-delta\n")
                        out.append(f'{indent}{{""}}**Lost {disp} END. (END: {{lw_end}})**\n')
                        changed = True
                        inserted += 1
                i += 1
            if changed:
                knots[sid] = "".join(out)
                patched.append(sid)
                dirty = True
        if dirty:
            outt = [head]
            for sid, _s, _e in spans:
                outt.append(knots[sid])
            write_text(p, "".join(outt))
    return patched, skipped, inserted


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P7 marker (bug)",
                              draft_hint="run draft.py --book 07 first")
    if res is None:
        return 1
    patched, skipped = res
    l_patched, l_skipped, l_ins = loud_pass(errors)
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    rules = read_text(RULES) if RULES.exists() else ""
    for need in ["VAR b7_mace_bonus", "VAR b7_stashed_spear",
                 "b7_adgana_check() // P7", "b7_mace_bonus > 0"]:
        if need not in rules:
            errors.append(f"rules.ink missing P7 '{need}'; apply P7 rules patch first")
    # gate verifies (touched sids)
    checks = {
        26: "b7_wm ? WMSword", 27: "b7_mace_bonus = 5", 214: "~ b7_psi_immune = 0",
        233: "- (psi233)", 56: "b7_arrows > 6",
        63: "{b7_has_disc(Invisibility)}", 113: "{b7_has_disc(Curing)}",
        151: "PsiScreen) or b7_has_disc(Divination)", 172: "b7_is_primate() == 1",
        242: "{b7_has_disc(Nexus)}", 291: "{b7_has_disc(Curing)}",
        302: "{b7_has_disc(PsiScreen)}", 342: "-> sect217",
        120: "-> sect72", 179: "Have no Psi-surge", 141: "b7_has_disc(Nexus) and b7_has_disc(Divination)",
        82: "{b7_has_disc(Pathsmanship)}", 162: "-> sect171", 248: "-> sect171",
        16: "Have no light", 258: "Use light (Firesphere", 348: "Have no light",
        107: "BoneSword", 66: "BoneSword", 168: "BoneSword",
        298: "BoneSword", 287: "BoneSword", 259: "BoneSword",
    }
    for sid, frag in checks.items():
        if sid in tables and frag not in tables[sid]:
            errors.append(f"sect{sid} P7 verify missing '{frag}'")
    # 233 single combat call (MC shape)
    if tables.get(233, "").count('combat("Oudagorg"') != 1:
        errors.append("sect233 combat call count != 1 (MC shape)")
    # label length + distinctness (touched sids)
    for sid in sorted(set(patched) | set(PATCHES)):
        txt = tables.get(sid, "")
        if not txt:
            continue
        labs = []
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+ ") and "[" in s and "->" in s:
                mm = re.search(r"\[([^\]]*)\]", s)
                if mm:
                    labs.append(mm.group(1))
                    if len(mm.group(1)) > 85:
                        errors.append(f"sect{sid} label exceeds 85: {mm.group(1)[:60]}...")
                    if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", mm.group(1)):
                        errors.append(f"sect{sid} label has digits: {mm.group(1)[:60]}")
        if len(labs) != len(set(labs)):
            errors.append(f"sect{sid} duplicate nav labels: {labs}")
    # loud verify: every loss followed by loud within 3 lines
    loud_missing = []
    for sid, txt in tables.items():
        lines = txt.splitlines()
        for idx, ln in enumerate(lines):
            if LOUD_RE.match(ln.strip()) or re.match(r"^\s*~ lw_end = lw_end - \S+\s*$", ln):
                nxt = "\n".join(lines[idx + 1:idx + 4])
                if not any(h in nxt for h in LOUD_HINTS):
                    loud_missing.append(sid)
                    break
    if loud_missing:
        errors.append(f"loud missing after loss in: {sorted(set(loud_missing))}")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p7: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p7: loud patched={sorted(set(l_patched))} inserted={l_ins}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p7: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(main())
