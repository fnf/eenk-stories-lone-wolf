#!/usr/bin/env python3
"""P11 review3 (Rope/Div nouns + item gates + combat-revert) for Book 10.

Item-gate equivalents (B9 Sword/Ring/Mirror parity): Sommerswerd
9/73/93/147/174/272/297 + twins 71/228, Bullwhip 134/167 + twin
71/228 + 256 gated, light 256, keys 285, Dagger 130/142,
Stornlands 200/306, Rope 62/123, Div 78/185 (P10) — gates as wired
(P2/P9/P10, verified) + open fallbacks, no invented diverts.

Explicit fixes: Rope/Div label nouns (B9 Fireseed parity):
- 62/123 "Use it." -> "Use a Rope." (Rope gate context).
- 78/185 "Use it." -> "Use Divination." (Div gate context).

Combat audit: CS-revert on save knots (28/245 restore on
dead/timeout/fallthrough 3x; 172 halve whole restore on win 1x,
dead ends game), flag resets in rules combat fns (double/psi/
venom/unarmed/noshield/nosword), Alether clears.

Kept (audited no-change): Sword/Bullwhip OPEN twins 71/228 + singles
9/73/93/134/147/167/174/272/297 (notices 71/228 + Neither/Do-not
fallbacks open, fuzz-safe honesty; gating would hide flavor for
Vet-carry rares, B10 keeps player-honest like discipline OPENs);
Shield/Vashna carry-only (no nav gates, Vet toggles + 340 loss legs);
246 Oede free choice.

Section numbers, stat numbers and Ink code templates only. Match
patterns avoid prose (Ink code context + divert targets + markers).
Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P11:` skip explicit ops.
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

MARKER = "// P11:"

PATCHES = {
    62: [("str",
          "+ {pack ? Rope} [Use it.] **Use it.** -> sect48",
          "// P11: label noun (Rope gate)\n"
          "+ {pack ? Rope} [Use a Rope.] **Use a Rope.** -> sect48")],
    78: [("str",
          "+ {b10_has_disc(Divination)} [Use it.] **Use it.** -> sect14",
          "// P11: label noun (Div gate)\n"
          "+ {b10_has_disc(Divination)} [Use Divination.] **Use Divination.** -> sect14")],
    123: [("str",
           "+ {pack ? Rope} [Use it.] **Use it.** -> sect48",
           "// P11: label noun (Rope gate)\n"
           "+ {pack ? Rope} [Use a Rope.] **Use a Rope.** -> sect48")],
    185: [("str",
           "+ {b10_has_disc(Divination)} [Use it.] **Use it.** -> sect302",
           "// P11: label noun (Div gate)\n"
           "+ {b10_has_disc(Divination)} [Use Divination.] **Use Divination.** -> sect302")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P11 marker (bug)",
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
    for sid in (62, 123):
        if "[Use a Rope.]" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Rope noun label missing")
    for sid in (78, 185):
        if "[Use Divination.]" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Div noun label missing")
    # P9/P10 preserved.
    for sid in (8, 22, 26, 52, 59, 67, 121, 153, 155, 213, 283, 319, 329):
        if "b10_arrows >=" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Bow strict missing (P11 must preserve P9)")
    if "+ {b10_has_disc(PsiSurge)} [Use Psi-surge.]" not in tables.get(107, ""):
        errors.append("sect107 Psi-surge missing (P11 must preserve P10)")
    # Sword-gate equivalents verify (OPEN kept + fallbacks + diverts).
    for sid, tgt, fb in ((9, 113, 126), (73, 113, 126), (93, 133, 256),
                         (147, 286, 333), (174, 286, 333), (272, 113, 126),
                         (297, 252, 143)):
        k = tables.get(sid, "")
        if "[The Sommerswerd.]" not in k:
            errors.append(f"sect{sid} Sword label missing")
        if f"-> sect{tgt}" not in k or f"-> sect{fb}" not in k:
            errors.append(f"sect{sid} Sword diverts {tgt}/{fb} missing")
        if "[Do not possess this Special Item.]" not in k:
            errors.append(f"sect{sid} Sword fallback missing (kept OPEN)")
    for sid in (71, 228):
        k = tables.get(sid, "")
        if "[The Sommerswerd.]" not in k or "[A Bullwhip.]" not in k:
            errors.append(f"sect{sid} Sword/Bullwhip labels missing")
        if "-> sect133" not in k or "-> sect168" not in k or "-> sect74" not in k:
            errors.append(f"sect{sid} twin diverts 133/168/74 missing")
    # Bullwhip/light/key/Dagger/Stornlands verify.
    for sid, frag, divs in ((134, "[A Bullwhip.]", (214, 327)),
                            (167, "[A Bullwhip.]", (214, 327)),
                            (256, "b10_has_bullwhip == 1", (168, 248, 24)),
                            (256, "b10_has_light() == 1", (168, 248, 24)),
                            (285, "b10_has_blackkey == 1", (80, 219, 130)),
                            (285, "b10_has_skeletonkey == 1", (80, 219, 130)),
                            (130, "b10_has_disc(Nexus)", (328, 142, 17)),
                            (130, "weapons ? Dagger", (328, 142, 17)),
                            (62, "pack ? Rope", (48, 317)),
                            (123, "pack ? Rope", (48, 317)),
                            (200, "b10_stornlands == 1", (104, 263))):
        k = tables.get(sid, "")
        if frag not in k:
            errors.append(f"sect{sid} item gate missing ({frag})")
        for d in divs:
            if f"-> sect{d}" not in k:
                errors.append(f"sect{sid} divert {d} missing")
    # Shield/Vashna carry-only (no nav gates, Vet + loss legs).
    if "Veteran: carry Shield?" not in rules or "Veteran: carry Dagger of Vashna?" not in rules:
        errors.append("rules.ink Shield/Vashna Vet toggles missing")
    if "special ? Shield" not in tables.get(340, ""):
        errors.append("sect340 Shield loss leg missing")
    # Combat CS-revert verify (save knots restore all exits).
    # Dec 11: sect28 moved to combat_win_branch_temp R1 delta (no lw_cs save).
    k28 = tables.get(28, "")
    if "combat_win_branch_temp(" not in k28 or "delta28" not in k28 or "saved28" in k28:
        errors.append("sect28 win_branch_temp R1 missing / saved28 remains")
    for sid, var, n in ((245, "saved245", 3),):
        k = tables.get(sid, "")
        if f"~ temp {var} = lw_cs" not in k:
            errors.append(f"sect{sid} save {var} missing")
        got = k.count(f"~ lw_cs = {var}")
        if got != n:
            errors.append(f"sect{sid} restore {var} count {got} (want {n}x dead/timeout/fallthrough)")
    k172 = tables.get(172, "")
    if "halve-END honest" in k172:
        # Post-P14: plain combat, no save (honest fix applied).
        if "saved172" in k172:
            errors.append("sect172 saved172 remains post-P14 (want removed)")
    else:
        # Pre-P14: halve-CS save/restore (P1 wiring, P14 fixes).
        if "~ temp saved172 = lw_cs" not in k172:
            errors.append("sect172 save saved172 missing")
        if k172.count("~ lw_cs = saved172") != 1:
            errors.append(f"sect172 restore count {k172.count('~ lw_cs = saved172')} (want 1x win)")
    if "-> sect217" not in k172:
        errors.append("sect172 divert 217 missing")
    # Rules flag-reset audit (all combat fns reset on exits).
    for frag, want_min in (("~ double_eloss = 0", 5),
                           ("~ b10_psi_immune = 0", 5),
                           ("~ b10_unarmed_rounds = 0", 5),
                           ("~ b10_no_shield = 0", 5),
                           ("~ b10_no_sword = 0", 5),
                           ("~ b10_alether_active = 0", 5)):
        got = rules.count(frag)
        if got < want_min:
            errors.append(f"rules.ink reset {frag!r} count {got} (want >={want_min})")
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
    print(f"p11: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p11: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
