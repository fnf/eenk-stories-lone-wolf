#!/usr/bin/env python3
"""P11 review3 (Sword/Ring/Mirror equivalents + combat/loud) for Book 9.

Item-gate equivalents (B8 Sword/Lodestone/Pass parity): Sommerswerd
207/258/307/324, Psychic Ring 67/210, Vashna 210, Mirror 130/133,
Invitation 100/193 (P10), light gates, Rope 173, Sabito 289, Meal 206
— all gated + open fallbacks, no invented diverts (P2/P10, verified).

Explicit fixes: Fireseed label nouns (B8 P9 Throw-it parity):
- 171 "Throw it into the hole." -> "Throw a Fireseed into the hole."
- 313/349 "Throw it down the stairs." -> "Throw a Fireseed down the
  stairs." (gate context + noun honesty, <=85).

Combat audit: END-revert on save knots (82/104/244 restore on
dead/timeout/fallthrough), 309 sequential +2 from 2nd + single
heal-post, 316 force-unarmed whole, 166 Screen+2 gate, flag resets in
rules combat fns (double/psi/venom/unarmed/noshield).

Kept (audited no-change): 281 Psi-screen approach open (bonus gated
at 166, fuzz-safe); 87 Ring auto-take (pure-benefit pocket, linear);
42-style bulk takes; 4/161-style FP n/a (all Bow legs have open
fallbacks or arrow-safe erases).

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
BOOK09 = HERE.parent
FULL = BOOK09 / "build" / "full"
CHUNKS = book_paths(BOOK09).chunks
RULES = BOOK09 / "rules.ink"

MARKER = "// P11:"

PATCHES = {
    171: [("str",
           "+ {b9_fireseeds > 0} [Throw it into the hole.] **Throw it into the hole.** -> sect106",
           "// P11: label noun (Fireseed gate)\n"
           "+ {b9_fireseeds > 0} [Throw a Fireseed into the hole.] **Throw a Fireseed into the hole.** -> sect106")],
    313: [("str",
           "+ {b9_fireseeds > 0} [Throw it down the stairs.] **Throw it down the stairs.** -> sect106",
           "// P11: label noun (Fireseed gate)\n"
           "+ {b9_fireseeds > 0} [Throw a Fireseed down the stairs.] **Throw a Fireseed down the stairs.** -> sect106")],
    349: [("str",
           "+ {b9_fireseeds > 0} [Throw it down the stairs.] **Throw it down the stairs.** -> sect106",
           "// P11: label noun (Fireseed gate)\n"
           "+ {b9_fireseeds > 0} [Throw a Fireseed down the stairs.] **Throw a Fireseed down the stairs.** -> sect106")],
}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P11 marker (bug)",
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
    if "[Throw a Fireseed into the hole.]" not in tables.get(171, ""):
        errors.append("sect171 Fireseed noun label missing")
    for sid in (313, 349):
        if "[Throw a Fireseed down the stairs.]" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Fireseed noun label missing")
    # Sword-gate equivalents verify (gate + fallback + diverts).
    for sid, tgt, fb in ((207, 336, 67), (258, 48, 210), (307, 27, 152),
                         (324, 295, 152)):
        k = tables.get(sid, "")
        if "has_sommerswerd() == 1" not in k:
            errors.append(f"sect{sid} Sword gate missing")
        if f"-> sect{tgt}" not in k or f"-> sect{fb}" not in k:
            errors.append(f"sect{sid} Sword diverts {tgt}/{fb} missing")
    # Ring/Vashna/Mirror equivalents verify.
    for sid, frag, divs in ((67, "b9_fireseeds > 0", (16, 214, 277)),
                            (67, "b9_has_psychic_ring == 1", (16, 214, 277)),
                            (210, "b9_has_psychic_ring == 1", (188, 79, 20)),
                            (210, "b9_has_vashna == 1", (188, 79, 20)),
                            (130, "b9_has_mirror == 1", (237,)),
                            (133, "b9_has_mirror == 1", (237,)),
                            (173, "pack ? Rope", (7,)),
                            (289, "b9_sabito_doses > 0", (25, 329)),
                            (206, "meals > 0", (123,))):
        k = tables.get(sid, "")
        if frag not in k:
            errors.append(f"sect{sid} item gate missing ({frag})")
        for d in divs:
            if f"-> sect{d}" not in k and f"-> meal{d}" not in k:
                # 206 Meal leg routes via meal206 subknot -> sect271.
                if not (sid == 206 and d == 123):
                    errors.append(f"sect{sid} divert {d} missing")
    if "-> sect271" not in tables.get(206, ""):
        errors.append("sect206 Meal divert 271 missing (via meal206)")
    # Light gates verify (94/171/197/282/313/349).
    for sid in (94, 171, 197, 282, 313, 349):
        if "b9_has_light() == 1" not in tables.get(sid, ""):
            errors.append(f"sect{sid} light gate missing")
    # Fireseed consumes verify (16 + 106, 0-floor + loud).
    for sid in (16, 106):
        k = tables.get(sid, "")
        if "b9_fireseeds = b9_fireseeds - 1" not in k:
            errors.append(f"sect{sid} Fireseed consume missing")
        if "Threw Fireseed. Left:" not in k:
            errors.append(f"sect{sid} Fireseed loud missing")
    # Combat END-revert verify (save knots restore all exits).
    for sid, var, n in ((82, "b9_saved82", 3), (104, "b9_saved104", 3),
                        (244, "b9_saved244", 3)):
        k = tables.get(sid, "")
        if f"~ {var} = lw_cs" not in k:
            errors.append(f"sect{sid} save {var} missing")
        got = k.count(f"~ lw_cs = {var}")
        if got != n:
            errors.append(f"sect{sid} restore {var} count {got} (want {n}x dead/timeout/fallthrough)")
    # 309 sequential: 3 combats + single heal-post + loud pre-8 (P9).
    k309 = tables.get(309, "")
    if k309.count("-> combat") + k309.count("-> combat_temp") < 3:
        errors.append("sect309 sequential 3 combats missing")
    if k309.count("end_section_healing(1)") != 1:
        errors.append("sect309 heal-post count != 1x (want single after 3rd)")
    if "Lost 8 END. (END:" not in k309:
        errors.append("sect309 pre-8 loud missing (P9)")
    # 316 force-unarmed + 166 Screen bonus verify.
    if "~ b9_force_unarmed = 1" not in tables.get(316, ""):
        errors.append("sect316 force-unarmed missing")
    if "b9_has_disc(PsiScreen)" not in tables.get(166, ""):
        errors.append("sect166 Screen bonus gate missing")
    # Rules flag-reset audit (all combat fns reset on exits).
    for frag, want_min in (("~ double_eloss = 0", 5),
                           ("~ b9_psi_immune = 0", 5),
                           ("~ b9_force_unarmed = 0", 5),
                           ("~ b9_venom_mult = 0", 5),
                           ("~ b9_unarmed_rounds = 0", 5),
                           ("~ b9_no_shield_rounds = 0", 5)):
        got = rules.count(frag)
        if got < want_min:
            errors.append(f"rules.ink reset {frag!r} count {got} (want >={want_min})")
    # Kept-verify: 281 open + 166 gate (documented), 87 Ring take.
    if "+ [Raise your Psi-screen and approach the shadow.]" not in tables.get(281, ""):
        errors.append("sect281 open approach missing (kept by design)")
    if "~ b9_has_psychic_ring = 1" not in tables.get(87, ""):
        errors.append("sect87 Ring take missing")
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
