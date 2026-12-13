#!/usr/bin/env python3
"""Combat-tunnel agreement census — CRT oracle + core/clear audits. INFO only.

Read-only, manual/opt-in only; NOT wired into any book.json qa list.
Prints tunnel names, line numbers, var/token names and counts only —
never story prose or choice labels. Stdlib only.

Reads: tools/gen_crt.py (canonical CRT dict + ratio bands, parsed, never
imported), engine/crt.ink (tables + bands, qa_fuzz _crt_table method),
and bookNN/rules.ink combat tunnels. Path overrides --root/--gen-crt/
--crt-ink/--rules exist so a scratch copy can be audited without touching
the real tree (negative tests). Book dir comes from _common.add_book_args.

1. CRT agreement oracle. Canonical CRT dict via ast.literal_eval of the
   `CRT = {...}` literal (qa_montecarlo method); ratio bands parsed from
   the generated band lines in the same file. Engine tables/bands parsed
   from crt.ink independently. Assert all 130 cells (10 rnt x 13 col;
   a cell agrees only if enemy and LW loss both match) and the
   ratio_to_col bands for ratio -30..+30. crt_diffs counts mismatching
   cells plus mismatching ratio values (plus 1 for an unparseable
   canonical dict / missing band set).

2. Tunnel core. rules.ink is split on ^=== headers; every tunnel whose
   first name token starts with `combat` is audited. Each tunnel must
   have exactly one canonical assignment per core var:
   col = ratio_to_col(ratio), rnt = roll_rnt(),
   eloss = crt_enemy_loss(col, rnt), lloss = crt_lw_loss(col, rnt)
   (`temp` prefix allowed). Initialisers and guarded mutations are not
   canonical assignments. The single non-zero `ratio = ...` RHS per
   tunnel must match an allowlist shape:
     eff        effective_cs(...) - ecs           (toolkit or bNN_)
     eff_delta  effective_cs(immune_mb) + eff_delta - ecs
     eff_paren  effective_cs(immune_mb) - (ecs + foe_term())
     cs_now     cs_now - foe_cs[_now]
   Anything else is catalogued as an INFO ratio pattern and counted as
   a core diff (never a crash). qa_montecarlo/qa_fuzz eff_cs sims are
   NOT oracles and are not used as expected values anywhere here.

3. In-loop exit precedence. Scoped to in-loop exits only (after the
   `- (loop)` stitch; single-round tunnels without a loop stitch use
   post-canonical-calculation exits). Pre-loop exits such as instant
   wins are out of scope. Canonical win (enclosing condition contains
   foe_end <= 0 and lw_dead == 0) must precede canonical dead
   (lw_dead == 1). Violations count as core diffs (per tunnel). All
   other exit shapes (choice, timeout, threshold, trap, survive,
   abort, ...) are catalogued as INFO exit-kind counts.

4. Flag-clear audit, BRACE-AWARE. Every line is first stripped of
   string-literal contents and // comments; exits are `->->` diverts
   located with a brace-stack scan, so a clear line counts by brace
   membership, never by indentation window (mis-indented clears inside
   brace blocks are handled). An exit's block is its innermost
   conditional brace block, else its choice header, else the tunnel
   segment since the last root-level brace close.
   - Books 12-29: block must contain `bNN_clear_combat_flags()`.
   - Books 01-11: per-tunnel majority clear set = clear tokens
     (clear_*() calls and `var = 0` assignments) present in >50% of
     the tunnel's clean exits. Missing a majority token is a clear
     diff (counted once per exit), including the core protocol tokens
     clear_potion()/clear_alether()/suppress_unarmed=0/double_eloss=0
     when majority-applicable. Catalogued INFO variants (not diffs):
     capped_foe_end=0 missing on a max_rounds timeout exit (the value
     is carried to the caller by design), and non-core majority
     tokens missing on a choice exit (evade/press-on shapes).
   Dead-entry guards are a SEPARATE class, deadguard=N, never diffs:
   an entry exit (before the first canonical assignment) enclosed by
   lw_dead == 1 whose block contains no clear token at all. Rationale
   (parent ruling): no combat round runs, so stale combat flags are
   benign there. Guards that DO clear (e.g. books 09+) are ordinary
   clean exits and are audited normally.

5. Transforms catalogue. Guarded (inside a brace block, non-temp,
   non-canonical) eloss/lloss assignments — double, venom/other
   multipliers, halve, parry/ignore zeroing, flat add/sub — are
   counted by kind as INFO only. transforms=N in the final line is
   the total number of such guarded mutation occurrences in the book
   (distinct pattern count is printed in the INFO transforms line).
   No numeric replay in this phase.

Output final line:
QA_COMBAT_DIFF book=NN INFO crt_diffs=F core_diffs=F clear_diffs=F deadguard=N transforms=N exits=N tunnels=N
Exit 0 on a successful INFO run regardless of findings; with --strict,
1 if crt/core/clear diffs > 0 (deadguard excluded); 2 on usage/env
error (missing files, inherited _common book-dir resolution).
"""
import argparse
import ast
import collections
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common

