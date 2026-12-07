#!/usr/bin/env python3
"""P20 R5 review fixes for Book 10 (idempotent).

Combat/RNT (10 immune + psychic + 304 + 172 + 286 + 54 + timed + RNT mods):
- 76/113/133/148/168/180/211/252/286/311 psi-immune: Mindblast-only
  (remove invented b10_psi_immune=1; Psi-surge +4 allowed).
- 81/254 psychic mult: remove Sommerswerd double_eloss, add
  b10_psychic_mult x2 (x3 if Spirit) for Mindblast/Psi bonus.
- 304 no-sword: Sommerswerd allowed 1-hand (remove no_sword); enforce
  1-hand via b10_has_1h (Vashna ignored rare) + Shield/Bow banned.
- 172 halve: b10_halve_lloss=1 (halve LW END losses, INT down).
- 286 thresh: eend 65->45 (abort at foe 20 equiv, same divert 20).
- 54 Special-gated unarmed: Sword/MagicSpear only (Vashna ignored);
  no-Special -> force_unarmed (engine -4, Tutelary+WM -2 via +2 gate).
- 41/187/336/349 capped abort (do-not-continue): win_branch 99 ->
  combat_capped N + timeout->slow (41 N3 326/10, 187/336/349 N4 202/234).
- 128 weapon-cond: Dagger/Quarterstaff -3, Axe/Mace +1, else 0 + Hunt+2.
- 108/284 AND (Animal and Hunt +3, was OR).
- 224 Primate: Hunt+Primate+2 (was Hunt-only).

Items/gates (4 gates + arrows + 340 + halve):
- 18 Nexus+Primate/Curing, 206 Path+Tutelary, 248 Psi-surge,
  141 AnimalControl (declinable, fallbacks open).
- 271/296 arrows split: Arrows top-up even if Quiver held.
- 340 Vashna + Quiver arrows clear + paged Lose (LIST + B10 pages <=8)
  + INT halve. 265 INT halve.
- 203 clamp 0 kept (no footnote min1); 28 R1 approx whole kept
  (win_branch+temp needs new engine fn, deferred); missile +3 rejected
  (no WM in raw).

Section numbers, stat numbers and Ink code templates only. No prose.
Idempotent: knots containing `// P20:` skip explicit ops. Fail-loud exit 1.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK10 = HERE.parent
FULL = BOOK10 / "build" / "full"
CHUNKS = book_paths(BOOK10).chunks

MARKER = "// P20:"

# Canon LIST Specials (P2 order) + B10 VAR Specials incl Vashna (P20).
_CANON = ["Map", "Crystal", "Medallion", "WhitePass", "RedPass",
          "Ring", "Statuette", "Orb", "Cloak", "Pendant", "Helmet",
          "Chainmail", "MagicSpear", "Ticket", "Seal", "Shield",
          "OrnateKey", "GlowingCrystal", "Diamond", "BlueDisc",
          "BlueTriangle", "Effigy", "Bracelet", "Firesphere",
          "SilverHelm", "Waistcoat"]
_B10 = [("b10_has_bullwhip", "Bullwhip"),
        ("b10_has_medal", "Medal"),
        ("b10_has_signetring", "Signet Ring"),
        ("b10_has_blackkey", "Black Key"),
        ("b10_has_skeletonkey", "Skeleton Key"),
        ("b10_has_gorodonthorn", "Gorodons Horn"),
        ("b10_has_quiver", "Quiver"),
        ("b10_has_vashna", "Vashna")]


def _paged_340():
    o = []
    o.append("// P20: paged Lose (LIST + B10 pages <=8; Vashna added; Quiver clears arrows)\n")
    o.append("~ temp losable340 = LIST_COUNT(special)\n")
    o.append("{ special ? Sommerswerd:\n")
    o.append("    ~ losable340 = losable340 - 1\n")
    o.append("}\n")
    o.append("~ temp has_b10_340 = 0\n")
    o.append("{ " + " or ".join(v + " == 1" for v, _ in _B10) + ":\n")
    o.append("    ~ has_b10_340 = 1\n")
    o.append("}\n")
    o.append("~ temp has_any_340 = 0\n")
    o.append("{ losable340 > 0 or has_b10_340 == 1:\n")
    o.append("    ~ has_any_340 = 1\n")
    o.append("}\n")
    o.append("- (lose_top340)\n")
    for s in _CANON:
        o.append("+ { special ? " + s + " } [Lose " + s + ".] **Lose " + s + ".**\n")
        o.append("    ~ special -= " + s + "\n")
        o.append("    **Lost " + s + " (Special).**\n")
        o.append("    -> lose_done340\n")
    o.append("+ { has_b10_340 == 1 } [More Special Items.] **More Special Items.** -> lose_b10_340\n")
    o.append("+ { has_any_340 == 0 } [No Special Item.] **No Special Item.**\n")
    o.append("    **No Special Item to lose.**\n")
    o.append("    -> lose_done340\n")
    o.append("- (lose_b10_340)\n")
    for var, label in _B10:
        o.append("+ { " + var + " == 1 } [Lose " + label + ".] **Lose " + label + ".**\n")
        o.append("    ~ " + var + " = 0\n")
        if var == "b10_has_quiver":
            o.append("    ~ b10_arrows = 0\n")
            o.append("    **Lost Quiver (Special). Arrows: 0.**\n")
        else:
            o.append("    **Lost " + label + " (Special).**\n")
        o.append("    -> lose_done340\n")
    o.append("+ [Back.] **Back.** -> lose_top340\n")
    o.append("- (lose_done340)\n")
    return "".join(o)


PATCHES = {
    # Immune 10x: remove psi_immune setter (Mindblast-only).
    76: [("str", "~ b10_psi_immune = 1\n",
          "// P20: Psi-surge allowed (immune Mindblast only, not Psi)\n")],
    113: [("str", "~ b10_psi_immune = 1\n",
           "// P20: Psi-surge allowed (immune Mindblast only, not Psi)\n")],
    133: [("str", "~ b10_psi_immune = 1\n",
           "// P20: Psi-surge allowed (immune Mindblast only, not Psi)\n")],
    148: [("str", "~ b10_psi_immune = 1\n",
           "// P20: Psi-surge allowed (immune Mindblast only, not Psi)\n")],
    168: [("str", "~ b10_psi_immune = 1\n",
           "// P20: Psi-surge allowed (immune Mindblast only, not Psi)\n")],
    180: [("str", "~ b10_psi_immune = 1\n",
           "// P20: Psi-surge allowed (immune Mindblast only, not Psi)\n")],
    211: [("str", "~ b10_psi_immune = 1\n",
           "// P20: Psi-surge allowed (immune Mindblast only, not Psi)\n")],
    252: [("str", "~ b10_psi_immune = 1\n",
           "// P20: Psi-surge allowed (immune Mindblast only, not Psi)\n")],
    286: [("str", "~ b10_psi_immune = 1\n",
           "// P20: Psi-surge allowed (immune Mindblast only, not Psi)\n"),
          ("str", '-> combat("Demonlord Tagazin", 45, 65, 0, 0, 1)',
           '// P20: thresh 65->45 (abort at foe 20 equiv)\n-> combat("Demonlord Tagazin", 45, 45, 0, 0, 1)')],
    311: [("str", "~ b10_psi_immune = 1\n",
           "// P20: Psi-surge allowed (immune Mindblast only, not Psi)\n")],
    # Psychic 81/254: double_eloss -> psychic_mult.
    81: [("str", "~ double_eloss = 1\n",
          "// P20: psychic bonus x2/x3 (double, triple if Spirit; removed Sword double_eloss)\n"
          "~ b10_psychic_mult = 2\n"
          "{ b10_has_spirit() == 1:\n"
          "    ~ b10_psychic_mult = 3\n"
          "}\n")],
    254: [("str", "~ double_eloss = 1\n",
           "// P20: psychic bonus x2/x3 (double, triple if Spirit; removed Sword double_eloss)\n"
           "~ b10_psychic_mult = 2\n"
           "{ b10_has_spirit() == 1:\n"
           "    ~ b10_psychic_mult = 3\n"
           "}\n")],
    # 304: remove no_sword + 1-hand gate.
    304: [("str", "~ b10_no_sword = 1\n",
           "// P20: Sommerswerd allowed 1-hand (removed no_sword); 1-hand gate (Vashna ignored rare)\n"
           "{ b10_has_1h() == 0:\n"
           "    ~ b10_force_unarmed = 1\n"
           "}\n")],
    # 172: halve flag (before combat).
    172: [("regex", r"-> combat\(",
           "// P20: halve LW END losses (Jarel-draws-half)\n"
           "~ b10_halve_lloss = 1\n"
           "-> combat(")],
    # 54: Special-gated unarmed (replace WM-Bow block).
    54: [("str",
          "~ temp delta54 = -3\n"
          "{ b10_has_disc(Weaponmastery) and b10_wm ? WMBow:\n"
          "    ~ delta54 = -2\n"
          "}\n",
          "// P20: -3 + Special-gated unarmed (Sword/MagicSpear; Tutelary+WM -2 via engine; Bow banned noop)\n"
          "~ temp delta54 = -3\n"
          "{ has_sommerswerd() == 0 and special ? MagicSpear == 0:\n"
          "    ~ b10_force_unarmed = 1\n"
          "}\n")],
    # Timed 41/187/336/349 -> capped.
    41: [("str", '-> combat_win_branch("Roark", 18, 20, 0, 99) ->',
          '// P20: capped abort N3 (do-not-continue)\n'
          '-> combat_capped("Roark", 18, 20, 0, 0, 0, 3) ->'),
         ("str",
          '{\n- combat_result == "dead":\n    -> game_over\n}\n'
          '{ b10_win_rounds <= 3:\n    -> sect326\n- else:\n    -> sect10\n}',
          '{\n- combat_result == "dead":\n    -> game_over\n'
          '- combat_result == "timeout":\n    -> sect10\n}\n'
          '-> sect326')],
    187: [("str", '-> combat_win_branch("Taintor Wolf", 27, 49, 0, 99) ->',
           '// P20: capped abort N4 (do-not-continue)\n'
           '-> combat_capped("Taintor Wolf", 27, 49, 0, 0, 0, 4) ->'),
          ("str",
           '{\n- combat_result == "dead":\n    -> game_over\n}\n'
           '{ b10_win_rounds <= 4:\n    -> sect202\n- else:\n    -> sect234\n}',
           '{\n- combat_result == "dead":\n    -> game_over\n'
           '- combat_result == "timeout":\n    -> sect234\n}\n'
           '-> sect202')],
    336: [("str", '-> combat_win_branch("Taintor Wolf", 26, 46, 0, 99) ->',
           '// P20: capped abort N4 (do-not-continue; unarmed R1 kept)\n'
           '-> combat_capped("Taintor Wolf", 26, 46, 0, 0, 0, 4) ->'),
          ("str",
           '{\n- combat_result == "dead":\n    -> game_over\n}\n'
           '{ b10_win_rounds <= 4:\n    -> sect202\n- else:\n    -> sect234\n}',
           '{\n- combat_result == "dead":\n    -> game_over\n'
           '- combat_result == "timeout":\n    -> sect234\n}\n'
           '-> sect202')],
    349: [("str", '-> combat_win_branch("Taintor Wolf", 25, 42, 0, 99) ->',
           '// P20: capped abort N4 (do-not-continue)\n'
           '-> combat_capped("Taintor Wolf", 25, 42, 0, 0, 0, 4) ->'),
          ("str",
           '{\n- combat_result == "dead":\n    -> game_over\n}\n'
           '{ b10_win_rounds <= 4:\n    -> sect202\n- else:\n    -> sect234\n}',
           '{\n- combat_result == "dead":\n    -> game_over\n'
           '- combat_result == "timeout":\n    -> sect234\n}\n'
           '-> sect202')],
    # 128 weapon-cond.
    128: [("str", "~ roll = roll + 1\n",
           "// P20: weapon-cond (Dagger/Quarterstaff -3, Axe/Mace +1, else 0)\n"
           "{ weapons ? Dagger or weapons ? Quarterstaff:\n"
           "    ~ roll = roll - 3\n"
           "- else:\n"
           "    { weapons ? Axe or weapons ? Mace:\n"
           "        ~ roll = roll + 1\n"
           "    }\n"
           "}\n")],
    # 108/284 AND.
    108: [("str", "b10_has_disc(AnimalControl) or b10_has_disc(Huntmastery)",
           "b10_has_disc(AnimalControl) and b10_has_disc(Huntmastery)"),
          ("str", "~ temp roll = roll_rnt()",
           "// P20: AND (was OR)\n~ temp roll = roll_rnt()")],
    284: [("str", "b10_has_disc(AnimalControl) or b10_has_disc(Huntmastery)",
           "b10_has_disc(AnimalControl) and b10_has_disc(Huntmastery)"),
          ("str", "~ temp roll = roll_rnt()",
           "// P20: AND (was OR)\n~ temp roll = roll_rnt()")],
    # 224 Primate.
    224: [("str", "{ b10_has_disc(Huntmastery):\n    ~ roll = roll + 2",
           "// P20: Hunt+Primate+2 (was Hunt-only)\n"
           "{ b10_has_disc(Huntmastery) and b10_is_primate() == 1:\n"
           "    ~ roll = roll + 2")],
    # Gates 18/206/248/141.
    18: [("regex", r"\+ \[The Magnakai Discipline of Nexus",
           "// P20: Nexus+Primate gate\n+ {b10_has_disc(Nexus) and b10_is_primate() == 1} [The Magnakai Discipline of Nexus"),
         ("regex", r"\+ \[The Magnakai Discipline of Curing\.",
           "// P20: Curing gate\n+ {b10_has_disc(Curing)} [The Magnakai Discipline of Curing.")],
    206: [("regex", r"\+ \[The Magnakai Discipline of Pathsmanship",
           "// P20: Path+Tutelary gate\n+ {b10_has_disc(Pathsmanship) and b10_is_tutelary() == 1} [The Magnakai Discipline of Pathsmanship")],
    248: [("regex", r"\+ \[The Magnakai Discipline of Psi-surge",
           "// P20: Psi-surge gate\n+ {b10_has_disc(PsiSurge)} [The Magnakai Discipline of Psi-surge")],
    141: [("regex", r"\+ \[The Magnakai Discipline of Animal Control",
           "// P20: AnimalControl gate\n+ {b10_has_disc(AnimalControl)} [The Magnakai Discipline of Animal Control")],
    # 271/296 arrows split (placeholder, real ops in custom fn below).
    271: [("str", "~ b10_lune = b10_lune + 16\n",
           "~ b10_lune = b10_lune + 16 // P20: keep (arrows split below)\n")],
    296: [("str", "~ b10_lune = b10_lune + 16\n",
           "~ b10_lune = b10_lune + 16 // P20: keep (arrows split below)\n")],
    # 265 INT halve.
    265: [("str", "~ gold = gold / 2\n",
           "~ gold = INT(gold / 2) // P20: INT floor (rounded down)\n")],
    # 340 paged + INT (regex whole-menu, DOTALL via flags).
    340: [("regex",
           r"~ temp losable340 = LIST_COUNT\(special\)\n.*?\+ \{ losable340 == 0.*?No Special Item to lose\.\*\*\n-\n",
           _paged_340()),
          ("str", "~ gold = gold / 2\n",
           "~ gold = INT(gold / 2) // P20: INT floor (rounded down)\n")],
}


def _fix_gates_and_arrows():
    """Custom fixes needing multi-line context (arrows split)."""
    import re as _re
    errs = []
    # Arrows 271/296: split Quiver+arrows (regex, 1x each).
    for sid, n in ((271, 11), (296, 3)):
        for fname in CHUNKS:
            fp = FULL / fname
            txt = read_text(fp)
            _head, spans = split_knots(txt)
            knots = {s: txt[a:b] for s, a, b in spans}
            if sid not in knots:
                continue
            k = knots[sid]
            if "// P20: arrows split" in k:
                continue
            pat = (r"\+ \{ b10_has_quiver == 0 \} \[Take Quiver\.\].*?"
                   r"\*\*Took Quiver \+ " + str(n) + r" Arrows.*?Arrows: \{b10_arrows\}\.\*\*\n"
                   r"\+ \[Leave it\.\].*?\*\*Left it\.\*\*\n-\n")
            new = ("// P20: arrows split (top-up even if Quiver held)\n"
                   "+ [Take " + str(n) + " Arrows.] **Take " + str(n) + " Arrows.**\n"
                   "    ~ b10_arrows = b10_arrows + " + str(n) + "\n"
                   "    **Took " + str(n) + " Arrows. Arrows: {b10_arrows}.**\n"
                   "+ [Leave them.] **Leave them.**\n"
                   "    **Left them.**\n"
                   "-\n"
                   "+ { b10_has_quiver == 0 } [Take Quiver.] **Take Quiver.**\n"
                   "    ~ b10_has_quiver = 1\n"
                   "    **Took Quiver (Special).**\n"
                   "+ [Leave it.] **Leave it.**\n"
                   "    **Left it.**\n"
                   "-\n")
            nk, cnt = _re.subn(pat, new, k, flags=_re.S)
            if cnt != 1:
                errs.append(f"sect{sid} arrows split {cnt}x want 1x")
                continue
            knots[sid] = nk
            out = [_head]
            for s, _a, _b in spans:
                out.append(knots[s])
            write_text(fp, "".join(out))
    return errs


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              flags=re.S,
                              no_marker_msg="sect{sid}: patched but no P20 marker (bug)",
                              draft_hint="run draft.py --book 10 first")
    if res is None:
        return 1
    patched, skipped = res
    errors.extend(_fix_gates_and_arrows())
    # Re-read for verifies.
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # Immune 10x: no setter, Psi allowed note.
    for sid in (76, 113, 133, 148, 168, 180, 211, 252, 286, 311):
        k = tables.get(sid, "")
        if "~ b10_psi_immune = 1" in k:
            errors.append(f"sect{sid} psi_immune setter remains (want removed)")
        if "P20: Psi-surge allowed" not in k:
            errors.append(f"sect{sid} P20 immune note missing")
        if "combat" not in k:
            errors.append(f"sect{sid} combat call missing")
    # Psychic 81/254: mult, no double.
    for sid in (81, 254):
        k = tables.get(sid, "")
        if "~ double_eloss = 1" in k:
            errors.append(f"sect{sid} double_eloss remains (want removed)")
        if "b10_psychic_mult = 2" not in k or "b10_has_spirit()" not in k:
            errors.append(f"sect{sid} psychic_mult missing")
    if "~ double_eloss = 1" not in tables.get(133, ""):
        errors.append("sect133 double_eloss missing (P20 must preserve Sword double)")
    # 304: no_sword removed, 1h gate.
    k304 = tables.get(304, "")
    if "~ b10_no_sword = 1" in k304:
        errors.append("sect304 no_sword remains (want removed)")
    if "b10_has_1h() == 0" not in k304 or "b10_force_unarmed = 1" not in k304:
        errors.append("sect304 1-hand gate missing")
    if "~ b10_no_shield = 1" not in k304:
        errors.append("sect304 no_shield missing (P20 must preserve)")
    # 172 halve.
    if "b10_halve_lloss = 1" not in tables.get(172, ""):
        errors.append("sect172 halve flag missing")
    # 286 thresh 45.
    k286 = tables.get(286, "")
    if '"Demonlord Tagazin", 45, 45,' not in k286:
        errors.append("sect286 eend 45 missing (want thresh 65->45)")
    if "-> sect20" not in k286:
        errors.append("sect286 divert 20 missing")
    # 54 Special gate.
    k54 = tables.get(54, "")
    if "WMBow" in k54:
        errors.append("sect54 WMBow remains (want removed)")
    if "has_sommerswerd() == 0 and special ? MagicSpear == 0" not in k54:
        errors.append("sect54 Special gate missing")
    if "b10_force_unarmed = 1" not in k54:
        errors.append("sect54 force_unarmed missing")
    # Timed capped 4x.
    for sid, n, fast, slow in ((41, 3, 326, 10), (187, 4, 202, 234),
                               (336, 4, 202, 234), (349, 4, 202, 234)):
        k = tables.get(sid, "")
        if "combat_win_branch" in k:
            errors.append(f"sect{sid} win_branch remains (want capped)")
        if f"combat_capped(" not in k or f", {n}) ->" not in k:
            errors.append(f"sect{sid} capped N{n} missing")
        if 'combat_result == "timeout"' not in k:
            errors.append(f"sect{sid} timeout branch missing")
        if f"-> sect{fast}" not in k or f"-> sect{slow}" not in k:
            errors.append(f"sect{sid} diverts {fast}/{slow} missing")
        if "b10_win_rounds" in k:
            errors.append(f"sect{sid} win_rounds remains (want removed)")
    if "b10_unarmed_rounds = 1" not in tables.get(336, ""):
        errors.append("sect336 unarmed R1 missing (P20 must preserve)")
    # Win_branch 4x preserved (28/126/180/245).
    for sid in (28, 126, 180, 245):
        if "combat_win_branch" not in tables.get(sid, ""):
            errors.append(f"sect{sid} win_branch missing (P20 must preserve)")
    # 128 weapon-cond.
    k128 = tables.get(128, "")
    if "weapons ? Dagger or weapons ? Quarterstaff" not in k128:
        errors.append("sect128 Dagger gate missing")
    if "weapons ? Axe or weapons ? Mace" not in k128:
        errors.append("sect128 Axe gate missing")
    if "b10_has_disc(Huntmastery)" not in k128:
        errors.append("sect128 Hunt missing (P20 must preserve)")
    # 108/284 AND.
    for sid in (108, 284):
        k = tables.get(sid, "")
        if "and b10_has_disc(Huntmastery)" not in k:
            errors.append(f"sect{sid} AND missing (want AND not OR)")
        if " or b10_has_disc(Huntmastery)" in k:
            errors.append(f"sect{sid} OR remains (want AND)")
    # 224 Primate.
    k224 = tables.get(224, "")
    if "b10_is_primate() == 1" not in k224:
        errors.append("sect224 Primate gate missing")
    # Gates 18/206/248/141.
    if "{b10_has_disc(Nexus) and b10_is_primate() == 1}" not in tables.get(18, ""):
        errors.append("sect18 Nexus+Primate gate missing")
    if "{b10_has_disc(Curing)}" not in tables.get(18, ""):
        errors.append("sect18 Curing gate missing")
    if "{b10_has_disc(Pathsmanship) and b10_is_tutelary() == 1}" not in tables.get(206, ""):
        errors.append("sect206 Path+Tutelary gate missing")
    if "{b10_has_disc(PsiSurge)}" not in tables.get(248, ""):
        errors.append("sect248 Psi gate missing")
    if "{b10_has_disc(AnimalControl)}" not in tables.get(141, ""):
        errors.append("sect141 Animal gate missing")
    # Arrows 271/296 split.
    for sid, n in ((271, 11), (296, 3)):
        k = tables.get(sid, "")
        if "P20: arrows split" not in k:
            errors.append(f"sect{sid} arrows split missing")
        if f"Take {n} Arrows" not in k:
            errors.append(f"sect{sid} Take {n} Arrows missing")
        if "b10_has_quiver == 0" not in k:
            errors.append(f"sect{sid} Quiver gate missing")
        if f"Took Quiver + {n} Arrows" in k:
            errors.append(f"sect{sid} atomic Quiver+Arrows remains (want split)")
    # 265/340 INT halve.
    if "INT(gold / 2)" not in tables.get(265, ""):
        errors.append("sect265 INT halve missing")
    k340 = tables.get(340, "")
    if "INT(gold / 2)" not in k340:
        errors.append("sect340 INT halve missing")
    if "b10_has_vashna" not in k340 or "Lose Vashna" not in k340:
        errors.append("sect340 Vashna Lose missing")
    if "~ b10_arrows = 0" not in k340:
        errors.append("sect340 Quiver arrows clear missing")
    if "lose_top340" not in k340 or "lose_b10_340" not in k340 or "lose_done340" not in k340:
        errors.append("sect340 paging labels missing")
    if "More Special Items" not in k340 or "[Back.]" not in k340:
        errors.append("sect340 More/Back missing")
    if "-> sect294" not in k340:
        errors.append("sect340 divert 294 missing")
    # Rules checks (psychic/halve present).
    rules = read_text(BOOK10 / "rules.ink")
    if "b10_psychic_mult" not in rules or "4 * b10_psychic_mult" not in rules:
        errors.append("rules.ink psychic_mult missing")
    if "b10_halve_lloss" not in rules or "INT(lloss / 2)" not in rules:
        errors.append("rules.ink halve missing")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p20: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p20: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
