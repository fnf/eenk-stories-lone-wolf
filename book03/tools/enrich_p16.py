#!/usr/bin/env python3
"""P16 Issue #3 follow-up loud RNT feedback for Book 3 (idempotent, stdlib only).

Presentation-only: adds generic bold prints after silent RNT-related state
changes. No logic/divert/stat/gate changes. No book sentences embedded.
Match patterns use code context only (section numbers + Ink code lines).

Scope (per parent handoff, Book 03 RNT presentation):
- RNT END loud: 94 defensive (shared draft covers after rebuild, skip if
  present), 158 single-round r1_lloss + K mortal, 331 frostbite -4.
- RNT modifier loud: 54/86/96/149/155(x2)/183/185/211/283/284(x2)/302/
  323/346. Each `~ roll = roll +/-N` gains `**Modifier +/-N. (Roll: {roll})**`
  inside its conditional (shows only when modifier applies). 258/152 skip
  (already loud via Mind assault / Paid+Pouch).
- Oil: 8/91 sets gain `**Oiled. (Oil: {baknar_oil})**`; cold negations
  27(-2)/129(-3)/150(-2) gain You-lose loud inside oil==0 check.
- Bone-rib: 4 set gains `**Bone attuned. (+1 CS)**`; 196 clear gains
  `**Bone lost. (+0 CS)**` + You-lose 2 END loud (disarm strip).
- Kalkoth carry: 138 K1/K2 saves + 263 K1/K2/K3 saves gain
  `**Kalkoth Kx carried. (END: {kalkothx_end})**`; 32 consume gains
  `**Kalkoth resume. (K1: {kalkoth1_end}, K2: {kalkoth2_end}, K3: {kalkoth3_end}, Was2: {kalkoth_was2})**`.
- Verify-only (no code change, loud already via tunnels/stitches):
  Javek 88 RNT-per-hit (combat_javek save display), Red concentrated
  (233 pickup / 139 gate notice / 116 Dropped / heal-post offers),
  Alether (offer_alether Drank print), 258/152 RNT (Mind assault+Dropped /
  Paid+Pouch), single_cost 88 combat+heal1, zero-link 61/94 game_over stitch,
  SilverHelm/Waistcoat/Firesphere/BoneSword offers, meal require_meal silent
  by design (non-RNT parity with B1 r12).

Bare ** intentional; tools/fix_bold_cond.py guards before compile.
Idempotent: skips when loud substring present (bare or guarded form).

Workflow:
    python tools/enrich_p14.py
    python tools/enrich_p16.py
    python ../tools/fix_bold_cond.py --book 03
    <inklecate> build/full/book03_full.ink

Wave 4 style: per-book ops over shared harness (tools/lw_common.py).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import load_chunks, save_chunks, get_knot_span, DEFAULT_CHUNKS as CHUNKS

HERE = Path(__file__).resolve().parent
BOOK03 = HERE.parent
FULL = BOOK03 / "build" / "full"

MARKER = "// P16:"


def _add_after_once(knot, anchor, loud_line, marker_note, errors, label):
    """Insert marker+loud once after anchor; (knot, did_patch)."""
    # Idempotent: loud substring (without **/guard) already present => skip.
    # Caller passes loud_line bare; check core text.
    core = loud_line.replace("**", "").replace('{"\"}', "").strip()
    # core like "You lose 4 END. (END: {lw_end})" — check distinctive prefix.
    # Use first 12 chars + END/Modifier/Oiled/Bone/Kalkoth/Blow to avoid FP.
    if core[:20] in knot or loud_line.strip() in knot:
        return knot, False
    # Fallback: check loud core without variable part.
    # e.g. "You lose 4 END." / "Modifier +3." / "Oiled." / "Bone attuned."
    # Extract up to first '(' or '{'.
    short = core.split("(")[0].strip()
    if short and short in knot:
        # Ensure same section context (avoid cross-section FP): anchor must exist.
        # If short present but anchor missing, still skip (already patched variant).
        return knot, False
    if knot.count(anchor) != 1:
        errors.append(f"{label} anchor found {knot.count(anchor)}x (want 1x)")
        return knot, False
    ins = anchor + marker_note + loud_line
    return knot.replace(anchor, ins, 1), True


def main():
    for fn in CHUNKS:
        if not (FULL / fn).exists():
            print(f"ERROR: missing {FULL / fn}", file=sys.stderr)
            return 1
    data = load_chunks(FULL, CHUNKS)
    errors = []
    patched = []

    def patch_sid(sid, ops):
        """ops: list of (anchor, loud_bare, marker_note, check_substr)."""
        fn, s, e = get_knot_span(data, CHUNKS, sid)
        if fn is None:
            errors.append(f"sect{sid} missing")
            return
        knot = data[fn][s:e]
        dirty = False
        for anchor, loud_bare, note, check in ops:
            if check in knot:
                continue
            if knot.count(anchor) != 1:
                errors.append(f"sect{sid} anchor {anchor[:40]!r} found {knot.count(anchor)}x (want 1x)")
                continue
            knot = knot.replace(anchor, anchor + note + loud_bare, 1)
            dirty = True
        if dirty:
            data[fn] = data[fn][:s] + knot + data[fn][e:]
            patched.append(sid)

    # --- A. RNT END loud ---
    # 94 defensive: shared draft adds loud on rebuild; skip if present.
    patch_sid(94, [
        ("    ~ lw_end = lw_end - 3\n",
         "    **You lose 3 END. (END: {lw_end})**\n",
         "    // P16: loud RNT END-loss feedback (defensive, shared draft covers)\n",
         "You lose 3 END. (END:"),
    ])
    # 158 single-round: K mortal + variable loss.
    patch_sid(158, [
        ("    ~ lw_end = 0\n",
         "    **Blow mortal! (END: {lw_end})**\n",
         "    // P16: loud single-round mortal feedback\n",
         "Blow mortal! (END:"),
        ("    ~ lw_end = lw_end - r1_lloss\n",
         "    **You lose {r1_lloss} END. (END: {lw_end})**\n",
         "    // P16: loud single-round END-loss feedback\n",
         "You lose {r1_lloss} END."),
    ])
    # 331 frostbite -4 (pre-RNT, in Healing==0 check).
    patch_sid(331, [
        ("    ~ lw_end = lw_end - 4\n",
         "    **You lose 4 END. (END: {lw_end})**\n",
         "    // P16: loud frostbite END-loss feedback\n",
         "You lose 4 END. (END:"),
    ])

    # --- B. RNT modifier loud (13 sections, 15 modifiers) ---
    patch_sid(54, [("    ~ roll = roll + 3\n", "    **Modifier +3. (Roll: {roll})**\n", "    // P16: loud modifier feedback\n", "Modifier +3. (Roll:")])
    patch_sid(86, [("    ~ roll = roll + 3\n", "    **Modifier +3. (Roll: {roll})**\n", "    // P16: loud modifier feedback\n", "Modifier +3. (Roll:")])
    patch_sid(96, [("    ~ roll = roll + 2\n", "    **Modifier +2. (Roll: {roll})**\n", "    // P16: loud oil-modifier feedback\n", "Modifier +2. (Roll:")])
    patch_sid(149, [("    ~ roll = roll + 2\n", "    **Modifier +2. (Roll: {roll})**\n", "    // P16: loud modifier feedback\n", "Modifier +2. (Roll:")])
    patch_sid(155, [
        ("    ~ roll = roll - 2\n", "    **Modifier -2. (Roll: {roll})**\n", "    // P16: loud END-modifier feedback\n", "Modifier -2. (Roll:"),
        ("    ~ roll = roll + 1\n", "    **Modifier +1. (Roll: {roll})**\n", "    // P16: loud END-modifier feedback\n", "Modifier +1. (Roll:"),
    ])
    patch_sid(183, [("    ~ roll = roll + 2\n", "    **Modifier +2. (Roll: {roll})**\n", "    // P16: loud modifier feedback\n", "Modifier +2. (Roll:")])
    patch_sid(185, [("    ~ roll = roll + 2\n", "    **Modifier +2. (Roll: {roll})**\n", "    // P16: loud modifier feedback\n", "Modifier +2. (Roll:")])
    patch_sid(211, [("    ~ roll = roll - 3\n", "    **Modifier -3. (Roll: {roll})**\n", "    // P16: loud END-modifier feedback\n", "Modifier -3. (Roll:")])
    patch_sid(283, [("    ~ roll = roll + 3\n", "    **Modifier +3. (Roll: {roll})**\n", "    // P16: loud modifier feedback\n", "Modifier +3. (Roll:")])
    patch_sid(284, [
        ("    ~ roll = roll + 2\n", "    **Modifier +2. (Roll: {roll})**\n", "    // P16: loud modifier feedback\n", "Modifier +2. (Roll:"),
        ("    ~ roll = roll - 2\n", "    **Modifier -2. (Roll: {roll})**\n", "    // P16: loud END-modifier feedback\n", "Modifier -2. (Roll:"),
    ])
    patch_sid(302, [("    ~ roll = roll + 2\n", "    **Modifier +2. (Roll: {roll})**\n", "    // P16: loud modifier feedback\n", "Modifier +2. (Roll:")])
    patch_sid(323, [("    ~ roll = roll + 3\n", "    **Modifier +3. (Roll: {roll})**\n", "    // P16: loud modifier feedback\n", "Modifier +3. (Roll:")])
    patch_sid(346, [("    ~ roll = roll + 2\n", "    **Modifier +2. (Roll: {roll})**\n", "    // P16: loud modifier feedback\n", "Modifier +2. (Roll:")])

    # --- C. Oil sets + cold negations ---
    patch_sid(8, [("~ baknar_oil = 1\n", "**Oiled. (Oil: {baknar_oil})**\n", "// P16: loud oil-set feedback\n", "Oiled. (Oil:")])
    patch_sid(91, [("~ baknar_oil = 1\n", "**Oiled. (Oil: {baknar_oil})**\n", "// P16: loud oil-set feedback\n", "Oiled. (Oil:")])
    patch_sid(27, [("    ~ lw_end = lw_end - 2\n", "    **You lose 2 END. (END: {lw_end})**\n", "    // P16: loud cold END-loss feedback\n", "You lose 2 END. (END:")])
    patch_sid(129, [("    ~ lw_end = lw_end - 3\n", "    **You lose 3 END. (END: {lw_end})**\n", "    // P16: loud cold END-loss feedback\n", "You lose 3 END. (END:")])
    patch_sid(150, [("    ~ lw_end = lw_end - 2\n", "    **You lose 2 END. (END: {lw_end})**\n", "    // P16: loud cold END-loss feedback\n", "You lose 2 END. (END:")])

    # --- D. Bone-rib ---
    patch_sid(4, [("    ~ bone_rib_plus = 1\n", "    **Bone attuned. (+1 CS)**\n", "    // P16: loud rib-blade feedback\n", "Bone attuned.")])
    patch_sid(196, [
        ("~ bone_rib_plus = 0\n", "**Bone lost. (+0 CS)**\n", "// P16: loud rib-clear feedback\n", "Bone lost."),
        ("~ lw_end = lw_end - 2\n", "**You lose 2 END. (END: {lw_end})**\n", "// P16: loud disarm END-loss feedback\n", "You lose 2 END. (END:"),
    ])

    # --- E. Kalkoth carry ---
    patch_sid(138, [
        ("        ~ kalkoth1_end = kalkoth_foe_end // P10: save K1\n",
         "        **Kalkoth K1 carried. (END: {kalkoth1_end})**\n",
         "        // P16: loud Kalkoth carry feedback\n",
         "Kalkoth K1 carried."),
        ("        ~ kalkoth2_end = kalkoth_foe_end // P10: save K2\n",
         "        **Kalkoth K2 carried. (END: {kalkoth2_end})**\n",
         "        // P16: loud Kalkoth carry feedback\n",
         "Kalkoth K2 carried."),
    ])
    patch_sid(263, [
        ("        ~ kalkoth1_end = kalkoth_foe_end // P10: save K1\n",
         "        **Kalkoth K1 carried. (END: {kalkoth1_end})**\n",
         "        // P16: loud Kalkoth carry feedback\n",
         "Kalkoth K1 carried."),
        ("        ~ kalkoth2_end = kalkoth_foe_end // P10: save K2\n",
         "        **Kalkoth K2 carried. (END: {kalkoth2_end})**\n",
         "        // P16: loud Kalkoth carry feedback\n",
         "Kalkoth K2 carried."),
        ("        ~ kalkoth3_end = kalkoth_foe_end // P10: save K3\n",
         "        **Kalkoth K3 carried. (END: {kalkoth3_end})**\n",
         "        // P16: loud Kalkoth carry feedback\n",
         "Kalkoth K3 carried."),
    ])
    # 32 resume: anchor on k3 fresh-full block close.
    patch_sid(32, [
        ("{ kalkoth3_end == 0:\n    ~ kalkoth3_end = 30\n}\n",
         "// P16: loud Kalkoth resume feedback\n**Kalkoth resume. (K1: {kalkoth1_end}, K2: {kalkoth2_end}, K3: {kalkoth3_end}, Was2: {kalkoth_was2})**\n",
         "",
         "Kalkoth resume."),
    ])

    if errors:
        for er in errors:
            print(f"ERROR: {er}", file=sys.stderr)
        return 1
    if patched:
        save_chunks(FULL, data)
    print(f"P16 done: patched {sorted(set(patched))} ({len(set(patched))} knots)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
