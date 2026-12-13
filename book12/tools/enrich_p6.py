#!/usr/bin/env python3
"""P6 ills/small for Book 12 (idempotent).

Ills: 22 small-figure placements (12 unique small1-12.png, s4 x5 +
s10 x4 + s5 x3 + s7 x2 reuse) via figure-position insertion (para-count,
prose-free) + PNG copy to build/full. 20 large ills (ill1-20) already
via draft figure capture, verified 1:1 against source figure->sect
map (illN sect order byte-identical PNGs); map.png skipped v1
(B1-11 parity). Cover EPUB via draft (480x800 cover-fit when Pillow
present, per requirements.txt); package_media packs 20+12+cover+thumb.

Section numbers, stat numbers and Ink code templates only. Match patterns
avoid prose (Ink code context + divert targets + P1/P2/P3/P5 markers).
Emitted Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Requires book12/rules.ink P5 (no P6 rules change; ills section-side only).

Idempotent: small pass skips knots containing small IMAGE. Fails loudly
(exit 1) if any pattern missing.

Small pass skips === header when counting paras (B6 P8 off-by-one lesson).

"""
import filecmp
import re
import shutil
import struct
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import (explicit_split_pass, report_missing, todo_counts)

HERE = Path(__file__).resolve().parent
BOOK12 = HERE.parent
FULL = BOOK12 / "build" / "full"
CHUNKS = book_paths(BOOK12).chunks

# R3: MARKER intentionally unused for explicit (PATCHES={} ills-only; small_pass emits literal // P6:; kept for harness parity)
MARKER = "// P6:"

# Small figures: sid -> (small file, fig_after Kth prose para, source-verified).
# K counts non-code ink prose lines (skip === header, code, choices, tags);
# K == source <p> count before the <figure> in sect*.htm (B11-verified
# method: B11 K121/188/315=K2 + 345=K5 match source counts exactly).
# B12: K2 x3 (196+200+229) + K3 x1 (100), rest K1. Reuse: s4 x5
# (57+128+208+214+282), s10 x4 (6+195+275+306), s5 x3 (101+121+229),
# s7 x2 (100+200); 22 placements / 12 uniques.
SMALL_MAP = {
    6: ("small10.png", 1),
    36: ("small8.png", 1),
    57: ("small4.png", 1),
    74: ("small9.png", 1),
    100: ("small7.png", 3),
    101: ("small5.png", 1),
    113: ("small12.png", 1),
    121: ("small5.png", 1),
    128: ("small4.png", 1),
    150: ("small11.png", 1),
    187: ("small6.png", 1),
    195: ("small10.png", 1),
    196: ("small3.png", 2),
    200: ("small7.png", 2),
    208: ("small4.png", 1),
    214: ("small4.png", 1),
    229: ("small5.png", 2),
    275: ("small10.png", 1),
    282: ("small4.png", 1),
    305: ("small2.png", 1),
    306: ("small10.png", 1),
    326: ("small1.png", 1),
}

# No explicit PATCHES for minimal P6 (ills only; review labels deferred to P9/P10 reviews, not P5 danger).
PATCHES = {}

# P5 danger verify-only (not re-patched): 16 legs / 15 knots, 0 notices.
DANGER_MAP = {25: 208, 54: 40, 56: 208, 120: 38, 121: 331, 141: 40,
              176: [208, 340], 190: 208, 193: 208, 210: 345, 233: 73,
              252: 132, 306: 3, 320: 19, 344: 277}


def jpeg_dims(path):
    """(w, h) from JPEG SOF marker via stdlib only, else None."""
    try:
        data = path.read_bytes()
    except OSError:
        return None
    if len(data) < 4 or data[:2] != b"\xff\xd8":
        return None
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            h, w = struct.unpack_from(">HH", data, i + 5)
            return (w, h)
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        seglen = struct.unpack_from(">H", data, i + 2)[0]
        if seglen < 2:
            return None
        i += 2 + seglen
    return None


