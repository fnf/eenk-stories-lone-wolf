#!/usr/bin/env python3
"""P6 ills/small for Book 10 (idempotent).

Ills: 24 small-figure placements (11 unique small1-11.png, s1 x2 + s4 x3
+ s6 x5 + s7 x2 + s8 x3 + s10 x2 + s11 x3 reuse) via figure-position
insertion (para-count, prose-free) + PNG copy to build/full. 20 large
ills (ill1-20) already via draft figure capture; map.png skipped v1
(B1-9 parity). Cover EPUB 480x800 via draft; package_media packs
20+11+cover+thumb.

Section numbers, stat numbers and Ink code templates only. Match patterns
avoid prose (Ink code context + divert targets + P1/P2/P3/P5 markers).
Emitted Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Requires book10/rules.ink P4 (no P6 rules change; ills section-side only).

Idempotent: small pass skips knots containing small IMAGE. Fails loudly
(exit 1) if any pattern missing.

Small pass skips === header when counting paras (B6 P8 off-by-one lesson).

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). CHUNKS book-driven from book.json.
"""
import filecmp
import re
import shutil
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import (explicit_split_pass, report_missing, todo_counts)

HERE = Path(__file__).resolve().parent
BOOK10 = HERE.parent
FULL = BOOK10 / "build" / "full"
CHUNKS = book_paths(BOOK10).chunks

MARKER = "// P6:"

# Small figures: sid -> (small file, fig_after Kth prose para, source-verified).
# K counts non-code ink prose lines (skip === header, code, choices, tags).
# s1 x2 (163+284), s4 x3 (85 K2 +186+335), s6 x5 (94+176 K2 +211+270+332),
# s7 x2 (168 K2 +232), s8 x3 (160+201+249), s10 x2 (300+308),
# s11 x3 (93+228+266); s2 141, s3 273, s5 231 K2, s9 78; K2 x4 (85+168+176+231).
SMALL_MAP = {
    78: ("small9.png", 1),
    85: ("small4.png", 2),
    93: ("small11.png", 1),
    94: ("small6.png", 1),
    141: ("small2.png", 1),
    160: ("small8.png", 1),
    163: ("small1.png", 1),
    168: ("small7.png", 2),
    176: ("small6.png", 2),
    186: ("small4.png", 1),
    201: ("small8.png", 1),
    211: ("small6.png", 1),
    228: ("small11.png", 1),
    231: ("small5.png", 2),
    232: ("small7.png", 1),
    249: ("small8.png", 1),
    266: ("small11.png", 1),
    270: ("small6.png", 1),
    273: ("small3.png", 1),
    284: ("small1.png", 1),
    300: ("small10.png", 1),
    308: ("small10.png", 1),
    332: ("small6.png", 1),
    335: ("small4.png", 1),
}

# No explicit PATCHES for minimal P6 (ills only; review labels deferred Phase 5).
PATCHES = {}