HEADER_RE = re.compile(r"^===\s*(.*?)\s*===\s*$")
LOOP_RE = re.compile(r"^\s*-\s*\(loop\)")
CHOICE_RE = re.compile(r"^\s*\+\s")
STITCH_RE = re.compile(r"^\s*-\s*\(")

CANON_RES = {
    "col": re.compile(r"~\s*(?:temp\s+)?col\s*=\s*ratio_to_col\(\s*ratio\s*\)"),
    "rnt": re.compile(r"~\s*(?:temp\s+)?rnt\s*=\s*roll_rnt\(\s*\)"),
    "eloss": re.compile(r"~\s*(?:temp\s+)?eloss\s*=\s*crt_enemy_loss\(\s*col\s*,\s*rnt\s*\)"),
    "lloss": re.compile(r"~\s*(?:temp\s+)?lloss\s*=\s*crt_lw_loss\(\s*col\s*,\s*rnt\s*\)"),
}
RATIO_ASSIGN_RE = re.compile(r"~\s*(?:temp\s+)?ratio\s*=\s*(\S.*)$")
ASSIGN_RE = re.compile(r"~\s*(eloss|lloss)\s*=\s*(\S.*)$")
BAND_RE = re.compile(r"-\s*([^:\n]+?):\s*~ return\s*(\d+)")
CORE_TOKENS = frozenset((
    "clear_potion()", "clear_alether()",
    "suppress_unarmed=0", "double_eloss=0",
))

RATIO_PATTERNS = (
    ("eff_delta", re.compile(
        r"^(?:[A-Za-z_]\w*_)?effective_cs\([^()]*\)\s*\+\s*eff_delta\s*-\s*ecs$")),
    ("eff_paren", re.compile(
        r"^(?:[A-Za-z_]\w*_)?effective_cs\(immune_mb\)\s*-\s*\(ecs\s*\+\s*[A-Za-z_]\w*\(\)\)$")),
    ("cs_now", re.compile(r"^cs_now\s*-\s*foe_cs(?:_now)?$")),
    ("eff", re.compile(
        r"^(?:[A-Za-z_]\w*_)?effective_cs\([^()]*\)\s*-\s*ecs$")),
)


def _clean_line(line):
    """Blank string-literal contents and cut // comments (outside strings)."""
    out = []
    i = 0
    in_str = False
    while i < len(line):
        ch = line[i]
        if in_str:
            if ch == "\\" and i + 1 < len(line):
                out.append("  ")
                i += 2
                continue
            if ch == '"':
                in_str = False
                out.append('"')
            else:
                out.append(" ")
            i += 1
            continue
        if ch == '"':
            in_str = True
            out.append('"')
            i += 1
            continue
        if ch == "/" and i + 1 < len(line) and line[i + 1] == "/":
            break
        out.append(ch)
        i += 1
    return "".join(out)


def _norm_ws(text):
    return re.sub(r"\s+", " ", text or "").strip()


def _compact(text):
    return re.sub(r"\s+", "", text or "")


