#!/usr/bin/env python3
"""P11 review (Audit A/B/C fixes) for Book 8 (idempotent, stdlib only).

Source-proven, fuzz-safe via open fallbacks / 0-safe consumes / 0-divert
loud+notices. Section numbers, stat numbers and Ink code templates only.
Match patterns avoid prose (Ink code context + divert targets + markers).

Item gates (6, all open fallbacks, no invented diverts):
- Sommerswerd 60/113/189/275 (308/30/287/8; 248/183/13/101 open),
  Lodestone 348 (29; 170 open), Pass 14 (180; 204 open, always-held moot).
Choice honesty (2, wish-wording, all diverts kept):
- 305 Fire-2-Arrows vs Fight (P10 auto-fire superseded; 164/231 kept),
  242 per-held-item swap + leave (P2 auto-swap superseded; all ->204).
Loss set (1):
- 269 toolkit Specials after B8 VARs (Crystal/Glowing/Spear/Waistcoat/
  Helmet/Chainmail/Firesphere/Shield/SilverHelm/Sword-last; Pass kept, Map deletable;
  armor END retained approx; P2 toolkit-kept superseded).
Combat (2):
- 287 re-set double before 2nd (win clears; source doubles both),
  13 revert lw_cs on combat-1 death (checkpoint-masked hygiene).
Loud/labels (7, 0 divert):
- 83/97 Lost END, 49 rank-OR-disc fallback, 130 have-perfect,
  135 Pass noun, 201 full-quiver branch, 168 SilverBow rebuy block.

Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P11:` skip explicit ops.
Fails loudly (exit 1) if missing.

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
BOOK08 = HERE.parent
FULL = BOOK08 / "build" / "full"
CHUNKS = book_paths(BOOK08).chunks

MARKER = "// P11:"

SWORD = "{has_sommerswerd()==1}"

def gate_regex(target, cond, note):
    pat = r"\+ \[([^\]]*)\] \*\*(.*?)\*\* -> sect%d\n" % target
    rep = "// P11: %s\n+ %s [\\1] **\\2** -> sect%d\n" % (note, cond, target)
    return ("regex", pat, rep)

PATCHES = {
    # Sommerswerd gates (4)
    60: [gate_regex(308, SWORD, "Sommerswerd gate 308 (248 open)")],
    113: [gate_regex(30, SWORD, "Sommerswerd gate 30 (183 open)")],
    189: [gate_regex(287, SWORD, "Sommerswerd gate 287 (13 open)")],
    275: [gate_regex(8, SWORD, "Sommerswerd gate 8 (101 open)")],
    # Lodestone + Pass (2)
    348: [gate_regex(29, "{b8_has_lodestone==1}", "Lodestone gate 29 (170 open)")],
    14: [gate_regex(180, "{b8_has_pass==1}", "Pass gate 180 (204 open)")],
    # Loud END (2)
    83: [("str",
          "~ lw_end = lw_end - 5\n~ check_death()",
          "~ lw_end = lw_end - 5\n// P11: loud END (P9 gap)\n**Lost 5 END. (END: {lw_end})**\n~ check_death()")],
    97: [("str",
          "~ lw_end = lw_end - 1\n~ check_death()",
          "~ lw_end = lw_end - 1\n// P11: loud END (P9 gap)\n**Lost 1 END. (END: {lw_end})**\n~ check_death()")],
    # 49 fallback label
    49: [("str",
          "+ [Do not possess the skill of Psi-surge.] **Do not possess the skill of Psi-surge.** -> sect257",
          "// P11: rank-OR-disc fallback (73/190 parity)\n+ [Have yet to reach Primate or do not possess Psi-surge.] **Have yet to reach Primate or do not possess Psi-surge.** -> sect257")],
    # 130/135 labels
    130: [("str",
          "+ {b8_met_jako == 1} [Met Jako.] **Met Jako.** -> sect329",
          "// P11: have-perfect parallel (193-leg parity)\n+ {b8_met_jako == 1} [Have met Jako.] **Have met Jako.** -> sect329")],
    135: [("str",
          "+ [No longer have it.] **No longer have it.** -> sect92",
          "// P11: noun-explicit (Pass)\n+ [No longer have the Pass.] **No longer have the Pass.** -> sect92")],
    # 168 SilverBow rebuy block
    168: [("str",
          "+ {gold >= 8 and b8_has_bow == 0 and b8_weapons_total() < 2} [Buy Bow (8C).] **Buy Bow (8C).** ->",
          "// P11: Bow rebuy blocked when SilverBow held (b8_bow_held; P10 b8_has_bow-only superseded)\n+ {gold >= 8 and b8_bow_held() == 0 and b8_weapons_total() < 2} [Buy Bow (8C).] **Buy Bow (8C).** ->")],
    # 201 full-quiver loud
    201: [("str",
          "{ b8_has_quiver >= 1 and b8_arrows < b8_has_quiver * 6:\n    ~ temp space201 = b8_has_quiver * 6 - b8_arrows\n    { space201 > 3:\n        ~ space201 = 3\n    }\n    ~ b8_arrows = b8_arrows + space201\n    **Took {space201} Arrows. Arrows: {b8_arrows}.**\n}\n{ b8_has_quiver == 0:\n    **No Quiver: left the Arrows.**\n}",
          "// P11: full-quiver loud (took flag; no divert change)\n~ temp took201 = 0\n{ b8_has_quiver >= 1 and b8_arrows < b8_has_quiver * 6:\n    ~ temp space201 = b8_has_quiver * 6 - b8_arrows\n    { space201 > 3:\n        ~ space201 = 3\n    }\n    ~ b8_arrows = b8_arrows + space201\n    ~ took201 = 1\n    **Took {space201} Arrows. Arrows: {b8_arrows}.**\n}\n{ b8_has_quiver == 0:\n    **No Quiver: left the Arrows.**\n}\n{ took201 == 0 and b8_has_quiver >= 1:\n    **Quiver full: left the Arrows.**\n}")],
    # 287 double re-set
    287: [("str",
          "// P1: sequential 2nd same delta\n-> combat_temp(\"Vordak 2\", 21, 26, 0, 0, 1, delta287, 99) ->",
          "// P1: sequential 2nd same delta\n// P11: re-set double (combat_temp win clears; source doubles both)\n~ double_eloss = 1\n-> combat_temp(\"Vordak 2\", 21, 26, 0, 0, 1, delta287, 99) ->")],
    # 13 lw_cs revert
    13: [("str",
          "-> combat_win_branch(\"Vordak 1\", 22, 28, 1, 99) ->\n{\n- combat_result == \"dead\" or lw_dead:\n    -> game_over\n}",
          "-> combat_win_branch(\"Vordak 1\", 22, 28, 1, 99) ->\n{\n- combat_result == \"dead\" or lw_dead:\n    // P11: revert lw_cs on combat-1 death (checkpoint-masked hygiene)\n    ~ lw_cs = b8_saved13\n    -> game_over\n}")],
    # 242 swap choice menu (stitch pattern, all ->204)
    242: [("str",
          "// P2: Ring swap Lodestone/Helm/Mace if held else leave (single 204)\n{ b8_has_lodestone == 1:\n    ~ b8_has_lodestone = 0\n    ~ b8_has_grey_ring = 1\n    **Swapped Lodestone for Grey Crystal Ring.**\n}\n{ b8_has_lodestone == 0 and special ? SilverHelm:\n    ~ special -= SilverHelm\n    ~ b8_has_grey_ring = 1\n    **Swapped Silver Helm for Grey Crystal Ring.**\n}\n{ b8_has_lodestone == 0 and special ? SilverHelm == 0 and b8_has_jewelled_mace == 1:\n    ~ b8_has_jewelled_mace = 0\n    ~ b8_has_grey_ring = 1\n    **Swapped Jewelled Mace for Grey Crystal Ring.**\n}\nTo leave the shop and continue.\n-> sect204",
          "// P11: per-held-item swap choice + leave (P2 auto-swap superseded; wish-wording; all ->204)\n+ {b8_has_lodestone == 1} [Swap the Lodestone for the Grey Crystal Ring.] **Swap the Lodestone for the Grey Crystal Ring.** -> swap242a\n+ {special ? SilverHelm} [Swap the Silver Helm for the Grey Crystal Ring.] **Swap the Silver Helm for the Grey Crystal Ring.** -> swap242b\n+ {b8_has_jewelled_mace == 1} [Swap the Jewelled Mace for the Grey Crystal Ring.] **Swap the Jewelled Mace for the Grey Crystal Ring.** -> swap242c\n+ [Leave the shop and continue.] **Leave the shop and continue.** -> sect204\n-- (swap242a)\n~ b8_has_lodestone = 0\n~ b8_has_grey_ring = 1\n**Swapped Lodestone for Grey Crystal Ring.**\n-> sect204\n-- (swap242b)\n~ special -= SilverHelm\n~ b8_has_grey_ring = 1\n**Swapped Silver Helm for Grey Crystal Ring.**\n-> sect204\n-- (swap242c)\n~ b8_has_jewelled_mace = 0\n~ b8_has_grey_ring = 1\n**Swapped Jewelled Mace for Grey Crystal Ring.**\n-> sect204")],
    # 269 toolkit Specials (lost269 flag; Pass kept, Map deletable; Sword last)  # P13: comment fix
    269: [("str",
          "// P2: lose B8 Special if held else Backpack (Map/Pass/toolkit kept) (single 135)\n{ b8_has_grey_ring == 1:\n    ~ b8_has_grey_ring = 0\n    **Lost Grey Crystal Ring.**\n}\n{ b8_has_grey_ring == 0 and b8_has_silver_bow == 1:\n    ~ b8_has_silver_bow = 0\n    ~ b8_has_bow = 0\n    **Lost Silver Bow.**\n}\n{ b8_has_grey_ring == 0 and b8_has_silver_bow == 0 and b8_has_vial == 1:\n    ~ b8_has_vial = 0\n    **Lost Vial.**\n}\n{ b8_has_grey_ring == 0 and b8_has_silver_bow == 0 and b8_has_vial == 0 and b8_has_scroll == 1:\n    ~ b8_has_scroll = 0\n    **Lost Scroll.**\n}\n{ b8_has_grey_ring == 0 and b8_has_silver_bow == 0 and b8_has_vial == 0 and b8_has_scroll == 0 and b8_has_tharro_map == 1:\n    ~ b8_has_tharro_map = 0\n    **Lost Map of Tharro.**\n}\n{ b8_has_grey_ring == 0 and b8_has_silver_bow == 0 and b8_has_vial == 0 and b8_has_scroll == 0 and b8_has_tharro_map == 0 and b8_has_lodestone == 1:\n    ~ b8_has_lodestone = 0\n    **Lost Lodestone.**\n}\n{ b8_has_grey_ring == 0 and b8_has_silver_bow == 0 and b8_has_vial == 0 and b8_has_scroll == 0 and b8_has_tharro_map == 0 and b8_has_lodestone == 0:\n    ~ temp _p269 = b8_remove_one_pack_item()\n    **Lost Backpack Item (Map/Pass kept).**\n}",
          "// P11: toolkit Specials after B8 VARs (P2 toolkit-kept superseded; Map/Pass kept; Sword last; armor END retained approx)\n~ temp lost269 = 0\n{ b8_has_grey_ring == 1:\n    ~ b8_has_grey_ring = 0\n    ~ lost269 = 1\n    **Lost Grey Crystal Ring.**\n}\n{ lost269 == 0 and b8_has_silver_bow == 1:\n    ~ b8_has_silver_bow = 0\n    ~ b8_has_bow = 0\n    ~ lost269 = 1\n    **Lost Silver Bow.**\n}\n{ lost269 == 0 and b8_has_vial == 1:\n    ~ b8_has_vial = 0\n    ~ lost269 = 1\n    **Lost Vial.**\n}\n{ lost269 == 0 and b8_has_scroll == 1:\n    ~ b8_has_scroll = 0\n    ~ lost269 = 1\n    **Lost Scroll.**\n}\n{ lost269 == 0 and b8_has_tharro_map == 1:\n    ~ b8_has_tharro_map = 0\n    ~ lost269 = 1\n    **Lost Map of Tharro.**\n}\n{ lost269 == 0 and b8_has_lodestone == 1:\n    ~ b8_has_lodestone = 0\n    ~ lost269 = 1\n    **Lost Lodestone.**\n}\n{ lost269 == 0 and special ? Crystal:\n    ~ special -= Crystal\n    ~ lost269 = 1\n    **Lost Crystal.**\n}\n{ lost269 == 0 and special ? GlowingCrystal:\n    ~ special -= GlowingCrystal\n    ~ lost269 = 1\n    **Lost Glowing Crystal.**\n}\n{ lost269 == 0 and special ? MagicSpear:\n    ~ special -= MagicSpear\n    ~ lost269 = 1\n    **Lost Magic Spear.**\n}\n{ lost269 == 0 and special ? Waistcoat:\n    ~ special -= Waistcoat\n    ~ lost269 = 1\n    **Lost Waistcoat.**\n}\n{ lost269 == 0 and special ? Helmet:\n    ~ special -= Helmet\n    ~ lost269 = 1\n    **Lost Helmet.**\n}\n{ lost269 == 0 and special ? Chainmail:\n    ~ special -= Chainmail\n    ~ lost269 = 1\n    **Lost Chainmail.**\n}\n{ lost269 == 0 and special ? Firesphere:\n    ~ special -= Firesphere\n    ~ lost269 = 1\n    **Lost Firesphere.**\n}\n{ lost269 == 0 and special ? Shield:\n    ~ special -= Shield\n    ~ lost269 = 1\n    **Lost Shield.**\n}\n{ lost269 == 0 and special ? SilverHelm:\n    ~ special -= SilverHelm\n    ~ lost269 = 1\n    **Lost Silver Helm.**\n}\n{ lost269 == 0 and special ? Sommerswerd:\n    ~ special -= Sommerswerd\n    ~ lost269 = 1\n    **Lost Sommerswerd.**\n}\n{ lost269 == 0:\n    ~ temp _p269 = b8_remove_one_pack_item()\n    **Lost Backpack Item (Map/Pass kept).**\n}")],
    # 305 Fire-vs-Fight choice (stitch pattern; 164/231 kept)
    305: [("str",
          "// P1: verified (win->231; 247 stale fixed P10)\n// P10: Bow+2Arrows pre-gate (164 skips 305 combat; else fight->231 only)\n{ b8_bow_held() == 1 and b8_arrows >= 2:\n    ~ temp fired305a = b8_use_arrow()\n    ~ temp fired305b = b8_use_arrow()\n    **Fired 2 Arrows. Arrows: {b8_arrows}.**\n    -> sect164\n- else:\n    -> combat(\"Hunting Dogs\", 15, 25, 0, 0, 0) ->\n    ~ end_section_healing(1)\n    {combat_result == \"win\" and lw_dead == 0:\n    -> offer_healing_potion ->\n    -> offer_laumspur_potion ->\n    -> offer_b8_flask ->\n    -> offer_b8_rendalim ->\n    -> offer_b8_tincture ->\n    -> offer_b8_laumspur8_drink ->\n    -> offer_b8_alether ->\n    }\n    ~ check_death()\n    {lw_dead:\n        -> game_over\n    }\n    {\n    - combat_result == \"dead\":\n        -> game_over\n    }\n    -> sect231\n}",
          "// P1: verified (win->231; 247 stale fixed P10)\n// P11: Fire-vs-Fight choice (P10 auto-fire superseded; wish-wording; 164/231 kept)\n+ {b8_bow_held() == 1 and b8_arrows >= 2} [Fire 2 Arrows.] **Fire 2 Arrows.** -> fire305\n+ [Fight the dogs.] **Fight the dogs.** -> fight305\n-- (fire305)\n~ temp fired305a = b8_use_arrow()\n~ temp fired305b = b8_use_arrow()\n**Fired 2 Arrows. Arrows: {b8_arrows}.**\n-> sect164\n-- (fight305)\n-> combat(\"Hunting Dogs\", 15, 25, 0, 0, 0) ->\n~ end_section_healing(1)\n{combat_result == \"win\" and lw_dead == 0:\n-> offer_healing_potion ->\n-> offer_laumspur_potion ->\n-> offer_b8_flask ->\n-> offer_b8_rendalim ->\n-> offer_b8_tincture ->\n-> offer_b8_laumspur8_drink ->\n-> offer_b8_alether ->\n}\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n{\n- combat_result == \"dead\":\n    -> game_over\n}\n-> sect231")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P11 marker (bug)",
                              draft_hint="run draft.py --book 08 first")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    checks = {
        13: "b8_saved13",
        14: "b8_has_pass==1",
        49: "Have yet to reach Primate",
        60: "has_sommerswerd()==1",
        83: "Lost 5 END",
        97: "Lost 1 END",
        113: "has_sommerswerd()==1",
        130: "Have met Jako",
        135: "No longer have the Pass",
        168: "b8_bow_held() == 0",
        189: "has_sommerswerd()==1",
        201: "took201",
        242: "swap242a",
        269: "lost269",
        275: "has_sommerswerd()==1",
        287: "double_eloss = 1",
        305: "fight305",
        348: "b8_has_lodestone==1",
    }
    for sid, frag in checks.items():
        if sid in tables and frag not in tables[sid]:
            errors.append(f"sect{sid} P11 verify missing '{frag}'")
    # Danger preserved (9 legs) + notices (211/258/283).
    for sid, tgt in ((31, 237), (132, 263), (142, 21), (211, 75), (216, 21), (258, 75), (283, 165), (337, 200), (344, 21)):
        if sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
            errors.append(f"sect{sid} danger suffix ->sect{tgt} missing (P11 must preserve)")
    for sid, frag in ((211, "hand weapons cannot harm"), (283, "calling to the dwarf is fatal"), (258, "hand weapons cannot harm the Helghast")):
        if sid in tables and frag not in tables[sid]:
            errors.append(f"sect{sid} notice missing '{frag}'")
    # No-divert-change audit for touched sids.
    expect_divs = {13: [79, 158], 14: [180, 204], 49: [84, 257], 60: [308, 248],
                   83: [315, 177], 97: [315, 177], 113: [30, 183], 130: [329, 193],
                   135: [68, 92], 168: [264, 304], 189: [287, 13], 201: [259],
                   242: [204], 269: [135], 275: [8, 101], 287: [79],
                   305: [164, 231], 348: [29, 170]}
    for sid, divs in expect_divs.items():
        k = tables.get(sid, "")
        for d in divs:
            if f"-> sect{d}" not in k:
                errors.append(f"sect{sid} divert {d} missing (no-divert rule)")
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
                    if mm.group(1) != "Continue.":
                        labs.append(mm.group(1))
                    if len(mm.group(1)) > 85:
                        errors.append(f"sect{sid} label exceeds 85: {mm.group(1)[:60]}...")
                    if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", mm.group(1)):
                        errors.append(f"sect{sid} label has digits: {mm.group(1)[:60]}")
        if len(labs) != len(set(labs)):
            errors.append(f"sect{sid} duplicate nav labels: {labs}")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p11: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p11: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(main())
