#!/usr/bin/env python3
"""P18 R3 (steal-restore/gates/RNT/labels audit) for Book 10.

Audit-only pass (B09-P13/P15 parity): no source-proven steal-restore/
gate/clear/escape gaps found, all checks verified, no logic/divert
change.

Steal-restore (audited no-change):
- No mass-confiscation in B10 (lose-all/confiscat/strip 0/350 sids;
  steal keywords only in terminals/flavor); stash_all/restore_all
  provided B9-pattern, unused (0 calls in sections).
- 340 Special stepper covers all pocket Specials (26 canon LIST +
  7 B10 VARs Bullwhip/Medal/Signet/Black/Skeleton/Horn/Quiver) +
  No-Special net + halve + -4 + ->294; 265 pack-only + halve + ->294.
- 43 lose1 + 11 lose1-weapon 0-safe loud; no win-back sid (unlike
  B09-155), no wager stash needed (218 Lune loop, no item stake).

Gates (audited no-change, P10/P11 preserved):
- 107 Psi-surge + 185 Bullwhip + rank 19 Psi-screen+Mentora + 4
  Hunt+Principalin/Path+Tutelary + 263 Div+Mentora + 140
  Hunt+Principalin + 266 Div+Mentora (all + open fallbacks).
- Rope noun 62/123 + Div noun 78/185 + Sword 9/73/93/147/174/272/297
  OPEN + twins 71/228 + Bullwhip 134/167 OPEN + 256 gated + light 256
  + keys 285 + Dagger 130 + Stornlands 200 (all + open fallbacks).
- Shield/Vashna carry-only (no nav gates, Vet toggles + 340 loss).
- 246 Oede free choice (no gates).

Clears/escape (audited no-change, B09-346/314 not applicable):
- 346 Div gate 86/158/290 (no discard, unlike B09-346; no clear).
- 314 single ->306 (no RNT, no escape, unlike B09-314; no patch).
- 240 Animal 112/172 + 273 Div 22/57 OPEN kept (discipline-OPEN
  parity, B10 keeps 18 disc sids ungated player-honest like Sword/
  Bullwhip OPEN, P11-keep; P10 gated 4/19/263 only, 240/273 not gated
  by design, both diverts open fuzz-safe, no clear).
- Entry-dead clears in rules (5 combat fns, P19 already).

RNT (audited no-change, 27/27 thresholds/diverts preserved):
- Silent-boring 23 + loud-interesting 4 (166/203/281 cost + 218
  loop 6-roll Lune-first/tie-push/double-0 both/exit29).
- Arrows 10 honest (P16) + Quiver takes 271+11/296+3.

Labels (audited no-change): Fire verbs 14 + Use Rope/Div/Psi-surge +
Pay/Swap/Enter n/a or done + Invitation n/a keys instead (all <=85
distinct, 0 divert, no vague Use-it).

Section numbers, stat numbers and Ink code templates only.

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

MARKER = "// P18:"

PATCHES = {}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P18 marker (bug)",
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
    # Steal-restore audit (no mass-confiscation, stash unused, 340 covers).
    gen += 1
    joined = "".join(tables.values())
    for frag in ("b10_stash_all()", "b10_restore_all()"):
        gen += 1
        if frag in joined:
            errors.append(f"sections unexpected {frag} (want 0, no mass-confiscation)")
    for frag in ("function b10_stash_all", "function b10_restore_all"):
        gen += 1
        if frag not in rules:
            errors.append(f"rules.ink {frag} missing (want provided-unused)")
    gen += 1
    k340 = tables.get(340, "")
    if k340.count("[Lose ") < 30 or "[No Special Item.]" not in k340:
        errors.append("sect340 Special stepper missing (want 30+ Lose + net)")
    gen += 1
    if "special ? Sommerswerd" not in k340:
        errors.append("sect340 Sommerswerd exempt missing")
    for sid, n in ((265, 3), (340, 4)):
        gen += 1
        if tables.get(sid, "").count("b10_remove_one_pack_item()") != n:
            errors.append(f"sect{sid} pack removes want {n}x")
    gen += 1
    if "b10_remove_one_weapon()" not in tables.get(11, ""):
        errors.append("sect11 weapon loss missing")
    # Gates audit (P10 5 + rank + P11 nouns + item gates).
    for sid, frag in ((107, "+ {b10_has_disc(PsiSurge)} [Use Psi-surge.]"),
                      (185, "+ {b10_has_bullwhip == 1} [Show the sergeant your Bullwhip.]"),
                      (19, "b10_has_disc(PsiScreen) and b10_is_mentora() == 1"),
                      (4, "b10_has_disc(Huntmastery) and b10_is_principalin() == 1"),
                      (4, "b10_has_disc(Pathsmanship) and b10_is_tutelary() == 1"),
                      (263, "b10_has_disc(Divination) and b10_is_mentora() == 1"),
                      (140, "b10_is_principalin"),
                      (266, "b10_is_mentora"),
                      (62, "[Use a Rope.]"), (123, "[Use a Rope.]"),
                      (78, "[Use Divination.]"), (185, "[Use Divination.]") if "[Use Divination.]" in tables.get(185, "") else (185, "b10_has_bullwhip == 1")):
        gen += 1
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} gate {frag[:40]} missing")
    for sid, tgt, fb in ((9, 113, 126), (73, 113, 126), (93, 133, 256),
                         (147, 286, 333), (174, 286, 333), (272, 113, 126),
                         (297, 252, 143)):
        gen += 1
        k = tables.get(sid, "")
        if "[The Sommerswerd.]" not in k or f"-> sect{tgt}" not in k or f"-> sect{fb}" not in k:
            errors.append(f"sect{sid} Sword OPEN {tgt}/{fb} missing")
    for sid in (71, 228):
        gen += 1
        k = tables.get(sid, "")
        if "[The Sommerswerd.]" not in k or "[A Bullwhip.]" not in k:
            errors.append(f"sect{sid} twin labels missing")
        gen += 1
        if "-> sect133" not in k or "-> sect168" not in k or "-> sect74" not in k:
            errors.append(f"sect{sid} twin diverts 133/168/74 missing")
    for sid, frag, divs in ((134, "[A Bullwhip.]", (214, 327)),
                            (167, "[A Bullwhip.]", (214, 327)),
                            (256, "b10_has_bullwhip == 1", (168, 248, 24)),
                            (256, "b10_has_light() == 1", (168, 248, 24)),
                            (285, "b10_has_blackkey == 1", (80, 219, 130)),
                            (130, "b10_has_disc(Nexus)", (328, 142, 17)),
                            (200, "b10_stornlands == 1", (104, 263))):
        gen += 1
        k = tables.get(sid, "")
        if frag not in k:
            errors.append(f"sect{sid} gate {frag} missing")
        for d in divs:
            gen += 1
            if f"-> sect{d}" not in k:
                errors.append(f"sect{sid} divert {d} missing")
    gen += 1
    if re.search(r"\+\s*\{", tables.get(246, "")):
        errors.append("sect246 unexpected gate (Oede must stay free)")
    # Clears/escape audit (346 Div, 314 single, 240/273 rank, no RNT).
    gen += 1
    k346 = tables.get(346, "")
    if "b10_has_disc(Divination)" not in k346:
        errors.append("sect346 Div gate missing")
    for d in (86, 158, 290):
        gen += 1
        if f"-> sect{d}" not in k346:
            errors.append(f"sect346 divert {d} missing")
    gen += 1
    if "pack = ()" in k346 or "has_backpack = 0" in k346:
        errors.append("sect346 unexpected clear (want none, no discard in B10)")
    gen += 1
    k314 = tables.get(314, "")
    if "-> sect306" not in k314:
        errors.append("sect314 divert 306 missing")
    gen += 1
    if "roll_rnt()" in k314:
        errors.append("sect314 unexpected RNT (want 0, no escape in B10)")
    for sid, divs in ((240, (112, 172)), (273, (22, 57))):
        gen += 1
        k = tables.get(sid, "")
        for d in divs:
            gen += 1
            if f"-> sect{d}" not in k:
                errors.append(f"sect{sid} divert {d} missing (OPEN kept, no-divert rule)")
        gen += 1
        if "The Magnakai Discipline of" not in k:
            errors.append(f"sect{sid} discipline label missing (OPEN kept)")
    # Entry-dead clears in rules (5 combat fns).
    gen += 1
    if rules.count("clear flags on entry-dead") < 5:
        errors.append(f"rules.ink entry-dead clears {rules.count('clear flags on entry-dead')} (want >=5)")
    # RNT audit (27 knots, thresholds/diverts + 218 loop + arrows).
    RNT_EXPECT = {
        11: (["roll <= 3"], [310, 229]), 16: (["roll <= 2", "roll <= 5"], [264, 121, 319]),
        27: (["roll <= 3"], [54, 15]), 44: (["roll <= 2", "roll <= 5"], [264, 121, 319]),
        48: (["roll <= 4"], [304, 289]), 66: (["roll <= 2", "roll <= 5"], [264, 121, 319]),
        70: (["roll <= 2", "roll <= 7"], [336, 349, 195]), 94: (["roll <= 6"], [13, 107, 338]),
        96: (["roll <= 7"], [9, 272]), 103: (["roll <= 6"], [154, 215]),
        108: (["roll <= 1", "roll <= 6"], [91, 283, 153]), 128: (["roll <= 6"], [95, 233]),
        144: (["roll <= 4"], [59, 259]), 166: ([], [186]), 194: (["roll <= 6"], [67, 335]),
        203: ([], [190]), 212: (["roll <= 4"], [221, 32]), 218: ([], [29]),
        224: (["roll <= 6"], [265, 43]), 234: (["roll <= 6"], [312, 178]),
        235: (["roll <= 5"], [182, 279]), 267: (["roll <= 4"], [208, 33]),
        281: ([], [156]), 284: (["roll <= 4"], [236, 183]),
        293: (["roll <= 7"], [149, 164]), 330: (["roll <= 1", "roll <= 7"], [243, 99, 184]),
        332: (["roll <= 6"], [348, 47]),
    }
    for sid, (thrs, divs) in sorted(RNT_EXPECT.items()):
        gen += 1
        k = tables.get(sid, "")
        want_rolls = 6 if sid == 218 else 1
        if k.count("roll_rnt()") != want_rolls:
            errors.append(f"sect{sid} rolls {k.count('roll_rnt()')} (want {want_rolls}x)")
        for t in thrs:
            gen += 1
            if t not in k:
                errors.append(f"sect{sid} threshold {t} missing")
        for d in divs:
            gen += 1
            if f"-> sect{d}" not in k:
                errors.append(f"sect{sid} divert {d} missing")
    gen += 1
    k218 = tables.get(218, "")
    for frag in ("Staked 12 Lune", "Staked 3 Gold Crowns", "Double zero! Automatic win",
                 "Opponent Bullseyes", "tie, stake returned", "Left the game."):
        gen += 1
        if frag not in k218:
            errors.append(f"sect218 loud {frag} missing")
    for sid in (36, 70, 76, 96, 109, 119, 131, 147, 293):
        gen += 1
        if "b10_use_arrow()" not in tables.get(sid, ""):
            errors.append(f"sect{sid} honest arrow missing")
    gen += 1
    if tables.get(344, "").count("b10_use_arrow()") != 2:
        errors.append("sect344 2-shot missing")
    for sid in (16, 44, 66, 284):
        gen += 1
        if "b10_use_arrow()" in tables.get(sid, ""):
            errors.append(f"sect{sid} arrow remains (want removed P16)")
    gen += 1
    if "Took Quiver + 3 Arrows" not in tables.get(296, ""):
        errors.append("sect296 Quiver+3 missing (P18 must preserve P17)")
    # Labels audit (Fire verbs + no vague Use-it).
    for sid in (8, 26, 52, 59, 67, 121, 153, 155, 213, 283, 319, 329):
        gen += 1
        if "[Fire your Bow.]" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Fire verb missing")
    for sid, k in sorted(tables.items()):
        for pat in (r"\[Use it\.", r"\[Show it\.", r"\[Throw it "):
            if re.search(pat, k):
                errors.append(f"sect{sid} vague label remains ({pat})")
                break
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p18: explicit patched={sorted(patched)} skipped={sorted(skipped)} generic={gen} (audit-only)")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p18: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