def _bands_from_text(text):
    """[(condition, return_col), ...] in order, from band-like lines."""
    bands = []
    for m in BAND_RE.finditer(text):
        cond = _norm_ws(m.group(1))
        if cond == "else" or "ratio" in cond:
            bands.append((cond, int(m.group(2))))
    return bands


def _eval_bands(bands, ratio):
    """First matching band wins; conditions are `ratio <op> N [and ...]`/else."""
    for cond, col in bands:
        if cond == "else":
            return col
        ok = True
        for part in re.split(r"\s+and\s+", cond):
            m = re.fullmatch(r"ratio\s*(<=|>=|==|<|>)\s*(-?\d+)", _norm_ws(part))
            if not m:
                return None
            op, num = m.group(1), int(m.group(2))
            if op == "<=":
                ok = ok and ratio <= num
            elif op == ">=":
                ok = ok and ratio >= num
            elif op == "==":
                ok = ok and ratio == num
            elif op == "<":
                ok = ok and ratio < num
            else:
                ok = ok and ratio > num
        if ok:
            return col
    return None


def _engine_table(text, anchor):
    """qa_fuzz _crt_table method: tbl[col][rnt] plus the seen-cell set."""
    tbl = [[0] * 10 for _ in range(13)]
    seen = set()
    if anchor not in text:
        return tbl, seen
    part = text.split(anchor, 1)[1].split("=== function", 1)[0]
    rnt = None
    for ln in part.splitlines():
        m = re.search(r"-\s*rnt\s*==\s*(\d+)", ln)
        if m:
            rnt = int(m.group(1))
            continue
        m = re.search(r"-\s*col\s*==\s*(\d+):\s*~ v = (\d+)", ln)
        if m and rnt is not None and 0 <= rnt <= 9:
            col = int(m.group(1))
            if 0 <= col <= 12:
                tbl[col][rnt] = int(m.group(2))
                seen.add((rnt, col))
    return tbl, seen


def _ratio_class(rhs):
    rhs = _norm_ws(rhs)
    for name, pat in RATIO_PATTERNS:
        if pat.match(rhs):
            return name
    return None


def _clear_tokens(block_lines):
    """Clear tokens in cleaned block lines: clear calls + `var = 0` assigns.

    `~ temp x = 0` declarations never match the assign token (the token
    regex anchors a var directly after `~`), so locals are not clears.
    """
    toks = set()
    for line in block_lines:
        for m in re.finditer(r"\b([A-Za-z_]\w*)\s*\(\s*\)", line):
            name = m.group(1)
            if "clear" in name:
                toks.add(name + "()")
        for m in re.finditer(r"~\s*([A-Za-z_]\w*)\s*=\s*0(?![\d.])", line):
            toks.add(m.group(1) + "=0")
    return toks


def _transform_kind(var, rhs):
    rhs = _norm_ws(rhs)
    if rhs == "0":
        return "zero"
    m = re.fullmatch(r"INT\(\s*%s\s*/\s*(\d+)\s*\)" % re.escape(var), rhs)
    if m:
        return "halve" if m.group(1) == "2" else "div_const"
    m = re.fullmatch(r"%s\s*(\*|/|\+|-)\s*(.+)" % re.escape(var), rhs)
    if not m:
        return "other"
    op, operand = m.group(1), _norm_ws(m.group(2))
    if op == "*":
        if operand == "2":
            return "double"
        if operand.isdigit():
            return "mult_const"
        if "venom_mult" in operand:
            return "venom_mult"
        return "mult_var"
    if op == "/":
        return "halve" if operand == "2" else "div_const"
    if op == "+":
        return "venom_add" if "venom" in operand else "flat_add"
    return "flat_sub"


def _parse_tunnels(raw_lines):
    """Split on ^=== headers; keep combat* tunnels with cleaned lines."""
    heads = []
    for i, raw in enumerate(raw_lines):
        m = HEADER_RE.match(raw.strip())
        if m:
            heads.append((i, m.group(1)))
    heads.append((len(raw_lines), ""))
    tunnels = []
    for j in range(len(heads) - 1):
        idx, name = heads[j]
        end = heads[j + 1][0]
        first = name.split()[0] if name.split() else ""
        tok = first.split("(", 1)[0]
        if tok.startswith("combat"):
            lines = [(k + 1, _clean_line(raw_lines[k])) for k in range(idx, end)]
            tunnels.append({"name": tok, "start": idx + 1, "lines": lines})
    return tunnels


