#!/usr/bin/env python3
"""P6 ills/small for Book 13 (idempotent).

Large ills: 20 illN.png already via draft figure capture, verified 1:1
against source figure->sect map (ill1-20 -> sect
11/32/50/57/85/120/125/131/150/160/182/200/214/222/238/266/283/295/325/345;
placement + PNG presence in build/full checked fail-loud; source PNG
byte-identity verified at P6 investigation). map.png skipped v1
(B1-12 parity; source map figure lives in map.htm only, 0 sects).

Small figures: 22 placements / 13 unique (small1-11,13,14; small12
occurs only in tssf.htm frontmatter, 0 sects -> not copied) via
figure-position insertion (para-count, prose-free) + PNG copy to
build/full. Reuse: s2 x3 (113/218/350) + s9 x3 (81/226/307) +
s11 x3 (61/199/322) + s3 x2 (115/340) + s8 x2 (285/341) +
s14 x2 (158/227); K distribution K1 x9 / K2 x7 / K3 x4 / K4 x1
(340) / K6 x1 (227). K == source maintext <p> count before the
<figure> in sect*.htm, calibrated 1:1 against all 20 draft large
ills (Ink prose-before-IMAGE == source <p>-before-figure, 20/20).
Cover EPUB via draft (480x800 cover-fit when Pillow present, per
requirements.txt); packaging (.media/bin flags=3) is run by
tools/build.py --with-media -> tools/package_media.py (35 ENKM
entries = 33 inline + cover + thumbnail).

Section numbers, stat numbers and Ink code templates only. Match patterns
avoid prose (Ink code context + divert targets + P1/P2/P3/P5 markers).
Emitted Ink uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Requires book13/rules.ink post-P5 (no P6 rules change; ills section-side only).

Idempotent: small pass skips knots containing the small IMAGE. Fails loudly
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
BOOK13 = HERE.parent
FULL = BOOK13 / "build" / "full"
CHUNKS = book_paths(BOOK13).chunks

# P6: MARKER intentionally unused for explicit (PATCHES={} ills-only; small_pass emits literal // P6:; kept for harness parity)
MARKER = "// P6:"

# Large ills: illN.png -> sect (source figure->sect map, draft-verified).
LARGE_MAP = {
    1: 11, 2: 32, 3: 50, 4: 57, 5: 85, 6: 120, 7: 125, 8: 131,
    9: 150, 10: 160, 11: 182, 12: 200, 13: 214, 14: 222, 15: 238,
    16: 266, 17: 283, 18: 295, 19: 325, 20: 345,
}

# Small figures: sid -> (small file, fig_after Kth prose para, source-verified).
# K counts non-code ink prose lines (skip === header, code, choices, tags);
# K == source maintext <p> count before the <figure> in sect*.htm
# (B11/B12-verified method; B13-calibrated 20/20 on draft large ills).
# B13: K6 x1 (227) + K4 x1 (340) + K3 x4 (98/103/158/341) + K2 x7
# (113/115/208/240/242/265/285), rest K1. Reuse: s2 x3 (113/218/350),
# s9 x3 (81/226/307), s11 x3 (61/199/322), s3 x2 (115/340), s8 x2
# (285/341), s14 x2 (158/227); 22 placements / 13 uniques.
SMALL_MAP = {
    48: ("small6.png", 1),
    61: ("small11.png", 1),
    81: ("small9.png", 1),
    98: ("small13.png", 3),
    103: ("small7.png", 3),
    113: ("small2.png", 2),
    115: ("small3.png", 2),
    158: ("small14.png", 3),
    199: ("small11.png", 1),
    208: ("small10.png", 2),
    218: ("small2.png", 1),
    226: ("small9.png", 1),
    227: ("small14.png", 6),
    240: ("small5.png", 2),
    242: ("small4.png", 2),
    265: ("small1.png", 2),
    285: ("small8.png", 2),
    307: ("small9.png", 1),
    322: ("small11.png", 1),
    340: ("small3.png", 4),
    341: ("small8.png", 3),
    350: ("small2.png", 1),
}

# No explicit PATCHES for minimal P6 (ills only; review labels deferred to P9/P10 reviews, not P5 danger).
PATCHES = {}

# P5 danger verify-only (not re-patched): 3 legs / 3 knots, 0 notices.
DANGER_MAP = {12: 30, 70: 30, 268: 30}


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
    cfg = _json.loads((BOOK13 / "book.json").read_text(encoding="utf-8"))
    mat_env = _os.environ.get("LONEWOLF_MATERIALS", "").strip()
    if mat_env:
        mat = Path(mat_env)
    else:
        mat = HERE.parents[1] / "Materials"
    src_dir = mat / cfg["materials_dir"] / cfg["source_subdir"]
    uniq = sorted({fn for fn, _k in SMALL_MAP.values()})
    copied, missing = [], []
    for name in uniq:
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


def prose_before_image(knot, fname):
    """Count non-code prose lines before the `fname` IMAGE line (None if absent)."""
    cnt = 0
    for ln in knot.splitlines():
        s = ln.strip()
        if s == f"# IMAGE: {fname}":
            return cnt
        if not s:
            continue
        if s.startswith(("~", "{", "}", "-", "+", "#", "/", "->", "=")):
            continue
        cnt += 1
    return None


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P6 marker (bug)",
                              draft_hint="run draft.py --book 13 first")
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
    # Danger intact verify (P5 3 legs/3 knots, 0 notices; not re-patched).
    for sid, tgt_raw in DANGER_MAP.items():
        tgts = tgt_raw if isinstance(tgt_raw, list) else [tgt_raw]
        for tgt in tgts:
            if sid in tables and f"-> sect{tgt}" not in tables[sid]:
                errors.append(f"sect{sid} danger divert {tgt} missing (P5 drift)")
            elif sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
                errors.append(f"sect{sid} danger suffix ->sect{tgt} missing (P5 drift)")
    # Large ills verify: 1:1 source figure->sect map, 20 placements/uniques.
    ill_hits = {}
    for sid, txt in tables.items():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE: ill"):
                ill_hits.setdefault(s.split(":", 1)[1].strip(), []).append(sid)
    want_ill = {f"ill{n}.png": [sid] for n, sid in LARGE_MAP.items()}
    if ill_hits != want_ill:
        mism = sorted(n for n in set(ill_hits) | set(want_ill)
                      if ill_hits.get(n) != want_ill.get(n))
        errors.append(f"large ill 1:1 map mismatch for {mism}: "
                      f"got { {n: ill_hits.get(n) for n in mism} } "
                      f"want { {n: want_ill.get(n) for n in mism} }")
    for n in range(1, 21):
        png = FULL / f"ill{n}.png"
        if not png.exists() or png.stat().st_size == 0:
            errors.append(f"large ill PNG missing/empty in build/full: ill{n}.png")
    # Small verify: 22 placements, 13 unique, exact file + position per sid.
    small_hits = {}
    for sid, txt in tables.items():
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("# IMAGE: small"):
                small_hits.setdefault(sid, []).append(s.split(":", 1)[1].strip())
    want_small = {sid: [fn] for sid, (fn, _k) in SMALL_MAP.items()}
    if small_hits != want_small:
        mism = sorted(set(small_hits) | set(want_small))
        mism = [sid for sid in mism if small_hits.get(sid) != want_small.get(sid)]
        errors.append(f"small placements want 22 exact, mismatch sids={mism}: "
                      f"got { {s: small_hits.get(s) for s in mism} } "
                      f"want { {s: want_small.get(s) for s in mism} } "
                      f"total={sum(len(v) for v in small_hits.values())}")
    uniq = {fn for v in small_hits.values() for fn in v}
    if len(uniq) != 13:
        errors.append(f"small unique want 13, got {len(uniq)}: {sorted(uniq)}")
    for sid, (fn, k) in sorted(SMALL_MAP.items()):
        if sid not in tables:
            continue
        got_k = prose_before_image(tables[sid], fn)
        if got_k != k:
            errors.append(f"sect{sid} small {fn} position want after prose {k}, got {got_k}")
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
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p6: explicit patched={sorted(patched)} skipped={sorted(skipped)}")
    print(f"p6: small patched={sorted(s_patched)} skipped={sorted(s_skipped)} copied={len(copied)}/13")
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
