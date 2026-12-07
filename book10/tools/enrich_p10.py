#!/usr/bin/env python3
"""P10 review2 (discipline/rank/item gates + caps/flags) for Book 10.

Fixes P2 deferred gates (source-proven, fuzz-safe via open fallbacks):
- 107 Psi-surge gate + noun label (raw discipline choice; P2 ungated
  vague Use-it; 180/316 open).
- 185 Bullwhip show gate (raw possession implied; P2 ungated Show-it;
  302/198 open).
- 19 Psi-screen+Mentora rank (raw rank required; P2 ungated).
- 4 Hunt+Principalin / Path+Tutelary rank (raw ranks required; P2
  ungated; labels gain rank honesty, 108 open).
- 263 Div+Mentora rank (raw rank required; P2 ungated).

Pack edge + nothing-net audit (no patch, verified safe):
- 265 lose3 + 340 lose4 via 0-safe b10_remove_one_pack_item (empty
  returns 0, counts loud; no B9-91 halve edge, deterministic removes
  leave 1->0 correctly).
- 340 Special stepper has No-Special-Item net (empty-kit ->294 same
  divert as all lose legs; raw assumes possession).

Generic audit (caps/flags/gates, B9-P10 parity): Action Chart limits
in rules offers/shops/steppers (2 weapons incl Bow, 8 backpack incl
meals, 50GC pouch, Quiver/arrow, Laumwort pocket, Lune/Kika side),
stash/restore roundtrip fns, no fully-gated knots, labels <=85.

Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + divert targets + markers).
Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P10:` skip explicit ops.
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

MARKER = "// P10:"

PATCHES = {
    4: [("str",
          "+ [The Magnakai Discipline of Huntmastery.] **The Magnakai Discipline of Huntmastery.** -> sect324",
          "// P10: Hunt+Principalin rank gate (108 open)\n"
          "+ {b10_has_disc(Huntmastery) and b10_is_principalin() == 1} [The Magnakai Discipline of Huntmastery and have reached the rank of Principalin.] **The Magnakai Discipline of Huntmastery and have reached the rank of Principalin.** -> sect324"),
        ("str",
          "+ [The Magnakai Discipline of Pathsmanship.] **The Magnakai Discipline of Pathsmanship.** -> sect241",
          "// P10: Path+Tutelary rank gate (108 open)\n"
          "+ {b10_has_disc(Pathsmanship) and b10_is_tutelary() == 1} [The Magnakai Discipline of Pathsmanship and have reached the rank of Tutelary.] **The Magnakai Discipline of Pathsmanship and have reached the rank of Tutelary.** -> sect241")],
    19: [("str",
          "+ [The Magnakai Discipline of Psi-screen and have reached the Kai rank of Mentora.] **The Magnakai Discipline of Psi-screen and have reached the Kai rank of Mentora.** -> sect93",
          "// P10: Psi-screen+Mentora rank gate (228 open)\n"
          "+ {b10_has_disc(PsiScreen) and b10_is_mentora() == 1} [The Magnakai Discipline of Psi-screen and have reached the Kai rank of Mentora.] **The Magnakai Discipline of Psi-screen and have reached the Kai rank of Mentora.** -> sect93")],
    107: [("str",
           "+ [Use it.] **Use it.** -> sect139",
           "// P10: Psi-surge gate + label noun (180/316 open)\n"
           "+ {b10_has_disc(PsiSurge)} [Use Psi-surge.] **Use Psi-surge.** -> sect139")],
    185: [("str",
           "+ [Show the sergeant your Bullwhip.] **Show the sergeant your Bullwhip.** -> sect159",
           "// P10: Bullwhip possession gate (302/198 open, label kept)\n"
           "+ {b10_has_bullwhip == 1} [Show the sergeant your Bullwhip.] **Show the sergeant your Bullwhip.** -> sect159")],
    263: [("str",
           "+ [The Magnakai Discipline of Divination and have reached the rank of Mentora.] **The Magnakai Discipline of Divination and have reached the rank of Mentora.** -> sect298",
           "// P10: Div+Mentora rank gate (116 open)\n"
           "+ {b10_has_disc(Divination) and b10_is_mentora() == 1} [The Magnakai Discipline of Divination and have reached the rank of Mentora.] **The Magnakai Discipline of Divination and have reached the rank of Mentora.** -> sect298")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P10 marker (bug)",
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
    # Explicit verify.
    k4 = tables.get(4, "")
    if "b10_has_disc(Huntmastery) and b10_is_principalin() == 1" not in k4:
        errors.append("sect4 Hunt+Principalin gate missing")
    if "b10_has_disc(Pathsmanship) and b10_is_tutelary() == 1" not in k4:
        errors.append("sect4 Path+Tutelary gate missing")
    for d in (324, 241, 108):
        if f"-> sect{d}" not in k4:
            errors.append(f"sect4 divert {d} missing (no-divert rule)")
    if "b10_has_disc(PsiScreen) and b10_is_mentora() == 1" not in tables.get(19, ""):
        errors.append("sect19 Psi-screen+Mentora gate missing")
    for d in (93, 228):
        if f"-> sect{d}" not in tables.get(19, ""):
            errors.append(f"sect19 divert {d} missing (no-divert rule)")
    if "+ {b10_has_disc(PsiSurge)} [Use Psi-surge.]" not in tables.get(107, ""):
        errors.append("sect107 Psi-surge gate+noun missing")
    for d in (139, 180, 316):
        if f"-> sect{d}" not in tables.get(107, ""):
            errors.append(f"sect107 divert {d} missing (no-divert rule)")
    if "+ {b10_has_bullwhip == 1} [Show the sergeant your Bullwhip.]" not in tables.get(185, ""):
        errors.append("sect185 Bullwhip gate missing")
    for d in (302, 159, 198):
        if f"-> sect{d}" not in tables.get(185, ""):
            errors.append(f"sect185 divert {d} missing (no-divert rule)")
    if "b10_has_disc(Divination) and b10_is_mentora() == 1" not in tables.get(263, ""):
        errors.append("sect263 Div+Mentora gate missing")
    for d in (298, 116):
        if f"-> sect{d}" not in tables.get(263, ""):
            errors.append(f"sect263 divert {d} missing (no-divert rule)")
    # P9 Bow preserved.
    for sid in (8, 22, 26, 52, 59, 67, 121, 153, 155, 213, 283, 319, 329):
        if "b10_bow_held() == 1 and b10_arrows >= 1" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Bow strict missing (P10 must preserve P9)")
    # Pack edge audit (265 lose3 + 340 lose4 0-safe, counts loud).
    gen_checks = 0
    for sid, n in ((265, 3), (340, 4)):
        gen_checks += 1
        k = tables.get(sid, "")
        if k.count("b10_remove_one_pack_item()") != n:
            errors.append(f"sect{sid} pack removes {k.count('b10_remove_one_pack_item()')} (want {n}x)")
        gen_checks += 1
        if "Lost {" not in k and "Lost %d" % n not in k and "Backpack Items" not in k:
            errors.append(f"sect{sid} pack loss loud missing")
    gen_checks += 1
    if "~ gold = gold / 2" not in tables.get(265, "") or "~ gold = gold / 2" not in tables.get(340, ""):
        errors.append("sect265/340 pouch halve missing")
    # Nothing-net audit (340 No-Special fallback + same divert).
    gen_checks += 1
    k340 = tables.get(340, "")
    if "[No Special Item.]" not in k340 or "No Special Item to lose." not in k340:
        errors.append("sect340 nothing-to-lose fallback missing")
    gen_checks += 1
    if "-> sect294" not in k340:
        errors.append("sect340 divert 294 missing (no-divert rule)")
    # Generic caps audit (rules.ink Action Chart limits).
    for need in ("function b10_weapons_total", "pack_used() + 1 <= 8",
                 "pack_used() > 8", "b10_offer_weapon",
                 "=== b10_offer_bow ===", "function b10_bow_held",
                 "function b10_use_arrow", "function b10_stash_all",
                 "function b10_restore_all",
                 "function b10_remove_one_pack_item",
                 "function b10_remove_one_weapon",
                 "function b10_has_light"):
        gen_checks += 1
        if need not in rules:
            errors.append(f"rules.ink caps/flags missing {need}")
    # Pouch cap50 + Lune/Kika side-pouches + Quiver/Laumwort pocket in rules.
    for need in ("b10_safekept", "b10_lune", "b10_kika", "b10_arrows = 6",
                 "b10_laumwort", "b10_has_quiver"):
        gen_checks += 1
        if need not in rules:
            errors.append(f"rules.ink pouch/pocket missing {need}")
    # No fully-gated knots (every choice knot keeps an open or roll leg).
    gated_only = []
    for sid, k in sorted(tables.items()):
        choices = [ln.strip() for ln in k.splitlines()
                   if ln.strip().startswith("+ ") and "->" in ln]
        if not choices:
            continue
        if all(re.match(r"\+\s*\{", c) for c in choices):
            if "roll" not in k or "roll_rnt()" not in k:
                # 340 Special stepper: all-conditional but has No-Special net (open when empty).
                if sid == 340 and "[No Special Item.]" in k:
                    continue
                gated_only.append(sid)
    gen_checks += 1
    if gated_only:
        errors.append(f"fully-gated knots (want none): {gated_only}")
    # Discipline-gate spot audit (P2+P10 rank gates carry rank checks).
    for sid, frag in ((4, "b10_is_principalin"), (4, "b10_is_tutelary"),
                      (19, "b10_is_mentora"), (107, "b10_has_disc(PsiSurge)"),
                      (140, "b10_is_principalin"), (263, "b10_is_mentora"),
                      (266, "b10_is_mentora")):
        gen_checks += 1
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} rank/disc gate missing {frag}")
    # RNT auto-divert gates (94 Solaris->13) preserved.
    gen_checks += 1
    k94 = tables.get(94, "")
    if "-> sect13" not in k94 or "b10_has_solaris" not in k94:
        errors.append("sect94 Solaris auto-divert 13 missing")
    # Gated verify (130 Nexus+Dagger + 256 Bullwhip+light + Bow 36/131).
    for sid, frags in ((130, ("b10_has_disc(Nexus)", "weapons ? Dagger")),
                       (256, ("b10_has_bullwhip == 1", "b10_has_light() == 1"))):
        for frag in frags:
            gen_checks += 1
            if frag not in tables.get(sid, ""):
                errors.append(f"sect{sid} gate missing ({frag})")
    gen_checks += 1
    if "b10_bow_held() == 1 and b10_arrows >= 1" not in tables.get(121, ""):
        errors.append("sect121 Bow gate to 36 missing")
    gen_checks += 1
    if "b10_bow_held() == 1 and b10_arrows >= 1" not in tables.get(283, ""):
        errors.append("sect283 Bow gate to 131 missing")
    # Keep-free verify (246 Oede free choice, no gates).
    gen_checks += 1
    k246 = tables.get(246, "")
    if re.search(r"\+\s*\{", k246):
        errors.append("sect246 unexpected gate (Oede must stay free choice)")
    # Label audit for touched sids.
    for sid in sorted(PATCHES):
        txt = tables.get(sid, "")
        labs = []
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+ ") and "[" in s and "->" in s:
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
    print(f"p10: explicit patched={sorted(patched)} skipped={sorted(skipped)} generic={gen_checks}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p10: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
