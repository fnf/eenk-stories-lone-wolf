#!/usr/bin/env python3
"""P12 review4 (convert/steal + single-consume audit) for Book 10.

Audit-only pass (B9-P12 parity adapted): no source-proven convert/
steal gaps found, all checks verified, no logic/divert change.

Convert/steal (audited no-change):
- No BluePills->Sabito equivalent (Laumwort single VAR 0-3 doses 1
  slot, take 276 sets 3, meals consume 1/dose; no double-count).
- No Firesphere/Map steal legs needed (no mass-confiscation in B10;
  340 Special stepper covers all pocket Specials incl Firesphere +
  B10 VARs Bullwhip/Medal/Signet/Black/Skeleton/Horn/Quiver, plus
  No-Special net; 265 pack-only; 43/11/210 weapon/pack 0-safe).

Single-consume audit (B9-P12 parity, linear knots run once):
- Laumspur: win-only single offer per combat knot (43 knots, 274
  single post after 2nd; offer loop drinks while hurt, keeps rest).
- Alether: pre-combat single offer per combat block (44 blocks, 274
  2x; swallowed +2 one combat, keeps rest).
- Laumwort: take 276 (3 doses 1 slot) + meal fallback 1 dose +2
  capped + loud Left; 0-safe (no dose -> starve -3).
- Blanket: 29 possession gate (avoids -1, not consumed; takes 277).
- Rope: 62/123 shortcut gates (retained, not consumed; 72 kept).
- Kika/Lune: side-pouch takes + 218 stakes (Lune-first, win/tie/
  loss loud; uncapped side-pouches, 50GC pouch cap via engine).

Slot/label audit: Map free (New/Vet) + 340 handling, Quiver
Special slung arrows uncapped, no vague Use-it labels remain
(P9/P10/P11 fixed 18/18; 206 n/a B10).

Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + divert targets + markers).

Idempotent: explicit PATCHES empty (audit-only); rerun clean.
Fails loudly (exit 1) if missing.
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
RULES = BOOK10 / "rules.ink"

MARKER = "// P12:"

PATCHES = {}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P12 marker (bug)",
                              draft_hint="run draft.py --book 10 first")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    rules = read_text(RULES) if RULES.exists() else ""
    gen = 0
    # Laumwort chain verify (276 take + meal fallback + loud).
    gen += 1
    k276 = tables.get(276, "")
    if "~ b10_laumwort = 3" not in k276:
        errors.append("sect276 Laumwort take 3 missing")
    gen += 1
    if "Took Laumwort 3 doses" not in k276:
        errors.append("sect276 Laumwort loud missing")
    for sid in (59, 140, 175, 186, 204, 205, 250, 259, 313, 335):
        gen += 1
        k = tables.get(sid, "")
        if "b10_require_meal()" not in k:
            errors.append(f"sect{sid} meal fn missing")
        gen += 1
        if "Ate Laumwort (+2 END)" not in k or "No Meal: Lost 3 END" not in k:
            errors.append(f"sect{sid} Laumwort/starve feedback missing")
    # Blanket verify (29 gate + 277 take, not consumed).
    gen += 1
    k29 = tables.get(29, "")
    if "b10_has_blanket == 1" not in k29 or "Rested with Blanket" not in k29:
        errors.append("sect29 Blanket gate missing")
    gen += 1
    if "b10_has_blanket = 1" not in tables.get(277, ""):
        errors.append("sect277 Blanket take missing")
    gen += 1
    if "b10_has_blanket = 0" in "".join(tables.values()):
        # Blanket never consumed (possession only); 0-write would be steal (none in B10).
        errors.append("Blanket consume found (want possession-only, no steal in B10)")
    # Rope verify (62/123 gates + retained, not consumed).
    for sid in (62, 123):
        gen += 1
        if "pack ? Rope" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Rope gate missing")
        gen += 1
        if "[Use a Rope.]" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Rope noun missing (P11)")
    # Laumspur single-offer verify (win-only, 1x per combat knot).
    combat_sids = [2, 23, 28, 33, 41, 54, 76, 81, 109, 113, 115, 118, 119,
                   126, 132, 133, 143, 148, 168, 170, 172, 180, 187, 208,
                   211, 216, 245, 251, 252, 254, 274, 286, 288, 304, 311,
                   312, 315, 318, 320, 336, 344, 348, 349]
    for sid in combat_sids:
        gen += 1
        k = tables.get(sid, "")
        n = k.count("offer_laumspur_potion")
        if n != 1:
            errors.append(f"sect{sid} laumspur offer count {n} (want 1x win-only)")
        gen += 1
        if 'combat_result == "win"' not in k:
            errors.append(f"sect{sid} laumspur win-only gate missing")
    # Offer loop audit (drinks while hurt, keeps rest, dead/full guards).
    for frag in ('{ lw_dead == 1:', '{ laumspur_potion <= 0:',
                 '{ lw_end >= lw_end_max:', '[Drink Laumspur Potion]',
                 '[Keep Laumspur Potion]', 'drink_laumspur_potion()'):
        gen += 1
        if frag not in rules:
            errors.append(f"rules.ink laumspur loop missing {frag!r}")
    # Alether single-offer verify (pre-combat, 1x per block, 274 2x).
    for sid in combat_sids:
        gen += 1
        k = tables.get(sid, "")
        want = 2 if sid == 274 else 1
        got = k.count("offer_b10_alether")
        if got != want:
            errors.append(f"sect{sid} alether offer count {got} (want {want}x pre)")
    for frag in ('[Swallow Alether]', '[Keep Alether]',
                 'Swallowed Alether (+2 CS this combat)',
                 'pack -= AletherPotion'):
        gen += 1
        if frag not in rules:
            errors.append(f"rules.ink alether loop missing {frag!r}")
    # Kika/Lune takes + 218 stakes verify.
    gen += 1
    if "~ b10_lune = b10_lune + 36" not in tables.get(145, ""):
        errors.append("sect145 Lune take missing")
    gen += 1
    if "~ b10_kika = b10_kika + 200" not in tables.get(177, ""):
        errors.append("sect177 Kika take missing")
    gen += 1
    k218 = tables.get(218, "")
    if "Staked 12 Lune" not in k218 or "Staked 3 Gold Crowns" not in k218:
        errors.append("sect218 stake loud missing")
    # Map/Special-slot audit.
    gen += 1
    if "special = (Map)" not in rules and "special += Map" not in rules:
        errors.append("rules.ink Map free missing (New/Vet)")
    gen += 1
    if "LIST_COUNT(special)" not in tables.get(340, ""):
        errors.append("sect340 Special handling missing")
    # Vague-label sweep (no Use-it without noun).
    for sid, k in sorted(tables.items()):
        for pat in (r"\[Use it\.", r"\[Show it\.", r"\[Throw it ",
                    r"\[Do not wish to use it\.\]"):
            if re.search(pat, k):
                errors.append(f"sect{sid} vague label remains ({pat})")
                break
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p12: explicit patched={sorted(patched)} skipped={sorted(skipped)} generic={gen} (audit-only)")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p12: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
