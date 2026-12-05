#!/usr/bin/env python3
"""P12 review4 (single-potion consume + slots/labels) for Book 9.

Explicit fix: 29 BluePills->Sabito convert (raw: the vial IS the
Sabito, single Backpack slot; P2 granted Sabito 2 doses without
clearing BluePills, double-counting pack_used). Convert clears
BluePills when Sabito is granted (harmless no-op if pills absent).
Explicit fix: 273 Firesphere/Map steal legs (P2 stole dedicated VARs
then fell to Backpack, skipping pocket Specials; 201/261 parity —
steal Specials before Backpack per raw second-Special rule).

Single-consume audit (B8-P12 parity, linear knots run once):
- 25 Sabito: {>0} consume 1 + loud + {==0} fuzz-safe fallback.
- Laumspur: win-only single offer per combat knot (38 knots, 309
  single post after 3rd); offer loop drinks while hurt, keeps rest.
- Boza: cap1 souvenir, no consume section (deferred multi-flask:
  needs count VAR + slots, no source consume; fuzz-safe).

Slot/label audit: Map free (New/Vet) + 201/261/273 handling, Quiver
Special slung arrows uncapped, no vague Use-it/Show-it/Throw-it
labels remain (206 Offer-it keeps old-man noun context).

Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + divert targets + markers).
Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P12:` skip explicit ops.
Fails loudly (exit 1) if missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK09 = HERE.parent
FULL = BOOK09 / "build" / "full"
CHUNKS = book_paths(BOOK09).chunks
RULES = BOOK09 / "rules.ink"

MARKER = "// P12:"

PATCHES = {
    29: [("str",
          "{ has_backpack == 1 and pack_used() < 8 and b9_sabito_doses == 0:\n"
          "    ~ b9_sabito_doses = 2",
          "{ has_backpack == 1 and pack_used() < 8 and b9_sabito_doses == 0:\n"
          "    // P12: BluePills convert (identified as Sabito, single slot)\n"
          "    ~ b9_has_bluepills = 0\n"
          "    ~ b9_sabito_doses = 2")],
    273: [("str",
           "{ stole273 == 0:\n"
           "    ~ temp _p273 = b9_remove_one_pack_item()",
           "// P12: Firesphere/Map steal legs (201 parity; else Backpack)\n"
           "{ stole273 == 0 and special ? Firesphere:\n"
           "    ~ special -= Firesphere\n"
           "    ~ stole273 = 1\n"
           "    **Stolen: Firesphere.**\n"
           "}\n"
           "{ stole273 == 0 and LIST_COUNT(special) > 0:\n"
           "    ~ special -= Map\n"
           "    ~ stole273 = 1\n"
           "    **Stolen: Special Item.**\n"
           "}\n"
           "{ stole273 == 0:\n"
           "    ~ temp _p273 = b9_remove_one_pack_item()")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P12 marker (bug)",
                              draft_hint="run draft.py --book 09 first")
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
    # Explicit verify.
    k29 = tables.get(29, "")
    if "~ b9_has_bluepills = 0" not in k29:
        errors.append("sect29 BluePills convert missing")
    if "~ b9_sabito_doses = 2" not in k29:
        errors.append("sect29 Sabito grant missing")
    # Sabito chain verify (155 loot + 29 ID + 289 gate + 25 consume).
    if "~ b9_has_bluepills = 1" not in tables.get(155, ""):
        errors.append("sect155 BluePills loot missing")
    if "b9_sabito_doses > 0" not in tables.get(289, ""):
        errors.append("sect289 Sabito gate missing")
    k25 = tables.get(25, "")
    if "b9_sabito_doses = b9_sabito_doses - 1" not in k25:
        errors.append("sect25 Sabito consume missing")
    if "Used 1 Sabito dose. Left:" not in k25:
        errors.append("sect25 Sabito loud missing")
    if "No Sabito dose to use." not in k25:
        errors.append("sect25 Sabito 0-fallback missing (fuzz-safe)")
    # Laumspur single-offer verify (win-only, 1x per combat knot).
    combat_sids = [3, 10, 32, 36, 46, 82, 85, 86, 97, 98, 104, 116, 119,
                   127, 128, 129, 148, 166, 182, 188, 191, 214, 217, 220,
                   238, 244, 249, 254, 260, 277, 285, 301, 308, 309, 316,
                   322, 327, 336]
    for sid in combat_sids:
        k = tables.get(sid, "")
        n = k.count("offer_laumspur_potion")
        if n != 1:
            errors.append(f"sect{sid} laumspur offer count {n} (want 1x win-only)")
        if 'combat_result == "win"' not in k:
            errors.append(f"sect{sid} laumspur win-only gate missing")
    # Offer loop audit (drinks while hurt, keeps rest, dead/full guards).
    for frag in ('{ lw_dead == 1:', '{ laumspur_potion <= 0:',
                 '{ lw_end >= lw_end_max:', '[Drink Laumspur Potion]',
                 '[Keep Laumspur Potion]', 'drink_laumspur_potion()'):
        if frag not in rules:
            errors.append(f"rules.ink laumspur loop missing {frag!r}")
    # Boza cap1 verify (deferred multi-flask: souvenir, no consume).
    k331 = tables.get(331, "")
    if "b9_has_boza == 0" not in k331:
        errors.append("sect331 Boza cap1 gate missing")
    if "Bought Flask of Boza. Gold:" not in k331:
        errors.append("sect331 Boza loud missing")
    # Map/Special-slot audit.
    if "special = (Map)" not in rules and "special += Map" not in rules:
        errors.append("rules.ink Map free missing (New/Vet)")
    for sid in (201, 261, 273):
        if "LIST_COUNT(special)" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Special handling missing")
    # Vague-label sweep (no Use-it/Show-it/Throw-it without noun).
    for sid, k in sorted(tables.items()):
        for pat in (r"\[Use it\.", r"\[Show it\.", r"\[Throw it ",
                    r"\[Do not wish to use it\.\]"):
            if re.search(pat, k):
                errors.append(f"sect{sid} vague label remains ({pat})")
    # 206 Offer-it keeps old-man noun context (honest, Meal gate).
    if "[Offer it to the old man.]" not in tables.get(206, ""):
        errors.append("sect206 Offer label missing (kept honest)")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p12: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p12: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
