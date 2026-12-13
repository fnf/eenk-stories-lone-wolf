#!/usr/bin/env python3
"""P13 review5 enrichment for Book 8 draft (idempotent, stdlib only).

Closes P13 3-way audit findings (H0 across audits; M+L fixes only):
Mechanics (Audit A):
- M1 Alether pre-combat offer before 38/39 calls (74 psychic excluded).
- M2/M3 269 Backpack fallback: helper removes Meals last (rules) + branch
  loud on return (Lost vs No-item); M6 comment (Pass kept, Map deletable).
- M4/M5 Veteran Lantern + Oede carryover gates (rules; 194/156/261/268/
  317/331 legs live). L1 241 win comment. L12 13/74 generic dead revert.
Content (Audit B):
- 135 fallback wish-or-have-no label (keeps P11 check fragment).
- 87 SilverBow destroy guard (no 0->0 loud for New heroes).
- 42 Left louds when pack full (P12 silent-skip defer lifted).
- 316 pay + middle + 242 3 swaps have-ring guards (re-buy loop fix).
- 214 weapon-type gates + unarmed fallback (3x defer lifted; Short Sword
  flavor-only, Sommerswerd/MagicSpear edged, Jewelled Mace blunt).
- 116 214-leg any-weapon gate. 107 verb-led label. 228/191/202 dup guards.
Rules (separate, via _p13_edit.py one-shot): meals tail, Vet gates,
Back-chain fixes (vet_pack->mace, vet_meals->oede), Mace/light/parry/148
comments, reserved tags (dead helpers/VARs/templates), win_branch note.
Harness sync (same one-shot): p2/p9/p10 supersede-skips (C-M1) + p9 331
check both-states fragment + p11 non-emitted comments + book.json pipe.

Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink context + diverts + markers).

Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P13:` skip explicit ops; generic
Alether skips calls already preceded by the offer. Fails loudly
(exit 1) if missing.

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

MARKER = "// P13:"

OFFER_ALETHER = "-> offer_b8_alether ->"
MARK_ALETHER = "// P13: Alether pre-combat (M1 pre-offer; 74 psychic excluded)"

PATCHES = {
    # A-L12 13 generic dead lw_cs revert
    13: [("str",
          "~ check_death()\n{lw_dead:\n    -> game_over\n}",
          "~ check_death()\n// P13: revert lw_cs in generic dead path (checkpoint-masked hygiene; A-L12)\n{lw_dead:\n    ~ lw_cs = b8_saved13\n    -> game_over\n}")],
    # B-M42 42 Left louds when pack full (P12 silent-skip defer lifted)
    42: [("str",
          "{ has_backpack == 1 and pack_used() < 8 and b8_has_alether == 0:\n    ~ b8_has_alether = 1\n    **Took Potion of Alether (Backpack, +2 CS one combat).**\n}",
          "{ has_backpack == 1 and pack_used() < 8 and b8_has_alether == 0:\n    ~ b8_has_alether = 1\n    **Took Potion of Alether (Backpack, +2 CS one combat).**\n}\n// P13: Left loud when pack full (42 silent-skip fix; B-M42)\n{ b8_has_alether == 0:\n    { has_backpack == 0 or pack_used() >= 8:\n        **Left Potion of Alether (pack full).**\n    }\n}"),
         ("str",
          "{ has_backpack == 1 and pack_used() < 8 and b8_has_rendalim == 0:\n    ~ b8_has_rendalim = 1\n    **Took Rendalim's Elixir (Backpack, +6 END).**\n}",
          "{ has_backpack == 1 and pack_used() < 8 and b8_has_rendalim == 0:\n    ~ b8_has_rendalim = 1\n    **Took Rendalim's Elixir (Backpack, +6 END).**\n}\n{ b8_has_rendalim == 0:\n    { has_backpack == 0 or pack_used() >= 8:\n        **Left Rendalim's Elixir (pack full).**\n    }\n}"),
         ("str",
          "{ has_backpack == 1 and pack_used() < 8 and b8_has_tincture == 0:\n    ~ b8_has_tincture = 1\n    **Took Tincture of Oxydine (Backpack, +2 END, cures korovax).**\n}",
          "{ has_backpack == 1 and pack_used() < 8 and b8_has_tincture == 0:\n    ~ b8_has_tincture = 1\n    **Took Tincture of Oxydine (Backpack, +2 END, cures korovax).**\n}\n{ b8_has_tincture == 0:\n    { has_backpack == 0 or pack_used() >= 8:\n        **Left Tincture of Oxydine (pack full).**\n    }\n}")],
    # A-L12 74 generic dead lw_cs revert
    74: [("str",
          "~ check_death()\n{lw_dead:\n    -> game_over\n}",
          "~ check_death()\n// P13: revert lw_cs in generic dead path (checkpoint-masked hygiene; A-L12)\n{lw_dead:\n    ~ lw_cs = b8_saved74\n    -> game_over\n}")],
    # B-M87 87 SilverBow destroy guard (New never holds)
    87: [("str",
          "// P12: SilverBow Special only (ordinary Bow kept)\n~ b8_has_silver_bow = 0\n**Silver Bow destroyed.**",
          "// P12: SilverBow Special only (ordinary Bow kept)\n// P13: guard destroy on held (no 0->0 loud; B-M87)\n{ b8_has_silver_bow == 1:\n    ~ b8_has_silver_bow = 0\n    **Silver Bow destroyed.**\n}\n{ b8_has_silver_bow == 0:\n    **No Silver Bow to destroy.**\n}")],
    # B-L107 107 verb-led label
    107: [("str",
           "+ [You will have to spend the night on the open plain.] **You will have to spend the night on the open plain.** -> sect226",
           "// P13: verb-led label (B-L107)\n+ [Spend the night on the open plain.] **Spend the night on the open plain.** -> sect226")],
    # 116 any-weapon gate on 214 leg (214 fallback safety net)
    116: [("str",
           "+ [Prod the water with a weapon.] **Prod the water with a weapon.** -> sect214",
           "// P13: gate on any weapon-or-bow (bare heroes ->177 only)\n+ {b8_weapons_total() > 0 or b8_bow_held() == 1 or b8_has_jewelled_mace == 1 or has_sommerswerd() == 1 or special ? MagicSpear} [Prod the water with a weapon.] **Prod the water with a weapon.** -> sect214")],
    # B-M135 135 wish-or-have-no fallback (keeps P11 check fragment)
    135: [("str",
           "+ [No longer have the Pass.] **No longer have the Pass.** -> sect92",
           "// P13: wish-or-have-no fallback (B-M135)\n+ [No longer have the Pass, or choose not to show it.] **No longer have the Pass, or choose not to show it.** -> sect92")],
    # B-L191 191 vial dup guard
    191: [("str",
           "~ b8_has_vial = 1\n**Took Vial of Clear Liquid (Special).**",
           "// P13: dup guard + Already-have (single-visit harmless; B-L191)\n{ b8_has_vial == 0:\n    ~ b8_has_vial = 1\n    **Took Vial of Clear Liquid (Special).**\n}\n{ b8_has_vial == 1:\n    **Already have Vial of Clear Liquid.**\n}")],
    # B-L202 202 lodestone dup guard
    202: [("str",
           "~ b8_has_lodestone = 1\n**Took Lodestone (Special).**",
           "// P13: dup guard + Already-have (single-visit harmless; B-L202)\n{ b8_has_lodestone == 0:\n    ~ b8_has_lodestone = 1\n    **Took Lodestone (Special).**\n}\n{ b8_has_lodestone == 1:\n    **Already have Lodestone.**\n}")],
    # B-M214 214 weapon-type gates + unarmed fallback (3x defer lifted)
    214: [("str",
           "// P12: edged full list incl Short Sword (gates deferred kept)\n+ [Use an edged weapon (Sword, Dagger, Axe, Spear, Short Sword, or Broadsword).] **Use an edged weapon (Sword, Dagger, Axe, Spear, Short Sword, or Broadsword).** -> sect235\n// P12: blunt full list incl Mace (gates deferred kept)\n+ [Use a blunt weapon (Mace, Warhammer, Quarterstaff, or Bow).] **Use a blunt weapon (Mace, Warhammer, Quarterstaff, or Bow).** -> sect187",
           "// P12: edged full list incl Short Sword (gates deferred kept)\n// P13: weapon-type gates (Short Sword flavor-only, no Armory item; Sommerswerd/MagicSpear edged; Jewelled Mace blunt) + unarmed fallback ->187\n~ temp edged214 = 0\n{ weapons ? Sword or weapons ? Dagger or weapons ? Axe or weapons ? Spear or weapons ? Broadsword or weapons ? BoneSword or has_sommerswerd() == 1 or special ? MagicSpear:\n    ~ edged214 = 1\n}\n~ temp blunt214 = 0\n{ weapons ? Mace or weapons ? Warhammer or weapons ? Quarterstaff or b8_bow_held() == 1 or b8_has_jewelled_mace == 1:\n    ~ blunt214 = 1\n}\n+ {edged214 == 1} [Use an edged weapon (Sword, Dagger, Axe, Spear, Short Sword, or Broadsword).] **Use an edged weapon (Sword, Dagger, Axe, Spear, Short Sword, or Broadsword).** -> sect235\n// P12: blunt full list incl Mace (gates deferred kept)\n+ {blunt214 == 1} [Use a blunt weapon (Mace, Warhammer, Quarterstaff, or Bow).] **Use a blunt weapon (Mace, Warhammer, Quarterstaff, or Bow).** -> sect187\n+ {edged214 == 0 and blunt214 == 0} [Improvise without a proper weapon.] **Improvise without a proper weapon.** -> sect187")],
    # B-L228 228 dup-flask branch
    228: [("str",
           "{ has_backpack == 0 or pack_used() >= 8:\n    **Left Flask (pack full).**\n}",
           "// P13: dup branch (revisit silent-gap fix; B-L228)\n{ b8_has_flask == 1:\n    **Already have Flask of Larnuma.**\n}\n{ b8_has_flask == 0:\n    { has_backpack == 0 or pack_used() >= 8:\n        **Left Flask (pack full).**\n    }\n}")],
    # A-L1 241 win comment fix
    241: [("str",
           "// P1: verified (win->247)",
           "// P1: verified (win->231) // P13: comment fix (code+source ->231; A-L1)")],
    # B-M242 242 have-ring swap guards (re-buy loop fix)
    242: [("str",
           "+ {b8_has_lodestone == 1} [Swap the Lodestone for the Grey Crystal Ring.] **Swap the Lodestone for the Grey Crystal Ring.** -> swap242a",
           "// P13: have-ring guards (re-buy/swap loop fix; B-M242)\n+ {b8_has_lodestone == 1 and b8_has_grey_ring == 0} [Swap the Lodestone for the Grey Crystal Ring.] **Swap the Lodestone for the Grey Crystal Ring.** -> swap242a"),
          ("str",
           "+ {special ? SilverHelm} [Swap the Silver Helm for the Grey Crystal Ring.] **Swap the Silver Helm for the Grey Crystal Ring.** -> swap242b",
           "+ {special ? SilverHelm and b8_has_grey_ring == 0} [Swap the Silver Helm for the Grey Crystal Ring.] **Swap the Silver Helm for the Grey Crystal Ring.** -> swap242b"),
          ("str",
           "+ {b8_has_jewelled_mace == 1} [Swap the Jewelled Mace for the Grey Crystal Ring.] **Swap the Jewelled Mace for the Grey Crystal Ring.** -> swap242c",
           "+ {b8_has_jewelled_mace == 1 and b8_has_grey_ring == 0} [Swap the Jewelled Mace for the Grey Crystal Ring.] **Swap the Jewelled Mace for the Grey Crystal Ring.** -> swap242c")],
    # A-M2/M3/M6 269 fallback return-branch + comment fix
    269: [("str",
           "{ lost269 == 0:\n    ~ temp _p269 = b8_remove_one_pack_item()\n    **Lost Backpack Item (Map/Pass kept).**\n}",
           "// P13: branch on helper return (meals now removable); Pass kept, Map deletable (A-M2/M3)\n{ lost269 == 0:\n    ~ temp _p269 = b8_remove_one_pack_item()\n    { _p269 == 1:\n        **Lost Backpack Item.**\n    }\n    { _p269 == 0:\n        **No Backpack Item to lose (Pass kept).**\n    }\n}"),
          ("str",
           "// P11: toolkit Specials after B8 VARs (P2 toolkit-kept superseded; Map/Pass kept; Sword last; armor END retained approx)",
           "// P11: toolkit Specials after B8 VARs (P2 toolkit-kept superseded; Sword last; armor END retained approx)\n// P13: Pass kept intentional, Map deletable (P11 comment fix; A-M6)")],
    # B-M316 316 have-ring guards (re-buy loop fix)
    316: [("str",
           "+ {gold >= 30} [Pay the merchant 120 Lune (or 30 Gold Crowns).] **Pay the merchant 120 Lune (or 30 Gold Crowns).** -> pay316",
           "// P13: have-ring guards (re-buy loop fix; 242 swaps also guarded; B-M316)\n+ {gold >= 30 and b8_has_grey_ring == 0} [Pay the merchant 120 Lune (or 30 Gold Crowns).] **Pay the merchant 120 Lune (or 30 Gold Crowns).** -> pay316"),
          ("str",
           "+ [Purchase the Ring but cannot afford 120 Lune.] **Purchase the Ring but cannot afford 120 Lune.** -> sect242",
           "+ {b8_has_grey_ring == 0} [Purchase the Ring but cannot afford 120 Lune.] **Purchase the Ring but cannot afford 120 Lune.** -> sect242")],
}


def generic_alether():
    """Insert Alether pre-offer before every combat call except 74 (psychic)."""
    patched = 0
    for fname in CHUNKS:
        fp = FULL / fname
        text = read_text(fp)
        head, spans = split_knots(text)
        out = text
        for sid, s, e in sorted(spans, reverse=True):
            if sid == 74:
                continue
            knot = out[s:e]
            lines = knot.split("\n")
            nlines = []
            changed = False
            for ln in lines:
                if ln.startswith("-> combat") and '("' in ln:
                    prev = nlines[-1] if nlines else ""
                    if prev != OFFER_ALETHER:
                        nlines.append(MARK_ALETHER)
                        nlines.append(OFFER_ALETHER)
                        changed = True
                        patched += 1
                nlines.append(ln)
            if changed:
                out = out[:s] + "\n".join(nlines) + out[e:]
        if out != text:
            write_text(fp, out)
    return patched


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P13 marker (bug)",
                              draft_hint="run draft.py --book 08 first")
    if res is None:
        return 1
    patched, skipped = res
    try:
        al_n = generic_alether()
    except Exception as ex:  # noqa: BLE001
        errors.append(f"generic alether failed: {ex}")
        al_n = 0
    print(f"p13: generic alether pre-offers patched={al_n}")
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # Generic coverage: every combat call outside 74 must have a pre-offer.
    leftover = 0
    for sid, knot in tables.items():
        if sid == 74:
            continue
        lines = knot.split("\n")
        for i, ln in enumerate(lines):
            if ln.startswith("-> combat") and '("' in ln:
                prev = lines[i - 1] if i > 0 else ""
                if prev != OFFER_ALETHER:
                    leftover += 1
    if leftover:
        errors.append(f"generic alether leftover calls without pre-offer: {leftover}")
    if MARK_ALETHER in tables.get(74, ""):
        errors.append("sect74 must not have Alether pre-offer (psychic combat)")
    checks = {
        8: "Alether pre-combat",
        13: "revert lw_cs",
        42: "Left Potion of Alether",
        74: "revert lw_cs",
        87: "No Silver Bow",
        107: "Spend the night on the open plain",
        116: "has_sommerswerd() == 1 or special ? MagicSpear",
        135: "or choose not to show it",
        191: "Already have Vial",
        202: "Already have Lodestone",
        214: "edged214",
        228: "Already have Flask",
        241: "win->231",
        242: "b8_has_grey_ring == 0",
        269: "No Backpack Item to lose",
        316: "b8_has_grey_ring == 0",
    }
    for sid, frag in checks.items():
        if sid in tables and frag not in tables[sid]:
            errors.append(f"sect{sid} P13 verify missing '{frag}'")
    # Danger preserved (9 legs) + notices (211/258/283).
    for sid, tgt in ((31, 237), (132, 263), (142, 21), (211, 75), (216, 21), (258, 75), (283, 165), (337, 200), (344, 21)):
        if sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
            errors.append(f"sect{sid} danger suffix ->sect{tgt} missing (P13 must preserve)")
    for sid, frag in ((211, "hand weapons cannot harm"), (283, "calling to the dwarf is fatal"), (258, "hand weapons cannot harm the Helghast")):
        if sid in tables and frag not in tables[sid]:
            errors.append(f"sect{sid} notice missing '{frag}'")
    # No-divert-change audit for touched sids (new stitches internal only).
    expect_divs = {13: [79, 158], 42: [89], 74: [254], 87: [273, 124],
                   107: [297, 226], 116: [214, 177], 135: [68, 92],
                   191: [114, 340, 157], 202: [55], 214: [235, 187],
                   228: [98], 241: [231], 242: [204], 269: [135],
                   316: [139, 242, 204]}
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
    print(f"p13: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p13: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(main())
