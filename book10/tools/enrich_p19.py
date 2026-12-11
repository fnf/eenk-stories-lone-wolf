#!/usr/bin/env python3
"""P19 R4 (Laumspur honesty/display/clears/loud/label audit) for Book 10.

Audit-only pass (B09-P13/P15 parity): no source-proven Laumspur/
display/clear/loud/label gaps found, all checks verified, no
logic/divert change.

Laumspur honesty (audited no-change):
- Win-only single offer per combat knot (43 knots, 274 single post
  after 2nd; offer loop drinks while hurt, keeps rest, dead/full
  guards; no pre-combat, no in-section heals).
- Alether pre-combat single offer per block (44 blocks, 274 2x;
  swallowed +2 one combat, keeps rest).
- Laumwort take 276 (3 doses 1 slot) + meal fallback 1 dose +2 capped
  + loud Left; 0-safe (no dose -> starve -3).
- Blanket 29 possession gate (avoids -1, not consumed; takes 277/296).
- Rope 62/123 gates retained (not consumed; 72 kept).
- Kika/Lune side-pouch takes (145+36/271+16/296+16 Lune + 177+200
  Kika) + 218 stakes Lune-first win+24 tie-push double-0 both loud.
- No Laumspur stash needed (stash_all unused 0 calls, Laumspur via
  drink/offer not pack; B09 Laumspur-stash gap not applicable).

Display/clears (audited no-change, rules already):
- combat_temp display eff+delta (rules // P19, ratio includes delta).
- Entry-dead clears 5 combat fns (rules // P19, parity win/dead/
  evade/timeout/entry-dead: clear_potion/clear_alether/alether/
  unarmed/double/psi/noshield/nosword/venom/rounds).
- Flag resets verified double/psi/unarmed/noshield/nosword/alether.
- 172 plain (halve-END unmodellable without engine, P14 honest) +
  28 first-1 approx whole (win_branch no temp+R1, P1 kept).

Loud/label (audited no-change):
- END27/27 loud (costs + combat + starve + 29) + econ/takes loud
  (gold/meals/Lune/Kika/Special/pack/weapon/arrow) + RNT loud4
  (166/203/281 cost + 218 loop) + silent-boring 23.
- Labels <=85 no-sectnum distinct (Fire/Use/Stake/Left/Return/Throw
  verbs + have-no fallbacks + danger kept; Sword/Bullwhip OPEN kept
  player-honest, Pay/Swap/Enter n/a or done, Invitation n/a keys).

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

MARKER = "// P19:"

PATCHES = {}


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P19 marker (bug)",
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
    # Laumspur win-only 43 (1x per knot, win gate, 274 single).
    combat_sids = [2, 23, 28, 33, 41, 54, 76, 81, 109, 113, 115, 118, 119,
                   126, 132, 133, 143, 148, 168, 170, 172, 180, 187, 208,
                   211, 216, 245, 251, 252, 254, 274, 286, 288, 304, 311,
                   312, 315, 318, 320, 336, 344, 348, 349]
    for sid in combat_sids:
        gen += 1
        k = tables.get(sid, "")
        if k.count("offer_laumspur_potion") != 1:
            errors.append(f"sect{sid} laumspur offers {k.count('offer_laumspur_potion')} (want 1x win-only)")
        gen += 1
        if 'combat_result == "win"' not in k:
            errors.append(f"sect{sid} laumspur win-only gate missing")
    for frag in ('{ lw_dead == 1:', '{ laumspur_potion <= 0:',
                 '{ lw_end >= lw_end_max:', '[Drink Laumspur Potion]',
                 '[Keep Laumspur Potion]', 'drink_laumspur_potion()'):
        gen += 1
        if frag not in rules:
            errors.append(f"rules.ink laumspur loop {frag!r} missing")
    # Alether pre 44 (1x per block, 274 2x).
    for sid in combat_sids:
        gen += 1
        want = 2 if sid == 274 else 1
        got = tables.get(sid, "").count("offer_b10_alether")
        if got != want:
            errors.append(f"sect{sid} alether offers {got} (want {want}x pre)")
    for frag in ('[Swallow Alether]', '[Keep Alether]',
                 'Swallowed Alether (+2 CS this combat)',
                 'pack -= AletherPotion'):
        gen += 1
        if frag not in rules:
            errors.append(f"rules.ink alether loop {frag!r} missing")
    # Laumwort/Blanket/Rope/Kika/Lune audit.
    gen += 1
    if "~ b10_laumwort = 3" not in tables.get(276, ""):
        errors.append("sect276 Laumwort take 3 missing")
    for sid in (59, 140, 175, 186, 204, 205, 250, 259, 313, 335):
        gen += 1
        k = tables.get(sid, "")
        if "b10_require_meal()" not in k:
            errors.append(f"sect{sid} meal fn missing")
        gen += 1
        if "Ate Laumwort (+2 END)" not in k or "No Meal: Lost 3 END" not in k:
            errors.append(f"sect{sid} Laumwort/starve loud missing")
    gen += 1
    k29 = tables.get(29, "")
    if "b10_has_blanket == 1" not in k29 or "Rested with Blanket" not in k29:
        errors.append("sect29 Blanket gate missing")
    gen += 1
    if "b10_has_blanket = 1" not in tables.get(277, ""):
        errors.append("sect277 Blanket take missing")
    gen += 1
    if "b10_has_blanket = 1" not in tables.get(296, ""):
        errors.append("sect296 Blanket take missing (P19 must preserve P17)")
    gen += 1
    if "b10_has_blanket = 0" in "".join(tables.values()):
        errors.append("Blanket consume found (want possession-only)")
    for sid in (62, 123):
        gen += 1
        if "pack ? Rope" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Rope gate missing")
    gen += 1
    if "~ b10_lune = b10_lune + 36" not in tables.get(145, ""):
        errors.append("sect145 Lune +36 missing")
    gen += 1
    if "~ b10_lune = b10_lune + 16" not in tables.get(271, ""):
        errors.append("sect271 Lune +16 missing")
    gen += 1
    if "~ b10_lune = b10_lune + 16" not in tables.get(296, ""):
        errors.append("sect296 Lune +16 missing (P19 must preserve P17)")
    gen += 1
    if "~ b10_kika = b10_kika + 200" not in tables.get(177, ""):
        errors.append("sect177 Kika +200 missing")
    gen += 1
    k218 = tables.get(218, "")
    if "Staked 12 Lune" not in k218 or "Staked 3 Gold Crowns" not in k218:
        errors.append("sect218 stake loud missing")
    gen += 1
    if "Opponent Bullseyes" not in k218 or "Double zero! Automatic win" not in k218:
        errors.append("sect218 double-0 both missing (P19 must preserve P16)")
    # No Laumspur stash needed (stash unused).
    gen += 1
    joined = "".join(tables.values())
    if "b10_stash_all()" in joined or "b10_restore_all()" in joined:
        errors.append("sections unexpected stash call (want 0, no Laumspur stash needed)")
    # Display/clears audit (rules already).
    gen += 1
    if "display eff+delta" not in rules:
        errors.append("rules.ink combat_temp display eff+delta missing")
    gen += 1
    if rules.count("clear flags on entry-dead") < 5:
        errors.append("rules.ink entry-dead clears want >=5")
    for frag, want_min in (("~ double_eloss = 0", 5),
                           ("~ b10_psi_immune = 0", 5),
                           ("~ b10_unarmed_rounds = 0", 5),
                           ("~ b10_no_shield = 0", 5),
                           ("~ b10_no_sword = 0", 5),
                           ("~ b10_alether_active = 0", 5)):
        gen += 1
        if rules.count(frag) < want_min:
            errors.append(f"rules.ink reset {frag!r} count {rules.count(frag)} (want >={want_min})")
    gen += 1
    k172 = tables.get(172, "")
    if "halve-END honest" not in k172 or "saved172" in k172:
        errors.append("sect172 halve-END honest missing (want plain, no saved172)")
    gen += 1
    if "-> sect217" not in k172:
        errors.append("sect172 divert 217 missing")
    gen += 1
    k28 = tables.get(28, "")
    if "combat_win_branch_temp(" not in k28 or ", delta28, 1) ->" not in k28 or "saved28" in k28:
        errors.append("sect28 win_branch_temp R1 missing / saved28 remains")
    # Loud audit (END + econ + takes + RNT).
    for sid, k in sorted(tables.items()):
        for m in re.finditer(r"~ lw_end = lw_end - ([^\n]+)", k):
            gen += 1
            after = k[m.end():m.end() + 500]
            if not re.search(r"Lost |-3 END|No Meal", after[:400]):
                errors.append(f"sect{sid} END loss silent ({m.group(0).strip()})")
                break
    for sid in (166, 203, 281):
        gen += 1
        k = tables.get(sid, "")
        if "You pick" not in k or "Lost {roll} END" not in k:
            errors.append(f"sect{sid} cost loud missing")
    for sid in (11, 16, 27, 44, 48, 66, 70, 94, 96, 103, 108, 128, 144,
                194, 212, 224, 234, 235, 267, 284, 293, 330, 332):
        gen += 1
        k = tables.get(sid, "")
        if "You pick" in k or "// silent RNT" not in k:
            errors.append(f"sect{sid} silent-boring broken (want silent, no You pick)")
    # Labels audit (global <=85, no sectnum, distinct).
    for sid, txt in sorted(tables.items()):
        labs = []
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+ ") and "[" in s and "->" in s:
                mm = re.search(r"\[([^\]]*)\]", s)
                if mm:
                    gen += 1
                    if mm.group(1) != "Continue.":
                        labs.append(mm.group(1))
                    if len(mm.group(1)) > 85:
                        errors.append(f"sect{sid} label exceeds 85: {mm.group(1)[:60]}...")
                    if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", mm.group(1)):
                        errors.append(f"sect{sid} label has digits: {mm.group(1)[:60]}")
        if len(labs) != len(set(labs)):
            errors.append(f"sect{sid} duplicate nav labels: {labs}")
    # P16/P17/P18 preserved.
    for sid in (16, 44, 66, 284):
        gen += 1
        if "arrow honesty" not in tables.get(sid, ""):
            errors.append(f"sect{sid} P16 note missing (P19 must preserve)")
        gen += 1
        if "b10_use_arrow()" in tables.get(sid, ""):
            errors.append(f"sect{sid} arrow remains (P19 must preserve P16)")
    gen += 1
    if "o218a1" not in k218:
        errors.append("sect218 opp dice missing (P19 must preserve P16)")
    gen += 1
    if "Took 16 Lune (side pouch)" not in tables.get(296, ""):
        errors.append("sect296 takes missing (P19 must preserve P17)")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p19: explicit patched={sorted(patched)} skipped={sorted(skipped)} generic={gen} (audit-only)")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p19: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