def _scan_tunnel(tun):
    """One brace-stack pass: canonical counts, ratio assigns, transforms, exits."""
    lines = tun["lines"]
    loop_idx = None
    canon_idx = None
    for i, (_ln, cl) in enumerate(lines):
        if loop_idx is None and LOOP_RE.match(cl):
            loop_idx = i
        if canon_idx is None and CANON_RES["eloss"].search(cl):
            canon_idx = i
    canon_counts = collections.Counter()
    ratio_assigns = []
    transforms = []
    exits = []
    stack = []          # frames: {buf, cond, start}
    choice_start = None
    segment_start = 0   # index after last root-level brace close
    for idx, (abs_no, cl) in enumerate(lines):
        if CHOICE_RE.match(cl):
            choice_start = idx
        depth_before = len(stack)
        is_temp_decl = re.search(r"~\s*temp\s+", cl) is not None
        for var, pat in CANON_RES.items():
            if pat.search(cl):
                canon_counts[var] += 1
        m = RATIO_ASSIGN_RE.search(cl)
        if m:
            rhs = _norm_ws(m.group(1))
            if rhs != "0":
                ratio_assigns.append((rhs, abs_no))
        if "->->" in cl:
            conds = [f["cond"] for f in stack if f["cond"] is not None]
            brace_frames = [f for f in stack if f["cond"] is not None]
            if brace_frames:
                bstart = brace_frames[-1]["start"]
                kind = "brace"
            elif choice_start is not None:
                bstart = choice_start
                kind = "choice"
            else:
                bstart = segment_start
                kind = "tunnel"
            cond_compact = _compact(" ".join(conds))
            exits.append({
                "tunnel": tun["name"],
                "line": abs_no,
                "idx": idx,
                "kind": kind,
                "has_choice": choice_start is not None,
                "cond_compact": cond_compact,
                "block": [c for _n, c in lines[bstart:idx + 1]],
                "loop_idx": loop_idx,
                "canon_idx": canon_idx,
            })
            choice_start = None
        # Guarded eloss/lloss mutations (non-temp, non-canonical).
        if not is_temp_decl and (depth_before > 0 or cl.lstrip().startswith("{")):
            m = ASSIGN_RE.search(cl)
            if m:
                var, rhs = m.group(1), _norm_ws(m.group(2))
                is_canon = any(p.search(cl) for p in CANON_RES.values())
                if not is_canon:
                    transforms.append((_transform_kind(var, rhs), var, rhs, abs_no))
        # Brace scan (cond capture ends at the first ':' of each frame).
        for ch in cl:
            if ch == "{":
                stack.append({"buf": "", "cond": None, "start": idx})
            elif ch == "}":
                if stack:
                    stack.pop()
                if not stack:
                    segment_start = idx + 1
            elif ch == ":" and stack and stack[-1]["cond"] is None:
                stack[-1]["cond"] = stack[-1]["buf"]
            else:
                if stack:
                    stack[-1]["buf"] += ch
        if STITCH_RE.match(cl):
            choice_start = None
    return {
        "canon_counts": canon_counts,
        "ratio_assigns": ratio_assigns,
        "transforms": transforms,
        "exits": exits,
    }


def _exit_kind_class(exit_rec):
    """Catalogue class for a scoped (in-loop) exit, from its condition."""
    cc = exit_rec["cond_compact"]
    if "foe_end<=0" in cc and "lw_dead==0" in cc:
        return "win"
    if exit_rec["kind"] == "choice":
        return "choice"
    if "lw_dead==1" in cc:
        return "dead"
    if "threshold" in cc:
        return "threshold"
    if "trap_rnt" in cc:
        return "rnt_trap"
    if "survive_rounds" in cc:
        return "survive"
    if "abort" in cc:
        return "abort"
    if "max_rounds" in cc:
        return "timeout"
    return "other"