def small_pass(errors):
    """Insert small IMAGE at figure position (para-count) + copy PNGs."""
    import json as _json
    import os as _os
    cfg = _json.loads((BOOK12 / "book.json").read_text(encoding="utf-8"))
    mat_env = _os.environ.get("LONEWOLF_MATERIALS", "").strip()
    if mat_env:
        mat = Path(mat_env)
    else:
        mat = HERE.parents[1] / "Materials"
    src_dir = mat / cfg["materials_dir"] / cfg["source_subdir"]
    copied, missing = [], []
    for i in range(1, 13):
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
                              draft_hint="run draft.py --book 12 first")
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
    # Danger intact verify (P5 16 legs/15 knots, 0 notices; not re-patched).
    for sid, tgt_raw in DANGER_MAP.items():
        tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
        for tgt in tgts:
            if sid in tables and f"-> sect{tgt}" not in tables[sid]:
                errors.append(f"sect{sid} danger divert {tgt} missing (P5 drift)")
            elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
                errors.append(f"sect{sid} danger suffix ->sect{tgt} missing (P5 drift)")
    # Small verify: 22 placements, 12 unique.
    small_hits = [sid for sid in SMALL_MAP if sid in tables and "# IMAGE: small" in tables[sid]]
    if len(small_hits) != 22:
        errors.append(f"small placements want 22, got {len(small_hits)} missing={sorted(set(SMALL_MAP) - set(small_hits))}")
    uniq = set()
    for sid, txt in tables.items():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE: small"):
                uniq.add(s.split(":", 1)[1].strip())
    if len(uniq) != 12:
        errors.append(f"small unique want 12, got {len(uniq)}: {sorted(uniq)}")
    illn = sum(1 for _sid, txt in tables.items() for ln in txt.splitlines() if ln.strip().startswith("# IMAGE: ill"))
    if illn != 20:
        errors.append(f"large ills want 20, got {illn}")
    illuniq = set()
    for sid, txt in tables.items():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE: ill"):
                illuniq.add(s.split(":", 1)[1].strip())
    if illuniq != {f"ill{i}.png" for i in range(1, 21)}:
        errors.append(f"large ill uniques want ill1-20, got {sorted(illuniq)}")
    # Map skip verify (v1: no map IMAGE).
    mapn = sum(1 for _sid, txt in tables.items() for ln in txt.splitlines() if ln.strip().startswith("# IMAGE: map"))
    if mapn != 0:
        errors.append(f"map IMAGE want 0 (skipped v1), got {mapn}")
    # Cover verify (draft 480x800 cover-fit, EPUB-derived; Pillow per requirements.txt).
    cover = FULL / "cover.jpg"
    if not cover.exists():
        errors.append("cover.jpg missing in build/full (want draft EPUB 480x800)")
    elif jpeg_dims(cover) != (480, 800):
        errors.append(f"cover.jpg dims want 480x800, got {jpeg_dims(cover)} {cover.stat().st_size}B (want draft cover-fit with Pillow)")
    elif cover.stat().st_size < 50000:
        errors.append(f"cover.jpg too small {cover.stat().st_size}B (want ~100KB+ 480x800)")
    # R5/tunnel-sweep (book12): chunk tunnel-return crash lock. Section
    # knots are entered by normal divert; a bare tunnel-return in a weave
    # branch pops an empty frame stack and crashes inkcpp_cl (B21 R2 / B29
    # R5 class). Legit tunnels live in rules.ink/engine, never in chunks.
    # Audit-only (PATCHES stays {}). No pre-existing blob var in this p6,
    # so blob is built from CHUNKS here (B29 pattern).
    blob = "".join(read_text(FULL / fname) for fname in CHUNKS)
    if blob.count("->->") != 0:
        errors.append(f"chunk tunnel-return lines {blob.count('->->')} (want 0; R5/tunnel-sweep book12 crash lock)")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p6: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p6: small patched={sorted(s_patched)} skipped={sorted(s_skipped)} copied={len(copied)}/12")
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