def small_pass(errors):
    """Insert small IMAGE at figure position (para-count) + copy PNGs."""
    import json as _json
    import os as _os
    cfg = _json.loads((BOOK10 / "book.json").read_text(encoding="utf-8"))
    mat_env = _os.environ.get("LONEWOLF_MATERIALS", "").strip()
    if mat_env:
        mat = Path(mat_env)
    else:
        mat = HERE.parents[1] / "Materials"
    src_dir = mat / cfg["materials_dir"] / cfg["source_subdir"]
    copied, missing = [], []
    for i in range(1, 12):
        name = f"small{i}.png"
        src = src_dir / name
        dst = FULL / name
        if not src.exists():
            alt = HERE.parents[1] / "Materials" / cfg["materials_dir"] / cfg["source_subdir"] / name
            if alt.exists():
                src = alt
            else:
                missing.append(name)
                continue
        try:
            if not dst.exists() or not filecmp.cmp(src, dst, shallow=False):
                shutil.copy2(src, dst)
            copied.append(name)
        except Exception as e:
            errors.append(f"small copy {name} failed: {e}")
    if missing:
        errors.append(f"small PNGs missing in {src_dir}: {missing}")

    patched, skipped = [], []
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, (small_file, k) in sorted(SMALL_MAP.items()):
            if sid not in knots:
                continue
            knot = knots[sid]
            if f"# IMAGE: {small_file}" in knot:
                skipped.append(sid)
                continue
            lines = knot.splitlines(keepends=True)
            prose_idx = []
            for idx, ln in enumerate(lines):
                s = ln.strip()
                if not s:
                    continue
                if s.startswith(("~", "{", "}", "-", "+", "#", "/", "->", "=")):
                    continue
                prose_idx.append(idx)
            if len(prose_idx) < k:
                errors.append(f"sect{sid} small insert want {k} prose, got {len(prose_idx)}")
                continue
            insert_at = prose_idx[k - 1] + 1
            marker_line = f"// P6: small illustration {small_file} (figure position, reuse)\n"
            image_line = f"# IMAGE: {small_file}\n"
            lines.insert(insert_at, marker_line + image_line)
            knots[sid] = "".join(lines)
            patched.append(sid)
            dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(p, "".join(out))
    return patched, skipped, copied


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P6 marker (bug)",
                              draft_hint="run draft.py --book 10 first")
    if res is None:
        return 1
    patched, skipped = res
    s_patched, s_skipped, copied = small_pass(errors)
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    # Danger intact verify (P5 7 legs + 3 notices, not re-patched).
    for sid, tgt in [(114, 189), (190, 63), (190, 347), (221, 207), (246, 343), (316, 63), (316, 347)]:
        if sid in tables and f"-> sect{tgt}" not in tables[sid]:
            errors.append(f"sect{sid} danger divert {tgt} missing (P5 drift)")
        elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
            errors.append(f"sect{sid} danger suffix ->sect{tgt} missing (P5 drift)")
    if "without the Sommerswerd or a Bullwhip" not in tables.get(71, ""):
        errors.append("sect71 Sword/Bullwhip notice missing (P5 drift)")
    if "without the Sommerswerd or a Bullwhip" not in tables.get(228, ""):
        errors.append("sect228 Sword/Bullwhip notice missing (P5 drift)")
    if "without a Bullwhip, Firesphere, Torch and Tinderbox, or Lantern" not in tables.get(256, ""):
        errors.append("sect256 Bullwhip/light notice missing (P5 drift)")
    # Small verify: 24 placements, 11 unique.
    small_hits = [sid for sid in SMALL_MAP if sid in tables and "# IMAGE: small" in tables[sid]]
    if len(small_hits) != 24:
        errors.append(f"small placements want 24, got {len(small_hits)} missing={sorted(set(SMALL_MAP) - set(small_hits))}")
    uniq = set()
    for sid, txt in tables.items():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE: small"):
                uniq.add(s.split(":", 1)[1].strip())
    if len(uniq) != 11:
        errors.append(f"small unique want 11, got {len(uniq)}: {sorted(uniq)}")
    illn = sum(1 for _sid, txt in tables.items() for ln in txt.splitlines() if ln.strip().startswith("# IMAGE: ill"))
    if illn != 20:
        errors.append(f"large ills want 20, got {illn}")
    # Cover verify (draft 480x800, EPUB-derived).
    cover = FULL / "cover.jpg"
    if not cover.exists():
        errors.append("cover.jpg missing in build/full (want draft EPUB 480x800)")
    elif cover.stat().st_size < 50000:
        errors.append(f"cover.jpg too small {cover.stat().st_size}B (want ~196KB 480x800)")
    seen = set(patched) | set(skipped)
    missing = report_missing(PATCHES, seen, errors)
    print(f"p6: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p6: small patched={sorted(s_patched)} skipped={sorted(s_skipped)} copied={len(copied)}/11")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p6: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(main())