def _sane_int(value):
    if isinstance(value, bool):
        return None
    if isinstance(value, int):
        return value
    if isinstance(value, str) and re.match(r"^\d+$", value.strip()):
        return int(value.strip())
    return None


def _first_existing(candidates):
    for p in candidates:
        if p.is_file():
            return p
    return candidates[0] if candidates else None


def main():
    ap = argparse.ArgumentParser(description="combat CRT/tunnel agreement census (INFO/manual)")
    _common.add_book_args(ap)
    ap.add_argument("--strict", action="store_true",
                    help="exit 1 if crt/core/clear diffs > 0 (deadguard excluded)")
    ap.add_argument("--root", default=None,
                    help="Lone Wolf root holding tools/gen_crt.py and engine/crt.ink "
                         "(default: inferred from this file)")
    ap.add_argument("--gen-crt", default=None, help="explicit path to gen_crt.py")
    ap.add_argument("--crt-ink", default=None, help="explicit path to engine crt.ink")
    ap.add_argument("--rules", default=None, help="explicit path to rules.ink")
    args = ap.parse_args()

    book_dir = _common.resolve_book_dir(args, __file__)
    cfg = {}
    if (book_dir / "qa_config.py").exists():
        cfg = _common.load_qa_config(book_dir)
    book_int = _sane_int(cfg.get("book"))
    if book_int is None and getattr(args, "book", None):
        book_int = _sane_int(args.book)
    if book_int is None:
        m = re.match(r"^book(\d\d)$", book_dir.name)
        book_int = int(m.group(1)) if m else None
    book = "%02d" % book_int if book_int is not None else (
        str(cfg.get("book", "")).strip() or "??")
    print(f"BOOK {book} dir={book_dir.name}")

    lw_root = (pathlib.Path(args.root).resolve() if args.root
               else pathlib.Path(__file__).resolve().parent.parent.parent)
    gen_path = _first_existing([
        pathlib.Path(args.gen_crt)] if args.gen_crt else [
        lw_root / "tools" / "gen_crt.py",
        book_dir / "tools" / "gen_crt.py"])
    crt_candidates = []
    if args.crt_ink:
        crt_candidates.append(pathlib.Path(args.crt_ink))
    elif args.root:
        crt_candidates.append(lw_root / "engine" / "crt.ink")
    else:
        cfg_crt = cfg.get("crt_path") if isinstance(cfg, dict) else None
        if isinstance(cfg_crt, str) and cfg_crt.strip():
            crt_candidates.append((book_dir / cfg_crt).resolve())
        crt_candidates.append(lw_root / "engine" / "crt.ink")
    crt_path = _first_existing(crt_candidates)
    rules_path = pathlib.Path(args.rules) if args.rules else book_dir / "rules.ink"

    for label, p in (("gen_crt", gen_path), ("crt_ink", crt_path), ("rules", rules_path)):
        if p is None or not p.is_file():
            print(f"ERROR missing {label}: {p}", file=sys.stderr)
            return 2

    # --- 1. CRT agreement oracle ---
    crt_diffs = 0
    gen_text = gen_path.read_text(encoding="utf-8", errors="replace")
    crt_text = crt_path.read_text(encoding="utf-8", errors="replace")
    canonical = None
    m = re.search(r"^CRT = (\{.*?^\})", gen_text, re.M | re.S)
    if m:
        try:
            parsed = ast.literal_eval(m.group(1))
            if (isinstance(parsed, dict)
                    and all(rnt in parsed and len(parsed[rnt]) == 13 for rnt in range(10))):
                canonical = parsed
        except Exception:
            canonical = None
    if canonical is None:
        crt_diffs += 1
        print("INFO CRT_DIFF kind=canonical_parse")

    gen_bands = _bands_from_text(gen_text)
    eng_bands = []
    anchor = "=== function ratio_to_col"
    if anchor in crt_text:
        eng_bands = _bands_from_text(crt_text.split(anchor, 1)[1])
    band_diffs = 0
    if not gen_bands or not eng_bands:
        crt_diffs += 1
        band_diffs += 1
        print("INFO CRT_DIFF kind=bands_parse")
    else:
        for ratio in range(-30, 31):
            if _eval_bands(gen_bands, ratio) != _eval_bands(eng_bands, ratio):
                band_diffs += 1
                print(f"INFO CRT_BAND_DIFF ratio={ratio} "
                      f"engine={_eval_bands(eng_bands, ratio)} "
                      f"expected={_eval_bands(gen_bands, ratio)}")
    crt_diffs += band_diffs if gen_bands and eng_bands else 0

    cells_checked = 0
    cell_diffs = 0
    if canonical is not None:
        enemy_tbl, enemy_seen = _engine_table(crt_text, "crt_enemy_loss")
        lw_tbl, lw_seen = _engine_table(crt_text, "crt_lw_loss")
        for rnt in range(10):
            for col in range(13):
                cells_checked += 1
                exp_e, exp_l = canonical[rnt][col]
                if (rnt, col) not in enemy_seen or (rnt, col) not in lw_seen:
                    cell_diffs += 1
                    print(f"INFO CRT_DIFF rnt={rnt} col={col} engine=missing "
                          f"expected={exp_e}/{exp_l}")
                elif enemy_tbl[col][rnt] != exp_e or lw_tbl[col][rnt] != exp_l:
                    cell_diffs += 1
                    print(f"INFO CRT_DIFF rnt={rnt} col={col} "
                          f"engine={enemy_tbl[col][rnt]}/{lw_tbl[col][rnt]} "
                          f"expected={exp_e}/{exp_l}")
        crt_diffs += cell_diffs
    print(f"INFO crt cells={cells_checked} cell_diffs={cell_diffs} "
          f"bands_checked=61 band_diffs={band_diffs}")

    # --- 2-5. Tunnel audits ---
    raw_lines = rules_path.read_text(encoding="utf-8", errors="replace").splitlines()
    tunnels = _parse_tunnels(raw_lines)

    core_diffs = 0
    clear_diffs = 0
    deadguard = 0
    exit_total = 0
    transform_kinds = collections.Counter()
    transform_patterns = set()
    ratio_class_counts = collections.Counter()
    ratio_other = collections.Counter()
    exit_kind_counts = collections.Counter()
    variant_clear_notes = []

    use_clear_call = book_int is not None and book_int >= 12
    clear_call_tok = f"b{book_int}_clear_combat_flags()" if use_clear_call else None

    for tun in tunnels:
        scan = _scan_tunnel(tun)
        name = tun["name"]
        # Core: exactly one canonical assignment per core var.
        for var in ("col", "rnt", "eloss", "lloss"):
            cnt = scan["canon_counts"].get(var, 0)
            if cnt != 1:
                core_diffs += 1
                print(f"INFO CORE_DIFF tunnel={name} line={tun['start']} "
                      f"kind=canon var={var} count={cnt}")
        # Core: ratio RHS allowlist (exactly one non-zero assignment).
        assigns = scan["ratio_assigns"]
        if len(assigns) != 1:
            core_diffs += 1
            print(f"INFO CORE_DIFF tunnel={name} line={tun['start']} "
                  f"kind=ratio_count count={len(assigns)}")
        else:
            rhs, rhs_line = assigns[0]
            cls = _ratio_class(rhs)
            if cls is None:
                core_diffs += 1
                ratio_other[rhs] += 1
                print(f"INFO CORE_DIFF tunnel={name} line={rhs_line} "
                      f"kind=ratio_pattern rhs={rhs}")
            else:
                ratio_class_counts[cls] += 1
        # Transforms catalogue (INFO only).
        for kind, var, rhs, _ln in scan["transforms"]:
            transform_kinds[kind] += 1
            transform_patterns.add((var, kind, rhs))

        exits = scan["exits"]
        exit_total += len(exits)
        for e in exits:
            e["tokens"] = _clear_tokens(e["block"])
            cc = e["cond_compact"]
            before_canon = e["canon_idx"] is None or e["idx"] < e["canon_idx"]
            e["is_deadguard"] = (
                "lw_dead==1" in cc and before_canon and not e["tokens"])
            if e["is_deadguard"]:
                deadguard += 1

        # Precedence over scoped exits (in-loop; post-canon if no loop).
        scoped = []
        for e in exits:
            if e["loop_idx"] is not None:
                in_scope = e["idx"] > e["loop_idx"]
            else:
                in_scope = e["canon_idx"] is not None and e["idx"] > e["canon_idx"]
            if in_scope:
                cls = _exit_kind_class(e)
                exit_kind_counts[cls] += 1
                scoped.append((cls, e))
        win_pos = [i for i, (cls, _e) in enumerate(scoped) if cls == "win"]
        dead_pos = [i for i, (cls, _e) in enumerate(scoped) if cls == "dead"]
        if win_pos and dead_pos and win_pos[0] > dead_pos[0]:
            core_diffs += 1
            print(f"INFO CORE_DIFF tunnel={name} line={scoped[dead_pos[0]][1]['line']} "
                  f"kind=precedence win_after_dead=true")

        # Flag-clear audit over clean (non-deadguard) exits.
        clean_exits = [e for e in exits if not e["is_deadguard"]]
        if use_clear_call:
            for e in clean_exits:
                if clear_call_tok not in e["tokens"]:
                    clear_diffs += 1
                    print(f"INFO CLEAR_DIFF tunnel={name} line={e['line']} "
                          f"missing={clear_call_tok}")
        elif clean_exits:
            freq = collections.Counter()
            for e in clean_exits:
                freq.update(e["tokens"])
            expected = {t for t, c in freq.items() if c * 2 > len(clean_exits)}
            for e in clean_exits:
                missing = expected - e["tokens"]
                if not missing:
                    continue
                hard = set()
                variant = set()
                for tok in missing:
                    if tok == "capped_foe_end=0" and "max_rounds" in e["cond_compact"]:
                        variant.add(tok)
                    elif e["has_choice"] and tok not in CORE_TOKENS:
                        variant.add(tok)
                    else:
                        hard.add(tok)
                if variant:
                    variant_clear_notes.append(
                        f"INFO VARIANT_CLEAR tunnel={name} line={e['line']} "
                        f"kind={e['kind']} missing={','.join(sorted(variant))}")
                if hard:
                    clear_diffs += 1
                    print(f"INFO CLEAR_DIFF tunnel={name} line={e['line']} "
                          f"missing={','.join(sorted(hard))}")

    # --- INFO catalogues ---
    print(f"INFO tunnels={len(tunnels)} exits={exit_total} deadguard={deadguard}")
    ratio_desc = " ".join(f"{k}={ratio_class_counts[k]}"
                           for k in ("eff", "eff_delta", "eff_paren", "cs_now"))
    print(f"INFO ratio_patterns {ratio_desc} other={sum(ratio_other.values())}")
    for rhs, cnt in sorted(ratio_other.items()):
        print(f"INFO PATTERN ratio_other count={cnt} rhs={rhs}")
    ek = " ".join(f"{k}={exit_kind_counts[k]}" for k in
                  ("win", "dead", "choice", "timeout", "threshold",
                   "rnt_trap", "survive", "abort", "other"))
    print(f"INFO exit_kinds {ek}")
    for note in variant_clear_notes:
        print(note)
    tf_total = sum(transform_kinds.values())
    tf_parts = " ".join(f"{k}={transform_kinds[k]}" for k in
                         ("double", "venom_mult", "mult_const", "mult_var",
                          "venom_add", "flat_add", "flat_sub", "halve",
                          "div_const", "zero", "other"))
    print(f"INFO transforms total={tf_total} distinct={len(transform_patterns)} {tf_parts}")

    print(f"QA_COMBAT_DIFF book={book} INFO crt_diffs={crt_diffs} "
          f"core_diffs={core_diffs} clear_diffs={clear_diffs} "
          f"deadguard={deadguard} transforms={tf_total} "
          f"exits={exit_total} tunnels={len(tunnels)}")
    if args.strict and (crt_diffs or core_diffs or clear_diffs):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
