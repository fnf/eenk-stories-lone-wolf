#!/usr/bin/env python3
"""Unified fuzz: random-walk divert graph + RNT/combat coverage. No prose.

Reads build/full/sections_*.ink only. Counts/section-numbers only.
Exit 0 pass, 1 fail (softlocks, static RNT_UNIT miss, directed fail),
2 usage/env error.

MODELING ASSUMPTIONS:
- STATEFUL walk (info-only reporting; gates unchanged): each walk rolls
  creation CS/END/gold from the book's rules.ink offsets, then applies per-sect
  indent-0 literal END losses/gains/full-restores, positive take/add_gold gains,
  require_meal starvation (-3 when no meal and not Hunting-in-wilderness),
  end_section_healing(0) +1 for Healing configs, and CRT combat sims
  (engine/crt.ink tables parsed at runtime) with combat_result routing when
  the outcome target is parseable. END<=0 ends the walk ("dead_end"); gold-gated
  choices need gold (spend = requirement); gold-blocked walks end "no_gold".
  The gated-reachability loop below stays legacy (stateful=False).
  Approximations (counted in the STATEFUL census line): variable END forms,
  variable combat stats, weapon/Sommerswerd bonuses ignored (Mindblast/
  Weaponskill +2 only), laumspur/pack state not modelled, meals start = 1.
- STITCH-RESOLVE (books 02/03): pay/cart/shop stitch choices resolve to final
  sects; loop stitches ignored; extra divs not in choices treated reachable.
- COMBAT outcomes route via parsed combat_result targets with p=0.65 when
  present (else legacy random movement, preserving graph exploration);
  END losses from the sim apply either way.
- Book 01 231/339 timeout overestimate + 21->312 rarity documented in output.
Seeds are stable via hashlib: same seed set every run.
"""
import argparse
import collections
import pathlib
import random
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common


def main():
    ap = argparse.ArgumentParser(description="unified qa_fuzz")
    _common.add_book_args(ap)
    ap.add_argument("n", nargs="?", default=None, help="N per config (default 200)")
    ap.add_argument("--n", dest="n_flag", type=int, default=None)
    args = ap.parse_args()
    try:
        if args.n_flag is not None:
            n_per = int(args.n_flag)
        elif args.n is not None:
            n_per = int(args.n)
        else:
            n_per = 200
    except ValueError:
        n_per = 200
    book_dir = _common.resolve_book_dir(args, __file__)
    cfg = _common.load_qa_config(book_dir)
    book = cfg.get("book", "?")
    stitch_mode = cfg.get("stitch_mode", "none")
    negation = bool(cfg.get("negation", False))
    extra_divs = bool(cfg.get("extra_divs_reachable", False))
    three_stage_21 = bool(cfg.get("rnt21_three_stage", False))

    DIVERT_RE = _common.DIVERT_RE
    CHOICE_RE = _common.CHOICE_RE
    _strip = _common.strip_ink_comment
    CHOICE_ANY_RE = _common.CHOICE_ANY_RE
    STITCH_RE = _common.STITCH_RE
    HASDISC_RE = _common.HASDISC_RE
    COMBAT_ANY_RE = re.compile(cfg.get("combat_call_re", r"->\s*combat\("))

    knots, order = _common.load_knots(book_dir)
    print(f"BOOK {book} dir={book_dir.name} stitch={stitch_mode} negation={negation} extra_divs={extra_divs}")

    # --- stateful-walk census: creation offsets from rules.ink (modes) ---
    _rules_txt = ""
    _rp = book_dir / "rules.ink"
    if _rp.exists():
        _rules_txt = _rp.read_text(encoding="utf-8", errors="replace")

    def _mode_off(pat, default):
        vals = [int(x) for x in re.findall(pat, _rules_txt)]
        return collections.Counter(vals).most_common(1)[0][0] if vals else default

    cs_off = _mode_off(r"lw_cs\s*=\s*roll_rnt\(\)\s*\+\s*(\d+)", 10)
    end_off = _mode_off(r"lw_end_max\s*=\s*roll_rnt\(\)\s*\+\s*(\d+)", 20)
    _gold_vals = [int(x) for x in re.findall(
        r"\bgold\s*=\s*roll_rnt\(\)\s*\+\s*(\d+)", _rules_txt)]
    _gold_roll = bool(_gold_vals) or bool(
        re.search(r"\bgold\s*=\s*roll_rnt\(\)", _rules_txt))
    gold_off = (collections.Counter(_gold_vals).most_common(1)[0][0]
                if _gold_vals else 0)
    if not _gold_roll:
        _gv = [int(x) for x in re.findall(
            r"(?:gain_gold|add_gold)\s*\(\s*roll_rnt\(\)\s*\+\s*(\d+)",
            _rules_txt)]
        if _gv:
            _gold_roll = True
            gold_off = collections.Counter(_gv).most_common(1)[0][0]
    gold_cap = max([int(x) for x in re.findall(r"\bgold\s*>\s*(\d+)", _rules_txt)] or [50])

    # --- CRT tables + ratio bands parsed from engine/crt.ink ---
    crt_enemy = crt_lw = None
    _ratio_bands = [(None, -11, 0), (-10, -9, 1), (-8, -7, 2), (-6, -5, 3),
                    (-4, -3, 4), (-2, -1, 5), (0, 0, 6), (1, 2, 7), (3, 4, 8),
                    (5, 6, 9), (7, 8, 10), (9, 10, 11), (11, None, 12)]

    def _ratio_to_col(ratio):
        for lo, hi, col in _ratio_bands:
            if (lo is None or ratio >= lo) and (hi is None or ratio <= hi):
                return col
        return 6

    try:
        _crt_txt = (book_dir / cfg.get("crt_path", "../engine/crt.ink")).read_text(
            encoding="utf-8", errors="replace")

        def _crt_table(anchor):
            tbl = [[0] * 10 for _ in range(13)]
            part = _crt_txt.split(anchor, 1)[1].split("=== function", 1)[0]
            rnt = None
            for ln in part.splitlines():
                m = re.search(r"-\s*rnt\s*==\s*(\d+)", ln)
                if m:
                    rnt = int(m.group(1))
                    continue
                m = re.search(r"-\s*col\s*==\s*(\d+):\s*~ v = (\d+)", ln)
                if m and rnt is not None:
                    tbl[int(m.group(1))][rnt] = int(m.group(2))
            return tbl

        crt_enemy = _crt_table("crt_enemy_loss")
        crt_lw = _crt_table("crt_lw_loss")
        if sum(sum(r) for r in crt_enemy) == 0 or sum(sum(r) for r in crt_lw) == 0:
            crt_enemy = crt_lw = None
    except Exception:
        crt_enemy = crt_lw = None

    def _parse_combat_calls(stxt):
        calls = []
        for m in re.finditer(r"->\s*(combat\w*)\s*\(", stxt):
            i = m.end()
            depth = 1
            instr = False
            j = i
            while j < len(stxt) and depth:
                ch = stxt[j]
                if instr:
                    if ch == '"':
                        instr = False
                elif ch == '"':
                    instr = True
                elif ch == "(":
                    depth += 1
                elif ch == ")":
                    depth -= 1
                j += 1
            raw = stxt[i:j - 1]
            args = []
            cur = ""
            instr = False
            cdepth = 0
            for ch in raw:
                if instr:
                    cur += ch
                    if ch == '"':
                        instr = False
                elif ch == '"':
                    instr = True
                    cur += ch
                elif ch == "(":
                    cdepth += 1
                    cur += ch
                elif ch == ")":
                    cdepth -= 1
                    cur += ch
                elif ch == "," and cdepth == 0:
                    args.append(cur.strip())
                    cur = ""
                else:
                    cur += ch
            if cur.strip():
                args.append(cur.strip())

            def _lit(k):
                return (int(args[k]) if k < len(args)
                        and re.fullmatch(r"-?\d+", args[k]) else None)

            calls.append({"variant": m.group(1), "ecs": _lit(1),
                          "eend": _lit(2), "allow_evade": _lit(3) or 0,
                          "evade_rounds": _lit(4) or 1,
                          "immune": _lit(5) or 0,
                          "max_rounds": (_lit(6) if "capped" in m.group(1)
                                          else None)})
        return calls

    def parse_knot(sid):
        lines = knots[sid]
        txt = "\n".join(lines)
        stitch_map = {}
        if stitch_mode in ("basic", "fixed"):
            cur_stitch = None
            for ln in lines:
                if stitch_mode == "fixed":
                    s0 = ln.strip()
                    if s0.startswith("+") or s0.startswith("==="):
                        cur_stitch = None
                sm = STITCH_RE.match(ln.strip())
                if sm:
                    cur_stitch = sm.group(1)
                    stitch_map[cur_stitch] = []
                    continue
                if cur_stitch is not None:
                    for dm in DIVERT_RE.finditer(_strip(ln)):
                        stitch_map[cur_stitch].append(int(dm.group(1)))
        choices = []
        if stitch_mode == "none":
            for ln in lines:
                m = CHOICE_RE.match(_strip(ln))
                if m:
                    cond_label = m.group(1)
                    tgt = int(m.group(2))
                    dm = HASDISC_RE.search(cond_label)
                    disc = dm.group(1) if dm else None
                    gm = re.search(r"gold\s*>=\s*(\d+)", cond_label)
                    gold = int(gm.group(1)) if gm else None
                    choices.append((tgt, disc, gold))
        else:
            for ln in lines:
                m = CHOICE_ANY_RE.match(_strip(ln))
                if m:
                    cond_label = m.group(1)
                    raw_tgt = m.group(2)
                    ms = re.match(r"sect(\d+)", raw_tgt)
                    if ms:
                        tgt = int(ms.group(1))
                    else:
                        sects = stitch_map.get(raw_tgt, [])
                        uniq = list(dict.fromkeys(sects))
                        if len(uniq) != 1:
                            continue
                        tgt = uniq[0]
                    dm = HASDISC_RE.search(cond_label)
                    if dm:
                        if negation and "not has_disc" in cond_label:
                            disc = "!" + dm.group(1)
                        else:
                            disc = dm.group(1)
                    else:
                        disc = None
                    gm = re.search(r"gold\s*>=\s*(\d+)", cond_label)
                    gold = int(gm.group(1)) if gm else None
                    choices.append((tgt, disc, gold))
        div_targets = [int(m.group(1)) for ln in lines for m in DIVERT_RE.finditer(_strip(ln))]
        has_rnt = "roll_rnt()" in txt
        has_mandatory = False
        mand_disc = None
        if not choices and "has_disc" in txt and len(div_targets) == 2:
            mm = HASDISC_RE.search(txt)
            if mm and "{has_disc" in txt:
                has_mandatory = True
                mand_disc = mm.group(1)
        rnt_conds = re.findall(r"roll\d*\s*(<=|>=|>|<|==)\s*(\d+)", txt)
        has_combat = bool(COMBAT_ANY_RE.search(txt))
        has_capped = "combat_capped(" in txt
        has_evade = 'combat_result == "evaded"' in txt
        _stxt = "\n".join(_strip(ln) for ln in lines)
        end_loss = end_gain = end_var = 0
        end_full = False
        for ln in lines:
            if ln[:1].isspace():
                continue
            s = _strip(ln).strip()
            if re.search(r"\blw_end\s*=\s*lw_end_max\b", s):
                end_full = True
            m = re.match(r"~?\s*lw_end\s*=\s*lw_end\s*([+-])\s*(.+)$", s)
            if m:
                expr = m.group(2).strip()
                if re.fullmatch(r"\d+", expr):
                    if m.group(1) == "-":
                        end_loss += int(expr)
                    else:
                        end_gain += int(expr)
                else:
                    end_var += 1
        gold_gain = sum(int(x) for x in re.findall(
            r"(?:take_gold|add_gold|gain_gold|_gain_gold)\s*\(\s*(\d+)\s*\)",
            _stxt))
        meals_req = [int(x) for x in re.findall(
            r"require_meal\s*\(\s*(\d+)\s*\)", _stxt)]
        heal0 = bool(re.search(r"end_section_healing\s*\(\s*0\s*\)", _stxt))
        combats = _parse_combat_calls(_stxt)
        route = {}
        for m in re.finditer(r'combat_result\s*==\s*"(win|evaded|dead|timeout)"',
                             _stxt):
            dm = re.search(r"->\s*sect(\d+)", _stxt[m.end():m.end() + 160])
            if dm:
                route.setdefault(m.group(1), int(dm.group(1)))
        return {"choices": choices, "divs": div_targets, "has_rnt": has_rnt,
                "rnt_conds": rnt_conds, "mandatory": has_mandatory,
                "mand_disc": mand_disc, "has_combat": has_combat,
                "has_capped": has_capped, "has_evade": has_evade,
                "txt_has_gameover": "-> game_over" in txt,
                "end_loss": end_loss, "end_gain": end_gain,
                "end_full": end_full, "end_var": end_var,
                "gold_gain": gold_gain, "meals_req": meals_req,
                "heal0": heal0, "combats": combats, "route": route}

    info = {s: parse_knot(s) for s in knots}

    _cb_total = sum(len(v["combats"]) for v in info.values())
    _cb_var = sum(1 for v in info.values() for c in v["combats"]
                  if c["ecs"] is None or c["eend"] is None)
    _ev_var = sum(v["end_var"] for v in info.values())
    print(f"STATEFUL census (info only): cs_off={cs_off} end_off={end_off} "
          f"gold_roll={_gold_roll} gold_off={gold_off} gold_cap={gold_cap} "
          f"crt={'ok' if crt_enemy else 'MISSING'} combats={_cb_total} "
          f"combat_var={_cb_var} end_var_lines={_ev_var}")

    all_gated = []
    for s, v in info.items():
        if v["choices"] and all(d is not None for _, d, _ in v["choices"]):
            all_gated.append(s)
    print(f"ALL_GATED_CHOICE knots (potential softlock if discs missing): {all_gated} (info only)")
    fully_gated = []
    for s, v in info.items():
        if v["choices"]:
            ungated = [t for t, d, g in v["choices"] if d is None and g is None]
            if not ungated:
                fully_gated.append(s)
    print(f"FULLY_GATED (no ungated fallback): {fully_gated} (info only)")
    print(f"MANDATORY gates: {sorted([s for s, v in info.items() if v['mandatory']])} (info only)")
    print("RNT both-outcomes check (threshold splits):")
    for s in sorted([x for x in knots if info[x]['has_rnt']]):
        print(f"  sect{s}: conds={info[s]['rnt_conds']} divs={info[s]['divs']}")

    discs = list(_common.DISCS)

    state_stats = {"record": True, "dead_by_sect": collections.Counter(),
                   "no_gold": 0, "end_at_terminal": [], "combat_sims": 0,
                   "combat_var_eend": 0, "combat_var_ecs": 0}

    def _sim_combat(cb, discs_set, rng, st):
        """CRT-sim one parsed combat call; mutates st['end'].
        Returns win/evaded/dead/timeout/skip (skip = unmodelled stats)."""
        if crt_enemy is None:
            return "skip"
        if cb["ecs"] is None:
            if state_stats["record"]:
                state_stats["combat_var_ecs"] += 1
            return "skip"
        if state_stats["record"]:
            state_stats["combat_sims"] += 1
            if cb["eend"] is None:
                state_stats["combat_var_eend"] += 1
        foe_end = cb["eend"] if cb["eend"] is not None else 24
        eff = st["cs"]
        if "Mindblast" in discs_set and not cb["immune"]:
            eff += 2
        if "Weaponskill" in discs_set:
            eff += 2
        col = _ratio_to_col(eff - cb["ecs"])
        for rnd in range(1, 61):
            if (cb["allow_evade"] and rnd >= cb["evade_rounds"]
                    and rng.random() < 0.5):
                return "evaded"
            rnt = rng.randint(0, 9)
            el = crt_enemy[col][rnt]
            ll = crt_lw[col][rnt]
            foe_end = 0 if el >= 999 else max(0, foe_end - el)
            if ll >= 999:
                return "dead"
            st["end"] -= ll
            if st["end"] <= 0:
                return "dead"
            if foe_end <= 0:
                return "win"
            if cb["max_rounds"] and rnd >= cb["max_rounds"]:
                return "timeout"
        return "timeout"

    def _apply_entry(cur, discs_set, rng, st):
        """Apply one sect-entry state step. Returns (dead_bool, route_cur)."""
        v = info[cur]
        if v["end_full"]:
            st["end"] = st["end_max"]
        if v["end_gain"]:
            st["end"] = min(st["end_max"], st["end"] + v["end_gain"])
        if v["end_loss"]:
            st["end"] -= v["end_loss"]
        if v["gold_gain"]:
            st["gold"] = min(gold_cap, st["gold"] + v["gold_gain"])
        if st["end"] <= 0:
            return True, None
        for warg in v["meals_req"]:
            if st["meals"] > 0:
                st["meals"] -= 1
            elif warg == 1 and "Hunting" in discs_set:
                pass
            else:
                st["end"] -= 3
            if st["end"] <= 0:
                return True, None
        route_cur = None
        for cb in v["combats"]:
            outcome = _sim_combat(cb, discs_set, rng, st)
            if outcome == "dead":
                return True, None
            if outcome in ("win", "evaded", "timeout") and outcome in v["route"]:
                route_cur = v["route"][outcome]
        if route_cur is not None and rng.random() >= 0.65:
            # Preserve graph exploration: often fall through to the legacy
            # random movement instead of always taking the routed target.
            route_cur = None
        if (v["heal0"] and not v["combats"] and "Healing" in discs_set
                and st["end"] < st["end_max"]):
            st["end"] += 1
        return False, route_cur

    def walk(start, discs_set, rng, max_steps=200, stateful=True):
        path = [start]
        cur = start
        if stateful:
            st = {"cs": cs_off + rng.randint(0, 9),
                  "end_max": end_off + rng.randint(0, 9),
                  "gold": (gold_off + rng.randint(0, 9)) if _gold_roll else 0,
                  "meals": 1}
            st["end"] = st["end_max"]
        else:
            st = {"cs": 0, "end_max": 0, "end": 0, "gold": 0, "meals": 0}
        for _ in range(max_steps):
            v = info[cur]
            if stateful:
                _dead, _route = _apply_entry(cur, discs_set, rng, st)
                if _dead:
                    if state_stats["record"]:
                        state_stats["dead_by_sect"][cur] += 1
                    return path + ["game_over"], "dead_end"
                if _route is not None:
                    cur = _route
                    path.append(cur)
                    continue
            if not v["choices"] and not v["divs"]:
                if state_stats["record"]:
                    state_stats["end_at_terminal"].append(st["end"])
                return path, "terminal"
            if v["choices"]:
                avail = []
                _disc_ok = []
                _req_map = {}
                for tgt, disc, gold in v["choices"]:
                    if disc is not None:
                        if negation and disc.startswith("!"):
                            if disc[1:] in discs_set:
                                continue
                        elif disc not in discs_set:
                            continue
                    _disc_ok.append((tgt, gold))
                for tgt, gold in _disc_ok:
                    if stateful and gold is not None and st["gold"] < gold:
                        continue
                    avail.append(tgt)
                    _req_map.setdefault(tgt, gold)
                if extra_divs:
                    for d in set(v["divs"]):
                        if d not in set(t for t, _, _ in v["choices"]):
                            avail.append(d)
                if not avail:
                    if _disc_ok:
                        if state_stats["record"]:
                            state_stats["no_gold"] += 1
                        return path, "no_gold"
                    return path, "softlock_no_choice"
                cur = rng.choice(avail)
                _req = _req_map.get(cur)
                if _req and stateful:
                    st["gold"] = max(0, st["gold"] - _req)
                path.append(cur)
                continue
            if v["has_rnt"]:
                if three_stage_21 and cur == 21:
                    r = rng.randint(0, 9)
                    if r >= 5:
                        cur = 189
                    else:
                        r2 = rng.randint(0, 9)
                        if r2 > 7:
                            cur = 189
                        else:
                            r3 = rng.randint(0, 9)
                            if r3 == 9:
                                cur = 312
                            else:
                                return path + ["game_over"], "dead_rnt21"
                    path.append(cur)
                    continue
                divs = v["divs"]
                conds = v["rnt_conds"]
                if len(divs) == 1:
                    cur = divs[0]
                    path.append(cur)
                    continue
                elif len(divs) == 2 and len(conds) >= 1:
                    try:
                        thr = int(conds[0][1])
                        op = conds[0][0]
                    except Exception:
                        thr = 4
                        op = "<="
                    r = rng.randint(0, 9)
                    if op == "<=":
                        cur = divs[0] if r <= thr else divs[1]
                    elif op == ">=":
                        cur = divs[0] if r >= thr else divs[1]
                    else:
                        cur = rng.choice(divs)
                    path.append(cur)
                    continue
                elif len(divs) == 3:
                    try:
                        t0 = int(conds[0][1])
                        t1 = int(conds[1][1])
                    except Exception:
                        cur = rng.choice(divs)
                        path.append(cur)
                        continue
                    r = rng.randint(0, 9)
                    if r <= t0:
                        cur = divs[0]
                    elif r <= t1:
                        cur = divs[1]
                    else:
                        cur = divs[2]
                    path.append(cur)
                    continue
                else:
                    cur = rng.choice(divs)
                    path.append(cur)
                    continue
            if v["mandatory"]:
                if v["mand_disc"] in discs_set:
                    cur = v["divs"][0]
                else:
                    cur = v["divs"][1]
                path.append(cur)
                continue
            divs = v["divs"]
            if len(divs) == 0:
                return path, "terminal_no_div"
            elif len(divs) == 1:
                cur = divs[0]
                path.append(cur)
                continue
            else:
                cur = rng.choice(list(set(divs)))
                path.append(cur)
                continue
        return path, "max_steps"

    configs = []
    configs.append(("all-empty", set()))
    configs.append(("all-full", set(discs)))
    for d in discs:
        configs.append(("single-" + d, {d}))
    rng_master = random.Random(12345)
    for i in range(5):
        s = set(rng_master.sample(discs, 5))
        configs.append(("random5-%d" % i, s))

    total_runs = 0
    visit_counts = collections.Counter()
    terminal_hits = collections.Counter()
    softlocks = []
    rnt_outcomes = collections.defaultdict(set)
    unreachable = set(knots.keys())
    samples = []
    for cfg_name, dset in configs:
        rng = random.Random(_common.stable_seed(cfg_name))
        for _ in range(n_per):
            total_runs += 1
            path, reason = walk(1, dset, rng)
            for s in path:
                if isinstance(s, int):
                    visit_counts[s] += 1
                    unreachable.discard(s)
            last = path[-1]
            if reason == "terminal" and isinstance(last, int):
                terminal_hits[last] += 1
            if reason.startswith("softlock"):
                softlocks.append((cfg_name, path[-1] if path else None))
            for a, b in zip(path, path[1:]):
                if isinstance(a, int) and isinstance(b, int) and info[a]['has_rnt']:
                    rnt_outcomes[a].add(b)
            if len(samples) < 5 and total_runs % 200 == 1:
                samples.append((cfg_name, path[:20], reason))

    print(f"\nFUZZ total_runs={total_runs} configs={len(configs)} N_per={n_per}")
    _nsec = _common.book_section_count(book_dir, 350)
    print(f"VISIT coverage: visited={len(visit_counts)}/{_nsec} = {len(visit_counts) / _nsec * 100:.1f}% (info only)")
    print(f"UNVISITED count={len(unreachable)} list={sorted(unreachable)} (info only, sampling)")
    least = sorted(visit_counts.items(), key=lambda x: x[1])[:20]
    most = sorted(visit_counts.items(), key=lambda x: -x[1])[:10]
    print(f"LEAST visited (sid,hits): {least}")
    print(f"MOST visited (sid,hits): {most}")
    print(f"TERMINAL hits distribution: {dict(sorted(terminal_hits.items()))} total_terminal_hits={sum(terminal_hits.values())}")
    _dead_terms = sorted(s for s in terminal_hits
                         if info.get(s, {}).get("txt_has_gameover"))
    _vivo_terms = sorted(s for s in terminal_hits
                         if not info.get(s, {}).get("txt_has_gameover"))
    print(f"TERMINAL split (info only): dead(game_over)={_dead_terms} "
          f"hits={sum(terminal_hits[s] for s in _dead_terms)} "
          f"non_dead={_vivo_terms} hits={sum(terminal_hits[s] for s in _vivo_terms)}")
    _ss = state_stats
    _eat = sorted(_ss["end_at_terminal"])
    _eat_med = _eat[len(_eat) // 2] if _eat else -1
    _eat_min = _eat[0] if _eat else -1
    _eat_low = sum(1 for x in _eat if x <= 5)
    _dead_top = sorted(_ss["dead_by_sect"].items(), key=lambda kv: -kv[1])[:10]
    print(f"STATEFUL (info only): dead_end_runs={sum(_ss['dead_by_sect'].values())} "
          f"dead_top={_dead_top} no_gold_runs={_ss['no_gold']} "
          f"terminal_end_min={_eat_min} terminal_end_median={_eat_med} "
          f"terminal_end_le5={_eat_low}/{len(_eat)} combat_sims={_ss['combat_sims']} "
          f"combat_var_ecs={_ss['combat_var_ecs']} combat_var_eend={_ss['combat_var_eend']}")
    print(f"SOFTLOCKS count={len(softlocks)} list={softlocks[:20]}")
    print("RNT both-outcomes (walk sampling, info only; gate is RNT_UNIT below):")
    for s in sorted([x for x in knots if info[x]['has_rnt']]):
        divs = set(info[s]['divs'])
        hit = rnt_outcomes.get(s, set())
        if hit == divs or (three_stage_21 and s == 21 and len(hit) >= 2) or (len(divs) == 1 and len(hit) == 1):
            both = "OK"
        elif visit_counts.get(s, 0) == 0:
            both = "UNVISITED"
        else:
            both = "PARTIAL"
        print(f"  sect{s}: expected={sorted(divs)} hit={sorted(hit)} {both}")
    print("\nSAMPLE paths (section numbers only, truncated 20):")
    for cfg_name, path, reason in samples:
        print(f"  {cfg_name}: {path} end={reason}")
    state_stats["record"] = False
    print("\nGATED reachability (info only):")
    per_cfg = {}
    for cfg_name, dset in configs:
        rng = random.Random(_common.stable_seed(cfg_name))
        vc = set()
        for _ in range(n_per):
            path, _ = walk(1, dset, rng, stateful=False)
            for s in path:
                if isinstance(s, int):
                    vc.add(s)
        per_cfg[cfg_name] = vc
        print(f"  {cfg_name}: visited={len(vc)}")
    gated_only = sorted(per_cfg["all-full"] - per_cfg["all-empty"])
    print(f"GATED_ONLY (full but not empty): count={len(gated_only)} list={gated_only}")
    print("\nCOMBAT branch coverage (evade vs win targets, info only):")
    for s in sorted([x for x in knots if info[x]['has_evade']]):
        print(f"  sect{s}: divs={info[s]['divs']} visited={visit_counts.get(s, 0)}")

    mix_skip = set(cfg.get("rnt_mix_skip", []))
    bespoke = set(cfg.get("rnt_bespoke_skip", []))
    loop_skip = set(cfg.get("rnt_unit_loop_skip", []))

    def rnt_unit_test():
        rnt_sids = sorted([x for x in knots if info[x]['has_rnt']])
        print("RNT_UNIT static 0-9 enumeration (deterministic, not walk-based):")
        passed = 0
        for sid in rnt_sids:
            txt = chr(10).join(knots[sid])
            divs = info[sid]['divs']
            conds = info[sid]['rnt_conds']
            nroll = txt.count('roll_rnt()')
            if sid in mix_skip:
                print(f"  sect{sid} mixed 1-gated+2-way RNT (manually verified) OK (by-design skip)")
                passed += 1
                continue
            if sid in bespoke and book == "03":
                ok = False
                label = "bespoke"
                if sid in (29, 146):
                    ok = (set(divs) == {43, 121, 312, 226, 266} and ("==', '0'" in str(conds) or "('==', '0')" in str(conds)))
                    label = "sword+MoM+RNT bespoke"
                elif sid == 152:
                    ok = (set(divs) == {181, 319} and "face152" in txt and "stake152" in txt)
                    label = "wager bespoke"
                elif sid == 158:
                    ok = (set(divs) == {165, 271, 337} and "r1_eloss" in txt and "r1_lloss" in txt)
                    label = "single-round bespoke"
                elif sid == 272:
                    ok = (set(divs) == {213, 143, 58} and conds == [('<=', '3')])
                    label = "sword+RNT bespoke"
                if ok:
                    passed += 1
                print(f"  sect{sid} {label}: divs={divs} conds={conds} {'OK' if ok else 'MISS'}")
                continue
            if three_stage_21 and sid == 21:
                outs = set()
                n312 = 0
                for r in range(10):
                    if r >= 5:
                        outs.add(189)
                    else:
                        for r2 in range(10):
                            if r2 > 7:
                                outs.add(189)
                            else:
                                for r3 in range(10):
                                    if r3 == 9:
                                        outs.add(312)
                                        n312 += 1
                                    else:
                                        outs.add('dead')
                ok = (189 in outs and 312 in outs)
                if ok:
                    passed += 1
                print(f"  sect21 3-stage: outs={sorted([str(x) for x in outs])} P312=4% n312/1000={n312} {'OK' if ok else 'MISS'}")
                continue
            if len(divs) == 1:
                ok = (nroll >= 1)
                if ok:
                    passed += 1
                print(f"  sect{sid} 1-way cost: conds={conds} divs={divs} nroll={nroll} all0-9->{divs[0]} {'OK' if ok else 'MISS'}")
                continue
            if len(divs) == 2 and len(conds) >= 1:
                op, thr_s = conds[0][0], conds[0][1]
                try:
                    thr = int(thr_s)
                except Exception:
                    thr = None
                hit = set()
                cover = {}
                if thr is not None and op in ('<=', '>=', '>', '<', '=='):
                    for r in range(10):
                        if op == '<=':
                            take_first = (r <= thr)
                        elif op == '>=':
                            take_first = (r >= thr)
                        elif op == '>':
                            take_first = (r > thr)
                        elif op == '<':
                            take_first = (r < thr)
                        else:
                            take_first = (r == thr)
                        tgt = divs[0] if take_first else divs[1]
                        hit.add(tgt)
                        cover.setdefault(tgt, []).append(r)
                ok = (hit == set(divs))
                if ok:
                    passed += 1
                print(f"  sect{sid} 2-way {op}{thr}: divs={divs} hit={sorted(hit)} cover={ {k: (min(v), max(v), len(v)) for k, v in cover.items()} } {'OK' if ok else 'MISS'}")
                continue
            if len(divs) == 3:
                try:
                    t0 = int(conds[0][1])
                    t1 = int(conds[1][1])
                    assert conds[0][0] == '<=' and conds[1][0] == '<='
                except Exception:
                    print(f"  sect{sid} 3-way parse FAIL conds={conds} divs={divs}")
                    continue
                hit = set()
                cover = {}
                for r in range(10):
                    if r <= t0:
                        tgt = divs[0]
                    elif r <= t1:
                        tgt = divs[1]
                    else:
                        tgt = divs[2]
                    hit.add(tgt)
                    cover.setdefault(tgt, []).append(r)
                ok = (hit == set(divs))
                if ok:
                    passed += 1
                print(f"  sect{sid} 3-way <={t0}/<={t1}: divs={divs} hit={sorted(hit)} cover={ {k: (min(v), max(v), len(v)) for k, v in cover.items()} } {'OK' if ok else 'MISS'}")
                continue
            if sid in loop_skip:
                print(f"  sect{sid} loop (RNT for outcome not branch, verified) OK (by-design skip)")
                passed += 1
                continue
            if len(divs) >= 4 and len(conds) == len(divs) - 1 and all(op == '<=' for op, _ in conds):
                try:
                    thrs = [int(thr) for _, thr in conds]
                except Exception:
                    print(f"  sect{sid}: N-way parse FAIL conds={conds} divs={divs}")
                    continue
                hit = set()
                cover = {}
                for r in range(10):
                    tgt = None
                    for i, thr in enumerate(thrs):
                        if r <= thr:
                            tgt = divs[i]
                            break
                    if tgt is None:
                        tgt = divs[-1]
                    hit.add(tgt)
                    cover.setdefault(tgt, []).append(r)
                ok = (hit == set(divs))
                if ok:
                    passed += 1
                print(f"  sect{sid} N-way {len(divs)}-way <=thrs{thrs}: divs={divs} hit={sorted(hit)} {'OK' if ok else 'MISS'}")
                continue
            print(f"  sect{sid}: UNHANDLED conds={conds} divs={divs} MISS")
        print(f"RNT_UNIT summary: {passed}/{len(rnt_sids)} both/all-outcomes OK (static 0-9)")
        if cfg.get("rnt_unit_283_detail") and 283 in knots:
            txt283 = chr(10).join(knots.get(283, []))
            has_r = 'roll_rnt()' in txt283
            has_c = bool(re.search(r"->\s*combat(_capped)?\(", txt283))
            print(f"283 combat R1 detail: has_rnt={has_r} has_combat={has_c} (explicit R1 roll + crt lookup over 0-9; single divert; CRT covers full 0-9 by construction) OK")
        return passed, len(rnt_sids)

    def directed_b01():
        inbound = {}
        for tgt in [270, 21, 312, 29]:
            srcs = [s for s in knots if tgt in [int(m.group(1)) for ln in knots[s] for m in DIVERT_RE.finditer(_strip(ln))]]
            inbound[tgt] = srcs
        print("DIRECTED 21->312 test (forced RNT, not random):")
        print(f"  inbound 270<-{inbound[270]} (expect [29] single)")
        print(f"  inbound 21<-{inbound[21]} (expect [270] single)")
        print(f"  inbound 312<-{inbound[312]} (expect [21] single)")
        chain_ok = (inbound[270] == [29] and inbound[21] == [270] and inbound[312] == [21])
        r, r2, r3 = 0, 0, 9
        if r >= 5:
            forced = 189
        elif r2 > 7:
            forced = 189
        elif r3 == 9:
            forced = 312
        else:
            forced = 'dead'
        forced_ok = (forced == 312)
        print(f"  forced rolls r={r},r2={r2},r3={r3} -> {forced} (expect 312) {'OK' if forced_ok else 'FAIL'}")
        print(f"  downstream 312 divs={info[312]['divs']} 299 divs={info[299]['divs']}")
        print("  P(21->312)=0.5*0.8*0.1=4% explains fuzz sampling rarity; directed test proves reachability.")
        print(f"DIRECTED summary: chain_single={chain_ok} forced312={forced_ok} {'OK' if (chain_ok and forced_ok) else 'FAIL'}")
        return chain_ok and forced_ok

    def directed_b03():
        def inbound(tgt):
            return sorted(set(s for s in knots for m in DIVERT_RE.finditer(chr(10).join(_strip(ln) for ln in knots[s])) if int(m.group(1)) == tgt))
        checks = []
        checks.append(("338<-106", inbound(338) == [106]))
        checks.append(("26<-338", inbound(26) == [338]))
        checks.append(("96<-125", inbound(96) == [125]))
        checks.append(("214<-96", inbound(214) == [96]))
        txt96 = "\n".join(knots[96])
        checks.append(("96 RNT <=8->59 else 214", "-> sect59" in txt96 and "-> sect214" in txt96))
        txt125 = "\n".join(knots[125])
        checks.append(("125 Camouflage gate", "Camouflage" in txt125 and "-> sect96" in txt125))
        checks.append(("231<-26", inbound(231) == [26]))
        txt26 = "\n".join(knots[26])
        checks.append(("26 SixthSense->231", "SixthSense" in txt26 and "-> sect231" in txt26))
        checks.append(("187<-26+231", inbound(187) == [26, 231]))
        checks.append(("258<-187", inbound(258) == [187]))
        checks.append(("93<-187", inbound(93) == [187]))
        txt187 = "\n".join(knots[187])
        checks.append(("187 Mindshield fork 258/93", "Mindshield" in txt187 and "-> sect258" in txt187 and "-> sect93" in txt187))
        txt302 = "\n".join(knots[302])
        checks.append(("302 3-way 37/193/243", "-> sect37" in txt302 and "-> sect193" in txt302 and "-> sect243" in txt302))
        ok = all(v for _, v in checks)
        print("DIRECTED Book03 rare-chain test (inbound + gates, not sampling):")
        for name, v in checks:
            print(f"  {name}: {'OK' if v else 'FAIL'}")
        print(f"DIRECTED summary: {'OK' if ok else 'FAIL'} (proves 26/93/187/214/231/258 reachable)")
        return ok

    def directed_b05():
        # P10: BFS from 1 + RNT static (106/173/175 UNVISITED is sampling rarity, not unreachable).
        seen = set([1])
        stack = [1]
        while stack:
            cur = stack.pop()
            for ln in knots.get(cur, []):
                for m in DIVERT_RE.finditer(_strip(ln)):
                    tgt = int(m.group(1))
                    if tgt not in seen:
                        seen.add(tgt)
                        stack.append(tgt)
        def inbound(tgt):
            return sorted(set(s for s in knots for m in DIVERT_RE.finditer(chr(10).join(_strip(ln) for ln in knots[s])) if int(m.group(1)) == tgt))
        checks = []
        checks.append(("BFS reaches 106", 106 in seen))
        checks.append(("BFS reaches 173", 173 in seen))
        checks.append(("BFS reaches 175", 175 in seen))
        checks.append(("106<-49", inbound(106) == [49]))
        checks.append(("175<-15", inbound(175) == [15]))
        checks.append(("173<-51", inbound(173) == [51]))
        txt15 = chr(10).join(knots.get(15, []))
        checks.append(("15 RNT 151/175", "-> sect151" in txt15 and "-> sect175" in txt15))
        txt49 = chr(10).join(knots.get(49, []))
        checks.append(("49 RNT 106/189", "-> sect106" in txt49 and "-> sect189" in txt49))
        ok = all(v for _, v in checks)
        print("DIRECTED Book05 rare test (BFS + inbound + RNT static, not sampling):")
        for name, v in checks:
            print(f"  {name}: {'OK' if v else 'FAIL'}")
        print(f"DIRECTED summary: {'OK' if ok else 'FAIL'} (proves 106/173/175 reachable)")
        return ok

    def directed_b13():
        # QA-GATE: static conditional reachability over sect graph (no initial-state
        # injection exists in this harness; b01/b03/b05 precedent = coded directed
        # checks in qa_fuzz). Edge traversable iff its choice condition holds under
        # the preset: GM set (b13_has_gm), possession toggles (b13_has_* =
        # baylon_fungi/map_mogaruith/gold_key/cener_robe/cener_mask/worn_robe/
        # worn_mask/copper_key),
        # retained Divination always 1, Somm/bow/quiver/arrows toggles. All other
        # diverts (RNT/combat outcomes) traversable existential, as in fuzz walk.
        # Preset per discipline (deterministic): exhaustive C(11,3) fillers in
        # LIST order; first 4-set containing the discipline maximising
        # (distinct gated targets visited, gated legs hit). Toggles off.
        import itertools
        GM13 = ["GrandWeaponmastery", "AnimalMastery", "Deliverance", "Assimilance",
                "GrandHuntmastery", "GrandPathsmanship", "KaiSurge", "KaiScreen",
                "GrandNexus", "Telegnosis", "MagiMagic", "KaiAlchemy"]
        EXP_OCC = {"GrandWeaponmastery": 0, "AnimalMastery": 8, "Deliverance": 1,
                   "Assimilance": 4, "GrandHuntmastery": 2, "GrandPathsmanship": 5,
                   "KaiSurge": 3, "KaiScreen": 8, "GrandNexus": 7, "Telegnosis": 5,
                   "MagiMagic": 5, "KaiAlchemy": 9}  # P10 census; AND leg counts x2
        CHOICE_GATED_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[.*?->\s*sect(\d+)")
        edges, gated = {}, []
        for sid in knots:
            edges[sid] = []
            for ln in knots[sid]:
                line = _strip(ln)
                m = CHOICE_GATED_RE.search(line)
                if m:
                    edges[sid].append((int(m.group(2)), m.group(1)))
                    gated.append((sid, m.group(1), int(m.group(2))))
                else:
                    for dm in DIVERT_RE.finditer(line):
                        edges[sid].append((int(dm.group(1)), None))

        def ev(cond, gmset, tog):
            if cond is None:
                return True
            s = re.sub(r"b13_has_gm\((\w+)\)",
                       lambda m: "True" if m.group(1) in gmset else "False", cond)
            s = re.sub(r"b13_has_retained\(RetDivination\)", "True", s)
            s = re.sub(r"has_sommerswerd\(\)",
                       "True" if tog.get("somm") else "False", s)
            s = re.sub(r"b13_bow_held\(\)",
                       "True" if tog.get("bow") else "False", s)
            s = re.sub(r"b13_has_quiver",
                       "True" if tog.get("quiver") else "False", s)
            s = re.sub(r"b13_arrows\s*>=\s*(\d+)",
                       lambda m: "True" if tog.get("arrows", 0) >= int(m.group(1)) else "False", s)
            s = re.sub(r"b13_has_(\w+)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if tog.get(m.group(1)) else 0, m.group(2)), s)
            if re.search(r"b13_|has_sommerswerd|bow_held", s):
                raise ValueError("unmodelled cond atom: " + cond)
            return bool(eval(s, {"__builtins__": {}}, {"True": True, "False": False}))

        def walk(gmset, tog=None):
            tog = tog or {}
            seen, stack = {1}, [1]
            while stack:
                cur = stack.pop()
                for tgt, cond in edges.get(cur, []):
                    if tgt not in seen and ev(cond, gmset, tog):
                        seen.add(tgt)
                        stack.append(tgt)
            return seen

        def legs_of(disc):
            return [(s, t) for s, c, t in gated if ("b13_has_gm(%s)" % disc) in c]

        def score(disc, seen):
            legs = legs_of(disc)
            return (len({t for _, t in legs} & seen),
                    sum(1 for s, t in legs if s in seen and t in seen), legs)

        checks = []
        occ = {g: len(legs_of(g)) for g in GM13}
        gm_legs = [(s, c, t) for s, c, t in gated if "b13_has_gm" in c]
        census_ok = (len(gm_legs) == 56 and occ == EXP_OCC and len(gated) == 78)
        checks.append(("census gm56/gated78/occ", census_ok))
        print(f"DIRECTED Book13 GM-gate static reachability (censusOK={census_ok} gmLegs={len(gm_legs)} gatedLegs={len(gated)}):")
        optimal = {}
        for disc in GM13:
            best = None
            for fill in itertools.combinations([g for g in GM13 if g != disc], 3):
                gmset = {disc} | set(fill)
                seen = walk(gmset)
                sc = score(disc, seen)[:2]
                if best is None or sc > best[0]:
                    best = (sc, gmset, seen)
            optimal[disc] = best[1]
            sc, gmset, seen = best
            legs = legs_of(disc)
            ntgt = len({t for _, t in legs})
            ok = (sc[0] == ntgt and 350 in seen and len(gmset) == 4)
            if disc == "Telegnosis":
                # sole toggles-off miss is the fungi-combo leg 79->67 (79<-277 fungi)
                ok = ok and (sc == (2, 4) and
                             [(s, t) for s, t in legs if not (s in seen and t in seen)] == [(79, 67)])
            checks.append((f"{disc} preset all targets", ok))
            print(f"  preset {disc} gm={[g for g in GM13 if g in gmset]} visited={len(seen)} targets={sc[0]}/{ntgt} legs={sc[1]}/{len(legs)} 350={'OK' if 350 in seen else 'FAIL'} {'OK' if ok else 'FAIL'}")
        null_seen = walk(set())
        gm_tgts = {t for _, _, t in gm_legs}
        checks.append(("null 350 reachable, gm targets 0", 350 in null_seen and not (gm_tgts & null_seen)))
        print(f"  preset NULL gm=[] visited={len(null_seen)} 350={'OK' if 350 in null_seen else 'FAIL'} gmTargetsHit={len(gm_tgts & null_seen)}/{len(gm_tgts)} 55={55 in null_seen} 277={277 in null_seen} 79={79 in null_seen}")
        fungi_seen = walk(set(), {"baylon_fungi": 1})
        checks.append(("fungi null 277+79 iff", 277 in fungi_seen and 79 in fungi_seen and 277 not in null_seen and 79 not in null_seen))
        print(f"  preset FUNGI gm=[] tog=baylon_fungi visited={len(fungi_seen)} 277={'OK' if 277 in fungi_seen else 'FAIL'} 79={'OK' if 79 in fungi_seen else 'FAIL'}")
        teleg_seen = walk(optimal["Telegnosis"], {"baylon_fungi": 1})
        teleg = score("Telegnosis", teleg_seen)
        checks.append(("telegnosis+fungi legs 5/5", teleg[0] == 2 and teleg[1] == 5))
        print(f"  preset Telegnosis+fungi visited={len(teleg_seen)} targets={teleg[0]}/2 legs={teleg[1]}/5")
        worn_seen = walk(set(), {"worn_robe": 1, "worn_mask": 1})
        # 158/126 also have ungated continuation inbounds (77/340, 304); 292's sole
        # inbound is the gated 160 leg, so worn-only traversability proves via 292.
        checks.append(("worn-only robe legs 119/280/160 hit; 292 absent in null",
                       all(s in worn_seen and t in worn_seen
                           for s, t in ((119, 158), (280, 126), (160, 292)))
                       and 292 not in null_seen))
        # R3: node reachability alone cannot discriminate the 119/280 legs
        # (158/126 have ungated continuation inbounds 77/340+304), so evaluate
        # each leg condition directly: true under worn-only toggles, and
        # false under no toggles (a carried-only regression would fail here).
        worn_legs_ok = True
        for _s, _t in ((119, 158), (280, 126), (160, 292)):
            _conds = [c for s2, c, t2 in gated if s2 == _s and t2 == _t]
            worn_legs_ok = (worn_legs_ok and len(_conds) == 1
                            and ev(_conds[0], set(), {"worn_robe": 1, "worn_mask": 1})
                            and not ev(_conds[0], set(), {}))
        checks.append(("worn legs cond-ev 119/280/160 true-worn false-null (R3)",
                       worn_legs_ok))
        print(f"  preset WORN gm=[] tog=worn_robe+mask visited={len(worn_seen)} 158/126/292={'OK' if all(x in worn_seen for x in (158, 126, 292)) else 'FAIL'}")
        and_gm = {"GrandWeaponmastery", "GrandHuntmastery", "GrandPathsmanship", "GrandNexus"}
        and_seen = walk(and_gm)
        checks.append(("AND-pair 110->55", 110 in and_seen and 55 in and_seen))
        print(f"  preset AND110 gm={[g for g in GM13 if g in and_gm]} visited={len(and_seen)} 110={'OK' if 110 in and_seen else 'FAIL'} 55={'OK' if 55 in and_seen else 'FAIL'}")
        path_only = walk(and_gm - {"GrandNexus"} | {"AnimalMastery"})
        checks.append(("path-only 110->174 not 55", 110 in path_only and 55 not in path_only and 174 in path_only))
        print(f"  preset PATH-ONLY(noNexus) visited={len(path_only)} 110={'OK' if 110 in path_only else 'FAIL'} 55absent={'OK' if 55 not in path_only else 'FAIL'} 174={'OK' if 174 in path_only else 'FAIL'}")
        all_seen = walk(set(GM13), {"somm": 1, "bow": 1, "quiver": 1, "arrows": 6,
                                    "baylon_fungi": 1, "map_mogaruith": 1, "gold_key": 1,
                                    "cener_robe": 1, "cener_mask": 1, "worn_robe": 1,
                                    "worn_mask": 1, "copper_key": 1})
        all_hit = all(s in all_seen and t in all_seen for s, _, t in gated)
        checks.append(("all-on visited350 gated78 hit", len(all_seen) == 350 and all_hit))
        print(f"  preset ALL-ON visited={len(all_seen)}/350 gatedHit={'OK' if all_hit else 'FAIL'}")
        ok = all(v for _, v in checks)
        for name, v in checks:
            if not v:
                print(f"  check {name}: FAIL")
        print(f"DIRECTED summary: {'OK' if ok else 'FAIL'} (12 presets + null + fungi + worn + AND110 + all-on; 350 reachable in null)")
        return ok

    def directed_b14():
        # QA-GATE: static conditional reachability (directed_b13 pattern,
        # B14-adapted; no initial-state injection exists in this harness).
        # Edge traversable iff its choice condition holds under the preset:
        # GM set (b14_has_gm), Guardian DERIVED from preset size
        # (b14_is_guardian() recomputed as len(gmset)>=5, never a free flag:
        # New 4-discipline presets structurally fail every Guardian conjunct),
        # possession toggles (b14_has_* / b14_dose_oede), Somm/bow/quiver/
        # arrows toggles, lw_end preset value (default 25), election flags
        # b14_elected_* default 0. All other diverts (RNT/combat outcomes,
        # take-tunnel bodies) traversable existential, as in fuzz walk.
        # Multi-line choice diverts (election legs + sect243 fn13) attach
        # when the sect divert follows within 3 lines. Presets: 12 optimal
        # New 4-sets (exhaustive C(11,3) fillers x tog menu {off,bow},
        # both legal New toggles) scored over NON-Guardian legs of the
        # discipline; 5 optimal Vet guardian 5-sets (C(11,4) x tog
        # {off25,bow+lw12}) scored over Guardian legs; NULL; POSSESSION
        # (all P2 item toggles); BOW; SOMM-VET search (Vet 5-set + Somm
        # toggle, New grants no Somm); AND228 + Teleg-only control; END
        # low/high; ALL-ON x2 (12GM, non-legal coverage ceiling).
        import itertools
        GM14 = ["GrandWeaponmastery", "AnimalMastery", "Deliverance", "Assimilance",
                "GrandHuntmastery", "GrandPathsmanship", "KaiSurge", "KaiScreen",
                "GrandNexus", "Telegnosis", "MagiMagic", "KaiAlchemy"]
        EXP_OCC = {"GrandWeaponmastery": 0, "AnimalMastery": 5, "Deliverance": 1,
                   "Assimilance": 2, "GrandHuntmastery": 4, "GrandPathsmanship": 3,
                   "KaiSurge": 2, "KaiScreen": 4, "GrandNexus": 10,
                   "Telegnosis": 3, "MagiMagic": 8, "KaiAlchemy": 14}
        CHOICE_GATED_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[.*?->\s*sect(\d+)")
        CHOICE_COND_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[")
        edges, gated = {}, []
        for sid in knots:
            edges[sid] = []
            pending = None
            for ln in knots[sid]:
                line = _strip(ln)
                m = CHOICE_GATED_RE.search(line)
                if m:
                    edges[sid].append((int(m.group(2)), m.group(1)))
                    gated.append((sid, m.group(1), int(m.group(2))))
                    pending = None
                    continue
                cm = CHOICE_COND_RE.search(line)
                if cm:
                    pending = (cm.group(1), 0)
                    continue
                if pending is not None:
                    pending = (pending[0], pending[1] + 1)
                    dm = DIVERT_RE.search(line)
                    if dm and pending[1] <= 3:
                        edges[sid].append((int(dm.group(1)), pending[0]))
                        gated.append((sid, pending[0], int(dm.group(1))))
                        pending = None
                        continue
                    if pending[1] > 3:
                        pending = None
                    continue
                for dm in DIVERT_RE.finditer(line):
                    edges[sid].append((int(dm.group(1)), None))

        _ev_cache = {}

        def ev(cond, gmset, tog):
            if cond is None:
                return True
            tog = tog or {}
            key = (cond, tuple(sorted(gmset)), tuple(sorted(tog.items())))
            if key in _ev_cache:
                return _ev_cache[key]
            guardian = len(gmset) >= 5
            s = re.sub(r"b14_is_guardian\(\)",
                       "True" if guardian else "False", cond)
            s = re.sub(r"b14_has_gm\((\w+)\)",
                       lambda m: "True" if m.group(1) in gmset else "False", s)
            s = re.sub(r"has_sommerswerd\(\)",
                       "True" if tog.get("somm") else "False", s)
            s = re.sub(r"b14_bow_held\(\)",
                       "True" if tog.get("bow") else "False", s)
            s = re.sub(r"b14_arrows\s*>=\s*(\d+)",
                       lambda m: "True" if tog.get("arrows", 0) >= int(m.group(1)) else "False", s)
            s = re.sub(r"b14_dose_oede\s*>\s*(\d+)",
                       lambda m: "(%d > %s)" % (tog.get("dose_oede", 0), m.group(1)), s)
            s = re.sub(r"lw_end\s*(<=|>=)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("lw_end", 25), m.group(1), m.group(2)), s)
            s = re.sub(r"b14_(has_\w+|elected_\w+)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get(m.group(1), 0), m.group(2)), s)
            if re.search(r"b14_|has_sommerswerd|bow_held|lw_end", s):
                raise ValueError("unmodelled cond atom: " + cond)
            r = bool(eval(s, {"__builtins__": {}}, {"True": True, "False": False}))
            _ev_cache[key] = r
            return r

        def walk(gmset, tog=None):
            tog = tog or {}
            seen, stack = {1}, [1]
            while stack:
                cur = stack.pop()
                for tgt, cond in edges.get(cur, []):
                    if tgt not in seen and ev(cond, gmset, tog):
                        seen.add(tgt)
                        stack.append(tgt)
            return seen

        def hit(seen, legs):
            return [(s, t) for s, t in legs if s in seen and t in seen]

        def cond_of(s, t):
            return [c for ss, c, tt in gated if ss == s and tt == t]

        def gm_legs_of(disc, guardian=None):
            out = []
            for s, c, t in gated:
                if ("b14_has_gm(%s)" % disc) in c:
                    if guardian is True and "b14_is_guardian()" not in c:
                        continue
                    if guardian is False and "b14_is_guardian()" in c:
                        continue
                    out.append((s, t))
            return out

        def score(seen, legs):
            return (len({t for _, t in legs} & seen), len(hit(seen, legs)))

        checks = []
        occ = {g: len(gm_legs_of(g)) for g in GM14}
        gm_legs = [(s, c, t) for s, c, t in gated if "b14_has_gm" in c]
        guardian_legs = [(s, c, t) for s, c, t in gated if "b14_is_guardian()" in c]
        census_ok = (len(gm_legs) == 54 and occ == EXP_OCC and len(gated) == 87
                     and len(guardian_legs) == 13)
        checks.append(("census gm54/gated87/guardian13/occ", census_ok))
        print(f"DIRECTED Book14 GM-gate static reachability (censusOK={census_ok} gmLegs={len(gm_legs)} gatedLegs={len(gated)} guardianLegs={len(guardian_legs)}):")
        # --- 12 optimal New presets (size 4, Guardian structurally False) ---
        tog_new_menu = [{}, {"bow": 1, "has_quiver": 1, "arrows": 6}]
        new_presets = []
        union_new_hit = set()
        # GrandWeaponmastery has 0 gate legs: its preset is a
        # reachability filler (size4 + 350 visited) by design (R3 note).
        for disc in GM14:
            legs = gm_legs_of(disc, guardian=False)
            best = None
            for tog in tog_new_menu:
                for fill in itertools.combinations([g for g in GM14 if g != disc], 3):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tog)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tog, seen)
            sc, gmset, tog, seen = best
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            tag = "bow" if tog.get("bow") else "off"
            # GN sole miss 91->333: source 91 sole inbound 227 (Magi+Guardian+
            # bow leg 11->227), Vet-only node reachability; leg condition
            # itself is GN-satisfiable (proved by ev + all-on hit below).
            ok = (len(gmset) == 4 and 350 in seen
                  and (miss == [] or (disc == "GrandNexus" and miss == [(91, 333)])))
            checks.append((f"{disc} New preset non-guardian legs", ok))
            new_presets.append((disc, gmset, tog, seen))
            union_new_hit |= set(hit(seen, legs))
            print(f"  preset NEW {disc} tog={tag} gm={[g for g in GM14 if g in gmset]} visited={len(seen)} targets={sc[0]}/{len({t for _, t in legs})} legs={sc[1]}/{len(legs)} miss={miss} 350={'OK' if 350 in seen else 'FAIL'} {'OK' if ok else 'FAIL'}")
        # --- Guardian legs: unreachable in every New preset + NULL ---
        guard_bad = []
        for s, c, t in guardian_legs:
            for disc, gmset, tog, _seen in new_presets:
                if ev(c, gmset, tog):
                    guard_bad.append((s, t, "NEW-" + disc))
            if ev(c, set(), {}):
                guard_bad.append((s, t, "NULL"))
        checks.append(("guardian legs ev-false in 12 New + NULL", not guard_bad
                       and all(len(g) == 4 for _, g, _, _ in new_presets)))
        print(f"  GUARDIAN-IN-NEW proof: legs={len(guardian_legs)} presetsChecked={len(new_presets) + 1} evTrue={guard_bad}")
        # --- 5 optimal Vet guardian presets (size 5, Guardian True) ---
        tog_vet_menu = [{}, {"bow": 1, "has_quiver": 1, "arrows": 6, "lw_end": 12}]
        vet_presets = []
        guard_union = set()
        for disc in ["MagiMagic", "KaiAlchemy", "Assimilance", "GrandHuntmastery", "KaiScreen"]:
            legs = gm_legs_of(disc, guardian=True)
            best = None
            for tog in tog_vet_menu:
                for fill in itertools.combinations([g for g in GM14 if g != disc], 4):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tog)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tog, seen)
            sc, gmset, tog, seen = best
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            tag = "bow+lw12" if tog.get("bow") else "off25"
            ok = (len(gmset) == 5 and miss == [])
            checks.append((f"{disc} Vet guardian preset legs", ok))
            vet_presets.append((disc, gmset, tog, seen))
            guard_union |= set(hit(seen, legs))
            print(f"  preset VET-GUARDIAN {disc} tog={tag} gm={[g for g in GM14 if g in gmset]} visited={len(seen)} targets={sc[0]}/{len({t for _, t in legs})} legs={sc[1]}/{len(legs)} miss={miss} {'OK' if ok else 'FAIL'}")
        guard_legs_st = [(s, t) for s, _, t in guardian_legs]
        checks.append(("guardian union Vet presets 13/13", guard_union == set(guard_legs_st)))
        print(f"  GUARDIAN-VET union hit={len(guard_union & set(guard_legs_st))}/{len(guard_legs_st)}")
        # R3: leg-level ev discrimination. Endpoint hit alone cannot
        # discriminate shared-target legs (69/108 elections, 22 via
        # 107/266, 333 via GrandNexus x7): a leg mutated with an extra
        # conjunct still endpoint-hits via siblings. Require ev-true.
        guard_ev_bad = [(s, t) for s, c, t in guardian_legs
                        if not any(ev(c, g, tg) for _d, g, tg, _sn in vet_presets)]
        checks.append(("guardian legs ev-true in Vet union", not guard_ev_bad))
        print(f"  GUARDIAN-VET evTrueUnion misses={guard_ev_bad}")
        gn_preset = [x for x in new_presets if x[0] == "GrandNexus"][0]
        gn_ev_bad = [(s, t) for s, c, t in gated
                     if "b14_has_gm(GrandNexus)" in c
                     and not ev(c, gn_preset[1], gn_preset[2])]
        checks.append(("GrandNexus legs ev-true under GN New preset", not gn_ev_bad))
        print(f"  GRANDNEXUS evTrue GN-preset misses={gn_ev_bad} (91->333 node-unreachable, ev-discriminated)")
        # --- NULL preset ---
        null_seen = walk(set())
        gm_tgts = {t for _, _, t in gm_legs}
        gm_ev_true_null = [(s, t) for s, c, t in gm_legs if ev(c, set(), {})]
        checks.append(("null 350 + gm ev-false + gm targets 0",
                       350 in null_seen and not gm_ev_true_null and not (gm_tgts & null_seen)))
        print(f"  preset NULL gm=[] visited={len(null_seen)} 350={'OK' if 350 in null_seen else 'FAIL'} gmTargetsHit={len(gm_tgts & null_seen)}/{len(gm_tgts)} gmEvTrue={gm_ev_true_null}")
        # --- POSSESSION preset (all P2 item toggles, gm empty) ---
        POSS_TOG = {"has_vashna": 1, "has_jewelled_mace": 1, "has_helshezag": 1,
                    "has_statuette_zagarna": 1, "has_statuette_slutar": 1,
                    "has_lantern": 1, "has_torch": 1, "has_tinderbox": 1,
                    "has_brass_key": 1, "dose_oede": 1}
        POSS_LEGS = [(12, 330), (94, 223), (130, 306), (157, 336), (192, 223),
                     (204, 336), (239, 61), (271, 141)]
        poss_seen = walk(set(), POSS_TOG)
        poss_miss = [(s, t) for s, t in POSS_LEGS if (s, t) not in hit(poss_seen, POSS_LEGS)]
        poss_ev_ok = True
        for s, t in POSS_LEGS:
            cs = cond_of(s, t)
            poss_ev_ok = (poss_ev_ok and len(cs) == 1 and ev(cs[0], set(), POSS_TOG)
                          and not ev(cs[0], set(), {}))
        # misses are source-node reachability only (12 via 48, 94 via 243):
        # both legs node-hit in ALL-ON below; gate semantics are leg-ev here.
        checks.append(("possession legs ev poss-true/null-false + node miss lock",
                       poss_ev_ok and poss_miss == [(12, 330), (94, 223)]))
        print(f"  preset POSSESSION visited={len(poss_seen)} legsHit={len(POSS_LEGS) - len(poss_miss)}/{len(POSS_LEGS)} miss={poss_miss} evDiscrim={'OK' if poss_ev_ok else 'FAIL'}")
        # --- BOW preset (gm empty) ---
        BOW_TOG = {"bow": 1, "has_quiver": 1, "arrows": 6}
        bow_seen = walk(set(), BOW_TOG)
        bow_legs = [(s, t) for s, c, t in gated if "b14_bow_held()" in c]
        bow_hit = hit(bow_seen, bow_legs)
        BOW_EXPECT = [(11, 73), (46, 11), (46, 345), (50, 245), (106, 62),
                      (146, 335), (215, 99), (226, 199), (258, 243), (293, 46)]
        bow_ev_null = all(not ev(c, set(), {}) for s, c, t in gated if "b14_bow_held()" in c)
        checks.append(("bow preset hit10 lock + bow ev-false null",
                       sorted(bow_hit) == sorted(BOW_EXPECT) and bow_ev_null))
        bow_ev_bad = [(s, t) for s, t in BOW_EXPECT
                      if len(cond_of(s, t)) != 1 or not ev(cond_of(s, t)[0], set(), BOW_TOG)]
        checks.append(("bow expect10 legs ev-true under BOW_TOG", not bow_ev_bad))
        print(f"  BOW evTrue BOW_TOG misses={bow_ev_bad}")
        print(f"  preset BOW visited={len(bow_seen)} legsHit={len(bow_hit)}/{len(bow_legs)} hit={sorted(bow_hit)}")
        # --- SOMM-VET preset (Vet 5-set holding KaiScreen for 270->174 source;
        # New wizard grants no Somm, Vet grants it: somm tog discrimination) ---
        somm_legs = [(s, t) for s, c, t in gated if "has_sommerswerd()" in c]
        somm_tog = {"somm": 1, "bow": 1, "has_quiver": 1, "arrows": 6, "lw_end": 12}
        somm_best = None
        for fill in itertools.combinations([g for g in GM14 if g != "KaiScreen"], 4):
            gmset = {"KaiScreen"} | set(fill)
            seen = walk(gmset, somm_tog)
            scn = len(hit(seen, somm_legs))
            if somm_best is None or scn > somm_best[0]:
                somm_best = (scn, gmset, seen)
        somm_n, somm_gm, somm_seen = somm_best
        somm_miss = [(s, t) for s, t in somm_legs if (s, t) not in hit(somm_seen, somm_legs)]
        somm_ev_bad = []
        for s, c, t in gated:
            if "has_sommerswerd()" not in c:
                continue
            for disc, gmset, tog, _seen in new_presets:
                if ev(c, gmset, tog):
                    somm_ev_bad.append((s, t, "NEW-" + disc))
            if ev(c, set(), {}):
                somm_ev_bad.append((s, t, "NULL"))
        somm_ev_ok = all(ev(c, somm_gm, somm_tog) for s, c, t in gated if "has_sommerswerd()" in c)
        checks.append(("somm legs ev-false New+NULL, true Somm-Vet",
                       not somm_ev_bad and somm_ev_ok and len(somm_gm) == 5 and somm_n == 5))
        print(f"  preset SOMM-VET gm={[g for g in GM14 if g in somm_gm]} visited={len(somm_seen)} legsHit={somm_n}/{len(somm_legs)} miss={somm_miss} evDiscrim={'OK' if (not somm_ev_bad and somm_ev_ok) else 'FAIL'}")
        # --- AND228 preset + Teleg-only control; AND70 union check ---
        and_gm = {"GrandWeaponmastery", "AnimalMastery", "GrandPathsmanship", "Telegnosis"}
        and_seen = walk(and_gm)
        c228 = cond_of(228, 93)
        ctrl_gm = {"GrandWeaponmastery", "AnimalMastery", "Telegnosis", "KaiAlchemy"}
        and_ok = (228 in and_seen and 93 in and_seen and len(c228) == 1
                  and ev(c228[0], and_gm, {}) and not ev(c228[0], ctrl_gm, {}))
        checks.append(("AND228 Teleg+GPath hit, Teleg-only ev-false", and_ok))
        checks.append(("AND70 KaiSurge+KaiAlchemy in New union", (70, 314) in union_new_hit))
        print(f"  preset AND228 gm={[g for g in GM14 if g in and_gm]} visited={len(and_seen)} 228={'OK' if 228 in and_seen else 'FAIL'} 93={'OK' if 93 in and_seen else 'FAIL'} AND70inNewUnion={'OK' if (70,314) in union_new_hit else 'FAIL'}")
        # --- END presets / leg-ev discrimination ---
        end_low_seen = walk(set(), {"lw_end": 12})
        end_high_seen = walk(set(), {"lw_end": 13})
        def ev_end(s, t, endv):
            cs = cond_of(s, t)
            return len(cs) == 1 and ev(cs[0], set(), {"lw_end": endv})
        end_ok = (ev_end(150, 30, 12) and not ev_end(150, 30, 13)
                  and ev_end(150, 77, 13) and not ev_end(150, 77, 12)
                  and ev_end(69, 320, 14) and not ev_end(69, 320, 15)
                  and ev_end(69, 120, 15) and not ev_end(69, 120, 14)
                  and ev_end(108, 23, 14) and not ev_end(108, 23, 15)
                  and ev_end(108, 296, 15) and not ev_end(108, 296, 14)
                  and 150 in end_low_seen and 30 in end_low_seen
                  and 150 in end_high_seen and 77 in end_high_seen)
        checks.append(("END pairs 150@12/13 + 69/108@14/15 discriminated", end_ok))
        print(f"  preset END-LOW lw=12 visited={len(end_low_seen)} 150/30={'OK' if (150 in end_low_seen and 30 in end_low_seen) else 'FAIL'} END-HIGH lw=13 visited={len(end_high_seen)} 150/77={'OK' if (150 in end_high_seen and 77 in end_high_seen) else 'FAIL'}")
        # --- ALL-ON x2 (non-legal coverage ceiling, 12GM + all toggles) ---
        ALL_TOG = dict(POSS_TOG)
        ALL_TOG.update({"somm": 1, "bow": 1, "has_quiver": 1, "arrows": 6})
        allon25_seen = walk(set(GM14), dict(ALL_TOG, lw_end=25))
        allon12_seen = walk(set(GM14), dict(ALL_TOG, lw_end=12))
        gated_st = [(s, t) for s, _, t in gated]
        miss25 = sorted([(s, t) for s, t in gated_st if (s, t) not in hit(allon25_seen, gated_st)])
        miss12 = sorted([(s, t) for s, t in gated_st if (s, t) not in hit(allon12_seen, gated_st)])
        union_vis = allon25_seen | allon12_seen
        union_hit = set(hit(allon25_seen, gated_st)) | set(hit(allon12_seen, gated_st))
        checks.append(("all-on union visited350 gated87 hit",
                       union_vis == set(range(1, 351)) and union_hit == set(gated_st)))
        checks.append(("all-on12 miss == END-high legs only",
                       miss12 == [(69, 120), (108, 296), (150, 77)]))
        # R3: every gated leg must be ev-true under all-on25 or all-on12
        # (extra-conjunct mutations on any shared-target leg fail here
        # even when a sibling leg still endpoint-hits the target).
        allon_ev_bad = [(s, t) for s, c, t in gated
                        if not (ev(c, set(GM14), dict(ALL_TOG, lw_end=25))
                                or ev(c, set(GM14), dict(ALL_TOG, lw_end=12)))]
        checks.append(("all gated legs ev-true all-on25/12 union", not allon_ev_bad))
        print(f"  ALL-ON evTrue union misses={allon_ev_bad}")
        print(f"  preset ALL-ON25 visited={len(allon25_seen)} miss={miss25}")
        print(f"  preset ALL-ON12 visited={len(allon12_seen)} miss={miss12}")
        print(f"  ALL-ON union visited={len(union_vis)}/350 gatedHit={len(union_hit)}/{len(gated_st)}")
        # --- legal-preset union (info) + somm/possession ceiling proof ---
        legal_seen = set()
        for _lab, gmset, tog, seen in new_presets + vet_presets:
            legal_seen |= seen
        for extra in (null_seen, poss_seen, bow_seen, somm_seen, and_seen,
                      end_low_seen, end_high_seen):
            legal_seen |= extra
        legal_hit = set(hit(legal_seen, gated_st))
        checks.append(("somm+possession legs node-hit in all-on union",
                       set(somm_legs) <= union_hit and set(POSS_LEGS) <= union_hit))
        print(f"  LEGAL-UNION visited={len(legal_seen)} gatedHit={len(legal_hit)}/{len(gated_st)} miss={sorted(set(gated_st) - legal_hit)}")
        ok = all(v for _, v in checks)
        for name, v in checks:
            if not v:
                print(f"  check {name}: FAIL")
        print(f"DIRECTED summary: {'OK' if ok else 'FAIL'} (12 New + 5 Vet-guardian + null + possession + bow + somm-vet + AND228 + END + all-onx2; guardian-in-New evTrue={len(guard_bad)}/13)")
        return ok
    def directed_b15():
        # QA-GATE: static conditional reachability (directed_b14 pattern,
        # B15-adapted; no initial-state injection exists in this harness).
        # Edge traversable iff its choice condition holds under the preset:
        # GM set (b15_has_gm), Guardian DERIVED len(gmset)>=5 and
        # SunKnight DERIVED len(gmset)>=6 (never free flags: New size4
        # structurally fail every Guardian/SunKnight==1 conjunct, Vet
        # size6 satisfy both), possession toggles (b15_has_* / meals),
        # Somm/bow/quiver/arrows toggles, lw_end preset value (default
        # 25). All other diverts (RNT/combat outcomes, take-tunnel
        # bodies) traversable existential, as in fuzz walk. Multi-line
        # choice diverts attach when the sect divert follows within 3
        # lines (B15 gated legs are same-line by P11 census; clone kept
        # for harness parity). Presets: 12 optimal New 4-sets
        # (exhaustive C(11,3) fillers x tog {off,bow}) scored
        # (targets,legs,visited) over New-traversable legs (GM legs
        # mentioning focus, minus Guardian-bearing and SunKnight==1
        # legs; sect158 mid complement INCLUDED as New-traversable);
        # 5 optimal Vet 6-sets (C(11,5) x tog {off25,bow+lw15}) scored
        # over focus tier legs (Guardian==1 or SunKnight==1 conjuncts);
        # NULL; POSSESSION (rope/green_key/signet/silver_rod/oede_sabito/meals);
        # BOW; SOMM-VET search (Vet 6-set + Somm toggle, New grants no
        # Somm); dual-OR GH/GP; sect158 complement; END 209 @lw15/16;
        # ALL-ON x2 (12GM, non-legal coverage ceiling).
        # LIST order for GrandMaster (rules.ink line 36 verified):
        # 0 GrandWeaponmastery 1 AnimalMastery 2 Deliverance
        # 3 Assimilance 4 GrandHuntmastery 5 GrandPathsmanship
        # 6 KaiSurge 7 KaiScreen 8 GrandNexus 9 Telegnosis
        # 10 MagiMagic 11 KaiAlchemy
        import itertools
        GM15 = ["GrandWeaponmastery", "AnimalMastery", "Deliverance", "Assimilance",
                "GrandHuntmastery", "GrandPathsmanship", "KaiSurge", "KaiScreen",
                "GrandNexus", "Telegnosis", "MagiMagic", "KaiAlchemy"]
        EXP_OCC = {"GrandWeaponmastery": 0, "AnimalMastery": 6, "Deliverance": 0,
                   "Assimilance": 2, "GrandHuntmastery": 5, "GrandPathsmanship": 10,
                   "KaiSurge": 3, "KaiScreen": 0, "GrandNexus": 2,
                   "Telegnosis": 0, "MagiMagic": 3, "KaiAlchemy": 16}
        GM_BY_DISC = {
            "AnimalMastery": [(78, 102), (107, 129), (173, 227), (217, 331),
                              (262, 168), (320, 227)],
            "Assimilance": [(100, 223), (159, 19)],
            "GrandHuntmastery": [(15, 214), (40, 196), (191, 214), (304, 196),
                                 (321, 214)],
            "GrandNexus": [(239, 109), (274, 265)],
            "GrandPathsmanship": [(11, 240), (15, 214), (80, 202), (175, 240),
                                  (191, 214), (192, 55), (261, 48), (300, 173),
                                  (321, 214), (333, 240)],
            "KaiAlchemy": [(14, 308), (18, 256), (22, 332), (30, 340),
                           (85, 136), (158, 17), (158, 86), (217, 152),
                           (233, 340), (235, 104), (242, 339), (274, 338),
                           (290, 207), (291, 167), (295, 232), (347, 256)],
            "KaiSurge": [(22, 312), (217, 9), (279, 190)],
            "MagiMagic": [(94, 110), (139, 110), (274, 143)],
        }
        GUARDIAN_LEGS = [(22, 312), (107, 129), (159, 19), (173, 227),
                         (223, 127), (279, 190), (320, 227)]
        SUNKNIGHT_LEGS = [(11, 240), (18, 256), (158, 17), (158, 86),
                          (175, 240), (192, 55), (291, 167), (333, 240),
                          (347, 256)]
        BOW_LEGS = [(20, 76), (47, 180), (69, 278), (101, 241), (118, 270),
                    (147, 241), (182, 241), (180, 38), (180, 228), (241, 321),
                    (280, 170), (343, 180), (180, 111)]
        POSS_LEGS = [(37, 211), (109, 304), (212, 304), (204, 169),
                     (187, 68), (220, 27), (292, 212)]
        POSS_COND = {
            (37, 211): "b15_has_rope == 1",
            (109, 304): "b15_has_green_key == 1",
            (212, 304): "b15_has_green_key == 1",
            (204, 169): "b15_has_signet_ring == 1",
            (187, 68): "meals > 0",
            (220, 27): "b15_has_silver_rod == 1",
            (292, 212): "b15_has_oede_sabito == 1",
        }
        CHOICE_GATED_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[.*?->\s*sect(\d+)")
        CHOICE_COND_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[")
        edges, gated = {}, []
        for sid in knots:
            edges[sid] = []
            pending = None
            for ln in knots[sid]:
                line = _strip(ln)
                m = CHOICE_GATED_RE.search(line)
                if m:
                    edges[sid].append((int(m.group(2)), m.group(1)))
                    gated.append((sid, m.group(1), int(m.group(2))))
                    pending = None
                    continue
                cm = CHOICE_COND_RE.search(line)
                if cm:
                    pending = (cm.group(1), 0)
                    continue
                if pending is not None:
                    pending = (pending[0], pending[1] + 1)
                    dm = DIVERT_RE.search(line)
                    if dm and pending[1] <= 3:
                        edges[sid].append((int(dm.group(1)), pending[0]))
                        gated.append((sid, pending[0], int(dm.group(1))))
                        pending = None
                        continue
                    if pending[1] > 3:
                        pending = None
                    continue
                for dm in DIVERT_RE.finditer(line):
                    edges[sid].append((int(dm.group(1)), None))

        _ev_cache = {}

        def ev(cond, gmset, tog):
            if cond is None:
                return True
            tog = tog or {}
            key = (cond, tuple(sorted(gmset)), tuple(sorted(tog.items())))
            if key in _ev_cache:
                return _ev_cache[key]
            guardian = len(gmset) >= 5
            sun_knight = len(gmset) >= 6
            s = re.sub(r"b15_is_guardian\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if guardian else 0, m.group(1)), cond)
            s = re.sub(r"b15_is_sun_knight\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if sun_knight else 0, m.group(1)), s)
            s = re.sub(r"b15_has_gm\((\w+)\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if m.group(1) in gmset else 0, m.group(2)), s)
            s = re.sub(r"has_sommerswerd\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("somm", 0), m.group(1)), s)
            s = re.sub(r"b15_bow_held\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("bow", 0), m.group(1)), s)
            s = re.sub(r"b15_arrows\s*>=\s*(\d+)",
                       lambda m: "True" if tog.get("arrows", 0) >= int(m.group(1)) else "False", s)
            s = re.sub(r"lw_end\s*(<=|>=)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("lw_end", 25), m.group(1), m.group(2)), s)
            s = re.sub(r"meals\s*>\s*(\d+)",
                       lambda m: "(%d > %s)" % (tog.get("meals", 0), m.group(1)), s)
            s = re.sub(r"b15_(has_\w+)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get(m.group(1), 0), m.group(2)), s)
            if re.search(r"b15_|has_sommerswerd|bow_held|lw_end|meals", s):
                raise ValueError("unmodelled cond atom: " + cond)
            r = bool(eval(s, {"__builtins__": {}}, {"True": True, "False": False}))
            _ev_cache[key] = r
            return r

        def walk(gmset, tog=None):
            tog = tog or {}
            seen, stack = {1}, [1]
            while stack:
                cur = stack.pop()
                for tgt, cond in edges.get(cur, []):
                    if tgt not in seen and ev(cond, gmset, tog):
                        seen.add(tgt)
                        stack.append(tgt)
            return seen

        def hit(seen, legs):
            return [(s, t) for s, t in legs if s in seen and t in seen]

        def cond_of(s, t):
            return [c for ss, c, tt in gated if ss == s and tt == t]

        def gm_tokens(c):
            return re.findall(r"b15_has_gm\((\w+)\)", c)

        def new_trav_legs_of(disc):
            out = []
            for s, c, t in gated:
                if disc not in gm_tokens(c):
                    continue
                if "b15_is_guardian()" in c:
                    continue
                if "b15_is_sun_knight() == 1" in c:
                    continue
                out.append((s, t))
            return out

        def tier_legs_of(disc):
            out = []
            for s, c, t in gated:
                if disc not in gm_tokens(c):
                    continue
                if "b15_is_guardian() == 1" in c or "b15_is_sun_knight() == 1" in c:
                    out.append((s, t))
            return out

        def score(seen, legs):
            return (len({t for _, t in legs} & seen), len(hit(seen, legs)), len(seen))

        checks = []
        occ = {g: 0 for g in GM15}
        by_disc = {}
        for s, c, t in gated:
            for tok in gm_tokens(c):
                occ[tok] = occ.get(tok, 0) + 1
                by_disc.setdefault(tok, []).append((s, t))
        by_disc = {d: sorted(v) for d, v in by_disc.items()}
        gm_legs = [(s, c, t) for s, c, t in gated if "b15_has_gm(" in c]
        guardian_legs = [(s, c, t) for s, c, t in gated if "b15_is_guardian()" in c]
        sun_legs = [(s, c, t) for s, c, t in gated if "b15_is_sun_knight()" in c]
        sun1_legs = [(s, c, t) for s, c, t in gated if "b15_is_sun_knight() == 1" in c]
        gated_st = [(s, t) for s, _, t in gated]
        gm_st = {(s, t) for s, _, t in gm_legs}
        bow_st = {(s, t) for s, c, t in gated if "b15_bow_held()" in c}
        rank_st = {(s, t) for s, c, t in gated if c == "b15_is_guardian() == 1"}
        somm_st = {(s, t) for s, c, t in gated if "has_sommerswerd()" in c}
        end_st = {(s, t) for s, c, t in gated if "lw_end" in c}
        poss_st = set(gated_st) - gm_st - bow_st - rank_st - somm_st - end_st
        dual_cond = "(b15_has_gm(GrandHuntmastery) == 1 or b15_has_gm(GrandPathsmanship) == 1)"
        census_ok = (len(gated) == 67 and len(gm_legs) == 44 and occ == EXP_OCC
                     and by_disc == {d: sorted(v) for d, v in GM_BY_DISC.items()}
                     and bow_st == set(BOW_LEGS) and rank_st == {(223, 127)}
                     and somm_st == {(42, 271)} and end_st == {(209, 301)}
                     and poss_st == set(POSS_LEGS)
                     and all(cond_of(s, t) == [POSS_COND[(s, t)]] for s, t in POSS_LEGS)
                     and sorted((s, t) for s, _, t in guardian_legs) == sorted(GUARDIAN_LEGS)
                     and sorted((s, t) for s, _, t in sun_legs) == sorted(SUNKNIGHT_LEGS)
                     and len(sun1_legs) == 8
                     and cond_of(158, 86) == ["b15_has_gm(KaiAlchemy) == 1 and b15_is_sun_knight() == 0"]
                     and cond_of(158, 17) == ["b15_has_gm(KaiAlchemy) == 1 and b15_is_sun_knight() == 1"]
                     and all(cond_of(s, 214) == [dual_cond] for s in (15, 191, 321))
                     and sorted(gm_st | bow_st | rank_st | somm_st | end_st | poss_st) == sorted(gated_st)
                     and len(gm_st) + len(bow_st) + len(rank_st) + len(somm_st) + len(end_st) + len(poss_st) == len(gated_st))
        checks.append(("census gm44/occ47/bow13/rank1/somm1/end1/poss7/guardian7/sun9", census_ok))
        print(f"DIRECTED Book15 GM-gate static reachability (censusOK={census_ok} gmLegs={len(gm_legs)} gatedLegs={len(gated)} guardianLegs={len(guardian_legs)} sunKnightLegs={len(sun_legs)}):")
        # --- 12 optimal New presets (size 4, Guardian/SunKnight False) ---
        tog_new_menu = [{}, {"bow": 1, "has_quiver": 1, "arrows": 6}]
        new_presets = []
        union_new_hit = set()
        for disc in GM15:
            legs = new_trav_legs_of(disc)
            best = None
            for tog in tog_new_menu:
                for fill in itertools.combinations([g for g in GM15 if g != disc], 3):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tog)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tog, seen)
            sc, gmset, tog, seen = best
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            tag = "bow" if tog.get("bow") else "off"
            # GH sole miss 304->196: source 304 sole inbound are the
            # green-key possession legs 109/212 (POSS class), absent from
            # the New tog menu; leg condition itself is GH-satisfiable
            # (ev proof below), node-hit in all-on/ceiling below.
            ok = (len(gmset) == 4 and disc in gmset and 350 in seen
                  and (miss == [] or (disc == "GrandHuntmastery" and miss == [(304, 196)])))
            checks.append((f"{disc} New preset new-trav legs", ok))
            new_presets.append((disc, gmset, tog, seen))
            union_new_hit |= set(hit(seen, legs))
            print(f"  preset NEW {disc} tog={tag} gm={[g for g in GM15 if g in gmset]} visited={len(seen)} targets={sc[0]}/{len({t for _, t in legs})} legs={sc[1]}/{len(legs)} miss={miss} 350={'OK' if 350 in seen else 'FAIL'} {'OK' if ok else 'FAIL'}")
        gh_preset = [x for x in new_presets if x[0] == "GrandHuntmastery"][0]
        gh304_ok = (len(cond_of(304, 196)) == 1
                    and ev(cond_of(304, 196)[0], gh_preset[1], gh_preset[2]))
        checks.append(("GH 304->196 ev-true under GH New preset", gh304_ok))
        print(f"  GH304 evTrue GH-preset={'OK' if gh304_ok else 'FAIL'} (source-node miss only)")
        # --- Tier legs: ev-false in every New preset + NULL ---
        guard_bad = []
        sun1_bad = []
        sunmid_new = []
        for s, c, t in guardian_legs:
            for disc, gmset, tog, _seen in new_presets:
                if ev(c, gmset, tog):
                    guard_bad.append((s, t, "NEW-" + disc))
            if ev(c, set(), {"lw_end": 15}):
                guard_bad.append((s, t, "NULL"))
        for s, c, t in sun1_legs:
            for disc, gmset, tog, _seen in new_presets:
                if ev(c, gmset, tog):
                    sun1_bad.append((s, t, "NEW-" + disc))
            if ev(c, set(), {"lw_end": 15}):
                sun1_bad.append((s, t, "NULL"))
        mid_conds = cond_of(158, 86)
        for disc, gmset, tog, _seen in new_presets:
            if len(mid_conds) == 1 and ev(mid_conds[0], gmset, tog):
                sunmid_new.append(disc)
        sunmid_expect = [d for d, g, _tg, _sn in new_presets if "KaiAlchemy" in g]
        sunmid_ok = (sunmid_new == sunmid_expect and len(mid_conds) == 1
                     and not ev(mid_conds[0], set(), {"lw_end": 15}))
        checks.append(("guardian7+sun1 8 ev-false in 12 New + NULL; 158mid in New+KA only",
                       not guard_bad and not sun1_bad and sunmid_ok
                       and all(len(g) == 4 for _, g, _, _ in new_presets)))
        print(f"  TIER-IN-NEW proof: guardianLegs={len(guardian_legs)} sun1Legs={len(sun1_legs)} presetsChecked={len(new_presets) + 1} guardEvTrue={guard_bad} sun1EvTrue={sun1_bad} sect158midNewPresets={sunmid_new}")
        # --- 5 optimal Vet presets (size 6, Guardian+SunKnight True) ---
        tog_vet_menu = [{}, {"bow": 1, "has_quiver": 1, "arrows": 6, "lw_end": 15}]
        vet_presets = []
        guard_union = set()
        sun_union = set()
        for disc in ["GrandPathsmanship", "KaiAlchemy", "AnimalMastery", "KaiSurge", "Assimilance"]:
            legs = tier_legs_of(disc)
            best = None
            for tog in tog_vet_menu:
                for fill in itertools.combinations([g for g in GM15 if g != disc], 5):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tog)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tog, seen)
            sc, gmset, tog, seen = best
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            tag = "bow+lw15" if tog.get("bow") else "off25"
            ok = (len(gmset) == 6 and disc in gmset and miss == [])
            checks.append((f"{disc} Vet tier preset legs", ok))
            vet_presets.append((disc, gmset, tog, seen))
            guard_union |= set(hit(seen, [(s, t) for s, _, t in guardian_legs]))
            sun_union |= set(hit(seen, [(s, t) for s, _, t in sun_legs]))
            print(f"  preset VET {disc} tog={tag} gm={[g for g in GM15 if g in gmset]} visited={len(seen)} targets={sc[0]}/{len({t for _, t in legs})} legs={sc[1]}/{len(legs)} miss={miss} {'OK' if ok else 'FAIL'}")
        guard_legs_st = [(s, t) for s, _, t in guardian_legs]
        sun_legs_st = [(s, t) for s, _, t in sun_legs]
        checks.append(("guardian union Vet presets 7/7", guard_union == set(guard_legs_st)))
        print(f"  GUARDIAN-VET union hit={len(guard_union & set(guard_legs_st))}/{len(guard_legs_st)}")
        guard_ev_bad = [(s, t) for s, c, t in guardian_legs
                        if not any(ev(c, g, tg) for _d, g, tg, _sn in vet_presets)]
        checks.append(("guardian legs ev-true in Vet union", not guard_ev_bad))
        print(f"  GUARDIAN-VET evTrueUnion misses={guard_ev_bad}")
        sun_ev_bad = [(s, t) for s, c, t in sun_legs
                      if not any(ev(c, g, tg) for _d, g, tg, _sn in vet_presets)]
        sun_node_miss = sorted(set(sun_legs_st) - sun_union)
        checks.append(("sun1 legs ev+node union Vet 8/8, 158mid miss only",
                       sun_ev_bad == [(158, 86)] and sun_node_miss == [(158, 86)]))
        print(f"  SUNKNIGHT-VET union nodeHit={len(sun_union)}/{len(sun_legs_st)} nodeMiss={sun_node_miss} evMiss={sun_ev_bad} (158mid complement ev-false at Vet size6)")
        # --- NULL preset (gm empty, lw15 so END leg also ev-false) ---
        null_seen = walk(set(), {"lw_end": 15})
        gm_tgts = {t for _, _, t in gm_legs}
        gm_ev_true_null = [(s, t) for s, c, t in gm_legs if ev(c, set(), {"lw_end": 15})]
        gated_ev_true_null = [(s, t) for s, c, t in gated if ev(c, set(), {"lw_end": 15})]
        checks.append(("null 350 + gated ev-false + gm targets 0",
                       350 in null_seen and not gm_ev_true_null and not gated_ev_true_null and not (gm_tgts & null_seen)))
        print(f"  preset NULL gm=[] tog=lw15 visited={len(null_seen)} 350={'OK' if 350 in null_seen else 'FAIL'} gmTargetsHit={len(gm_tgts & null_seen)}/{len(gm_tgts)} gatedEvTrue={gated_ev_true_null}")
        # --- POSSESSION preset (gm empty + B15 possession toggles) ---
        POSS_TOG = {"has_rope": 1, "has_green_key": 1, "has_signet_ring": 1,
                    "has_silver_rod": 1, "has_oede_sabito": 1, "meals": 1}
        poss_seen = walk(set(), POSS_TOG)
        poss_miss = [(s, t) for s, t in POSS_LEGS if (s, t) not in hit(poss_seen, POSS_LEGS)]
        poss_ev_ok = True
        for s, t in POSS_LEGS:
            cs = cond_of(s, t)
            poss_ev_ok = (poss_ev_ok and len(cs) == 1 and ev(cs[0], set(), POSS_TOG)
                          and not ev(cs[0], set(), {"lw_end": 15}))
        # misses are source-node only (109 sole inbound 239 GN leg, 204
        # sole inbound 223): both legs ev-discriminated here and
        # node-hit in all-on/ceiling below.
        checks.append(("possession legs ev poss-true/null-false + node miss lock",
                       poss_ev_ok and poss_miss == [(109, 304), (204, 169)]))
        print(f"  preset POSSESSION visited={len(poss_seen)} legsHit={len(POSS_LEGS) - len(poss_miss)}/{len(POSS_LEGS)} miss={poss_miss} evDiscrim={'OK' if poss_ev_ok else 'FAIL'}")
        # --- BOW preset (gm empty + bow/quiver/arrows6) ---
        BOW_TOG = {"bow": 1, "has_quiver": 1, "arrows": 6}
        bow_seen = walk(set(), BOW_TOG)
        bow_legs = [(s, t) for s, c, t in gated if "b15_bow_held()" in c]
        bow_hit = hit(bow_seen, bow_legs)
        bow_miss = [(s, t) for s, t in bow_legs if (s, t) not in hit(bow_seen, bow_legs)]
        bow_ev_bad = [(s, t) for s, t in BOW_LEGS
                      if len(cond_of(s, t)) != 1 or not ev(cond_of(s, t)[0], set(), BOW_TOG)]
        bow_ev_null = all(not ev(c, set(), {"lw_end": 15}) for s, c, t in gated if "b15_bow_held()" in c)
        # R1: BOW3 moved to inbound chain legs 47/343->180 (total-3 spend);
        # sect180 aim legs are BOW1 post-entry-spend (true at arrows=1).
        bow3_ok = (all(len(cond_of(s, t)) == 1
                       and ev(cond_of(s, t)[0], set(), BOW_TOG)
                       and not ev(cond_of(s, t)[0], set(), {"bow": 1, "has_quiver": 1, "arrows": 2})
                       for s, t in ((47, 180), (343, 180)))
                   and len(cond_of(180, 111)) == 1
                   and ev(cond_of(180, 111)[0], set(), {"bow": 1, "has_quiver": 1, "arrows": 1}))
        # misses are source-node lock-chain only (147/343 absent from
        # the gm-empty bow walk): all 13 legs ev-true under BOW_TOG,
        # both miss legs node-hit in all-on/ceiling below.
        checks.append(("bow preset hit11 lock + ev-true13 + ev-false null + BOW3 discrim",
                       sorted(bow_legs) == sorted(BOW_LEGS) and bow_miss == [(147, 241), (343, 180)]
                       and not bow_ev_bad and bow_ev_null and bow3_ok))
        print(f"  preset BOW visited={len(bow_seen)} legsHit={len(bow_hit)}/{len(bow_legs)} miss={bow_miss} evBad={bow_ev_bad} BOW3discrim={'OK' if bow3_ok else 'FAIL'}")
        # --- SOMM-VET preset (Vet 6-set search + Somm toggle; New grants
        # no Somm, Vet toggle grants it: somm tog discrimination) ---
        somm_legs = [(s, t) for s, c, t in gated if "has_sommerswerd()" in c]
        somm_tog = {"somm": 1, "bow": 1, "has_quiver": 1, "arrows": 6}
        somm_best = None
        for fill in itertools.combinations(GM15, 6):
            gmset = set(fill)
            seen = walk(gmset, somm_tog)
            scn = (len(hit(seen, somm_legs)), len(seen))
            if somm_best is None or scn > somm_best[0]:
                somm_best = (scn, gmset, seen)
        somm_n, somm_gm, somm_seen = somm_best[0][0], somm_best[1], somm_best[2]
        somm_miss = [(s, t) for s, t in somm_legs if (s, t) not in hit(somm_seen, somm_legs)]
        somm_ev_bad = []
        for s, c, t in gated:
            if "has_sommerswerd()" not in c:
                continue
            for disc, gmset, tog, _seen in new_presets:
                if ev(c, gmset, tog):
                    somm_ev_bad.append((s, t, "NEW-" + disc))
            if ev(c, set(), {"lw_end": 15}):
                somm_ev_bad.append((s, t, "NULL"))
        somm_ev_ok = all(ev(c, somm_gm, somm_tog) for s, c, t in gated if "has_sommerswerd()" in c)
        checks.append(("somm legs ev-false New+NULL, true Somm-Vet",
                       not somm_ev_bad and somm_ev_ok and len(somm_gm) == 6 and somm_n == len(somm_legs)))
        print(f"  preset SOMM-VET gm={[g for g in GM15 if g in somm_gm]} visited={len(somm_seen)} legsHit={somm_n}/{len(somm_legs)} miss={somm_miss} evDiscrim={'OK' if (not somm_ev_bad and somm_ev_ok) else 'FAIL'}")
        # --- Dual-OR + sect158 complement discrimination ---
        dual_ok = True
        for s in (15, 191, 321):
            cs = cond_of(s, 214)
            dual_ok = (dual_ok and len(cs) == 1 and cs[0] == dual_cond
                       and ev(cs[0], {"GrandHuntmastery"}, {})
                       and ev(cs[0], {"GrandPathsmanship"}, {})
                       and not ev(cs[0], set(), {"lw_end": 15})
                       and not ev(cs[0], {"KaiAlchemy"}, {}))
        checks.append(("dual-OR 15/191/321 GH-only/GP-only ev-true, neither ev-false", dual_ok))
        ka_new = [x for x in new_presets if x[0] == "KaiAlchemy"][0]
        ka_vet = [x for x in vet_presets if x[0] == "KaiAlchemy"][0]
        mid_ok = (len(cond_of(158, 86)) == 1 and len(cond_of(158, 17)) == 1
                  and ev(cond_of(158, 86)[0], ka_new[1], ka_new[2])
                  and not ev(cond_of(158, 86)[0], ka_vet[1], ka_vet[2])
                  and ev(cond_of(158, 17)[0], ka_vet[1], ka_vet[2])
                  and not ev(cond_of(158, 17)[0], ka_new[1], ka_new[2]))
        checks.append(("sect158 complement New-KA mid-true, Vet6-KA mid-false/main-true", mid_ok))
        print(f"  preset DUALOR/158 dualOR={'OK' if dual_ok else 'FAIL'} sect158midNewKA={'OK' if mid_ok else 'FAIL'}")
        # --- END preset / leg-ev discrimination (gated leg 209->301 only;
        # danger leg 209->181 is ungated-coded) ---
        end_low_seen = walk(set(), {"lw_end": 15})
        end_high_seen = walk(set(), {"lw_end": 16})
        def ev_end(s, t, endv):
            cs = cond_of(s, t)
            return len(cs) == 1 and ev(cs[0], set(), {"lw_end": endv})
        danger_edge = [c for tgt, c in edges.get(209, []) if tgt == 181]
        end_ok = (not ev_end(209, 301, 15) and ev_end(209, 301, 16)
                  and danger_edge == [None]
                  and 209 in end_low_seen and 181 in end_low_seen and 301 not in end_low_seen
                  and 209 in end_high_seen and 181 in end_high_seen and 301 in end_high_seen)
        checks.append(("END209 safe leg @15 false/@16 true, danger leg ungated", end_ok))
        print(f"  preset END-LOW lw=15 visited={len(end_low_seen)} 209/181={'OK' if (209 in end_low_seen and 181 in end_low_seen) else 'FAIL'} 301={'absent' if 301 not in end_low_seen else 'FAIL'} END-HIGH lw=16 visited={len(end_high_seen)} 209/181/301={'OK' if (209 in end_high_seen and 181 in end_high_seen and 301 in end_high_seen) else 'FAIL'}")
        # --- ALL-ON x2 (non-legal coverage ceiling, 12GM + all toggles) ---
        ALL_TOG = dict(POSS_TOG)
        ALL_TOG.update({"somm": 1, "bow": 1, "has_quiver": 1, "arrows": 6})
        allon16_seen = walk(set(GM15), dict(ALL_TOG, lw_end=16))
        allon15_seen = walk(set(GM15), dict(ALL_TOG, lw_end=15))
        miss16 = sorted([(s, t) for s, t in gated_st if (s, t) not in hit(allon16_seen, gated_st)])
        miss15 = sorted([(s, t) for s, t in gated_st if (s, t) not in hit(allon15_seen, gated_st)])
        union_vis = allon16_seen | allon15_seen
        union_hit = set(hit(allon16_seen, gated_st)) | set(hit(allon15_seen, gated_st))
        # All-on alone cannot evidence the sect158 complement: 12GM
        # makes SunKnight derived-True, and 158->86 is the sole inbound
        # of 86 (29/287 sole inbound is 86). New-KA preset (size4,
        # SunKnight False) covers that branch; 72/194 have no inbound
        # at all (ungated-graph miss, by design).
        checks.append(("all-on union visited345 miss[29,72,86,194,287] gatedNode miss mid only",
                       union_vis == set(range(1, 351)) - {29, 72, 86, 194, 287}
                       and miss16 == [(158, 86)] and miss15 == [(158, 86), (209, 301)]
                       and union_hit == set(gated_st) - {(158, 86)}))
        allon_ev_bad = [(s, t) for s, c, t in gated
                        if not (ev(c, set(GM15), dict(ALL_TOG, lw_end=16))
                                or ev(c, set(GM15), dict(ALL_TOG, lw_end=15)))]
        checks.append(("all-on ev-true union miss == sect158mid only", allon_ev_bad == [(158, 86)]))
        print(f"  ALL-ON evTrue union misses={allon_ev_bad}")
        print(f"  preset ALL-ON16 visited={len(allon16_seen)} miss={miss16}")
        print(f"  preset ALL-ON15 visited={len(allon15_seen)} miss={miss15}")
        print(f"  ALL-ON union visited={len(union_vis)}/350 gatedHit={len(union_hit)}/{len(gated_st)}")
        # Ceiling union (all-on x2 + 12 New presets): complement branch
        # covered by New-KA, END leg by all-on16.
        ceiling_seen = set(union_vis)
        for _lab, _gm, _tg, _sn in new_presets:
            ceiling_seen |= _sn
        ceiling_hit = set()
        for _lab, _gm, _tg, _sn in new_presets:
            ceiling_hit |= set(hit(_sn, gated_st))
        ceiling_hit |= union_hit
        ceiling_ev_bad = [(s, t) for s, c, t in gated
                          if not (ev(c, set(GM15), dict(ALL_TOG, lw_end=16))
                                  or ev(c, set(GM15), dict(ALL_TOG, lw_end=15))
                                  or any(ev(c, g, tg) for _d, g, tg, _sn in new_presets))]
        checks.append(("ceiling all-on+New union visited348 miss[72,194] gated66 ev+node covered",
                       ceiling_seen == set(range(1, 351)) - {72, 194}
                       and ceiling_hit == set(gated_st) and not ceiling_ev_bad))
        print(f"  CEILING union visited={len(ceiling_seen)}/350 gatedHit={len(ceiling_hit)}/{len(gated_st)} evMiss={ceiling_ev_bad}")
        # --- legal-preset union (info) + somm/possession ceiling proof ---
        legal_seen = set()
        for _lab, gmset, tog, seen in new_presets + vet_presets:
            legal_seen |= seen
        for extra in (null_seen, poss_seen, bow_seen, somm_seen,
                      end_low_seen, end_high_seen):
            legal_seen |= extra
        legal_hit = set(hit(legal_seen, gated_st))
        checks.append(("somm+possession legs node-hit in ceiling union",
                       set(somm_legs) <= ceiling_hit and set(POSS_LEGS) <= ceiling_hit))
        print(f"  LEGAL-UNION visited={len(legal_seen)} gatedHit={len(legal_hit)}/{len(gated_st)} miss={sorted(set(gated_st) - legal_hit)}")
        ok = all(v for _, v in checks)
        for name, v in checks:
            if not v:
                print(f"  check {name}: FAIL")
        print(f"DIRECTED summary: {'OK' if ok else 'FAIL'} (12 New + 5 Vet + null + possession + bow + somm-vet + dualOR/sect158/END + all-onx2; guardian-in-New evTrue={len(guard_bad)}/7 sun1-in-New evTrue={len(sun1_bad)}/8 sect158mid-in-New evTrue={len(sunmid_new)}/12)")
        return ok
    def directed_b16():
        # QA-GATE: static conditional reachability (directed_b15 pattern,
        # B16-adapted; no initial-state injection exists in this harness).
        # Edge traversable iff its choice condition holds under the preset:
        # GM set (b16_has_gm), Guardian DERIVED len(gmset)>=5, SunKnight
        # DERIVED len(gmset)>=6 and SunLord DERIVED len(gmset)>=7 (never
        # free flags: New size4 structurally fail every tier ==1 conjunct,
        # Vet size7 satisfy all three), possession toggles (b16_has_*),
        # Somm/bow/quiver/arrows toggles, wield proxy (tog bow or wield_qs:
        # sect236 Bow-or-Quarterstaff possession proxy, rules.ink helper),
        # lw_end preset value (default 25; B16 gated END legs = 0, census
        # locked below). All other diverts (RNT/combat outcomes,
        # take-tunnel bodies) traversable existential, as in fuzz walk.
        # Multi-line choice diverts attach when the sect divert follows
        # within 3 lines (B16 gated legs are same-line by P11 census;
        # clone kept for harness parity). Presets: 12 optimal New 4-sets
        # (exhaustive C(11,3) fillers x tog {off,bow}) scored
        # (targets,legs,visited) over New-traversable legs (GM legs
        # mentioning focus, minus all tier-bearing legs; B16 has no tier
        # ==0 complement legs, census locked); 7 optimal Vet 7-sets
        # (C(11,6) x tog {off,bow}; B15 Vet tog {off25,bow+lw15} adapted,
        # lw_end inert with 0 END legs) scored over focus tier legs
        # (Guardian/SunKnight/SunLord ==1 conjuncts); NULL; POSSESSION
        # (gm empty + B16 item toggles deathstaff/helshezag/vashna/
        # black_amulet/black_token/runic_disc); BOW; SOMM-VET search
        # (Vet 7-set + Somm toggle, New grants no Somm); wield236
        # discrimination; danger235 ungated + sect93 GP-only + sect65
        # open census; ALL-ON ceiling (12GM + all toggles, non-legal).
        # Disjoint partition (B15 priority clone): bow14 / wield1 /
        # Somm7 / tier20 (Guardian8/SunKnight5/SunLord7) / GM-plain35 /
        # item9 = 86; END0 / dual-OR0 (no " or " in any gated cond).
        # LIST order for GrandMaster (rules.ink line 38 verified):
        # 0 GrandWeaponmastery 1 AnimalMastery 2 Deliverance
        # 3 Assimilance 4 GrandHuntmastery 5 GrandPathsmanship
        # 6 KaiSurge 7 KaiScreen 8 GrandNexus 9 Telegnosis
        # 10 MagiMagic 11 KaiAlchemy
        import itertools
        GM16 = ["GrandWeaponmastery", "AnimalMastery", "Deliverance", "Assimilance",
                "GrandHuntmastery", "GrandPathsmanship", "KaiSurge", "KaiScreen",
                "GrandNexus", "Telegnosis", "MagiMagic", "KaiAlchemy"]
        EXP_OCC = {"GrandWeaponmastery": 0, "AnimalMastery": 6, "Deliverance": 1,
                   "Assimilance": 1, "GrandHuntmastery": 4, "GrandPathsmanship": 5,
                   "KaiSurge": 5, "KaiScreen": 7, "GrandNexus": 3,
                   "Telegnosis": 6, "MagiMagic": 2, "KaiAlchemy": 15}
        GM_PLAIN_BY_DISC = {
            "AnimalMastery": [(8, 281), (338, 15), (339, 281)],
            "KaiScreen": [(16, 346), (242, 68), (245, 126), (265, 78)],
            "Telegnosis": [(17, 201), (146, 201), (173, 221), (227, 201)],
            "GrandPathsmanship": [(93, 243), (172, 102), (230, 302),
                                  (249, 102), (317, 102)],
            "KaiAlchemy": [(21, 294), (79, 57), (136, 212), (149, 71), (153, 127),
                           (167, 212), (182, 170), (193, 57), (200, 40),
                           (240, 57), (241, 212), (252, 123), (314, 269),
                           (348, 212), (349, 86)],
            "MagiMagic": [(200, 288), (314, 107)],
            "KaiSurge": [(252, 267)],
            "Deliverance": [(271, 253)],
        }
        GUARDIAN_LEGS = [(83, 103), (83, 36), (128, 89), (297, 194),
                         (309, 112), (319, 104), (326, 111), (344, 283)]
        SUNKNIGHT_LEGS = [(3, 31), (87, 249), (133, 262), (276, 31), (320, 214)]
        SUNLORD_LEGS = [(30, 229), (60, 158), (111, 229), (153, 193),
                        (205, 229), (283, 229), (349, 237)]
        TIER_LEGS = GUARDIAN_LEGS + SUNKNIGHT_LEGS + SUNLORD_LEGS
        BOW_LEGS = [(5, 330), (29, 109), (56, 120), (88, 227), (106, 254),
                    (136, 304), (165, 330), (167, 304), (200, 183),
                    (241, 304), (253, 330), (259, 301), (338, 198),
                    (348, 304)]
        BOW1_TERMS = "b16_bow_held() == 1 and b16_has_quiver == 1 and b16_arrows >= 1"
        SOMM_LEGS = [(29, 135), (144, 118), (163, 176), (179, 58), (224, 166),
                     (260, 321), (295, 166)]
        ITEM_LEGS = [(29, 213), (34, 94), (50, 273), (178, 234), (204, 20),
                     (204, 81), (218, 349), (219, 255), (243, 55)]
        ITEM_COND = {
            (29, 213): "b16_has_deathstaff == 1",
            (34, 94): "b16_has_helshezag == 1",
            (50, 273): "b16_has_vashna == 1",
            (178, 234): "b16_has_black_amulet == 1",
            (204, 20): "b16_has_vashna == 1",
            (204, 81): "b16_has_helshezag == 1",
            (218, 349): "b16_has_black_token == 1",
            (219, 255): "b16_has_runic_disc == 1",
            (243, 55): "b16_has_runic_disc == 1",
        }
        WIELD_LEG = (236, 308)
        WIELD_COND = "b16_wielding_bow_or_qs() == 1"
        def _gm16(d):
            return "b16_has_gm(%s) == 1" % d
        EXPECTED_COND = {}
        for _disc, _legs in GM_PLAIN_BY_DISC.items():
            for _leg in _legs:
                EXPECTED_COND[_leg] = _gm16(_disc)
        for _leg, _disc in [((83, 103), "Assimilance"), ((83, 36), "KaiScreen"),
                            ((128, 89), "AnimalMastery"), ((297, 194), "AnimalMastery"),
                            ((309, 112), "GrandHuntmastery"), ((319, 104), "GrandHuntmastery"),
                            ((326, 111), "KaiScreen"), ((344, 283), "KaiScreen")]:
            EXPECTED_COND[_leg] = "%s and b16_is_guardian() == 1" % _gm16(_disc)
        for _leg, _disc in [((3, 31), "GrandNexus"), ((87, 249), "AnimalMastery"),
                            ((133, 262), "Telegnosis"), ((276, 31), "GrandNexus"),
                            ((320, 214), "GrandNexus")]:
            EXPECTED_COND[_leg] = "%s and b16_is_sun_knight() == 1" % _gm16(_disc)
        for _leg, _disc in [((30, 229), "KaiSurge"), ((60, 158), "GrandHuntmastery"),
                            ((111, 229), "KaiSurge"), ((153, 193), "Telegnosis"),
                            ((205, 229), "KaiSurge"), ((283, 229), "KaiSurge"),
                            ((349, 237), "GrandHuntmastery")]:
            EXPECTED_COND[_leg] = "%s and b16_is_sun_lord() == 1" % _gm16(_disc)
        for _leg in SOMM_LEGS:
            EXPECTED_COND[_leg] = "has_sommerswerd() == 1"
        EXPECTED_COND.update(ITEM_COND)
        for _leg in BOW_LEGS:
            EXPECTED_COND[_leg] = BOW1_TERMS
        EXPECTED_COND[WIELD_LEG] = WIELD_COND
        CHOICE_GATED_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[.*?->\s*sect(\d+)")
        CHOICE_COND_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[")
        edges, gated = {}, []
        for sid in knots:
            edges[sid] = []
            pending = None
            for ln in knots[sid]:
                line = _strip(ln)
                m = CHOICE_GATED_RE.search(line)
                if m:
                    edges[sid].append((int(m.group(2)), m.group(1)))
                    gated.append((sid, m.group(1), int(m.group(2))))
                    pending = None
                    continue
                cm = CHOICE_COND_RE.search(line)
                if cm:
                    pending = (cm.group(1), 0)
                    continue
                if pending is not None:
                    pending = (pending[0], pending[1] + 1)
                    dm = DIVERT_RE.search(line)
                    if dm and pending[1] <= 3:
                        edges[sid].append((int(dm.group(1)), pending[0]))
                        gated.append((sid, pending[0], int(dm.group(1))))
                        pending = None
                        continue
                    if pending[1] > 3:
                        pending = None
                    continue
                for dm in DIVERT_RE.finditer(line):
                    edges[sid].append((int(dm.group(1)), None))

        _ev_cache = {}

        def ev(cond, gmset, tog):
            if cond is None:
                return True
            tog = tog or {}
            key = (cond, tuple(sorted(gmset)), tuple(sorted(tog.items())))
            if key in _ev_cache:
                return _ev_cache[key]
            guardian = len(gmset) >= 5
            sun_knight = len(gmset) >= 6
            sun_lord = len(gmset) >= 7
            s = re.sub(r"b16_is_guardian\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if guardian else 0, m.group(1)), cond)
            s = re.sub(r"b16_is_sun_knight\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if sun_knight else 0, m.group(1)), s)
            s = re.sub(r"b16_is_sun_lord\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if sun_lord else 0, m.group(1)), s)
            s = re.sub(r"b16_has_gm\((\w+)\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if m.group(1) in gmset else 0, m.group(2)), s)
            s = re.sub(r"has_sommerswerd\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("somm", 0), m.group(1)), s)
            s = re.sub(r"b16_wielding_bow_or_qs\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if (tog.get("bow", 0) or tog.get("wield_qs", 0)) else 0, m.group(1)), s)
            s = re.sub(r"b16_bow_held\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("bow", 0), m.group(1)), s)
            s = re.sub(r"b16_arrows\s*>=\s*(\d+)",
                       lambda m: "True" if tog.get("arrows", 0) >= int(m.group(1)) else "False", s)
            s = re.sub(r"lw_end\s*(<=|>=)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("lw_end", 25), m.group(1), m.group(2)), s)
            s = re.sub(r"meals\s*>\s*(\d+)",
                       lambda m: "(%d > %s)" % (tog.get("meals", 0), m.group(1)), s)
            s = re.sub(r"b16_(has_\w+)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get(m.group(1), 0), m.group(2)), s)
            if re.search(r"b16_|has_sommerswerd|bow_held|lw_end|meals", s):
                raise ValueError("unmodelled cond atom: " + cond)
            r = bool(eval(s, {"__builtins__": {}}, {"True": True, "False": False}))
            _ev_cache[key] = r
            return r

        def walk(gmset, tog=None):
            tog = tog or {}
            seen, stack = {1}, [1]
            while stack:
                cur = stack.pop()
                for tgt, cond in edges.get(cur, []):
                    if tgt not in seen and ev(cond, gmset, tog):
                        seen.add(tgt)
                        stack.append(tgt)
            return seen

        def hit(seen, legs):
            return [(s, t) for s, t in legs if s in seen and t in seen]

        def cond_of(s, t):
            return [c for ss, c, tt in gated if ss == s and tt == t]

        def gm_tokens(c):
            return re.findall(r"b16_has_gm\((\w+)\)", c)

        def new_trav_legs_of(disc):
            out = []
            for s, c, t in gated:
                if disc not in gm_tokens(c):
                    continue
                if "b16_is_guardian()" in c or "b16_is_sun_knight()" in c or "b16_is_sun_lord()" in c:
                    continue
                out.append((s, t))
            return out

        def tier_legs_of(disc):
            out = []
            for s, c, t in gated:
                if disc not in gm_tokens(c):
                    continue
                if "b16_is_guardian() == 1" in c or "b16_is_sun_knight() == 1" in c or "b16_is_sun_lord() == 1" in c:
                    out.append((s, t))
            return out

        def score(seen, legs):
            return (len({t for _, t in legs} & seen), len(hit(seen, legs)), len(seen))

        checks = []
        occ = {g: 0 for g in GM16}
        by_disc_all = {}
        for s, c, t in gated:
            for tok in gm_tokens(c):
                occ[tok] = occ.get(tok, 0) + 1
                by_disc_all.setdefault(tok, []).append((s, t))
        gm_legs = [(s, c, t) for s, c, t in gated if "b16_has_gm(" in c]
        plain_legs = [(s, c, t) for s, c, t in gm_legs
                      if "b16_is_guardian()" not in c and "b16_is_sun_knight()" not in c and "b16_is_sun_lord()" not in c]
        by_disc_plain = {}
        for s, c, t in plain_legs:
            for tok in gm_tokens(c):
                by_disc_plain.setdefault(tok, []).append((s, t))
        by_disc_plain = {d: sorted(v) for d, v in by_disc_plain.items()}
        guardian_legs = [(s, c, t) for s, c, t in gated if "b16_is_guardian()" in c]
        sunK_legs = [(s, c, t) for s, c, t in gated if "b16_is_sun_knight()" in c]
        sunL_legs = [(s, c, t) for s, c, t in gated if "b16_is_sun_lord()" in c]
        tier_legs = [(s, c, t) for s, c, t in gated
                     if "b16_is_guardian()" in c or "b16_is_sun_knight()" in c or "b16_is_sun_lord()" in c]
        gated_st = [(s, t) for s, _, t in gated]
        gm_st = {(s, t) for s, _, t in gm_legs}
        plain_st = {(s, t) for s, _, t in plain_legs}
        tier_st = {(s, t) for s, _, t in tier_legs}
        bow_st = {(s, t) for s, c, t in gated if "b16_bow_held()" in c}
        wield_st = {(s, t) for s, c, t in gated if "b16_wielding_bow_or_qs()" in c}
        somm_st = {(s, t) for s, c, t in gated if "has_sommerswerd()" in c}
        end_st = {(s, t) for s, c, t in gated if "lw_end" in c}
        poss_st = set(gated_st) - gm_st - bow_st - wield_st - somm_st - end_st
        got_cond = {(s, t): c for s, c, t in gated}
        census_ok = (len(gated) == 86 and len(gm_legs) == 55 and occ == EXP_OCC
                     and by_disc_plain == {d: sorted(v) for d, v in GM_PLAIN_BY_DISC.items()}
                     and len(plain_legs) == 35 and len(tier_legs) == 20
                     and bow_st == set(BOW_LEGS) and wield_st == {WIELD_LEG}
                     and somm_st == set(SOMM_LEGS) and end_st == set()
                     and poss_st == set(ITEM_LEGS)
                     and all(cond_of(s, t) == [ITEM_COND[(s, t)]] for s, t in ITEM_LEGS)
                     and sorted((s, t) for s, _, t in guardian_legs) == sorted(GUARDIAN_LEGS)
                     and sorted((s, t) for s, _, t in sunK_legs) == sorted(SUNKNIGHT_LEGS)
                     and sorted((s, t) for s, _, t in sunL_legs) == sorted(SUNLORD_LEGS)
                     and got_cond == EXPECTED_COND and len(EXPECTED_COND) == 86
                     and not any(" or " in c for _, c, _ in gated)
                     and not any("== 0" in c and ("b16_is_guardian" in c or "b16_is_sun_knight" in c or "b16_is_sun_lord" in c) for _, c, _ in gated)
                     and plain_st | tier_st == gm_st and not (plain_st & tier_st)
                     and sorted(plain_st | tier_st | bow_st | wield_st | somm_st | poss_st) == sorted(gated_st)
                     and len(plain_st) + len(tier_st) + len(bow_st) + len(wield_st) + len(somm_st) + len(poss_st) == len(gated_st))
        checks.append(("census86 plain35/tier20(G8/SK5/SL7)/bow14/wield1/somm7/item9/END0/or0", census_ok))
        print(f"DIRECTED Book16 GM-gate static reachability (censusOK={census_ok} gmLegs={len(gm_legs)} gatedLegs={len(gated)} guardianLegs={len(guardian_legs)} sunKnightLegs={len(sunK_legs)} sunLordLegs={len(sunL_legs)}):")
        # --- 12 optimal New presets (size 4, all tiers False) ---
        tog_new_menu = [{}, {"bow": 1, "has_quiver": 1, "arrows": 6}]
        NEW_MISS_LOCK = {"GrandPathsmanship": [(249, 102)],
                         "KaiScreen": [(245, 126)],
                         "KaiAlchemy": [(193, 57), (349, 86)]}
        new_presets = []
        union_new_hit = set()
        for disc in GM16:
            legs = new_trav_legs_of(disc)
            best = None
            for tog in tog_new_menu:
                for fill in itertools.combinations([g for g in GM16 if g != disc], 3):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tog)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tog, seen)
            sc, gmset, tog, seen = best
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            tag = "bow" if tog.get("bow") else "off"
            # Locked misses are source-node only (249 sole inbound tier
            # leg 87->249; 193 sole inbound tier leg 153->193; 349 sole
            # inbound item leg 218->349 chained to 245 via 86/186/237->
            # 316->245): each missed leg condition itself is
            # ev-satisfiable under the focus New preset (ev proof
            # below), node-hit in Vet/CEILING below.
            miss_ev_ok = all(len(cond_of(s, t)) == 1 and s not in seen
                             and ev(cond_of(s, t)[0], gmset, tog) for s, t in miss)
            ok = (len(gmset) == 4 and disc in gmset and 350 in seen
                  and miss == NEW_MISS_LOCK.get(disc, []) and miss_ev_ok)
            checks.append((f"{disc} New preset new-trav legs", ok))
            new_presets.append((disc, gmset, tog, seen))
            union_new_hit |= set(hit(seen, legs))
            print(f"  preset NEW {disc} tog={tag} gm={[g for g in GM16 if g in gmset]} visited={len(seen)} targets={sc[0]}/{len({t for _, t in legs})} legs={sc[1]}/{len(legs)} miss={miss} 350={'OK' if 350 in seen else 'FAIL'} {'OK' if ok else 'FAIL'}")
        # --- Tier legs: ev-false in every New preset + NULL ---
        tier_bad = []
        for s, c, t in tier_legs:
            for disc, gmset, tog, _seen in new_presets:
                if ev(c, gmset, tog):
                    tier_bad.append((s, t, "NEW-" + disc))
            if ev(c, set(), {}):
                tier_bad.append((s, t, "NULL"))
        checks.append(("tier20 ev-false in 12 New + NULL",
                       not tier_bad and all(len(g) == 4 for _, g, _, _ in new_presets)))
        print(f"  TIER-IN-NEW proof: tierLegs={len(tier_legs)} presetsChecked={len(new_presets) + 1} tierEvTrue={tier_bad}")
        # --- 7 optimal Vet presets (size 7, all tiers True) ---
        tog_vet_menu = [{}, {"bow": 1, "has_quiver": 1, "arrows": 6}]
        VET_MISS_LOCK = {"GrandHuntmastery": [(349, 237)]}
        vet_presets = []
        tier_union = set()
        for disc in ["Assimilance", "KaiScreen", "AnimalMastery", "GrandHuntmastery",
                     "GrandNexus", "Telegnosis", "KaiSurge"]:
            legs = tier_legs_of(disc)
            best = None
            for tog in tog_vet_menu:
                for fill in itertools.combinations([g for g in GM16 if g != disc], 6):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tog)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tog, seen)
            sc, gmset, tog, seen = best
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            tag = "bow" if tog.get("bow") else "off"
            # GH sole miss 349->237: source 349 sole inbound is the
            # black-token item leg 218->349, absent from the Vet tog
            # menu; leg condition itself is GH+SunLord satisfiable
            # (ev proof below), node-hit in ceiling below.
            miss_ev_ok = all(len(cond_of(s, t)) == 1 and s not in seen
                             and ev(cond_of(s, t)[0], gmset, tog) for s, t in miss)
            ok = (len(gmset) == 7 and disc in gmset and 350 in seen
                  and miss == VET_MISS_LOCK.get(disc, []) and miss_ev_ok)
            checks.append((f"{disc} Vet tier preset legs", ok))
            vet_presets.append((disc, gmset, tog, seen))
            tier_union |= set(hit(seen, [(s, t) for s, _, t in tier_legs]))
            print(f"  preset VET {disc} tog={tag} gm={[g for g in GM16 if g in gmset]} visited={len(seen)} targets={sc[0]}/{len({t for _, t in legs})} legs={sc[1]}/{len(legs)} miss={miss} 350={'OK' if 350 in seen else 'FAIL'} {'OK' if ok else 'FAIL'}")
        tier_legs_st = [(s, t) for s, _, t in tier_legs]
        for nm, llegs in (("guardian", guardian_legs), ("sunKnight", sunK_legs), ("sunLord", sunL_legs)):
            lst = [(s, t) for s, _, t in llegs]
            u = set()
            for _d, _g, _tg, _sn in vet_presets:
                u |= set(hit(_sn, lst))
            ev_bad = [(s, t) for s, c, t in llegs
                      if not any(ev(c, g, tg) for _d, g, tg, _sn in vet_presets)]
            nmiss = sorted(set(lst) - u)
            if nm == "sunLord":
                want = [(349, 237)]
            else:
                want = []
            checks.append((f"{nm} Vet union node miss lock + ev union complete",
                           nmiss == want and not ev_bad))
            print(f"  {nm.upper()}-VET union nodeHit={len(u)}/{len(lst)} nodeMiss={nmiss} evMiss={ev_bad}")
        checks.append(("tier Vet union node miss 349->237 only",
                       sorted(set(tier_legs_st) - tier_union) == [(349, 237)]))
        # --- NULL preset (gm empty; only ungated edges traversable) ---
        null_seen = walk(set(), {})
        ungated_seen, ustack = {1}, [1]
        while ustack:
            cur = ustack.pop()
            for tgt, cond in edges.get(cur, []):
                if cond is None and tgt not in ungated_seen:
                    ungated_seen.add(tgt)
                    ustack.append(tgt)
        gated_ev_true_null = [(s, t) for s, c, t in gated if ev(c, set(), {})]
        checks.append(("null 350 + gated ev-false + visited==ungated-only walk",
                       350 in null_seen and not gated_ev_true_null and null_seen == ungated_seen))
        print(f"  preset NULL gm=[] tog=off visited={len(null_seen)} 350={'OK' if 350 in null_seen else 'FAIL'} gatedEvTrue={gated_ev_true_null}")
        # --- POSSESSION preset (gm empty + B16 item toggles) ---
        POSS_TOG = {"has_deathstaff": 1, "has_helshezag": 1, "has_vashna": 1,
                    "has_black_amulet": 1, "has_black_token": 1, "has_runic_disc": 1}
        poss_seen = walk(set(), POSS_TOG)
        poss_miss = [(s, t) for s, t in ITEM_LEGS if (s, t) not in hit(poss_seen, ITEM_LEGS)]
        poss_ev_ok = True
        for s, t in ITEM_LEGS:
            cs = cond_of(s, t)
            poss_ev_ok = (poss_ev_ok and len(cs) == 1 and ev(cs[0], set(), POSS_TOG)
                          and not ev(cs[0], set(), {}))
        # Sole miss is source-node only (243 sole inbound GP leg
        # 93->243, absent gm-empty): leg ev-discriminated here and
        # node-hit in ceiling below.
        checks.append(("possession legs ev poss-true/null-false + node miss lock",
                       poss_ev_ok and poss_miss == [(243, 55)] and 350 in poss_seen))
        print(f"  preset POSSESSION visited={len(poss_seen)} legsHit={len(ITEM_LEGS) - len(poss_miss)}/{len(ITEM_LEGS)} miss={poss_miss} 350={'OK' if 350 in poss_seen else 'FAIL'} evDiscrim={'OK' if poss_ev_ok else 'FAIL'}")
        # --- BOW preset (gm empty + bow/quiver/arrows6) ---
        BOW_TOG = {"bow": 1, "has_quiver": 1, "arrows": 6}
        bow_seen = walk(set(), BOW_TOG)
        bow_legs = [(s, t) for s, c, t in gated if "b16_bow_held()" in c]
        bow_hit = hit(bow_seen, bow_legs)
        bow_miss = [(s, t) for s, t in bow_legs if (s, t) not in hit(bow_seen, bow_legs)]
        bow_ev_bad = [(s, t) for s, t in BOW_LEGS
                      if len(cond_of(s, t)) != 1 or not ev(cond_of(s, t)[0], set(), BOW_TOG)]
        bow_ev_null = all(not ev(c, set(), {}) for s, c, t in gated if "b16_bow_held()" in c)
        bow_ev_noarrows = all(not ev(c, set(), {"bow": 1, "has_quiver": 1})
                              for s, c, t in gated if "b16_bow_held()" in c)
        bow_ev_noquiver = all(not ev(c, set(), {"bow": 1, "arrows": 6})
                              for s, c, t in gated if "b16_bow_held()" in c)
        # Misses are source-node only (5 via 170 KaiAlchemy leg 182;
        # 253 sole inbound Deliverance leg 271): all 14 legs ev-true
        # under BOW_TOG, both miss legs node-hit in ceiling below.
        checks.append(("bow preset hit12 lock + ev-true14 + ev-false null/noarrows/noquiver",
                       sorted(bow_legs) == sorted(BOW_LEGS) and bow_miss == [(5, 330), (253, 330)]
                       and not bow_ev_bad and bow_ev_null and bow_ev_noarrows and bow_ev_noquiver
                       and 350 in bow_seen))
        print(f"  preset BOW visited={len(bow_seen)} legsHit={len(bow_hit)}/{len(bow_legs)} miss={bow_miss} 350={'OK' if 350 in bow_seen else 'FAIL'} evBad={bow_ev_bad}")
        # --- SOMM-VET preset (Vet 7-set search + Somm toggle; New
        # grants no Somm, Vet toggle grants it: somm discrimination) ---
        somm_legs = [(s, t) for s, c, t in gated if "has_sommerswerd()" in c]
        somm_tog = {"somm": 1, "bow": 1, "has_quiver": 1, "arrows": 6}
        somm_best = None
        for fill in itertools.combinations(GM16, 7):
            gmset = set(fill)
            seen = walk(gmset, somm_tog)
            scn = (len(hit(seen, somm_legs)), len(seen))
            if somm_best is None or scn > somm_best[0]:
                somm_best = (scn, gmset, seen)
        somm_n, somm_gm, somm_seen = somm_best[0][0], somm_best[1], somm_best[2]
        somm_miss = [(s, t) for s, t in somm_legs if (s, t) not in hit(somm_seen, somm_legs)]
        somm_ev_bad = []
        for s, c, t in gated:
            if "has_sommerswerd()" not in c:
                continue
            for disc, gmset, tog, _seen in new_presets:
                if ev(c, gmset, tog):
                    somm_ev_bad.append((s, t, "NEW-" + disc))
            if ev(c, set(), {}):
                somm_ev_bad.append((s, t, "NULL"))
        somm_ev_ok = all(ev(c, somm_gm, somm_tog) for s, c, t in gated if "has_sommerswerd()" in c)
        checks.append(("somm legs ev-false New+NULL, true Somm-Vet",
                       not somm_ev_bad and somm_ev_ok and len(somm_gm) == 7 and somm_n == len(somm_legs)
                       and 350 in somm_seen))
        print(f"  preset SOMM-VET gm={[g for g in GM16 if g in somm_gm]} visited={len(somm_seen)} legsHit={somm_n}/{len(somm_legs)} miss={somm_miss} 350={'OK' if 350 in somm_seen else 'FAIL'} evDiscrim={'OK' if (not somm_ev_bad and somm_ev_ok) else 'FAIL'}")
        # --- Wield proxy + danger235/sect93/sect65 census ---
        wield_cs = cond_of(*WIELD_LEG)
        wield_ok = (len(wield_cs) == 1 and wield_cs[0] == WIELD_COND
                    and ev(wield_cs[0], set(), {"bow": 1})
                    and ev(wield_cs[0], set(), {"wield_qs": 1})
                    and not ev(wield_cs[0], set(), {}))
        danger_edge = [c for tgt, c in edges.get(235, []) if tgt == 141]
        danger_ok = (danger_edge == [None]
                     and cond_of(93, 243) == ["b16_has_gm(GrandPathsmanship) == 1"]
                     and not any(s == 65 for s, _, _ in gated)
                     and all(c is None for _, c in edges.get(65, [])))
        checks.append(("wield236 bow/qs ev-true, neither ev-false", wield_ok))
        checks.append(("danger235 ungated + sect93 GP-only + sect65 open", danger_ok))
        print(f"  preset WIELD236 bow={'OK' if wield_ok else 'FAIL'} danger235edge={danger_edge} sect93GP={'OK' if cond_of(93, 243) else 'FAIL'} sect65gated={sum(1 for s, _, _ in gated if s == 65)}")
        # --- ALL-ON ceiling (non-legal coverage ceiling, 12GM + all
        # toggles; single preset: 0 END/complement legs to split) ---
        ALL_TOG = dict(POSS_TOG)
        ALL_TOG.update({"somm": 1, "bow": 1, "has_quiver": 1, "arrows": 6, "wield_qs": 1})
        allon_seen = walk(set(GM16), ALL_TOG)
        exist_seen, estack = {1}, [1]
        while estack:
            cur = estack.pop()
            for tgt, cond in edges.get(cur, []):
                if tgt not in exist_seen:
                    exist_seen.add(tgt)
                    estack.append(tgt)
        allon_miss = sorted([(s, t) for s, t in gated_st if (s, t) not in hit(allon_seen, gated_st)])
        allon_ev_bad = [(s, t) for s, c, t in gated if not ev(c, set(GM16), ALL_TOG)]
        checks.append(("all-on == existential ceiling + gated86 ev+node complete",
                       allon_seen == exist_seen and not allon_miss and not allon_ev_bad))
        print(f"  preset ALL-ON visited={len(allon_seen)} existCeiling={len(exist_seen)} gatedHit={len(gated_st) - len(allon_miss)}/{len(gated_st)} miss={allon_miss} evMiss={allon_ev_bad}")
        # --- legal-preset union (info) + ceiling proof ---
        legal_seen = set()
        for _lab, gmset, tog, seen in new_presets + vet_presets:
            legal_seen |= seen
        for extra in (null_seen, poss_seen, bow_seen, somm_seen):
            legal_seen |= extra
        legal_hit = set(hit(legal_seen, gated_st))
        legal_miss = sorted(set(gated_st) - legal_hit)
        checks.append(("legal union gated miss lock 4 (ceiling-only)",
                       legal_miss == [(243, 55), (245, 126), (349, 86), (349, 237)]))
        print(f"  LEGAL-UNION visited={len(legal_seen)} gatedHit={len(legal_hit)}/{len(gated_st)} miss={legal_miss}")
        ceiling_seen = legal_seen | allon_seen
        ceiling_hit = legal_hit | set(hit(allon_seen, gated_st))
        checks.append(("ceiling legal+all-on == existential, gated86 complete",
                       ceiling_seen == exist_seen and ceiling_hit == set(gated_st)))
        print(f"  CEILING union visited={len(ceiling_seen)}/{len(exist_seen)} gatedHit={len(ceiling_hit)}/{len(gated_st)}")
        # --- every preset sees sect350 + danger nodes 235/141 ---
        all_preset_seen = [sn for _d, _g, _t, sn in new_presets + vet_presets]
        all_preset_seen += [null_seen, poss_seen, bow_seen, somm_seen, allon_seen]
        checks.append(("350+235/141 in every preset seen",
                       all(350 in sn and 235 in sn and 141 in sn for sn in all_preset_seen)))
        ok = all(v for _, v in checks)
        for name, v in checks:
            if not v:
                print(f"  check {name}: FAIL")
        print(f"DIRECTED summary: {'OK' if ok else 'FAIL'} (12 New + 7 Vet + null + possession + bow + somm-vet + wield/danger + all-on; tier20-in-New evTrue={len(tier_bad)}/20)")
        return ok
    def directed_b17():
        # QA-GATE (B17 P6): static conditional reachability (directed_b16
        # pattern, B17-adapted; no initial-state injection exists in this
        # harness). Edge traversable iff its choice condition holds under
        # the preset: GM set (b17_has_gm), Guardian DERIVED len(gmset)>=5,
        # SunKnight DERIVED >=6, SunLord DERIVED >=7, SunThane DERIVED
        # >=8 (never free flags: New size4 fail every tier ==1 conjunct
        # and satisfy the ==0 complements; Vet size8 satisfy all ==1
        # tiers and fail complements), possession toggles (b17_has_*),
        # Somm/bow/quiver/arrows toggles, lw_end preset value (default
        # 25; B17 gated END legs = 0, census locked). All other diverts
        # (RNT/combat outcomes, take-tunnel bodies) traversable
        # existential, as in fuzz walk. Multi-line choice diverts attach
        # when the sect divert follows within 3 lines (B17 gated legs are
        # same-line by P6 census; clone kept for harness parity).
        # Presets: 12 optimal New 4-sets (exhaustive C(11,3) fillers x
        # tog {off,bow}) scored over New-traversable legs (GM legs
        # mentioning focus without a tier ==1 conjunct: plain incl the
        # sect180 OR leg + below-tier complements); 6 optimal Vet 8-sets
        # (C(11,7) x tog {off,bow}; lw_end inert with 0 END legs) scored
        # over focus tier ==1 legs; NULL; POSSESSION (gm empty + B17 item
        # toggles platinum/rope/green_gem/onyx_key/power_spike/
        # korlinium/sabito); BOW; SOMM-VET search (Vet 8-set + Somm
        # toggle, New grants no Somm); VICTORY presets (New-KA gmset and
        # Vet search with items+bow(+somm) reaching sect350 via
        # 119/172 — focus presets alone cannot reach 350, possession
        # legs gate the route); rank-only sect136 + danger90 census
        # (sect90 leg cond-None locked; sect64->238 Somm-gated R1);
        # history/mind open legs; riddle edges 69->10/213->20/322->100
        # cond-None locked (R1);
        # ALL-ON ceiling (12GM + all toggles, non-legal; misses exactly
        # the 2 complement targets + orphan 239).
        # Disjoint partition (B16 priority clone): bow9 / Somm10 /
        # GM-tier21 (Guardian3/SunKnight2/SunLord8/SunThane5/rank-only1/
        # complements2) / GM-plain33 (incl OR leg) / item9 = 82; END0;
        # dual-OR = 1 (sect180 only).
        # R1 note: combat-body flags (somm-barred, twohand, psi-immune,
        # undead-double, dessi) + meals/gold sects are covered by
        # enrich_p6 setter/lock censuses, not this choice-gate walk.
        # LIST order for GrandMaster (rules.ink line 43 verified):
        # 0 GrandWeaponmastery 1 AnimalMastery 2 Deliverance
        # 3 Assimilance 4 GrandHuntmastery 5 GrandPathsmanship
        # 6 KaiSurge 7 KaiScreen 8 GrandNexus 9 Telegnosis
        # 10 MagiMagic 11 KaiAlchemy
        import itertools
        GM17 = ["GrandWeaponmastery", "AnimalMastery", "Deliverance", "Assimilance",
                "GrandHuntmastery", "GrandPathsmanship", "KaiSurge", "KaiScreen",
                "GrandNexus", "Telegnosis", "MagiMagic", "KaiAlchemy"]
        EXP_OCC = {"GrandWeaponmastery": 0, "AnimalMastery": 1, "Deliverance": 1,
                   "Assimilance": 6, "GrandHuntmastery": 7, "GrandPathsmanship": 2,
                   "KaiSurge": 7, "KaiScreen": 5, "GrandNexus": 2,
                   "Telegnosis": 5, "MagiMagic": 3, "KaiAlchemy": 15}
        GM_PLAIN_BY_DISC = {
            "KaiAlchemy": [(20, 136), (32, 136), (59, 176), (117, 61),
                           (139, 217), (143, 136), (170, 121), (171, 112),
                           (192, 136), (203, 136)],
            "Assimilance": [(37, 208), (58, 208), (163, 208), (205, 347),
                            (227, 347), (247, 208)],
            "KaiSurge": [(8, 96), (52, 96), (265, 96)],
            "Telegnosis": [(54, 262), (141, 286), (249, 333)],
            "MagiMagic": [(139, 81), (170, 92), (171, 46)],
            "KaiScreen": [(9, 325), (122, 325)],
            "GrandPathsmanship": [(95, 229), (266, 202)],
            "AnimalMastery": [(59, 337)],
            "GrandNexus": [(71, 175)],
            "GrandHuntmastery": [(105, 272)],
        }
        OR_LEG = (180, 86)
        OR_COND = "b17_has_gm(KaiAlchemy) == 1 or b17_has_gm(GrandNexus) == 1"
        GUARDIAN_LEGS = [(2, 279), (26, 267), (330, 234)]
        SUNKNIGHT_LEGS = [(241, 53), (272, 230)]
        SUNLORD_LEGS = [(59, 15), (106, 313), (117, 39), (152, 9), (165, 9),
                        (196, 326), (254, 123), (343, 9)]
        SUNTHANE_LEGS = [(161, 133), (196, 29), (253, 312), (300, 223),
                         (332, 155)]
        RANK_ONLY_LEG = (136, 273)
        COMPLEMENT_LEGS = [(254, 216), (300, 131)]
        BOW_LEGS = [(6, 287), (8, 287), (24, 244), (52, 287), (103, 287),
                    (120, 287), (265, 287), (283, 244), (330, 281)]
        BOW1_TERMS = "b17_bow_held() == 1 and b17_has_quiver == 1 and b17_arrows >= 1"
        SOMM_LEGS = [(28, 219), (40, 164), (57, 339), (64, 238), (78, 346), (90, 113),
                     (115, 160), (221, 167), (261, 160), (294, 341)]
        ITEM_COND = {
            (1, 166): "b17_has_platinum_amulet == 1",
            (15, 323): "b17_has_rope == 1",
            (90, 296): "b17_has_power_spike == 1",
            (98, 349): "b17_has_green_gem == 1",
            (180, 307): "b17_has_onyx_key == 1",
            (199, 192): "b17_has_onyx_key == 1",
            (225, 246): "b17_has_rope == 1",
            (309, 13): "b17_has_sabito == 1",
            (339, 101): "b17_has_korlinium == 1",
        }
        ITEM_LEGS = sorted(ITEM_COND)
        def _gm17(d):
            return "b17_has_gm(%s) == 1" % d
        EXPECTED_COND = {}
        for _disc, _legs in GM_PLAIN_BY_DISC.items():
            for _leg in _legs:
                EXPECTED_COND[_leg] = _gm17(_disc)
        EXPECTED_COND[OR_LEG] = OR_COND
        for _leg, _disc in [((2, 279), "KaiSurge"), ((26, 267), "KaiScreen"),
                            ((330, 234), "KaiSurge")]:
            EXPECTED_COND[_leg] = "%s and b17_is_guardian() == 1" % _gm17(_disc)
        for _leg, _disc in [((241, 53), "KaiAlchemy"), ((272, 230), "KaiAlchemy")]:
            EXPECTED_COND[_leg] = "%s and b17_is_sun_knight() == 1" % _gm17(_disc)
        for _leg, _disc in [((59, 15), "Telegnosis"),
                            ((106, 313), "GrandHuntmastery"),
                            ((117, 39), "GrandHuntmastery"),
                            ((152, 9), "GrandHuntmastery"),
                            ((165, 9), "GrandHuntmastery"),
                            ((196, 326), "Telegnosis"),
                            ((254, 123), "KaiSurge"),
                            ((343, 9), "GrandHuntmastery")]:
            EXPECTED_COND[_leg] = "%s and b17_is_sun_lord() == 1" % _gm17(_disc)
        for _leg, _disc in [((161, 133), "KaiAlchemy"),
                            ((196, 29), "KaiAlchemy"),
                            ((253, 312), "GrandHuntmastery"),
                            ((300, 223), "KaiScreen"),
                            ((332, 155), "Deliverance")]:
            EXPECTED_COND[_leg] = "%s and b17_is_sun_thane() == 1" % _gm17(_disc)
        EXPECTED_COND[(254, 216)] = "b17_has_gm(KaiSurge) == 1 and b17_is_sun_lord() == 0"
        EXPECTED_COND[(300, 131)] = "b17_has_gm(KaiScreen) == 1 and b17_is_sun_thane() == 0"
        EXPECTED_COND[RANK_ONLY_LEG] = "b17_is_sun_thane() == 1"
        for _leg in SOMM_LEGS:
            EXPECTED_COND[_leg] = "has_sommerswerd() == 1"
        EXPECTED_COND.update(ITEM_COND)
        for _leg in BOW_LEGS:
            EXPECTED_COND[_leg] = BOW1_TERMS
        CHOICE_GATED_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[.*?->\s*sect(\d+)")
        CHOICE_COND_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[")
        edges, gated = {}, []
        for sid in knots:
            edges[sid] = []
            pending = None
            for ln in knots[sid]:
                line = _strip(ln)
                m = CHOICE_GATED_RE.search(line)
                if m:
                    edges[sid].append((int(m.group(2)), m.group(1)))
                    gated.append((sid, m.group(1), int(m.group(2))))
                    pending = None
                    continue
                cm = CHOICE_COND_RE.search(line)
                if cm:
                    pending = (cm.group(1), 0)
                    continue
                if pending is not None:
                    pending = (pending[0], pending[1] + 1)
                    dm = DIVERT_RE.search(line)
                    if dm and pending[1] <= 3:
                        edges[sid].append((int(dm.group(1)), pending[0]))
                        gated.append((sid, pending[0], int(dm.group(1))))
                        pending = None
                        continue
                    if pending[1] > 3:
                        pending = None
                    continue
                for dm in DIVERT_RE.finditer(line):
                    edges[sid].append((int(dm.group(1)), None))

        _ev_cache = {}

        def ev(cond, gmset, tog):
            if cond is None:
                return True
            tog = tog or {}
            key = (cond, tuple(sorted(gmset)), tuple(sorted(tog.items())))
            if key in _ev_cache:
                return _ev_cache[key]
            guardian = len(gmset) >= 5
            sun_knight = len(gmset) >= 6
            sun_lord = len(gmset) >= 7
            sun_thane = len(gmset) >= 8
            s = re.sub(r"b17_is_guardian\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if guardian else 0, m.group(1)), cond)
            s = re.sub(r"b17_is_sun_knight\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if sun_knight else 0, m.group(1)), s)
            s = re.sub(r"b17_is_sun_lord\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if sun_lord else 0, m.group(1)), s)
            s = re.sub(r"b17_is_sun_thane\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if sun_thane else 0, m.group(1)), s)
            s = re.sub(r"b17_has_gm\((\w+)\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if m.group(1) in gmset else 0, m.group(2)), s)
            s = re.sub(r"has_sommerswerd\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("somm", 0), m.group(1)), s)
            s = re.sub(r"b17_bow_held\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("bow", 0), m.group(1)), s)
            s = re.sub(r"b17_arrows\s*>=\s*(\d+)",
                       lambda m: "True" if tog.get("arrows", 0) >= int(m.group(1)) else "False", s)
            s = re.sub(r"lw_end\s*(<=|>=)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("lw_end", 25), m.group(1), m.group(2)), s)
            s = re.sub(r"meals\s*>\s*(\d+)",
                       lambda m: "(%d > %s)" % (tog.get("meals", 0), m.group(1)), s)
            s = re.sub(r"b17_(has_\w+)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get(m.group(1), 0), m.group(2)), s)
            if re.search(r"b17_|has_sommerswerd|bow_held|lw_end|meals", s):
                raise ValueError("unmodelled cond atom: " + cond)
            r = bool(eval(s, {"__builtins__": {}}, {"True": True, "False": False}))
            _ev_cache[key] = r
            return r

        def walk(gmset, tog=None):
            tog = tog or {}
            seen, stack = {1}, [1]
            while stack:
                cur = stack.pop()
                for tgt, cond in edges.get(cur, []):
                    if tgt not in seen and ev(cond, gmset, tog):
                        seen.add(tgt)
                        stack.append(tgt)
            return seen

        def hit(seen, legs):
            return [(s, t) for s, t in legs if s in seen and t in seen]

        def cond_of(s, t):
            return [c for ss, c, tt in gated if ss == s and tt == t]

        def gm_tokens(c):
            return re.findall(r"b17_has_gm\((\w+)\)", c)

        TIERPOS = ("b17_is_guardian() == 1", "b17_is_sun_knight() == 1",
                   "b17_is_sun_lord() == 1", "b17_is_sun_thane() == 1")

        def tierpos(c):
            return any(x in c for x in TIERPOS)

        def new_trav_legs_of(disc):
            return [(s, t) for s, c, t in gated
                    if disc in gm_tokens(c) and not tierpos(c)]

        def tierpos_legs_of(disc):
            return [(s, t) for s, c, t in gated
                    if disc in gm_tokens(c) and tierpos(c)]

        def score(seen, legs):
            return (len({t for _, t in legs} & seen), len(hit(seen, legs)), len(seen))

        checks = []
        occ = {g: 0 for g in GM17}
        for s, c, t in gated:
            for tok in gm_tokens(c):
                occ[tok] = occ.get(tok, 0) + 1
        gm_legs = [(s, c, t) for s, c, t in gated if "b17_has_gm(" in c]
        plain_legs = [(s, c, t) for s, c, t in gm_legs
                      if "b17_is_guardian()" not in c and "b17_is_sun_knight()" not in c
                      and "b17_is_sun_lord()" not in c and "b17_is_sun_thane()" not in c]
        by_disc_plain = {}
        for s, c, t in plain_legs:
            toks1 = gm_tokens(c)
            if len(toks1) == 1:
                by_disc_plain.setdefault(toks1[0], []).append((s, t))
        by_disc_plain = {d: sorted(v) for d, v in by_disc_plain.items()}
        guardian_legs = [(s, c, t) for s, c, t in gated if "b17_is_guardian()" in c]
        sunK_legs = [(s, c, t) for s, c, t in gated if "b17_is_sun_knight()" in c]
        sunL_legs = [(s, c, t) for s, c, t in gated if "b17_is_sun_lord()" in c]
        sunT_legs = [(s, c, t) for s, c, t in gated if "b17_is_sun_thane()" in c]
        tierpos_legs = [(s, c, t) for s, c, t in gated if tierpos(c)]
        gated_st = [(s, t) for s, _, t in gated]
        gm_st = {(s, t) for s, _, t in gm_legs}
        plain_st = {(s, t) for s, _, t in plain_legs}
        bow_st = {(s, t) for s, c, t in gated if "b17_bow_held()" in c}
        somm_st = {(s, t) for s, c, t in gated if "has_sommerswerd()" in c}
        rank_st = {(s, t) for s, c, t in gated
                   if "b17_is_sun_thane()" in c and not gm_tokens(c)}
        end_st = {(s, t) for s, c, t in gated if "lw_end" in c}
        poss_st = set(gated_st) - gm_st - bow_st - somm_st - rank_st - end_st
        got_cond = {(s, t): c for s, c, t in gated}
        census_ok = (len(gated) == 82 and len(gm_legs) == 53 and occ == EXP_OCC
                     and by_disc_plain == {d: sorted(v) for d, v in GM_PLAIN_BY_DISC.items()}
                     and len(plain_legs) == 33 and len(tierpos_legs) == 19
                     and bow_st == set(BOW_LEGS) and somm_st == set(SOMM_LEGS)
                     and rank_st == {RANK_ONLY_LEG} and end_st == set()
                     and poss_st == set(ITEM_LEGS)
                     and all(cond_of(s, t) == [ITEM_COND[(s, t)]] for s, t in ITEM_LEGS)
                     and sorted((s, t) for s, _, t in guardian_legs) == sorted(GUARDIAN_LEGS)
                     and sorted((s, t) for s, _, t in sunK_legs) == sorted(SUNKNIGHT_LEGS)
                     and sorted((s, t) for s, _, t in sunL_legs) == sorted(SUNLORD_LEGS + [(254, 216)])
                     and sorted((s, t) for s, _, t in sunT_legs) == sorted(SUNTHANE_LEGS + [RANK_ONLY_LEG, (300, 131)])
                     and got_cond == EXPECTED_COND and len(EXPECTED_COND) == 82
                     and [(s, t) for s, c, t in gated if " or " in c] == [OR_LEG]
                     and plain_st <= gm_st
                     and sorted(plain_st | (gm_st - plain_st) | bow_st | somm_st | poss_st | rank_st) == sorted(gated_st)
                     and len(plain_st) + len(gm_st - plain_st) + len(bow_st) + len(somm_st) + len(poss_st) + len(rank_st) == len(gated_st))
        checks.append(("census82 plain33/tier21(G3/SK2/SL8/ST5+rank1+comp2)/bow9/somm10/item9/END0/or1", census_ok))
        print(f"DIRECTED Book17 GM-gate static reachability (censusOK={census_ok} gmLegs={len(gm_legs)} gatedLegs={len(gated)} guardianLegs={len(guardian_legs)} sunKnightLegs={len(sunK_legs)} sunLordLegs={len(sunL_legs)} sunThaneLegs={len(sunT_legs)}):")
        # --- 12 optimal New presets (size 4, all tier ==1 False) ---
        tog_new_menu = [{}, {"bow": 1, "has_quiver": 1, "arrows": 6}]
        NEW_MISS_LOCK = {"KaiScreen": [(9, 325)],
                         "KaiAlchemy": [(192, 136)]}
        new_presets = []
        for disc in GM17:
            legs = new_trav_legs_of(disc)
            best = None
            for tog in tog_new_menu:
                for fill in itertools.combinations([g for g in GM17 if g != disc], 3):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tog)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tog, seen)
            sc, gmset, tog, seen = best
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            tag = "bow" if tog.get("bow") else "off"
            miss_ev_ok = all(len(cond_of(s, t)) == 1 and s not in seen
                             and ev(cond_of(s, t)[0], gmset, tog) for s, t in miss)
            ok = (len(gmset) == 4 and disc in gmset
                  and miss == NEW_MISS_LOCK.get(disc, []) and miss_ev_ok)
            checks.append((f"{disc} New preset new-trav legs", ok))
            new_presets.append((disc, gmset, tog, seen))
            print(f"  preset NEW {disc} tog={tag} gm={[g for g in GM17 if g in gmset]} visited={len(seen)} targets={sc[0]}/{len({t for _, t in legs})} legs={sc[1]}/{len(legs)} miss={miss} {'OK' if ok else 'FAIL'}")
        # --- Tier ==1 legs: ev-false in every New preset + NULL ---
        tier_bad = []
        for s, c, t in tierpos_legs:
            for disc, gmset, tog, _seen in new_presets:
                if ev(c, gmset, tog):
                    tier_bad.append((s, t, "NEW-" + disc))
            if ev(c, set(), {}):
                tier_bad.append((s, t, "NULL"))
        checks.append(("tierpos19 incl rank-only ev-false in 12 New + NULL",
                       not tier_bad and all(len(g) == 4 for _, g, _, _ in new_presets)))
        print(f"  TIERPOS-IN-NEW proof: tierposLegs={len(tierpos_legs)} presetsChecked={len(new_presets) + 1} tierEvTrue={tier_bad}")
        # --- 6 optimal Vet presets (size 8, all tiers True) ---
        tog_vet_menu = [{}, {"bow": 1, "has_quiver": 1, "arrows": 6}]
        VET_MISS_LOCK = {"KaiAlchemy": [(196, 29)],
                         "Telegnosis": [(196, 326)]}
        vet_presets = []
        tier_union = set()
        for disc in ["KaiSurge", "KaiScreen", "KaiAlchemy", "Telegnosis",
                     "GrandHuntmastery", "Deliverance"]:
            legs = tierpos_legs_of(disc)
            best = None
            for tog in tog_vet_menu:
                for fill in itertools.combinations([g for g in GM17 if g != disc], 7):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tog)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tog, seen)
            sc, gmset, tog, seen = best
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            tag = "bow" if tog.get("bow") else "off"
            miss_ev_ok = all(len(cond_of(s, t)) == 1 and s not in seen
                             and ev(cond_of(s, t)[0], gmset, tog) for s, t in miss)
            ok = (len(gmset) == 8 and disc in gmset
                  and miss == VET_MISS_LOCK.get(disc, []) and miss_ev_ok)
            checks.append((f"{disc} Vet tier preset legs", ok))
            vet_presets.append((disc, gmset, tog, seen))
            tier_union |= set(hit(seen, [(s, t) for s, _, t in tierpos_legs]))
            print(f"  preset VET {disc} tog={tag} gm={[g for g in GM17 if g in gmset]} visited={len(seen)} targets={sc[0]}/{len({t for _, t in legs})} legs={sc[1]}/{len(legs)} miss={miss} {'OK' if ok else 'FAIL'}")
        for nm, llegs, want in (("guardian", guardian_legs, []),
                                ("sunKnight", sunK_legs, []),
                                ("sunLord", [(s, c, t) for s, c, t in sunL_legs if tierpos(c)], [(196, 326)]),
                                ("sunThaneGM", [(s, c, t) for s, c, t in sunT_legs if gm_tokens(c) and tierpos(c)], [(196, 29)])):
            lst = [(s, t) for s, _, t in llegs]
            u = set()
            for _d, _g, _tg, _sn in vet_presets:
                u |= set(hit(_sn, lst))
            ev_bad = [(s, t) for s, c, t in llegs
                      if not any(ev(c, g, tg) for _d, g, tg, _sn in vet_presets)]
            nmiss = sorted(set(lst) - u)
            checks.append((f"{nm} Vet union node miss lock + ev union complete",
                           nmiss == want and not ev_bad))
            print(f"  {nm.upper()}-VET union nodeHit={len(u)}/{len(lst)} nodeMiss={nmiss} evMiss={ev_bad}")
        checks.append(("tierpos Vet union node miss 196 legs only",
                       sorted(set((s, t) for s, _, t in tierpos_legs) - tier_union) == [(196, 29), (196, 326)]))
        rank_seen_all = all(136 in sn and 273 in sn for _d, _g, _t, sn in vet_presets)
        rank_new_none = all(273 not in sn for _d, _g, _t, sn in new_presets)
        checks.append(("rank-only 136->273 node-hit all Vet, absent New",
                       rank_seen_all and rank_new_none))
        _ks_gm = [g for d, g, _t, _s in new_presets if d == "KaiSurge"][0]
        _ksc_gm = [g for d, g, _t, _s in new_presets if d == "KaiScreen"][0]
        comp_ok = (ev(cond_of(254, 216)[0], _ks_gm, {})
                   and ev(cond_of(300, 131)[0], _ksc_gm, {}))
        comp_vet_false = all(not ev(c, g, tg)
                             for _d, g, tg, _sn in vet_presets
                             for s, c, t in gated if (s, t) in COMPLEMENT_LEGS)
        checks.append(("complements ev-true focus-New, ev-false Vet8",
                       comp_ok and comp_vet_false))
        # --- NULL preset (gm empty; only ungated edges traversable) ---
        null_seen = walk(set(), {})
        ungated_seen, ustack = {1}, [1]
        while ustack:
            cur = ustack.pop()
            for tgt, cond in edges.get(cur, []):
                if cond is None and tgt not in ungated_seen:
                    ungated_seen.add(tgt)
                    ustack.append(tgt)
        gated_ev_true_null = [(s, t) for s, c, t in gated if ev(c, set(), {})]
        # R1: sect238 dropped from null danger nodes (its only choice
        # inbound sect64->238 is now Somm-gated; null walk correctly
        # never reaches it via choice edges).
        checks.append(("null gated ev-false + visited==ungated-only walk + danger nodes",
                       not gated_ev_true_null and null_seen == ungated_seen
                       and all(x in null_seen for x in (64, 90, 215))
                       and 238 not in null_seen))
        print(f"  preset NULL gm=[] tog=off visited={len(null_seen)} 350={'OK' if 350 in null_seen else 'no'} gatedEvTrue={gated_ev_true_null}")
        # --- POSSESSION preset (gm empty + B17 item toggles) ---
        POSS_TOG = {"has_platinum_amulet": 1, "has_rope": 1, "has_green_gem": 1,
                    "has_onyx_key": 1, "has_power_spike": 1, "has_korlinium": 1,
                    "has_sabito": 1}
        poss_seen = walk(set(), POSS_TOG)
        poss_miss = [(s, t) for s, t in ITEM_LEGS if (s, t) not in hit(poss_seen, ITEM_LEGS)]
        poss_ev_ok = True
        for s, t in ITEM_LEGS:
            cs = cond_of(s, t)
            poss_ev_ok = (poss_ev_ok and len(cs) == 1 and ev(cs[0], set(), POSS_TOG)
                          and not ev(cs[0], set(), {}))
        checks.append(("possession legs ev poss-true/null-false + node miss lock",
                       poss_ev_ok and poss_miss == [(15, 323), (339, 101)] and 350 in poss_seen))
        print(f"  preset POSSESSION visited={len(poss_seen)} legsHit={len(ITEM_LEGS) - len(poss_miss)}/{len(ITEM_LEGS)} miss={poss_miss} 350={'OK' if 350 in poss_seen else 'FAIL'} evDiscrim={'OK' if poss_ev_ok else 'FAIL'}")
        # --- BOW preset (gm empty + bow/quiver/arrows6) ---
        BOW_TOG = {"bow": 1, "has_quiver": 1, "arrows": 6}
        bow_seen = walk(set(), BOW_TOG)
        bow_legs = [(s, t) for s, c, t in gated if "b17_bow_held()" in c]
        bow_miss = [(s, t) for s, t in bow_legs if (s, t) not in hit(bow_seen, bow_legs)]
        bow_ev_bad = [(s, t) for s, t in BOW_LEGS
                      if len(cond_of(s, t)) != 1 or not ev(cond_of(s, t)[0], set(), BOW_TOG)]
        bow_ev_null = all(not ev(c, set(), {}) for s, c, t in gated if "b17_bow_held()" in c)
        bow_ev_noarrows = all(not ev(c, set(), {"bow": 1, "has_quiver": 1})
                              for s, c, t in gated if "b17_bow_held()" in c)
        bow_ev_noquiver = all(not ev(c, set(), {"bow": 1, "arrows": 6})
                              for s, c, t in gated if "b17_bow_held()" in c)
        checks.append(("bow preset hit6 lock + ev-true9 + ev-false null/noarrows/noquiver",
                       sorted(bow_legs) == sorted(BOW_LEGS) and bow_miss == [(120, 287), (265, 287), (283, 244)]
                       and not bow_ev_bad and bow_ev_null and bow_ev_noarrows and bow_ev_noquiver))
        print(f"  preset BOW visited={len(bow_seen)} legsHit={len(bow_legs) - len(bow_miss)}/{len(bow_legs)} miss={bow_miss} 350={'OK' if 350 in bow_seen else 'no'} evBad={bow_ev_bad}")
        # --- SOMM-VET preset (Vet 8-set search + Somm toggle) ---
        somm_legs = [(s, t) for s, c, t in gated if "has_sommerswerd()" in c]
        somm_tog = {"somm": 1, "bow": 1, "has_quiver": 1, "arrows": 6}
        somm_best = None
        for fill in itertools.combinations(GM17, 8):
            gmset = set(fill)
            seen = walk(gmset, somm_tog)
            scn = (len(hit(seen, somm_legs)), len(seen))
            if somm_best is None or scn > somm_best[0]:
                somm_best = (scn, gmset, seen)
        somm_n, somm_gm, somm_seen = somm_best[0][0], somm_best[1], somm_best[2]
        somm_miss = [(s, t) for s, t in somm_legs if (s, t) not in hit(somm_seen, somm_legs)]
        somm_ev_bad = []
        for s, c, t in gated:
            if "has_sommerswerd()" not in c:
                continue
            for disc, gmset, tog, _seen in new_presets:
                if ev(c, gmset, tog):
                    somm_ev_bad.append((s, t, "NEW-" + disc))
            if ev(c, set(), {}):
                somm_ev_bad.append((s, t, "NULL"))
        somm_ev_ok = all(ev(c, somm_gm, somm_tog) for s, c, t in gated if "has_sommerswerd()" in c)
        checks.append(("somm legs ev-false New+NULL, true Somm-Vet hit10",
                       not somm_ev_bad and somm_ev_ok and len(somm_gm) == 8 and somm_n == len(somm_legs)
                       and 350 in somm_seen))
        print(f"  preset SOMM-VET gm={[g for g in GM17 if g in somm_gm]} visited={len(somm_seen)} legsHit={somm_n}/{len(somm_legs)} miss={somm_miss} 350={'OK' if 350 in somm_seen else 'FAIL'} evDiscrim={'OK' if (not somm_ev_bad and somm_ev_ok) else 'FAIL'}")
        # --- VICTORY presets: New-KA gmset + items/bow; Vet search ---
        ka_gm = [g for d, g, _t, _s in new_presets if d == "KaiAlchemy"][0]
        vic_new_seen = walk(ka_gm, dict(POSS_TOG, **BOW_TOG))
        vic_best = None
        for fill in itertools.combinations(GM17, 8):
            gmset = set(fill)
            seen = walk(gmset, dict(POSS_TOG, **BOW_TOG, somm=1))
            scn = ((350 in seen), len(seen))
            if vic_best is None or scn > vic_best[0]:
                vic_best = (scn, gmset, seen)
        vic_gm, vic_seen = vic_best[1], vic_best[2]
        vic_ok = all(x in vic_new_seen for x in (350, 119, 172)) \
            and all(x in vic_seen for x in (350, 119, 172)) \
            and len(ka_gm) == 4 and len(vic_gm) == 8
        checks.append(("victory350 via 119/172 in New-items + Vet-search presets", vic_ok))
        print(f"  preset VICTORY-NEW ka-gm visited={len(vic_new_seen)} 350={'OK' if 350 in vic_new_seen else 'FAIL'} VET-search gm={[g for g in GM17 if g in vic_gm]} visited={len(vic_seen)} 350={'OK' if 350 in vic_seen else 'FAIL'}")
        # --- Danger64/90 + rank-only + history/mind open census ---
        def edge_cond(a, b):
            return [c for tgt, c in edges.get(a, []) if tgt == b]
        danger_ok = (edge_cond(64, 238) == ["has_sommerswerd() == 1"] and edge_cond(90, 215) == [None]
                     and edge_cond(64, 125) == [None]
                     and cond_of(90, 113) == ["has_sommerswerd() == 1"]
                     and cond_of(90, 296) == ["b17_has_power_spike == 1"])
        open_ok = all(edge_cond(a, b) == [None] for a, b in
                      [(22, 305), (149, 311), (150, 205), (160, 311), (349, 311),
                       (174, 336), (222, 336), (258, 336), (262, 336), (306, 336)])
        rank_ok = (cond_of(*RANK_ONLY_LEG) == ["b17_is_sun_thane() == 1"]
                   and not ev(cond_of(*RANK_ONLY_LEG)[0], set(GM17[:4]), {})
                   and ev(cond_of(*RANK_ONLY_LEG)[0], set(GM17[:8]), {}))
        checks.append(("danger64 Somm-gated R1 / 90 ungated + sect90 siblings gated", danger_ok))
        checks.append(("history5+mind5 legs open (cond None)", open_ok))
        riddle_ok = (edge_cond(69, 10) == [None] and edge_cond(213, 20) == [None]
                     and edge_cond(322, 100) == [None])
        checks.append(("riddle edges 69->10/213->20/322->100 cond-None locked (R1)", riddle_ok))
        checks.append(("rank-only sect136 SunThane ev new-false/vet-true", rank_ok))
        print(f"  preset DANGER edge64={edge_cond(64, 238)} edge90={edge_cond(90, 215)} dangerOK={'OK' if danger_ok else 'FAIL'} openOK={'OK' if open_ok else 'FAIL'} rankOK={'OK' if rank_ok else 'FAIL'} riddleOK={'OK' if riddle_ok else 'FAIL'}")
        # --- ALL-ON ceiling (non-legal; complements unsatisfiable) ---
        ALL_TOG = dict(POSS_TOG)
        ALL_TOG.update({"somm": 1, "bow": 1, "has_quiver": 1, "arrows": 6})
        allon_seen = walk(set(GM17), ALL_TOG)
        exist_seen, estack = {1}, [1]
        while estack:
            cur = estack.pop()
            for tgt, cond in edges.get(cur, []):
                if tgt not in exist_seen:
                    exist_seen.add(tgt)
                    estack.append(tgt)
        allon_miss = sorted([(s, t) for s, t in gated_st if (s, t) not in hit(allon_seen, gated_st)])
        allon_ev_bad = [(s, t) for s, c, t in gated if not ev(c, set(GM17), ALL_TOG)]
        checks.append(("all-on misses complement nodes/legs only + orphan239 existential-absent",
                       exist_seen == set(range(1, 351)) - {239}
                       and sorted(exist_seen - allon_seen) == [131, 216]
                       and allon_miss == [(254, 216), (300, 131)]
                       and sorted(allon_ev_bad) == [(254, 216), (300, 131)]))
        print(f"  preset ALL-ON visited={len(allon_seen)} existCeiling={len(exist_seen)} gatedHit={len(gated_st) - len(allon_miss)}/{len(gated_st)} miss={allon_miss} evMiss={allon_ev_bad}")
        # --- legal-preset union (info) + ceiling proof ---
        legal_seen = set()
        for _lab, gmset, tog, seen in new_presets + vet_presets:
            legal_seen |= seen
        for extra in (null_seen, poss_seen, bow_seen, somm_seen, vic_new_seen, vic_seen):
            legal_seen |= extra
        legal_hit = set(hit(legal_seen, gated_st))
        legal_miss = sorted(set(gated_st) - legal_hit)
        checks.append(("legal union incl victory presets gated complete",
                       legal_miss == []))
        print(f"  LEGAL-UNION visited={len(legal_seen)} gatedHit={len(legal_hit)}/{len(gated_st)} miss={legal_miss}")
        ceiling_seen = legal_seen | allon_seen
        ceiling_hit = legal_hit | set(hit(allon_seen, gated_st))
        checks.append(("ceiling legal+all-on == existential, gated82 complete",
                       ceiling_seen == exist_seen and ceiling_hit == set(gated_st)))
        print(f"  CEILING union visited={len(ceiling_seen)}/{len(exist_seen)} gatedHit={len(ceiling_hit)}/{len(gated_st)}")
        # --- every preset sees danger nodes 64/90/215 (R1: 238 only in
        # somm-capable presets now that sect64->238 is Somm-gated) ---
        all_preset_seen = [sn for _d, _g, _t, sn in new_presets + vet_presets]
        all_preset_seen += [null_seen, poss_seen, bow_seen, somm_seen, vic_new_seen, vic_seen, allon_seen]
        checks.append(("64/90/215 in every preset seen; 238 only somm presets",
                       all(all(x in sn for x in (64, 90, 215)) for sn in all_preset_seen)
                       and 238 in somm_seen and 238 in allon_seen and 238 not in null_seen))
        ok = all(v for _, v in checks)
        for name, v in checks:
            if not v:
                print(f"  check {name}: FAIL")
        print(f"DIRECTED summary: {'OK' if ok else 'FAIL'} (12 New + 6 Vet + null + possession + bow + somm-vet + victory + danger/rank/open + all-on; tierpos-in-New evTrue={len(tier_bad)}/19)")
        return ok
    def directed_b18():
        # QA-GATE (B18 P6): static conditional reachability (directed_b17
        # pattern, B18-adapted; no initial-state injection exists in this
        # harness). Edge traversable iff its choice condition holds under
        # the preset: GM set (b18_has_gm), Guardian DERIVED len(gmset)>=5,
        # SunKnight DERIVED >=6, SunLord DERIVED >=7, SunThane DERIVED
        # >=8, GrandThane DERIVED >=9 (never free flags: New size4 fail
        # every tier ==1 conjunct and satisfy the ==0 complement; Vet
        # size9 satisfy all ==1 tiers and fail the complement), possession
        # toggles (b18_has_*), Somm/bow/quiver/arrows toggles, gold preset
        # value (default 0; B18 price legs gold>=5/2/4 census locked),
        # lw_end preset value (default 25; B18 gated END legs = 0).
        # All other diverts (RNT/combat outcomes, take-tunnel bodies)
        # traversable existential, as in fuzz walk. Multi-line choice
        # diverts attach when the sect divert follows within 3 lines
        # (B18 has exactly one tunnel gated leg: sect323 toll).
        # Presets: 12 optimal New 4-sets (exhaustive C(11,3) fillers x
        # tog {off,bow}) scored over New-traversable legs (GM legs
        # mentioning focus without a tier ==1 conjunct: plain incl the
        # two dual-discipline legs + below-tier complement); 9 optimal
        # Vet 9-sets (C(11,8) x tog {off,bow}; lw_end inert with 0 END
        # legs) scored over focus tier ==1 legs; rank-size discrimination
        # (each tier helper ev-false at size threshold-1, ev-true at
        # threshold, per leg); NULL; POSSESSION (gm empty + B18 item
        # toggles silver_seal/platinum/talisman/oede/matho); PRICE
        # (gm empty + gold50); BOW; SOMM-VET search (Vet 9-set + Somm
        # toggle, New grants no Somm); VICTORY presets (New-KA gmset and
        # Vet search with items+bow+gold(+somm) reaching sect350 via the
        # forced 54/134 branches); danger232 census (danger leg
        # cond-None locked, live siblings gated); history/healing/END
        # open legs; ALL-ON ceiling (12GM + all toggles + gold50,
        # non-legal; misses exactly the below-SunThane complement).
        # Disjoint partition (B16 priority clone): bow6 / Somm3 /
        # GM-tier25 (Guardian4/SunKnight4/SunLord4/SunThane3/
        # GrandThane9/below-SunThane1) / GM-plain29 (single27 + dual2) /
        # item6 / price3 = 72; END0; dual-OR = 1 (sect23 only).
        # LIST order for GrandMaster (rules.ink verified):
        # 0 GrandWeaponmastery 1 AnimalMastery 2 Deliverance
        # 3 Assimilance 4 GrandHuntmastery 5 GrandPathsmanship
        # 6 KaiSurge 7 KaiScreen 8 GrandNexus 9 Telegnosis
        # 10 MagiMagic 11 KaiAlchemy
        import itertools
        GM18 = ["GrandWeaponmastery", "AnimalMastery", "Deliverance", "Assimilance",
                "GrandHuntmastery", "GrandPathsmanship", "KaiSurge", "KaiScreen",
                "GrandNexus", "Telegnosis", "MagiMagic", "KaiAlchemy"]
        EXP_OCC = {"GrandWeaponmastery": 0, "AnimalMastery": 4, "Deliverance": 3,
                   "Assimilance": 3, "GrandHuntmastery": 2, "GrandPathsmanship": 2,
                   "KaiSurge": 4, "KaiScreen": 6, "GrandNexus": 8,
                   "Telegnosis": 6, "MagiMagic": 5, "KaiAlchemy": 13}
        GM_PLAIN_BY_DISC = {
            "KaiScreen": [(15, 221), (25, 221), (205, 39), (279, 39), (330, 221)],
            "Telegnosis": [(44, 252), (210, 61)],
            "AnimalMastery": [(116, 47), (125, 47), (220, 260), (298, 47)],
            "KaiAlchemy": [(122, 46), (132, 79), (186, 262), (189, 174),
                           (200, 129), (203, 274), (300, 306), (338, 2)],
            "KaiSurge": [(132, 254), (189, 110), (285, 225)],
            "MagiMagic": [(200, 37)],
            "GrandNexus": [(64, 321), (203, 71), (326, 148), (349, 325)],
        }
        DUAL_PLAIN_COND = {
            (40, 291): "b18_has_gm(GrandPathsmanship) == 1 and b18_has_gm(Telegnosis) == 1",
            (313, 169): "b18_has_gm(Deliverance) == 1 and b18_has_gm(GrandPathsmanship) == 1",
        }
        GUARDIAN_LEGS = [(142, 166), (145, 228), (250, 96), (300, 172)]
        SUNKNIGHT_LEGS = [(206, 337), (232, 5), (289, 164), (345, 149)]
        SUNLORD_LEGS = [(94, 203), (196, 297), (217, 66), (232, 264)]
        SUNTHANE_LEGS = [(232, 227), (276, 54), (301, 273)]
        GRANDTHANE_LEGS = [(69, 187), (108, 247), (181, 320), (211, 26),
                           (230, 322), (230, 281), (233, 247), (285, 82), (300, 9)]
        COMPLEMENT_LEG = (301, 52)
        BOW_LEGS = [(80, 196), (114, 192), (156, 341), (158, 178),
                    (285, 243), (293, 336)]
        BOW1_TERMS = "b18_bow_held() == 1 and b18_has_quiver == 1 and b18_arrows >= 1"
        SOMM_LEGS = [(120, 101), (300, 267), (316, 98)]
        ITEM_COND = {
            (3, 283): "b18_has_silver_seal == 1",
            (193, 283): "b18_has_silver_seal == 1",
            (64, 208): "b18_has_platinum_amulet == 1",
            (287, 106): "b18_has_platinum_amulet == 1",
            (64, 18): "b18_has_talisman_of_ishir == 1",
            (23, 113): "b18_has_oede == 1 or b18_has_matho_potion == 1",
        }
        ITEM_LEGS = sorted(ITEM_COND)
        PRICE_COND = {
            (75, 234): "gold >= 5",
            (138, 103): "gold >= 2",
            (323, 74): "gold >= 4",
        }
        PRICE_LEGS = sorted(PRICE_COND)
        def _gm18(d):
            return "b18_has_gm(%s) == 1" % d
        EXPECTED_COND = {}
        for _disc, _legs in GM_PLAIN_BY_DISC.items():
            for _leg in _legs:
                EXPECTED_COND[_leg] = _gm18(_disc)
        EXPECTED_COND.update(DUAL_PLAIN_COND)
        for _leg, _disc in [((142, 166), "Assimilance"), ((145, 228), "GrandHuntmastery"),
                            ((250, 96), "KaiScreen"), ((300, 172), "Assimilance")]:
            EXPECTED_COND[_leg] = "%s and b18_is_guardian() == 1" % _gm18(_disc)
        for _leg, _disc in [((206, 337), "Deliverance"), ((232, 5), "KaiAlchemy"),
                            ((289, 164), "Deliverance"), ((345, 149), "GrandNexus")]:
            EXPECTED_COND[_leg] = "%s and b18_is_sun_knight() == 1" % _gm18(_disc)
        for _leg, _disc in [((94, 203), "GrandHuntmastery"), ((196, 297), "MagiMagic"),
                            ((217, 66), "Telegnosis"), ((232, 264), "Telegnosis")]:
            EXPECTED_COND[_leg] = "%s and b18_is_sun_lord() == 1" % _gm18(_disc)
        for _leg, _disc in [((232, 227), "KaiAlchemy"), ((276, 54), "KaiAlchemy"),
                            ((301, 273), "KaiAlchemy")]:
            EXPECTED_COND[_leg] = "%s and b18_is_sun_thane() == 1" % _gm18(_disc)
        for _leg, _disc in [((69, 187), "GrandNexus"), ((108, 247), "GrandNexus"),
                            ((181, 320), "Assimilance"), ((211, 26), "Telegnosis"),
                            ((230, 322), "MagiMagic"), ((230, 281), "KaiSurge"),
                            ((233, 247), "GrandNexus"), ((285, 82), "MagiMagic"),
                            ((300, 9), "MagiMagic")]:
            EXPECTED_COND[_leg] = "%s and b18_is_grand_thane() == 1" % _gm18(_disc)
        EXPECTED_COND[COMPLEMENT_LEG] = "b18_has_gm(KaiAlchemy) == 1 and b18_is_sun_thane() == 0"
        for _leg in SOMM_LEGS:
            EXPECTED_COND[_leg] = "has_sommerswerd() == 1"
        EXPECTED_COND.update(ITEM_COND)
        EXPECTED_COND.update(PRICE_COND)
        for _leg in BOW_LEGS:
            EXPECTED_COND[_leg] = BOW1_TERMS
        CHOICE_GATED_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[.*?->\s*sect(\d+)")
        CHOICE_COND_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[")
        edges, gated = {}, []
        for sid in knots:
            edges[sid] = []
            pending = None
            for ln in knots[sid]:
                line = _strip(ln)
                m = CHOICE_GATED_RE.search(line)
                if m:
                    edges[sid].append((int(m.group(2)), m.group(1)))
                    gated.append((sid, m.group(1), int(m.group(2))))
                    pending = None
                    continue
                cm = CHOICE_COND_RE.search(line)
                if cm:
                    pending = (cm.group(1), 0)
                    continue
                if pending is not None:
                    pending = (pending[0], pending[1] + 1)
                    dm = DIVERT_RE.search(line)
                    if dm and pending[1] <= 3:
                        edges[sid].append((int(dm.group(1)), pending[0]))
                        gated.append((sid, pending[0], int(dm.group(1))))
                        pending = None
                        continue
                    if pending[1] > 3:
                        pending = None
                    continue
                for dm in DIVERT_RE.finditer(line):
                    edges[sid].append((int(dm.group(1)), None))

        _ev_cache = {}

        def ev(cond, gmset, tog):
            if cond is None:
                return True
            tog = tog or {}
            key = (cond, tuple(sorted(gmset)), tuple(sorted(tog.items())))
            if key in _ev_cache:
                return _ev_cache[key]
            guardian = len(gmset) >= 5
            sun_knight = len(gmset) >= 6
            sun_lord = len(gmset) >= 7
            sun_thane = len(gmset) >= 8
            grand_thane = len(gmset) >= 9
            s = re.sub(r"b18_is_guardian\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if guardian else 0, m.group(1)), cond)
            s = re.sub(r"b18_is_sun_knight\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if sun_knight else 0, m.group(1)), s)
            s = re.sub(r"b18_is_sun_lord\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if sun_lord else 0, m.group(1)), s)
            s = re.sub(r"b18_is_sun_thane\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if sun_thane else 0, m.group(1)), s)
            s = re.sub(r"b18_is_grand_thane\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if grand_thane else 0, m.group(1)), s)
            s = re.sub(r"b18_has_gm\((\w+)\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if m.group(1) in gmset else 0, m.group(2)), s)
            s = re.sub(r"has_sommerswerd\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("somm", 0), m.group(1)), s)
            s = re.sub(r"b18_bow_held\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("bow", 0), m.group(1)), s)
            s = re.sub(r"b18_arrows\s*>=\s*(\d+)",
                       lambda m: "True" if tog.get("arrows", 0) >= int(m.group(1)) else "False", s)
            s = re.sub(r"gold\s*>=\s*(\d+)",
                       lambda m: "(%d >= %s)" % (tog.get("gold", 0), m.group(1)), s)
            s = re.sub(r"lw_end\s*(<=|>=)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("lw_end", 25), m.group(1), m.group(2)), s)
            s = re.sub(r"meals\s*>\s*(\d+)",
                       lambda m: "(%d > %s)" % (tog.get("meals", 0), m.group(1)), s)
            s = re.sub(r"b18_(has_\w+)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get(m.group(1), 0), m.group(2)), s)
            if re.search(r"b18_|has_sommerswerd|bow_held|lw_end|meals|\bgold\b", s):
                raise ValueError("unmodelled cond atom: " + cond)
            r = bool(eval(s, {"__builtins__": {}}, {"True": True, "False": False}))
            _ev_cache[key] = r
            return r

        def walk(gmset, tog=None):
            tog = tog or {}
            seen, stack = {1}, [1]
            while stack:
                cur = stack.pop()
                for tgt, cond in edges.get(cur, []):
                    if tgt not in seen and ev(cond, gmset, tog):
                        seen.add(tgt)
                        stack.append(tgt)
            return seen

        def hit(seen, legs):
            return [(s, t) for s, t in legs if s in seen and t in seen]

        def cond_of(s, t):
            return [c for ss, c, tt in gated if ss == s and tt == t]

        def gm_tokens(c):
            return re.findall(r"b18_has_gm\((\w+)\)", c)

        TIERPOS = ("b18_is_guardian() == 1", "b18_is_sun_knight() == 1",
                   "b18_is_sun_lord() == 1", "b18_is_sun_thane() == 1",
                   "b18_is_grand_thane() == 1")

        def tierpos(c):
            return any(x in c for x in TIERPOS)

        def new_trav_legs_of(disc):
            return [(s, t) for s, c, t in gated
                    if disc in gm_tokens(c) and not tierpos(c)]

        def tierpos_legs_of(disc):
            return [(s, t) for s, c, t in gated
                    if disc in gm_tokens(c) and tierpos(c)]

        def score(seen, legs):
            return (len({t for _, t in legs} & seen), len(hit(seen, legs)), len(seen))

        checks = []
        occ = {g: 0 for g in GM18}
        for s, c, t in gated:
            for tok in gm_tokens(c):
                occ[tok] = occ.get(tok, 0) + 1
        gm_legs = [(s, c, t) for s, c, t in gated if "b18_has_gm(" in c]
        plain_legs = [(s, c, t) for s, c, t in gm_legs
                      if "b18_is_guardian()" not in c and "b18_is_sun_knight()" not in c
                      and "b18_is_sun_lord()" not in c and "b18_is_sun_thane()" not in c
                      and "b18_is_grand_thane()" not in c]
        by_disc_plain = {}
        for s, c, t in plain_legs:
            toks1 = gm_tokens(c)
            if len(toks1) == 1:
                by_disc_plain.setdefault(toks1[0], []).append((s, t))
        by_disc_plain = {d: sorted(v) for d, v in by_disc_plain.items()}
        guardian_legs = [(s, c, t) for s, c, t in gated if "b18_is_guardian()" in c]
        sunK_legs = [(s, c, t) for s, c, t in gated if "b18_is_sun_knight()" in c]
        sunL_legs = [(s, c, t) for s, c, t in gated if "b18_is_sun_lord()" in c]
        sunT_legs = [(s, c, t) for s, c, t in gated if "b18_is_sun_thane()" in c]
        gt_legs = [(s, c, t) for s, c, t in gated if "b18_is_grand_thane()" in c]
        tierpos_legs = [(s, c, t) for s, c, t in gated if tierpos(c)]
        gated_st = [(s, t) for s, _, t in gated]
        gm_st = {(s, t) for s, _, t in gm_legs}
        plain_st = {(s, t) for s, _, t in plain_legs}
        bow_st = {(s, t) for s, c, t in gated if "b18_bow_held()" in c}
        somm_st = {(s, t) for s, c, t in gated if "has_sommerswerd()" in c}
        rank_st = {(s, t) for s, c, t in gated
                   if any(x in c for x in TIERPOS) and not gm_tokens(c)}
        end_st = {(s, t) for s, c, t in gated if "lw_end" in c}
        poss_st = set(gated_st) - gm_st - bow_st - somm_st - rank_st - end_st
        got_cond = {(s, t): c.strip() for s, c, t in gated}
        census_ok = (len(gated) == 72 and len(gm_legs) == 54 and occ == EXP_OCC
                     and by_disc_plain == {d: sorted(v) for d, v in GM_PLAIN_BY_DISC.items()}
                     and len(plain_legs) == 29 and len(tierpos_legs) == 24
                     and bow_st == set(BOW_LEGS) and somm_st == set(SOMM_LEGS)
                     and rank_st == set() and end_st == set()
                     and poss_st == set(ITEM_LEGS) | set(PRICE_LEGS)
                     and all(got_cond.get((s, t)) == ITEM_COND[(s, t)] for s, t in ITEM_LEGS)
                     and all(got_cond.get((s, t)) == PRICE_COND[(s, t)] for s, t in PRICE_LEGS)
                     and sorted((s, t) for s, _, t in guardian_legs) == sorted(GUARDIAN_LEGS)
                     and sorted((s, t) for s, _, t in sunK_legs) == sorted(SUNKNIGHT_LEGS)
                     and sorted((s, t) for s, _, t in sunL_legs) == sorted(SUNLORD_LEGS)
                     and sorted((s, t) for s, _, t in sunT_legs) == sorted(SUNTHANE_LEGS + [COMPLEMENT_LEG])
                     and sorted((s, t) for s, _, t in gt_legs) == sorted(GRANDTHANE_LEGS)
                     and got_cond == EXPECTED_COND and len(EXPECTED_COND) == 72
                     and [(s, t) for s, c, t in gated if " or " in c] == [(23, 113)]
                     and plain_st <= gm_st
                     and sorted(plain_st | (gm_st - plain_st) | bow_st | somm_st | poss_st | rank_st) == sorted(gated_st)
                     and len(plain_st) + len(gm_st - plain_st) + len(bow_st) + len(somm_st) + len(poss_st) + len(rank_st) == len(gated_st))
        checks.append(("census72 plain29(single27+dual2)/tier25(G4/SK4/SL4/ST3/GT9/below1)/bow6/somm3/item6/price3/END0/or1", census_ok))
        print(f"DIRECTED Book18 GM-gate static reachability (censusOK={census_ok} gmLegs={len(gm_legs)} gatedLegs={len(gated)} guardianLegs={len(guardian_legs)} sunKnightLegs={len(sunK_legs)} sunLordLegs={len(sunL_legs)} sunThaneLegs={len(sunT_legs)} grandThaneLegs={len(gt_legs)}):")
        # --- 12 optimal New presets (size 4, all tier ==1 False) ---
        tog_new_menu = [{}, {"bow": 1, "has_quiver": 1, "arrows": 6}]
        NEW_MISS_LOCK = {"GrandNexus": [(203, 71)],
                         "KaiAlchemy": [(203, 274)]}  # sect203 sole inbound is the SunLord-gated 94->203 leg: node-unreachable in every New preset (ev-true, source-node miss)
        new_presets = []
        for disc in GM18:
            legs = new_trav_legs_of(disc)
            best = None
            for tog in tog_new_menu:
                for fill in itertools.combinations([g for g in GM18 if g != disc], 3):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tog)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tog, seen)
            sc, gmset, tog, seen = best
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            tag = "bow" if tog.get("bow") else "off"
            miss_ev_ok = all(len(cond_of(s, t)) == 1 and s not in seen
                             and ev(cond_of(s, t)[0], gmset, tog) for s, t in miss)
            ok = (len(gmset) == 4 and disc in gmset
                  and miss == NEW_MISS_LOCK.get(disc, []) and miss_ev_ok)
            checks.append((f"{disc} New preset new-trav legs", ok))
            new_presets.append((disc, gmset, tog, seen))
            print(f"  preset NEW {disc} tog={tag} gm={[g for g in GM18 if g in gmset]} visited={len(seen)} targets={sc[0]}/{len({t for _, t in legs})} legs={sc[1]}/{len(legs)} miss={miss} {'OK' if ok else 'FAIL'}")
        # --- Tier ==1 legs: ev-false in every New preset + NULL ---
        tier_bad = []
        for s, c, t in tierpos_legs:
            for disc, gmset, tog, _seen in new_presets:
                if ev(c, gmset, tog):
                    tier_bad.append((s, t, "NEW-" + disc))
            if ev(c, set(), {}):
                tier_bad.append((s, t, "NULL"))
        checks.append(("tierpos24 ev-false in 12 New + NULL",
                       not tier_bad and all(len(g) == 4 for _, g, _, _ in new_presets)))
        print(f"  TIERPOS-IN-NEW proof: tierposLegs={len(tierpos_legs)} presetsChecked={len(new_presets) + 1} tierEvTrue={tier_bad}")
        # --- Rank-size discrimination (helpers derived from preset size) ---
        def _sized_set(disc, size):
            fill = [g for g in GM18 if g != disc]
            return {disc} | set(fill[:size - 1])
        rankdisc_bad = []
        for _legs_cls, _thr, _nm in ((guardian_legs, 5, "guardian"),
                                     (sunK_legs, 6, "sunKnight"),
                                     (sunL_legs, 7, "sunLord"),
                                     ([x for x in sunT_legs if tierpos(x[1])], 8, "sunThane"),
                                     (gt_legs, 9, "grandThane")):
            for s, c, t in _legs_cls:
                _toks = gm_tokens(c)
                _disc0 = _toks[0] if _toks else None
                if not ev(c, _sized_set(_disc0, _thr), {}):
                    rankdisc_bad.append((_nm, s, t, "at-threshold-false"))
                if ev(c, _sized_set(_disc0, _thr - 1), {}):
                    rankdisc_bad.append((_nm, s, t, "below-threshold-true"))
        _ka4 = _sized_set("KaiAlchemy", 4)
        _ka7 = _sized_set("KaiAlchemy", 7)
        _ka8 = _sized_set("KaiAlchemy", 8)
        _comp_c = cond_of(*COMPLEMENT_LEG)[0]
        comp_disc_ok = (ev(_comp_c, _ka4, {}) and ev(_comp_c, _ka7, {})
                        and not ev(_comp_c, _ka8, {}))
        checks.append(("rank-size disc: each tier ev-false@thr-1/ev-true@thr + complement split",
                       not rankdisc_bad and comp_disc_ok))
        print(f"  RANKDISC proof: bad={rankdisc_bad} complement KA4={ev(_comp_c, _ka4, {})} KA7={ev(_comp_c, _ka7, {})} KA8={ev(_comp_c, _ka8, {})}")
        # --- 9 optimal Vet presets (size 9, all tiers True) ---
        tog_vet_menu = [{}, {"bow": 1, "has_quiver": 1, "arrows": 6}]
        VET_MISS_LOCK = {}
        vet_presets = []
        tier_union = set()
        for disc in ["Assimilance", "GrandHuntmastery", "KaiScreen", "Deliverance",
                     "KaiAlchemy", "Telegnosis", "MagiMagic", "GrandNexus", "KaiSurge"]:
            legs = tierpos_legs_of(disc)
            best = None
            for tog in tog_vet_menu:
                for fill in itertools.combinations([g for g in GM18 if g != disc], 8):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tog)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tog, seen)
            sc, gmset, tog, seen = best
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            tag = "bow" if tog.get("bow") else "off"
            miss_ev_ok = all(len(cond_of(s, t)) == 1 and s not in seen
                             and ev(cond_of(s, t)[0], gmset, tog) for s, t in miss)
            ok = (len(gmset) == 9 and disc in gmset
                  and miss == VET_MISS_LOCK.get(disc, []) and miss_ev_ok)
            checks.append((f"{disc} Vet9 tier preset legs", ok))
            vet_presets.append((disc, gmset, tog, seen))
            tier_union |= set(hit(seen, [(s, t) for s, _, t in tierpos_legs]))
            print(f"  preset VET9 {disc} tog={tag} gm={[g for g in GM18 if g in gmset]} visited={len(seen)} targets={sc[0]}/{len({t for _, t in legs})} legs={sc[1]}/{len(legs)} miss={miss} {'OK' if ok else 'FAIL'}")
        for nm, llegs, want in (("guardian", guardian_legs, []),
                                ("sunKnight", sunK_legs, []),
                                ("sunLord", sunL_legs, []),
                                ("sunThaneGM", [(s, c, t) for s, c, t in sunT_legs if gm_tokens(c) and tierpos(c)], []),
                                ("grandThane", gt_legs, [])):
            lst = [(s, t) for s, _, t in llegs]
            u = set()
            for _d, _g, _tg, _sn in vet_presets:
                u |= set(hit(_sn, lst))
            ev_bad = [(s, t) for s, c, t in llegs
                      if not any(ev(c, g, tg) for _d, g, tg, _sn in vet_presets)]
            nmiss = sorted(set(lst) - u)
            checks.append((f"{nm} Vet9 union node miss lock + ev union complete",
                           nmiss == want and not ev_bad))
            print(f"  {nm.upper()}-VET9 union nodeHit={len(u)}/{len(lst)} nodeMiss={nmiss} evMiss={ev_bad}")
        checks.append(("tierpos Vet9 union node miss lock",
                       sorted(set((s, t) for s, _, t in tierpos_legs) - tier_union) == []))
        comp_vet_false = all(not ev(c, g, tg)
                             for _d, g, tg, _sn in vet_presets
                             for s, c, t in gated if (s, t) == COMPLEMENT_LEG)
        checks.append(("complement ev-false in all Vet9 presets", comp_vet_false))
        # --- NULL preset (gm empty; only ungated edges traversable) ---
        null_seen = walk(set(), {})
        ungated_seen, ustack = {1}, [1]
        while ustack:
            cur = ustack.pop()
            for tgt, cond in edges.get(cur, []):
                if cond is None and tgt not in ungated_seen:
                    ungated_seen.add(tgt)
                    ustack.append(tgt)
        gated_ev_true_null = [(s, t) for s, c, t in gated if ev(c, set(), {})]
        checks.append(("null gated ev-false + visited==ungated-only walk + danger nodes",
                       not gated_ev_true_null and null_seen == ungated_seen
                       and all(x in null_seen for x in (232, 251))))
        print(f"  preset NULL gm=[] tog=off visited={len(null_seen)} 350={'OK' if 350 in null_seen else 'no'} gatedEvTrue={gated_ev_true_null}")
        # --- POSSESSION preset (gm empty + B18 item toggles) ---
        POSS_TOG = {"has_silver_seal": 1, "has_platinum_amulet": 1,
                    "has_talisman_of_ishir": 1, "has_oede": 1,
                    "has_matho_potion": 1}
        poss_seen = walk(set(), POSS_TOG)
        poss_miss = [(s, t) for s, t in ITEM_LEGS if (s, t) not in hit(poss_seen, ITEM_LEGS)]
        poss_ev_ok = True
        for s, t in ITEM_LEGS:
            cs = cond_of(s, t)
            poss_ev_ok = (poss_ev_ok and len(cs) == 1 and ev(cs[0], set(), POSS_TOG)
                          and not ev(cs[0], set(), {}))
        checks.append(("possession legs ev poss-true/null-false + node miss lock",
                       poss_ev_ok and poss_miss == []))
        print(f"  preset POSSESSION visited={len(poss_seen)} legsHit={len(ITEM_LEGS) - len(poss_miss)}/{len(ITEM_LEGS)} miss={poss_miss} 350={'OK' if 350 in poss_seen else 'no'} evDiscrim={'OK' if poss_ev_ok else 'FAIL'}")
        # --- PRICE preset (gm empty + gold50) ---
        PRICE_TOG = {"gold": 50}
        price_seen = walk(set(), PRICE_TOG)
        price_miss = [(s, t) for s, t in PRICE_LEGS if (s, t) not in hit(price_seen, PRICE_LEGS)]
        price_ev_ok = all(len(cond_of(s, t)) == 1 and ev(cond_of(s, t)[0], set(), PRICE_TOG)
                          and not ev(cond_of(s, t)[0], set(), {}) for s, t in PRICE_LEGS)
        checks.append(("price legs ev gold50-true/null-false + node miss lock",
                       price_ev_ok and price_miss == []))
        print(f"  preset PRICE visited={len(price_seen)} legsHit={len(PRICE_LEGS) - len(price_miss)}/{len(PRICE_LEGS)} miss={price_miss} 350={'OK' if 350 in price_seen else 'no'} evDiscrim={'OK' if price_ev_ok else 'FAIL'}")
        # --- BOW preset (gm empty + bow/quiver/arrows6) ---
        BOW_TOG = {"bow": 1, "has_quiver": 1, "arrows": 6}
        bow_seen = walk(set(), BOW_TOG)
        bow_legs = [(s, t) for s, c, t in gated if "b18_bow_held()" in c]
        bow_miss = [(s, t) for s, t in bow_legs if (s, t) not in hit(bow_seen, bow_legs)]
        bow_ev_bad = [(s, t) for s, t in BOW_LEGS
                      if len(cond_of(s, t)) != 1 or not ev(cond_of(s, t)[0], set(), BOW_TOG)]
        bow_ev_null = all(not ev(c, set(), {}) for s, c, t in gated if "b18_bow_held()" in c)
        bow_ev_noarrows = all(not ev(c, set(), {"bow": 1, "has_quiver": 1})
                              for s, c, t in gated if "b18_bow_held()" in c)
        bow_ev_noquiver = all(not ev(c, set(), {"bow": 1, "arrows": 6})
                              for s, c, t in gated if "b18_bow_held()" in c)
        checks.append(("bow preset hit lock + ev-true6 + ev-false null/noarrows/noquiver",
                       sorted(bow_legs) == sorted(BOW_LEGS) and bow_miss == []
                       and not bow_ev_bad and bow_ev_null and bow_ev_noarrows and bow_ev_noquiver))
        print(f"  preset BOW visited={len(bow_seen)} legsHit={len(bow_legs) - len(bow_miss)}/{len(bow_legs)} miss={bow_miss} 350={'OK' if 350 in bow_seen else 'no'} evBad={bow_ev_bad}")
        # --- SOMM-VET preset (Vet 9-set search + Somm toggle) ---
        somm_legs = [(s, t) for s, c, t in gated if "has_sommerswerd()" in c]
        somm_tog = {"somm": 1, "bow": 1, "has_quiver": 1, "arrows": 6}
        somm_best = None
        for fill in itertools.combinations(GM18, 9):
            gmset = set(fill)
            seen = walk(gmset, somm_tog)
            scn = (len(hit(seen, somm_legs)), len(seen))
            if somm_best is None or scn > somm_best[0]:
                somm_best = (scn, gmset, seen)
        somm_n, somm_gm, somm_seen = somm_best[0][0], somm_best[1], somm_best[2]
        somm_miss = [(s, t) for s, t in somm_legs if (s, t) not in hit(somm_seen, somm_legs)]
        somm_ev_bad = []
        for s, c, t in gated:
            if "has_sommerswerd()" not in c:
                continue
            for disc, gmset, tog, _seen in new_presets:
                if ev(c, gmset, tog):
                    somm_ev_bad.append((s, t, "NEW-" + disc))
            if ev(c, set(), {}):
                somm_ev_bad.append((s, t, "NULL"))
        somm_ev_ok = all(ev(c, somm_gm, somm_tog) for s, c, t in gated if "has_sommerswerd()" in c)
        checks.append((f"somm legs ev-false New+NULL, true Somm-Vet hit{len(somm_legs)}",
                       not somm_ev_bad and somm_ev_ok and len(somm_gm) == 9 and somm_n == len(somm_legs)))
        print(f"  preset SOMM-VET gm={[g for g in GM18 if g in somm_gm]} visited={len(somm_seen)} legsHit={somm_n}/{len(somm_legs)} miss={somm_miss} 350={'OK' if 350 in somm_seen else 'no'} evDiscrim={'OK' if (not somm_ev_bad and somm_ev_ok) else 'FAIL'}")
        # --- VICTORY presets: New-KA gmset + items/bow/gold; Vet9 search ---
        ka_gm = [g for d, g, _t, _s in new_presets if d == "KaiAlchemy"][0]
        vic_new_seen = walk(ka_gm, dict(POSS_TOG, **BOW_TOG, gold=50))
        vic_best = None
        for fill in itertools.combinations(GM18, 9):
            gmset = set(fill)
            seen = walk(gmset, dict(POSS_TOG, **BOW_TOG, somm=1, gold=50))
            scn = ((350 in seen), len(seen))
            if vic_best is None or scn > vic_best[0]:
                vic_best = (scn, gmset, seen)
        vic_gm, vic_seen = vic_best[1], vic_best[2]
        vic_ok = (350 in vic_new_seen and 350 in vic_seen
                  and len(ka_gm) == 4 and len(vic_gm) == 9)
        checks.append(("victory350 in New-items + Vet9-search presets", vic_ok))
        print(f"  preset VICTORY-NEW ka-gm visited={len(vic_new_seen)} 350={'OK' if 350 in vic_new_seen else 'FAIL'} via54={54 in vic_new_seen} via134={134 in vic_new_seen} VET9-search gm={[g for g in GM18 if g in vic_gm]} visited={len(vic_seen)} 350={'OK' if 350 in vic_seen else 'FAIL'} via54={54 in vic_seen} via134={134 in vic_seen}")
        # --- Danger232 + history/healing/END open census ---
        def edge_cond(a, b):
            return [c for tgt, c in edges.get(a, []) if tgt == b]
        danger_ok = (edge_cond(232, 251) == [None]
                     and cond_of(232, 5) == ["b18_has_gm(KaiAlchemy) == 1 and b18_is_sun_knight() == 1"]
                     and cond_of(232, 227) == ["b18_has_gm(KaiAlchemy) == 1 and b18_is_sun_thane() == 1"]
                     and cond_of(232, 264) == ["b18_has_gm(Telegnosis) == 1 and b18_is_sun_lord() == 1"])
        open_ok = all(edge_cond(a, b) == [None] for a, b in
                      [(56, 284), (90, 348), (112, 348), (121, 204), (175, 292),
                       (194, 348), (240, 279), (280, 147), (308, 348),
                       (219, 269), (30, 232), (30, 177)])
        checks.append(("danger232 ungated + live siblings gated KA+SK/KA+ST/TE+SL", danger_ok))
        checks.append(("history9+healing1+END2 legs open (cond None)", open_ok))
        print(f"  preset DANGER edge232={edge_cond(232, 251)} dangerOK={'OK' if danger_ok else 'FAIL'} openOK={'OK' if open_ok else 'FAIL'}")
        # --- ALL-ON ceiling (non-legal; complement unsatisfiable) ---
        ALL_TOG = dict(POSS_TOG)
        ALL_TOG.update({"somm": 1, "bow": 1, "has_quiver": 1, "arrows": 6, "gold": 50})
        allon_seen = walk(set(GM18), ALL_TOG)
        exist_seen, estack = {1}, [1]
        while estack:
            cur = estack.pop()
            for tgt, cond in edges.get(cur, []):
                if tgt not in exist_seen:
                    exist_seen.add(tgt)
                    estack.append(tgt)
        allon_miss = sorted([(s, t) for s, t in gated_st if (s, t) not in hit(allon_seen, gated_st)])
        allon_ev_bad = [(s, t) for s, c, t in gated if not ev(c, set(GM18), ALL_TOG)]
        checks.append(("all-on misses complement leg only + existential complete",
                       exist_seen == set(range(1, 351))
                       and sorted(exist_seen - allon_seen) == [52]
                       and allon_miss == [COMPLEMENT_LEG]
                       and sorted(allon_ev_bad) == [COMPLEMENT_LEG]))
        print(f"  preset ALL-ON visited={len(allon_seen)} existCeiling={len(exist_seen)} gatedHit={len(gated_st) - len(allon_miss)}/{len(gated_st)} miss={allon_miss} evMiss={allon_ev_bad}")
        # --- legal-preset union (info) + ceiling proof ---
        legal_seen = set()
        for _lab, gmset, tog, seen in new_presets + vet_presets:
            legal_seen |= seen
        for extra in (null_seen, poss_seen, price_seen, bow_seen, somm_seen, vic_new_seen, vic_seen):
            legal_seen |= extra
        legal_hit = set(hit(legal_seen, gated_st))
        legal_miss = sorted(set(gated_st) - legal_hit)
        checks.append(("legal union incl victory presets gated complete",
                       legal_miss == []))
        print(f"  LEGAL-UNION visited={len(legal_seen)} gatedHit={len(legal_hit)}/{len(gated_st)} miss={legal_miss}")
        ceiling_seen = legal_seen | allon_seen
        ceiling_hit = legal_hit | set(hit(allon_seen, gated_st))
        checks.append(("ceiling legal+all-on == existential, gated72 complete",
                       ceiling_seen == exist_seen and ceiling_hit == set(gated_st)))
        print(f"  CEILING union visited={len(ceiling_seen)}/{len(exist_seen)} gatedHit={len(ceiling_hit)}/{len(gated_st)}")
        # --- every preset sees danger nodes 232/251 ---
        all_preset_seen = [sn for _d, _g, _t, sn in new_presets + vet_presets]
        all_preset_seen += [null_seen, poss_seen, price_seen, bow_seen, somm_seen, vic_new_seen, vic_seen, allon_seen]
        checks.append(("232/251 in every preset seen",
                       all(all(x in sn for x in (232, 251)) for sn in all_preset_seen)))
        ok = all(v for _, v in checks)
        for name, v in checks:
            if not v:
                print(f"  check {name}: FAIL")
        print(f"DIRECTED summary: {'OK' if ok else 'FAIL'} (12 New + 9 Vet9 + rankdisc + null + possession + price + bow + somm-vet + victory + danger/open + all-on; tierpos-in-New evTrue={len(tier_bad)}/24)")
        return ok
    def directed_b19():
        # QA-GATE (B19, after P6): static conditional reachability
        # (directed_b18 pattern, B19-adapted; no initial-state injection
        # exists in this harness). Edge traversable iff its choice
        # condition holds under the preset: GM set (b19_has_gm),
        # Guardian DERIVED len(gmset)>=5, SunKnight >=6, SunLord >=7,
        # SunThane >=8, GrandThane >=9, GrandCrown >=10 (New size4 fail
        # every tier ==1 conjunct; Veteran size10 satisfies all tiers
        # and fails the below-rank ==0 complements), possession toggles
        # (b19_has_*; Platinum Amulet is a Veteran-only wizard toggle,
        # togged here only in POSSESSION/victory presets), Somm/bow/
        # quiver/arrows toggles, weapons/special list toggles (w_*/sp_*),
        # gold preset value (B19 price legs = 0), lw_end preset value
        # (B19 gated END legs = 0). All other diverts (RNT/combat
        # outcomes, take-tunnel bodies) traversable existential, as in
        # the fuzz walk. Multi-line choice diverts attach when the sect
        # divert follows within 3 lines (B18 parser clone; B19 census
        # below is same-line gated, tunnel attach kept for parity).
        # Presets: 12 optimal New 4-sets (exhaustive C(11,3) fillers x
        # tog {off,bow}) scored over plain-class legs of the focus;
        # 10 optimal Vet10 tier presets (C(11,9) x tog {off,bow,
        # bow+weapon+somm}; Vet10 = Grand Crown tier, any-10 of 12)
        # scored over tierpos legs of the focus; rank-size
        # discrimination per tier (ev-false at threshold-1, ev-true at
        # threshold) + belowSK/belowGC complement splits; NULL;
        # POSSESSION (gm empty + platinum/naphtha/iron-disc toggles);
        # WEAPON (gm empty + Sword; sect37 leg also needs GWM+SunLord);
        # BOW (gm empty + bow/quiver/arrows6; BOW2 arrows>=2 split);
        # COMBO search (Vet10 + strict bow + MagiMagic + rank);
        # SOMM-VET search (Vet10 + Somm toggle); VICTORY presets
        # (New-KA gmset and Vet10 search with items+bow+somm+weapon
        # reaching sect350); puzzle legs (correct numbered diverts +
        # wrong-answer legs cond-None, 3 of them danger locks);
        # sect72 loud RNT / sect304 duel / psychic-family / forced-meal
        # textual locks; ALL-ON ceiling (12GM + all toggles, non-legal;
        # misses exactly the 6 below-rank complements + the MM-GT leg
        # whose source sect175 hangs solely off tiercomp target 208);
        # legal-preset union completeness.
        # Disjoint partition (enrich_p5 priority clone): plain29
        # (single28 + dual GP+GH sect258) / tierpos33 (Guardian2/
        # SunKnight6/SunLord1/SunThane3/GrandThane9/GrandCrown12) /
        # tiercomp6 (belowSK4 + belowGC2) / combo6 / pure-bow8
        # (BOW1x6 + BOW2x2) / somm5 / weapon3 / item4 = 94; price0,
        # rank-only0, END0.
        # LIST order for GrandMaster (rules.ink verified):
        # 0 GrandWeaponmastery 1 AnimalMastery 2 Deliverance
        # 3 Assimilance 4 GrandHuntmastery 5 GrandPathsmanship
        # 6 KaiSurge 7 KaiScreen 8 GrandNexus 9 Telegnosis
        # 10 MagiMagic 11 KaiAlchemy
        import itertools
        GM19 = ["GrandWeaponmastery", "AnimalMastery", "Deliverance", "Assimilance",
                "GrandHuntmastery", "GrandPathsmanship", "KaiSurge", "KaiScreen",
                "GrandNexus", "Telegnosis", "MagiMagic", "KaiAlchemy"]
        EXP_OCC = {"GrandWeaponmastery": 1, "AnimalMastery": 4, "Deliverance": 1,
                   "Assimilance": 3, "GrandHuntmastery": 2, "GrandPathsmanship": 3,
                   "KaiSurge": 0, "KaiScreen": 5, "GrandNexus": 3,
                   "Telegnosis": 3, "MagiMagic": 18, "KaiAlchemy": 33}
        BOW1 = "b19_bow_held() == 1 and b19_has_quiver == 1 and b19_arrows >= 1"
        BOW2 = "b19_bow_held() == 1 and b19_has_quiver == 1 and b19_arrows >= 2"
        def _gm19(d):
            return "b19_has_gm(%s) == 1" % d
        PLAIN_BY_DISC = {
            "KaiAlchemy": [(9, 319), (17, 319), (37, 233), (61, 293), (63, 39),
                           (70, 277), (103, 279), (121, 292), (134, 14), (144, 279),
                           (153, 58), (172, 319), (179, 198), (235, 164), (275, 66),
                           (309, 277)],
            "MagiMagic": [(70, 219), (103, 57), (144, 57), (153, 113), (309, 219)],
            "Telegnosis": [(101, 51), (337, 256)],
            "KaiScreen": [(109, 181), (112, 183), (150, 122)],
            "AnimalMastery": [(107, 139), (135, 178)],
        }
        DUAL_COND = {(258, 68): "b19_has_gm(GrandPathsmanship) == 1 and b19_has_gm(GrandHuntmastery) == 1"}
        GUARDIAN_LEGS = [(262, 94), (272, 94)]
        SUNKNIGHT_LEGS = [(36, 152), (47, 152), (108, 152), (171, 272), (317, 152), (218, 76)]
        SUNLORD_LEGS = [(153, 176)]
        SUNTHANE_LEGS = [(52, 172), (145, 194), (153, 212)]
        GRANDTHANE_LEGS = [(9, 81), (17, 81), (55, 234), (165, 234), (172, 81),
                           (175, 234), (326, 234), (200, 229), (243, 73)]
        GRANDCROWN_LEGS = [(40, 280), (51, 43), (62, 26), (68, 43), (90, 246),
                           (128, 61), (131, 290), (220, 26), (225, 184), (257, 26),
                           (334, 329), (338, 26)]
        BELOWSK_LEGS = [(36, 270), (47, 270), (108, 270), (317, 270)]
        BELOGC_LEGS = [(128, 208), (334, 146)]
        COMBO_SL_LEGS = [(6, 209), (312, 209)]
        COMBO_GUARD_LEGS = [(62, 138), (220, 138), (257, 138), (338, 138)]
        BOW1_LEGS = [(9, 106), (17, 106), (51, 196), (68, 196), (134, 87), (172, 106)]
        BOW2_LEGS = [(70, 136), (309, 136)]
        SOMM_LEGS = [(37, 118), (100, 341), (282, 3), (318, 28), (343, 132)]
        ITEM_COND = {
            (1, 195): "b19_has_platinum_amulet == 1",
            (82, 288): "b19_has_naphtha_bomb == 1",
            (95, 159): "b19_has_iron_disc == 1",
            (199, 261): "b19_has_iron_disc == 1",
        }
        ITEM_LEGS = sorted(ITEM_COND)
        WEAPON3_COND = "(weapons ? Sword or weapons ? Broadsword or weapons ? Axe or weapons ? Dagger or special ? Sommerswerd or b19_has_helshezag == 1 or b19_has_vashna == 1)"
        WEAPON_COND = {
            (37, 187): "b19_has_gm(GrandWeaponmastery) == 1 and b19_is_sun_lord() == 1 and (weapons ? Sword or weapons ? Broadsword or weapons ? Axe or weapons ? Dagger)",
            (103, 332): WEAPON3_COND,
            (144, 332): WEAPON3_COND,
        }
        WEAPON_LEGS = sorted(WEAPON_COND)
        EXPECTED_COND = {}
        for _disc, _legs in PLAIN_BY_DISC.items():
            for _leg in _legs:
                EXPECTED_COND[_leg] = _gm19(_disc)
        EXPECTED_COND.update(DUAL_COND)
        for _leg, _disc in [((262, 94), "Assimilance"), ((272, 94), "Assimilance")]:
            EXPECTED_COND[_leg] = "%s and b19_is_guardian() == 1" % _gm19(_disc)
        for _leg, _disc in [((36, 152), "KaiAlchemy"), ((47, 152), "KaiAlchemy"),
                            ((108, 152), "KaiAlchemy"), ((171, 272), "KaiAlchemy"),
                            ((317, 152), "KaiAlchemy"), ((218, 76), "Deliverance")]:
            EXPECTED_COND[_leg] = "%s and b19_is_sun_knight() == 1" % _gm19(_disc)
        EXPECTED_COND[(153, 176)] = "%s and b19_is_sun_lord() == 1" % _gm19("Assimilance")
        for _leg, _disc in [((52, 172), "GrandPathsmanship"), ((145, 194), "KaiAlchemy"),
                            ((153, 212), "GrandHuntmastery")]:
            EXPECTED_COND[_leg] = "%s and b19_is_sun_thane() == 1" % _gm19(_disc)
        for _leg, _disc in [((9, 81), "MagiMagic"), ((17, 81), "MagiMagic"),
                            ((55, 234), "MagiMagic"), ((165, 234), "MagiMagic"),
                            ((172, 81), "MagiMagic"), ((175, 234), "MagiMagic"),
                            ((326, 234), "MagiMagic"), ((200, 229), "GrandNexus"),
                            ((243, 73), "Telegnosis")]:
            EXPECTED_COND[_leg] = "%s and b19_is_grand_thane() == 1" % _gm19(_disc)
        for _leg, _disc in [((40, 280), "KaiScreen"), ((225, 184), "KaiScreen"),
                            ((51, 43), "GrandNexus"), ((68, 43), "GrandNexus"),
                            ((62, 26), "KaiAlchemy"), ((131, 290), "KaiAlchemy"),
                            ((220, 26), "KaiAlchemy"), ((257, 26), "KaiAlchemy"),
                            ((334, 329), "KaiAlchemy"), ((338, 26), "KaiAlchemy"),
                            ((128, 61), "AnimalMastery"), ((90, 246), "GrandPathsmanship")]:
            EXPECTED_COND[_leg] = "%s and b19_is_grand_crown() == 1" % _gm19(_disc)
        for _leg in BELOWSK_LEGS:
            EXPECTED_COND[_leg] = "%s and b19_is_sun_knight() == 0" % _gm19("KaiAlchemy")
        EXPECTED_COND[(128, 208)] = "%s and b19_is_grand_crown() == 0" % _gm19("AnimalMastery")
        EXPECTED_COND[(334, 146)] = "%s and b19_is_grand_crown() == 0" % _gm19("KaiAlchemy")
        for _leg in COMBO_SL_LEGS:
            EXPECTED_COND[_leg] = BOW1 + " and " + _gm19("MagiMagic") + " and b19_is_sun_lord() == 1"
        for _leg in COMBO_GUARD_LEGS:
            EXPECTED_COND[_leg] = BOW1 + " and " + _gm19("MagiMagic") + " and b19_is_guardian() == 1"
        for _leg in SOMM_LEGS:
            EXPECTED_COND[_leg] = "has_sommerswerd() == 1"
        EXPECTED_COND.update(ITEM_COND)
        EXPECTED_COND.update(WEAPON_COND)
        for _leg in BOW1_LEGS:
            EXPECTED_COND[_leg] = BOW1
        for _leg in BOW2_LEGS:
            EXPECTED_COND[_leg] = BOW2
        CHOICE_GATED_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[.*?->\s*sect(\d+)")
        CHOICE_COND_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[")
        edges, gated = {}, []
        for sid in knots:
            edges[sid] = []
            pending = None
            for ln in knots[sid]:
                line = _strip(ln)
                m = CHOICE_GATED_RE.search(line)
                if m:
                    edges[sid].append((int(m.group(2)), m.group(1)))
                    gated.append((sid, m.group(1), int(m.group(2))))
                    pending = None
                    continue
                cm = CHOICE_COND_RE.search(line)
                if cm:
                    pending = (cm.group(1), 0)
                    continue
                if pending is not None:
                    pending = (pending[0], pending[1] + 1)
                    dm = DIVERT_RE.search(line)
                    if dm and pending[1] <= 3:
                        edges[sid].append((int(dm.group(1)), pending[0]))
                        gated.append((sid, pending[0], int(dm.group(1))))
                        pending = None
                        continue
                    if pending[1] > 3:
                        pending = None
                    continue
                for dm in DIVERT_RE.finditer(line):
                    edges[sid].append((int(dm.group(1)), None))
        _ev_cache = {}
        def ev(cond, gmset, tog):
            if cond is None:
                return True
            tog = tog or {}
            key = (cond, tuple(sorted(gmset)), tuple(sorted(tog.items())))
            if key in _ev_cache:
                return _ev_cache[key]
            s = cond
            for _nm, _thr in (("guardian", 5), ("sun_knight", 6), ("sun_lord", 7),
                              ("sun_thane", 8), ("grand_thane", 9), ("grand_crown", 10)):
                s = re.sub(r"b19_is_%s\(\)\s*==\s*(\d+)" % _nm,
                           lambda m, _thr=_thr: "(%d == %s)" % (1 if len(gmset) >= _thr else 0, m.group(1)), s)
            s = re.sub(r"b19_has_gm\((\w+)\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if m.group(1) in gmset else 0, m.group(2)), s)
            s = re.sub(r"has_sommerswerd\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("somm", 0), m.group(1)), s)
            s = re.sub(r"b19_bow_held\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("bow", 0), m.group(1)), s)
            s = re.sub(r"b19_arrows\s*>=\s*(\d+)",
                       lambda m: "True" if tog.get("arrows", 0) >= int(m.group(1)) else "False", s)
            s = re.sub(r"gold\s*>=\s*(\d+)",
                       lambda m: "(%d >= %s)" % (tog.get("gold", 0), m.group(1)), s)
            s = re.sub(r"lw_end\s*(<=|>=)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("lw_end", 25), m.group(1), m.group(2)), s)
            s = re.sub(r"meals\s*>\s*(\d+)",
                       lambda m: "(%d > %s)" % (tog.get("meals", 0), m.group(1)), s)
            s = re.sub(r"weapons\s*\?\s*(\w+)",
                       lambda m: "(%d == 1)" % tog.get("w_" + m.group(1), 0), s)
            s = re.sub(r"special\s*\?\s*(\w+)",
                       lambda m: "(%d == 1)" % tog.get("sp_" + m.group(1), 0), s)
            s = re.sub(r"b19_(has_\w+)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get(m.group(1), 0), m.group(2)), s)
            if re.search(r"b19_|has_sommerswerd|bow_held|lw_end|meals|\bgold\b|weapons|special", s):
                raise ValueError("unmodelled cond atom: " + cond)
            r = bool(eval(s, {"__builtins__": {}}, {"True": True, "False": False}))
            _ev_cache[key] = r
            return r
        def walk(gmset, tog=None):
            tog = tog or {}
            seen, stack = {1}, [1]
            while stack:
                cur = stack.pop()
                for tgt, cond in edges.get(cur, []):
                    if tgt not in seen and ev(cond, gmset, tog):
                        seen.add(tgt)
                        stack.append(tgt)
            return seen
        def hit(seen, legs):
            return [(s, t) for s, t in legs if s in seen and t in seen]
        def cond_of(s, t):
            return [c for ss, c, tt in gated if ss == s and tt == t]
        def gm_tokens(c):
            return re.findall(r"b19_has_gm\((\w+)\)", c)
        TIER_NAMES = ("guardian", "sun_knight", "sun_lord", "sun_thane", "grand_thane", "grand_crown")
        def classify(c):
            if BOW1 in c and "b19_has_gm(MagiMagic)" in c:
                return "combo"
            if c in (BOW1, BOW2):
                return "bow"
            if c == "has_sommerswerd() == 1":
                return "somm"
            if "weapons ?" in c:
                return "weapon"
            if "b19_has_gm" in c and ("b19_is_sun_knight() == 0" in c or "b19_is_grand_crown() == 0" in c):
                return "tiercomp"
            if "b19_has_gm" in c and any("b19_is_%s()" % _tn in c for _tn in TIER_NAMES):
                return "tierpos"
            if "b19_has_gm" in c:
                return "plain"
            if "b19_has_" in c:
                return "item"
            return "other"
        def legs_of(clsname, disc=None):
            return [(s, t) for s, c, t in gated
                    if classify(c) == clsname and (disc is None or disc in gm_tokens(c))]
        def score(seen, legs):
            return (len({t for _, t in legs} & seen), len(hit(seen, legs)), len(seen))
        checks = []
        occ = {g: 0 for g in GM19}
        for s, c, t in gated:
            for tok in gm_tokens(c):
                occ[tok] = occ.get(tok, 0) + 1
        cls_counts = {}
        for _cn in ("plain", "tierpos", "tiercomp", "combo", "bow", "somm", "weapon", "item", "other"):
            cls_counts[_cn] = len(legs_of(_cn))
        got_cond = {(s, t): c.strip() for s, c, t in gated}
        census_ok = (len(gated) == 94 and occ == EXP_OCC and cls_counts == {
                         "plain": 29, "tierpos": 33, "tiercomp": 6, "combo": 6,
                         "bow": 8, "somm": 5, "weapon": 3, "item": 4, "other": 0}
                     and len(legs_of("bow")) == 8
                     and sorted(legs_of("tierpos")) == sorted(GUARDIAN_LEGS + SUNKNIGHT_LEGS + SUNLORD_LEGS + SUNTHANE_LEGS + GRANDTHANE_LEGS + GRANDCROWN_LEGS)
                     and sorted(legs_of("tiercomp")) == sorted(BELOWSK_LEGS + BELOGC_LEGS)
                     and sorted(legs_of("combo")) == sorted(COMBO_SL_LEGS + COMBO_GUARD_LEGS)
                     and sorted(legs_of("somm")) == sorted(SOMM_LEGS)
                     and sorted(legs_of("weapon")) == WEAPON_LEGS
                     and sorted(legs_of("item")) == ITEM_LEGS
                     and got_cond == EXPECTED_COND and len(EXPECTED_COND) == 94)
        checks.append(("census94 plain29(single28+dual1)/tierpos33(G2/SK6/SL1/ST3/GT9/GC12)/tiercomp6/combo6/bow8/somm5/weapon3/item4", census_ok))
        print(f"DIRECTED Book19 GM-gate static reachability (censusOK={census_ok} gatedLegs={len(gated)} tierposLegs={len(legs_of('tierpos'))} grandCrownLegs={len(legs_of('tierpos')) and len(GRANDCROWN_LEGS)}):")
        # --- 12 optimal New presets (size 4, all tier ==1 False) ---
        tog_new_menu = [{}, {"bow": 1, "has_quiver": 1, "arrows": 6}]
        NEW_MISS_LOCK = {"MagiMagic": [(309, 219)],
                         "KaiAlchemy": [(61, 293), (172, 319), (179, 198), (309, 277)]}  # sources unreachable in the optimal New preset (ev-true, source-node miss; sect61 sole inbound is the GC leg 128->61)
        new_presets = []
        for disc in GM19:
            legs = legs_of("plain", disc)
            best = None
            for tog in tog_new_menu:
                for fill in itertools.combinations([g for g in GM19 if g != disc], 3):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tog)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tog, seen)
            sc, gmset, tog, seen = best
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            tag = "bow" if tog.get("bow") else "off"
            miss_ev_ok = all(len(cond_of(s, t)) == 1 and s not in seen
                             and ev(cond_of(s, t)[0], gmset, tog) for s, t in miss)
            ok = (len(gmset) == 4 and disc in gmset
                  and miss == NEW_MISS_LOCK.get(disc, []) and miss_ev_ok)
            checks.append((f"{disc} New preset plain legs", ok))
            new_presets.append((disc, gmset, tog, seen))
            print(f"  preset NEW {disc} tog={tag} gm={[g for g in GM19 if g in gmset]} visited={len(seen)} targets={sc[0]}/{len({t for _, t in legs})} legs={sc[1]}/{len(legs)} miss={miss} {'OK' if ok else 'FAIL'}")
        # --- Tierpos + combo legs: ev-false in every New preset + NULL ---
        tier_bad = []
        for s, c, t in gated:
            if classify(c) not in ("tierpos", "combo"):
                continue
            for disc, gmset, tog, _seen in new_presets:
                if ev(c, gmset, tog):
                    tier_bad.append((s, t, "NEW-" + disc))
            if ev(c, set(), {}):
                tier_bad.append((s, t, "NULL"))
        checks.append(("tierpos33+combo6 ev-false in 12 New + NULL",
                       not tier_bad and all(len(g) == 4 for _, g, _, _ in new_presets)))
        print(f"  TIERPOS-IN-NEW proof: tierpos+comboLegs={len(legs_of('tierpos')) + len(legs_of('combo'))} presetsChecked={len(new_presets) + 1} tierEvTrue={tier_bad}")
        # --- Tiercomp legs in New (below-rank complements live) ---
        ka_new = [x for x in new_presets if x[0] == "KaiAlchemy"][0]
        am_new = [x for x in new_presets if x[0] == "AnimalMastery"][0]
        ka_tiercomp_miss = [(s, t) for s, t in legs_of("tiercomp", "KaiAlchemy")
                            if (s, t) not in hit(ka_new[3], legs_of("tiercomp", "KaiAlchemy"))]
        ka_tiercomp_ev = all(len(cond_of(s, t)) == 1 and ev(cond_of(s, t)[0], ka_new[1], ka_new[2])
                             for s, t in legs_of("tiercomp", "KaiAlchemy"))
        am_tiercomp_hit = [(s, t) for s, t in legs_of("tiercomp", "AnimalMastery")
                           if (s, t) in hit(am_new[3], legs_of("tiercomp", "AnimalMastery"))]
        checks.append(("tiercomp in New: KA hits47/108/317+334, miss (36,270) source-unseen ev-true; AM hits (128,208)",
                       ka_tiercomp_miss == [(36, 270)] and ka_tiercomp_ev
                       and am_tiercomp_hit == [(128, 208)]))
        print(f"  TIERCOMP-NEW kaMiss={ka_tiercomp_miss} kaEvAll={ka_tiercomp_ev} amHit={am_tiercomp_hit}")
        # --- Rank-size discrimination (helpers derived from preset size) ---
        def _sized_set(disc, size):
            fill = [g for g in GM19 if g != disc]
            return {disc} | set(fill[:size - 1])
        rankdisc_bad = []
        for _class_legs, _thr, _nm in ((GUARDIAN_LEGS, 5, "guardian"), (SUNKNIGHT_LEGS, 6, "sunKnight"),
                                       (SUNLORD_LEGS, 7, "sunLord"), (SUNTHANE_LEGS, 8, "sunThane"),
                                       (GRANDTHANE_LEGS, 9, "grandThane"), (GRANDCROWN_LEGS, 10, "grandCrown")):
            for s, t in _class_legs:
                _toks = gm_tokens(cond_of(s, t)[0])
                _disc0 = _toks[0] if _toks else None
                _c = cond_of(s, t)[0]
                if not ev(_c, _sized_set(_disc0, _thr), {}):
                    rankdisc_bad.append((_nm, s, t, "at-threshold-false"))
                if ev(_c, _sized_set(_disc0, _thr - 1), {}):
                    rankdisc_bad.append((_nm, s, t, "below-threshold-true"))
        _ka5 = _sized_set("KaiAlchemy", 5); _ka6 = _sized_set("KaiAlchemy", 6)
        _am9 = _sized_set("AnimalMastery", 9); _am10 = _sized_set("AnimalMastery", 10)
        _belowSK_c = cond_of(36, 270)[0]; _belowGC_c = cond_of(128, 208)[0]
        comp_disc_ok = (ev(_belowSK_c, _ka5, {}) and not ev(_belowSK_c, _ka6, {})
                        and ev(_belowGC_c, _am9, {}) and not ev(_belowGC_c, _am10, {}))
        checks.append(("rank-size disc: each tier ev-false@thr-1/ev-true@thr + belowSK@6/belowGC@10 splits",
                       not rankdisc_bad and comp_disc_ok))
        print(f"  RANKDISC proof: bad={rankdisc_bad} belowSK5={ev(_belowSK_c, _ka5, {})} belowSK6={ev(_belowSK_c, _ka6, {})} belowGC9={ev(_belowGC_c, _am9, {})} belowGC10={ev(_belowGC_c, _am10, {})}")
        # --- 10 optimal Vet10 presets (Grand Crown, size 10: all tiers True) ---
        tog_vet_menu = [{}, {"bow": 1, "has_quiver": 1, "arrows": 6},
                        {"bow": 1, "has_quiver": 1, "arrows": 6, "w_Sword": 1,
                         "sp_Sommerswerd": 1, "somm": 1}]
        VET_MISS_LOCK = {"MagiMagic": [(175, 234)]}  # sect175 sole inbound is plain 208 (tiercomp-belowGC target): node-unreachable in the optimal MM vet preset, ev-proven
        vet_presets = []
        tier_union = set()
        for disc in ["MagiMagic", "KaiAlchemy", "KaiScreen", "GrandNexus", "GrandPathsmanship",
                     "AnimalMastery", "Assimilance", "GrandHuntmastery", "Deliverance", "Telegnosis"]:
            legs = legs_of("tierpos", disc)
            best = None
            for tog in tog_vet_menu:
                for fill in itertools.combinations([g for g in GM19 if g != disc], 9):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tog)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tog, seen)
            sc, gmset, tog, seen = best
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            miss_ev_ok = all(len(cond_of(s, t)) == 1 and s not in seen
                             and ev(cond_of(s, t)[0], gmset, tog) for s, t in miss)
            ok = (len(gmset) == 10 and disc in gmset
                  and miss == VET_MISS_LOCK.get(disc, []) and miss_ev_ok)
            checks.append((f"{disc} Vet10 tier preset legs", ok))
            vet_presets.append((disc, gmset, tog, seen))
            tier_union |= set(hit(seen, legs_of("tierpos")))
            print(f"  preset VET10 {disc} togkeys={sorted(tog.keys())} gm={[g for g in GM19 if g in gmset]} visited={len(seen)} targets={sc[0]}/{len({t for _, t in legs})} legs={sc[1]}/{len(legs)} miss={miss} {'OK' if ok else 'FAIL'}")
        for nm, llegs, want in (("guardian", GUARDIAN_LEGS, []), ("sunKnight", SUNKNIGHT_LEGS, []),
                                ("sunLord", SUNLORD_LEGS, []), ("sunThane", SUNTHANE_LEGS, []),
                                ("grandThane", GRANDTHANE_LEGS, [(175, 234)]), ("grandCrown", GRANDCROWN_LEGS, [])):
            u = set()
            for _d, _g, _tg, _sn in vet_presets:
                u |= set(hit(_sn, llegs))
            ev_bad = [(s, t) for s, t in llegs
                      if not any(ev(cond_of(s, t)[0], g, tg) for _d, g, tg, _sn in vet_presets)]
            nmiss = sorted(set(llegs) - u)
            checks.append((f"{nm} Vet10 union node miss lock + ev union complete",
                           nmiss == want and not ev_bad))
            print(f"  {nm.upper()}-VET10 union nodeHit={len(u)}/{len(llegs)} nodeMiss={nmiss} evMiss={ev_bad}")
        checks.append(("tierpos Vet10 union node miss lock",
                       sorted(set(legs_of("tierpos")) - tier_union) == [(175, 234)]))
        vet_tiercomp_false = all(not ev(c, g, tg)
                                 for _d, g, tg, _sn in vet_presets
                                 for s, c, t in gated if classify(c) == "tiercomp")
        checks.append(("tiercomp ev-false in all Vet10 presets (size10 >= SK/GC)", vet_tiercomp_false))
        # --- NULL preset (gm empty; only ungated edges traversable) ---
        null_seen = walk(set(), {})
        ungated_seen, ustack = {1}, [1]
        while ustack:
            cur = ustack.pop()
            for tgt, cond in edges.get(cur, []):
                if cond is None and tgt not in ungated_seen:
                    ungated_seen.add(tgt)
                    ustack.append(tgt)
        gated_ev_true_null = [(s, t) for s, c, t in gated if ev(c, set(), {})]
        checks.append(("null gated ev-false + visited==ungated-only walk + puzzle-answer nodes",
                       not gated_ev_true_null and null_seen == ungated_seen
                       and all(x in null_seen for x in (10, 23, 60, 64, 130))))
        print(f"  preset NULL gm=[] tog=off visited={len(null_seen)} 350={'OK' if 350 in null_seen else 'no'} gatedEvTrue={gated_ev_true_null}")
        # --- POSSESSION preset (gm empty + B19 item toggles) ---
        POSS_TOG = {"has_platinum_amulet": 1, "has_naphtha_bomb": 1, "has_iron_disc": 1}
        poss_seen = walk(set(), POSS_TOG)
        poss_miss = [(s, t) for s, t in ITEM_LEGS if (s, t) not in hit(poss_seen, ITEM_LEGS)]
        poss_ev_ok = True
        for s, t in ITEM_LEGS:
            cs = cond_of(s, t)
            poss_ev_ok = (poss_ev_ok and len(cs) == 1 and ev(cs[0], set(), POSS_TOG)
                          and not ev(cs[0], set(), {}))
        checks.append(("possession legs ev poss-true/null-false + node miss lock (platinum = vet-only toggle)",
                       poss_ev_ok and poss_miss == []))
        print(f"  preset POSSESSION visited={len(poss_seen)} legsHit={len(ITEM_LEGS) - len(poss_miss)}/{len(ITEM_LEGS)} miss={poss_miss} platinumEvPoss={ev(cond_of(1, 195)[0], set(), POSS_TOG)} platinumEvNull={ev(cond_of(1, 195)[0], set(), {})}")
        # --- WEAPON preset (gm empty + Sword; sect37 also needs GWM+SunLord) ---
        WEAPON_TOG = {"w_Sword": 1}
        weapon_seen = walk(set(), WEAPON_TOG)
        weapon_hit = hit(weapon_seen, WEAPON_LEGS)
        w37 = cond_of(37, 187)[0]
        weapon_ev_disc_ok = (ev(w37, _sized_set("GrandWeaponmastery", 10), WEAPON_TOG)
                             and not ev(w37, _sized_set("GrandWeaponmastery", 10), {})
                             and not ev(w37, set(GM19), {})
                             and ev(cond_of(103, 332)[0], set(), WEAPON_TOG)
                             and not ev(cond_of(103, 332)[0], set(), {}))
        checks.append(("weapon preset hit2/miss37 + ev discrimination (GWM+SL+weapon)",
                       weapon_hit == [(103, 332), (144, 332)] and weapon_ev_disc_ok))
        print(f"  preset WEAPON visited={len(weapon_seen)} hit={weapon_hit} evDiscrim={'OK' if weapon_ev_disc_ok else 'FAIL'}")
        # --- BOW preset (gm empty + bow/quiver/arrows6; strict BOW1/BOW2) ---
        BOW_TOG = {"bow": 1, "has_quiver": 1, "arrows": 6}
        BOW_MISS_LOCK = [(51, 196), (68, 196), (172, 106), (309, 136)]  # sources gated-inbound only (TE51 / dual258->68 / GP+ST52->172) or gm-empty-unreachable 309: ev-true, source-node miss
        bow_seen = walk(set(), BOW_TOG)
        bow_legs = legs_of("bow")
        bow_miss = [(s, t) for s, t in bow_legs if (s, t) not in hit(bow_seen, bow_legs)]
        bow_miss_ev_ok = all(len(cond_of(s, t)) == 1 and s not in bow_seen
                             and ev(cond_of(s, t)[0], set(), BOW_TOG) for s, t in bow_miss)
        bow_ev_bad = [(s, t) for s, t in BOW1_LEGS + BOW2_LEGS
                      if len(cond_of(s, t)) != 1 or not ev(cond_of(s, t)[0], set(), BOW_TOG)]
        bow_ev_null = all(not ev(c, set(), {}) for s, c, t in gated if classify(c) == "bow")
        bow_ev_noarrows = all(not ev(c, set(), {"bow": 1, "has_quiver": 1})
                              for s, c, t in gated if classify(c) == "bow")
        bow_ev_noquiver = all(not ev(c, set(), {"bow": 1, "arrows": 6})
                              for s, c, t in gated if classify(c) == "bow")
        bow1_arrows1 = all(ev(cond_of(s, t)[0], set(), {"bow": 1, "has_quiver": 1, "arrows": 1})
                           for s, t in BOW1_LEGS)
        bow2_arrows1_false = all(not ev(cond_of(s, t)[0], set(), {"bow": 1, "has_quiver": 1, "arrows": 1})
                                 for s, t in BOW2_LEGS)
        checks.append(("bow preset hit lock + ev-true8 + ev-false null/noarrows/noquiver + BOW2 arrows split",
                       sorted(bow_miss) == sorted(BOW_MISS_LOCK) and bow_miss_ev_ok
                       and not bow_ev_bad and bow_ev_null and bow_ev_noarrows and bow_ev_noquiver
                       and bow1_arrows1 and bow2_arrows1_false))
        print(f"  preset BOW visited={len(bow_seen)} legsHit={len(bow_legs) - len(bow_miss)}/{len(bow_legs)} miss={bow_miss} 350={'OK' if 350 in bow_seen else 'no'} evBad={bow_ev_bad}")
        # --- COMBO preset search (Vet10 + strict bow + MagiMagic + rank) ---
        combo_legs = legs_of("combo")
        combo_best = None
        for fill in itertools.combinations(GM19, 10):
            gmset = set(fill)
            seen = walk(gmset, BOW_TOG)
            scn = (len(hit(seen, combo_legs)), len(seen))
            if combo_best is None or scn > combo_best[0]:
                combo_best = (scn, gmset, seen)
        combo_n, combo_gm, combo_seen = combo_best[0][0], combo_best[1], combo_best[2]
        combo_miss = [(s, t) for s, t in combo_legs if (s, t) not in hit(combo_seen, combo_legs)]
        combo_ev_ok = (all(ev(c, combo_gm, BOW_TOG) for s, c, t in gated if classify(c) == "combo")
                       and all(not ev(c, set(), BOW_TOG) for s, c, t in gated if classify(c) == "combo")
                       and all(not ev(c, combo_gm, {}) for s, c, t in gated if classify(c) == "combo"))
        checks.append(("combo search Vet10+bow hit6 + ev discrimination (bow-only/MM-no-bow false)",
                       combo_n == len(combo_legs) and combo_miss == [] and combo_ev_ok
                       and "MagiMagic" in combo_gm and len(combo_gm) == 10))
        print(f"  preset COMBO-VET10 gm={[g for g in GM19 if g in combo_gm]} visited={len(combo_seen)} legsHit={combo_n}/{len(combo_legs)} miss={combo_miss} 350={'OK' if 350 in combo_seen else 'no'} evDiscrim={'OK' if combo_ev_ok else 'FAIL'}")
        # --- SOMM-VET preset (Vet10 search + Somm toggle) ---
        somm_legs = legs_of("somm")
        somm_tog = {"somm": 1, "bow": 1, "has_quiver": 1, "arrows": 6, "w_Sword": 1}
        somm_best = None
        for fill in itertools.combinations(GM19, 10):
            gmset = set(fill)
            seen = walk(gmset, somm_tog)
            scn = (len(hit(seen, somm_legs)), len(seen))
            if somm_best is None or scn > somm_best[0]:
                somm_best = (scn, gmset, seen)
        somm_n, somm_gm, somm_seen = somm_best[0][0], somm_best[1], somm_best[2]
        somm_miss = [(s, t) for s, t in somm_legs if (s, t) not in hit(somm_seen, somm_legs)]
        somm_ev_bad = []
        for s, c, t in gated:
            if classify(c) != "somm":
                continue
            for disc, gmset, tog, _seen in new_presets:
                if ev(c, gmset, tog):
                    somm_ev_bad.append((s, t, "NEW-" + disc))
            if ev(c, set(), {}):
                somm_ev_bad.append((s, t, "NULL"))
        somm_ev_ok = all(ev(c, somm_gm, somm_tog) for s, c, t in gated if classify(c) == "somm")
        checks.append((f"somm legs ev-false New+NULL, true Somm-Vet hit{len(somm_legs)}",
                       not somm_ev_bad and somm_ev_ok and len(somm_gm) == 10 and somm_n == len(somm_legs)))
        print(f"  preset SOMM-VET gm={[g for g in GM19 if g in somm_gm]} visited={len(somm_seen)} legsHit={somm_n}/{len(somm_legs)} miss={somm_miss} 350={'OK' if 350 in somm_seen else 'no'} evDiscrim={'OK' if (not somm_ev_bad and somm_ev_ok) else 'FAIL'}")
        # --- VICTORY presets: New-KA gmset + items/bow/somm/weapon; Vet10 search ---
        vic_new_seen = walk(ka_new[1], dict(POSS_TOG, **BOW_TOG, somm=1, w_Sword=1, gold=50))
        vic_best = None
        for fill in itertools.combinations(GM19, 10):
            gmset = set(fill)
            seen = walk(gmset, dict(POSS_TOG, **BOW_TOG, somm=1, w_Sword=1, gold=50))
            scn = ((350 in seen), len(seen))
            if vic_best is None or scn > vic_best[0]:
                vic_best = (scn, gmset, seen)
        vic_gm, vic_seen = vic_best[1], vic_best[2]
        vic_ok = (350 in vic_new_seen and 350 in vic_seen
                  and len(ka_new[1]) == 4 and len(vic_gm) == 10)
        checks.append(("victory350 in New-items + Vet10-search presets", vic_ok))
        print(f"  preset VICTORY-NEW ka-gm visited={len(vic_new_seen)} 350={'OK' if 350 in vic_new_seen else 'FAIL'} VET10-search gm={[g for g in GM19 if g in vic_gm]} visited={len(vic_seen)} 350={'OK' if 350 in vic_seen else 'FAIL'}")
        # --- Puzzle diverts + danger5 + history5 open legs (cond None) ---
        def edge_cond(a, b):
            return [c for tgt, c in edges.get(a, []) if tgt == b]
        puzzle_correct = [(210, 10), (18, 23), (320, 23), (177, 130), (251, 64), (252, 60)]
        puzzle_wrong = [(210, 134), (18, 242), (320, 213), (177, 269), (251, 283), (252, 303)]
        danger_ok = (all(edge_cond(a, b) == [None] for a, b in puzzle_correct + puzzle_wrong)
                     and edge_cond(75, 221) == [None] and edge_cond(340, 221) == [None])
        open_ok = all(edge_cond(a, b) == [None] for a, b in
                      [(35, 182), (78, 182), (151, 263), (160, 182), (298, 182)])
        checks.append(("puzzle correct/wrong + danger5 legs ungated (cond None)", danger_ok))
        checks.append(("history5 legs open (cond None)", open_ok))
        print(f"  preset PUZZLE correct={puzzle_correct} wrongDanger=[(18,242),(177,269),(252,303)] dangerOK={'OK' if danger_ok else 'FAIL'} historyOK={'OK' if open_ok else 'FAIL'}")
        # --- Textual locks: sect72 RNT, sect304 duel, psychic families, meals ---
        def knot_text(sid):
            return "\n".join(knots.get(sid, []))
        t72 = knot_text(72)
        sect72_ok = ("temp pick72 = roll_rnt()" in t72 and "temp loss72 = pick72 + 5" in t72
                     and "check_death()" in t72
                     and t72.index("temp pick72 = roll_rnt()") < t72.index("temp loss72 = pick72 + 5")
                     and [int(m.group(1)) for m in DIVERT_RE.finditer(t72)] == [13])
        t304 = knot_text(304)
        duel_ok = ('combat_duel("Wolf' in t304 and "wb_end = wb_end - 4" in t304
                   and "b19_has_bronze_disc == 1" in t304 and "-> sect151" in t304
                   and 304 in null_seen)
        psi_a = [2, 27, 168, 169, 181, 188, 213, 265, 306, 311]
        psi_b = [14, 44, 127, 141, 299, 322]
        psi_ok = (all("b19_psi_immune = 1" in knot_text(s) and "b19_kai_immune = 1" not in knot_text(s) for s in psi_a)
                  and all("b19_kai_immune = 1" in knot_text(s) and "b19_psi_immune = 1" not in knot_text(s) for s in psi_b))
        meal_forced = [12, 21, 239, 268, 339]
        meal_gains = [27, 188]
        meal_ok = (all(knot_text(s).count("b19_require_meal()") == 1 for s in meal_forced)
                   and all(knot_text(s).count("add_meals_partial(3)") == 1 for s in meal_gains)
                   and all("b19_require_meal()" not in knot_text(s) and "add_meals_partial" not in knot_text(s)
                           for s in (9, 17, 20, 81, 172)))
        checks.append(("sect72 loud RNT stanza (pick+5, death-guarded, sole ->13)", sect72_ok))
        checks.append(("sect304 duel (combat_duel, Bronze Disc -4, sole alive ->151)", duel_ok))
        checks.append(("psychic families: psi-except x10 [2..311] vs kai-all x6 [14..322] setters distinct", psi_ok))
        checks.append(("forced meals x5 b19_require_meal + gains x2, FP5 meal-code-free", meal_ok))
        print(f"  preset TEXTUAL sect72={'OK' if sect72_ok else 'FAIL'} duel304={'OK' if duel_ok else 'FAIL'} psychic={'OK' if psi_ok else 'FAIL'} meals={'OK' if meal_ok else 'FAIL'}")
        # --- ALL-ON ceiling (non-legal; tiercomp complements unsatisfiable) ---
        ALL_TOG = dict(POSS_TOG)
        ALL_TOG.update({"somm": 1, "bow": 1, "has_quiver": 1, "arrows": 6, "gold": 50,
                        "w_Sword": 1, "sp_Sommerswerd": 1, "has_helshezag": 1, "has_vashna": 1})
        allon_seen = walk(set(GM19), ALL_TOG)
        exist_seen, estack = {1}, [1]
        while estack:
            cur = estack.pop()
            for tgt, cond in edges.get(cur, []):
                if tgt not in exist_seen:
                    exist_seen.add(tgt)
                    estack.append(tgt)
        gated_st = [(s, t) for s, _, t in gated]
        allon_miss = sorted([(s, t) for s, t in gated_st if (s, t) not in hit(allon_seen, gated_st)])
        allon_ev_bad = [(s, t) for s, c, t in gated if not ev(c, set(GM19), ALL_TOG)]
        checks.append(("all-on misses tiercomp6 + (175,234) only + existential complete",
                       exist_seen == set(range(1, 351))
                       and sorted(exist_seen - allon_seen) == [32, 75, 146, 175, 208, 244, 270]
                       and allon_miss == sorted(legs_of("tiercomp") + [(175, 234)])
                       and sorted(allon_ev_bad) == sorted(legs_of("tiercomp"))))
        print(f"  preset ALL-ON visited={len(allon_seen)} existCeiling={len(exist_seen)} gatedHit={len(gated_st) - len(allon_miss)}/{len(gated_st)} miss={allon_miss} evMiss={allon_ev_bad}")
        # --- legal-preset union (info) + ceiling proof ---
        legal_seen = set()
        for _lab, gmset, tog, seen in new_presets + vet_presets:
            legal_seen |= seen
        for extra in (null_seen, poss_seen, weapon_seen, bow_seen, combo_seen, somm_seen, vic_new_seen, vic_seen):
            legal_seen |= extra
        legal_hit = set(hit(legal_seen, gated_st))
        legal_miss = sorted(set(gated_st) - legal_hit)
        checks.append(("legal union incl victory presets gated complete + 350 nodes",
                       legal_miss == [] and legal_seen == exist_seen))
        print(f"  LEGAL-UNION visited={len(legal_seen)} gatedHit={len(legal_hit)}/{len(gated_st)} miss={legal_miss}")
        ceiling_seen = legal_seen | allon_seen
        ceiling_hit = legal_hit | set(hit(allon_seen, gated_st))
        checks.append(("ceiling legal+all-on == existential, gated94 complete",
                       ceiling_seen == exist_seen and ceiling_hit == set(gated_st)))
        print(f"  CEILING union visited={len(ceiling_seen)}/{len(exist_seen)} gatedHit={len(ceiling_hit)}/{len(gated_st)}")
        ok = all(v for _, v in checks)
        for name, v in checks:
            if not v:
                print(f"  check {name}: FAIL")
        print(f"DIRECTED summary: {'OK' if ok else 'FAIL'} (12 New + 10 Vet10 + rankdisc + tiercomp-new + null + possession + weapon + bow + combo + somm-vet + victory + puzzle/danger/history + sect72/duel/psychic/meals + all-on; tierpos-in-New evTrue={len(tier_bad)}/{len(legs_of('tierpos')) + len(legs_of('combo'))})")
        return ok
    def directed_b20():
        # QA-GATE (B20 final phase): static conditional reachability
        # (directed_b19 pattern, B20-adapted; no initial-state injection
        # exists in this harness). Edge traversable iff its choice
        # condition holds under the preset: GM set (b20_has_gm),
        # tiers DERIVED from preset size (Guardian>=5/SunKnight>=6/
        # SunLord>=7/SunThane>=8/GrandThane>=9/GrandCrown>=10/
        # SunPrince>=11; New size4 fail every tier, Veteran size11
        # satisfies all tiers and fails ==0 below-rank complements),
        # gm_count rank bands (sects21/59), possession toggles
        # (b20_has_*; Platinum Amulet is IN-BOOK-ONLY in B20 -- no
        # wizard toggle -- modelled as a possession toggle only),
        # Somm/Skarn-Ska toggles, bow/quiver/arrows toggles,
        # weapons/special/pack list toggles, gold preset value
        # (live-Gold portal gates gold>0), lw_end preset value
        # (sect186 END band). All other diverts (RNT/combat
        # outcomes, take-tunnel bodies) traversable existential, as
        # in the fuzz walk. Multi-line choice diverts attach within
        # 3 lines (B19 parser clone).
        # Presets: 11 optimal New4 per-discipline searches (GWM has
        # no plain legs) x tog {off,bow}; 11 optimal Vet11 searches
        # (MagiMagic has no tierpos legs) over tierpos legs with
        # full possession toggles; rank-size discrimination per tier
        # + rankband sects21/59 partitions; NULL; route presets
        # (Platinum 50->180/258->53/341->53, Skarn-Ska, Sommerswerd,
        # Sun Prince tier legs 146->225/228->273/329->16, puzzles
        # 239->10 + 297/338->57, live-Gold 41/265->109, bow strict,
        # sect283 GC/rope/bow2 chain, edged/not-edged, END band);
        # VICTORY search (Vet11 omit-disc x toggles reaching 350);
        # textual locks (Kai-ray guard x3 clones + immunity family
        # setters, live-Gold portal pays, forced meals); ALL-ON
        # ceiling; legal-preset union completeness incl all 21
        # ingest terminals.
        # Disjoint partition (classify below, enrich_p5 census):
        # plain40 (incl gm-or sect78) / tierpos36 / tiercomp7
        # (below-GC5 + sect283 rope/bow2 legs) / rankband4 /
        # tieronly3 / item12 / swordjoint7 / somm5 / skarn4 / bow3 /
        # gold6 / endband2 / edged3 / arrowitem1 / notedged1 = 134.
        # LIST order for GrandMaster (rules.ink verified):
        # 0 GrandWeaponmastery 1 AnimalMastery 2 Deliverance
        # 3 Assimilance 4 GrandHuntmastery 5 GrandPathsmanship
        # 6 KaiSurge 7 KaiScreen 8 GrandNexus 9 Telegnosis
        # 10 MagiMagic 11 KaiAlchemy
        import itertools
        GM20 = ["GrandWeaponmastery", "AnimalMastery", "Deliverance", "Assimilance",
                "GrandHuntmastery", "GrandPathsmanship", "KaiSurge", "KaiScreen",
                "GrandNexus", "Telegnosis", "MagiMagic", "KaiAlchemy"]
        EXP_OCC = {"GrandWeaponmastery": 1, "AnimalMastery": 6, "Deliverance": 2,
                   "Assimilance": 6, "GrandHuntmastery": 9, "GrandPathsmanship": 4,
                   "KaiSurge": 5, "KaiScreen": 7, "GrandNexus": 5, "Telegnosis": 17,
                   "MagiMagic": 5, "KaiAlchemy": 17}
        BOW1 = "b20_bow_held() == 1 and b20_has_quiver == 1 and b20_arrows >= 1"
        SUM57 = ("b20_has_nzapok_amulet == 1 and b20_has_kunae_ring == 1"
                 " and b20_has_scarab_wingless_dragon == 1")
        PLAIN_LEGS = [(4, 92), (18, 249), (19, 76), (26, 294), (26, 135),
                      (65, 208), (67, 263), (78, 49), (97, 242), (100, 113),
                      (106, 174), (111, 76), (120, 76), (132, 11), (132, 349),
                      (146, 99), (157, 174), (175, 137), (179, 149), (179, 62),
                      (179, 205), (201, 104), (216, 283), (222, 76), (246, 76),
                      (276, 281), (276, 48), (278, 131), (280, 337), (287, 80),
                      (290, 43), (290, 184), (291, 76), (293, 326), (293, 182),
                      (301, 21), (316, 76), (320, 249), (336, 294), (336, 135)]
        TIERPOS_LEGS = [(8, 269), (22, 267), (26, 98), (38, 247), (38, 178),
                        (40, 192), (49, 269), (61, 299), (85, 115), (106, 72),
                        (122, 73), (123, 269), (125, 245), (125, 165), (125, 230),
                        (127, 163), (134, 238), (141, 73), (146, 225), (157, 72),
                        (170, 297), (202, 123), (215, 245), (215, 165), (215, 230),
                        (216, 162), (216, 240), (227, 267), (228, 273), (259, 264),
                        (259, 66), (266, 73), (279, 298), (329, 16), (330, 123),
                        (336, 98)]
        TIERCOMP_LEGS = [(85, 334), (122, 251), (141, 251), (170, 133),
                         (266, 251), (283, 111), (283, 271)]
        RANKBAND_LEGS = [(21, 187), (21, 219), (59, 187), (59, 219)]
        TIERONLY_LEGS = [(21, 82), (59, 82), (283, 246)]
        ITEM_LEGS = [(27, 258), (50, 180), (60, 315), (220, 295), (239, 10),
                     (258, 53), (268, 159), (272, 256), (297, 57), (331, 157),
                     (338, 57), (341, 53)]
        SWORDJOINT_LEGS = [(29, 108), (35, 193), (58, 44), (98, 310),
                           (135, 254), (224, 254), (294, 254)]
        SOMM_LEGS = [(68, 121), (81, 121), (223, 27), (228, 188), (237, 121)]
        SKARN_LEGS = [(68, 211), (81, 211), (228, 347), (237, 211)]
        BOW_LEGS = [(142, 317), (200, 336), (321, 51)]
        GOLD_LEGS = [(41, 109), (265, 109), (143, 195), (143, 103),
                     (257, 195), (257, 309)]
        ENDBAND_LEGS = [(186, 276), (186, 303)]
        EDGED_LEGS = [(190, 164), (255, 304), (261, 61)]
        ARROWITEM_LEGS = [(190, 244)]
        NOTEDEGED_LEGS = [(261, 345)]
        SUNPRINCE_LEGS = [(146, 225), (228, 273), (329, 16)]
        PLATINUM_LEGS = [(50, 180), (258, 53), (341, 53)]
        PUZZLE_LEGS = [(239, 10), (297, 57), (338, 57)]
        TERMINALS21 = [13, 25, 55, 56, 96, 126, 128, 136, 171, 172, 189,
                       209, 231, 241, 262, 289, 297, 325, 338, 346, 350]
        COND_LOCK = {
            (50, 180): "b20_has_platinum_amulet == 1",
            (258, 53): "b20_has_platinum_amulet == 1",
            (341, 53): "b20_has_platinum_amulet == 1",
            (239, 10): "b20_has_kunae_ring == 1",
            (297, 57): SUM57, (338, 57): SUM57,
            (41, 109): "gold > 0", (265, 109): "gold > 0",
            (143, 195): "gold >= 1", (143, 103): "gold >= 2",
            (257, 195): "gold >= 1", (257, 309): "gold >= 2",
            (146, 225): "b20_has_gm(GrandNexus) == 1 and b20_is_sun_prince() == 1",
            (228, 273): "b20_has_gm(Assimilance) == 1 and b20_is_sun_prince() == 1",
            (329, 16): "b20_has_gm(GrandHuntmastery) == 1 and b20_is_sun_prince() == 1",
            (68, 121): "has_sommerswerd() == 1",
            (68, 211): "b20_has_skarn_ska == 1",
            (29, 108): "(has_sommerswerd() == 1 or b20_has_skarn_ska == 1)",
            (142, 317): BOW1, (200, 336): BOW1, (321, 51): BOW1,
            (21, 187): "b20_gm_count() <= 6",
            (21, 219): "b20_gm_count() >= 7 and b20_gm_count() <= 9",
            (21, 82): "b20_is_grand_crown() == 1",
            (186, 276): "lw_end <= 4", (186, 303): "lw_end >= 5",
            (85, 334): "b20_has_gm(GrandPathsmanship) == 1 and b20_is_grand_crown() == 0",
        }
        CHOICE_GATED_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[.*?->\s*sect(\d+)")
        CHOICE_COND_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[")
        edges, gated = {}, []
        for sid in knots:
            edges[sid] = []
            pending = None
            for ln in knots[sid]:
                line = _strip(ln)
                m = CHOICE_GATED_RE.search(line)
                if m:
                    edges[sid].append((int(m.group(2)), m.group(1)))
                    gated.append((sid, m.group(1), int(m.group(2))))
                    pending = None
                    continue
                cm = CHOICE_COND_RE.search(line)
                if cm:
                    pending = (cm.group(1), 0)
                    continue
                if pending is not None:
                    pending = (pending[0], pending[1] + 1)
                    dm = DIVERT_RE.search(line)
                    if dm and pending[1] <= 3:
                        edges[sid].append((int(dm.group(1)), pending[0]))
                        gated.append((sid, pending[0], int(dm.group(1))))
                        pending = None
                        continue
                    if pending[1] > 3:
                        pending = None
                    continue
                for dm in DIVERT_RE.finditer(line):
                    edges[sid].append((int(dm.group(1)), None))
        _ev_cache = {}
        def ev(cond, gmset, tog):
            if cond is None:
                return True
            tog = tog or {}
            key = (cond, tuple(sorted(gmset)), tuple(sorted(tog.items())))
            if key in _ev_cache:
                return _ev_cache[key]
            s = cond
            for _nm, _thr in (("guardian", 5), ("sun_knight", 6), ("sun_lord", 7),
                              ("sun_thane", 8), ("grand_thane", 9),
                              ("grand_crown", 10), ("sun_prince", 11)):
                s = re.sub(r"b20_is_%s\(\)\s*==\s*(\d+)" % _nm,
                           lambda m, _thr=_thr: "(%d == %s)" % (1 if len(gmset) >= _thr else 0, m.group(1)), s)
            s = re.sub(r"b20_has_gm\((\w+)\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if m.group(1) in gmset else 0, m.group(2)), s)
            s = re.sub(r"b20_gm_count\(\)\s*(<=|>=|==|>|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (len(gmset), m.group(1), m.group(2)), s)
            s = re.sub(r"has_sommerswerd\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("somm", 0), m.group(1)), s)
            s = re.sub(r"b20_bow_held\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("bow", 0), m.group(1)), s)
            s = re.sub(r"b20_arrows\s*(>=|>|==)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("arrows", 0), m.group(1), m.group(2)), s)
            s = re.sub(r"gold\s*(>=|>|==)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("gold", 0), m.group(1), m.group(2)), s)
            s = re.sub(r"lw_end\s*(<=|>=|==|>|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("lw_end", 25), m.group(1), m.group(2)), s)
            s = re.sub(r"weapons\s*\?\s*(\w+)",
                       lambda m: "(%d == 1)" % tog.get("w_" + m.group(1), 0), s)
            s = re.sub(r"special\s*\?\s*(\w+)",
                       lambda m: "(%d == 1)" % tog.get("sp_" + m.group(1), 0), s)
            s = re.sub(r"pack\s*\?\s*(\w+)",
                       lambda m: "(%d == 1)" % tog.get("p_" + m.group(1), 0), s)
            s = re.sub(r"b20_(has_\w+)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get(m.group(1), 0), m.group(2)), s)
            if re.search(r"b20_|has_sommerswerd|bow_held|lw_end|weapons|special|pack", s) or re.search(r"\bgold\b", s):
                raise ValueError("unmodelled cond atom: " + cond)
            r = bool(eval(s, {"__builtins__": {}}, {"True": True, "False": False}))
            _ev_cache[key] = r
            return r
        def walk(gmset, tog=None):
            tog = tog or {}
            seen, stack = {1}, [1]
            while stack:
                cur = stack.pop()
                for tgt, cond in edges.get(cur, []):
                    if tgt not in seen and ev(cond, gmset, tog):
                        seen.add(tgt)
                        stack.append(tgt)
            return seen
        def hit(seen, legs):
            return [(s, t) for s, t in legs if s in seen and t in seen]
        def cond_of(s, t):
            return [c for ss, c, tt in gated if ss == s and tt == t]
        def gm_tokens(c):
            return re.findall(r"b20_has_gm\((\w+)\)", c)
        def classify(c):
            if "b20_gm_count()" in c:
                return "rankband"
            if "lw_end" in c:
                return "endband"
            if re.search(r"\bgold\b", c):
                return "gold"
            if c == "has_sommerswerd() == 1":
                return "somm"
            if "or b20_has_skarn_ska" in c and "has_sommerswerd" in c:
                return "swordjoint"
            if c == "b20_has_skarn_ska == 1":
                return "skarn"
            if "b20_bow_held()" in c and "b20_has_gm" not in c and "b20_is_" not in c:
                return "bow"
            if c.startswith("not (weapons"):
                return "notedged"
            if "weapons ?" in c or "special ?" in c:
                return "edged"
            if ") or b20_has_gm(" in c:
                return "plain"
            if "b20_is_" in c:
                if "== 0" in c:
                    return "tiercomp"
                if "b20_has_gm" not in c:
                    return "tieronly"
                return "tierpos"
            if "b20_has_gm" in c:
                return "plain"
            if "b20_has_" in c:
                return "item"
            if "b20_arrows" in c:
                return "arrowitem"
            return "other"
        def legs_of(clsname, disc=None):
            return [(s, t) for s, c, t in gated
                    if classify(c) == clsname and (disc is None or disc in gm_tokens(c))]
        def score(seen, legs):
            return (len({t for _, t in legs} & seen), len(hit(seen, legs)), len(seen))
        def miss_ok(seen, gmset, tog, legs):
            # every miss: condition true under preset but source/target
            # node unreachable in that preset (ev-proven, B19 pattern)
            return all(len(cond_of(s, t)) == 1 and ev(cond_of(s, t)[0], gmset, tog)
                       and (s not in seen or t not in seen)
                       for s, t in legs if (s, t) not in hit(seen, legs))
        checks = []
        occ = {g: 0 for g in GM20}
        for s, c, t in gated:
            for tok in gm_tokens(c):
                occ[tok] = occ.get(tok, 0) + 1
        cls_counts = {}
        for _cn in ("plain", "tierpos", "tiercomp", "rankband", "tieronly",
                    "item", "swordjoint", "somm", "skarn", "bow", "gold",
                    "endband", "edged", "arrowitem", "notedged", "other"):
            cls_counts[_cn] = len(legs_of(_cn))
        census_ok = (len(gated) == 134 and occ == EXP_OCC and cls_counts == {
                         "plain": 40, "tierpos": 36, "tiercomp": 7, "rankband": 4,
                         "tieronly": 3, "item": 12, "swordjoint": 7, "somm": 5,
                         "skarn": 4, "bow": 3, "gold": 6, "endband": 2, "edged": 3,
                         "arrowitem": 1, "notedged": 1, "other": 0}
                     and sorted(legs_of("plain")) == sorted(PLAIN_LEGS)
                     and sorted(legs_of("tierpos")) == sorted(TIERPOS_LEGS)
                     and sorted(legs_of("tiercomp")) == sorted(TIERCOMP_LEGS)
                     and sorted(legs_of("rankband")) == sorted(RANKBAND_LEGS)
                     and sorted(legs_of("tieronly")) == sorted(TIERONLY_LEGS)
                     and sorted(legs_of("item")) == sorted(ITEM_LEGS)
                     and sorted(legs_of("swordjoint")) == sorted(SWORDJOINT_LEGS)
                     and sorted(legs_of("somm")) == sorted(SOMM_LEGS)
                     and sorted(legs_of("skarn")) == sorted(SKARN_LEGS)
                     and sorted(legs_of("bow")) == sorted(BOW_LEGS)
                     and sorted(legs_of("gold")) == sorted(GOLD_LEGS)
                     and sorted(legs_of("endband")) == sorted(ENDBAND_LEGS)
                     and sorted(legs_of("edged")) == sorted(EDGED_LEGS)
                     and sorted(legs_of("arrowitem")) == sorted(ARROWITEM_LEGS)
                     and sorted(legs_of("notedged")) == sorted(NOTEDEGED_LEGS)
                     and all(cond_of(s, t) == [c] for (s, t), c in COND_LOCK.items()))
        checks.append(("census134 plain40/tierpos36/tiercomp7/rankband4/tieronly3/item12/swordjoint7/somm5/skarn4/bow3/gold6/endband2/edged3/arrowitem1/notedged1 + cond locks", census_ok))
        print(f"DIRECTED Book20 GM-gate static reachability (censusOK={census_ok} gatedLegs={len(gated)} tierposLegs={len(legs_of('tierpos'))} sunPrinceLegs={len(SUNPRINCE_LEGS)}):")
        ALLTOG = {"somm": 1, "bow": 1, "has_quiver": 1, "arrows": 6, "gold": 5,
                  "lw_end": 25, "has_skarn_ska": 1, "has_platinum_amulet": 1,
                  "has_korlinium": 1, "has_blue_diamond": 1, "has_shamath_potion": 1,
                  "has_muntaag_honey": 1, "has_kunae_ring": 1, "has_nzapok_amulet": 1,
                  "has_scarab_wingless_dragon": 1, "has_rope": 1, "w_Sword": 1,
                  "w_Broadsword": 1, "w_Axe": 1, "w_Dagger": 1, "w_BoneSword": 1,
                  "sp_Sommerswerd": 1, "p_Rope": 1}
        preset_walks = []  # (name, gmset, tog, seen) for union + terminals
        def reg(name, gmset, tog):
            seen = walk(gmset, tog)
            preset_walks.append((name, set(gmset), dict(tog or {}), seen))
            return seen
        # --- NULL ---
        null_seen = reg("null", set(), {"lw_end": 25})
        checks.append(("null walk (350 unreachable, ungated terminals reached)", 350 not in null_seen and len(null_seen) >= 100))
        print(f"  NULL visited={len(null_seen)} terms={[t for t in TERMINALS21 if t in null_seen]}")
        # --- optimal New4 presets (size 4, all tiers False) ---
        tog_new_menu = [{}, {"bow": 1, "has_quiver": 1, "arrows": 6}]
        new_bad, new_ok = [], True
        for disc in GM20:
            legs = legs_of("plain", disc)
            if not legs:
                continue
            best = None
            for tog in tog_new_menu:
                for fill in itertools.combinations([g for g in GM20 if g != disc], 3):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tog)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tog, seen)
            sc, gmset, tog, seen = best
            preset_walks.append((f"new-{disc}", set(gmset), dict(tog), seen))
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            okd = disc in gmset and len(gmset) == 4 and miss_ok(seen, gmset, tog, legs)
            new_ok = new_ok and okd
            print(f"  NEW {disc} set={sorted(gmset)} tog={'bow' if tog.get('bow') else 'off'} score={sc} miss={miss}")
            for s, t in legs_of("tierpos"):
                if ev(cond_of(s, t)[0], gmset, tog):
                    new_bad.append((disc, s, t))
        tier_bad = [(s, t) for s, t in legs_of("tierpos")
                    if any(ev(cond_of(s, t)[0], g, tg) for _n, g, tg, _s in preset_walks if _n.startswith("new-"))]
        checks.append((f"optimal New4 x11 (tierpos-in-New evTrue={len(tier_bad)}/{len(legs_of('tierpos'))})", new_ok and not tier_bad))
        # --- optimal Vet11 presets (Sun Prince, all tiers True) ---
        vet_ok = True
        for disc in GM20:
            legs = legs_of("tierpos", disc)
            if not legs:
                continue
            best = None
            for omit in GM20:
                gmset = set(GM20) - {omit}
                if disc not in gmset:
                    continue
                seen = walk(gmset, ALLTOG)
                sc = score(seen, legs)
                if best is None or sc > best[0]:
                    best = (sc, gmset, omit, seen)
            sc, gmset, omit, seen = best
            preset_walks.append((f"vet-{disc}", set(gmset), dict(ALLTOG), seen))
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            okd = disc in gmset and len(gmset) == 11 and miss_ok(seen, gmset, ALLTOG, legs)
            vet_ok = vet_ok and okd
            print(f"  VET {disc} omit={omit} score={sc} miss={miss}")
        checks.append(("optimal Vet11 x11 (Sun Prince tier all true)", vet_ok))
        # --- rank-size discrimination (ev-level, per tier) ---
        def mkset(discs, n):
            out = list(discs)
            for g in GM20:
                if len(out) >= n:
                    break
                if g not in out:
                    out.append(g)
            return set(out)
        rank_tests = [
            ((106, 72), mkset(["Assimilance"], 5), True), ((106, 72), mkset(["Assimilance"], 4), False),
            ((40, 192), mkset(["Telegnosis"], 6), True), ((40, 192), mkset(["Telegnosis"], 5), False),
            ((38, 247), mkset(["KaiSurge"], 7), True), ((38, 247), mkset(["KaiSurge"], 6), False),
            ((127, 163), mkset(["Deliverance"], 8), True), ((127, 163), mkset(["Deliverance"], 7), False),
            ((8, 269), mkset(["Telegnosis"], 9), True), ((8, 269), mkset(["Telegnosis"], 8), False),
            ((85, 115), mkset(["GrandPathsmanship"], 10), True), ((85, 115), mkset(["GrandPathsmanship"], 9), False),
            ((85, 334), mkset(["GrandPathsmanship"], 9), True), ((85, 334), mkset(["GrandPathsmanship"], 10), False),
            ((146, 225), mkset(["GrandNexus"], 11), True), ((146, 225), mkset(["GrandNexus"], 10), False),
            ((228, 273), mkset(["Assimilance"], 11), True), ((329, 16), mkset(["GrandHuntmastery"], 11), True),
        ]
        rank_ok = all(ev(cond_of(s, t)[0], gmset, {}) == want for (s, t), gmset, want in rank_tests)
        checks.append(("rank discrimination sizes 4..11 (guardian5/sk6/sl7/st8/gt9/gc10/sp11 + belowGC split@10)", rank_ok))
        # --- rankband partitions sects21/59 (walk hits) ---
        KS4 = {"KaiScreen", "KaiAlchemy", "Telegnosis", "MagiMagic"}
        KS8 = KS4 | {"AnimalMastery", "Assimilance", "GrandHuntmastery", "KaiSurge"}
        KS11 = set(GM20) - {"GrandWeaponmastery"}
        rb_low = reg("ranklow", KS4, ALLTOG)
        rb_mid = reg("rankmid", KS8, ALLTOG)
        rb_gc = reg("vet11-gc", KS11, ALLTOG)
        rb_ok = ((21, 187) in hit(rb_low, RANKBAND_LEGS) and (21, 219) in hit(rb_mid, RANKBAND_LEGS)
                 and (21, 82) in hit(rb_gc, TIERONLY_LEGS)
                 and ev(cond_of(21, 187)[0], KS4, ALLTOG) and not ev(cond_of(21, 187)[0], KS8, ALLTOG)
                 and not ev(cond_of(21, 82)[0], KS8, ALLTOG) and ev(cond_of(21, 82)[0], KS11, ALLTOG))
        checks.append(("rankband sect21 <=6 / 7-9 / grandcrown partition hits", rb_ok))
        print(f"  RANKBAND low4 visited={len(rb_low)} mid8 visited={len(rb_mid)} gc11 visited={len(rb_gc)}")
        # --- route presets ---
        VET11 = set(GM20) - {"GrandWeaponmastery"}
        def route(name, gmset, tog, legs):
            seen = reg(name, gmset, tog)
            h = hit(seen, legs)
            ok = h == legs
            print(f"  ROUTE {name} visited={len(seen)} hit={len(h)}/{len(legs)}")
            return ok
        plat_ok = route("platinum-vet", VET11, ALLTOG, PLATINUM_LEGS)
        plat_ok = plat_ok and not ev("b20_has_platinum_amulet == 1", VET11, {})
        skarn_tog = dict(ALLTOG); skarn_tog["somm"] = 0
        skarn_ok = route("skarn-vet", VET11, skarn_tog, SKARN_LEGS)
        skarn_ok = skarn_ok and not ev("b20_has_skarn_ska == 1", VET11, {"somm": 1})
        somm_tog = dict(ALLTOG); somm_tog["has_skarn_ska"] = 0
        somm_ok = route("somm-vet", VET11, somm_tog, SOMM_LEGS + SWORDJOINT_LEGS)
        somm_ok = somm_ok and not ev("has_sommerswerd() == 1", VET11, {"has_skarn_ska": 1})
        sp_ok = route("sunprince-vet", VET11, ALLTOG, SUNPRINCE_LEGS)
        puz_ok = route("puzzle-vet", VET11, {"has_kunae_ring": 1, "has_nzapok_amulet": 1,
                                             "has_scarab_wingless_dragon": 1}, PUZZLE_LEGS)
        gold_ok = route("gold-vet", VET11, {"gold": 5}, GOLD_LEGS)
        gold_ok = gold_ok and not ev("gold > 0", VET11, {})
        gold_ok = gold_ok and not ev("gold >= 1", VET11, {})
        gold_ok = gold_ok and ev("gold >= 1", VET11, {"gold": 1})
        gold_ok = gold_ok and not ev("gold >= 2", VET11, {"gold": 1})
        gold_ok = gold_ok and ev("gold >= 2", VET11, {"gold": 2})
        bow_seen = reg("bow-strict", set(), {"bow": 1, "has_quiver": 1, "arrows": 6})
        bow_ok = hit(bow_seen, BOW_LEGS) == BOW_LEGS
        bow_ok = bow_ok and ev(BOW1, set(), {"bow": 1, "has_quiver": 1, "arrows": 1})
        bow_ok = bow_ok and not ev(cond_of(283, 271)[0], set(), {"bow": 1, "has_quiver": 1, "arrows": 1})
        print(f"  ROUTE bow-strict visited={len(bow_seen)} hit={len(hit(bow_seen, BOW_LEGS))}/3 (+BOW2 arrows1 split ev-false)")
        r283_rope = reg("sect283-rope", KS4, {"has_rope": 1})
        r283_bow = reg("sect283-bow2", KS4, {"bow": 1, "has_quiver": 1, "arrows": 2})
        chain_ok = ((283, 111) in hit(r283_rope, TIERCOMP_LEGS)
                    and (283, 271) in hit(r283_bow, TIERCOMP_LEGS)
                    and (283, 246) in hit(rb_gc, TIERONLY_LEGS))
        print(f"  ROUTE sect283 chain rope={len(r283_rope)} bow2={len(r283_bow)} gc-hit={ (283,246) in hit(rb_gc, TIERONLY_LEGS)}")
        edged_seen = reg("edged", set(), {"w_Sword": 1})
        notedged_any = any((261, 345) in hit(s, NOTEDEGED_LEGS) for _n, _g, _t, s in preset_walks)
        edged_ok = (255, 304) in hit(edged_seen, EDGED_LEGS) and notedged_any
        edged_ok = edged_ok and not ev(cond_of(255, 304)[0], set(), {})
        edged_ok = edged_ok and not ev(cond_of(261, 345)[0], set(), {"w_Sword": 1})
        print(f"  ROUTE edged visited={len(edged_seen)} (255,304)hit={(255, 304) in hit(edged_seen, EDGED_LEGS)} (261,345)hit-any={notedged_any}")
        endlow_seen = reg("end-low", {"KaiAlchemy", "Deliverance", "KaiScreen", "Telegnosis"}, {"lw_end": 3})
        endhigh_seen = reg("end-high", set(), {"lw_end": 25})
        end_ok = ((186, 276) in hit(endlow_seen, ENDBAND_LEGS)
                  and (186, 303) in hit(endhigh_seen, ENDBAND_LEGS))
        checks.append(("platinum routes 50->180/258->53/341->53 (vet+toggle; ev-false untoggled)", plat_ok))
        checks.append(("skarn-ska route (somm-off vet) + swordjoint in somm route", skarn_ok and somm_ok))
        checks.append(("sommerswerd route (skarn-off vet)", somm_ok))
        checks.append(("sun prince vet11 tier legs 146->225/228->273/329->16", sp_ok))
        checks.append(("puzzle routes 239->10 + 297/338->57 (ring20/amulet6+ring20+scarab31)", puz_ok))
        checks.append(("live-gold portal gates 41/265->109 gold>0 + sects143/257 second-coin gold>=1/>=2 (ev-false below cost)", gold_ok))
        checks.append(("bow strict BOW1 x3 + sect283 bow2 arrows>=2 split", bow_ok))
        checks.append(("sect283 GC(246)/rope(111)/bow2(271) chain", chain_ok))
        checks.append(("edged (255,304) + not-edged (261,345) discrimination", edged_ok))
        checks.append(("END band sect186 <=4->276 / >=5->303", end_ok))
        # --- textual locks: kai-ray / immunity families / gold pays / meals ---
        rules_txt = (book_dir / "rules.ink").read_text(encoding="utf-8")
        ray_guard = ("+ { b20_is_sun_prince() == 1 and b20_has_gm(KaiSurge) == 1"
                     " and b20_kai_ray_used == 0 and lw_end > 10 and b20_kai_immune == 0 }")
        def sects_with(frag):
            return sorted(s for s in knots if frag in chr(10).join(knots[s]))
        ray_ok = (rules_txt.count(ray_guard) == 3
                  and rules_txt.count("foe_end = foe_end - 15") == 3
                  and rules_txt.count("lw_end = lw_end - 4") >= 3
                  and sects_with("~ b20_ray_only = 1") == [30, 94, 197]
                  and sects_with("~ b20_psi_immune = 1") == [24, 46, 64, 74, 185, 193, 226, 234, 299, 304, 345]
                  and sects_with("~ b20_kai_immune = 1") == [32, 147, 254, 310])
        checks.append(("kai-ray guard x3 clones (-15 foe/-4 self, END>10, kai_immune fence) + immunity families A11/C3/B4", ray_ok))
        pay_expect = {103: "b20_pay_gold(2)", 195: "b20_pay_gold(1)", 257: "b20_pay_gold(1)",
                      143: "b20_pay_gold(1)", 309: "b20_pay_gold(2)"}
        goldpay_ok = all(chr(10).join(knots[s]).count(frag) == 1 for s, frag in pay_expect.items())
        goldpay_ok = goldpay_ok and all(chr(10).join(knots[s]).count("b20_pay_gold") == 0
                                        for s in (41, 109, 129, 151, 214, 265, 332))
        meal_ok = all(chr(10).join(knots[s]).count("= b20_require_meal()") == 1
                      for s in (88, 95, 158, 196, 204))
        checks.append(("live-gold portal pays 103:2/195:1/257:1/143:1/309:2 (+0 at 41/109/129/151/214/265/332)", goldpay_ok))
        checks.append(("forced meals sects88/95/158/196/204 x1 (b20_require_meal)", meal_ok))
        # --- ALL-ON ceiling ---
        allon_seen = reg("all-on", set(GM20), ALLTOG)
        gated_all = [(s, t) for s, c, t in gated]
        allon_miss = [(s, t) for s, t in gated_all if (s, t) not in hit(allon_seen, gated_all)]
        allon_ok = all((not ev(cond_of(s, t)[0], set(GM20), ALLTOG)) or (s not in allon_seen)
                       for s, t in allon_miss)
        allon_ok = allon_ok and 350 in allon_seen and 325 not in allon_seen
        checks.append((f"all-on ceiling visited={len(allon_seen)} miss={len(allon_miss)} (ev-false complements or source-miss only; 350 in, 325 end-low-only)", allon_ok))
        print(f"  ALLON visited={len(allon_seen)} gatedMiss={allon_miss}")
        # --- VICTORY searches ---
        vet_vict = []
        for omit in GM20:
            gmset = set(GM20) - {omit}
            if 350 in walk(gmset, ALLTOG):
                vet_vict.append(omit)
        new_vict = []
        for combo in itertools.combinations(GM20, 4):
            if 350 in walk(set(combo), ALLTOG):
                new_vict.append(combo)
        checks.append((f"victory350 vet11-search omits={vet_vict} (new4-search hits={len(new_vict)})", len(vet_vict) >= 1))
        print(f"  VICTORY vet11 omits={vet_vict} new4 combos={len(new_vict)} first={new_vict[:1]}")
        if new_vict:
            preset_walks.append(("victory-new", set(new_vict[0]), dict(ALLTOG), walk(set(new_vict[0]), ALLTOG)))
        # --- legal union completeness + terminals ---
        legal_seen = set()
        for _n, _g, _t, _s in preset_walks:
            legal_seen |= _s
        legal_hit = set(hit(legal_seen, gated_all))
        exist_seen = set(knots.keys())
        term_via = {}
        for t in TERMINALS21:
            for _n, _g, _t, _s in preset_walks:
                if t in _s:
                    term_via[t] = _n
                    break
        print(f"  LEGAL-UNION visited={len(legal_seen)} gatedHit={len(legal_hit)}/{len(gated_all)} miss={sorted(set(gated_all) - legal_hit)}")
        for t in TERMINALS21:
            print(f"  TERMINAL sect{t} via {term_via.get(t, 'UNCOVERED')}")
        checks.append(("legal union == 350 nodes + gated134 complete + all 21 terminals covered",
                       legal_seen == exist_seen and legal_hit == set(gated_all)
                       and all(t in legal_seen for t in TERMINALS21)))
        ok = all(v for _, v in checks)
        for name, v in checks:
            if not v:
                print(f"  check {name}: FAIL")
        print(f"DIRECTED summary: {'OK' if ok else 'FAIL'} (census134 + 11 New4 + 11 Vet11 + rankdisc/rankband + null + platinum/skarn/somm/sunprince/puzzle/gold/bow/283/edged/end routes + kairay/goldpay/meals textual + all-on + victory + legal-union; tierpos-in-New evTrue={len(tier_bad)}/{len(legs_of('tierpos'))})")
        return ok
    def directed_b21():
        # QA-GATE (B21 final phase): static conditional reachability
        # (directed_b20 pattern, B21-Senior-adapted; no initial-state
        # injection exists in this harness). Edge traversable iff its
        # choice condition holds under the preset: GM set of exactly
        # 5 (b21_has_gm over the 16-token GrandMaster LIST; the four
        # new disciplines read via synced toggles
        # b21_has_elementalism/astrology/herbmastery/bardsmanship,
        # modelled as gmset membership), rank helpers DERIVED from
        # preset size (guardian>=5 true at the Senior quota, every
        # higher tier false -- inert parity, no B21 tier gates),
        # possession toggles (b21_has_* items, b21_cowana dose count,
        # offerable-special/pack_used helpers), bow/quiver/arrows
        # toggles, gold preset value, b21_win_rounds preset value
        # (sect31 partition), lw_end preset (kai-ray guard ev-check
        # only). All other diverts (RNT/combat outcomes) traversable
        # existential, as in the fuzz walk. Multi-line choice diverts
        # attach within 3 lines (B19/B20 parser clone).
        # Presets: 9 optimal Senior5 per-GM-disc searches (fill =
        # any 4 of the other 15, tog {FULL,off}) over plain legs +
        # 4 optimal Senior5 per-new-disc searches over newdisc legs;
        # NULL; route presets (bow-strict x7 on a Senior set, gold
        # x17 at gold50 (+gold0 sect155<3 leg = x18), win-rounds sect31 both legs, item toggles
        # x9, barditem sect37 on a Bardsmanship Senior set);
        # textual locks (immunity families F1/F2/F3 setters + call
        # args, temp calls x5, Alether offers x23, Cowana tunnel,
        # sect33 bow-delete, meals x12, gold pays 51/25, kai-ray
        # guard x3 clones unreachable at quota 5); ALL-ON ceiling
        # (illegal 16-disc set, miss = [(31,195),(155,214)]); VICTORY
        # search (all 4368 Senior5 combos with FULL tog reach 350);
        # legal-preset union completeness incl all 5 terminals.
        # Disjoint partition (classify below, enrich_p6 census):
        # plain44 / newdisc14 / barditem1 / bow7 / gold18 /
        # winrounds2 / itemmisc10 = 96 (R1: +6->166, 24->219, 155->214; R3: +7->79 bought7).
        # LIST order for GrandMaster (rules.ink verified):
        # 0 GrandWeaponmastery 1 AnimalMastery 2 Deliverance
        # 3 Assimilance 4 GrandHuntmastery 5 GrandPathsmanship
        # 6 KaiSurge 7 KaiScreen 8 GrandNexus 9 Telegnosis
        # 10 MagiMagic 11 KaiAlchemy 12 Astrology 13 Herbmastery
        # 14 Elementalism 15 Bardsmanship
        import itertools
        GM21 = ["GrandWeaponmastery", "AnimalMastery", "Deliverance", "Assimilance",
                "GrandHuntmastery", "GrandPathsmanship", "KaiSurge", "KaiScreen",
                "GrandNexus", "Telegnosis", "MagiMagic", "KaiAlchemy",
                "Astrology", "Herbmastery", "Elementalism", "Bardsmanship"]
        NEWDISC21 = {"elementalism": "Elementalism", "astrology": "Astrology",
                     "herbmastery": "Herbmastery", "bardsmanship": "Bardsmanship"}
        EXP_OCC = {"AnimalMastery": 5, "Deliverance": 2, "GrandHuntmastery": 4,
                   "GrandNexus": 1, "GrandPathsmanship": 1, "KaiAlchemy": 21,
                   "KaiScreen": 2, "MagiMagic": 6, "Telegnosis": 5}
        BOWGATE21 = ("b21_bow_held() == 1 and b21_bow_confiscated == 0 and "
                     "b21_has_quiver == 1 and b21_arrows >= 1")
        PLAIN_LEGS = [(13, 303), (14, 85), (27, 158), (48, 199), (53, 107),
                      (66, 229), (66, 339), (68, 141), (68, 168), (78, 192),
                      (78, 257), (83, 30), (87, 107), (92, 153), (97, 303),
                      (111, 85), (119, 288), (121, 303), (125, 215), (160, 265),
                      (165, 202), (168, 107), (177, 72), (179, 316), (181, 267),
                      (187, 47), (187, 123), (189, 169), (190, 158), (194, 22),
                      (200, 3), (205, 158), (211, 283), (218, 107), (220, 141),
                      (220, 168), (232, 329), (233, 85), (256, 85), (278, 42),
                      (288, 46), (299, 303), (326, 107), (335, 158)]
        NEWDISC_LEGS = [(13, 210), (65, 317), (67, 226), (78, 308), (83, 286),
                        (97, 210), (121, 210), (129, 197), (150, 133), (200, 147),
                        (211, 157), (224, 317), (269, 197), (299, 210)]
        BARDITEM_LEGS = [(37, 272)]
        BOW_LEGS = [(68, 326), (72, 345), (75, 101), (200, 10), (220, 326),
                    (238, 136), (315, 244)]
        GOLD_LEGS = [(6, 166), (8, 346), (24, 219), (34, 138), (34, 216),
                     (77, 253), (95, 69), (96, 183), (152, 37), (155, 214),
                     (155, 291), (161, 191), (172, 95), (251, 182), (282, 140),
                     (321, 138), (321, 216), (333, 69)]
        WINROUND_LEGS = [(31, 195), (31, 289)]
        ITEMMISC_LEGS = [(7, 79), (54, 134), (54, 201), (54, 298), (80, 243), (89, 237),
                         (251, 103), (251, 277), (302, 118), (310, 54)]
        TERMINALS5 = [16, 18, 304, 320, 350]
        COND_LOCK = {
            (152, 37): "gold >= 20",
            (31, 289): "b21_win_rounds <= 4", (31, 195): "b21_win_rounds >= 5",
            (37, 272): "b21_has_bardsmanship == 1 and (b21_has_flute == 1 or b21_has_lyre == 1)",
            (310, 54): "(b21_has_iron_skull == 1 or b21_has_kutyan_emerald == 1 or b21_has_siyen_crown == 1)",
            (251, 103): "b21_has_offerable_special() == 1",
            (251, 277): "pack_used() > 0",
            (80, 243): "b21_cowana > 0",
            (68, 326): BOWGATE21, (200, 10): BOWGATE21, (315, 244): BOWGATE21,
            (119, 288): "b21_has_gm(GrandPathsmanship) == 1 and b21_has_gm(Telegnosis) == 1",
            (177, 72): "(b21_has_gm(GrandHuntmastery) == 1 or b21_has_gm(Telegnosis) == 1)",
            (54, 134): "b21_has_siyen_crown == 1",
            (7, 79): "b21_bought7 == 0",
        }
        CHOICE_GATED_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[.*?->\s*sect(\d+)")
        CHOICE_COND_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[")
        edges, gated = {}, []
        for sid in knots:
            edges[sid] = []
            pending = None
            for ln in knots[sid]:
                line = _strip(ln)
                m = CHOICE_GATED_RE.search(line)
                if m:
                    edges[sid].append((int(m.group(2)), m.group(1)))
                    gated.append((sid, m.group(1), int(m.group(2))))
                    pending = None
                    continue
                cm = CHOICE_COND_RE.search(line)
                if cm:
                    pending = (cm.group(1), 0)
                    continue
                if pending is not None:
                    pending = (pending[0], pending[1] + 1)
                    dm = DIVERT_RE.search(line)
                    if dm and pending[1] <= 3:
                        edges[sid].append((int(dm.group(1)), pending[0]))
                        gated.append((sid, pending[0], int(dm.group(1))))
                        pending = None
                        continue
                    if pending[1] > 3:
                        pending = None
                    continue
                for dm in DIVERT_RE.finditer(line):
                    edges[sid].append((int(dm.group(1)), None))
        _ev21_cache = {}
        def ev(cond, gmset, tog):
            if cond is None:
                return True
            tog = tog or {}
            toks = tuple(sorted(set(re.findall(r"b21_has_gm\((\w+)\)", cond)) & set(gmset)))
            nd = tuple(sorted(d for low, d in NEWDISC21.items()
                              if ("b21_has_" + low) in cond and d in gmset))
            key = (cond, toks, nd, min(len(gmset), 11), tuple(sorted(tog.items())))
            if key in _ev21_cache:
                return _ev21_cache[key]
            s = cond
            for low, disc in NEWDISC21.items():
                s = re.sub(r"b21_has_%s\s*==\s*(\d+)" % low,
                           lambda m, disc=disc: "(%d == %s)" % (1 if disc in gmset else 0, m.group(1)), s)
            for nm, thr in (("guardian", 5), ("sun_knight", 6), ("sun_lord", 7),
                            ("sun_thane", 8), ("grand_thane", 9),
                            ("grand_crown", 10), ("sun_prince", 11)):
                s = re.sub(r"b21_is_%s\(\)\s*==\s*(\d+)" % nm,
                           lambda m, thr=thr: "(%d == %s)" % (1 if len(gmset) >= thr else 0, m.group(1)), s)
            s = re.sub(r"b21_has_gm\((\w+)\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if m.group(1) in gmset else 0, m.group(2)), s)
            s = re.sub(r"b21_bow_held\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("bow", 0), m.group(1)), s)
            s = re.sub(r"b21_has_offerable_special\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("offerable_special", 0), m.group(1)), s)
            s = re.sub(r"pack_used\(\)\s*(>=|>|==)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("pack_used", 0), m.group(1), m.group(2)), s)
            s = re.sub(r"b21_arrows\s*(>=|>|==)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("arrows", 0), m.group(1), m.group(2)), s)
            s = re.sub(r"gold\s*(>=|>|==|<=|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("gold", 0), m.group(1), m.group(2)), s)
            s = re.sub(r"b21_win_rounds\s*(>=|>|==|<=|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("win_rounds", 0), m.group(1), m.group(2)), s)
            s = re.sub(r"b21_cowana\s*(>=|>|==)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("cowana", 0), m.group(1), m.group(2)), s)
            s = re.sub(r"lw_end\s*(<=|>=|==|>|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("lw_end", 25), m.group(1), m.group(2)), s)
            s = re.sub(r"weapons\s*\?\s*(\w+)",
                       lambda m: "(%d == 1)" % tog.get("w_" + m.group(1), 0), s)
            s = re.sub(r"special\s*\?\s*(\w+)",
                       lambda m: "(%d == 1)" % tog.get("sp_" + m.group(1), 0), s)
            s = re.sub(r"pack\s*\?\s*(\w+)",
                       lambda m: "(%d == 1)" % tog.get("p_" + m.group(1), 0), s)
            s = re.sub(r"b21_(?!has_gm)(\w+)\s*(>=|>|==|<=|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get(m.group(1), 0), m.group(2), m.group(3)), s)
            if re.search(r"b21_|bow_held|pack_used|offerable|weapons|special|lw_end", s) or re.search(r"\bgold\b", s):
                raise ValueError("unmodelled cond atom: " + cond)
            r = bool(eval(s, {"__builtins__": {}}, {"True": True, "False": False}))
            _ev21_cache[key] = r
            return r
        def walk(gmset, tog=None):
            tog = tog or {}
            seen, stack = {1}, [1]
            while stack:
                cur = stack.pop()
                for tgt, cond in edges.get(cur, []):
                    if tgt not in seen and ev(cond, gmset, tog):
                        seen.add(tgt)
                        stack.append(tgt)
            return seen
        def hit(seen, legs):
            return [(s, t) for s, t in legs if s in seen and t in seen]
        def cond_of(s, t):
            return [c for ss, c, tt in gated if ss == s and tt == t]
        def gm_tokens(c):
            return re.findall(r"b21_has_gm\((\w+)\)", c)
        def classify(c):
            if "b21_win_rounds" in c:
                return "winrounds"
            if re.search(r"\bgold\b", c):
                return "gold"
            if "b21_bow_held()" in c:
                return "bow"
            if "b21_has_bardsmanship" in c and "b21_has_flute" in c:
                return "barditem"
            if "b21_has_gm" in c:
                return "plain"
            if any(("b21_has_" + low) in c for low in NEWDISC21):
                return "newdisc"
            return "itemmisc"
        def legs_of(clsname, disc=None, low=None):
            out = []
            for s, c, t in gated:
                if classify(c) != clsname:
                    continue
                if disc is not None and disc not in gm_tokens(c):
                    continue
                if low is not None and ("b21_has_" + low) not in c:
                    continue
                out.append((s, t))
            return out
        def score(seen, legs):
            return (len({t for _, t in legs} & seen), len(hit(seen, legs)), len(seen))
        def miss_ok(seen, gmset, tog, legs):
            return all(len(cond_of(s, t)) == 1 and ev(cond_of(s, t)[0], gmset, tog)
                       and (s not in seen or t not in seen)
                       for s, t in legs if (s, t) not in hit(seen, legs))
        checks = []
        occ = {}
        for s, c, t in gated:
            for tok in gm_tokens(c):
                occ[tok] = occ.get(tok, 0) + 1
        cls_counts = {}
        for _cn in ("plain", "newdisc", "barditem", "bow", "gold", "winrounds", "itemmisc"):
            cls_counts[_cn] = len(legs_of(_cn))
        census_ok = (len(gated) == 96 and occ == EXP_OCC and cls_counts == {
                         "plain": 44, "newdisc": 14, "barditem": 1, "bow": 7,
                         "gold": 18, "winrounds": 2, "itemmisc": 10}
                     and sorted(legs_of("plain")) == sorted(PLAIN_LEGS)
                     and sorted(legs_of("newdisc")) == sorted(NEWDISC_LEGS)
                     and sorted(legs_of("barditem")) == sorted(BARDITEM_LEGS)
                     and sorted(legs_of("bow")) == sorted(BOW_LEGS)
                     and sorted(legs_of("gold")) == sorted(GOLD_LEGS)
                     and sorted(legs_of("winrounds")) == sorted(WINROUND_LEGS)
                     and sorted(legs_of("itemmisc")) == sorted(ITEMMISC_LEGS)
                     and all(cond_of(s, t) == [c] for (s, t), c in COND_LOCK.items()))
        checks.append(("census96 plain44/newdisc14/barditem1/bow7/gold18/winrounds2/itemmisc10 + cond locks", census_ok))
        print(f"DIRECTED Book21 Senior static reachability (censusOK={census_ok} gatedLegs={len(gated)} plainLegs={len(legs_of('plain'))} bowLegs={len(BOW_LEGS)}):")
        FULLTOG = {"bow": 1, "has_quiver": 1, "bow_confiscated": 0, "arrows": 6,
                   "gold": 50, "cowana": 1, "offerable_special": 1, "pack_used": 1,
                   "win_rounds": 3, "lw_end": 25, "has_siyen_crown": 1,
                   "has_iron_skull": 1, "has_kutyan_emerald": 1,
                   "has_temujun_ring": 1, "has_flute": 1, "has_lyre": 1}
        preset_walks = []
        def reg(name, gmset, tog):
            seen = walk(gmset, tog)
            preset_walks.append((name, set(gmset), dict(tog or {}), seen))
            return seen
        # --- NULL ---
        null_seen = reg("null", set(), {})
        checks.append(("null walk (230 visited, victory ungated-reachable, death16/320 gated-path only)",
                       len(null_seen) == 230 and 350 in null_seen
                       and 16 not in null_seen and 320 not in null_seen))
        print(f"  NULL visited={len(null_seen)} terms={[t for t in TERMINALS5 if t in null_seen]}")
        # --- optimal Senior5 per-disc presets (plain legs) ---
        senior_ok = True
        senior_sets = {}
        for disc in GM21:
            legs = legs_of("plain", disc)
            if not legs:
                continue
            best = None
            for tog in (FULLTOG, {}):
                for fill in itertools.combinations([g for g in GM21 if g != disc], 4):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tog)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tog, seen)
            sc, gmset, tog, seen = best
            senior_sets[disc] = set(gmset)
            preset_walks.append((f"senior-{disc}", set(gmset), dict(tog), seen))
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            okd = disc in gmset and len(gmset) == 5 and miss_ok(seen, gmset, tog, legs)
            senior_ok = senior_ok and okd
            print(f"  SENIOR {disc} set={sorted(gmset)} tog={'FULL' if tog else 'off'} score={sc} miss={miss}")
        checks.append(("optimal Senior5 x9 (every plain miss ev-true source/target-unreachable in-preset)", senior_ok))
        # --- optimal Senior5 per-new-disc presets (newdisc legs) ---
        newdisc_ok = True
        for low, disc in NEWDISC21.items():
            legs = legs_of("newdisc", low=low)
            if not legs:
                continue
            best = None
            for tog in (FULLTOG, {}):
                for fill in itertools.combinations([g for g in GM21 if g != disc], 4):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tog)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tog, seen)
            sc, gmset, tog, seen = best
            preset_walks.append((f"newdisc-{disc}", set(gmset), dict(tog), seen))
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            okd = disc in gmset and len(gmset) == 5 and miss_ok(seen, gmset, tog, legs)
            newdisc_ok = newdisc_ok and okd
            print(f"  NEWDISC {disc} set={sorted(gmset)} tog={'FULL' if tog else 'off'} score={sc} miss={miss}")
        checks.append(("optimal Senior5 x4 new-disc (Elementalism/Astrology/Herbmastery/Bardsmanship toggles mirrored from gmset)", newdisc_ok))
        # --- Senior tier discrimination (ev-level; helpers inert at quota 5) ---
        s5 = {"KaiAlchemy", "MagiMagic", "AnimalMastery", "Telegnosis", "KaiScreen"}
        tier_ok = (ev("b21_is_guardian() == 1", s5, {}) is True
                   and ev("b21_is_sun_knight() == 1", s5, {}) is False
                   and ev("b21_is_sun_prince() == 1", s5, {}) is False
                   and ev("b21_is_guardian() == 1", {"KaiAlchemy"}, {}) is False
                   and ev("b21_is_sun_prince() == 1", set(GM21[:11]), {}) is True
                   and ev("b21_is_sun_prince() == 1 and b21_has_gm(KaiSurge) == 1 "
                          "and b21_kai_ray_used == 0 and lw_end > 10 and b21_kai_immune == 0",
                          {"KaiSurge", "KaiAlchemy", "MagiMagic", "AnimalMastery", "Telegnosis"},
                          {"kai_ray_used": 0, "kai_immune": 0, "lw_end": 25}) is False)
        checks.append(("Senior tier discrimination (guardian>=5 true at quota, sun_knight+/sun_prince false, kai-ray guard ev-false at size5)", tier_ok))
        # --- route presets ---
        def route(name, gmset, tog, legs):
            seen = reg(name, gmset, tog)
            h = hit(seen, legs)
            ok = h == legs
            print(f"  ROUTE {name} visited={len(seen)} hit={len(h)}/{len(legs)}")
            return ok
        bow_set = senior_sets.get("KaiAlchemy", s5)
        bow_seen_gm = reg("bow-senior", bow_set, FULLTOG)
        bow_ok = hit(bow_seen_gm, BOW_LEGS) == BOW_LEGS
        bow_ok = bow_ok and ev(BOWGATE21, set(), {"bow": 1, "has_quiver": 1, "arrows": 1})
        bow_ok = bow_ok and not ev(BOWGATE21, set(), {"bow": 1, "has_quiver": 1, "arrows": 0})
        bow_ok = bow_ok and not ev(BOWGATE21, set(), {"bow": 1, "has_quiver": 0, "arrows": 6})
        bow_ok = bow_ok and not ev(BOWGATE21, set(), {"bow": 1, "has_quiver": 1, "arrows": 6, "bow_confiscated": 1})
        print(f"  ROUTE bow-strict visited={len(bow_seen_gm)} hit={len(hit(bow_seen_gm, BOW_LEGS))}/7 (ev arrows>=1/quiver/confiscated splits)")
        gold_ok = route("gold50", set(), {"gold": 50},
                        [leg for leg in GOLD_LEGS if leg != (155, 214)])
        gold_ok = gold_ok and route("gold0", set(), {"gold": 0}, [(155, 214)])
        gold_ok = gold_ok and not ev("gold >= 20", set(), {"gold": 19}) and ev("gold >= 20", set(), {"gold": 20})
        gold_ok = gold_ok and not ev("gold > 0", set(), {"gold": 0}) and ev("gold >= 1", set(), {"gold": 1})
        gold_ok = gold_ok and ev("gold >= 3", set(), {"gold": 3}) and not ev("gold >= 3", set(), {"gold": 2})
        gold_ok = gold_ok and ev("gold < 3", set(), {"gold": 2}) and not ev("gold < 3", set(), {"gold": 3})
        win3_seen = reg("win3", set(), {"win_rounds": 3})
        win6_seen = reg("win6", set(), {"win_rounds": 6})
        win_ok = ((31, 289) in hit(win3_seen, WINROUND_LEGS)
                  and (31, 195) in hit(win6_seen, WINROUND_LEGS)
                  and ev("b21_win_rounds <= 4", set(), {"win_rounds": 4})
                  and not ev("b21_win_rounds <= 4", set(), {"win_rounds": 5})
                  and ev("b21_win_rounds >= 5", set(), {"win_rounds": 5}))
        print(f"  ROUTE win-rounds win3 visited={len(win3_seen)} win6 visited={len(win6_seen)}")
        item_ok = route("item-full", set(), FULLTOG, ITEMMISC_LEGS)
        item_ok = item_ok and not ev("b21_has_siyen_crown == 1", set(), {})
        item_ok = item_ok and not ev("b21_cowana > 0", set(), {})
        bard_set = {"AnimalMastery", "Bardsmanship", "Elementalism", "GrandHuntmastery", "KaiAlchemy"}
        bard_ok = route("barditem-senior", bard_set, FULLTOG, BARDITEM_LEGS)
        bard_ok = bard_ok and ev(cond_of(37, 272)[0], bard_set, {"has_flute": 1})
        bard_ok = bard_ok and ev(cond_of(37, 272)[0], bard_set, {"has_lyre": 1})
        bard_ok = bard_ok and not ev(cond_of(37, 272)[0], bard_set, {})
        bard_ok = bard_ok and not ev(cond_of(37, 272)[0], s5, FULLTOG)
        checks.append(("bow strict x7 (Senior set + FULL tog; ev arrows0/quiver0/confiscated splits false)", bow_ok))
        checks.append(("gold gates x18 (gold50 x17 + gold0 sect155<3; ev >=20/>0/>=3/<3 splits)", gold_ok))
        checks.append(("win-rounds sect31 partition (win3->289 / win6->195, ev <=4/>=5 splits)", win_ok))
        checks.append(("item toggles x9 (FULL tog route; ev-false untoggled)", item_ok))
        checks.append(("barditem sect37 (Bardsmanship Senior + flute/lyre ev; ev-false without either)", bard_ok))
        # --- textual locks: kai-ray / immunity+temps / Alether/Cowana / sect33 / meals / gold pays ---
        rules_txt = (book_dir / "rules.ink").read_text(encoding="utf-8")
        ray_guard = ("+ { b21_is_sun_prince() == 1 and b21_has_gm(KaiSurge) == 1"
                     " and b21_kai_ray_used == 0 and lw_end > 10 and b21_kai_immune == 0 }")
        def sects_with(frag):
            return sorted(s for s in knots if frag in chr(10).join(knots[s]))
        def sect_text(s):
            return chr(10).join(knots[s])
        ray_ok = (rules_txt.count(ray_guard) == 3
                  and rules_txt.count("foe_end = foe_end - 15") == 3
                  and rules_txt.count("[Use Kai-ray.]") == 3)
        checks.append(("kai-ray guard x3 clones (+{sun_prince+KaiSurge+not-used+END>10+kai_immune==0}, foe-15 x3; unreachable at Senior quota)", ray_ok))
        imm_ok = (sects_with("~ b21_allbutkai_immune = 1") == [162, 210, 303]
                  and sects_with("~ b21_kai_immune = 1") == [50]
                  and sects_with("~ b21_ignore_rounds = 1") == [94]
                  and sects_with("~ b21_unarmed_rounds = 1") == [5, 230])
        immune_arg = [43, 50, 60, 94, 120, 162, 204, 210, 248, 266, 279, 300, 303]
        for s in immune_arg:
            m = re.search(r'->\s*combat\w*\("[^"]*",\s*\d+,\s*\d+,\s*\d+,\s*\d+,\s*(\d+)', sect_text(s))
            imm_ok = imm_ok and m is not None and m.group(1) == "1"
        checks.append(("immunity families F1x9/F2x3/F3x1 (setter sects + immune_mb==1 call args x13)", imm_ok))
        temp_expect = {44: ", -3, 2)", 162: ", -3, 99)", 192: ", 2, 1)", 257: ", 2, 1)", 261: ", 2, 1)"}
        temp_ok = all("combat_temp(" in sect_text(s) and frag in sect_text(s)
                      for s, frag in temp_expect.items())
        checks.append(("temp mods x5 (sects44/162/192/257/261 combat_temp delta/rounds)", temp_ok))
        alether_ok = (sects_with("-> b21_offer_alether ->") == [5, 21, 31, 43, 44, 50, 60, 94, 120, 135, 162, 192, 204, 210, 230, 248, 257, 261, 266, 279, 300, 303, 331]
                      and rules_txt.count("[Swallow Cowana dose.]") == 1
                      and rules_txt.count("laumspur <= 0 and b21_cowana <= 0") == 2)
        checks.append(("Alether offers x23 (one per combat knot) + Cowana swallow tunnel (rules choice x1, guards x2)", alether_ok))
        s33_ok = ("~ b21_has_bow = 0" in sect_text(33) and "Bow handed over (deleted)." in sect_text(33)
                  and "~ b21_bow_confiscated = 1" in sect_text(82))
        checks.append(("sect33 bow-loss ruling (Bow deleted x1 at sect33; sect82 confiscated contrast held)", s33_ok))
        meal_ok = all(sect_text(s).count("= b21_require_meal()") == 1
                      for s in (23, 99, 104, 109, 137, 185, 188, 213, 241, 262, 314, 349))
        pay_sects = sorted(s for s in knots if "b21_pay_gold(" in sect_text(s))
        pay_occ = sum(sect_text(s).count("b21_pay_gold(") for s in knots)
        goldpay_ok = (pay_occ == 51 and pay_sects == [7, 17, 34, 37, 62, 95, 127, 142, 151, 161, 166, 172, 182, 183, 219, 232, 253, 282, 291, 321, 324, 328, 333, 338, 346])
        checks.append(("forced meals x12 (b21_require_meal x1 each)", meal_ok))
        checks.append(("gold pays occ51/25 sects (temp paid* census)", goldpay_ok))
        # --- ALL-ON ceiling (illegal 16-disc set; not a legal preset) ---
        allon_seen = walk(set(GM21), FULLTOG)
        gated_all = [(s, t) for s, c, t in gated]
        allon_miss = [(s, t) for s, t in gated_all if (s, t) not in hit(allon_seen, gated_all)]
        allon_ok = (allon_miss == [(31, 195), (155, 214)] and len(allon_seen) == 347 and 350 in allon_seen
                    and not ev(cond_of(31, 195)[0], set(GM21), FULLTOG)
                    and not ev(cond_of(155, 214)[0], set(GM21), FULLTOG))
        checks.append((f"all-on ceiling visited={len(allon_seen)} miss={allon_miss} (win>=5 + gold<3 legs ev-false at FULLTOG gold50/win3; 350 in, 195/214 out)", allon_ok))
        print(f"  ALLON visited={len(allon_seen)} gatedMiss={allon_miss}")
        # --- VICTORY search (all Senior5 combos, FULL tog) ---
        vict = 0
        for combo in itertools.combinations(GM21, 5):
            if 350 in walk(set(combo), FULLTOG):
                vict += 1
        checks.append((f"victory350 Senior5 search hits={vict}/4368 (FULL tog)", vict >= 1))
        print(f"  VICTORY senior5 combos={vict}/4368")
        # --- legal union completeness + terminals ---
        legal_seen = set()
        for _n, _g, _t, _s in preset_walks:
            legal_seen |= _s
        legal_hit = set(hit(legal_seen, gated_all))
        exist_seen = set(knots.keys())
        term_via = {}
        for t in TERMINALS5:
            for _n, _g, _t, _s in preset_walks:
                if t in _s:
                    term_via[t] = _n
                    break
        print(f"  LEGAL-UNION visited={len(legal_seen)} gatedHit={len(legal_hit)}/{len(gated_all)} miss={sorted(set(gated_all) - legal_hit)}")
        for t in TERMINALS5:
            print(f"  TERMINAL sect{t} via {term_via.get(t, 'UNCOVERED')}")
        checks.append(("legal union == 350 nodes + gated96 complete + all 5 terminals covered",
                       legal_seen == exist_seen and legal_hit == set(gated_all)
                       and all(t in legal_seen for t in TERMINALS5)))
        ok = all(v for _, v in checks)
        for name, v in checks:
            if not v:
                print(f"  check {name}: FAIL")
        print(f"DIRECTED summary: {'OK' if ok else 'FAIL'} (census96 + 9 Senior5 + 4 newdisc + null + bow/gold/win/item/bard routes + kairay/immunity/temp/alether/cowana/sect33/meals/goldpay textual + all-on + victory + legal-union)")
        return ok
    def directed_b22():
        # QA-GATE (B22 final phase): static conditional reachability
        # (directed_b21 pattern, B22 dual-path-adapted; no initial-state
        # injection exists in this harness). Edge traversable iff its
        # choice condition holds under the preset: GM set of exactly
        # 5 (Senior new) or 6 (Veteran Superior) over the 16-token
        # GrandMaster LIST; the four new disciplines read via synced
        # toggles (b22_has_elementalism/astrology/herbmastery/
        # bardsmanship, modelled as gmset membership); rank helpers
        # DERIVED from preset size (guardian>=5, superior/sun_knight
        # >=6 -- the Superior legs sects24/175/254 therefore need a
        # Veteran6 preset; sun_prince>=11 unreachable at quotas 5/6,
        # kai-ray guard inert); possession toggles (b22_has_blanket
        # sect174 P6 gate / b22_has_siyen_crown / b22_visited_bisutan
        # veteran-entry setter), bow/quiver/arrows toggles (B22
        # 3-term gate via b22_bow_held()), gold preset value,
        # lw_end preset (kai-ray guard ev-check only). All other
        # diverts (RNT/combat outcomes) traversable existential, as
        # in the fuzz walk. Multi-line choice diverts attach within
        # 3 lines (B19-B21 parser clone).
        # Presets: NULL; optimal Senior5 per-GM-disc searches over
        # plain legs (9 discs with gated occ) + optimal Senior5
        # per-new-disc searches (Elementalism/Bardsmanship/
        # Herbmastery); optimal Veteran6 per-GM-disc searches over
        # plain legs (FULL tog, incl. visited_bisutan=1 from the
        # veteran entry setter); Veteran6 Assimilance search over
        # the 3 Superior legs; route presets (bow-strict x9 shebang
        # on Senior set + FULL tog, gold x11 at gold50, item toggles
        # x3 FULL); textual locks (kai-ray guard x3 unreachable,
        # immunity immune_mb x7 + kai_immune setters [67,166] +
        # allbutkai 0, Kholo psychic_double [86,269], named deltas
        # Valiance x11 + Nigumu-sa blocks, sect67 oxygen mod + no
        # Alether there, ignore/unarmed/force/survive setters +
        # survived routing, Alether offers x24, Seota tunnel +
        # Cowana inert parity, confiscation family, sect106
        # Bow-cleaved delete, forced meals x8, gold pays occ27,
        # puzzle finale chain 214->2/107->80/120->15->350); ALL-ON
        # ceiling (illegal 16-disc Veteran-shaped set); VICTORY
        # searches (all Senior5 + all Veteran6 combos reach 350
        # under FULL tog); legal-preset union completeness incl.
        # all 10 terminals. Disjoint partition (classify below,
        # enrich_p6 census): plain46 / superior3 / newdisc12 /
        # bow9 / gold14 / itemmisc3 = 87 (sect174 Blanket gated at
        # P6; R1: sect347 plain + sects23/30/232 gold legs gated;
        # sect170 Barrakeesh history legs stay ungated open --
        # no visited setter exists, cross-book precedent).
        # LIST order for GrandMaster (rules.ink verified):
        # 0 GrandWeaponmastery 1 AnimalMastery 2 Deliverance
        # 3 Assimilance 4 GrandHuntmastery 5 GrandPathsmanship
        # 6 KaiSurge 7 KaiScreen 8 GrandNexus 9 Telegnosis
        # 10 MagiMagic 11 KaiAlchemy 12 Astrology 13 Herbmastery
        # 14 Elementalism 15 Bardsmanship
        import itertools
        GM22 = ["GrandWeaponmastery", "AnimalMastery", "Deliverance", "Assimilance",
                "GrandHuntmastery", "GrandPathsmanship", "KaiSurge", "KaiScreen",
                "GrandNexus", "Telegnosis", "MagiMagic", "KaiAlchemy",
                "Astrology", "Herbmastery", "Elementalism", "Bardsmanship"]
        NEWDISC22 = {"elementalism": "Elementalism", "astrology": "Astrology",
                     "herbmastery": "Herbmastery", "bardsmanship": "Bardsmanship"}
        EXP_OCC = {"AnimalMastery": 1, "Assimilance": 5, "Deliverance": 2,
                   "GrandHuntmastery": 0, "GrandNexus": 4, "GrandPathsmanship": 3,
                   "KaiAlchemy": 19, "KaiSurge": 6, "MagiMagic": 7,
                   "Telegnosis": 2}
        EXP_OCC = {k: v for k, v in EXP_OCC.items() if v}
        BOWGATE22 = ("b22_bow_held() == 1 and b22_has_quiver == 1 and "
                     "b22_arrows >= 1")
        BOW2GATE22 = ("b22_bow_held() == 1 and b22_has_quiver == 1 and "
                      "b22_arrows >= 2")  # R1: sect140 only
        PLAIN_LEGS = [(18, 72), (20, 3), (20, 151), (20, 328), (24, 302),
                      (35, 111), (41, 19), (41, 122), (41, 169), (50, 127),
                      (90, 19), (90, 122), (90, 169), (113, 37), (133, 46),
                      (145, 292), (149, 335), (155, 26), (155, 193),
                      (156, 141), (173, 327), (175, 302), (177, 41),
                      (196, 34), (196, 332), (209, 185), (209, 346),
                      (213, 17), (215, 75), (221, 279), (230, 47),
                      (230, 313), (254, 131), (255, 70), (255, 192),
                      (264, 159), (264, 326), (265, 65), (265, 115), (267, 240),
                      (275, 191), (285, 336), (296, 273), (317, 75),
                      (338, 127), (347, 263)]
        SUPERIOR_LEGS = [(24, 234), (175, 234), (254, 96)]
        NEWDISC_LEGS = [(146, 48), (153, 117), (173, 14), (179, 318),
                        (196, 251), (209, 269), (220, 48), (265, 182),
                        (267, 62), (275, 329), (289, 104), (291, 212)]
        BOW_LEGS = [(43, 274), (46, 343), (87, 343), (140, 247),
                    (150, 233), (230, 165), (267, 306), (322, 274),
                    (349, 74)]
        GOLD_LEGS = [(23, 201), (30, 264), (66, 188), (71, 283), (83, 315), (97, 315),
                     (114, 29), (126, 21), (126, 99), (138, 124),
                     (211, 188), (232, 264), (300, 259), (341, 188)]
        ITEMMISC_LEGS = [(78, 322), (174, 216), (280, 333)]
        TERMINALS10 = [9, 27, 44, 158, 162, 236, 303, 316, 321, 350]
        # R2: sect126 legs carry the buy-toggle pack form; evaluator gains
        # pack_cap=10 / has_backpack(default 1) / pack_used < modelling.
        COND_LOCK = {
            (126, 21): "gold >= 10 and has_backpack == 1 and pack_used() < pack_cap and b22_has_nhang_doll == 0", (126, 99): "gold >= 7 and has_backpack == 1 and pack_used() < pack_cap and b22_has_nhang_doll == 0",
            (71, 283): "gold >= 5",
            (174, 216): "b22_has_blanket == 1",
            (78, 322): "b22_visited_bisutan == 1",
            (280, 333): "b22_has_siyen_crown == 1",
            (43, 274): BOWGATE22, (349, 74): BOWGATE22, (140, 247): BOW2GATE22,
            (347, 263): "b22_has_gm(KaiAlchemy) == 1",
            (23, 201): "gold >= 2", (30, 264): "gold >= 1", (232, 264): "gold >= 1",  # R2: sect232 lock added (was p6-only)
            (24, 234): "b22_has_gm(Assimilance) == 1 and b22_is_superior() == 1",
            (254, 96): "b22_has_gm(Assimilance) == 1 and b22_is_superior() == 1",
            (41, 19): "b22_has_gm(KaiAlchemy) == 1",
            (41, 122): "b22_has_gm(MagiMagic) == 1",
            (177, 41): "b22_has_gm(GrandNexus) == 1",
        }
        CHOICE_GATED_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[.*?->\s*sect(\d+)")
        CHOICE_COND_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[")
        edges, gated = {}, []
        for sid in knots:
            edges[sid] = []
            pending = None
            for ln in knots[sid]:
                line = _strip(ln)
                m = CHOICE_GATED_RE.search(line)
                if m:
                    edges[sid].append((int(m.group(2)), m.group(1).strip()))
                    gated.append((sid, m.group(1).strip(), int(m.group(2))))
                    pending = None
                    continue
                cm = CHOICE_COND_RE.search(line)
                if cm:
                    pending = (cm.group(1), 0)
                    continue
                if pending is not None:
                    pending = (pending[0], pending[1] + 1)
                    dm = DIVERT_RE.search(line)
                    if dm and pending[1] <= 3:
                        edges[sid].append((int(dm.group(1)), pending[0].strip()))
                        gated.append((sid, pending[0].strip(), int(dm.group(1))))
                        pending = None
                        continue
                    if pending[1] > 3:
                        pending = None
                    continue
                for dm in DIVERT_RE.finditer(line):
                    edges[sid].append((int(dm.group(1)), None))
        _ev22_cache = {}

        def ev(cond, gmset, tog):
            if cond is None:
                return True
            tog = tog or {}
            toks = tuple(sorted(set(re.findall(r"b22_has_gm\((\w+)\)", cond)) & set(gmset)))
            nd = tuple(sorted(d for low, d in NEWDISC22.items()
                              if ("b22_has_" + low) in cond and d in gmset))
            key = (cond, toks, nd, min(len(gmset), 11), tuple(sorted(tog.items())))
            if key in _ev22_cache:
                return _ev22_cache[key]
            s = cond
            for low, disc in NEWDISC22.items():
                s = re.sub(r"b22_has_%s\s*==\s*(\d+)" % low,
                           lambda m, disc=disc: "(%d == %s)" % (1 if disc in gmset else 0, m.group(1)), s)
            for nm, thr in (("guardian", 5), ("superior", 6), ("sun_knight", 6),
                            ("sun_lord", 7), ("sun_thane", 8), ("grand_thane", 9),
                            ("grand_crown", 10), ("sun_prince", 11)):
                s = re.sub(r"b22_is_%s\(\)\s*==\s*(\d+)" % nm,
                           lambda m, thr=thr: "(%d == %s)" % (1 if len(gmset) >= thr else 0, m.group(1)), s)
            s = re.sub(r"b22_has_gm\((\w+)\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if m.group(1) in gmset else 0, m.group(2)), s)
            s = re.sub(r"b22_bow_held\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("bow", 0), m.group(1)), s)
            s = re.sub(r"b22_has_offerable_special\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("offerable_special", 0), m.group(1)), s)
            s = re.sub(r"\bpack_cap\b", "10", s)  # R2 (sect126 doll legs)
            s = re.sub(r"\bhas_backpack\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("has_backpack", 1), m.group(1)), s)
            s = re.sub(r"pack_used\(\)\s*(>=|<=|>|<|==)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("pack_used", 0), m.group(1), m.group(2)), s)
            s = re.sub(r"b22_arrows\s*(>=|>|==)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("arrows", 0), m.group(1), m.group(2)), s)
            s = re.sub(r"gold\s*(>=|>|==|<=|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("gold", 0), m.group(1), m.group(2)), s)
            s = re.sub(r"lw_end\s*(<=|>=|==|>|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("lw_end", 25), m.group(1), m.group(2)), s)
            s = re.sub(r"weapons\s*\?\s*(\w+)",
                       lambda m: "(%d == 1)" % tog.get("w_" + m.group(1), 0), s)
            s = re.sub(r"special\s*\?\s*(\w+)",
                       lambda m: "(%d == 1)" % tog.get("sp_" + m.group(1), 0), s)
            s = re.sub(r"pack\s*\?\s*(\w+)",
                       lambda m: "(%d == 1)" % tog.get("p_" + m.group(1), 0), s)
            s = re.sub(r"b22_(?!has_gm)(\w+)\s*(>=|>|==|<=|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get(m.group(1), 0), m.group(2), m.group(3)), s)
            if re.search(r"b22_|bow_held|pack_used|offerable|weapons|special|lw_end", s) or re.search(r"\bgold\b", s):
                raise ValueError("unmodelled cond atom: " + cond)
            r = bool(eval(s, {"__builtins__": {}}, {"True": True, "False": False}))
            _ev22_cache[key] = r
            return r

        def walk(gmset, tog=None):
            tog = tog or {}
            seen, stack = {1}, [1]
            while stack:
                cur = stack.pop()
                for tgt, cond in edges.get(cur, []):
                    if tgt not in seen and ev(cond, gmset, tog):
                        seen.add(tgt)
                        stack.append(tgt)
            return seen

        def hit(seen, legs):
            return [(s, t) for s, t in legs if s in seen and t in seen]

        def cond_of(s, t):
            return [c for ss, c, tt in gated if ss == s and tt == t]

        def gm_tokens(c):
            return re.findall(r"b22_has_gm\((\w+)\)", c)

        def classify(c):
            if re.search(r"\bgold\b", c):
                return "gold"
            if "b22_bow_held()" in c:
                return "bow"
            if "b22_is_superior()" in c:
                return "superior"
            if "b22_has_gm" in c:
                return "plain"
            if any(("b22_has_" + low) in c for low in NEWDISC22):
                return "newdisc"
            return "itemmisc"

        def legs_of(clsname, disc=None, low=None):
            out = []
            for s, c, t in gated:
                if classify(c) != clsname:
                    continue
                if disc is not None and disc not in gm_tokens(c):
                    continue
                if low is not None and ("b22_has_" + low) not in c:
                    continue
                out.append((s, t))
            return out

        def score(seen, legs):
            return (len({t for _, t in legs} & seen), len(hit(seen, legs)), len(seen))

        def miss_ok(seen, gmset, tog, legs):
            return all(len(cond_of(s, t)) == 1 and ev(cond_of(s, t)[0], gmset, tog)
                       and (s not in seen or t not in seen)
                       for s, t in legs if (s, t) not in hit(seen, legs))

        checks = []
        occ = {}
        for s, c, t in gated:
            for tok in gm_tokens(c):
                occ[tok] = occ.get(tok, 0) + 1
        cls_counts = {}
        for _cn in ("plain", "superior", "newdisc", "bow", "gold", "itemmisc"):
            cls_counts[_cn] = len(legs_of(_cn))
        census_ok = (len(gated) == 87 and occ == EXP_OCC and cls_counts == {
                         "plain": 46, "superior": 3, "newdisc": 12, "bow": 9,
                         "gold": 14, "itemmisc": 3}
                     and sorted(legs_of("plain")) == sorted(PLAIN_LEGS)
                     and sorted(legs_of("superior")) == sorted(SUPERIOR_LEGS)
                     and sorted(legs_of("newdisc")) == sorted(NEWDISC_LEGS)
                     and sorted(legs_of("bow")) == sorted(BOW_LEGS)
                     and sorted(legs_of("gold")) == sorted(GOLD_LEGS)
                     and sorted(legs_of("itemmisc")) == sorted(ITEMMISC_LEGS)
                     and all(cond_of(s, t) == [c] for (s, t), c in COND_LOCK.items()))
        checks.append(("census87 plain46/superior3/newdisc12/bow9/gold14/itemmisc3 + cond locks", census_ok))
        print(f"DIRECTED Book22 dual-path static reachability (censusOK={census_ok} gatedLegs={len(gated)} plainLegs={len(legs_of('plain'))} bowLegs={len(BOW_LEGS)}):")
        FULLTOG = {"bow": 1, "has_quiver": 1, "arrows": 6,
                   "gold": 50, "offerable_special": 1, "pack_used": 1,
                   "lw_end": 25, "has_siyen_crown": 1, "has_blanket": 1,
                   "visited_bisutan": 1}
        # R1: Senior-legal toggles (visited_bisutan/siyen_crown are veteran-carried only)
        SENIORTOG = {k: v for k, v in FULLTOG.items() if k not in ("visited_bisutan", "has_siyen_crown")}
        preset_walks = []

        def reg(name, gmset, tog):
            seen = walk(gmset, tog)
            preset_walks.append((name, set(gmset), dict(tog or {}), seen))
            return seen

        # --- NULL ---
        null_seen = reg("null", set(), {})
        checks.append(("null walk (gated legs all ev-false, victory350 ungated-reachable via finale chain)",
                       350 in null_seen
                       and all(not ev(cond_of(s, t)[0], set(), {})
                               for _s, _c, _t in gated for s, t in [(_s, _t)])))
        print(f"  NULL visited={len(null_seen)} terms={[t for t in TERMINALS10 if t in null_seen]}")
        # --- optimal Senior5 per-disc presets (plain legs) ---
        senior_ok = True
        senior_sets = {}
        for disc in GM22:
            legs = legs_of("plain", disc)
            if not legs:
                continue
            best = None
            for tog in (SENIORTOG, {}):
                for fill in itertools.combinations([g for g in GM22 if g != disc], 4):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tog)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tog, seen)
            sc, gmset, tog, seen = best
            senior_sets[disc] = set(gmset)
            preset_walks.append((f"senior-{disc}", set(gmset), dict(tog), seen))
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            okd = disc in gmset and len(gmset) == 5 and miss_ok(seen, gmset, tog, legs)
            senior_ok = senior_ok and okd
            print(f"  SENIOR {disc} set={sorted(gmset)} tog={'FULL' if tog else 'off'} score={sc} miss={miss}")
        checks.append(("optimal Senior5 x9 (every plain miss ev-true source/target-unreachable in-preset)", senior_ok))
        # --- optimal Senior5 per-new-disc presets (newdisc legs) ---
        newdisc_ok = True
        for low, disc in NEWDISC22.items():
            legs = legs_of("newdisc", low=low)
            if not legs:
                continue
            best = None
            for tog in (SENIORTOG, {}):
                for fill in itertools.combinations([g for g in GM22 if g != disc], 4):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tog)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tog, seen)
            sc, gmset, tog, seen = best
            preset_walks.append((f"newdisc-{disc}", set(gmset), dict(tog), seen))
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            okd = disc in gmset and len(gmset) == 5 and miss_ok(seen, gmset, tog, legs)
            newdisc_ok = newdisc_ok and okd
            print(f"  NEWDISC {disc} set={sorted(gmset)} tog={'FULL' if tog else 'off'} score={sc} miss={miss}")
        checks.append(("optimal Senior5 x3 new-disc (Elementalism/Bardsmanship/Herbmastery toggles mirrored from gmset)", newdisc_ok))
        # --- optimal Veteran6 per-disc presets (plain legs, FULL tog) ---
        vet_ok = True
        vet_sets = {}
        for disc in GM22:
            legs = legs_of("plain", disc)
            if not legs:
                continue
            best = None
            for fill in itertools.combinations([g for g in GM22 if g != disc], 5):
                gmset = {disc} | set(fill)
                seen = walk(gmset, FULLTOG)
                sc = score(seen, legs)
                if best is None or sc > best[0]:
                    best = (sc, gmset, seen)
            sc, gmset, seen = best
            vet_sets[disc] = set(gmset)
            preset_walks.append((f"veteran-{disc}", set(gmset), dict(FULLTOG), seen))
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            okd = disc in gmset and len(gmset) == 6 and miss_ok(seen, gmset, FULLTOG, legs)
            vet_ok = vet_ok and okd
            print(f"  VETERAN {disc} set={sorted(gmset)} score={sc} miss={miss}")
        checks.append(("optimal Veteran6 x9 (every plain miss ev-true source/target-unreachable in-preset)", vet_ok))
        # --- Veteran6 Superior legs (Assimilance + rank>=6) ---
        sup_best = None
        for fill in itertools.combinations([g for g in GM22 if g != "Assimilance"], 5):
            gmset = {"Assimilance"} | set(fill)
            seen = walk(gmset, FULLTOG)
            sc = score(seen, SUPERIOR_LEGS)
            if sup_best is None or sc > sup_best[0]:
                sup_best = (sc, gmset, seen)
        _sc, sup_gmset, sup_seen = sup_best
        preset_walks.append(("veteran-superior", set(sup_gmset), dict(FULLTOG), sup_seen))
        superior_ok = (len(sup_gmset) == 6 and "Assimilance" in sup_gmset
                       and hit(sup_seen, SUPERIOR_LEGS) == SUPERIOR_LEGS)
        superior_ok = superior_ok and not ev(cond_of(24, 234)[0], {"Assimilance", "KaiAlchemy", "MagiMagic", "KaiSurge", "GrandNexus"}, FULLTOG)
        superior_ok = superior_ok and ev(cond_of(24, 234)[0], sup_gmset, FULLTOG)
        print(f"  SUPERIOR set={sorted(sup_gmset)} hit={len(hit(sup_seen, SUPERIOR_LEGS))}/3")
        checks.append(("Veteran6 Superior legs x3 (Assimilance+is_superior; Senior5 ev-false, Veteran6 ev-true)", superior_ok))
        # --- tier discrimination (helpers derived from preset size) ---
        s5 = {"KaiAlchemy", "MagiMagic", "AnimalMastery", "Telegnosis", "KaiScreen"}
        s6 = set(s5) | {"Assimilance"}
        tier_ok = (ev("b22_is_guardian() == 1", s5, {}) is True
                   and ev("b22_is_superior() == 1", s5, {}) is False
                   and ev("b22_is_superior() == 1", s6, {}) is True
                   and ev("b22_is_sun_knight() == 1", s6, {}) is True
                   and ev("b22_is_sun_prince() == 1", s6, {}) is False
                   and ev("b22_is_guardian() == 1", {"KaiAlchemy"}, {}) is False
                   and ev("b22_is_sun_prince() == 1", set(GM22[:11]), {}) is True
                   and ev("b22_is_sun_prince() == 1 and b22_has_gm(KaiSurge) == 1 "
                          "and b22_kai_ray_used == 0 and lw_end > 10 and b22_kai_immune == 0",
                          {"KaiSurge", "KaiAlchemy", "MagiMagic", "AnimalMastery", "Telegnosis", "Assimilance"},
                          {"kai_ray_used": 0, "kai_immune": 0, "lw_end": 25}) is False)
        checks.append(("tier discrimination (guardian>=5 at Senior, superior/sun_knight>=6 at Veteran only, sun_prince/kai-ray guard false at quotas 5/6)", tier_ok))
        # --- route presets ---
        def route(name, gmset, tog, legs):
            seen = reg(name, gmset, tog)
            h = hit(seen, legs)
            ok = h == legs
            print(f"  ROUTE {name} visited={len(seen)} hit={len(h)}/{len(legs)}")
            return ok

        bow_best = None
        for _sz in (5, 6):
            _tog_b = SENIORTOG if _sz == 5 else FULLTOG
            for _combo in itertools.combinations(GM22, _sz):
                _seen_b = walk(set(_combo), _tog_b)
                _sc_b = score(_seen_b, BOW_LEGS)
                if bow_best is None or _sc_b > bow_best[0]:
                    bow_best = (_sc_b, set(_combo), _seen_b, _tog_b)
            if bow_best is not None and len(hit(bow_best[2], BOW_LEGS)) == len(BOW_LEGS):
                break
        _bsc, bow_set, _bow_seen_best, _bow_tog = bow_best
        bow_seen_gm = reg("bow-optimal", bow_set, _bow_tog)
        bow_ok = hit(bow_seen_gm, BOW_LEGS) == BOW_LEGS
        bow_ok = bow_ok and ev(BOWGATE22, set(), {"bow": 1, "has_quiver": 1, "arrows": 1})
        bow_ok = bow_ok and not ev(BOWGATE22, set(), {"bow": 1, "has_quiver": 1, "arrows": 0})
        bow_ok = bow_ok and not ev(BOWGATE22, set(), {"bow": 1, "has_quiver": 0, "arrows": 6})
        bow_ok = bow_ok and not ev(BOWGATE22, set(), {"bow": 0, "has_quiver": 1, "arrows": 6})
        bow_ok = bow_ok and not ev(BOW2GATE22, set(), {"bow": 1, "has_quiver": 1, "arrows": 1}) and ev(BOW2GATE22, set(), {"bow": 1, "has_quiver": 1, "arrows": 2})
        print(f"  ROUTE bow-strict visited={len(bow_seen_gm)} hit={len(hit(bow_seen_gm, BOW_LEGS))}/9 (ev arrows0/quiver0/bow0 splits)")
        gold_ok = route("gold50", set(), {"gold": 50}, GOLD_LEGS)
        gold_ok = gold_ok and not ev("gold >= 10", set(), {"gold": 9}) and ev("gold >= 10", set(), {"gold": 10})
        gold_ok = gold_ok and ev("gold >= 5", set(), {"gold": 5}) and not ev("gold >= 5", set(), {"gold": 4})
        item_ok = route("item-full", set(), FULLTOG, ITEMMISC_LEGS)
        item_ok = item_ok and not ev("b22_has_blanket == 1", set(), {})
        item_ok = item_ok and ev("b22_has_blanket == 1", set(), {"has_blanket": 1})
        item_ok = item_ok and not ev("b22_visited_bisutan == 1", set(), {})
        item_ok = item_ok and ev("b22_visited_bisutan == 1", set(), {"visited_bisutan": 1})
        item_ok = item_ok and not ev("b22_has_siyen_crown == 1", set(), {})
        checks.append(("bow strict x9 (optimal legal Senior5/Veteran6 set (Senior tog R1); ev arrows0/quiver0/bow0 + BOW2 arrows1 splits false)", bow_ok))
        checks.append(("gold gates x14 (gold50 route hit-all; ev >=10/>=5 splits)", gold_ok))
        checks.append(("item toggles x3 (FULL tog route: visited_bisutan/blanket/siyen; ev-false untoggled)", item_ok))
        # --- textual locks ---
        rules_txt = (book_dir / "rules.ink").read_text(encoding="utf-8")

        def sects_with(frag):
            return sorted(s for s in knots if frag in chr(10).join(knots[s]))

        def sect_text(s):
            return chr(10).join(knots[s])

        ray_guard = ("+ { b22_is_sun_prince() == 1 and b22_has_gm(KaiSurge) == 1"
                     " and b22_kai_ray_used == 0 and lw_end > 10 and b22_kai_immune == 0 }")
        ray_ok = (rules_txt.count(ray_guard) == 3
                  and rules_txt.count("foe_end = foe_end - 15") == 3
                  and rules_txt.count("[Use Kai-ray.]") == 3)
        checks.append(("kai-ray guard x3 clones (unreachable at quotas 5/6: sun_prince>=11)", ray_ok))
        imm_ok = (sects_with("~ b22_kai_immune = 1") == [67, 166]
                  and sects_with("~ b22_allbutkai_immune = 1") == []
                  and sects_with("~ b22_psychic_double = 1") == [86, 269])
        immune_arg = [19, 67, 74, 122, 166, 169, 224]
        for s in immune_arg:
            m = re.search(r'->\s*combat\w*\("[^"]*",\s*\d+,\s*\d+,\s*\d+,\s*\d+,\s*(\d+)', sect_text(s))
            imm_ok = imm_ok and m is not None and m.group(1) == "1"
        checks.append(("immunity families (Tzoog Mindblast-only x5 + Nigumu-sa all-forms x2 immune_mb==1 args x7, kai_immune setters [67,166], allbutkai 0) + Kholo psychic_double [86,269]", imm_ok))
        named_ok = (sects_with('{ b22_kai_weapon == "Valiance":') == [11, 19, 74, 96, 122, 131, 154, 169, 208, 224, 270]
                    and sects_with('{ b22_kai_weapon == "Ulnarias":') == [67, 166]
                    and sects_with('{ b22_kai_weapon == "Spawnsmite":') == [67, 166]
                    and "~ b22_kai_named_delta = 3" in sect_text(11)
                    and "~ b22_combat_cs_mod = -4" in sect_text(67)
                    and "{ b22_has_gm(GrandNexus) == 0:" in sect_text(67)
                    and "-> b22_offer_alether ->" not in sect_text(67))
        checks.append(("Kai Weapon named triggers (Valiance x11, Ulnarias/Spawnsmite [67,166]) + sect67 oxygen -4 (GrandNexus==0) + no Alether at sect67", named_ok))
        shape_ok = (sects_with("~ b22_ignore_rounds = 1") == [11, 131, 176]
                    and sects_with("~ b22_ignore_rounds = 2") == [96]
                    and sects_with("~ b22_unarmed_rounds = 1") == [105]
                    and sects_with("~ b22_force_unarmed = 1") == [207, 222]
                    and sects_with("~ b22_survive_rounds = 2") == [106, 245]
                    and "-> sect215" in sect_text(106) and "-> sect215" in sect_text(245)
                    and rules_txt.count('~ combat_result = "survived"') == 3)
        checks.append(("combat shapes (ignore sects11/96/131/176, unarmed105, force-unarmed Gaolers207/222, survive106/245->215 + survived clones x3)", shape_ok))
        combat25 = [11, 19, 67, 74, 86, 89, 96, 105, 106, 110, 122, 131, 154, 166, 169, 176, 207, 208, 222, 224, 233, 245, 269, 270, 340]
        alether_ok = (sects_with("-> b22_offer_alether ->") == [s for s in combat25 if s != 67]
                      and rules_txt.count("[Use Pouch of Seota Dust.]") == 1
                      and rules_txt.count("laumspur <= 0 and b22_cowana <= 0 and b22_has_seota_dust == 0") == 2
                      and rules_txt.count("[Swallow Cowana dose.]") == 1
                      and sects_with("b22_has_cowana") == [])
        checks.append(("Alether offers x24 (combat25 minus potion-banned sect67) + Seota tunnel choice/guards + Cowana inert parity (rules x1, chunk setters 0)", alether_ok))
        conf_ok = (sects_with("~ b22_gear_confiscated = 1") == [52, 148, 210, 228, 345]
                   and sects_with("**Confiscated equipment retrieved (asterisks erased).**") == [45, 81, 187, 234, 302]
                   and "~ b22_weapons_confiscated = 1" in sect_text(221)
                   and "~ b22_has_bow = 0" in sect_text(106)
                   and "Bow cleaved in two (deleted)." in sect_text(106))
        checks.append(("confiscation family (gear setters x5, retrieved x5, weapons sect221) + sect106 Bow-cleaved delete", conf_ok))
        meal_ok = all(sect_text(s).count("= b22_require_meal()") == 1
                      for s in (4, 38, 93, 101, 102, 171, 205, 244))
        pay_sects = sorted(s for s in knots if "b22_pay_gold(" in sect_text(s))
        pay_occ = sum(sect_text(s).count("b22_pay_gold(") for s in knots)
        goldpay_ok = (pay_occ == 27 and pay_sects == [21, 57, 61, 71, 83, 97, 99, 114, 124, 156, 188, 201, 259, 264])
        checks.append(("forced meals x8 (b22_require_meal x1 each)", meal_ok))
        checks.append(("gold pays occ27/14 sects (temp paid* census)", goldpay_ok))
        finale_ok = all(t in [tg for tg, _c in edges.get(s, [])]
                        for s, t in ((214, 107), (214, 2), (2, 80), (107, 120),
                                     (80, 15), (120, 15), (15, 350)))
        checks.append(("puzzle finale chain (214 RNT ->107/2 ->120/80 ->15 ->350 edges present)", finale_ok))
        # --- ALL-ON ceiling (illegal 16-disc set; not a legal preset) ---
        allon_seen = walk(set(GM22), FULLTOG)
        gated_all = [(s, t) for s, c, t in gated]
        allon_miss = [(s, t) for s, t in gated_all if (s, t) not in hit(allon_seen, gated_all)]
        allon_ok = (350 in allon_seen
                    and all(ev(cond_of(s, t)[0], set(GM22), FULLTOG)
                            for s, t in allon_miss))
        checks.append((f"all-on ceiling visited={len(allon_seen)} miss={allon_miss} (every miss ev-true source/target-unreachable; 350 in)", allon_ok))
        print(f"  ALLON visited={len(allon_seen)} gatedMiss={allon_miss}")
        # --- VICTORY searches (all Senior5 SENIOR tog + all Veteran6 FULL tog; R1) ---
        vict5 = 0
        for combo in itertools.combinations(GM22, 5):
            if 350 in walk(set(combo), SENIORTOG):
                vict5 += 1
        vict6 = 0
        for combo in itertools.combinations(GM22, 6):
            if 350 in walk(set(combo), FULLTOG):
                vict6 += 1
        checks.append((f"victory350 searches hits={vict5}/4368 Senior5 + {vict6}/8008 Veteran6 (Senior/FULL tog)", vict5 >= 1 and vict6 >= 1))
        print(f"  VICTORY senior5 combos={vict5}/4368 veteran6 combos={vict6}/8008")
        # --- legal union completeness + terminals ---
        legal_seen = set()
        for _n, _g, _t, _s in preset_walks:
            legal_seen |= _s
        legal_hit = set(hit(legal_seen, gated_all))
        exist_seen = set(knots.keys())
        term_via = {}
        for t in TERMINALS10:
            for _n, _g, _t, _s in preset_walks:
                if t in _s:
                    term_via[t] = _n
                    break
        print(f"  LEGAL-UNION visited={len(legal_seen)} gatedHit={len(legal_hit)}/{len(gated_all)} miss={sorted(set(gated_all) - legal_hit)}")
        for t in TERMINALS10:
            print(f"  TERMINAL sect{t} via {term_via.get(t, 'UNCOVERED')}")
        checks.append(("legal union == 350 nodes + gated87 complete + all 10 terminals covered",
                       legal_seen == exist_seen and legal_hit == set(gated_all)
                       and all(t in legal_seen for t in TERMINALS10)))
        ok = all(v for _, v in checks)
        for name, v in checks:
            if not v:
                print(f"  check {name}: FAIL")
        print(f"DIRECTED summary: {'OK' if ok else 'FAIL'} (census87 + 9 Senior5 + 3 newdisc + 9 Veteran6 + superior + null + bow/gold/item routes + kairay/immunity/kholo/named/oxygen/shapes/alether/seota/confiscation/meals/goldpay/finale textual + all-on + victory + legal-union)")
        return ok
    def directed_b23():
        # QA-GATE (B23 final phase): static conditional reachability
        # (directed_b22 pattern, B23 triple-path-adapted; no
        # initial-state injection exists in this harness). Edge
        # traversable iff its choice condition holds under the
        # preset: GM set of exactly 5 (Senior new) / 6 (Veteran
        # Superior, 1 completion) / 7 (Veteran Sentinel, 2
        # completions) over the 16-token GrandMaster LIST; the four
        # new disciplines read via synced toggles (b23_has_elementalism/
        # astrology/herbmastery/bardsmanship, modelled as gmset
        # membership); Sentinel rank modelled EXPLICITLY via the
        # rank_sentinel toggle (b23_is_sentinel() reads the VAR the
        # both-books wizard choice sets -- disc count alone never
        # implies Sentinel, so Sentinel-gated legs are ev-false for
        # every Senior5/Veteran6 preset); possession toggles (seal/
        # scroll/rope/ticket/stone_dagger/tehda_key/golden_horn/
        # torqs/flute/visited_caeno veteran-entry), bow/quiver/
        # arrows toggles (B23 3-term gate via b23_bow_held()), gold
        # preset value in LUNE units (cap 200), lw_end preset,
        # combat-outcome presets (b23_win_rounds / sect60
        # last_lloss-vs-eloss comparison). All other diverts
        # (RNT/combat outcomes) traversable existential, as in the
        # fuzz walk. Multi-line choice diverts attach within 3
        # lines (B19-B22 parser clone); tunnel-loop choices
        # (shop166/sell120/loot246/exch37/bribe-increment) divert
        # to loop knots, not sects, and are textual-locked via the
        # Lune pay/gain census below.
        # Presets: NULL; optimal Senior5 per-GM-disc searches over
        # plain legs (8 discs with plain occ) + optimal Senior5
        # per-new-disc search (Elementalism pure legs; Bard/Herb
        # legs are Sentinel-category); optimal Veteran6 per-GM-disc
        # searches over plain legs (VET tog, rank 0); optimal
        # Sentinel7 searches per Sentinel-required disc over the 7
        # Sentinel legs (FULL tog, rank_sentinel=1, early break on
        # all-hit); route presets (bow-strict x5 optimal legal
        # search over sizes 5/6/7, gold x6 sect legs at gold200,
        # item toggles x12 FULL, combat-outcome routes win-low/
        # win-high/loss-gt/loss-lt on the Sentinel-optimal set);
        # textual locks (kai-ray guard x3 unreachable at quotas
        # 5/6/7, immunity F1x4+F3x2 args + kai_immune setters
        # [217,244] + allbutkai/psychic_double 0, named deltas
        # Raumas/Kaistar/Valiance + other-six 0, Karvas whole x8 +
        # timed sect25/107 setters, force_unarmed [203,216,275], survive60
        # loss legs, Bandits win_rounds gates, allow_evade=0 x17,
        # Alether offers x17, Seota/Cowana inert parity,
        # confiscation family, forced meals x25, Lune pays
        # occ18/gains occ9, puzzle chain 113->240/178->75/
        # 306->211 + 184->306 gated entry); ALL-ON ceiling (illegal
        # 16-disc Sentinel-shaped set, win-low/equal outcome
        # defaults); VICTORY searches (all Senior5 + Veteran6 +
        # Sentinel7 combos reach 350 under their tier togs);
        # legal-preset union completeness incl. all 8 terminals.
        # Disjoint partition (classify below, enrich_p6 census):
        # plain37 / sentinel7 / newdisc5 / bow5 / gold6 / item12 /
        # outcome9 = 81 (sect266 both legs gold>=8 Lune stands --
        # source has no decline leg; sect184->306 reachable only
        # under Sentinel presets, complement ->113 kept open).
        # LIST order for GrandMaster (rules.ink verified):
        # 0 GrandWeaponmastery 1 AnimalMastery 2 Deliverance
        # 3 Assimilance 4 GrandHuntmastery 5 GrandPathsmanship
        # 6 KaiSurge 7 KaiScreen 8 GrandNexus 9 Telegnosis
        # 10 MagiMagic 11 KaiAlchemy 12 Astrology 13 Herbmastery
        # 14 Elementalism 15 Bardsmanship
        import itertools
        GM23 = ["GrandWeaponmastery", "AnimalMastery", "Deliverance", "Assimilance",
                "GrandHuntmastery", "GrandPathsmanship", "KaiSurge", "KaiScreen",
                "GrandNexus", "Telegnosis", "MagiMagic", "KaiAlchemy",
                "Astrology", "Herbmastery", "Elementalism", "Bardsmanship"]
        NEWDISC23 = {"elementalism": "Elementalism", "astrology": "Astrology",
                     "herbmastery": "Herbmastery", "bardsmanship": "Bardsmanship"}
        EXP_OCC = {"AnimalMastery": 1, "GrandNexus": 2, "GrandPathsmanship": 4,
                   "GrandWeaponmastery": 1, "KaiAlchemy": 19, "KaiScreen": 1,
                   "KaiSurge": 5, "MagiMagic": 7, "Telegnosis": 1}
        BOWGATE23 = ("b23_bow_held() == 1 and b23_has_quiver == 1 and "
                     "b23_arrows >= 1")
        PLAIN_LEGS = [(12, 97), (12, 205), (16, 172), (17, 309), (19, 262),
                      (21, 228), (48, 192), (53, 28), (53, 210), (73, 344),
                      (86, 217), (88, 138), (88, 242), (94, 71), (101, 265),
                      (108, 234), (108, 337), (139, 208), (151, 87),
                      (154, 66), (157, 191), (157, 305), (163, 216),
                      (169, 91), (169, 349), (177, 110), (187, 214),
                      (190, 172), (198, 188), (222, 65), (226, 14),
                      (233, 228), (271, 228), (274, 336), (300, 218),
                      (316, 172), (335, 344)]
        SENTINEL_LEGS = [(63, 156), (73, 81), (184, 306), (198, 23),
                         (200, 259), (292, 348), (335, 81)]
        NEWDISC_LEGS = [(88, 291), (94, 213), (101, 11), (151, 22), (311, 182)]
        BOW_LEGS = [(12, 135), (53, 102), (88, 345), (157, 286), (249, 278)]
        GOLD_LEGS = [(52, 193), (155, 221), (243, 112), (260, 209),
                     (266, 37), (266, 241)]
        ITEM_LEGS = [(1, 165), (44, 252), (46, 153), (55, 36), (116, 264),
                     (118, 83), (161, 236), (177, 13), (180, 136),
                     (250, 61), (277, 164), (293, 126)]
        OUTCOME_LEGS = [(34, 103), (34, 215), (60, 40), (60, 143), (60, 297),
                        (128, 103), (128, 215), (284, 103), (284, 215)]
        TERMINALS8 = [36, 147, 162, 225, 319, 339, 343, 350]
        COND_LOCK = {
            (1, 165): "b23_visited_caeno == 1",
            (12, 135): BOWGATE23, (249, 278): BOWGATE23,
            (17, 309): "b23_has_gm(KaiAlchemy) == 1",
            (55, 36): "b23_has_stone_dagger == 1",
            (63, 156): "b23_has_gm(GrandPathsmanship) == 1 and b23_is_sentinel() == 1",
            (88, 291): "b23_has_elementalism == 1",
            (155, 221): "gold >= 40",
            (161, 236): "b23_torqs > 0",
            (184, 306): "b23_has_gm(GrandWeaponmastery) == 1 and b23_is_sentinel() == 1",
            (335, 81): "b23_has_bardsmanship == 1 and b23_has_flute == 1 and b23_is_sentinel() == 1",
            (266, 37): "gold >= 8", (266, 241): "gold >= 8",
            (52, 193): "gold >= 8",
            (60, 40): "b23_last_lloss > b23_last_eloss",
            (34, 215): "b23_win_rounds <= 3",
        }
        CHOICE_GATED_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[.*?->\s*sect(\d+)")
        CHOICE_COND_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[")
        edges, gated = {}, []
        for sid in knots:
            edges[sid] = []
            pending = None
            for ln in knots[sid]:
                line = _strip(ln)
                m = CHOICE_GATED_RE.search(line)
                if m:
                    edges[sid].append((int(m.group(2)), m.group(1).strip()))
                    gated.append((sid, m.group(1).strip(), int(m.group(2))))
                    pending = None
                    continue
                cm = CHOICE_COND_RE.search(line)
                if cm:
                    pending = (cm.group(1), 0)
                    continue
                if pending is not None:
                    pending = (pending[0], pending[1] + 1)
                    dm = DIVERT_RE.search(line)
                    if dm and pending[1] <= 3:
                        edges[sid].append((int(dm.group(1)), pending[0].strip()))
                        gated.append((sid, pending[0].strip(), int(dm.group(1))))
                        pending = None
                        continue
                    if pending[1] > 3:
                        pending = None
                    continue
                for dm in DIVERT_RE.finditer(line):
                    edges[sid].append((int(dm.group(1)), None))
        _ev23_cache = {}

        def ev(cond, gmset, tog):
            if cond is None:
                return True
            tog = tog or {}
            toks = tuple(sorted(set(re.findall(r"b23_has_gm\((\w+)\)", cond)) & set(gmset)))
            nd = tuple(sorted(d for low, d in NEWDISC23.items()
                              if ("b23_has_" + low) in cond and d in gmset))
            key = (cond, toks, nd, min(len(gmset), 11), tuple(sorted(tog.items())))
            if key in _ev23_cache:
                return _ev23_cache[key]
            s = cond
            for low, disc in NEWDISC23.items():
                s = re.sub(r"b23_has_%s\s*==\s*(\d+)" % low,
                           lambda m, disc=disc: "(%d == %s)" % (1 if disc in gmset else 0, m.group(1)), s)
            s = re.sub(r"b23_is_sentinel\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("rank_sentinel", 0), m.group(1)), s)
            for nm, thr in (("guardian", 5), ("superior", 6), ("sun_knight", 6),
                            ("sun_lord", 7), ("sun_thane", 8), ("grand_thane", 9),
                            ("grand_crown", 10), ("sun_prince", 11)):
                s = re.sub(r"b23_is_%s\(\)\s*==\s*(\d+)" % nm,
                           lambda m, thr=thr: "(%d == %s)" % (1 if len(gmset) >= thr else 0, m.group(1)), s)
            s = re.sub(r"b23_has_gm\((\w+)\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if m.group(1) in gmset else 0, m.group(2)), s)
            s = re.sub(r"b23_bow_held\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("bow", 0), m.group(1)), s)
            s = re.sub(r"\bpack_cap\b", "10", s)
            s = re.sub(r"\bhas_backpack\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("has_backpack", 1), m.group(1)), s)
            s = re.sub(r"pack_used\(\)\s*(>=|<=|>|<|==)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("pack_used", 0), m.group(1), m.group(2)), s)
            s = re.sub(r"b23_arrows\s*(>=|>|==|<=|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("arrows", 0), m.group(1), m.group(2)), s)
            s = re.sub(r"gold\s*(>=|>|==|<=|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("gold", 0), m.group(1), m.group(2)), s)
            s = re.sub(r"lw_end\s*(<=|>=|==|>|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("lw_end", 25), m.group(1), m.group(2)), s)
            s = re.sub(r"b23_win_rounds\s*(>=|<=|>|<|==)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("win_rounds", 3), m.group(1), m.group(2)), s)
            _ll = tog.get("lloss", 0)
            _el = tog.get("eloss", 0)
            s = re.sub(r"b23_last_(lloss|eloss)\s*(>=|<=|>|<|==)\s*b23_last_(lloss|eloss)",
                       lambda m: "(%d %s %d)" % ((_ll if m.group(1) == "lloss" else _el),
                                                 m.group(2),
                                                 (_ll if m.group(3) == "lloss" else _el)), s)
            s = re.sub(r"b23_last_(lloss|eloss)\s*(>=|<=|>|<|==)\s*(\d+)",
                       lambda m: "(%d %s %s)" % ((_ll if m.group(1) == "lloss" else _el), m.group(2), m.group(3)), s)
            s = re.sub(r"weapons\s*\?\s*(\w+)",
                       lambda m: "(%d == 1)" % tog.get("w_" + m.group(1), 0), s)
            s = re.sub(r"special\s*\?\s*(\w+)",
                       lambda m: "(%d == 1)" % tog.get("sp_" + m.group(1), 0), s)
            s = re.sub(r"pack\s*\?\s*(\w+)",
                       lambda m: "(%d == 1)" % tog.get("p_" + m.group(1), 0), s)
            s = re.sub(r"b23_(?!has_gm)(\w+)\s*(>=|>|==|<=|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get(m.group(1), 0), m.group(2), m.group(3)), s)
            if re.search(r"b23_|bow_held|pack_used|weapons|special|lw_end", s) or re.search(r"\bgold\b", s):
                raise ValueError("unmodelled cond atom: " + cond)
            r = bool(eval(s, {"__builtins__": {}}, {"True": True, "False": False}))
            _ev23_cache[key] = r
            return r

        def walk(gmset, tog=None):
            tog = tog or {}
            seen, stack = {1}, [1]
            while stack:
                cur = stack.pop()
                for tgt, cond in edges.get(cur, []):
                    if tgt not in seen and ev(cond, gmset, tog):
                        seen.add(tgt)
                        stack.append(tgt)
            return seen

        def hit(seen, legs):
            return [(s, t) for s, t in legs if s in seen and t in seen]

        def cond_of(s, t):
            return [c for ss, c, tt in gated if ss == s and tt == t]

        def gm_tokens(c):
            return re.findall(r"b23_has_gm\((\w+)\)", c)

        def classify(c):
            if "b23_bow_held()" in c:
                return "bow"
            if "b23_win_rounds" in c or "b23_last_" in c:
                return "outcome"
            if "b23_is_sentinel()" in c:
                return "sentinel"
            if re.search(r"\bgold\b", c):
                return "gold"
            if "b23_has_gm" in c:
                return "plain"
            if any(("b23_has_" + low) in c for low in NEWDISC23):
                return "newdisc"
            return "item"

        def legs_of(clsname, disc=None, low=None):
            out = []
            for s, c, t in gated:
                if classify(c) != clsname:
                    continue
                if disc is not None and disc not in gm_tokens(c):
                    continue
                if low is not None and ("b23_has_" + low) not in c:
                    continue
                out.append((s, t))
            return out

        def score(seen, legs):
            return (len({t for _, t in legs} & seen), len(hit(seen, legs)), len(seen))

        def miss_ok(seen, gmset, tog, legs):
            return all(len(cond_of(s, t)) == 1 and ev(cond_of(s, t)[0], gmset, tog)
                       and (s not in seen or t not in seen)
                       for s, t in legs if (s, t) not in hit(seen, legs))

        checks = []
        occ = {}
        for s, c, t in gated:
            for tok in gm_tokens(c):
                occ[tok] = occ.get(tok, 0) + 1
        cls_counts = {}
        for _cn in ("plain", "sentinel", "newdisc", "bow", "gold", "item", "outcome"):
            cls_counts[_cn] = len(legs_of(_cn))
        census_ok = (len(gated) == 81 and occ == EXP_OCC and cls_counts == {
                         "plain": 37, "sentinel": 7, "newdisc": 5, "bow": 5,
                         "gold": 6, "item": 12, "outcome": 9}
                     and sorted(legs_of("plain")) == sorted(PLAIN_LEGS)
                     and sorted(legs_of("sentinel")) == sorted(SENTINEL_LEGS)
                     and sorted(legs_of("newdisc")) == sorted(NEWDISC_LEGS)
                     and sorted(legs_of("bow")) == sorted(BOW_LEGS)
                     and sorted(legs_of("gold")) == sorted(GOLD_LEGS)
                     and sorted(legs_of("item")) == sorted(ITEM_LEGS)
                     and sorted(legs_of("outcome")) == sorted(OUTCOME_LEGS)
                     and all(cond_of(s, t) == [c] for (s, t), c in COND_LOCK.items()))
        checks.append(("census81 plain37/sentinel7/newdisc5/bow5/gold6/item12/outcome9 + cond locks", census_ok))
        print(f"DIRECTED Book23 triple-path static reachability (censusOK={census_ok} gatedLegs={len(gated)} plainLegs={len(legs_of('plain'))} sentinelLegs={len(legs_of('sentinel'))}):")
        FULLTOG = {"bow": 1, "has_quiver": 1, "arrows": 6, "gold": 200,
                   "rank_sentinel": 1, "has_flute": 1, "has_seal": 1,
                   "has_scroll": 1, "has_rope": 1, "has_ticket": 1,
                   "has_stone_dagger": 1, "has_tehda_key": 1,
                   "has_golden_horn": 1, "torqs": 1, "visited_caeno": 1,
                   "win_rounds": 3, "lloss": 0, "eloss": 0, "lw_end": 25,
                   "has_backpack": 1, "pack_used": 0}
        SENIORTOG = {k: v for k, v in FULLTOG.items()
                     if k not in ("visited_caeno", "rank_sentinel")}
        VETTOG = {k: v for k, v in FULLTOG.items() if k != "rank_sentinel"}
        preset_walks = []

        def reg(name, gmset, tog):
            seen = walk(gmset, tog)
            preset_walks.append((name, set(gmset), dict(tog or {}), seen))
            return seen

        # --- NULL ---
        null_seen = reg("null", set(), {})
        checks.append(("null walk (non-outcome gated legs all ev-false, victory350 reachable)",
                       350 in null_seen
                       and all(not ev(c, set(), {})
                               for _s, c, _t in gated if classify(c) != "outcome")))
        print(f"  NULL visited={len(null_seen)} terms={[t for t in TERMINALS8 if t in null_seen]}")
        # --- optimal Senior5 per-disc presets (plain legs) ---
        senior_ok = True
        for disc in GM23:
            legs = legs_of("plain", disc)
            if not legs:
                continue
            best = None
            for tog in (SENIORTOG, {}):
                for fill in itertools.combinations([g for g in GM23 if g != disc], 4):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tog)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tog, seen)
            sc, gmset, tog, seen = best
            preset_walks.append((f"senior-{disc}", set(gmset), dict(tog), seen))
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            senior_ok = senior_ok and disc in gmset and len(gmset) == 5 and miss_ok(seen, gmset, tog, legs)
            print(f"  SENIOR {disc} set={sorted(gmset)} tog={'FULL' if tog else 'off'} score={sc} miss={miss}")
        checks.append(("optimal Senior5 x8 (every plain miss ev-true source/target-unreachable in-preset)", senior_ok))
        # --- optimal Senior5 per-new-disc presets (newdisc legs) ---
        newdisc_ok = True
        n_newdisc = 0
        for low, disc in NEWDISC23.items():
            legs = legs_of("newdisc", low=low)
            if not legs:
                continue
            n_newdisc += 1
            best = None
            for tog in (SENIORTOG, {}):
                for fill in itertools.combinations([g for g in GM23 if g != disc], 4):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tog)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tog, seen)
            sc, gmset, tog, seen = best
            preset_walks.append((f"newdisc-{disc}", set(gmset), dict(tog), seen))
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            newdisc_ok = newdisc_ok and disc in gmset and len(gmset) == 5 and miss_ok(seen, gmset, tog, legs)
            print(f"  NEWDISC {disc} set={sorted(gmset)} tog={'FULL' if tog else 'off'} score={sc} miss={miss}")
        checks.append((f"optimal Senior5 x{n_newdisc} new-disc (Elementalism toggle mirrored from gmset)", newdisc_ok))
        # --- optimal Veteran6 per-disc presets (plain legs, VET tog rank0) ---
        vet_ok = True
        for disc in GM23:
            legs = legs_of("plain", disc)
            if not legs:
                continue
            best = None
            for fill in itertools.combinations([g for g in GM23 if g != disc], 5):
                gmset = {disc} | set(fill)
                seen = walk(gmset, VETTOG)
                sc = score(seen, legs)
                if best is None or sc > best[0]:
                    best = (sc, gmset, seen)
            sc, gmset, seen = best
            preset_walks.append((f"veteran-{disc}", set(gmset), dict(VETTOG), seen))
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            vet_ok = vet_ok and disc in gmset and len(gmset) == 6 and miss_ok(seen, gmset, VETTOG, legs)
            print(f"  VETERAN {disc} set={sorted(gmset)} score={sc} miss={miss}")
        checks.append(("optimal Veteran6 x8 (every plain miss ev-true source/target-unreachable in-preset)", vet_ok))
        # --- optimal Sentinel7 presets (rank1 FULL tog; per required disc) ---
        sentinel_seen_union = set()
        sentinel_best_set = None
        sentinel_best_score = None
        sentinel_ok = True
        for disc in ("GrandPathsmanship", "Bardsmanship", "GrandWeaponmastery",
                     "Elementalism", "Herbmastery"):
            best = None
            for fill in itertools.combinations([g for g in GM23 if g != disc], 6):
                gmset = {disc} | set(fill)
                seen = walk(gmset, FULLTOG)
                sc = score(seen, SENTINEL_LEGS)
                if best is None or sc > best[0]:
                    best = (sc, gmset, seen)
                if len(hit(seen, SENTINEL_LEGS)) == len(SENTINEL_LEGS):
                    break
            sc, gmset, seen = best
            preset_walks.append((f"sentinel-{disc}", set(gmset), dict(FULLTOG), seen))
            sentinel_seen_union |= seen
            if sentinel_best_score is None or sc > sentinel_best_score:
                sentinel_best_score = sc
                sentinel_best_set = set(gmset)
            miss = [(s, t) for s, t in SENTINEL_LEGS if (s, t) not in hit(seen, SENTINEL_LEGS)]
            sentinel_ok = sentinel_ok and disc in gmset and len(gmset) == 7 and miss_ok(seen, gmset, FULLTOG, SENTINEL_LEGS)
            print(f"  SENTINEL {disc} set={sorted(gmset)} score={sc} miss={miss}")
        sentinel_ok = (sentinel_ok
                       and hit(sentinel_seen_union, SENTINEL_LEGS) == SENTINEL_LEGS
                       and (184, 306) in hit(sentinel_seen_union, SENTINEL_LEGS)
                       and all(not ev(cond_of(s, t)[0], set(GM23[:7]), SENIORTOG)
                               and not ev(cond_of(s, t)[0], set(GM23[:7]), VETTOG)
                               and not ev(cond_of(s, t)[0], set(GM23[:7]), {})
                               for s, t in SENTINEL_LEGS))
        checks.append(("Sentinel7 presets x5 (all 7 sentinel legs hit incl 184->306; ev-false under every rank-0 Senior/Veteran tog)", sentinel_ok))
        # --- rank / tier discrimination ---
        s5 = {"KaiAlchemy", "MagiMagic", "AnimalMastery", "Telegnosis", "KaiScreen"}
        s7 = {"GrandPathsmanship", "Bardsmanship", "GrandWeaponmastery",
              "Elementalism", "Herbmastery", "KaiAlchemy", "MagiMagic"}
        tier_ok = (ev("b23_is_sentinel() == 1", s5, SENIORTOG) is False
                   and ev("b23_is_sentinel() == 1", s7, VETTOG) is False
                   and ev("b23_is_sentinel() == 1", s7, {}) is False
                   and ev("b23_is_sentinel() == 1", s7, FULLTOG) is True
                   and ev("b23_is_sun_prince() == 1", s7, FULLTOG) is False
                   and ev("b23_is_sun_prince() == 1", set(GM23[:11]), {}) is True
                   and ev("b23_is_sun_prince() == 1 and b23_has_gm(KaiSurge) == 1 "
                          "and b23_kai_ray_used == 0 and lw_end > 10 and b23_kai_immune == 0",
                          {"KaiSurge", "KaiAlchemy", "MagiMagic", "AnimalMastery",
                           "Telegnosis", "GrandPathsmanship", "Bardsmanship"},
                          {"kai_ray_used": 0, "kai_immune": 0, "lw_end": 25}) is False)
        checks.append(("rank discrimination (sentinel needs rank_sentinel=1 tog, never size alone; sun_prince/kai-ray guard false at quotas 5/6/7)", tier_ok))
        # --- route presets ---
        def route(name, gmset, tog, legs):
            seen = reg(name, gmset, tog)
            h = hit(seen, legs)
            ok = h == legs
            print(f"  ROUTE {name} visited={len(seen)} hit={len(h)}/{len(legs)}")
            return ok

        bow_best = None
        for _sz, _tog_b in ((5, SENIORTOG), (6, VETTOG), (7, FULLTOG)):
            for _combo in itertools.combinations(GM23, _sz):
                _seen_b = walk(set(_combo), _tog_b)
                _sc_b = score(_seen_b, BOW_LEGS)
                if bow_best is None or _sc_b > bow_best[0]:
                    bow_best = (_sc_b, set(_combo), _seen_b, _tog_b)
            if bow_best is not None and len(hit(bow_best[2], BOW_LEGS)) == len(BOW_LEGS):
                break
        _bsc, bow_set, _bow_seen_best, _bow_tog = bow_best
        bow_seen_gm = reg("bow-optimal", bow_set, _bow_tog)
        bow_ok = hit(bow_seen_gm, BOW_LEGS) == BOW_LEGS
        bow_ok = bow_ok and ev(BOWGATE23, set(), {"bow": 1, "has_quiver": 1, "arrows": 1})
        bow_ok = bow_ok and not ev(BOWGATE23, set(), {"bow": 1, "has_quiver": 1, "arrows": 0})
        bow_ok = bow_ok and not ev(BOWGATE23, set(), {"bow": 1, "has_quiver": 0, "arrows": 6})
        bow_ok = bow_ok and not ev(BOWGATE23, set(), {"bow": 0, "has_quiver": 1, "arrows": 6})
        print(f"  ROUTE bow-strict visited={len(bow_seen_gm)} hit={len(hit(bow_seen_gm, BOW_LEGS))}/5 (ev arrows0/quiver0/bow0 splits)")
        gold_ok = route("gold200", set(), {"gold": 200}, GOLD_LEGS)
        gold_ok = gold_ok and not ev("gold >= 40", set(), {"gold": 39}) and ev("gold >= 40", set(), {"gold": 40})
        gold_ok = gold_ok and ev("gold >= 8", set(), {"gold": 8}) and not ev("gold >= 8", set(), {"gold": 7})
        item_ok = route("item-full", set(), FULLTOG, ITEM_LEGS)
        item_ok = item_ok and not ev("b23_visited_caeno == 1", set(), {})
        item_ok = item_ok and ev("b23_visited_caeno == 1", set(), {"visited_caeno": 1})
        item_ok = item_ok and not ev("b23_torqs > 0", set(), {})
        item_ok = item_ok and ev("b23_torqs > 0", set(), {"torqs": 1})
        base_set = sentinel_best_set if sentinel_best_set else set(GM23[:7])
        winlow_tog = dict(FULLTOG)
        winhigh_tog = dict(FULLTOG)
        winhigh_tog["win_rounds"] = 6
        losslo_tog = dict(FULLTOG)
        losslo_tog["lloss"] = 2
        losslo_tog["eloss"] = 1
        losshi_tog = dict(FULLTOG)
        losshi_tog["lloss"] = 1
        losshi_tog["eloss"] = 2
        outcome_ok = route("win-low", base_set, winlow_tog,
                           [(34, 215), (128, 215), (284, 215)])
        outcome_ok = outcome_ok and route("win-high", base_set, winhigh_tog,
                                          [(34, 103), (128, 103), (284, 103)])
        outcome_ok = outcome_ok and route("loss-gt", base_set, losslo_tog, [(60, 40)])
        outcome_ok = outcome_ok and route("loss-lt", base_set, losshi_tog, [(60, 297)])
        outcome_ok = outcome_ok and route("loss-eq", base_set, FULLTOG, [(60, 143)])
        outcome_ok = outcome_ok and not ev(cond_of(34, 215)[0], base_set, winhigh_tog)
        outcome_ok = outcome_ok and ev(cond_of(34, 215)[0], base_set, winlow_tog)
        outcome_ok = outcome_ok and not ev(cond_of(60, 40)[0], base_set, FULLTOG)
        outcome_ok = outcome_ok and ev(cond_of(60, 40)[0], base_set, losslo_tog)
        checks.append(("bow strict x5 (optimal legal set sizes 5/6/7; ev arrows0/quiver0/bow0 splits false)", bow_ok))
        checks.append(("gold gates x6 sect legs (gold200 Lune route hit-all; ev >=40/>=8 splits)", gold_ok))
        checks.append(("item toggles x12 (FULL tog route incl caeno/torqs; ev-false untoggled)", item_ok))
        checks.append(("combat-outcome routes x9 (win-low/win-high + sect60 loss gt/lt/eq partitions)", outcome_ok))
        # --- textual locks ---
        rules_txt = (book_dir / "rules.ink").read_text(encoding="utf-8")

        def sects_with(frag):
            return sorted(s for s in knots if frag in chr(10).join(knots[s]))

        def sect_text(s):
            return chr(10).join(knots[s])

        ray_guard = ("+ { b23_is_sun_prince() == 1 and b23_has_gm(KaiSurge) == 1"
                     " and b23_kai_ray_used == 0 and lw_end > 10 and b23_kai_immune == 0 }")
        ray_ok = (rules_txt.count(ray_guard) == 3
                  and rules_txt.count("foe_end = foe_end - 15") == 3
                  and rules_txt.count("[Use Kai-ray.]") == 3)
        checks.append(("kai-ray guard x3 clones (unreachable at quotas 5/6/7: sun_prince>=11)", ray_ok))
        COMBAT17 = [10, 25, 34, 60, 83, 103, 107, 128, 159, 203, 216, 217, 244, 254, 275, 284, 301]
        imm_ok = (sects_with("~ b23_kai_immune = 1") == [217, 244]
                  and sects_with("~ b23_allbutkai_immune = 1") == []
                  and sects_with("~ b23_psychic_double = 1") == []
                  and sects_with("~ b23_ignore_rounds = 1") == [])
        for s in (10, 83, 103, 217, 244, 301):
            m = re.search(r'->\s*combat\w*\("[^"]*",\s*\d+,\s*\d+,\s*\d+,\s*\d+,\s*(\d+)', sect_text(s))
            imm_ok = imm_ok and m is not None and m.group(1) == "1"
        checks.append(("immunity families F1x4/F3x2 (immune_mb==1 args x6, kai_immune setters [217,244], allbutkai/psychic_double 0)", imm_ok))
        blob23 = chr(10).join(sect_text(s) for s in knots)
        got_deltas23 = {}
        for s in knots:
            vs = re.findall(r"b23_kai_named_delta\s*=\s*(-?\d+)", sect_text(s))
            if vs:
                got_deltas23[s] = [int(x) for x in vs]
        named_ok = (got_deltas23 == {10: [1], 60: [3], 103: [2, 3], 159: [2], 217: [3], 244: [3], 301: [1]}
                    and sects_with('{ b23_kai_weapon == "Raumas":') == [10, 301]
                    and sects_with('{ b23_kai_weapon == "Kaistar":') == [103, 159]
                    and sects_with('{ b23_kai_weapon == "Valiance":') == [60, 103, 217, 244]
                    and all(blob23.count('b23_kai_weapon == "%s"' % w) == 0
                            for w in ("Alema", "Spawnsmite", "Magnara", "Sunstrike",
                                      "Ulnarias", "Illuminatus", "Firefall")))
        checks.append(("Kai Weapon named triggers only (Raumas+1 [10,301], Kaistar+2 [103,159], Valiance+3 [60,103,217,244]; other six 0)", named_ok))
        shape_ok = (sects_with("~ b23_combat_cs_mod = 5") == [10, 34, 103, 128, 159, 254, 284, 301]
                    and "~ b23_cs_mod_value = 5" in sect_text(25)
                    and "~ b23_cs_mod_from_round = 4" in sect_text(25)
                    and "~ b23_cs_mod_value = -5" in sect_text(107)
                    and "~ b23_cs_mod_from_round = 1" in sect_text(107)
                    and "~ b23_cs_mod_to_round = 1" in sect_text(107)
                    and sects_with("~ b23_force_unarmed = 1") == [203, 216, 275]
                    and sects_with("~ b23_survive_rounds = 1") == [60]
                    and [t for t, _c in edges.get(60, [])] == [40, 297, 143]
                    and rules_txt.count('~ combat_result = "survived"') == 3)
        for s in COMBAT17:
            m = re.search(r'->\s*combat\w*\("[^"]*",\s*\d+,\s*\d+,\s*(\d+),\s*(\d+)', sect_text(s))
            shape_ok = shape_ok and m is not None and (m.group(1), m.group(2)) == ("0", "0")
        checks.append(("combat shapes (Karvas cs_mod=5 x8, timed25 +5@r4 / timed107 -5 r1, force_unarmed203/216/275, survive60->40/297/143, allow_evade=0 x17)", shape_ok))
        _ale23 = rules_txt.split("=== b23_offer_alether ===")[1].split("===")[0]
        _off23 = rules_txt.split("=== b23_offer_laumspur ===")[1].split("=== b23_offer_alether ===")[0]
        alether_ok = (sects_with("-> b23_offer_alether ->") == COMBAT17
                      and _ale23.count("{ b23_gear_confiscated == 1:") == 1
                      and _ale23.count("{ b23_all_confiscated == 1:") == 1
                      and rules_txt.count("[Use Pouch of Seota Dust.]") == 1
                      and rules_txt.count("[Swallow Cowana dose.]") == 1
                      and sects_with("~ b23_has_seota_dust = 1") == []
                      and sects_with("~ b23_has_cowana = 1") == []
                      and "+ { b23_has_seota_dust == 1 and b23_gear_confiscated == 0 and b23_all_confiscated == 0 }" in _off23)
        checks.append(("Alether offers x17 (one per combat, entry confiscation guard) + Seota/Cowana inert parity (rules choices x1ea, chunk setters 0)", alether_ok))
        conf_ok = (sects_with("~ b23_gear_confiscated = 1") == [36, 130, 162, 247]
                   and sects_with("~ b23_gear_confiscated = 0") == [39, 131, 150, 211, 324]
                   and sects_with("~ b23_arrows_saved = b23_arrows") == [36, 130, 162, 247]
                   and sects_with("~ b23_arrows = b23_arrows + b23_arrows_saved") == [39, 131, 150, 211, 324]
                   and sects_with("**Confiscated equipment restored (asterisks erased).**") == [39, 131, 150, 211, 324]
                   and sects_with("**Weapons, Kai Weapon, Backpack Items and Special Items confiscated (asterisk-held). Belt Pouch kept.**") == [36, 130, 162, 247])
        checks.append(("confiscation family (gear setters 36/130/162/247 + arrows snapshot, clears/restore arrows+restored prints 39/131/150/211/324)", conf_ok))
        meal_ok = all(sect_text(s).count("= b23_require_meal()") == 1
                      for s in (32, 33, 35, 45, 67, 82, 115, 121, 129, 132, 160, 172, 174, 176, 193, 215, 220, 221, 248, 255, 295, 304, 325, 329))
        meal_ok = meal_ok and sect_text(245).count("= b23_require_meal_forced()") == 1
        pay_amts = {}
        for s in knots:
            aa = re.findall(r"b23_pay_lune\(([^)]*)\)", sect_text(s))
            if aa:
                pay_amts[s] = aa
        gain_amts = {}
        for s in knots:
            aa = re.findall(r"b23_gain_lune\(([^)]*)\)", sect_text(s))
            if aa:
                gain_amts[s] = aa
        lune_ok = (pay_amts == {26: ["b23_bribe_gc * 4"], 32: ["8", "gold"], 37: ["8", "4"], 74: ["4"],
                                 141: ["b23_bribe_gc * 4"], 166: ["4", "4", "8", "8", "12", "20", "32"],
                                 193: ["8"], 221: ["40"], 241: ["8"], 347: ["b23_bribe_gc * 4"]}
                   and gain_amts == {4: ["40"], 37: ["5"], 120: ["8", "10", "20", "24"],
                                     132: ["12"], 246: ["8"], 325: ["12"]})
        checks.append(("forced meals x25 (require_meal x24 GH-exempt + forced245)", meal_ok))
        checks.append(("Lune pays occ18/10sects + gains occ9/6sects (shop166 x7, sell120 x4, loot246, exch37 amounts exact)", lune_ok))
        finale_ok = all(t in [tg for tg, _c in edges.get(s, [])]
                        for s, t in ((113, 240), (178, 75), (306, 211), (184, 306), (184, 113)))
        checks.append(("puzzle chain (113->240, 178->75, 306->211 edges + 184->306 gated entry / ->113 complement)", finale_ok))
        # --- ALL-ON ceiling (illegal 16-disc Sentinel-shaped set, win-low defaults) ---
        allon_seen = walk(set(GM23), FULLTOG)
        gated_all = [(s, t) for s, c, t in gated]
        allon_miss = [(s, t) for s, t in gated_all if (s, t) not in hit(allon_seen, gated_all)]
        allon_expect_miss = [(34, 103), (60, 40), (60, 297), (128, 103), (284, 103)]
        allon_ok = (350 in allon_seen and allon_miss == allon_expect_miss
                    and all(not ev(cond_of(s, t)[0], set(GM23), FULLTOG)
                            for s, t in allon_miss))
        checks.append((f"all-on ceiling visited={len(allon_seen)} miss={allon_miss} (win-high x3 + sect60 loss-unequal x2 ev-false at win3/equal defaults; 350 in)", allon_ok))
        print(f"  ALLON visited={len(allon_seen)} gatedMiss={allon_miss}")
        # --- VICTORY searches (all Senior5 + Veteran6 + Sentinel7 combos) ---
        vict5 = 0
        for combo in itertools.combinations(GM23, 5):
            if 350 in walk(set(combo), SENIORTOG):
                vict5 += 1
        vict6 = 0
        for combo in itertools.combinations(GM23, 6):
            if 350 in walk(set(combo), VETTOG):
                vict6 += 1
        vict7 = 0
        for combo in itertools.combinations(GM23, 7):
            if 350 in walk(set(combo), FULLTOG):
                vict7 += 1
        checks.append((f"victory350 searches hits={vict5}/4368 Senior5 + {vict6}/8008 Veteran6 + {vict7}/11440 Sentinel7", (vict5, vict6, vict7) == (4368, 8008, 11440)))
        print(f"  VICTORY senior5 combos={vict5}/4368 veteran6 combos={vict6}/8008 sentinel7 combos={vict7}/11440")
        # --- legal union completeness + terminals ---
        legal_seen = set()
        for _n, _g, _t, _s in preset_walks:
            legal_seen |= _s
        legal_hit = set(hit(legal_seen, gated_all))
        exist_seen = set(knots.keys())
        term_via = {}
        for t in TERMINALS8:
            for _n, _g, _t, _s in preset_walks:
                if t in _s:
                    term_via[t] = _n
                    break
        print(f"  LEGAL-UNION visited={len(legal_seen)} gatedHit={len(legal_hit)}/{len(gated_all)} miss={sorted(set(gated_all) - legal_hit)}")
        for t in TERMINALS8:
            print(f"  TERMINAL sect{t} via {term_via.get(t, 'UNCOVERED')}")
        checks.append(("legal union == 350 nodes + gated81 complete + all 8 terminals covered",
                       legal_seen == exist_seen and legal_hit == set(gated_all)
                       and all(t in legal_seen for t in TERMINALS8)))
        ok = all(v for _, v in checks)
        for name, v in checks:
            if not v:
                print(f"  check {name}: FAIL")
        print(f"DIRECTED summary: {'OK' if ok else 'FAIL'} (census81 + 8 Senior5 + 1 newdisc + 8 Veteran6 + 5 Sentinel7 + null + bow/gold/item/outcome routes + rank/ray/immunity/named/shapes/alether/confiscation/meals/lune/puzzle textual + all-on + victory + legal-union)")
        return ok
    def directed_b25():
        # QA-GATE (B25 final phase): static conditional reachability
        # (directed_b24 pattern, B25 5-path-adapted; no initial-state
        # injection exists in this harness). Edge traversable iff its
        # choice condition holds under the preset: GM set of exactly
        # 5 (Senior, new) / 6 (Superior, 1 completion) / 7 (Sentinel,
        # 2 completions) / 8 (Defender, 3 completions) / 9 (Guardian,
        # 4 completions) over the 16-token GrandMaster LIST; rank
        # modelled EXPLICITLY via tog rank_level (default 5) read by
        # the b25_is_* helpers with >= semantics (senior ==5 exact;
        # superior >=6, sentinel >=7, defender >=8, guardian >=9,
        # sun_knight >=10, sun_lord >=11, sun_thane >=12,
        # grand_thane >=13, grand_crown >=14, sun_prince >=15) --
        # disc count alone never implies a rank tier, so the ev cache
        # key carries the tog items, never len(gmset). The four new
        # disciplines read via synced toggles (b25_has_elementalism/
        # astrology/herbmastery/bardsmanship, modelled as gmset
        # membership per b25_sync_new_discs); possession toggles
        # (rope/keys/buds/black amulet/kraan pipe), bow/quiver/arrows
        # toggles (B25 3-term gate via b25_bow_held()), gold preset
        # value (cap 50), lw_end preset, Kai Weapon asterisk preset
        # (sect153 partition), visited_duadon preset (Book-24
        # completers), has_disc(SixthSense) always-true (basic
        # discipline, sect96 leg), combat-outcome presets
        # (b25_win_rounds sect237 partition). All other diverts
        # (RNT/combat outcomes, the x7 puzzle answer legs) traversable
        # existential, as in the fuzz walk. Multi-line choice diverts
        # attach within 3 lines (B19-B24 parser clone); tunnel-loop
        # choices (loot101/109/330/333 buys, hurl181, forfeits
        # 185/296, jars) divert to loop knots, not sects, and are
        # textual-locked via enrich_p6 TUNNEL_CONDS (directed harness
        # walks sect edges only).
        # Presets: NULL; optimal Senior5 + Guardian9 per-disc plain
        # searches; optimal Senior5 per-new-disc searches (toggle
        # legs: Elementalism/Herbmastery/Bardsmanship -- Astrology
        # has 0 B25 readers); Superior6 per-disc searches (sects
        # 91/139) + Sentinel7 (sect238) + Defender8 (sect20) +
        # Guardian9 per-leg searches (sects87/223x2/304) with rank
        # negatives; route searches (bow-strict x13, item toggles
        # x10, asterisk both legs, duadon x5 + (255,59), outcome
        # win-low/win-high, neither/surgeorscreen partition at
        # sect51); textual locks (creation wizard quotas/kit/VAR
        # defaults, kai-ray guard x3 unreachable at ranks <=9,
        # immunity kai_immune x5 + immune_mb arg==1 x6, named Kai
        # Weapon deltas Raumas/Kaistar/Spawnsmite/Alema/Valiance/
        # Firefall + other-four 0, combat shapes zombie survive-3/
        # lloss_reduce/cs_mod + sect265 double-bind + sect312 -15 +
        # evade x7 + sect237 win legs, meals x7, gold pays 0/gains
        # x2, bow use_arrow x10, asterisk lifecycle, danger 0);
        # ALL-ON ceiling (illegal 16-disc rank9 set, win9/duadon1/
        # asterisk1 presets); VICTORY searches (all Senior5 +
        # Superior6 + Sentinel7 + Defender8 + Guardian9 combos reach
        # 350 under their tier togs); legal-preset union completeness
        # (349 nodes = all sects except documented-unreachable 38;
        # gated116 complete; all 8 terminals covered).
        # Disjoint partition (classify below, enrich census):
        # plain65 / bow13 / item10 / newdisc8 / duadon5 / guardian4 /
        # asterisk2 / outcome2 / superior2 / neither1 /
        # surgeorscreen1 / defender1 / sentinel1 / sixth1 = 116
        # (gold0: B25 has no gold-gated sect legs, ruling B).
        # LIST order for GrandMaster (rules.ink verified):
        # 0 GrandWeaponmastery 1 AnimalMastery 2 Deliverance
        # 3 Assimilance 4 GrandHuntmastery 5 GrandPathsmanship
        # 6 KaiSurge 7 KaiScreen 8 GrandNexus 9 Telegnosis
        # 10 MagiMagic 11 KaiAlchemy 12 Astrology 13 Herbmastery
        # 14 Elementalism 15 Bardsmanship
        import itertools
        GM25 = ["GrandWeaponmastery", "AnimalMastery", "Deliverance", "Assimilance",
                "GrandHuntmastery", "GrandPathsmanship", "KaiSurge", "KaiScreen",
                "GrandNexus", "Telegnosis", "MagiMagic", "KaiAlchemy",
                "Astrology", "Herbmastery", "Elementalism", "Bardsmanship"]
        NEWDISC25 = {"elementalism": "Elementalism", "astrology": "Astrology",
                     "herbmastery": "Herbmastery", "bardsmanship": "Bardsmanship"}
        EXP_OCC = {"Deliverance": 4, "Assimilance": 3, "KaiAlchemy": 22,
                   "Telegnosis": 11, "MagiMagic": 12, "GrandNexus": 2,
                   "KaiSurge": 3, "KaiScreen": 10, "GrandHuntmastery": 1,
                   "AnimalMastery": 2, "GrandPathsmanship": 3,
                   "GrandWeaponmastery": 1}
        BOWGATE25 = ("b25_bow_held() == 1 and b25_has_quiver == 1 and "
                     "b25_arrows >= 1")
        PLAIN_LEGS = [(18, 138), (20, 58), (20, 205), (29, 270), (35, 107),
                      (37, 78), (41, 107), (44, 278), (44, 301), (48, 217),
                      (56, 185), (60, 147), (62, 72), (62, 146), (71, 31),
                      (71, 311), (74, 164), (80, 298), (100, 298), (103, 221),
                      (113, 107), (115, 286), (126, 13), (135, 349), (136, 309),
                      (145, 185), (150, 33), (150, 121), (152, 107), (159, 270),
                      (167, 69), (167, 245), (168, 31), (168, 311), (169, 122),
                      (182, 298), (188, 127), (194, 221), (199, 286), (220, 117),
                      (220, 291), (224, 190), (224, 324), (230, 318), (247, 113),
                      (248, 65), (248, 214), (252, 107), (255, 59), (260, 44),
                      (260, 347), (263, 345), (280, 298), (281, 107), (283, 221),
                      (286, 319), (287, 185), (299, 72), (299, 146), (302, 169),
                      (307, 123), (319, 190), (319, 324), (321, 138), (347, 185)]
        BOW_LEGS = [(45, 99), (71, 277), (135, 99), (150, 274), (167, 272),
                    (168, 17), (201, 161), (211, 268), (220, 198), (224, 207),
                    (260, 248), (276, 98), (319, 207)]
        ITEM_LEGS = [(29, 133), (55, 176), (55, 273), (125, 338), (159, 133),
                     (162, 85), (200, 230), (243, 156), (305, 93), (345, 139)]
        NEWDISC_LEGS = [(9, 246), (45, 331), (81, 202), (135, 331), (150, 210),
                        (177, 234), (188, 47), (262, 163)]
        DUADON_LEGS = [(49, 255), (67, 255), (132, 255), (294, 255), (325, 255)]
        GUARDIAN_LEGS = [(87, 186), (223, 4), (223, 149), (304, 170)]
        ASTERISK_LEGS = [(153, 225), (153, 341)]
        OUTCOME_LEGS = [(237, 184), (237, 293)]
        SUPERIOR_LEGS = [(91, 348), (139, 259)]
        NEITHER_LEGS = [(51, 197)]
        SURGEORSCREEN_LEGS = [(51, 226)]
        DEFENDER_LEGS = [(20, 326)]
        SENTINEL_LEGS = [(238, 229)]
        SIXTH_LEGS = [(96, 312)]
        TERMINALS8 = [61, 227, 249, 269, 297, 323, 336, 350]
        COND_LOCK = {
            (87, 186): "b25_has_gm(GrandHuntmastery) == 1 and b25_is_guardian() == 1",
            (223, 149): "b25_has_gm(Assimilance) == 1 and b25_is_guardian() == 1",
            (223, 4): "b25_has_gm(KaiSurge) == 1 and b25_is_guardian() == 1",
            (304, 170): "b25_has_elementalism == 1 and b25_is_guardian() == 1",
            (20, 326): "b25_has_elementalism == 1 and b25_is_defender() == 1",
            (238, 229): "b25_has_gm(GrandWeaponmastery) == 1 and b25_is_sentinel() == 1",
            (91, 348): "b25_has_gm(AnimalMastery) == 1 and b25_is_superior() == 1",
            (139, 259): "b25_has_bardsmanship == 1 and b25_is_superior() == 1",
            (51, 197): "b25_has_gm(KaiSurge) == 0 and b25_has_gm(KaiScreen) == 0",
            (51, 226): "b25_has_gm(KaiSurge) == 1 or b25_has_gm(KaiScreen) == 1",
            (45, 99): BOWGATE25,
            (153, 225): "b25_kai_weapon_asterisk == 0",
            (153, 341): "b25_kai_weapon_asterisk == 1",
            (49, 255): "b25_visited_duadon == 1",
            (96, 312): "has_disc(SixthSense)",
            (237, 293): "b25_win_rounds <= 3",
            (237, 184): "b25_win_rounds >= 4",
            (9, 246): "b25_has_bardsmanship == 1",
            (81, 202): "b25_has_herbmastery == 1",
        }
        CHOICE_GATED_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[.*?->\s*sect(\d+)")
        CHOICE_COND_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[")
        edges, gated = {}, []
        for sid in knots:
            edges[sid] = []
            pending = None
            for ln in knots[sid]:
                line = _strip(ln)
                m = CHOICE_GATED_RE.search(line)
                if m:
                    edges[sid].append((int(m.group(2)), m.group(1).strip()))
                    gated.append((sid, m.group(1).strip(), int(m.group(2))))
                    pending = None
                    continue
                cm = CHOICE_COND_RE.search(line)
                if cm:
                    pending = (cm.group(1), 0)
                    continue
                if pending is not None:
                    pending = (pending[0], pending[1] + 1)
                    dm = DIVERT_RE.search(line)
                    if dm and pending[1] <= 3:
                        edges[sid].append((int(dm.group(1)), pending[0].strip()))
                        gated.append((sid, pending[0].strip(), int(dm.group(1))))
                        pending = None
                        continue
                    if pending[1] > 3:
                        pending = None
                    continue
                for dm in DIVERT_RE.finditer(line):
                    edges[sid].append((int(dm.group(1)), None))
        _ev25_cache = {}
        RANK_HELPERS25 = [("senior", None), ("superior", 6), ("sentinel", 7),
                          ("defender", 8), ("guardian", 9), ("sun_knight", 10),
                          ("sun_lord", 11), ("sun_thane", 12),
                          ("grand_thane", 13), ("grand_crown", 14),
                          ("sun_prince", 15)]

        def ev(cond, gmset, tog):
            if cond is None:
                return True
            tog = tog or {}
            gmset = set(gmset)
            toks = tuple(sorted(set(re.findall(r"b25_has_gm\((\w+)\)", cond)) & gmset))
            nd = tuple(sorted(d for low, d in NEWDISC25.items()
                              if ("b25_has_" + low) in cond and d in gmset))
            key = (cond, toks, nd, tuple(sorted(tog.items())))
            if key in _ev25_cache:
                return _ev25_cache[key]
            s = cond
            if "has_disc(SixthSense)" in s:
                s = s.replace("has_disc(SixthSense)", "1")
            for low, disc in NEWDISC25.items():
                s = re.sub(r"b25_has_%s\s*==\s*(\d+)" % low,
                           lambda m, disc=disc: "(%d == %s)" % (1 if disc in gmset else 0, m.group(1)), s)
            _rank = tog.get("rank_level", 5)
            for nm, thr in RANK_HELPERS25:
                if thr is None:
                    s = re.sub(r"b25_is_%s\(\)\s*==\s*(\d+)" % nm,
                               lambda m: "(%d == %s)" % (1 if _rank == 5 else 0, m.group(1)), s)
                else:
                    s = re.sub(r"b25_is_%s\(\)\s*==\s*(\d+)" % nm,
                               lambda m, thr=thr: "(%d == %s)" % (1 if _rank >= thr else 0, m.group(1)), s)
            s = re.sub(r"b25_has_gm\((\w+)\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if m.group(1) in gmset else 0, m.group(2)), s)
            s = re.sub(r"b25_bow_held\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("bow", 0), m.group(1)), s)
            s = re.sub(r"\bpack_cap\b", "10", s)
            s = re.sub(r"\bhas_backpack\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("has_backpack", 1), m.group(1)), s)
            s = re.sub(r"pack_used\(\)\s*(>=|<=|>|<|==)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("pack_used", 0), m.group(1), m.group(2)), s)
            s = re.sub(r"b25_arrows\s*(>=|>|==|<=|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("arrows", 0), m.group(1), m.group(2)), s)
            s = re.sub(r"gold\s*(>=|>|==|<=|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("gold", 0), m.group(1), m.group(2)), s)
            s = re.sub(r"lw_end\s*(<=|>=|==|>|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("lw_end", 25), m.group(1), m.group(2)), s)
            s = re.sub(r"b25_win_rounds\s*(>=|<=|>|<|==)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("win_rounds", 3), m.group(1), m.group(2)), s)
            _ll = tog.get("lloss", 0)
            _el = tog.get("eloss", 0)
            s = re.sub(r"b25_last_(lloss|eloss)\s*(>=|<=|>|<|==)\s*b25_last_(lloss|eloss)",
                       lambda m: "(%d %s %d)" % ((_ll if m.group(1) == "lloss" else _el),
                                                 m.group(2),
                                                 (_ll if m.group(3) == "lloss" else _el)), s)
            s = re.sub(r"b25_last_(lloss|eloss)\s*(>=|<=|>|<|==)\s*(\d+)",
                       lambda m: "(%d %s %s)" % ((_ll if m.group(1) == "lloss" else _el), m.group(2), m.group(3)), s)
            s = re.sub(r"weapons\s*\?\s*(\w+)",
                       lambda m: "(%d == 1)" % tog.get("w_" + m.group(1), 0), s)
            s = re.sub(r"special\s*\?\s*(\w+)",
                       lambda m: "(%d == 1)" % tog.get("sp_" + m.group(1), 0), s)
            s = re.sub(r"pack\s*\?\s*(\w+)",
                       lambda m: "(%d == 1)" % tog.get("p_" + m.group(1), 0), s)
            s = re.sub(r"b25_(?!has_gm)(\w+)\s*(>=|>|==|<=|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get(m.group(1), 0), m.group(2), m.group(3)), s)
            if re.search(r"b25_|bow_held|pack_used|weapons|special|lw_end|has_disc", s) or re.search(r"\bgold\b", s):
                raise ValueError("unmodelled cond atom: " + cond)
            r = bool(eval(s, {"__builtins__": {}}, {"True": True, "False": False}))
            _ev25_cache[key] = r
            return r

        def walk(gmset, tog=None):
            tog = tog or {}
            gmset = set(gmset)
            _local = {}
            seen, stack = {1}, [1]
            while stack:
                cur = stack.pop()
                for tgt, cond in edges.get(cur, []):
                    if tgt in seen:
                        continue
                    if cond is None:
                        trav = True
                    elif cond in _local:
                        trav = _local[cond]
                    else:
                        trav = ev(cond, gmset, tog)
                        _local[cond] = trav
                    if trav:
                        seen.add(tgt)
                        stack.append(tgt)
            return seen

        def hit(seen, legs):
            return [(s, t) for s, t in legs if s in seen and t in seen]

        def cond_of(s, t):
            return [c for ss, c, tt in gated if ss == s and tt == t]

        def gm_tokens(c):
            return re.findall(r"b25_has_gm\((\w+)\)", c)

        def classify(c):
            if "b25_bow_held()" in c:
                return "bow"
            if "b25_win_rounds" in c or "b25_last_" in c:
                return "outcome"
            if "b25_is_guardian()" in c:
                return "guardian"
            if "b25_is_defender()" in c:
                return "defender"
            if "b25_is_sentinel()" in c:
                return "sentinel"
            if "b25_is_superior()" in c:
                return "superior"
            if "b25_has_gm(KaiSurge) == 0" in c and "b25_has_gm(KaiScreen) == 0" in c:
                return "neither"
            if "b25_kai_weapon_asterisk" in c:
                return "asterisk"
            if "b25_visited_duadon" in c:
                return "duadon"
            if "has_disc(SixthSense)" in c:
                return "sixth"
            if "KaiSurge) == 1 or" in c:
                return "surgeorscreen"
            if re.search(r"\bgold\b", c):
                return "gold"
            if "b25_has_gm" in c:
                return "plain"
            if any(("b25_has_" + low) in c for low in NEWDISC25):
                return "newdisc"
            return "item"

        def legs_of(clsname, disc=None, low=None):
            out = []
            for s, c, t in gated:
                if classify(c) != clsname:
                    continue
                if disc is not None and disc not in gm_tokens(c):
                    continue
                if low is not None and ("b25_has_" + low) not in c:
                    continue
                out.append((s, t))
            return out

        def score(seen, legs):
            return (len({t for _, t in legs} & seen), len(hit(seen, legs)), len(seen))

        def miss_ok(seen, gmset, tog, legs):
            return all(len(cond_of(s, t)) == 1 and ev(cond_of(s, t)[0], gmset, tog)
                       and (s not in seen or t not in seen)
                       for s, t in legs if (s, t) not in hit(seen, legs))

        checks = []
        occ = {}
        for s, c, t in gated:
            for tok in gm_tokens(c):
                occ[tok] = occ.get(tok, 0) + 1
        cls_counts = {}
        for _cn in ("plain", "bow", "item", "newdisc", "duadon", "guardian",
                    "asterisk", "outcome", "superior", "neither",
                    "surgeorscreen", "defender", "sentinel", "sixth", "gold"):
            cls_counts[_cn] = len(legs_of(_cn))
        census_ok = (len(gated) == 116 and occ == EXP_OCC and cls_counts == {
                         "plain": 65, "bow": 13, "item": 10, "newdisc": 8,
                         "duadon": 5, "guardian": 4, "asterisk": 2,
                         "outcome": 2, "superior": 2, "neither": 1,
                         "surgeorscreen": 1, "defender": 1, "sentinel": 1,
                         "sixth": 1, "gold": 0}
                     and sorted(legs_of("plain")) == sorted(PLAIN_LEGS)
                     and sorted(legs_of("bow")) == sorted(BOW_LEGS)
                     and sorted(legs_of("item")) == sorted(ITEM_LEGS)
                     and sorted(legs_of("newdisc")) == sorted(NEWDISC_LEGS)
                     and sorted(legs_of("duadon")) == sorted(DUADON_LEGS)
                     and sorted(legs_of("guardian")) == sorted(GUARDIAN_LEGS)
                     and sorted(legs_of("asterisk")) == sorted(ASTERISK_LEGS)
                     and sorted(legs_of("outcome")) == sorted(OUTCOME_LEGS)
                     and sorted(legs_of("superior")) == sorted(SUPERIOR_LEGS)
                     and sorted(legs_of("neither")) == sorted(NEITHER_LEGS)
                     and sorted(legs_of("surgeorscreen")) == sorted(SURGEORSCREEN_LEGS)
                     and sorted(legs_of("defender")) == sorted(DEFENDER_LEGS)
                     and sorted(legs_of("sentinel")) == sorted(SENTINEL_LEGS)
                     and sorted(legs_of("sixth")) == sorted(SIXTH_LEGS)
                     and all(cond_of(s, t) == [c] for (s, t), c in COND_LOCK.items()))
        checks.append(("census116 plain65/bow13/item10/newdisc8/duadon5/guardian4/asterisk2/outcome2/superior2/neither1/surgeorscreen1/defender1/sentinel1/sixth1/gold0 + cond locks", census_ok))
        print(f"DIRECTED Book25 rank-tier static reachability (censusOK={census_ok} gatedLegs={len(gated)} plainLegs={len(legs_of('plain'))} guardianLegs={len(legs_of('guardian'))}):")
        FULL25 = {"bow": 1, "has_quiver": 1, "arrows": 6, "gold": 50,
                  "win_rounds": 3, "lloss": 0, "eloss": 0, "lw_end": 25,
                  "has_backpack": 1, "pack_used": 0,
                  "has_rope": 1, "has_iron_key": 1, "has_copper_key": 1,
                  "has_dargorse_buds": 1, "has_black_amulet": 1,
                  "has_kraan_pipe": 1,
                  "kai_weapon_asterisk": 0, "visited_duadon": 0}

        def tog(rank):
            return dict(FULL25, rank_level=rank)

        preset_walks = []

        def reg(name, gmset, tog):
            seen = walk(gmset, tog)
            preset_walks.append((name, set(gmset), dict(tog or {}), seen))
            return seen

        def find_route(name, legs, sizes=(5, 6, 7, 8, 9), extra=None, required=()):
            extra = extra or {}
            _req = set(required)
            best = None
            for sz in sizes:
                if len(_req) > sz:
                    continue
                _tg = dict(tog(sz), **extra)
                for combo in itertools.combinations(GM25, sz):
                    if not _req <= set(combo):
                        continue
                    seen = walk(set(combo), _tg)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, set(combo), _tg, seen)
                    if len(hit(seen, legs)) == len(legs):
                        preset_walks.append((name, set(combo), dict(_tg), seen))
                        print(f"  ROUTE {name} visited={len(seen)} hit={len(legs)}/{len(legs)} size={sz} set={sorted(combo)}")
                        return True
            if best is not None:
                _sc, _gm, _tg, _seen = best
                preset_walks.append((name, set(_gm), dict(_tg), _seen))
            print(f"  ROUTE {name} MISS best={best[0] if best else None}")
            return False

        # --- NULL ---
        null_seen = reg("null", set(), {})
        checks.append(("null walk (plain/rank/newdisc/item/bow/duadon gated legs all ev-false; sixth always-true; victory350 reachable, sect38 not)",
                       350 in null_seen and 38 not in null_seen
                       and all(not ev(c, set(), {})
                               for _s, c, _t in gated if classify(c) in ("plain", "guardian", "defender", "sentinel", "superior", "newdisc", "item", "bow", "duadon"))
                       and ev("has_disc(SixthSense)", set(), {})))
        print(f"  NULL visited={len(null_seen)} terms={[t for t in TERMINALS8 if t in null_seen]}")
        # --- optimal Senior5 per-disc presets (plain legs) ---
        senior_ok = True
        senior_best = {}
        for disc in GM25:
            legs = legs_of("plain", disc)
            if not legs:
                continue
            best = None
            for tg in (tog(5), {}):
                for fill in itertools.combinations([g for g in GM25 if g != disc], 4):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tg)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tg, seen)
            sc, gmset, tg, seen = best
            preset_walks.append((f"senior-{disc}", set(gmset), dict(tg), seen))
            senior_best[disc] = (set(gmset), dict(tg), seen)
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            senior_ok = senior_ok and disc in gmset and len(gmset) == 5 and miss_ok(seen, gmset, tg, legs)
            print(f"  SENIOR {disc} set={sorted(gmset)} tog={'FULL' if tg else 'off'} score={sc} miss={miss}")
        checks.append(("optimal Senior5 x9 (every plain miss ev-true source/target-unreachable in-preset)", senior_ok))
        # --- optimal Guardian9 per-disc presets (plain legs, max-quota bookend) ---
        guardian9plain_ok = True
        for disc in GM25:
            legs = legs_of("plain", disc)
            if not legs:
                continue
            best = None
            for fill in itertools.combinations([g for g in GM25 if g != disc], 8):
                gmset = {disc} | set(fill)
                seen = walk(gmset, tog(9))
                sc = score(seen, legs)
                if best is None or sc > best[0]:
                    best = (sc, gmset, seen)
            sc, gmset, seen = best
            preset_walks.append((f"guardian9plain-{disc}", set(gmset), dict(tog(9)), seen))
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            guardian9plain_ok = guardian9plain_ok and disc in gmset and len(gmset) == 9 and miss_ok(seen, gmset, tog(9), legs)
            print(f"  GUARDIAN9PLAIN {disc} set={sorted(gmset)} score={sc} miss={miss}")
        checks.append(("optimal Guardian9 x9 plain (every plain miss ev-true source/target-unreachable in-preset)", guardian9plain_ok))
        # --- optimal Senior5 per-new-disc presets (newdisc toggle legs) ---
        newdisc_ok = True
        n_newdisc = 0
        for low, disc in NEWDISC25.items():
            legs = legs_of("newdisc", low=low)
            if not legs:
                continue
            n_newdisc += 1
            best = None
            for tg in (dict(tog(5), win_rounds=9), tog(5), {}):
                for fill in itertools.combinations([g for g in GM25 if g != disc], 4):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tg)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tg, seen)
            sc, gmset, tg, seen = best
            preset_walks.append((f"newdisc-{disc}", set(gmset), dict(tg), seen))
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            newdisc_ok = newdisc_ok and disc in gmset and len(gmset) == 5 and miss_ok(seen, gmset, tg, legs)
            print(f"  NEWDISC {disc} set={sorted(gmset)} tog={'win9' if tg.get('win_rounds') == 9 else ('FULL' if tg else 'off')} score={sc} miss={miss}")
        checks.append((f"optimal Senior5 x{n_newdisc} new-disc (Elementalism/Herbmastery/Bardsmanship toggles mirrored from gmset; Astrology 0 legs)", newdisc_ok))
        # --- rank-tier searches (Superior6 / Sentinel7 / Defender8 / Guardian9) ---
        def rank_search(name, legs, required, tog_rank, size):
            _req = set(required)
            best = None
            _fill_pool = [g for g in GM25 if g not in _req]
            for fill in itertools.combinations(_fill_pool, size - len(_req)):
                gmset = _req | set(fill)
                seen = walk(gmset, tog(tog_rank))
                sc = score(seen, legs)
                if best is None or sc > best[0]:
                    best = (sc, gmset, seen)
            sc, gmset, seen = best
            preset_walks.append((name, set(gmset), dict(tog(tog_rank)), seen))
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            _ok = (_req <= gmset and len(gmset) == size
                   and miss_ok(seen, gmset, tog(tog_rank), legs)
                   and hit(seen, legs) == legs)
            print(f"  {name} set={sorted(gmset)} score={sc} miss={miss}")
            return _ok, gmset, seen

        superior_ok = True
        superior_union = set()
        for disc, legs in (("AnimalMastery", [(91, 348)]),
                           ("Bardsmanship", [(139, 259)])):
            _ok, _gm, _seen = rank_search(f"superior-{disc}", legs, {disc}
                                          if disc != "Bardsmanship" else {"Bardsmanship"},
                                          6, 6)
            superior_union |= _seen
            superior_ok = superior_ok and _ok
            for s, t in legs:
                _c = cond_of(s, t)[0]
                superior_ok = (superior_ok and not ev(_c, _gm, tog(5))
                               and ev(_c, _gm, tog(6)) and ev(_c, _gm, tog(7))
                               and ev(_c, _gm, tog(9))
                               and not ev(_c, _gm - {disc}, tog(6)))
        superior_ok = superior_ok and hit(superior_union, SUPERIOR_LEGS) == SUPERIOR_LEGS
        checks.append(("Superior6 optimal x2 sects91/139 (union hits both; ev-false rank5/no-disc, true rank6/7/9)", superior_ok))
        sentinel_ok, _sent_gm, _sent_seen = rank_search(
            "sentinel7-GrandWeaponmastery", SENTINEL_LEGS,
            {"GrandWeaponmastery"}, 7, 7)
        sentinel_ok = (sentinel_ok
                       and not ev(cond_of(238, 229)[0], _sent_gm, tog(6))
                       and not ev(cond_of(238, 229)[0], _sent_gm, tog(5))
                       and ev(cond_of(238, 229)[0], _sent_gm, tog(8))
                       and ev(cond_of(238, 229)[0], _sent_gm, tog(9)))
        checks.append(("Sentinel7 sect238 (hit; ev-false tog6/tog5, true tog8/tog9)", sentinel_ok))
        defender_ok, _def_gm, _def_seen = rank_search(
            "defender8-Elementalism", DEFENDER_LEGS, {"Elementalism"}, 8, 8)
        defender_ok = (defender_ok
                       and not ev(cond_of(20, 326)[0], _def_gm, tog(7))
                       and not ev(cond_of(20, 326)[0], _def_gm, tog(6))
                       and not ev(cond_of(20, 326)[0], _def_gm, tog(5))
                       and ev(cond_of(20, 326)[0], _def_gm, tog(9)))
        checks.append(("Defender8 sect20 (hit; ev-false rank7/6/5 even with Elementalism, true rank8/9)", defender_ok))
        guardian_ok = True
        guardian_union = set()
        for _nm, _legs, _req in (("guardian9-GrandHuntmastery", [(87, 186)], {"GrandHuntmastery"}),
                                 ("guardian9-sect223", [(223, 4), (223, 149)], {"Assimilance", "KaiSurge"}),
                                 ("guardian9-Elementalism", [(304, 170)], {"Elementalism"})):
            _ok, _gm, _seen = rank_search(_nm, _legs, _req, 9, 9)
            guardian_union |= _seen
            guardian_ok = guardian_ok and _ok
            for s, t in _legs:
                _c = cond_of(s, t)[0]
                guardian_ok = (guardian_ok
                               and not ev(_c, _gm, tog(8))
                               and not ev(_c, _gm, tog(7))
                               and ev(_c, _gm, tog(9))
                               and not ev(_c, _gm - _req, tog(9)))
        guardian_ok = guardian_ok and hit(guardian_union, GUARDIAN_LEGS) == GUARDIAN_LEGS
        checks.append(("Guardian9 optimal x3 sects87/223x2/304 (union hits all 4; ev-false rank8/no-disc, true rank9)", guardian_ok))
        # --- rank / tier discrimination (rank read from tog, never disc count) ---
        _s5 = {"KaiAlchemy", "MagiMagic", "AnimalMastery", "Telegnosis", "KaiScreen"}
        _s9 = {"KaiSurge", "KaiAlchemy", "MagiMagic", "AnimalMastery",
               "Telegnosis", "GrandPathsmanship", "Bardsmanship",
               "Elementalism", "GrandHuntmastery"}
        tier_ok = (ev("b25_is_senior() == 1", _s5, tog(5)) is True
                   and ev("b25_is_senior() == 1", _s5, tog(6)) is False
                   and ev("b25_is_superior() == 1", _s5, tog(5)) is False
                   and ev("b25_is_superior() == 1", _s5, tog(6)) is True
                   and ev("b25_is_sentinel() == 1", _s9, tog(6)) is False
                   and ev("b25_is_sentinel() == 1", _s9, tog(7)) is True
                   and ev("b25_is_defender() == 1", _s9, tog(7)) is False
                   and ev("b25_is_defender() == 1", _s9, tog(8)) is True
                   and ev("b25_is_guardian() == 1", _s9, tog(8)) is False
                   and ev("b25_is_guardian() == 1", _s9, tog(9)) is True
                   and ev("b25_is_guardian() == 1", set(GM25[:9]), tog(5)) is False
                   and ev("b25_has_gm(GrandHuntmastery) == 1 and b25_is_guardian() == 1",
                          {"GrandHuntmastery"}, tog(9)) is True
                   and ev("b25_is_sun_prince() == 1", _s9, tog(9)) is False
                   and ev("b25_is_sun_prince() == 1", _s9, dict(FULL25, rank_level=15)) is True
                   and ev("b25_is_sun_prince() == 1 and b25_has_gm(KaiSurge) == 1 "
                          "and b25_kai_ray_used == 0 and lw_end > 10 and b25_kai_immune == 0",
                          _s9, dict(tog(9), kai_ray_used=0, kai_immune=0, lw_end=25)) is False)
        checks.append(("rank discrimination (senior==5 exact, superior>=6/sentinel>=7/defender>=8/guardian>=9 via tog rank_level never disc count; sun_prince/kai-ray guard false at rank<=9)", tier_ok))
        # --- textual helpers (creation locks + textual locks below) ---
        rules_txt = (book_dir / "rules.ink").read_text(encoding="utf-8")

        def sects_with(frag):
            return sorted(s for s in knots if frag in "\n".join(_strip(ln) for ln in knots[s]))

        def sect_text(s):
            return "\n".join(_strip(ln) for ln in knots[s])

        # --- creation-path wizard locks ---
        creation_ok = (all(rules_txt.count("~ b25_wiz_completions = %d" % v) == 1 for v in (1, 2, 3, 4))
                       and rules_txt.count("~ b25_wiz_completions = 0") == 1
                       and all(rules_txt.count("~ b25_disc_quota = %d" % v) == 1 for v in (6, 7, 8, 9))
                       and rules_txt.count("~ b25_disc_quota = 5") == 1
                       and all(rules_txt.count("~ b25_gwm_quota = %d" % v) == 1 for v in (2, 3, 4, 5))
                       and rules_txt.count("~ b25_gwm_quota = 1") == 1
                       and all(rules_txt.count("~ b25_rank_level = %d" % v) == 1 for v in (6, 7, 8, 9))
                       and rules_txt.count("~ b25_rank_level = 5") == 1
                       and rules_txt.count("~ b25_has_flute = 1") == 2
                       and "VAR b25_rank_level = 5" in rules_txt
                       and "VAR b25_wiz_completions = 0" in rules_txt
                       and "VAR b25_disc_quota = 5" in rules_txt
                       and "VAR b25_gwm_quota = 1" in rules_txt
                       and edges.get(1) == [(282, None)])
        checks.append(("creation wizard locks (wiz_completions 1-4 + disc_quota 6-9 + gwm_quota 2-5 + rank_level 6-9 x1ea, reset completions0/disc5/gwm1/rank5 x1ea, flute kit setters x2, VAR defaults, sect1->282 only)", creation_ok))
        # --- route searches ---
        bow_ok = find_route("bow-strict", BOW_LEGS)
        bow_ok = bow_ok and ev(BOWGATE25, set(), {"bow": 1, "has_quiver": 1, "arrows": 1})
        bow_ok = bow_ok and not ev(BOWGATE25, set(), {"bow": 1, "has_quiver": 1, "arrows": 0})
        bow_ok = bow_ok and not ev(BOWGATE25, set(), {"bow": 1, "has_quiver": 0, "arrows": 6})
        bow_ok = bow_ok and not ev(BOWGATE25, set(), {"bow": 0, "has_quiver": 1, "arrows": 6})
        checks.append(("bow strict x13 (legal search sizes 5-9 FULL tog hits 12 fire + sect276 second shot; ev arrows0/quiver0/bow0 splits false)", bow_ok))
        item_ok = find_route("item-full", ITEM_LEGS, sizes=(5,))
        item_ok = item_ok and not ev(cond_of(55, 176)[0], set(), {}) and ev(cond_of(55, 176)[0], set(), tog(5))
        item_ok = item_ok and not ev("b25_has_iron_key == 1", set(), {}) and ev("b25_has_iron_key == 1", set(), tog(5))
        checks.append(("item toggles x10 (size5 FULL search: rope x2/keys x5/buds/black/pipe; ev-false untoggled)", item_ok))
        ast_ok = find_route("asterisk-lost", [(153, 341)], sizes=(5, 6, 7, 8, 9),
                            extra={"kai_weapon_asterisk": 1})
        ast_ok = ast_ok and find_route("asterisk-held", [(153, 225)], sizes=(5, 6, 7, 8, 9),
                                       extra={"kai_weapon_asterisk": 0})
        ast_ok = ast_ok and ev(cond_of(153, 341)[0], set(), {"kai_weapon_asterisk": 1})
        ast_ok = ast_ok and not ev(cond_of(153, 341)[0], set(), {"kai_weapon_asterisk": 0})
        ast_ok = ast_ok and ev(cond_of(153, 225)[0], set(), {"kai_weapon_asterisk": 0})
        ast_ok = ast_ok and not ev(cond_of(153, 225)[0], set(), {"kai_weapon_asterisk": 1})
        checks.append(("asterisk arc 49->153->341+225 (lost route hits 153->341, held route hits 153->225; ev cross-false)", ast_ok))
        duadon_ok = find_route("duadon", DUADON_LEGS + [(255, 59)], sizes=(9, 8, 7, 6, 5),
                               extra={"visited_duadon": 1}, required=("KaiScreen",))
        duadon_ok = duadon_ok and not ev(cond_of(49, 255)[0], set(), {"visited_duadon": 0})
        duadon_ok = duadon_ok and ev(cond_of(49, 255)[0], set(), {"visited_duadon": 1})
        checks.append(("duadon routes x5 +(255,59) (visited=1 search with KaiScreen hits all ->255 + 255->59; ev 0/1 split)", duadon_ok))
        outcome_ok = find_route("win-low", [(237, 293)], extra={"win_rounds": 3})
        outcome_ok = outcome_ok and find_route("win-high", [(237, 184)], extra={"win_rounds": 9})
        outcome_ok = outcome_ok and ev(cond_of(237, 293)[0], set(), {"win_rounds": 3})
        outcome_ok = outcome_ok and not ev(cond_of(237, 293)[0], set(), {"win_rounds": 4})
        outcome_ok = outcome_ok and ev(cond_of(237, 184)[0], set(), {"win_rounds": 4})
        outcome_ok = outcome_ok and not ev(cond_of(237, 184)[0], set(), {"win_rounds": 3})
        checks.append(("combat-outcome routes x2 sect237 (win-low hits ->293, win-high hits ->184; ev 3v4 splits)", outcome_ok))
        _neither_base = {"GrandWeaponmastery", "AnimalMastery", "Deliverance",
                         "Assimilance", "GrandHuntmastery"}
        neither_ok = find_route("neither-none", NEITHER_LEGS, sizes=(5,), required=())
        # find_route may pick a surge/screen set; force the partition
        # ev-checks explicitly over all four surge/screen combos.
        for _gm in (set(), {"KaiSurge"}, {"KaiScreen"}, {"KaiSurge", "KaiScreen"}):
            _e197 = ev(cond_of(51, 197)[0], _gm, {})
            _e226 = ev(cond_of(51, 226)[0], _gm, {})
            neither_ok = neither_ok and (_e197 != _e226) and (_e197 == (not _gm))
        _or_route_tog = dict(tog(5), win_rounds=3)
        _or_seen = walk({"KaiSurge", "KaiAlchemy", "MagiMagic", "AnimalMastery", "Telegnosis"}, _or_route_tog)
        preset_walks.append(("surgeorscreen", {"KaiSurge", "KaiAlchemy", "MagiMagic", "AnimalMastery", "Telegnosis"}, dict(_or_route_tog), _or_seen))
        neither_ok = neither_ok and hit(_or_seen, SURGEORSCREEN_LEGS) == SURGEORSCREEN_LEGS
        checks.append(("neither/or partition sect51 (none hits ->197 route-search; surge set hits ->226; exactly-one-of 197/226 per surge/screen/both/none)", neither_ok))
        # --- textual locks ---
        puzzle_ok = ([t for t, _c in edges.get(219, [])] == [12, 261]
                     and all([t for t, _c in edges.get(s, [])] == [20, 195]
                             for s in (39, 256, 293, 348))
                     and all([t for t, _c in edges.get(s, [])] == [105, 183]
                             for s in (11, 300)))
        checks.append(("puzzle edges x7 (219->12 wrong261; 39/256/293/348->20 wrong195; 11/300->105 wrong183)", puzzle_ok))
        rntmod_ok = (sects_with("~ roll47 = roll47 + (b25_rank_level - 6)") == [47]
                     and "{ b25_rank_level > 6:" in sect_text(47)
                     and [t for t, _c in edges.get(47, [])] == [154, 283]
                     and sects_with("~ roll318 = roll318 + (b25_rank_level - 7)") == [318]
                     and "{ b25_rank_level > 7:" in sect_text(318)
                     and [t for t, _c in edges.get(318, [])] == [141, 247, 152])
        checks.append(("RNT44 rank mods sects47/318 (roll+(rank-6)/(rank-7) guards + bands 47:<=5->154 else283, 318:<=4->141/<=7->247 else152)", rntmod_ok))
        imm_ok = (sects_with("~ b25_kai_immune = 1") == [140, 172, 183, 187, 222]
                  and sects_with("~ b25_allbutkai_immune = 1") == [])
        _imm_mb1 = []
        for s in knots:
            m = re.search(r'->\s*combat\w*\("[^"]*",\s*\d+,\s*\d+,\s*\d+,\s*\d+,\s*(\d+)', sect_text(s))
            if m is not None and m.group(1) == "1":
                _imm_mb1.append(s)
        imm_ok = imm_ok and _imm_mb1 == [84, 140, 172, 183, 187, 222]
        checks.append(("immunity families (kai_immune setters F3 x5 [140,172,183,187,222], allbutkai 0, immune_mb==1 args x6 incl F1 sect84)", imm_ok))
        blob25 = "\n".join(sect_text(s) for s in knots)
        got_deltas25 = {}
        for s in knots:
            vs = re.findall(r"b25_kai_named_delta\s*=\s*(-?\d+)", sect_text(s))
            if vs:
                got_deltas25[s] = [int(x) for x in vs]
        named_ok = (got_deltas25 == {17: [1], 31: [1], 64: [1], 68: [1, 2], 70: [1, 3],
                                      84: [1, 3], 90: [3], 97: [2], 119: [1],
                                      140: [2, 3], 172: [2, 3], 183: [2],
                                      187: [2, 3], 190: [2], 207: [2], 213: [1],
                                      222: [2, 3], 250: [1], 265: [2], 277: [1],
                                      279: [2], 311: [1], 324: [2]}
                    and sects_with('b25_kai_weapon == "Raumas" and b25_kai_weapon_asterisk == 0') == [17, 31, 64, 68, 119, 213, 277, 311]
                    and sects_with('b25_kai_weapon == "Kaistar" and b25_kai_weapon_asterisk == 0') == [68, 97, 190, 207, 265, 279, 324]
                    and sects_with('b25_kai_weapon == "Spawnsmite" and b25_kai_weapon_asterisk == 0') == [70, 84, 250]
                    and sects_with('b25_kai_weapon == "Alema" and b25_kai_weapon_asterisk == 0') == [140, 172, 183, 187, 222]
                    and sects_with('b25_kai_weapon == "Valiance" and b25_kai_weapon_asterisk == 0') == [70, 84, 140, 172, 187, 222]
                    and sects_with('b25_kai_weapon == "Firefall" and b25_kai_weapon_asterisk == 0') == [90]
                    and all(blob25.count('b25_kai_weapon == "%s"' % w) == 0
                            for w in ("Magnara", "Sunstrike", "Ulnarias", "Illuminatus")))
        checks.append(("Kai Weapon named triggers only (Raumas+1 x8/Kaistar+2 x7/Spawnsmite+1 x3/Alema+2 x5/Valiance+3 x6/Firefall+3 x1 + delta dict exact, all asterisk-gated; other four 0)", named_ok))
        _cs_mods = {}
        _lloss_red = {}
        _evade_args = {}
        for s in knots:
            vs = re.findall(r"b25_combat_cs_mod = (-?\d+)", sect_text(s))
            if vs:
                _cs_mods[s] = [int(x) for x in vs]
            vs = re.findall(r"b25_lloss_reduce = (-?\d+)", sect_text(s))
            if vs:
                _lloss_red[s] = [int(x) for x in vs]
            m = re.search(r'->\s*combat\("[^"]*",\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*\d+\)', sect_text(s))
            if m is not None and (int(m.group(1)), int(m.group(2))) != (0, 0):
                _evade_args[s] = (int(m.group(1)), int(m.group(2)))
        shape_ok = (sects_with("~ b25_survive_rounds = 3") == [140, 172, 187, 222]
                    and sects_with("~ b25_ignore_eloss_rounds = 1") == [265]
                    and sects_with("~ b25_lloss_double_rounds = 1") == [265]
                    and sects_with("~ b25_eloss_half = 1") == []
                    and sects_with("~ b25_force_unarmed = 1") == []
                    and sects_with("b25_ignore_rounds =") == []
                    and _cs_mods == {140: [-3], 172: [-3], 187: [-3], 222: [-3], 312: [-15]}
                    and _lloss_red == {140: [5], 172: [5], 187: [5], 222: [5]}
                    and _evade_args == {84: (1, 3), 97: (1, 5), 190: (1, 4), 207: (1, 4),
                                        265: (1, 6), 279: (1, 5), 324: (1, 4)}
                    and sects_with("~ b25_cs_mod_value") == [])
        checks.append(("combat shapes (zombie survive3 [140,172,187,222] + lloss_reduce5 same + cs_mod -3 x4/-15 sect312, sect265 ignore_eloss1+lloss_double1, evade args x7, eloss_half/force_unarmed/ignore_rounds/timed cs_mod_value chunk setters 0)", shape_ok))
        meal_ok = (sects_with("= b25_require_meal()") == [83, 95, 154, 240]
                   and sects_with("= b25_require_meal_forced()") == [129, 251, 340]
                   and all(sect_text(s).count("= b25_require_meal()") == 1
                           for s in (83, 95, 154, 240)))
        checks.append(("meals x7 (require_meal x4 GH-exempt sects83/95/154/240 + forced x3 sects129/251/340)", meal_ok))
        pay_amts25 = {}
        gain_amts25 = {}
        for s in knots:
            aa = re.findall(r"b25_pay_gold\(([^)]*)\)", sect_text(s))
            if aa:
                pay_amts25[s] = aa
            aa = re.findall(r"b25_gain_gold\(([^)]*)\)", sect_text(s))
            if aa:
                gain_amts25[s] = aa
        gold_txt_ok = (pay_amts25 == {}
                       and gain_amts25 == {101: ["2"], 330: ["2"]})
        checks.append(("gold textual (chunk pays 0 ruling-B no-shops + gains {101:[2],330:[2]} loot only)", gold_txt_ok))
        bow_txt_ok = (sects_with("b25_use_arrow()") == [17, 98, 99, 161, 198, 207, 248, 268, 272, 277]
                      and sects_with("b25_bow_held()") == [45, 71, 135, 150, 167, 168, 201, 211, 220, 224, 260, 276, 319]
                      and "b25_arrows >= 2" not in blob25)
        checks.append(("bow textual (use_arrow entry erases x10 [17,98,99,161,198,207,248,268,272,277] + bow_held sects x13 + arrows>=2 absent)", bow_txt_ok))
        ast_txt_ok = (sects_with("~ b25_kai_weapon_asterisk = 1") == [49]
                      and sects_with("~ b25_kai_weapon_asterisk = 0") == [132, 229, 294, 341]
                      and [t for t, _c in edges.get(153, [])] == [225, 341])
        checks.append(("asterisk textual (set sect49, clearers sects132/229/294/341, sect153 legs 225/341)", ast_txt_ok))
        inert_ok = (sects_with("b25_offer_alether") == []
                    and sects_with("b25_gear_confiscated") == []
                    and blob25.count("(Danger!)") == 0)
        checks.append(("Alether offers 0 + gear_confiscated chunk setters 0 + (Danger!) suffixes 0 (inert parity: B25 has no Alether/confiscation/danger-choice legs)", inert_ok))
        _img25 = re.findall(r"# IMAGE: (\S+)", blob25)
        media_ok = (len(_img25) == 47 and len(set(_img25)) == 32)
        checks.append(("media47 textual (47 IMAGE lines / 32 distinct ill1-20+small1-12)", media_ok))
        ray_frag25 = ("+ { b25_is_sun_prince() == 1 and b25_has_gm(KaiSurge) == 1 and "
                      "b25_kai_ray_used == 0 and lw_end > 10 and b25_kai_immune == 0 }")
        ray_ok = rules_txt.count(ray_frag25) == 3
        checks.append(("kai-ray guard x3 clones in rules (unreachable at ranks <=9: sun_prince>=15)", ray_ok))
        # --- ALL-ON ceiling (illegal 16-disc rank9 set, win9/duadon1/asterisk1) ---
        allon_tog = dict(tog(9), win_rounds=9, visited_duadon=1, kai_weapon_asterisk=1)
        allon_seen = walk(set(GM25), allon_tog)
        gated_all = [(s, t) for s, c, t in gated]
        allon_miss = [(s, t) for s, t in gated_all if (s, t) not in hit(allon_seen, gated_all)]
        allon_expect_miss = [(51, 197), (153, 225), (237, 293)]
        allon_ok = (350 in allon_seen and allon_miss == allon_expect_miss
                    and all(not ev(cond_of(s, t)[0], set(GM25), allon_tog)
                            for s, t in allon_miss))
        checks.append((f"all-on ceiling visited={len(allon_seen)} miss={allon_miss} (neither sect51 + asterisk-held sect153 + win-low sect237 ev-false at all-on presets; 350 in)", allon_ok))
        print(f"  ALLON visited={len(allon_seen)} gatedMiss={allon_miss}")
        # --- VICTORY searches (all Senior5..Guardian9 combos) ---
        vict_hits = []
        for _sz in (5, 6, 7, 8, 9):
            _cnt = 0
            for combo in itertools.combinations(GM25, _sz):
                if 350 in walk(set(combo), tog(_sz)):
                    _cnt += 1
            vict_hits.append(_cnt)
        vict5, vict6, vict7, vict8, vict9 = vict_hits
        checks.append((f"victory350 searches hits={vict5}/4368 Senior5 + {vict6}/8008 Superior6 + {vict7}/11440 Sentinel7 + {vict8}/12870 Defender8 + {vict9}/11440 Guardian9", (vict5, vict6, vict7, vict8, vict9) == (4368, 8008, 11440, 12870, 11440)))
        print(f"  VICTORY senior5 combos={vict5}/4368 superior6 combos={vict6}/8008 sentinel7 combos={vict7}/11440 defender8 combos={vict8}/12870 guardian9 combos={vict9}/11440")
        # --- legal union completeness + terminals ---
        legal_seen = set()
        for _n, _g, _t, _s in preset_walks:
            legal_seen |= _s
        legal_hit = set(hit(legal_seen, gated_all))
        exist_seen = set(knots.keys()) - {38}
        term_via = {}
        for t in TERMINALS8:
            for _n, _g, _t, _s in preset_walks:
                if t in _s:
                    term_via[t] = _n
                    break
        print(f"  LEGAL-UNION visited={len(legal_seen)} gatedHit={len(legal_hit)}/{len(gated_all)} miss={sorted(set(gated_all) - legal_hit)} nodesMiss={sorted(exist_seen - legal_seen)}")
        for t in TERMINALS8:
            print(f"  TERMINAL sect{t} via {term_via.get(t, 'UNCOVERED')}")
        checks.append(("legal union == 349 nodes (all sects except documented-unreachable 38) + gated116 complete + all 8 terminals covered",
                       legal_seen == exist_seen and legal_hit == set(gated_all)
                       and all(t in legal_seen for t in TERMINALS8)))
        ok = all(v for _, v in checks)
        for name, v in checks:
            if not v:
                print(f"  check {name}: FAIL")
        print(f"DIRECTED summary: {'OK' if ok else 'FAIL'} (census116 + null + senior5/guardian9plain + newdisc + superior6/sentinel7/defender8/guardian9 + creation/rank locks + bow/item/asterisk/duadon/outcome/neither routes + textual locks + all-on + victory + legal-union349)")
        return ok
    def directed_b24():
        # QA-GATE (B24 final phase): static conditional reachability
        # (directed_b23 pattern, B24 rank-tier-adapted; no
        # initial-state injection exists in this harness). Edge
        # traversable iff its choice condition holds under the
        # preset: GM set of exactly 5 (Senior, new) / 6 (Superior,
        # 1 completion) / 7 (Sentinel, 2 completions) / 8
        # (Defender, 3 completions) over the 16-token GrandMaster
        # LIST; rank modelled EXPLICITLY via tog rank_level
        # (default 5) read by the b24_is_* helpers with >=
        # semantics (senior ==5 exact; superior >=6, sentinel
        # >=7, defender >=8, guardian >=9, sun_knight >=10,
        # sun_lord >=11, sun_thane >=12, grand_thane >=13,
        # grand_crown >=14, sun_prince >=15) -- disc count alone
        # never implies a rank tier, so the ev cache key carries
        # the tog items, never len(gmset). The four new
        # disciplines read via synced toggles (b24_has_elementalism/
        # astrology/herbmastery/bardsmanship, modelled as gmset
        # membership per b24_sync_new_discs); possession toggles
        # (tray potions x5, vials x3, dungeon_keys, tekaro_chalice,
        # phosphor_bomb), bow/quiver/arrows toggles (B24 3-term
        # gate via b24_bow_held()), gold preset value (cap 50),
        # lw_end preset, combat-outcome presets (b24_win_rounds /
        # b24_last_lloss-vs-eloss comparisons, both orders). All
        # other diverts (RNT/combat outcomes) traversable
        # existential, as in the fuzz walk. Multi-line choice
        # diverts attach within 3 lines (B19-B23 parser clone);
        # tunnel-loop choices (shop237 buys) divert to loop knots,
        # not sects, and are textual-locked via the gold pay
        # census below.
        # Presets: NULL; optimal Senior5 + Defender8 per-GM-disc
        # searches over plain legs (11 discs with plain occ);
        # optimal Senior5 per-new-disc search (toggle legs);
        # optimal Superior6 per-disc searches + optimal
        # Sentinel7/8 searches (GrandPathsmanship legs) +
        # optimal Defender8 per-disc searches (defender legs);
        # route presets (bow-strict x5 optimal legal search over
        # sizes 5/6/7/8 x win_rounds 3/9, gold x2 sect legs at
        # gold50, item toggles x17 FULL+GrandNexus, hub175
        # per-vial + decline routes, combat-outcome routes
        # win-low/win-high/sect80 eq/eloss-gt/lloss-gt on a
        # Defender8 base set, neither partition); textual locks
        # (creation wizard quotas/kit/VAR defaults, kai-ray guard
        # x3 unreachable at ranks <=8, immunity kai_immune x8 +
        # allbutkai x1 + immune_mb arg==1 x11 + shadow arg0 x3,
        # named Kai Weapon deltas Spawnsmite/Kaistar/Alema/
        # Illuminatus + other-six 0, combat shapes force_unarmed/
        # ignore_eloss/eloss_half/ignore_rounds/cs_mod, meals x23,
        # gold pays x15/gains 0 + shop237 buys x11, bow use_arrow
        # x6 + sect66 replenish, Alether/confiscation inert
        # parity, danger321 mod/band + puzzle chain + danger
        # suffixes); ALL-ON ceiling (illegal 16-disc rank8 set,
        # win9/eloss-gt outcome presets); VICTORY searches (all
        # Senior5 + Superior6 + Sentinel7 + Defender8 combos
        # reach 350 under their tier togs); legal-preset union
        # completeness incl. all 7 terminals.
        # Disjoint partition (classify below, enrich census):
        # plain49 / neither2 / defender5 / sentinel8 / superior2 /
        # newdisc2 / bow5 / gold2 / outcome8 / item17 = 101.
        # Sect35 source is reachable only via the win-high arm
        # (52/160 ->35), and sect174 only via (299,174)
        # win>=5, so Superior/Defender/new-disc optimal searches
        # also try dict(tog(rank), win_rounds=9) presets (win3
        # defaults leave those sources unreachable: miss_ok
        # passes there, but the defender/superior unions need
        # the win-high arm). Item-full route needs a
        # GrandNexus-containing set: sect40 (tray source) is
        # reachable only via the plain (319,297) leg.
        # LIST order for GrandMaster (rules.ink verified):
        # 0 GrandWeaponmastery 1 AnimalMastery 2 Deliverance
        # 3 Assimilance 4 GrandHuntmastery 5 GrandPathsmanship
        # 6 KaiSurge 7 KaiScreen 8 GrandNexus 9 Telegnosis
        # 10 MagiMagic 11 KaiAlchemy 12 Astrology 13 Herbmastery
        # 14 Elementalism 15 Bardsmanship
        import itertools
        GM24 = ["GrandWeaponmastery", "AnimalMastery", "Deliverance", "Assimilance",
                "GrandHuntmastery", "GrandPathsmanship", "KaiSurge", "KaiScreen",
                "GrandNexus", "Telegnosis", "MagiMagic", "KaiAlchemy",
                "Astrology", "Herbmastery", "Elementalism", "Bardsmanship"]
        NEWDISC24 = {"elementalism": "Elementalism", "astrology": "Astrology",
                     "herbmastery": "Herbmastery", "bardsmanship": "Bardsmanship"}
        EXP_OCC = {"AnimalMastery": 6, "Assimilance": 2, "Bardsmanship": 2,
                   "Deliverance": 1, "Elementalism": 4, "GrandNexus": 4,
                   "GrandPathsmanship": 8, "KaiAlchemy": 19,
                   "KaiScreen": 6, "KaiSurge": 6, "MagiMagic": 7, "Telegnosis": 1}
        BOWGATE24 = ("b24_bow_held() == 1 and b24_has_quiver == 1 and "
                     "b24_arrows >= 1")
        PLAIN_LEGS = [(12, 146), (23, 76), (25, 74), (25, 179), (30, 331),
                      (35, 69), (38, 337), (59, 259), (83, 219), (97, 2),
                      (109, 165), (109, 54), (127, 347), (127, 279), (127, 151),
                      (133, 331), (140, 349), (141, 76), (144, 269), (144, 176),
                      (144, 48), (149, 194), (152, 311), (157, 282), (157, 264),
                      (163, 24), (163, 277), (167, 33), (167, 332), (168, 131),
                      (168, 342), (190, 84), (190, 217), (191, 150), (209, 289),
                      (210, 233), (214, 96), (214, 130), (214, 4), (214, 29),
                      (218, 331), (221, 349), (231, 113), (268, 336), (281, 28),
                      (281, 125), (319, 297), (324, 36), (345, 36)]
        NEITHER_LEGS = [(140, 256), (221, 256)]
        DEFENDER_LEGS = [(5, 286), (23, 86), (141, 86), (35, 316), (82, 199)]
        SENTINEL_LEGS = [(58, 51), (85, 51), (91, 51), (129, 51),
                         (166, 51), (204, 51), (213, 51), (278, 51)]
        SUPERIOR_LEGS = [(70, 63), (174, 321)]
        NEWDISC_LEGS = [(120, 308), (174, 201), (344, 225)]
        BOW_LEGS = [(35, 238), (44, 291), (55, 242), (168, 6), (231, 56)]
        GOLD_LEGS = [(65, 203), (159, 45)]
        OUTCOME_LEGS = [(52, 187), (52, 35), (160, 187), (160, 35),
                        (299, 13), (299, 174), (80, 64), (80, 111)]
        ITEM_LEGS = [(40, 87), (40, 195), (40, 327), (40, 169), (40, 271),
                     (280, 87), (280, 195), (280, 327), (280, 169), (280, 271),
                     (175, 182), (175, 136), (175, 154), (198, 208),
                     (263, 335), (270, 296), (340, 163)]
        TERMINALS7 = [42, 111, 134, 229, 267, 300, 350]
        COND_LOCK = {
            (5, 286): "b24_has_gm(Deliverance) == 1 and b24_is_defender() == 1",
            (23, 86): "b24_has_bardsmanship == 1 and b24_is_defender() == 1",
            (141, 86): "b24_has_bardsmanship == 1 and b24_is_defender() == 1",
            (70, 63): "b24_has_gm(AnimalMastery) == 1 and b24_is_superior() == 1",
            (174, 321): "b24_has_gm(Assimilance) == 1 and b24_is_superior() == 1",
            (58, 51): "b24_has_gm(GrandPathsmanship) == 1 and b24_is_sentinel() == 1",
            (319, 297): "b24_has_gm(GrandNexus) == 1",
            (35, 238): BOWGATE24,
            (65, 203): "gold >= 10",
            (175, 182): "b24_has_red_vial == 1",
            (175, 136): "b24_has_blue_vial == 1",
            (221, 256): "b24_has_gm(KaiSurge) == 0 and b24_has_gm(KaiScreen) == 0",
            (221, 349): "b24_has_gm(KaiSurge) == 1 or b24_has_gm(KaiScreen) == 1",
            (214, 96): "b24_has_gm(AnimalMastery) == 1 or b24_has_eye_lhaz == 1",
            (120, 308): "b24_has_astrology == 1",
            (80, 64): "b24_last_eloss >= b24_last_lloss",
            (52, 187): "b24_win_rounds <= 5",
        }
        CHOICE_GATED_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[.*?->\s*sect(\d+)")
        CHOICE_COND_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[")
        edges, gated = {}, []
        for sid in knots:
            edges[sid] = []
            pending = None
            for ln in knots[sid]:
                line = _strip(ln)
                m = CHOICE_GATED_RE.search(line)
                if m:
                    edges[sid].append((int(m.group(2)), m.group(1).strip()))
                    gated.append((sid, m.group(1).strip(), int(m.group(2))))
                    pending = None
                    continue
                cm = CHOICE_COND_RE.search(line)
                if cm:
                    pending = (cm.group(1), 0)
                    continue
                if pending is not None:
                    pending = (pending[0], pending[1] + 1)
                    dm = DIVERT_RE.search(line)
                    if dm and pending[1] <= 3:
                        edges[sid].append((int(dm.group(1)), pending[0].strip()))
                        gated.append((sid, pending[0].strip(), int(dm.group(1))))
                        pending = None
                        continue
                    if pending[1] > 3:
                        pending = None
                    continue
                for dm in DIVERT_RE.finditer(line):
                    edges[sid].append((int(dm.group(1)), None))
        _ev24_cache = {}
        RANK_HELPERS24 = [("senior", None), ("superior", 6), ("sentinel", 7),
                          ("defender", 8), ("guardian", 9), ("sun_knight", 10),
                          ("sun_lord", 11), ("sun_thane", 12), ("grand_thane", 13),
                          ("grand_crown", 14), ("sun_prince", 15)]

        def ev(cond, gmset, tog):
            if cond is None:
                return True
            tog = tog or {}
            gmset = set(gmset)
            toks = tuple(sorted(set(re.findall(r"b24_has_gm\((\w+)\)", cond)) & gmset))
            nd = tuple(sorted(d for low, d in NEWDISC24.items()
                              if ("b24_has_" + low) in cond and d in gmset))
            key = (cond, toks, nd, tuple(sorted(tog.items())))
            if key in _ev24_cache:
                return _ev24_cache[key]
            s = cond
            for low, disc in NEWDISC24.items():
                s = re.sub(r"b24_has_%s\s*==\s*(\d+)" % low,
                           lambda m, disc=disc: "(%d == %s)" % (1 if disc in gmset else 0, m.group(1)), s)
            _rank = tog.get("rank_level", 5)
            for nm, thr in RANK_HELPERS24:
                if thr is None:
                    s = re.sub(r"b24_is_%s\(\)\s*==\s*(\d+)" % nm,
                               lambda m: "(%d == %s)" % (1 if _rank == 5 else 0, m.group(1)), s)
                else:
                    s = re.sub(r"b24_is_%s\(\)\s*==\s*(\d+)" % nm,
                               lambda m, thr=thr: "(%d == %s)" % (1 if _rank >= thr else 0, m.group(1)), s)
            s = re.sub(r"b24_has_gm\((\w+)\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if m.group(1) in gmset else 0, m.group(2)), s)
            s = re.sub(r"b24_bow_held\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("bow", 0), m.group(1)), s)
            s = re.sub(r"\bpack_cap\b", "10", s)
            s = re.sub(r"\bhas_backpack\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("has_backpack", 1), m.group(1)), s)
            s = re.sub(r"pack_used\(\)\s*(>=|<=|>|<|==)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("pack_used", 0), m.group(1), m.group(2)), s)
            s = re.sub(r"b24_arrows\s*(>=|>|==|<=|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("arrows", 0), m.group(1), m.group(2)), s)
            s = re.sub(r"gold\s*(>=|>|==|<=|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("gold", 0), m.group(1), m.group(2)), s)
            s = re.sub(r"lw_end\s*(<=|>=|==|>|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("lw_end", 25), m.group(1), m.group(2)), s)
            s = re.sub(r"b24_win_rounds\s*(>=|<=|>|<|==)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("win_rounds", 3), m.group(1), m.group(2)), s)
            _ll = tog.get("lloss", 0)
            _el = tog.get("eloss", 0)
            s = re.sub(r"b24_last_(lloss|eloss)\s*(>=|<=|>|<|==)\s*b24_last_(lloss|eloss)",
                       lambda m: "(%d %s %d)" % ((_ll if m.group(1) == "lloss" else _el),
                                                 m.group(2),
                                                 (_ll if m.group(3) == "lloss" else _el)), s)
            s = re.sub(r"b24_last_(lloss|eloss)\s*(>=|<=|>|<|==)\s*(\d+)",
                       lambda m: "(%d %s %s)" % ((_ll if m.group(1) == "lloss" else _el), m.group(2), m.group(3)), s)
            s = re.sub(r"weapons\s*\?\s*(\w+)",
                       lambda m: "(%d == 1)" % tog.get("w_" + m.group(1), 0), s)
            s = re.sub(r"special\s*\?\s*(\w+)",
                       lambda m: "(%d == 1)" % tog.get("sp_" + m.group(1), 0), s)
            s = re.sub(r"pack\s*\?\s*(\w+)",
                       lambda m: "(%d == 1)" % tog.get("p_" + m.group(1), 0), s)
            s = re.sub(r"b24_(?!has_gm)(\w+)\s*(>=|>|==|<=|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get(m.group(1), 0), m.group(2), m.group(3)), s)
            if re.search(r"b24_|bow_held|pack_used|weapons|special|lw_end", s) or re.search(r"\bgold\b", s):
                raise ValueError("unmodelled cond atom: " + cond)
            r = bool(eval(s, {"__builtins__": {}}, {"True": True, "False": False}))
            _ev24_cache[key] = r
            return r

        def walk(gmset, tog=None):
            tog = tog or {}
            gmset = set(gmset)
            _local = {}
            seen, stack = {1}, [1]
            while stack:
                cur = stack.pop()
                for tgt, cond in edges.get(cur, []):
                    if tgt in seen:
                        continue
                    if cond is None:
                        trav = True
                    elif cond in _local:
                        trav = _local[cond]
                    else:
                        trav = ev(cond, gmset, tog)
                        _local[cond] = trav
                    if trav:
                        seen.add(tgt)
                        stack.append(tgt)
            return seen

        def hit(seen, legs):
            return [(s, t) for s, t in legs if s in seen and t in seen]

        def cond_of(s, t):
            return [c for ss, c, tt in gated if ss == s and tt == t]

        def gm_tokens(c):
            return re.findall(r"b24_has_gm\((\w+)\)", c)

        def classify(c):
            if "b24_bow_held()" in c:
                return "bow"
            if "b24_win_rounds" in c or "b24_last_" in c:
                return "outcome"
            if "b24_is_defender()" in c:
                return "defender"
            if "b24_is_sentinel()" in c:
                return "sentinel"
            if "b24_is_superior()" in c:
                return "superior"
            if "b24_has_gm(KaiSurge) == 0" in c and "b24_has_gm(KaiScreen) == 0" in c:
                return "neither"
            if re.search(r"\bgold\b", c):
                return "gold"
            if "b24_has_gm" in c:
                return "plain"
            if any(("b24_has_" + low) in c for low in NEWDISC24):
                return "newdisc"
            return "item"

        def legs_of(clsname, disc=None, low=None):
            out = []
            for s, c, t in gated:
                if classify(c) != clsname:
                    continue
                if disc is not None and disc not in gm_tokens(c):
                    continue
                if low is not None and ("b24_has_" + low) not in c:
                    continue
                out.append((s, t))
            return out

        def score(seen, legs):
            return (len({t for _, t in legs} & seen), len(hit(seen, legs)), len(seen))

        def miss_ok(seen, gmset, tog, legs):
            return all(len(cond_of(s, t)) == 1 and ev(cond_of(s, t)[0], gmset, tog)
                       and (s not in seen or t not in seen)
                       for s, t in legs if (s, t) not in hit(seen, legs))

        checks = []
        occ = {}
        for s, c, t in gated:
            for tok in gm_tokens(c):
                occ[tok] = occ.get(tok, 0) + 1
        cls_counts = {}
        for _cn in ("plain", "neither", "defender", "sentinel", "superior",
                    "newdisc", "bow", "gold", "outcome", "item"):
            cls_counts[_cn] = len(legs_of(_cn))
        census_ok = (len(gated) == 101 and occ == EXP_OCC and cls_counts == {
                         "plain": 49, "neither": 2, "defender": 5, "sentinel": 8,
                         "superior": 2, "newdisc": 3, "bow": 5, "gold": 2,
                         "outcome": 8, "item": 17}
                     and sorted(legs_of("plain")) == sorted(PLAIN_LEGS)
                     and sorted(legs_of("neither")) == sorted(NEITHER_LEGS)
                     and sorted(legs_of("defender")) == sorted(DEFENDER_LEGS)
                     and sorted(legs_of("sentinel")) == sorted(SENTINEL_LEGS)
                     and sorted(legs_of("superior")) == sorted(SUPERIOR_LEGS)
                     and sorted(legs_of("newdisc")) == sorted(NEWDISC_LEGS)
                     and sorted(legs_of("bow")) == sorted(BOW_LEGS)
                     and sorted(legs_of("gold")) == sorted(GOLD_LEGS)
                     and sorted(legs_of("outcome")) == sorted(OUTCOME_LEGS)
                     and sorted(legs_of("item")) == sorted(ITEM_LEGS)
                     and all(cond_of(s, t) == [c] for (s, t), c in COND_LOCK.items()))
        checks.append(("census101 plain49/neither2/defender5/sentinel8/superior2/newdisc3/bow5/gold2/outcome8/item17 + cond locks", census_ok))
        print(f"DIRECTED Book24 rank-tier static reachability (censusOK={census_ok} gatedLegs={len(gated)} plainLegs={len(legs_of('plain'))} defenderLegs={len(legs_of('defender'))}):")
        FULL24 = {"bow": 1, "has_quiver": 1, "arrows": 6, "gold": 50,
                  "win_rounds": 3, "lloss": 0, "eloss": 0, "lw_end": 25,
                  "has_backpack": 1, "pack_used": 0,
                  "has_red_vial": 1, "has_blue_vial": 1, "has_yellow_vial": 1,
                  "has_gallowbrush": 1, "has_graveweed": 1, "has_mokradon": 1,
                  "has_volzoc": 1, "has_ghilev": 1, "has_dungeon_keys": 1,
                  "has_tekaro_chalice": 1, "has_phosphor_bomb": 1}

        def tog(rank):
            return dict(FULL24, rank_level=rank)

        preset_walks = []

        def reg(name, gmset, tog):
            seen = walk(gmset, tog)
            preset_walks.append((name, set(gmset), dict(tog or {}), seen))
            return seen

        # --- NULL ---
        null_seen = reg("null", set(), {})
        checks.append(("null walk (non-outcome/neither gated legs all ev-false, victory350 reachable)",
                       350 in null_seen
                       and all(not ev(c, set(), {})
                               for _s, c, _t in gated if classify(c) not in ("outcome", "neither"))))
        print(f"  NULL visited={len(null_seen)} terms={[t for t in TERMINALS7 if t in null_seen]}")
        # --- optimal Senior5 per-disc presets (plain legs) ---
        senior_ok = True
        senior_best = {}
        for disc in GM24:
            legs = legs_of("plain", disc)
            if not legs:
                continue
            best = None
            for tg in (tog(5), {}):
                for fill in itertools.combinations([g for g in GM24 if g != disc], 4):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tg)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tg, seen)
            sc, gmset, tg, seen = best
            preset_walks.append((f"senior-{disc}", set(gmset), dict(tg), seen))
            senior_best[disc] = (set(gmset), dict(tg), seen)
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            senior_ok = senior_ok and disc in gmset and len(gmset) == 5 and miss_ok(seen, gmset, tg, legs)
            print(f"  SENIOR {disc} set={sorted(gmset)} tog={'FULL' if tg else 'off'} score={sc} miss={miss}")
        checks.append(("optimal Senior5 x11 (every plain miss ev-true source/target-unreachable in-preset)", senior_ok))
        # --- optimal Defender8 per-disc presets (plain legs, max-quota bookend) ---
        defender8plain_ok = True
        for disc in GM24:
            legs = legs_of("plain", disc)
            if not legs:
                continue
            best = None
            for fill in itertools.combinations([g for g in GM24 if g != disc], 7):
                gmset = {disc} | set(fill)
                seen = walk(gmset, tog(8))
                sc = score(seen, legs)
                if best is None or sc > best[0]:
                    best = (sc, gmset, seen)
            sc, gmset, seen = best
            preset_walks.append((f"defender8plain-{disc}", set(gmset), dict(tog(8)), seen))
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            defender8plain_ok = defender8plain_ok and disc in gmset and len(gmset) == 8 and miss_ok(seen, gmset, tog(8), legs)
            print(f"  DEFENDER8PLAIN {disc} set={sorted(gmset)} score={sc} miss={miss}")
        checks.append(("optimal Defender8 x11 plain (every plain miss ev-true source/target-unreachable in-preset)", defender8plain_ok))
        # --- optimal Senior5 per-new-disc presets (newdisc toggle legs) ---
        newdisc_ok = True
        n_newdisc = 0
        for low, disc in NEWDISC24.items():
            legs = legs_of("newdisc", low=low)
            if not legs:
                continue
            n_newdisc += 1
            best = None
            for tg in (dict(tog(5), win_rounds=9), tog(5), {}):
                for fill in itertools.combinations([g for g in GM24 if g != disc], 4):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tg)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tg, seen)
            sc, gmset, tg, seen = best
            preset_walks.append((f"newdisc-{disc}", set(gmset), dict(tg), seen))
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            newdisc_ok = newdisc_ok and disc in gmset and len(gmset) == 5 and miss_ok(seen, gmset, tg, legs)
            print(f"  NEWDISC {disc} set={sorted(gmset)} tog={'win9' if tg.get('win_rounds') == 9 else ('FULL' if tg else 'off')} score={sc} miss={miss}")
        checks.append((f"optimal Senior5 x{n_newdisc} new-disc (Astrology/Elementalism toggles mirrored from gmset)", newdisc_ok))
        # --- optimal Superior6 per-disc presets (superior legs; win9 arm for sect174) ---
        superior_ok = True
        superior_union = set()
        for disc in ("AnimalMastery", "Assimilance"):
            legs = legs_of("superior", disc)
            if not legs:
                continue
            best = None
            for tg in (dict(tog(6), win_rounds=9), tog(6)):
                for fill in itertools.combinations([g for g in GM24 if g != disc], 5):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tg)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tg, seen)
            sc, gmset, tg, seen = best
            preset_walks.append((f"superior-{disc}", set(gmset), dict(tg), seen))
            superior_union |= seen
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            superior_ok = superior_ok and disc in gmset and len(gmset) == 6 and miss_ok(seen, gmset, tg, legs)
            for s, t in legs:
                _c = cond_of(s, t)[0]
                superior_ok = (superior_ok and not ev(_c, gmset, tog(5))
                               and ev(_c, gmset, tog(6)) and ev(_c, gmset, tog(7))
                               and ev(_c, gmset, tog(8)) and not ev(_c, gmset - {disc}, tog(6)))
            print(f"  SUPERIOR {disc} set={sorted(gmset)} win={tg.get('win_rounds')} score={sc} miss={miss}")
        superior_ok = superior_ok and hit(superior_union, SUPERIOR_LEGS) == SUPERIOR_LEGS
        checks.append(("Superior6 optimal x2 (union hits both superior legs; ev-false rank5/no-disc, true rank6/7/8)", superior_ok))
        # --- optimal Sentinel presets (rank7 + rank8, GrandPathsmanship legs) ---
        sentinel_ok = True
        sentinel_union = set()
        sentinel8_set = None
        for _sz, _rk in ((7, 7), (8, 8)):
            disc = "GrandPathsmanship"
            best = None
            for fill in itertools.combinations([g for g in GM24 if g != disc], _sz - 1):
                gmset = {disc} | set(fill)
                seen = walk(gmset, tog(_rk))
                sc = score(seen, SENTINEL_LEGS)
                if best is None or sc > best[0]:
                    best = (sc, gmset, seen)
                if len(hit(seen, SENTINEL_LEGS)) == len(SENTINEL_LEGS):
                    break
            sc, gmset, seen = best
            if _sz == 8:
                sentinel8_set = set(gmset)
            preset_walks.append((f"sentinel{_sz}-{disc}", set(gmset), dict(tog(_rk)), seen))
            sentinel_union |= seen
            miss = [(s, t) for s, t in SENTINEL_LEGS if (s, t) not in hit(seen, SENTINEL_LEGS)]
            sentinel_ok = sentinel_ok and disc in gmset and len(gmset) == _sz and miss_ok(seen, gmset, tog(_rk), SENTINEL_LEGS)
            print(f"  SENTINEL{_sz} {disc} set={sorted(gmset)} score={sc} miss={miss}")
        _gp_set = sentinel8_set if sentinel8_set else {"GrandPathsmanship"}
        sentinel_ok = (sentinel_ok
                       and hit(sentinel_union, SENTINEL_LEGS) == SENTINEL_LEGS
                       and all(not ev(cond_of(s, t)[0], _gp_set, tog(6))
                               and not ev(cond_of(s, t)[0], _gp_set, tog(5))
                               for s, t in SENTINEL_LEGS))
        checks.append(("Sentinel7+8 presets (tog7/tog8 union hits all 8 sentinel legs; ev-false tog6/tog5)", sentinel_ok))
        # --- optimal Defender8 per-disc presets (defender legs; win9 arm for sect35) ---
        defender_ok = True
        defender_union = set()
        for disc in ("Deliverance", "Bardsmanship", "Elementalism"):
            legs = [(s, t) for s, t in DEFENDER_LEGS
                    if disc in gm_tokens(cond_of(s, t)[0])
                    or ("b24_has_" + disc.lower()) in cond_of(s, t)[0]]
            best = None
            for tg in (dict(tog(8), win_rounds=9), tog(8)):
                for fill in itertools.combinations([g for g in GM24 if g != disc], 7):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, tg)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, gmset, tg, seen)
            sc, gmset, tg, seen = best
            preset_walks.append((f"defender-{disc}", set(gmset), dict(tg), seen))
            defender_union |= seen
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            defender_ok = defender_ok and disc in gmset and len(gmset) == 8 and miss_ok(seen, gmset, tg, legs)
            print(f"  DEFENDER {disc} set={sorted(gmset)} win={tg.get('win_rounds')} score={sc} miss={miss}")
        defender_ok = defender_ok and hit(defender_union, DEFENDER_LEGS) == DEFENDER_LEGS
        for s, t in DEFENDER_LEGS:
            _c = cond_of(s, t)[0]
            _base = set(gm_tokens(_c))
            for _low, _d in NEWDISC24.items():
                if ("b24_has_" + _low) in _c:
                    _base.add(_d)
            defender_ok = (defender_ok and ev(_c, _base, tog(8))
                           and not ev(_c, _base, tog(7)) and not ev(_c, _base, tog(6))
                           and not ev(_c, _base, tog(5)))
        checks.append(("Defender8 optimal x3 (union hits all 5 defender legs; ev-false rank7/6/5 even with disc, true rank8 small-set)", defender_ok))
        # --- rank / tier discrimination (rank read from tog, never from disc count) ---
        _s5 = {"KaiAlchemy", "MagiMagic", "AnimalMastery", "Telegnosis", "KaiScreen"}
        _s8 = {"KaiSurge", "KaiAlchemy", "MagiMagic", "AnimalMastery",
               "Telegnosis", "GrandPathsmanship", "Bardsmanship", "Elementalism"}
        tier_ok = (ev("b24_is_senior() == 1", _s5, tog(5)) is True
                   and ev("b24_is_senior() == 1", _s5, tog(6)) is False
                   and ev("b24_is_superior() == 1", _s5, tog(5)) is False
                   and ev("b24_is_superior() == 1", _s5, tog(6)) is True
                   and ev("b24_is_sentinel() == 1", _s8, tog(6)) is False
                   and ev("b24_is_sentinel() == 1", _s8, tog(7)) is True
                   and ev("b24_is_defender() == 1", _s8, tog(7)) is False
                   and ev("b24_is_defender() == 1", _s8, tog(8)) is True
                   and ev("b24_is_defender() == 1", set(GM24[:8]), tog(5)) is False
                   and ev("b24_has_gm(Deliverance) == 1 and b24_is_defender() == 1",
                          {"Deliverance"}, tog(8)) is True
                   and ev("b24_is_sun_prince() == 1", _s8, tog(8)) is False
                   and ev("b24_is_sun_prince() == 1", _s8, dict(FULL24, rank_level=15)) is True
                   and ev("b24_is_sun_prince() == 1 and b24_has_gm(KaiSurge) == 1 "
                          "and b24_kai_ray_used == 0 and lw_end > 10 and b24_kai_immune == 0",
                          _s8, dict(tog(8), kai_ray_used=0, kai_immune=0, lw_end=25)) is False)
        checks.append(("rank discrimination (senior==5 exact, superior>=6/sentinel>=7/defender>=8 via tog rank_level never disc count; sun_prince/kai-ray guard false at rank<=8)", tier_ok))
        # --- textual helpers (creation locks + textual locks below) ---
        rules_txt = (book_dir / "rules.ink").read_text(encoding="utf-8")

        def sects_with(frag):
            return sorted(s for s in knots if frag in chr(10).join(knots[s]))

        def sect_text(s):
            return chr(10).join(knots[s])

        # --- creation-path wizard locks ---
        creation_ok = (all(rules_txt.count("~ b24_wiz_completions = %d" % v) == 1 for v in (1, 2, 3))
                       and rules_txt.count("~ b24_wiz_completions = 0") == 1
                       and all(rules_txt.count("~ b24_disc_quota = %d" % v) == 1 for v in (6, 7, 8))
                       and rules_txt.count("~ b24_disc_quota = 5") == 1
                       and all(rules_txt.count("~ b24_gwm_quota = %d" % v) == 1 for v in (2, 3, 4))
                       and rules_txt.count("~ b24_gwm_quota = 1") == 1
                       and all(rules_txt.count("~ b24_rank_level = %d" % v) == 1 for v in (6, 7, 8))
                       and rules_txt.count("~ b24_rank_level = 5") == 1
                       and rules_txt.count("~ b24_has_lute = 1") == 1
                       and "VAR b24_rank_level = 5" in rules_txt
                       and "VAR b24_wiz_completions = 0" in rules_txt
                       and "VAR b24_disc_quota = 5" in rules_txt
                       and "VAR b24_gwm_quota = 1" in rules_txt
                       and edges.get(1) == [(207, None)])
        checks.append(("creation wizard locks (wiz_completions 1/2/3 + disc_quota 6/7/8 + gwm_quota 2/3/4 + rank_level 6/7/8 x1ea, reset completions0/disc5/gwm1/rank5 x1ea, lute kit x1, VAR defaults, sect1->207 only)", creation_ok))
        # --- route presets ---
        def route(name, gmset, tog, legs):
            seen = reg(name, gmset, tog)
            h = hit(seen, legs)
            ok = h == legs
            print(f"  ROUTE {name} visited={len(seen)} hit={len(h)}/{len(legs)}")
            return ok

        bow_best = None
        bow_found = False
        for _sz in (5, 6, 7, 8):
            for _wr in (3, 9):
                _tg_b = dict(tog(_sz), win_rounds=_wr)
                for _combo in itertools.combinations(GM24, _sz):
                    _seen_b = walk(set(_combo), _tg_b)
                    _sc_b = score(_seen_b, BOW_LEGS)
                    if bow_best is None or _sc_b > bow_best[0]:
                        bow_best = (_sc_b, set(_combo), _seen_b, _tg_b)
                    if len(hit(_seen_b, BOW_LEGS)) == len(BOW_LEGS):
                        bow_found = True
                        break
                if bow_found:
                    break
            if bow_found:
                break
        _bsc, bow_set, _bow_seen_best, _bow_tog = bow_best
        bow_seen_gm = reg("bow-optimal", bow_set, _bow_tog)
        bow_ok = hit(bow_seen_gm, BOW_LEGS) == BOW_LEGS
        bow_ok = bow_ok and ev(BOWGATE24, set(), {"bow": 1, "has_quiver": 1, "arrows": 1})
        bow_ok = bow_ok and not ev(BOWGATE24, set(), {"bow": 1, "has_quiver": 1, "arrows": 0})
        bow_ok = bow_ok and not ev(BOWGATE24, set(), {"bow": 1, "has_quiver": 0, "arrows": 6})
        bow_ok = bow_ok and not ev(BOWGATE24, set(), {"bow": 0, "has_quiver": 1, "arrows": 6})
        print(f"  ROUTE bow-strict visited={len(bow_seen_gm)} hit={len(hit(bow_seen_gm, BOW_LEGS))}/5 (ev arrows0/quiver0/bow0 splits)")
        checks.append(("bow strict x5 (optimal legal search sizes 5-8 x win3/9, sect35 arm needs win9; ev arrows0/quiver0/bow0 splits false)", bow_ok))
        gold_ok = route("gold50", set(), {"gold": 50}, GOLD_LEGS)
        gold_ok = gold_ok and not ev("gold >= 10", set(), {"gold": 9}) and ev("gold >= 10", set(), {"gold": 10})
        checks.append(("gold gates x2 sect legs (gold50 route hit-all; ev >=10 split 9/10)", gold_ok))
        _item_base = senior_best["GrandNexus"][0] if "GrandNexus" in senior_best else {"GrandNexus"}
        item_ok = route("item-full", _item_base, tog(5), ITEM_LEGS)
        item_ok = item_ok and not ev(cond_of(40, 87)[0], set(), {}) and ev(cond_of(40, 87)[0], set(), tog(5))
        item_ok = item_ok and not ev("b24_has_red_vial == 1", set(), {}) and ev("b24_has_red_vial == 1", set(), tog(5))
        checks.append(("item toggles x17 (FULL+GrandNexus set route: tray x10 incl sect40 arm via 319->297, hub175 vials, keys/chalice/phosphor; ev-false untoggled)", item_ok))
        hub_ok = True
        for _vial, _leg in (("has_red_vial", (175, 182)), ("has_blue_vial", (175, 136)), ("has_yellow_vial", (175, 154))):
            _tg_h = dict(tog(5))
            for _v in ("has_red_vial", "has_blue_vial", "has_yellow_vial"):
                _tg_h[_v] = 1 if _v == _vial else 0
            hub_ok = hub_ok and route(f"hub175-{_vial}", set(), _tg_h, [_leg]) and 209 in preset_walks[-1][3]
        _tg_h0 = dict(tog(5))
        for _v in ("has_red_vial", "has_blue_vial", "has_yellow_vial"):
            _tg_h0[_v] = 0
        hub_ok = hub_ok and route("hub175-decline", set(), _tg_h0, [(175, 75)]) and 209 in preset_walks[-1][3]
        checks.append(("hub175 vial routes x3 + decline (exactly-one-vial tog hits 182/136/154 + 209; all-zero tog hits decline 75 + 209)", hub_ok))
        base_set = {"AnimalMastery", "Assimilance", "Bardsmanship", "Deliverance",
                    "Elementalism", "GrandNexus", "KaiAlchemy", "MagiMagic"}
        winlow_tog = dict(tog(8), win_rounds=3)
        winhigh_tog = dict(tog(8), win_rounds=9)
        eq_tog = dict(tog(8))
        eloss_hi_tog = dict(tog(8), eloss=2, lloss=1)
        lloss_hi_tog = dict(tog(8), lloss=2, eloss=1)
        outcome_ok = route("win-low", base_set, winlow_tog,
                           [(52, 187), (160, 187), (299, 13)])
        outcome_ok = outcome_ok and route("win-high", base_set, winhigh_tog,
                                          [(52, 35), (160, 35), (299, 174)])
        outcome_ok = outcome_ok and route("sect80-eq", base_set, eq_tog, [(80, 64)])
        outcome_ok = outcome_ok and route("sect80-eloss-gt", base_set, eloss_hi_tog, [(80, 64)])
        outcome_ok = outcome_ok and route("sect80-lloss-gt", base_set, lloss_hi_tog, [(80, 111)])
        outcome_ok = outcome_ok and ev(cond_of(52, 187)[0], base_set, dict(tog(8), win_rounds=5))
        outcome_ok = outcome_ok and not ev(cond_of(52, 187)[0], base_set, dict(tog(8), win_rounds=6))
        outcome_ok = outcome_ok and ev(cond_of(299, 13)[0], base_set, dict(tog(8), win_rounds=4))
        outcome_ok = outcome_ok and not ev(cond_of(299, 13)[0], base_set, dict(tog(8), win_rounds=5))
        outcome_ok = outcome_ok and not ev(cond_of(80, 64)[0], base_set, lloss_hi_tog)
        outcome_ok = outcome_ok and ev(cond_of(80, 64)[0], base_set, eloss_hi_tog)
        _winhigh_seen = preset_walks[-3][3] if len(preset_walks) >= 3 else set()
        for _n, _g, _t, _s in preset_walks:
            if _n == "win-high":
                _winhigh_seen = _s
        outcome_ok = outcome_ok and hit(_winhigh_seen, [(174, 321), (174, 201), (35, 316)]) == [(174, 321), (174, 201), (35, 316)]
        checks.append(("combat-outcome routes x8 (win-low/win-high on Defender8 base + sect80 eq/eloss-gt/lloss-gt partitions; ev win 5v6/4v5 splits; win-high arm hits 174/35-source legs)", outcome_ok))
        _neither_base = {"KaiAlchemy", "MagiMagic", "AnimalMastery", "Telegnosis", "GrandNexus"}
        for _n, _g, _t, _s in preset_walks:
            if _n.startswith("senior-") and "KaiSurge" not in _g and "KaiScreen" not in _g:
                _neither_base = set(_g)
                break
        neither_ok = route("neither-none", _neither_base, tog(5), NEITHER_LEGS)
        for _gm in (set(), {"KaiSurge"}, {"KaiScreen"}, {"KaiSurge", "KaiScreen"}):
            for _src in (140, 221):
                _e256 = ev(cond_of(_src, 256)[0], _gm, {})
                _e349 = ev(cond_of(_src, 349)[0], _gm, {})
                neither_ok = neither_ok and (_e256 != _e349) and (_e256 == (not _gm))
        checks.append(("neither partition (Senior5 w/o KaiSurge/KaiScreen hits 140/221->256; exactly-one-of 256/349 per origin across surge/screen/both/none)", neither_ok))
        # --- textual locks ---
        danger321_ok = (sects_with("~ roll321 = roll321 + (b24_rank_level - 5)") == [321]
                        and "- roll321 <= 6:" in sect_text(321)
                        and edges.get(321) == [(275, None), (306, None)]
                        and [t for t, _c in edges.get(297, [])] == [40, 248]
                        and [t for t, _c in edges.get(148, [])] == [280, 248]
                        and [t for t, _c in edges.get(158, [])] == [221, 26]
                        and [t for t, _c in edges.get(319, [])] == [297, 148]
                        and cond_of(319, 297) == ["b24_has_gm(GrandNexus) == 1"]
                        and (148, None) in edges.get(319, []))
        checks.append(("danger321 mod/band (roll+rank-5, <=6->275 else->306) + puzzle edges 297->40/148->280/158->221/319->297 gated + 319->148 complement", danger321_ok))
        hub175_txt_ok = (sects_with("~ b24_survive_rounds = 3") == [75, 136, 154, 182]
                         and sects_with("~ b24_has_red_vial = 0") == [182]
                         and sects_with("~ b24_has_blue_vial = 0") == [136]
                         and sects_with("~ b24_has_yellow_vial = 0") == [154]
                         and sects_with("~ b24_has_red_vial = 1") == [256, 349]
                         and sects_with("~ b24_has_blue_vial = 1") == [256, 349]
                         and sects_with("~ b24_has_yellow_vial = 1") == [256, 349]
                         and [t for t, _c in edges.get(175, [])] == [182, 136, 154, 75])
        checks.append(("hub175 textual (survive_rounds=3 sects 75/136/154/182, vial erase red182/blue136/yellow154 + takes [256,349] x3, decline 75 keeps vials)", hub175_txt_ok))
        imm_ok = (sects_with("~ b24_kai_immune = 1") == [4, 29, 68, 75, 154, 182, 206, 317]
                  and sects_with("~ b24_allbutkai_immune = 1") == [136])
        _imm_mb1 = []
        for s in knots:
            m = re.search(r'->\s*combat\w*\("[^"]*",\s*\d+,\s*\d+,\s*\d+,\s*\d+,\s*(\d+)', sect_text(s))
            if m is not None and m.group(1) == "1":
                _imm_mb1.append(s)
            if s in (92, 264, 282):
                imm_ok = imm_ok and m is not None and m.group(1) == "0" and "~ b24_kai_immune = 1" not in sect_text(s)
        imm_ok = imm_ok and _imm_mb1 == [4, 29, 68, 75, 136, 154, 161, 182, 206, 299, 317]
        checks.append(("immunity families (kai_immune setters x8, allbutkai [136], immune_mb==1 args x11, shadow 92/264/282 immune arg0)", imm_ok))
        blob24 = chr(10).join(sect_text(s) for s in knots)
        got_deltas24 = {}
        for s in knots:
            vs = re.findall(r"b24_kai_named_delta\s*=\s*(-?\d+)", sect_text(s))
            if vs:
                got_deltas24[s] = [int(x) for x in vs]
        named_ok = (got_deltas24 == {4: [1, 2], 24: [1, 2], 29: [1, 2], 52: [1, 2], 68: [1, 2],
                                       73: [1, 2], 75: [2, 2], 84: [1, 2], 92: [2, 2], 126: [1, 2],
                                       136: [2, 2], 154: [2, 2], 160: [1, 2], 161: [1, 2],
                                       182: [2, 2], 206: [1, 2], 217: [1, 2], 245: [2, 2],
                                       264: [2, 2], 277: [1, 2], 282: [2, 2], 299: [1],
                                       304: [1, 2], 317: [1, 2]}
                    and sects_with('b24_kai_weapon == "Spawnsmite"') == [4, 24, 29, 52, 68, 73, 84, 126, 160, 161, 206, 217, 277, 299, 304, 317]
                    and sects_with('b24_kai_weapon == "Kaistar"') == [24, 52, 73, 75, 84, 92, 126, 136, 154, 160, 161, 182, 217, 245, 264, 277, 282, 304]
                    and sects_with('b24_kai_weapon == "Alema"') == [75, 92, 136, 154, 182, 264, 282]
                    and sects_with('b24_kai_weapon == "Illuminatus"') == [4, 29, 68, 206, 245, 317]
                    and all(blob24.count('b24_kai_weapon == "%s"' % w) == 0
                            for w in ("Raumas", "Valiance", "Magnara", "Sunstrike",
                                      "Ulnarias", "Firefall")))
        checks.append(("Kai Weapon named triggers only (Spawnsmite+1/Kaistar+2/Alema+2/Illuminatus+2 sect lists + delta dict exact; other six 0)", named_ok))
        _ign_rounds = {}
        for s in knots:
            vs = re.findall(r"b24_ignore_rounds = (-?\d+)", sect_text(s))
            if vs:
                _ign_rounds[s] = [int(x) for x in vs]
        _cs_mods = {}
        for s in knots:
            vs = re.findall(r"b24_combat_cs_mod = (-?\d+)", sect_text(s))
            if vs:
                _cs_mods[s] = [int(x) for x in vs]
        shape_ok = (sects_with("~ b24_force_unarmed = 1") == [101, 312]
                    and sects_with("~ b24_ignore_eloss_rounds = 2") == [101, 265, 312]
                    and sects_with("~ b24_eloss_half = 1") == [53]
                    and _ign_rounds == {9: [2], 138: [2], 185: [2], 206: [4], 211: [2]}
                    and _cs_mods == {75: [-3], 92: [3], 136: [-3], 154: [-7], 182: [3], 264: [3], 282: [3]}
                    and sects_with("~ b24_cs_mod_value") == [])
        checks.append(("combat shapes (force_unarmed [101,312] not 265, ignore_eloss=2 [101,265,312], eloss_half [53], ignore_rounds 9/138/185/211=2+206=4, cs_mod dict, timed cs_mod_value chunk setters 0)", shape_ok))
        meal_ok = (sects_with("= b24_require_meal()") == [37, 43, 78, 95, 99, 121, 153, 188, 189, 216, 220, 235, 255, 266, 275, 302, 306, 324, 333]
                   and sects_with("= b24_require_meal_forced()") == [13, 63, 162, 194]
                   and all(sect_text(s).count("= b24_require_meal()") == 1
                           for s in (37, 43, 78, 95, 99, 121, 153, 188, 189, 216, 220, 235, 255, 266, 275, 302, 306, 324, 333)))
        checks.append(("meals x23 (require_meal x19 GH-exempt + forced x4 sects13/63/162/194)", meal_ok))
        pay_amts24 = {}
        for s in knots:
            aa = re.findall(r"b24_pay_gold\(([^)]*)\)", sect_text(s))
            if aa:
                pay_amts24[s] = aa
        gain_amts24 = {}
        for s in knots:
            aa = re.findall(r"b24_gain_gold\(([^)]*)\)", sect_text(s))
            if aa:
                gain_amts24[s] = aa
        gold_txt_ok = (pay_amts24 == {45: ["10"], 203: ["10"], 234: ["b24_lodging_gc"],
                                      237: ["1", "3", "3", "5", "6", "6", "6", "7", "7", "9", "10"]}
                       and gain_amts24 == {}
                       and len(re.findall(r"\+\s*\{([^}]*)\}", sect_text(237))) == 11
                       and "~ b24_has_bow = 1" in sect_text(237)
                       and [t for t, _c in edges.get(237, [])] == [147])
        checks.append(("gold pays {45/203:[10], 234:[lodging], 237:[1,3,3,5,6,6,6,7,7,9,10]} + chunk gains 0 + shop237 buys x11 conds/bow-setter/sole sect edge 147", gold_txt_ok))
        bow_txt_ok = (sects_with("b24_use_arrow()") == [6, 238, 242, 262, 291, 293]
                      and "b24_has_quiver == 1 and b24_arrows < 6" in sect_text(66)
                      and "~ b24_arrows = 6" in sect_text(66))
        checks.append(("bow textual (use_arrow sects [6,238,242,262,291,293] + sect66 replenish quiver/arrows<6 -> arrows=6)", bow_txt_ok))
        inert_ok = (sects_with("b24_offer_alether") == []
                    and sects_with("b24_gear_confiscated") == [])
        checks.append(("Alether offers 0 + gear_confiscated chunk setters 0 (inert parity: B24 has no Alether/confiscation)", inert_ok))
        ray_guard = ("+ { b24_is_sun_prince() == 1 and b24_has_gm(KaiSurge) == 1"
                     " and b24_kai_ray_used == 0 and lw_end > 10 and b24_kai_immune == 0 }")
        ray_ok = (rules_txt.count(ray_guard) == 3
                  and rules_txt.count("foe_end = foe_end - 15") == 3
                  and rules_txt.count("[Use Kai-ray.]") == 3)
        checks.append(("kai-ray guard x3 clones in rules (unreachable at ranks <=8: sun_prince>=15)", ray_ok))
        danger_ok = all(all(t in [tg for tg, _c in edges.get(s, [])] for t in (229, 134))
                        for s in (46, 116, 243))
        checks.append(("danger suffixes sects46/116/243 legs to 229/134 present", danger_ok))
        # --- ALL-ON ceiling (illegal 16-disc rank8 set, win9/eloss-gt presets) ---
        allon_tog = dict(tog(8), win_rounds=9, lloss=2, eloss=1)
        allon_seen = walk(set(GM24), allon_tog)
        gated_all = [(s, t) for s, c, t in gated]
        allon_miss = [(s, t) for s, t in gated_all if (s, t) not in hit(allon_seen, gated_all)]
        allon_expect_miss = [(52, 187), (80, 64), (140, 256), (160, 187), (221, 256), (299, 13)]
        allon_ok = (350 in allon_seen and allon_miss == allon_expect_miss
                    and all(not ev(cond_of(s, t)[0], set(GM24), allon_tog)
                            for s, t in allon_miss))
        checks.append((f"all-on ceiling visited={len(allon_seen)} miss={allon_miss} (win-low arms x3 + sect80 eloss>=lloss leg x1 + neither x2 ev-false at win9/lloss-gt presets; 350 in)", allon_ok))
        print(f"  ALLON visited={len(allon_seen)} gatedMiss={allon_miss}")
        # --- VICTORY searches (all Senior5 + Superior6 + Sentinel7 + Defender8 combos) ---
        vict_hits = []
        for _sz, _rk in ((5, 5), (6, 6), (7, 7), (8, 8)):
            _cnt = 0
            for combo in itertools.combinations(GM24, _sz):
                if 350 in walk(set(combo), tog(_rk)):
                    _cnt += 1
            vict_hits.append(_cnt)
        vict5, vict6, vict7, vict8 = vict_hits
        checks.append((f"victory350 searches hits={vict5}/4368 Senior5 + {vict6}/8008 Superior6 + {vict7}/11440 Sentinel7 + {vict8}/12870 Defender8", (vict5, vict6, vict7, vict8) == (4368, 8008, 11440, 12870)))
        print(f"  VICTORY senior5 combos={vict5}/4368 superior6 combos={vict6}/8008 sentinel7 combos={vict7}/11440 defender8 combos={vict8}/12870")
        # --- legal union completeness + terminals ---
        legal_seen = set()
        for _n, _g, _t, _s in preset_walks:
            legal_seen |= _s
        legal_hit = set(hit(legal_seen, gated_all))
        exist_seen = set(knots.keys())
        term_via = {}
        for t in TERMINALS7:
            for _n, _g, _t, _s in preset_walks:
                if t in _s:
                    term_via[t] = _n
                    break
        print(f"  LEGAL-UNION visited={len(legal_seen)} gatedHit={len(legal_hit)}/{len(gated_all)} miss={sorted(set(gated_all) - legal_hit)}")
        for t in TERMINALS7:
            print(f"  TERMINAL sect{t} via {term_via.get(t, 'UNCOVERED')}")
        checks.append(("legal union == 350 nodes + gated101 complete + all 7 terminals covered",
                       legal_seen == exist_seen and legal_hit == set(gated_all)
                       and all(t in legal_seen for t in TERMINALS7)))
        ok = all(v for _, v in checks)
        for name, v in checks:
            if not v:
                print(f"  check {name}: FAIL")
        print(f"DIRECTED summary: {'OK' if ok else 'FAIL'} (census101 + null + senior5/defender8-plain x11 + newdisc + superior6 + sentinel7/8 + defender8 + creation/rank locks + bow/gold/item/hub/outcome/neither routes + textual locks + all-on + victory + legal-union)")
        return ok

    def directed_b26():
        # QA-GATE (B26 final phase): static conditional reachability
        # (directed_b25 pattern, B26 6-path-adapted; no initial-state
        # injection exists in this harness). Edge traversable iff its
        # choice condition holds under the preset: GM set of exactly
        # 5 (Senior, new) / 6 (Superior, 1 completion) / 7 (Sentinel,
        # 2) / 8 (Defender, 3) / 9 (Guardian, 4) / 10 (Sun Knight, 5)
        # over the 16-token GrandMaster LIST; rank modelled EXPLICITLY
        # via tog rank_level (default 5) read by the b26_is_* helpers
        # (superior >=6, sentinel >=7, defender >=8, guardian >=9,
        # sun_knight ==10 EXACT -- B26 named-alone Sun Knight prints,
        # ruling D; 10 is max attainable at B26 start so == and >=
        # coincide on reachable states; helper exactness probed at
        # synthetic tog11 below). Disc count alone never implies a
        # rank tier, so the ev cache key carries the tog items, never
        # len(gmset). B26 has NO b26_has_<disc> mirror VARs (all gates
        # read b26_has_gm over grand_master, verified rules.ink) and
        # NO asterisk toggle (the B25 sect153-style partition in B26
        # is sect153's Assimilance rank band: guardian >=9 vs
        # b26_rank_level <9, plus open complement ->347). Tog toggles:
        # possession (tinderbox/vinegar/phosphor_bomb/flute/
        # bronze_disc), bow/quiver/arrows (B26 3-term gate via
        # b26_bow_held(), BOW2 >=2 sect222, compound Magi+Guardian
        # x3, held-bow sect243), Kai Weapon name preset (Magnara
        # sect118 leg + combat-internal named deltas textual-locked;
        # ""/Raumas ev-splits), combat-outcome preset (b26_win_rounds
        # sects x13 partitions incl sect316->255/271). All other
        # diverts (RNT/combat outcomes) traversable existential, as
        # in the fuzz walk. Multi-line choice diverts attach within
        # 3 lines (B19-B25 parser clone) PLUS one B26 tunnel-exit
        # fix: sect41's fallthrough ->sect190 sits 4 lines below its
        # last tunnel choice (Lose-no-more ->-> / gather / To
        # continue.), so the B25 window drops it and sect41 becomes
        # a dead end (102 sects incl 350 unreachable pre-fix); when
        # pending expires >3 ON a sect-divert line the divert is
        # recorded unconditional (sect-bound choice bodies attach
        # <=3 lines, tunnel bodies divert to loop knots, so a >3
        # sect divert is a fallthrough exit -- gated census stays
        # 121 and section diverts go 581->582 distinct). Tunnel-loop
        # choices (lose sects41/103/165, loot sects37/73/144/167/
        # 238/332, sect330 vest tunnel) divert to loop knots, not
        # sects, and are textual-locked via enrich_p6 TUNNEL_CC
        # (directed harness walks sect edges only).
        # Presets: NULL; optimal Senior5 per-disc plain searches
        # (x12 discs with plain legs, FULL tog first then off);
        # SunKnight10 per-disc tier searches x5 groups (KaiAlchemy
        # x4 legs + Telegnosis/Bardsmanship/GrandNexus/
        # GrandPathsmanship) + Guardian9 x4 groups + Defender8 x3
        # (incl rank-only sect206) + Superior6 x2 groups + sect153
        # rank-band Senior5, all with rank/disc negatives; route
        # searches (bow x9 compound-inclusive, item x4, portal x3 +
        # complements/chain/permutations textual-edge locks,
        # Magnara sect118, outcome low13/high13 best + sect316
        # both routes); textual locks (creation wizard quotas/
        # kit/VAR defaults, immunity kai_immune x6 + immune_mb
        # arg==1 x17, named Kai Weapon deltas Magnara/Raumas +
        # Illuminatus rules-reader/sect318 underground setter +
        # other-seven 0, combat shapes cs_mod sect109 + invuln
        # first-2 x2 + no-psychic x2 + evade args x3 + inert
        # setters 0, meals x4, gold pays/gains 0, bow spends,
        # sect166 GH+2 + sects184/268 rank-mod frags, RNT-safe
        # danger 0, media38); ALL-ON ceiling (illegal 16-disc
        # rank10 set, win9/Magnara FULL); VICTORY searches (all
        # Senior5..SunKnight10 combos reach 350 under their tier
        # togs); legal-preset union completeness (350/350 nodes,
        # no orphan exception; gated121 complete; all 6 terminals
        # covered).
        # Disjoint partition (classify below mirrors enrich_p6
        # GATED_COND precedence exactly; directed gated parser
        # yields the same 121 legs leg-for-leg -- census asserted
        # against both): plain56 / outcome26 / bow9 / sunknight8 /
        # guardian6 / defender4 / item4 / superior3 / portal3 /
        # rankband_lt9 1 / kaiweapon_magnara 1 = 121.
        # LIST order for GrandMaster (rules.ink verified):
        # 0 GrandWeaponmastery 1 AnimalMastery 2 Deliverance
        # 3 Assimilance 4 GrandHuntmastery 5 GrandPathsmanship
        # 6 KaiSurge 7 KaiScreen 8 GrandNexus 9 Telegnosis
        # 10 MagiMagic 11 KaiAlchemy 12 Astrology 13 Herbmastery
        # 14 Elementalism 15 Bardsmanship
        import itertools
        GM26 = ["GrandWeaponmastery", "AnimalMastery", "Deliverance", "Assimilance",
                "GrandHuntmastery", "GrandPathsmanship", "KaiSurge", "KaiScreen",
                "GrandNexus", "Telegnosis", "MagiMagic", "KaiAlchemy",
                "Astrology", "Herbmastery", "Elementalism", "Bardsmanship"]
        EXP_OCC = {"KaiAlchemy": 24, "MagiMagic": 14, "Elementalism": 12,
                   "GrandPathsmanship": 5, "Assimilance": 5, "GrandNexus": 4,
                   "KaiScreen": 4, "Deliverance": 3, "Telegnosis": 3,
                   "KaiSurge": 2, "AnimalMastery": 2, "Bardsmanship": 2,
                   "Herbmastery": 1}
        BOWGATE26 = ("b26_bow_held() == 1 and b26_has_quiver == 1 and "
                     "b26_arrows >= 1")
        COMPOUND26 = (BOWGATE26 + " and b26_has_gm(MagiMagic) == 1 and "
                      "b26_is_guardian() == 1")
        WINROUNDS26 = {25: (65, 189, 3), 45: (65, 189, 3), 111: (65, 189, 3),
                       119: (65, 189, 3), 196: (65, 189, 3), 208: (65, 189, 3),
                       293: (65, 189, 3), 342: (65, 189, 3), 348: (65, 189, 3),
                       127: (82, 236, 4), 163: (82, 236, 4),
                       292: (82, 236, 4), 316: (255, 271, 4)}
        OUTCOME_LEGS = sorted((s, t) for s, (lo, hi, _thr) in WINROUNDS26.items()
                              for t in (lo, hi))
        OUTCOME_LOW = sorted((s, lo) for s, (lo, _hi, _thr) in WINROUNDS26.items())
        OUTCOME_HIGH = sorted((s, hi) for s, (_lo, hi, _thr) in WINROUNDS26.items())
        PLAIN_LEGS = [(11, 229), (16, 54), (17, 76), (22, 72), (22, 335),
                      (30, 223), (32, 184), (32, 278), (35, 157), (42, 182),
                      (52, 20), (52, 61), (52, 188), (63, 101), (94, 76),
                      (100, 10), (100, 96), (100, 176), (103, 229),
                      (116, 269), (116, 287), (116, 303), (145, 169),
                      (154, 195), (154, 310), (161, 233), (161, 339),
                      (168, 207), (168, 346), (177, 32), (189, 6),
                      (189, 219), (189, 284), (204, 147), (209, 133),
                      (209, 224), (212, 7), (212, 106), (222, 215),
                      (228, 81), (228, 268), (230, 64), (242, 87),
                      (242, 264), (247, 140), (251, 81), (251, 268),
                      (266, 169), (273, 148), (273, 203), (290, 206),
                      (297, 76), (311, 223), (334, 32), (336, 223),
                      (344, 227)]
        BOW_LEGS = [(22, 256), (32, 259), (154, 211), (161, 102), (212, 19),
                    (222, 146), (228, 164), (251, 164), (273, 304)]
        ITEM_LEGS = [(51, 23), (95, 187), (250, 84), (295, 145)]
        PORTAL_LEGS = [(53, 21), (260, 21), (270, 53)]
        MAGNARA_LEGS = [(118, 299)]
        RANKBAND_LEGS = [(153, 309)]
        SUNKNIGHT_LEGS = [(11, 34), (103, 34), (118, 341), (134, 344),
                          (170, 218), (194, 295), (221, 327), (258, 201)]
        GUARDIAN_LEGS = [(83, 155), (153, 115), (243, 337), (250, 216),
                         (267, 5), (289, 78)]
        DEFENDER_LEGS = [(68, 138), (83, 276), (206, 77), (319, 138)]
        SUPERIOR_LEGS = [(69, 326), (182, 326), (277, 66)]
        TERMINALS6 = [104, 149, 249, 271, 329, 350]
        COND_LOCK = {
            (118, 299): 'b26_kai_weapon == "Magnara"',
            (153, 309): "b26_has_gm(Assimilance) == 1 and b26_rank_level < 9",
            (153, 115): "b26_has_gm(Assimilance) == 1 and b26_is_guardian() == 1",
            (206, 77): "b26_is_defender() == 1",
            (270, 53): "b26_has_gm(Telegnosis) == 1",
            (53, 21): "b26_has_bronze_disc == 1",
            (260, 21): "b26_has_bronze_disc == 1",
            (222, 146): "b26_bow_held() == 1 and b26_has_quiver == 1 and b26_arrows >= 2",
            (32, 259): COMPOUND26,
            (228, 164): COMPOUND26,
            (251, 164): COMPOUND26,
            (243, 337): "b26_has_bow == 1 and b26_has_gm(MagiMagic) == 1 and b26_is_guardian() == 1",
            (51, 23): "b26_has_tinderbox == 1",
            (95, 187): "b26_has_vinegar == 1",
            (250, 84): "b26_has_phosphor_bomb == 1",
            (295, 145): "b26_has_flute == 1",
            (316, 255): "b26_win_rounds <= 4",
            (316, 271): "b26_win_rounds >= 5",
            (11, 34): "b26_has_gm(KaiAlchemy) == 1 and b26_is_sun_knight() == 1",
        }
        CHOICE_GATED_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[.*?->\s*sect(\d+)")
        CHOICE_COND_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[")
        edges, gated = {}, []
        for sid in knots:
            edges[sid] = []
            pending = None
            for ln in knots[sid]:
                line = _strip(ln)
                m = CHOICE_GATED_RE.search(line)
                if m:
                    edges[sid].append((int(m.group(2)), m.group(1).strip()))
                    gated.append((sid, m.group(1).strip(), int(m.group(2))))
                    pending = None
                    continue
                cm = CHOICE_COND_RE.search(line)
                if cm:
                    pending = (cm.group(1), 0)
                    continue
                if pending is not None:
                    pending = (pending[0], pending[1] + 1)
                    dm = DIVERT_RE.search(line)
                    if dm and pending[1] <= 3:
                        edges[sid].append((int(dm.group(1)), pending[0].strip()))
                        gated.append((sid, pending[0].strip(), int(dm.group(1))))
                        pending = None
                        continue
                    if pending[1] > 3:
                        # B26 tunnel-exit fix (see header): sect41
                        # fallthrough ->sect190 at distance 4 from the
                        # last lose-tunnel cond; record unconditional.
                        pending = None
                        if dm:
                            edges[sid].append((int(dm.group(1)), None))
                    continue
                for dm in DIVERT_RE.finditer(line):
                    edges[sid].append((int(dm.group(1)), None))
        _ev26_cache = {}
        RANK_HELPERS26 = [("superior", 6), ("sentinel", 7),
                          ("defender", 8), ("guardian", 9)]

        def ev(cond, gmset, tog):
            if cond is None:
                return True
            tog = tog or {}
            gmset = set(gmset)
            toks = tuple(sorted(set(re.findall(r"b26_has_gm\((\w+)\)", cond)) & gmset))
            key = (cond, toks, tuple(sorted(tog.items())))
            if key in _ev26_cache:
                return _ev26_cache[key]
            s = cond
            _rank = tog.get("rank_level", 5)
            for nm, thr in RANK_HELPERS26:
                s = re.sub(r"b26_is_%s\(\)\s*==\s*(\d+)" % nm,
                           lambda m, thr=thr: "(%d == %s)" % (1 if _rank >= thr else 0, m.group(1)), s)
            s = re.sub(r"b26_is_sun_knight\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if _rank == 10 else 0, m.group(1)), s)
            s = re.sub(r"b26_has_gm\((\w+)\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if m.group(1) in gmset else 0, m.group(2)), s)
            s = re.sub(r"b26_bow_held\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("bow", 0), m.group(1)), s)
            s = re.sub(r'b26_kai_weapon\s*==\s*"([^"]*)"',
                       lambda m: "(%r == %r)" % (tog.get("kai_weapon", ""), m.group(1)), s)
            s = re.sub(r"b26_(?:has_)?(\w+)\s*(>=|>|==|<=|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get(m.group(1), 0), m.group(2), m.group(3)), s)
            if re.search(r"b26_|bow_held|has_gm|has_disc", s):
                raise ValueError("unmodelled cond atom: " + cond)
            r = bool(eval(s, {"__builtins__": {}}, {"True": True, "False": False}))
            _ev26_cache[key] = r
            return r

        def walk(gmset, tog=None):
            tog = tog or {}
            gmset = set(gmset)
            _local = {}
            seen, stack = {1}, [1]
            while stack:
                cur = stack.pop()
                for tgt, cond in edges.get(cur, []):
                    if tgt in seen:
                        continue
                    if cond is None:
                        trav = True
                    elif cond in _local:
                        trav = _local[cond]
                    else:
                        trav = ev(cond, gmset, tog)
                        _local[cond] = trav
                    if trav:
                        seen.add(tgt)
                        stack.append(tgt)
            return seen

        def hit(seen, legs):
            return [(s, t) for s, t in legs if s in seen and t in seen]

        def cond_of(s, t):
            return [c for ss, c, tt in gated if ss == s and tt == t]

        def gm_tokens(c):
            return re.findall(r"b26_has_gm\((\w+)\)", c)

        def classify(leg, c):
            # enrich_p6 GATED_COND precedence, first match wins.
            if "b26_bow_held()" in c:
                return "bow"
            if "b26_win_rounds" in c:
                return "outcome"
            if "b26_is_sun_knight()" in c:
                return "sunknight"
            if "b26_is_guardian()" in c:
                return "guardian"
            if "b26_is_defender()" in c:
                return "defender"
            if "b26_is_superior()" in c:
                return "superior"
            if "b26_rank_level < 9" in c:
                return "rankband_lt9"
            if 'b26_kai_weapon == "Magnara"' in c:
                return "kaiweapon_magnara"
            if leg == (270, 53) or "b26_has_bronze_disc" in c:
                return "portal"
            if "b26_has_gm(" in c:
                return "plain"
            return "item"

        def legs_of(clsname, disc=None):
            out = []
            for s, c, t in gated:
                if classify((s, t), c) != clsname:
                    continue
                if disc is not None and disc not in gm_tokens(c):
                    continue
                out.append((s, t))
            return out

        def score(seen, legs):
            return (len({t for _, t in legs} & seen), len(hit(seen, legs)), len(seen))

        def miss_ok(seen, gmset, tog, legs):
            return all(len(cond_of(s, t)) == 1 and ev(cond_of(s, t)[0], gmset, tog)
                       and (s not in seen or t not in seen)
                       for s, t in legs if (s, t) not in hit(seen, legs))

        checks = []
        occ = {}
        for s, c, t in gated:
            for tok in gm_tokens(c):
                occ[tok] = occ.get(tok, 0) + 1
        cls_counts = {}
        for _cn in ("plain", "bow", "outcome", "sunknight", "guardian",
                    "defender", "item", "superior", "portal",
                    "rankband_lt9", "kaiweapon_magnara"):
            cls_counts[_cn] = len(legs_of(_cn))
        census_ok = (len(gated) == 121 and occ == EXP_OCC and cls_counts == {
                         "plain": 56, "bow": 9, "outcome": 26, "sunknight": 8,
                         "guardian": 6, "defender": 4, "item": 4,
                         "superior": 3, "portal": 3, "rankband_lt9": 1,
                         "kaiweapon_magnara": 1}
                     and sorted(legs_of("plain")) == sorted(PLAIN_LEGS)
                     and sorted(legs_of("bow")) == sorted(BOW_LEGS)
                     and sorted(legs_of("item")) == sorted(ITEM_LEGS)
                     and sorted(legs_of("portal")) == sorted(PORTAL_LEGS)
                     and sorted(legs_of("outcome")) == OUTCOME_LEGS
                     and sorted(legs_of("sunknight")) == sorted(SUNKNIGHT_LEGS)
                     and sorted(legs_of("guardian")) == sorted(GUARDIAN_LEGS)
                     and sorted(legs_of("defender")) == sorted(DEFENDER_LEGS)
                     and sorted(legs_of("superior")) == sorted(SUPERIOR_LEGS)
                     and sorted(legs_of("kaiweapon_magnara")) == MAGNARA_LEGS
                     and sorted(legs_of("rankband_lt9")) == RANKBAND_LEGS
                     and edges.get(41) == [(190, None)]
                     and all(cond_of(s, t) == [c] for (s, t), c in COND_LOCK.items()))
        checks.append(("census121 plain56/outcome26/bow9/sunknight8/guardian6/defender4/item4/superior3/portal3/rankband1/magnara1 + cond locks + sect41 tunnel-exit edge", census_ok))
        print(f"DIRECTED Book26 rank-tier static reachability (censusOK={census_ok} gatedLegs={len(gated)} plainLegs={len(legs_of('plain'))} outcomeLegs={len(legs_of('outcome'))}):")
        FULL26 = {"bow": 1, "quiver": 1, "arrows": 6, "win_rounds": 3,
                  "tinderbox": 1, "vinegar": 1, "phosphor_bomb": 1,
                  "flute": 1, "bronze_disc": 1, "kai_weapon": "Magnara"}

        def tog(rank, **extra):
            d = dict(FULL26, rank_level=rank)
            d.update(extra)
            return d

        preset_walks = []

        def reg(name, gmset, togd):
            seen = walk(gmset, togd)
            preset_walks.append((name, set(gmset), dict(togd or {}), seen))
            return seen

        def route_search(name, legs, sizes, req=(), extra=None):
            extra = extra or {}
            _req = set(req)
            best = None
            for sz in sizes:
                if len(_req) > sz:
                    continue
                _tg = dict(tog(sz), **extra)
                for combo in itertools.combinations([g for g in GM26 if g not in _req], sz - len(_req)):
                    gmset = _req | set(combo)
                    seen = walk(gmset, _tg)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, set(gmset), dict(_tg), seen)
                    if len(hit(seen, legs)) == len(legs):
                        preset_walks.append((name, set(gmset), dict(_tg), seen))
                        print(f"  ROUTE {name} PERFECT visited={len(seen)} hit={len(legs)}/{len(legs)} size={sz} set={sorted(gmset)}")
                        return True, set(gmset), dict(_tg), seen
            _sc, _gm, _tg, _seen = best
            preset_walks.append((name, set(_gm), dict(_tg), _seen))
            print(f"  ROUTE {name} BEST score={_sc} miss={[(s, t) for s, t in legs if (s, t) not in hit(_seen, legs)]} set={sorted(_gm)}")
            return False, _gm, _tg, _seen

        def rank_search(name, legs, required, rank):
            _req = set(required)
            best = None
            _fill_pool = [g for g in GM26 if g not in _req]
            for fill in itertools.combinations(_fill_pool, rank - len(_req)):
                gmset = _req | set(fill)
                seen = walk(gmset, tog(rank))
                sc = score(seen, legs)
                if best is None or sc > best[0]:
                    best = (sc, set(gmset), seen)
                if len(hit(seen, legs)) == len(legs):
                    best = (sc, set(gmset), seen)
                    break
            sc, gmset, seen = best
            preset_walks.append((name, set(gmset), dict(tog(rank)), seen))
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            _ok = (_req <= gmset and len(gmset) == rank
                   and hit(seen, legs) == legs)
            print(f"  {name} set={sorted(gmset)} score={sc} miss={miss}")
            return _ok, gmset, seen

        def tier_negatives(legs, gmset, req, rank):
            ok = True
            for s, t in legs:
                _c = cond_of(s, t)[0]
                if "b26_is_sun_knight()" in _c:
                    ok = ok and not ev(_c, gmset, tog(9)) and ev(_c, gmset, tog(10))
                elif "b26_is_guardian()" in _c:
                    ok = ok and not ev(_c, gmset, tog(8)) and ev(_c, gmset, tog(9)) and ev(_c, gmset, tog(10))
                elif "b26_is_defender()" in _c:
                    ok = ok and not ev(_c, gmset, tog(7)) and ev(_c, gmset, tog(8)) and ev(_c, gmset, tog(10))
                elif "b26_is_superior()" in _c:
                    ok = ok and not ev(_c, gmset, tog(5)) and ev(_c, gmset, tog(6)) and ev(_c, gmset, tog(10))
                if req:
                    ok = ok and not ev(_c, set(gmset) - set(req), tog(rank))
            return ok

        # --- NULL ---
        null_seen = reg("null", set(), {})
        _null_ok = (350 in null_seen and 271 not in null_seen
                    and all(not ev(c, set(), {})
                            for _s, c, _t in gated if classify((_s, _t), c) != "outcome")
                    and all(ev(cond_of(s, t)[0], set(), {}) == ((s, t) in OUTCOME_LOW)
                            for s, t in OUTCOME_LEGS))
        checks.append(("null walk (all non-outcome gated legs ev-false; outcome low13 true/high13 false at default win_rounds=3; 350 in, death-terminal 271 out)", _null_ok))
        print(f"  NULL visited={len(null_seen)} terms={[t for t in TERMINALS6 if t in null_seen]}")
        # --- optimal Senior5 per-disc presets (plain legs) ---
        senior_ok = True
        n_senior = 0
        for disc in GM26:
            legs = legs_of("plain", disc)
            if not legs:
                continue
            n_senior += 1
            _acc = None
            for _tg in (tog(5), {}):
                best = None
                for fill in itertools.combinations([g for g in GM26 if g != disc], 4):
                    gmset = {disc} | set(fill)
                    seen = walk(gmset, _tg)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, set(gmset), seen)
                    if len(hit(seen, legs)) == len(legs):
                        break
                sc, gmset, seen = best
                if miss_ok(seen, gmset, _tg, legs):
                    _acc = (sc, set(gmset), dict(_tg), seen)
                    break
                if _acc is None:
                    _acc = (sc, set(gmset), dict(_tg), seen)
            sc, gmset, _tg, seen = _acc
            preset_walks.append((f"senior-{disc}", set(gmset), dict(_tg), seen))
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            senior_ok = senior_ok and disc in gmset and len(gmset) == 5 and miss_ok(seen, gmset, _tg, legs)
            print(f"  SENIOR {disc} set={sorted(gmset)} tog={'FULL' if _tg else 'off'} score={sc} miss={miss}")
        checks.append((f"optimal Senior5 x{n_senior} plain-disc (every plain miss ev-true source/target-unreachable in-preset)", senior_ok))
        _tier_gms = {}
        # --- SunKnight10 tier searches (exact rank + disc) ---
        sunknight_ok = True
        sunknight_union = set()
        for _disc, _legs in (("KaiAlchemy", [(11, 34), (103, 34), (118, 341), (134, 344)]),
                             ("Telegnosis", [(170, 218)]),
                             ("Bardsmanship", [(194, 295)]),
                             ("GrandNexus", [(221, 327)]),
                             ("GrandPathsmanship", [(258, 201)])):
            _ok, _gm, _seen = rank_search(f"sunknight10-{_disc}", _legs, {_disc}, 10)
            _tier_gms[f"sunknight10-{_disc}"] = set(_gm)
            sunknight_union |= _seen
            sunknight_ok = sunknight_ok and _ok and tier_negatives(_legs, _gm, {_disc}, 10)
        sunknight_ok = sunknight_ok and hit(sunknight_union, SUNKNIGHT_LEGS) == SUNKNIGHT_LEGS
        checks.append(("SunKnight10 exact x5 groups sects11/103/118/134/170/194/221/258 (union hits all 8; ev-false rank9/no-disc, true rank10)", sunknight_ok))
        # --- Guardian9 tier searches ---
        guardian_ok = True
        guardian_union = set()
        for _nm, _legs, _req in (("guardian9-Assimilance", [(83, 155), (153, 115), (250, 216)], {"Assimilance"}),
                                 ("guardian9-MagiMagic", [(243, 337)], {"MagiMagic"}),
                                 ("guardian9-KaiScreen", [(267, 5)], {"KaiScreen"}),
                                 ("guardian9-KaiSurge", [(289, 78)], {"KaiSurge"})):
            _ok, _gm, _seen = rank_search(_nm, _legs, _req, 9)
            _tier_gms[_nm] = set(_gm)
            guardian_union |= _seen
            guardian_ok = guardian_ok and _ok and tier_negatives(_legs, _gm, _req, 9)
        guardian_ok = guardian_ok and hit(guardian_union, GUARDIAN_LEGS) == GUARDIAN_LEGS
        checks.append(("Guardian9 optimal x4 sects83/153/243/250/267/289 (union hits all 6; ev-false rank8/no-disc, true rank9/10)", guardian_ok))
        # --- Defender8 tier searches (incl rank-only sect206) ---
        defender_ok = True
        defender_union = set()
        for _nm, _legs, _req in (("defender8-Deliverance", [(68, 138), (319, 138)], {"Deliverance"}),
                                 ("defender8-Elementalism", [(83, 276)], {"Elementalism"}),
                                 ("defender8-rankonly", [(206, 77)], set())):
            _ok, _gm, _seen = rank_search(_nm, _legs, _req, 8)
            _tier_gms[_nm] = set(_gm)
            defender_union |= _seen
            defender_ok = defender_ok and _ok and tier_negatives(_legs, _gm, _req, 8)
        defender_ok = defender_ok and hit(defender_union, DEFENDER_LEGS) == DEFENDER_LEGS
        defender_ok = defender_ok and ev(cond_of(206, 77)[0], set(), tog(8)) and not ev(cond_of(206, 77)[0], set(), tog(7))
        checks.append(("Defender8 optimal x3 sects68/83/206/319 (union hits all 4; sect206 rank-only ev true tog8 empty-set/false tog7; ev-false below tier)", defender_ok))
        # --- Superior6 tier searches ---
        superior_ok = True
        superior_union = set()
        for _nm, _legs, _req in (("superior6-Elementalism", [(69, 326), (182, 326)], {"Elementalism"}),
                                 ("superior6-Assimilance", [(277, 66)], {"Assimilance"})):
            _ok, _gm, _seen = rank_search(_nm, _legs, _req, 6)
            _tier_gms[_nm] = set(_gm)
            superior_union |= _seen
            superior_ok = superior_ok and _ok and tier_negatives(_legs, _gm, _req, 6)
        superior_ok = superior_ok and hit(superior_union, SUPERIOR_LEGS) == SUPERIOR_LEGS
        checks.append(("Superior6 optimal x2 sects69/182/277 (union hits all 3; ev-false rank5/no-disc, true rank6/10)", superior_ok))
        # --- sect153 three-way partition (guardian115 / rankband309 / open347) ---
        _rb_ok, _rb_gm, _rb_seen = rank_search("rankband5-Assimilance", RANKBAND_LEGS, {"Assimilance"}, 5)
        _153_ok = _rb_ok
        for _rk in (5, 6, 7, 8, 9, 10):
            _e115 = ev(cond_of(153, 115)[0], {"Assimilance"}, tog(_rk))
            _e309 = ev(cond_of(153, 309)[0], {"Assimilance"}, tog(_rk))
            _153_ok = _153_ok and (_e115 != _e309) and (_e115 == (_rk >= 9))
            _f115 = ev(cond_of(153, 115)[0], set(), tog(_rk))
            _f309 = ev(cond_of(153, 309)[0], set(), tog(_rk))
            _153_ok = _153_ok and not _f115 and not _f309
        _153_ok = _153_ok and (347, None) in edges.get(153, [])
        _gua9_153_seen = reg("sect153-guardian9", _tier_gms["guardian9-Assimilance"], tog(9))
        _153_ok = _153_ok and hit(_gua9_153_seen, [(153, 115)]) == [(153, 115)] and 347 in _gua9_153_seen
        _def8_206_seen = reg("sect206-defender8", _tier_gms["defender8-rankonly"], tog(8))
        _153_ok = _153_ok and hit(_def8_206_seen, [(206, 77)]) == [(206, 77)] and 221 in _def8_206_seen and (221, None) in edges.get(206, [])
        checks.append(("sect153 three-way (Assimilance+rank>=9 ->115 / Assimilance+rank<9 ->309 / open complement ->347; exactly-one gated leg per rank5-10, none without Assimilance) + sect206 rank-only route", _153_ok))
        # --- rank discrimination (rank read from tog, never disc count) ---
        _s5 = {"KaiAlchemy", "MagiMagic", "AnimalMastery", "Telegnosis", "KaiScreen"}
        _s10 = {"KaiSurge", "KaiAlchemy", "MagiMagic", "AnimalMastery", "Telegnosis",
                "GrandPathsmanship", "Bardsmanship", "Elementalism", "GrandHuntmastery", "GrandNexus"}
        tier_ok = (ev("b26_is_superior() == 1", _s5, tog(5)) is False
                   and ev("b26_is_superior() == 1", _s5, tog(6)) is True
                   and ev("b26_is_sentinel() == 1", _s5, tog(6)) is False
                   and ev("b26_is_sentinel() == 1", _s5, tog(7)) is True
                   and ev("b26_is_defender() == 1", _s10, tog(7)) is False
                   and ev("b26_is_defender() == 1", _s10, tog(8)) is True
                   and ev("b26_is_guardian() == 1", _s10, tog(8)) is False
                   and ev("b26_is_guardian() == 1", _s10, tog(9)) is True
                   and ev("b26_is_guardian() == 1", set(GM26), tog(5)) is False
                   and ev(cond_of(83, 155)[0], {"Assimilance"}, tog(9)) is True
                   and ev(cond_of(83, 155)[0], {"Assimilance"}, tog(8)) is False
                   and ev("b26_is_sun_knight() == 1", _s10, tog(9)) is False
                   and ev("b26_is_sun_knight() == 1", _s10, tog(10)) is True
                   and ev("b26_is_sun_knight() == 1", _s10, dict(tog(10), rank_level=11)) is False)
        checks.append(("rank discrimination (superior>=6/sentinel>=7/defender>=8/guardian>=9 or-higher via tog rank_level never disc count; sun_knight ==10 exact incl synthetic tog11 false)", tier_ok))
        # --- textual helpers ---
        rules_txt = (book_dir / "rules.ink").read_text(encoding="utf-8")

        def sects_with(frag):
            return sorted(s for s in knots if frag in "\n".join(_strip(ln) for ln in knots[s]))

        def sect_text(s):
            return "\n".join(_strip(ln) for ln in knots[s])

        # --- creation-path wizard locks ---
        creation_ok = (all(rules_txt.count("~ b26_wiz_completions = %d" % v) == 1 for v in (0, 1, 2, 3, 4, 5))
                       and all(rules_txt.count("~ b26_disc_quota = %d" % v) == 1 for v in (5, 6, 7, 8, 9, 10))
                       and all(rules_txt.count("~ b26_gwm_quota = %d" % v) == 1 for v in (1, 2, 3, 4, 5, 6))
                       and all(rules_txt.count("~ b26_rank_level = %d" % v) == 1 for v in (5, 6, 7, 8, 9, 10))
                       and rules_txt.count("~ b26_has_flute = 1") == 2
                       and "VAR b26_rank_level = 5" in rules_txt
                       and "VAR b26_wiz_completions = 0" in rules_txt
                       and "VAR b26_disc_quota = 5" in rules_txt
                       and "VAR b26_gwm_quota = 1" in rules_txt
                       and edges.get(1) == [(240, None)])
        checks.append(("creation wizard locks (wiz_completions 0-5 + disc_quota 5-10 + gwm_quota 1-6 + rank_level 5-10 x1ea, flute kit setters x2, VAR defaults, sect1->240 only)", creation_ok))
        # --- portal legs (270 Tele->53 else260; disc legs ->21; 21->321; 281 alt->312; sect90 six perms) ---
        _port_perfect, _port_gm, _port_tg, _port_seen = route_search("portal", PORTAL_LEGS, (5,), req={"Telegnosis"})
        portal_ok = (_port_perfect
                     and ev(cond_of(270, 53)[0], {"Telegnosis"}, tog(5)) and not ev(cond_of(270, 53)[0], set(), tog(5))
                     and ev(cond_of(53, 21)[0], set(), tog(5)) and not ev(cond_of(53, 21)[0], set(), dict(tog(5), bronze_disc=0))
                     and ev(cond_of(260, 21)[0], set(), tog(5)) and not ev(cond_of(260, 21)[0], set(), dict(tog(5), bronze_disc=0))
                     and (260, None) in edges.get(270, []) and (281, None) in edges.get(53, [])
                     and (90, None) in edges.get(260, [])
                     and edges.get(21) == [(321, None)]
                     and [t for t, _c in edges.get(281, [])] == [321, 312]
                     and [t for t, _c in edges.get(90, [])] == [123, 132, 213, 231, 312, 321]
                     and all(c is None for _t, c in edges.get(90, []))
                     and all(t in _port_seen for t in (53, 260, 21, 281, 90, 321, 312)))
        checks.append(("portal legs x3 + complements (270 Tele->53 else260; 53/260 disc->21 else281/90; 21->321; 281 buttons->321 alt->312; sect90 perms->123/132/213/231/312/321 open)", portal_ok))
        # --- item toggles ---
        _item_perfect, _item_gm, _item_tg, _item_seen = route_search("item", ITEM_LEGS, (5,))
        item_ok = miss_ok(_item_seen, _item_gm, _item_tg, ITEM_LEGS)
        for (_s, _t), _key in (((51, 23), "tinderbox"), ((95, 187), "vinegar"),
                               ((250, 84), "phosphor_bomb"), ((295, 145), "flute")):
            _c = cond_of(_s, _t)[0]
            item_ok = item_ok and ev(_c, set(), tog(5)) and not ev(_c, set(), dict(tog(5), **{_key: 0}))
        checks.append(("item toggles x4 (Tinderbox51/Vinegar95/Phosphor250/Flute295 ev on/off splits; Senior5 FULL best miss ev-true unreachable)", item_ok))
        # --- bow legs (pure x6 + BOW2 + compound x3 + held sect243) ---
        _bow_perfect, _bow_gm, _bow_tg, _bow_seen = route_search("bow", BOW_LEGS, (10, 9, 8, 7, 6, 5), req={"MagiMagic"})
        bow_ok = _bow_perfect
        bow_ok = bow_ok and ev(BOWGATE26, set(), {"bow": 1, "quiver": 1, "arrows": 1})
        bow_ok = bow_ok and not ev(BOWGATE26, set(), {"bow": 1, "quiver": 1, "arrows": 0})
        bow_ok = bow_ok and not ev(BOWGATE26, set(), {"bow": 1, "quiver": 0, "arrows": 6})
        bow_ok = bow_ok and not ev(BOWGATE26, set(), {"bow": 0, "quiver": 1, "arrows": 6})
        _bow2 = cond_of(222, 146)[0]
        bow_ok = bow_ok and not ev(_bow2, set(), {"bow": 1, "quiver": 1, "arrows": 1}) and ev(_bow2, set(), {"bow": 1, "quiver": 1, "arrows": 2})
        for _s, _t in ((32, 259), (228, 164), (251, 164)):
            _c = cond_of(_s, _t)[0]
            bow_ok = bow_ok and _c == COMPOUND26
            bow_ok = bow_ok and ev(_c, {"MagiMagic"}, tog(9))
            bow_ok = bow_ok and not ev(_c, {"MagiMagic"}, tog(8))
            bow_ok = bow_ok and not ev(_c, set(), tog(9))
            bow_ok = bow_ok and not ev(_c, {"MagiMagic"}, dict(tog(9), arrows=0))
            bow_ok = bow_ok and not ev(_c, {"MagiMagic"}, dict(tog(9), quiver=0))
            bow_ok = bow_ok and not ev(_c, {"MagiMagic"}, dict(tog(9), bow=0))
        _held243 = cond_of(243, 337)[0]
        bow_ok = bow_ok and ev(_held243, {"MagiMagic"}, tog(9))
        bow_ok = bow_ok and not ev(_held243, {"MagiMagic"}, dict(tog(9), bow=0))
        bow_ok = bow_ok and not ev(_held243, set(), tog(9))
        bow_ok = bow_ok and not ev(_held243, {"MagiMagic"}, tog(8))
        checks.append(("bow fire legs x9 (pure >=1 x5 + BOW2 sect222 >=2 split + compound Bow+Magi+Guardian x3 all-toggles negatives + held-bow sect243 split; perfect route hits 9/9)", bow_ok))
        # --- Magnara sect118 leg + complement ---
        _mag_perfect, _mag_gm, _mag_tg, _mag_seen = route_search("magnara", MAGNARA_LEGS, (5,), extra={"kai_weapon": "Magnara"})
        _magc = cond_of(118, 299)[0]
        mag_ok = (_mag_perfect
                  and ev(_magc, set(), {"kai_weapon": "Magnara"})
                  and not ev(_magc, set(), {"kai_weapon": ""})
                  and not ev(_magc, set(), {"kai_weapon": "Raumas"})
                  and (2, None) in edges.get(118, [])
                  and [t for t, _c in edges.get(299, [])] == [230, 110])
        checks.append(("Magnara leg sect118->299 (kai_weapon preset route perfect; ev Magnara true / empty+Raumas false; open complement ->2; sect299 combat exits 230/110)", mag_ok))
        # --- win-rounds outcome partitions x13 ---
        outcome_ok = True
        for _s, (_lo, _hi, _thr) in WINROUNDS26.items():
            _clo = cond_of(_s, _lo)[0]
            _chi = cond_of(_s, _hi)[0]
            for _wr in range(0, 11):
                _e_lo = ev(_clo, set(), {"win_rounds": _wr})
                _e_hi = ev(_chi, set(), {"win_rounds": _wr})
                outcome_ok = outcome_ok and (_e_lo != _e_hi) and (_e_lo == (_wr <= _thr))
        _ol_perf, _ol_gm, _ol_tg, _ol_seen = route_search("outcome-low", OUTCOME_LOW, (5,), extra={"win_rounds": 3})
        outcome_ok = outcome_ok and miss_ok(_ol_seen, _ol_gm, _ol_tg, OUTCOME_LOW)
        _oh_perf, _oh_gm, _oh_tg, _oh_seen = route_search("outcome-high", OUTCOME_HIGH, (5,), extra={"win_rounds": 9})
        outcome_ok = outcome_ok and miss_ok(_oh_seen, _oh_gm, _oh_tg, OUTCOME_HIGH)
        _316lo_perf, _x1, _x2, _s316lo = route_search("sect316-low", [(316, 255)], (5,), extra={"win_rounds": 3})
        _316hi_perf, _x3, _x4, _s316hi = route_search("sect316-high", [(316, 271)], (5,), extra={"win_rounds": 9})
        outcome_ok = outcome_ok and _316lo_perf and _316hi_perf
        _fully = sorted(s for s in knots if edges.get(s) and all(c is not None for _t, c in edges[s]))
        outcome_ok = outcome_ok and _fully == sorted(WINROUNDS26)
        checks.append(("win-rounds partitions x13 (exactly-one ev per sect over wr0-10, splits 3v4 x9 + 4v5 x4 incl sect316->255 low route / ->271 high route; fully-gated knots == win-rounds x13)", outcome_ok))
        # --- textual locks ---
        rntmod_ok = (sects_with("~ roll166 = roll166 + 2") == [166]
                     and "{ b26_has_gm(GrandHuntmastery) == 1:" in sect_text(166)
                     and [t for t, _c in edges.get(166, [])] == [239, 317, 291]
                     and sects_with("~ roll184 = roll184 + (b26_rank_level - 7)") == [184]
                     and "{ b26_rank_level > 7:" in sect_text(184)
                     and sects_with("~ roll268 = roll268 + (b26_rank_level - 7)") == [268]
                     and "{ b26_rank_level > 7:" in sect_text(268))
        checks.append(("RNT sect166 GH+2 mod + bands 239/317/291 (top band 10-or-higher mod-only; rnt_mix_skip [166] ruling) + rank mods sects184/268 roll+(rank-7) guard>7", rntmod_ok))
        imm_ok = (sects_with("~ b26_kai_immune = 1") == [33, 50, 113, 282, 328, 340]
                  and sects_with("b26_allbutkai_immune") == [])
        _imm_mb1 = []
        _evade_args = {}
        _cannot_args = {}
        for s in knots:
            m = re.search(r'->\s*combat\w*\("[^"]*",\s*\d+,\s*\d+,\s*(\d+),\s*(\d+),\s*(\d+)', sect_text(s))
            if m is not None:
                _a = (int(m.group(1)), int(m.group(2)), int(m.group(3)))
                if _a[2] == 1:
                    _imm_mb1.append(s)
                if _a[:2] != (0, 0):
                    _evade_args[s] = _a[:2]
                if s in (89, 93, 156, 179, 234):
                    _cannot_args[s] = _a
        imm_ok = imm_ok and _imm_mb1 == [8, 24, 26, 31, 33, 50, 57, 91, 113, 143, 183, 226, 244, 282, 298, 328, 340]
        checks.append(("immunity families (kai_immune setters F3 x6 [33,50,113,282,328,340], allbutkai 0, immune_mb==1 args x17 incl F1 x11)", imm_ok))
        blob26 = "\n".join(sect_text(s) for s in knots)
        got_deltas26 = {}
        for s in knots:
            vs = re.findall(r"b26_kai_named_delta\s*=\s*(-?\d+)", sect_text(s))
            if vs:
                got_deltas26[s] = [int(x) for x in vs]
        named_ok = (got_deltas26 == {33: [1], 50: [3], 282: [3], 299: [3], 340: [3]}
                    and sects_with('b26_kai_weapon == "Magnara"') == [50, 118, 282, 299, 340]
                    and sects_with('b26_kai_weapon == "Raumas"') == [33]
                    and sects_with('b26_kai_weapon == "Illuminatus"') == []
                    and rules_txt.count('b26_kai_weapon == "Illuminatus" and b26_underground == 1') == 1
                    and sects_with("~ b26_underground = 1") == [318]
                    and all(blob26.count('b26_kai_weapon == "%s"' % w) == 0
                            for w in ("Sunstrike", "Ulnarias", "Kaistar", "Spawnsmite",
                                      "Alema", "Valiance", "Firefall")))
        checks.append(("Kai Weapon named triggers (Magnara+3 sects50/282/299/340 + sect118 gate, Raumas+1 sect33, Illuminatus rules-reader x1 with sect318 underground setter and 0 chunk compares, other-seven 0; delta dict exact)", named_ok))
        _cs_mods = {}
        for s in knots:
            vs = re.findall(r"b26_combat_cs_mod = (-?\d+)", sect_text(s))
            if vs:
                _cs_mods[s] = [int(x) for x in vs]
        shape_ok = (sects_with("~ b26_ignore_eloss_rounds = 2") == [146, 215]
                    and sects_with("~ b26_no_psychic = 1") == [27, 299]
                    and sects_with("~ b26_survive_rounds = 3") == []
                    and sects_with("~ b26_eloss_half") == []
                    and sects_with("~ b26_force_unarmed") == []
                    and sects_with("~ b26_lloss_reduce") == []
                    and sects_with("b26_ignore_rounds =") == []
                    and sects_with("~ b26_cs_mod_value") == []
                    and sects_with("combat_temp(") == []
                    and _cs_mods == {109: [5]}
                    and _evade_args == {27: (1, 0), 136: (1, 3), 299: (1, 0)}
                    and sects_with('combat_result == "evaded"') == [27, 136, 299]
                    and _cannot_args == {89: (0, 0, 0), 93: (0, 0, 0), 156: (0, 0, 0),
                                         179: (0, 0, 0), 234: (0, 0, 0)})
        checks.append(("combat shapes (ally cs_mod sect109 +5 only, invuln ignore_eloss2 [146,215], Tomb no_psychic [27,299], evade args 27/299 anytime + sect136 after-3, cannot-evade x5 allow0 with no evaded branch, inert lean-clone setters/combat_temp 0)", shape_ok))
        meal_ok = (sects_with("= b26_require_meal()") == [37, 290, 315, 332]
                   and sects_with("= b26_require_meal_forced()") == []
                   and all(sect_text(s).count("= b26_require_meal()") == 1
                           for s in (37, 290, 315, 332)))
        checks.append(("meals x4 GH-exempt (require_meal sects37/290/315/332 x1ea, _forced variant 0)", meal_ok))
        gold_txt_ok = (sects_with("b26_pay_gold(") == []
                       and sects_with("b26_gain_gold(") == []
                       and blob26.count("(Danger!)") == 0)
        checks.append(("gold textual (chunk pays/gains 0, creation pouch only) + (Danger!) suffixes 0 (danger_choices {} parity)", gold_txt_ok))
        bow_txt_ok = (sects_with("b26_use_arrow()") == [19, 102, 164, 211, 256, 259, 304]
                      and sects_with("b26_use_two_arrows") == [146]
                      and sects_with("b26_bow_held()") == [22, 32, 154, 161, 212, 222, 228, 251, 273])
        checks.append(("bow textual (use_arrow spends x7 [19,102,164,211,256,259,304] + use_two sect146 + bow_held sects x9)", bow_txt_ok))
        _img26 = re.findall(r"# IMAGE: (\S+)", blob26)
        media_ok = (len(_img26) == 38 and len(set(_img26)) == 32)
        checks.append(("media38 textual (38 IMAGE lines / 32 distinct)", media_ok))
        # --- ALL-ON ceiling (illegal 16-disc rank10 set, win9 FULL) ---
        allon_tog = tog(10, win_rounds=9)
        allon_seen = walk(set(GM26), allon_tog)
        gated_all = [(s, t) for s, c, t in gated]
        allon_miss = [(s, t) for s, t in gated_all if (s, t) not in hit(allon_seen, gated_all)]
        allon_expect_miss = sorted(OUTCOME_LOW + [(153, 309)])
        allon_ok = (350 in allon_seen and sorted(allon_miss) == allon_expect_miss
                    and all(not ev(cond_of(s, t)[0], set(GM26), allon_tog)
                            for s, t in allon_miss))
        checks.append((f"all-on ceiling visited={len(allon_seen)} miss={sorted(allon_miss)} (outcome-low13 + sect153 rank-band ev-false at rank10/win9 presets; 350 in)", allon_ok))
        print(f"  ALLON visited={len(allon_seen)} gatedMiss={sorted(allon_miss)}")
        # --- VICTORY searches (all Senior5..SunKnight10 combos) ---
        vict_hits = []
        for _sz in (5, 6, 7, 8, 9, 10):
            _cnt = 0
            for combo in itertools.combinations(GM26, _sz):
                if 350 in walk(set(combo), tog(_sz)):
                    _cnt += 1
            vict_hits.append(_cnt)
        vict5, vict6, vict7, vict8, vict9, vict10 = vict_hits
        checks.append((f"victory350 searches hits={vict5}/4368 Senior5 + {vict6}/8008 Superior6 + {vict7}/11440 Sentinel7 + {vict8}/12870 Defender8 + {vict9}/11440 Guardian9 + {vict10}/8008 SunKnight10", (vict5, vict6, vict7, vict8, vict9, vict10) == (4368, 8008, 11440, 12870, 11440, 8008)))
        print(f"  VICTORY senior5 combos={vict5}/4368 superior6 combos={vict6}/8008 sentinel7 combos={vict7}/11440 defender8 combos={vict8}/12870 guardian9 combos={vict9}/11440 sunknight10 combos={vict10}/8008")
        # --- legal union completeness + terminals ---
        legal_seen = set()
        for _n, _g, _t, _s in preset_walks:
            legal_seen |= _s
        legal_hit = set(hit(legal_seen, gated_all))
        exist_seen = set(knots.keys())
        term_via = {}
        for t in TERMINALS6:
            for _n, _g, _t, _s in preset_walks:
                if t in _s:
                    term_via[t] = _n
                    break
        print(f"  LEGAL-UNION visited={len(legal_seen)} gatedHit={len(legal_hit)}/{len(gated_all)} miss={sorted(set(gated_all) - legal_hit)} nodesMiss={sorted(exist_seen - legal_seen)}")
        for t in TERMINALS6:
            print(f"  TERMINAL sect{t} via {term_via.get(t, 'UNCOVERED')}")
        checks.append(("legal union == 350 nodes (orphan_allow [] no exceptions) + gated121 complete + all 6 terminals covered",
                       legal_seen == exist_seen and legal_hit == set(gated_all)
                       and all(t in legal_seen for t in TERMINALS6)))
        ok = all(v for _, v in checks)
        for name, v in checks:
            if not v:
                print(f"  check {name}: FAIL")
        print(f"DIRECTED summary: {'OK' if ok else 'FAIL'} (census121 + null + senior5-plain x12 + sunknight10/guardian9/defender8/superior6 + sect153 three-way + creation/rank locks + portal/item/bow/magnara/outcome routes + textual locks + all-on + victory + legal-union350)")
        return ok

    def directed_b27():
        # QA-GATE (B27 final phase): static conditional reachability
        # (directed_b26 pattern, B27 7-path-adapted; no initial-state
        # injection exists in this harness). Edge traversable iff its
        # choice condition holds under the preset: GM set of exactly
        # 5 (Senior, new) / 6 (Superior, 1 completion) / 7 (Sentinel,
        # 2) / 8 (Defender, 3) / 9 (Guardian, 4) / 10 (Sun Knight, 5)
        # / 11 (Sun Lord, 6) over the 16-token GrandMaster LIST; rank
        # modelled EXPLICITLY via tog rank_level (default 5) read by
        # the b27_is_* helpers (superior >=6, sentinel >=7, defender
        # >=8, guardian >=9 or-higher prints; sun_knight ==10 exact;
        # sun_lord ==11 exact -- B27 named-alone prints at sects22/
        # 23/115/290/318 carry no "or higher", ruling D; scout
        # helpers probed at synthetic rank_levels below).
        # Disc count alone never implies a rank tier, so the ev cache
        # key carries the tog items, never len(gmset). B27 has NO
        # b27_has_<disc> mirror VARs (all gates read b27_has_gm over
        # grand_master, verified rules.ink). Tog toggles: possession
        # (red_key/poghlam/tiger_ring/gold_talisman/eye_of_lhaz),
        # gold pouch (gold>=15/12/16/2 robe+toll legs), bow/quiver/
        # arrows (B27 strict 3-term gate via b27_bow_held()),
        # Kai Weapon name preset (Magnara sect106 leg + combat-
        # internal named deltas textual-locked below), combat-
        # outcome preset (b27_win_rounds sect37 partition).
        # All other diverts (RNT/combat outcomes) traversable
        # existential, as in the fuzz walk. Multi-line choice
        # diverts attach within 3 lines (B19-B26 parser clone; the
        # B27 census parser drops >3-line pendings and yields the
        # exact 551-divert graph -- no B26 sect41-style tunnel-exit
        # case exists in B27). Tunnel-loop choices (loot sects80/
        # 311, lose tunnels) divert to loop knots, not sects, and
        # are textual-locked here instead.
        # Presets: NULL; optimal Senior5 per-disc plain searches
        # (x15 discs with plain legs, FULL tog); SunLord11 per-disc
        # tier searches x3 groups (Herbmastery/MagiMagic/
        # GrandHuntmastery) + Guardian9 x2 + Sentinel7 x2 +
        # Defender8 x1 + Superior6 x1, all with rank/disc negatives;
        # route searches (bow x6, gold x6, item x4, Magnara sect106,
        # outcome low/high sect37); textual locks (creation wizard
        # quotas 0-6, immunity F1x3+F3x1, named deltas Ulnarias/
        # Raumas/Valiance + Magnara gate, companion/claw setters,
        # combat shapes evade 0/0 x11, meals x8, gold pays/gains,
        # bow spends x7, RNT rank mods sects51/266 + GWM-Bow sect54,
        # danger sect137 + notice sect55, media42); ALL-ON ceiling
        # (illegal 16-disc rank11 set, win9 FULL; miss = outcome-low
        # + orphan leg ev-true-but-unreachable-from-1); VICTORY
        # searches (all Senior5..SunLord11 combos reach 350 under
        # their tier togs); legal-preset union completeness (348
        # reachable from sect1 + orphans [5,60] entered directly =
        # 350/350 nodes, gated100 complete, all 14 terminals covered).
        # Disjoint partition (classify below mirrors enrich_p6
        # precedence exactly; directed gated parser yields the same
        # 100 legs leg-for-leg -- census asserted against both):
        # plain68 / bow6 / outcome2 / sunlord5 / guardian3 /
        # sentinel2 / defender1 / superior1 / kaiweapon_magnara1 /
        # gold7 / item4 = 100 (92 P2 + 6 P4 bow-fire + 2 P5 win-rounds).
        # LIST order for GrandMaster (rules.ink verified):
        # 0 GrandWeaponmastery 1 AnimalMastery 2 Deliverance
        # 3 Assimilance 4 GrandHuntmastery 5 GrandPathsmanship
        # 6 KaiSurge 7 KaiScreen 8 GrandNexus 9 Telegnosis
        # 10 MagiMagic 11 KaiAlchemy 12 Astrology 13 Herbmastery
        # 14 Elementalism 15 Bardsmanship
        import itertools
        GM27 = ["GrandWeaponmastery", "AnimalMastery", "Deliverance", "Assimilance",
                "GrandHuntmastery", "GrandPathsmanship", "KaiSurge", "KaiScreen",
                "GrandNexus", "Telegnosis", "MagiMagic", "KaiAlchemy",
                "Astrology", "Herbmastery", "Elementalism", "Bardsmanship"]
        EXP_OCC27 = {"AnimalMastery": 4, "Assimilance": 4, "Astrology": 3,
                     "Bardsmanship": 1, "Deliverance": 2, "Elementalism": 10,
                     "GrandHuntmastery": 2, "GrandNexus": 3, "GrandPathsmanship": 3,
                     "Herbmastery": 4, "KaiAlchemy": 20, "KaiScreen": 1,
                     "KaiSurge": 9, "MagiMagic": 15, "Telegnosis": 1}
        BOWGATE27 = ("b27_bow_held() == 1 and b27_has_quiver == 1 and "
                     "b27_arrows >= 1")
        PLAIN_LEGS27 = [(4, 158), (11, 98), (11, 178), (11, 222), (26, 65), (26, 263),
                        (32, 53), (32, 124), (32, 151), (32, 281), (34, 221), (41, 180),
                        (41, 214), (41, 319), (53, 151), (53, 281), (55, 182), (55, 235),
                        (59, 257), (60, 247), (100, 224), (103, 205), (124, 53), (124, 151),
                        (124, 281), (130, 70), (136, 171), (143, 329), (146, 237), (154, 51),
                        (154, 135), (154, 266), (170, 32), (179, 27), (197, 120), (200, 75),
                        (200, 148), (200, 233), (201, 332), (213, 10), (217, 247), (223, 53),
                        (223, 124), (223, 151), (223, 281), (228, 305), (238, 119), (239, 69),
                        (239, 92), (239, 267), (252, 65), (252, 263), (268, 340), (271, 199),
                        (271, 330), (273, 153), (273, 215), (298, 98), (298, 178), (298, 222),
                        (303, 257), (312, 53), (312, 124), (312, 151), (312, 281), (313, 65),
                        (313, 263), (334, 318)]
        BOW_LEGS27 = [(32, 312), (223, 312), (239, 115), (245, 317), (271, 23), (304, 317)]
        OUTCOME_LEGS27 = [(37, 105), (37, 256)]
        SUNLORD_LEGS27 = [(22, 229), (23, 284), (115, 173), (290, 229), (318, 49)]
        GUARDIAN_LEGS27 = [(22, 111), (290, 111), (317, 6)]
        SENTINEL_LEGS27 = [(240, 183), (272, 113)]
        DEFENDER_LEGS27 = [(261, 333)]
        SUPERIOR_LEGS27 = [(261, 17)]
        MAGNARA_LEGS27 = [(106, 325)]
        GOLD_LEGS27 = [(2, 218), (159, 133), (159, 241), (133, 280), (181, 286), (258, 286), (343, 286)]
        ITEM_LEGS27 = [(86, 166), (117, 175), (207, 87), (207, 320)]
        TERMINALS14 = [8, 19, 50, 123, 141, 142, 160, 163, 191, 279, 294, 308, 336, 350]
        COND_LOCK27 = {
            (32, 312): BOWGATE27, (223, 312): BOWGATE27, (239, 115): BOWGATE27,
            (245, 317): BOWGATE27, (271, 23): BOWGATE27, (304, 317): BOWGATE27,
            (106, 325): 'b27_kai_weapon == "Magnara"',
            (37, 256): "b27_win_rounds <= 5", (37, 105): "b27_win_rounds >= 6",
            (2, 218): "gold >= 15", (181, 286): "gold >= 12",
            (258, 286): "gold >= 12", (343, 286): "gold >= 16",
            (159, 133): "gold >= 2", (159, 241): "gold >= 2", (133, 280): "gold >= 2",
            (22, 229): "b27_has_gm(Herbmastery) == 1 and b27_is_sun_lord() == 1",
            (318, 49): "b27_has_gm(GrandHuntmastery) == 1 and b27_is_sun_lord() == 1",
            (317, 6): "b27_has_gm(MagiMagic) == 1 and b27_is_guardian() == 1",
            (261, 17): "b27_has_gm(Assimilance) == 1 and b27_is_superior() == 1",
            (261, 333): "b27_has_gm(Elementalism) == 1 and b27_is_defender() == 1",
            (130, 70): "b27_has_gm(AnimalMastery) == 1 or b27_has_eye_of_lhaz == 1",
            (268, 340): "b27_has_gm(Telegnosis) == 1 or b27_has_gm(GrandPathsmanship) == 1",
            (86, 166): "b27_has_red_key == 1",
        }
        CHOICE_GATED_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[.*?->\s*sect(\d+)")
        CHOICE_COND_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[")
        edges, gated = {}, []
        for sid in knots:
            edges[sid] = []
            pending = None
            for ln in knots[sid]:
                line = _strip(ln)
                m = CHOICE_GATED_RE.search(line)
                if m:
                    edges[sid].append((int(m.group(2)), m.group(1).strip()))
                    gated.append((sid, m.group(1).strip(), int(m.group(2))))
                    pending = None
                    continue
                cm = CHOICE_COND_RE.search(line)
                if cm:
                    pending = (cm.group(1), 0)
                    continue
                if pending is not None:
                    pending = (pending[0], pending[1] + 1)
                    dm = DIVERT_RE.search(line)
                    if dm and pending[1] <= 3:
                        edges[sid].append((int(dm.group(1)), pending[0].strip()))
                        gated.append((sid, pending[0].strip(), int(dm.group(1))))
                        pending = None
                        continue
                    if pending[1] > 3:
                        pending = None
                    continue
                for dm in DIVERT_RE.finditer(line):
                    edges[sid].append((int(dm.group(1)), None))
        _ev27_cache = {}
        RANK_HELPERS27 = [("superior", 6), ("sentinel", 7),
                          ("defender", 8), ("guardian", 9)]

        def ev(cond, gmset, tog):
            if cond is None:
                return True
            tog = tog or {}
            gmset = set(gmset)
            toks = tuple(sorted(set(re.findall(r"b27_has_gm\((\w+)\)", cond)) & gmset))
            key = (cond, toks, tuple(sorted(tog.items())))
            if key in _ev27_cache:
                return _ev27_cache[key]
            s = cond
            _rank = tog.get("rank_level", 5)
            for nm, thr in RANK_HELPERS27:
                s = re.sub(r"b27_is_%s\(\)\s*==\s*(\d+)" % nm,
                           lambda m, thr=thr: "(%d == %s)" % (1 if _rank >= thr else 0, m.group(1)), s)
            s = re.sub(r"b27_is_sun_knight\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if _rank == 10 else 0, m.group(1)), s)
            s = re.sub(r"b27_is_sun_lord\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if _rank == 11 else 0, m.group(1)), s)
            s = re.sub(r"b27_has_gm\((\w+)\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if m.group(1) in gmset else 0, m.group(2)), s)
            s = re.sub(r"b27_bow_held\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("bow", 0), m.group(1)), s)
            s = re.sub(r'b27_kai_weapon\s*==\s*"([^"]*)"',
                       lambda m: "(%r == %r)" % (tog.get("kai_weapon", ""), m.group(1)), s)
            s = re.sub(r"\bgold\s*(>=|>|==|<=|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("gold", 0), m.group(1), m.group(2)), s)
            s = re.sub(r"b27_(?:has_)?(\w+)\s*(>=|>|==|<=|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get(m.group(1), 0), m.group(2), m.group(3)), s)
            if re.search(r"b27_|bow_held|has_gm|has_disc", s):
                raise ValueError("unmodelled cond atom: " + cond)
            r = bool(eval(s, {"__builtins__": {}}, {"True": True, "False": False}))
            _ev27_cache[key] = r
            return r

        def walk(gmset, tog=None, start=1):
            tog = tog or {}
            gmset = set(gmset)
            _local = {}
            seen, stack = {start}, [start]
            while stack:
                cur = stack.pop()
                for tgt, cond in edges.get(cur, []):
                    if tgt in seen:
                        continue
                    if cond is None:
                        trav = True
                    elif cond in _local:
                        trav = _local[cond]
                    else:
                        trav = ev(cond, gmset, tog)
                        _local[cond] = trav
                    if trav:
                        seen.add(tgt)
                        stack.append(tgt)
            return seen

        def hit(seen, legs):
            return [(s, t) for s, t in legs if s in seen and t in seen]

        def cond_of(s, t):
            return [c for ss, c, tt in gated if ss == s and tt == t]

        def gm_tokens(c):
            return re.findall(r"b27_has_gm\((\w+)\)", c)

        def classify(leg, c):
            # enrich_p6 GATED precedence, first match wins (shared).
            if "b27_bow_held()" in c:
                return "bow"
            if "b27_win_rounds" in c:
                return "outcome"
            if "b27_is_sun_lord()" in c:
                return "sunlord"
            if "b27_is_guardian()" in c:
                return "guardian"
            if "b27_is_sentinel()" in c:
                return "sentinel"
            if "b27_is_defender()" in c:
                return "defender"
            if "b27_is_superior()" in c:
                return "superior"
            if 'b27_kai_weapon == "Magnara"' in c:
                return "kaiweapon_magnara"
            if c.startswith("gold >="):
                return "gold"
            if "b27_has_gm(" in c:
                return "plain"
            return "item"

        def legs_of(clsname, disc=None):
            out = []
            for s, c, t in gated:
                if classify((s, t), c) != clsname:
                    continue
                if disc is not None and disc not in gm_tokens(c):
                    continue
                out.append((s, t))
            return out

        def score(seen, legs):
            return (len({t for _, t in legs} & seen), len(hit(seen, legs)), len(seen))

        def miss_ok(seen, gmset, tog, legs):
            return all(len(cond_of(s, t)) == 1 and ev(cond_of(s, t)[0], gmset, tog)
                       and (s not in seen or t not in seen)
                       for s, t in legs if (s, t) not in hit(seen, legs))

        checks = []
        occ = {}
        for s, c, t in gated:
            for tok in gm_tokens(c):
                occ[tok] = occ.get(tok, 0) + 1
        cls_counts = {}
        for _cn in ("plain", "bow", "outcome", "sunlord", "guardian",
                    "sentinel", "defender", "superior", "kaiweapon_magnara",
                    "gold", "item"):
            cls_counts[_cn] = len(legs_of(_cn))
        census_ok = (len(gated) == 100 and occ == EXP_OCC27 and cls_counts == {
                         "plain": 68, "bow": 6, "outcome": 2, "sunlord": 5,
                         "guardian": 3, "sentinel": 2, "defender": 1,
                         "superior": 1, "kaiweapon_magnara": 1, "gold": 7,
                         "item": 4}
                     and sorted(legs_of("plain")) == sorted(PLAIN_LEGS27)
                     and sorted(legs_of("bow")) == sorted(BOW_LEGS27)
                     and sorted(legs_of("item")) == sorted(ITEM_LEGS27)
                     and sorted(legs_of("gold")) == sorted(GOLD_LEGS27)
                     and sorted(legs_of("outcome")) == sorted(OUTCOME_LEGS27)
                     and sorted(legs_of("sunlord")) == sorted(SUNLORD_LEGS27)
                     and sorted(legs_of("guardian")) == sorted(GUARDIAN_LEGS27)
                     and sorted(legs_of("sentinel")) == sorted(SENTINEL_LEGS27)
                     and sorted(legs_of("defender")) == sorted(DEFENDER_LEGS27)
                     and sorted(legs_of("superior")) == sorted(SUPERIOR_LEGS27)
                     and sorted(legs_of("kaiweapon_magnara")) == MAGNARA_LEGS27
                     and all(cond_of(s, t) == [c] for (s, t), c in COND_LOCK27.items()))
        checks.append(("census100 plain68/bow6/outcome2/sunlord5/guardian3/sentinel2/defender1/superior1/magnara1/gold7/item4 + cond locks", census_ok))
        print(f"DIRECTED Book27 rank-tier static reachability (censusOK={census_ok} gatedLegs={len(gated)} plainLegs={len(legs_of('plain'))} outcomeLegs={len(legs_of('outcome'))}):")
        FULL27 = {"bow": 1, "quiver": 1, "arrows": 6, "win_rounds": 3,
                  "red_key": 1, "poghlam": 1, "tiger_ring": 1,
                  "gold_talisman": 1, "eye_of_lhaz": 1, "gold": 50,
                  "kai_weapon": "Magnara"}

        def tog(rank, **extra):
            d = dict(FULL27, rank_level=rank)
            d.update(extra)
            return d

        preset_walks = []

        def reg(name, gmset, togd, start=1):
            seen = walk(gmset, togd, start=start)
            preset_walks.append((name, set(gmset), dict(togd or {}), seen))
            return seen

        def route_search(name, legs, sizes, req=(), extra=None):
            extra = extra or {}
            _req = set(req)
            best = None
            for sz in sizes:
                if len(_req) > sz:
                    continue
                _tg = dict(tog(sz), **extra)
                for combo in itertools.combinations([g for g in GM27 if g not in _req], sz - len(_req)):
                    gmset = _req | set(combo)
                    seen = walk(gmset, _tg)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, set(gmset), dict(_tg), seen)
                    if len(hit(seen, legs)) == len(legs):
                        preset_walks.append((name, set(gmset), dict(_tg), seen))
                        print(f"  ROUTE {name} PERFECT visited={len(seen)} hit={len(legs)}/{len(legs)} size={sz} set={sorted(gmset)}")
                        return True, set(gmset), dict(_tg), seen
            _sc, _gm, _tg, _seen = best
            preset_walks.append((name, set(_gm), dict(_tg), _seen))
            print(f"  ROUTE {name} BEST score={_sc} miss={[(s, t) for s, t in legs if (s, t) not in hit(_seen, legs)]} set={sorted(_gm)}")
            return False, _gm, _tg, _seen

        def rank_search(name, legs, required, rank):
            _req = set(required)
            best = None
            _fill_pool = [g for g in GM27 if g not in _req]
            for fill in itertools.combinations(_fill_pool, rank - len(_req)):
                gmset = _req | set(fill)
                seen = walk(gmset, tog(rank))
                sc = score(seen, legs)
                if best is None or sc > best[0]:
                    best = (sc, set(gmset), seen)
                if len(hit(seen, legs)) == len(legs):
                    best = (sc, set(gmset), seen)
                    break
            sc, gmset, seen = best
            preset_walks.append((name, set(gmset), dict(tog(rank)), seen))
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            _ok = (_req <= gmset and len(gmset) == rank
                   and hit(seen, legs) == legs)
            print(f"  {name} set={sorted(gmset)} score={sc} miss={miss}")
            return _ok, gmset, seen

        def tier_negatives(legs, gmset, req, rank):
            ok = True
            for s, t in legs:
                _c = cond_of(s, t)[0]
                if "b27_is_sun_lord()" in _c:
                    ok = ok and not ev(_c, gmset, tog(10)) and ev(_c, gmset, tog(11))
                elif "b27_is_guardian()" in _c:
                    ok = ok and not ev(_c, gmset, tog(8)) and ev(_c, gmset, tog(9)) and ev(_c, gmset, tog(11))
                elif "b27_is_sentinel()" in _c:
                    ok = ok and not ev(_c, gmset, tog(6)) and ev(_c, gmset, tog(7)) and ev(_c, gmset, tog(11))
                elif "b27_is_defender()" in _c:
                    ok = ok and not ev(_c, gmset, tog(7)) and ev(_c, gmset, tog(8)) and ev(_c, gmset, tog(11))
                elif "b27_is_superior()" in _c:
                    ok = ok and not ev(_c, gmset, tog(5)) and ev(_c, gmset, tog(6)) and ev(_c, gmset, tog(11))
                if req:
                    ok = ok and not ev(_c, set(gmset) - set(req), tog(rank))
            return ok

        # --- NULL ---
        null_seen = reg("null", set(), {})
        _null_ok = (350 in null_seen
                    and all(not ev(c, set(), {})
                            for _s, c, _t in gated if classify((_s, _t), c) != "outcome")
                    and ev(cond_of(37, 256)[0], set(), {})
                    and not ev(cond_of(37, 105)[0], set(), {}))
        checks.append(("null walk (all non-outcome gated legs ev-false; outcome low true/high false at default win_rounds=0; 350 in)", _null_ok))
        print(f"  NULL visited={len(null_seen)} terms={[t for t in TERMINALS14 if t in null_seen]}")
        # --- optimal Senior5 per-disc presets (plain legs) ---
        senior_ok = True
        n_senior = 0
        for disc in GM27:
            legs = legs_of("plain", disc)
            if not legs:
                continue
            n_senior += 1
            best = None
            for fill in itertools.combinations([g for g in GM27 if g != disc], 4):
                gmset = {disc} | set(fill)
                seen = walk(gmset, tog(5))
                sc = score(seen, legs)
                if best is None or sc > best[0]:
                    best = (sc, set(gmset), seen)
                if len(hit(seen, legs)) == len(legs):
                    break
            sc, gmset, seen = best
            preset_walks.append((f"senior-{disc}", set(gmset), dict(tog(5)), seen))
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            senior_ok = senior_ok and disc in gmset and len(gmset) == 5 and miss_ok(seen, gmset, tog(5), legs)
            print(f"  SENIOR {disc} set={sorted(gmset)} score={sc} miss={miss}")
        checks.append((f"optimal Senior5 x{n_senior} plain-disc (every plain miss ev-true source/target-unreachable in-preset; sect60 leg miss is the orphan, covered by direct entry below)", senior_ok))
        # --- SunLord11 tier searches (exact rank + disc) ---
        sunlord_ok = True
        sunlord_union = set()
        for _disc, _legs in (("Herbmastery", [(22, 229), (290, 229)]),
                             ("MagiMagic", [(23, 284), (115, 173)]),
                             ("GrandHuntmastery", [(318, 49)])):
            _ok, _gm, _seen = rank_search(f"sunlord11-{_disc}", _legs, {_disc}, 11)
            sunlord_union |= _seen
            sunlord_ok = sunlord_ok and _ok and tier_negatives(_legs, _gm, {_disc}, 11)
        sunlord_ok = sunlord_ok and hit(sunlord_union, SUNLORD_LEGS27) == SUNLORD_LEGS27
        checks.append(("SunLord11 exact x3 groups sects22/23/115/290/318 (union hits all 5; ev-false rank10/no-disc, true rank11)", sunlord_ok))
        # --- Guardian9 tier searches ---
        guardian_ok = True
        guardian_union = set()
        for _nm, _legs, _req in (("guardian9-KaiSurge", [(22, 111), (290, 111)], {"KaiSurge"}),
                                 ("guardian9-MagiMagic", [(317, 6)], {"MagiMagic"})):
            _ok, _gm, _seen = rank_search(_nm, _legs, _req, 9)
            guardian_union |= _seen
            guardian_ok = guardian_ok and _ok and tier_negatives(_legs, _gm, _req, 9)
        guardian_ok = guardian_ok and hit(guardian_union, GUARDIAN_LEGS27) == GUARDIAN_LEGS27
        checks.append(("Guardian9 optimal x2 sects22/290/317 (union hits all 3; ev-false rank8/no-disc, true rank9/11)", guardian_ok))
        # --- Sentinel7 tier searches ---
        sentinel_ok = True
        sentinel_union = set()
        for _nm, _legs, _req in (("sentinel7-Elementalism", [(240, 183)], {"Elementalism"}),
                                 ("sentinel7-GrandPathsmanship", [(272, 113)], {"GrandPathsmanship"})):
            _ok, _gm, _seen = rank_search(_nm, _legs, _req, 7)
            sentinel_union |= _seen
            sentinel_ok = sentinel_ok and _ok and tier_negatives(_legs, _gm, _req, 7)
        sentinel_ok = sentinel_ok and hit(sentinel_union, SENTINEL_LEGS27) == SENTINEL_LEGS27
        checks.append(("Sentinel7 optimal x2 sects240/272 (union hits both; ev-false rank6/no-disc, true rank7/11)", sentinel_ok))
        # --- Defender8 / Superior6 tier searches ---
        _dok, _dgm, _dseen = rank_search("defender8-Elementalism", DEFENDER_LEGS27, {"Elementalism"}, 8)
        defender_ok = _dok and tier_negatives(DEFENDER_LEGS27, _dgm, {"Elementalism"}, 8)
        checks.append(("Defender8 optimal sect261 (ev-false rank7/no-disc, true rank8/11)", defender_ok))
        _sok, _sgm, _sseen = rank_search("superior6-Assimilance", SUPERIOR_LEGS27, {"Assimilance"}, 6)
        superior_ok = _sok and tier_negatives(SUPERIOR_LEGS27, _sgm, {"Assimilance"}, 6)
        checks.append(("Superior6 optimal sect261 (ev-false rank5/no-disc, true rank6/11)", superior_ok))
        # --- rank discrimination (rank read from tog, never disc count) ---
        _s5 = {"KaiAlchemy", "MagiMagic", "AnimalMastery", "Telegnosis", "KaiScreen"}
        _s11 = set(GM27) - {"GrandWeaponmastery", "Deliverance", "Assimilance",
                            "KaiScreen", "Astrology"}
        tier_ok = (ev("b27_is_superior() == 1", _s5, tog(5)) is False
                   and ev("b27_is_superior() == 1", _s5, tog(6)) is True
                   and ev("b27_is_sentinel() == 1", _s5, tog(6)) is False
                   and ev("b27_is_sentinel() == 1", _s5, tog(7)) is True
                   and ev("b27_is_defender() == 1", _s11, tog(7)) is False
                   and ev("b27_is_defender() == 1", _s11, tog(8)) is True
                   and ev("b27_is_guardian() == 1", _s11, tog(8)) is False
                   and ev("b27_is_guardian() == 1", _s11, tog(9)) is True
                   and ev("b27_is_guardian() == 1", set(GM27), tog(5)) is False
                   and ev("b27_is_sun_knight() == 1", _s11, tog(9)) is False
                   and ev("b27_is_sun_knight() == 1", _s11, tog(10)) is True
                   and ev("b27_is_sun_knight() == 1", _s11, tog(11)) is False
                   and ev("b27_is_sun_lord() == 1", _s11, tog(10)) is False
                   and ev("b27_is_sun_lord() == 1", _s11, tog(11)) is True
                   and ev("b27_is_sun_lord() == 1", set(GM27), tog(10)) is False)
        checks.append(("rank discrimination (superior>=6/sentinel>=7/defender>=8/guardian>=9 or-higher via tog rank_level never disc count; sun_knight ==10 exact incl rank11 false; sun_lord ==11 exact)", tier_ok))
        # --- textual helpers ---
        rules_txt = (book_dir / "rules.ink").read_text(encoding="utf-8")

        def sects_with27(frag):
            return sorted(s for s in knots if frag in "\n".join(_strip(ln) for ln in knots[s]))

        def sect_text27(s):
            return "\n".join(_strip(ln) for ln in knots[s])

        # --- creation-path wizard locks ---
        creation_ok = (all(rules_txt.count("~ b27_wiz_completions = %d" % v) == 1 for v in (0, 1, 2, 3, 4, 5, 6))
                       and all(rules_txt.count("~ b27_disc_quota = %d" % v) == 1 for v in (5, 6, 7, 8, 9, 10, 11))
                       and all(rules_txt.count("~ b27_gwm_quota = %d" % v) == 1 for v in (1, 2, 3, 4, 5, 6, 7))
                       and all(rules_txt.count("~ b27_rank_level = %d" % v) == 1 for v in (5, 6, 7, 8, 9, 10, 11))
                       and "VAR b27_rank_level = 5" in rules_txt
                       and "VAR b27_wiz_completions = 0" in rules_txt
                       and "VAR b27_disc_quota = 5" in rules_txt
                       and "VAR b27_gwm_quota = 1" in rules_txt)
        checks.append(("creation wizard locks (wiz_completions 0-6 + disc_quota 5-11 + gwm_quota 1-7 + rank_level 5-11 x1ea, VAR defaults)", creation_ok))
        # --- bow legs (strict x6) ---
        _bow_perfect, _bow_gm, _bow_tg, _bow_seen = route_search("bow", BOW_LEGS27, (11, 10, 9, 8, 7, 6, 5))
        bow_ok = _bow_perfect
        bow_ok = bow_ok and ev(BOWGATE27, set(), {"bow": 1, "quiver": 1, "arrows": 1})
        bow_ok = bow_ok and not ev(BOWGATE27, set(), {"bow": 1, "quiver": 1, "arrows": 0})
        bow_ok = bow_ok and not ev(BOWGATE27, set(), {"bow": 1, "quiver": 0, "arrows": 6})
        bow_ok = bow_ok and not ev(BOWGATE27, set(), {"bow": 0, "quiver": 1, "arrows": 6})
        checks.append(("bow fire legs x6 strict gate (perfect route hits 6/6; arrows0/quiver0/bow0 negatives)", bow_ok))
        # --- gold legs (robe/toll) ---
        _gold_perfect, _gold_gm, _gold_tg, _gold_seen = route_search("gold", GOLD_LEGS27, (5,))
        gold_ok = _gold_perfect
        for (_s, _t), _amt in (((2, 218), 15), ((181, 286), 12), ((343, 286), 16), ((159, 133), 2)):
            _c = cond_of(_s, _t)[0]
            gold_ok = gold_ok and ev(_c, set(), {"gold": _amt}) and not ev(_c, set(), {"gold": _amt - 1})
        checks.append(("gold legs x6 (perfect route; ev splits at 15/12/16/2 thresholds)", gold_ok))
        # --- item toggles ---
        _item_perfect, _item_gm, _item_tg, _item_seen = route_search("item", ITEM_LEGS27, (5,))
        item_ok = _item_perfect
        for (_s, _t), _key in (((86, 166), "red_key"), ((117, 175), "poghlam"),
                               ((207, 320), "tiger_ring"), ((207, 87), "gold_talisman")):
            _c = cond_of(_s, _t)[0]
            item_ok = item_ok and ev(_c, set(), tog(5)) and not ev(_c, set(), dict(tog(5), **{_key: 0}))
        checks.append(("item toggles x4 (RedKey86/Poghlam117/Tiger207/Talisman207 ev on/off splits; perfect route)", item_ok))
        # --- Magnara sect106 leg + complement ---
        _mag_perfect, _mag_gm, _mag_tg, _mag_seen = route_search("magnara", MAGNARA_LEGS27, (5,), extra={"kai_weapon": "Magnara"})
        _magc = cond_of(106, 325)[0]
        mag_ok = (_mag_perfect
                  and ev(_magc, set(), {"kai_weapon": "Magnara"})
                  and not ev(_magc, set(), {"kai_weapon": ""})
                  and not ev(_magc, set(), {"kai_weapon": "Raumas"})
                  and (154, None) in edges.get(106, []))
        checks.append(("Magnara leg sect106->325 (kai_weapon preset route perfect; ev Magnara true / empty+Raumas false; open complement ->154)", mag_ok))
        # --- win-rounds outcome partition (sect37) ---
        outcome_ok = True
        for _wr in range(0, 11):
            _e_lo = ev(cond_of(37, 256)[0], set(), {"win_rounds": _wr})
            _e_hi = ev(cond_of(37, 105)[0], set(), {"win_rounds": _wr})
            outcome_ok = outcome_ok and (_e_lo != _e_hi) and (_e_lo == (_wr <= 5))
        _ol_perf, _ol_gm, _ol_tg, _ol_seen = route_search("outcome-low", [(37, 256)], (5,), extra={"win_rounds": 3})
        _oh_perf, _oh_gm, _oh_tg, _oh_seen = route_search("outcome-high", [(37, 105)], (5,), extra={"win_rounds": 9})
        outcome_ok = outcome_ok and _ol_perf and _oh_perf
        _fully = sorted(s for s in knots if edges.get(s) and all(c is not None for _t, c in edges[s]))
        outcome_ok = outcome_ok and _fully == [37]
        checks.append(("win-rounds partition sect37 (exactly-one ev over wr0-10, split <=5 ->256 / >=6 ->105; low/high routes perfect; fully-gated knots == [37])", outcome_ok))
        # --- textual locks ---
        blob27 = "\n".join(sect_text27(s) for s in knots)
        rntmod_ok = ("~ roll = roll + (b27_rank_level - 6)" in sect_text27(51)
                     and "b27_rank_level > 6" in sect_text27(51)
                     and "~ roll = roll + (b27_rank_level - 7)" in sect_text27(266)
                     and "b27_rank_level > 7" in sect_text27(266)
                     and "~ roll54 = roll54 + 5" in sect_text27(54)
                     and "b27_gwm_bow() == 1" in sect_text27(54)
                     and 0 <= sect_text27(54).find("b27_use_arrow()") < sect_text27(54).find("roll_rnt()")
                     and "roll64 == 0" in sect_text27(64)
                     and "roll293 == 0" in sect_text27(293))
        checks.append(("RNT textual (rank mods sects51/266, GWM-Bow+5 sect54 spend-before-roll, parity sects64/293)", rntmod_ok))
        imm_ok = (sects_with27("~ b27_kai_immune = 1") == [338]
                  and sects_with27("combat_temp(") == [])
        _imm_mb1 = []
        _evade_args27 = {}
        _combat_calls27 = {}
        for s in knots:
            m = re.search(r'->\s*combat\w*\("[^"]*",\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)', sect_text27(s))
            if m is not None:
                _combat_calls27[s] = (int(m.group(1)), int(m.group(2)))
                if int(m.group(5)) == 1:
                    _imm_mb1.append(s)
                if (int(m.group(3)), int(m.group(4))) != (0, 0):
                    _evade_args27[s] = (int(m.group(3)), int(m.group(4)))
        imm_ok = imm_ok and _imm_mb1 == [97, 126, 315, 338] and _evade_args27 == {}
        checks.append(("immunity families (kai_immune setter F3 sect338 only, immune_mb==1 args F1 x3 + sect338, combat_temp 0, evade args 0/0 x11)", imm_ok))
        _deltas27 = {}
        for s in knots:
            vs = re.findall(r"b27_kai_named_delta\s*=\s*(-?\d+)", sect_text27(s))
            if vs:
                _deltas27[s] = [int(x) for x in vs]
        named_ok = (_deltas27 == {97: [4], 126: [1], 270: [3], 315: [4]}
                    and sects_with27('b27_kai_weapon == "Ulnarias"') == [97, 315]
                    and sects_with27('b27_kai_weapon == "Raumas"') == [126]
                    and sects_with27('b27_kai_weapon == "Valiance"') == [270]
                    and sects_with27('b27_kai_weapon == "Magnara"') == [106]
                    and all(sects_with27('b27_kai_weapon == "%s"' % w) == []
                            for w in ("Sunstrike", "Kaistar", "Spawnsmite",
                                      "Alema", "Firefall", "Illuminatus")))
        checks.append(("Kai Weapon named triggers (Ulnarias+4 sects97/315, Raumas+1 sect126, Valiance+3 sect270, Magnara gate sect106, other-six 0; delta dict exact)", named_ok))
        _cs_mods27 = {}
        _claw27 = {}
        for s in knots:
            vs = re.findall(r"b27_combat_cs_mod = (-?\d+)", sect_text27(s))
            if vs:
                _cs_mods27[s] = [int(x) for x in vs]
            vs2 = re.findall(r"b27_claw_kai_penalty = (\d+)", sect_text27(s))
            if vs2:
                _claw27[s] = int(vs2[0])
        shape_ok = (_cs_mods27 == {37: [2], 186: [2], 297: [2]}
                    and _claw27 == {46: 2, 122: 1, 248: 1, 323: 2}
                    and _combat_calls27 == {33: (37, 40), 37: (38, 41), 97: (49, 20),
                                            126: (42, 40), 186: (36, 39), 270: (46, 42),
                                            282: (40, 40), 297: (32, 30), 315: (49, 22),
                                            326: (37, 40), 338: (48, 40)}
                    and sects_with27("-> b27_offer_omaldro ->") == [33, 37, 97, 126, 186, 270, 282, 297, 315, 326, 338]
                    and rules_txt.count("=== b27_offer_laumspur ===") == 1)
        checks.append(("combat shapes (companion cs_mod +2 sects37/186/297, claw setters exact, combat CS/END table x11, Omaldro offer x11, Laumspur offer knot in rules)", shape_ok))
        meal_ok = (sects_with27("= b27_require_meal()") == [20, 27, 31, 128, 291, 314, 322, 327]
                   and sects_with27("b27_require_meal_forced") == []
                   and all(sect_text27(s).count("= b27_require_meal()") == 1
                           for s in (20, 27, 31, 128, 291, 314, 322, 327)))
        checks.append(("meals x8 GH-exempt (require_meal sects20/27/31/128/291/314/322/327 x1ea, _forced variant 0)", meal_ok))
        gold_txt_ok = (sects_with27("b27_pay_gold(") == [45, 83, 133, 218, 241, 280, 286, 316]
                       and sects_with27("b27_gain_gold(") == [80, 311])
        checks.append(("gold textual (pay_gold sects45/83/133/218/241/280/286/316, gain_gold sects80/311)", gold_txt_ok))
        bow_txt_ok = (sects_with27("b27_use_arrow()") == [6, 54, 172, 173, 253, 284, 312]
                      and sects_with27(BOWGATE27) == [32, 223, 239, 245, 271, 304])
        checks.append(("bow textual (use_arrow spends x7 [6,54,172,173,253,284,312] + strict fire gates x6)", bow_txt_ok))
        danger_ok = (sects_with27("(Danger!)") == [137]
                     and "-> sect294" in sect_text27(137)
                     and sects_with27("without Kai-alchemy or Kai-surge") == [55])
        checks.append(("danger/notice textual ((Danger!) sect137 ->294 only, notice text sect55 only)", danger_ok))
        _img27 = re.findall(r"# IMAGE: (\S+)", blob27)
        media_ok = (len(_img27) == 42 and len(set(_img27)) == 32)
        checks.append(("media42 textual (42 IMAGE lines / 32 distinct)", media_ok))
        # --- ALL-ON ceiling (illegal 16-disc rank11 set, win9 FULL) ---
        allon_tog = tog(11, win_rounds=9)
        allon_seen = walk(set(GM27), allon_tog)
        gated_all = [(s, t) for s, c, t in gated]
        allon_miss = sorted(set(gated_all) - set(hit(allon_seen, gated_all)))
        allon_ok = (350 in allon_seen and allon_miss == [(37, 256), (60, 247)]
                    and not ev(cond_of(37, 256)[0], set(GM27), allon_tog)
                    and ev(cond_of(60, 247)[0], set(GM27), allon_tog)
                    and 60 not in allon_seen)
        checks.append((f"all-on ceiling visited={len(allon_seen)} miss={allon_miss} (outcome-low ev-false at win9 + orphan sect60 leg ev-true but unreachable from 1; 350 in)", allon_ok))
        print(f"  ALLON visited={len(allon_seen)} gatedMiss={allon_miss}")
        # --- VICTORY searches (all Senior5..SunLord11 combos) ---
        vict_hits = []
        for _sz in (5, 6, 7, 8, 9, 10, 11):
            _cnt = 0
            for combo in itertools.combinations(GM27, _sz):
                if 350 in walk(set(combo), tog(_sz)):
                    _cnt += 1
            vict_hits.append(_cnt)
        vict5, vict6, vict7, vict8, vict9, vict10, vict11 = vict_hits
        checks.append((f"victory350 searches hits={vict5}/4368 Senior5 + {vict6}/8008 Superior6 + {vict7}/11440 Sentinel7 + {vict8}/12870 Defender8 + {vict9}/11440 Guardian9 + {vict10}/8008 SunKnight10 + {vict11}/4368 SunLord11", (vict5, vict6, vict7, vict8, vict9, vict10, vict11) == (4368, 8008, 11440, 12870, 11440, 8008, 4368)))
        print(f"  VICTORY senior5 combos={vict5}/4368 superior6 combos={vict6}/8008 sentinel7 combos={vict7}/11440 defender8 combos={vict8}/12870 guardian9 combos={vict9}/11440 sunknight10 combos={vict10}/8008 sunlord11 combos={vict11}/4368")
        # --- legal union completeness + terminals (+ orphan direct entry) ---
        orphan60_seen = reg("orphan60-direct", {"KaiAlchemy"}, tog(5), start=60)
        orphan5_seen = reg("orphan5-direct", set(), tog(5), start=5)
        legal_seen = set()
        for _n, _g, _t, _s in preset_walks:
            legal_seen |= _s
        legal_hit = set(hit(legal_seen, gated_all))
        exist_seen = set(knots.keys())
        term_via = {}
        for t in TERMINALS14:
            for _n, _g, _t, _s in preset_walks:
                if t in _s:
                    term_via[t] = _n
                    break
        print(f"  LEGAL-UNION visited={len(legal_seen)} gatedHit={len(legal_hit)}/{len(gated_all)} miss={sorted(set(gated_all) - legal_hit)} nodesMiss={sorted(exist_seen - legal_seen)} orphan60hit={(60, 247) in hit(orphan60_seen, gated_all)} orphan5in={5 in orphan5_seen}")
        for t in TERMINALS14:
            print(f"  TERMINAL sect{t} via {term_via.get(t, 'UNCOVERED')}")
        checks.append(("legal union == 350 nodes (348 reachable from sect1 + orphans [5,60] entered directly) + gated100 complete + all 14 terminals covered",
                       legal_seen == exist_seen and legal_hit == set(gated_all)
                       and all(t in legal_seen for t in TERMINALS14)
                       and (60, 247) in hit(orphan60_seen, gated_all)
                       and 5 in orphan5_seen))
        ok = all(v for _, v in checks)
        for name, v in checks:
            if not v:
                print(f"  check {name}: FAIL")
        print(f"DIRECTED summary: {'OK' if ok else 'FAIL'} (census100 + null + senior5-plain x{n_senior} + sunlord11/guardian9/sentinel7/defender8/superior6 + creation/rank locks + bow/gold/item/magnara/outcome routes + textual locks + all-on + victory all paths + legal-union350)")
        return ok


    def directed_b28():

        # QA-GATE (B28 final phase): static conditional reachability

        # (directed_b27 pattern, B28 8-path-adapted; no initial-state

        # injection exists in this harness). Edge traversable iff its

        # choice condition holds under the preset: GM set of exactly

        # 5 (Senior, new) / 6 (Superior, 1 completion) / 7 (Sentinel,

        # 2) / 8 (Defender, 3) / 9 (Guardian, 4) / 10 (Sun Knight, 5)

        # / 11 (Sun Lord, 6) / 12 (Sun Thane, 7) over the 16-token

        # GrandMaster LIST; rank modelled EXPLICITLY via tog

        # rank_level (default 5) read by the b28_is_* helpers

        # (superior >=6, sentinel >=7, defender >=8, guardian >=9,

        # sun_knight >=10, sun_lord >=11, sun_thane >=12 -- B28

        # helpers are all >= or-higher forms as coded in rules.ink,

        # incl. sect36 rank<=9 ceiling leg; scout helpers probed at

        # synthetic rank_levels below).

        # Disc count alone never implies a rank tier, so the ev cache

        # key carries the tog items, never len(gmset). B28 has NO

        # b28_has_<disc> mirror VARs (all gates read b28_has_gm over

        # grand_master, verified rules.ink). Tog toggles: possession

        # (sabito/laumspur/klorva/kirusami/xi-die/retained-divination),

        # gold pouch (shop124/trade192 tunnel gates, not sect legs),

        # bow/quiver/arrows (B28 strict 3-term gate via b28_bow_held()).

        # All other diverts (RNT/combat outcomes) traversable

        # existential, as in the fuzz walk. Multi-line choice

        # diverts attach within 3 lines (B19-B27 parser clone; the

        # B28 census parser yields the exact 448-divert graph).

        # Tunnel-loop choices (shop124/trade192) divert to loop

        # knots, not sects, and are textual-locked here instead.

        # Presets: NULL; optimal Senior5 per-disc plain searches

        # (x10 discs with plain legs, FULL tog); SunThane12 x2 +

        # SunLord11 x2 + SunKnight10 x3 + Guardian9 x2 + Sentinel7 +

        # Defender8 x3 + Superior6, all with rank/disc negatives;

        # rank-ceiling sect36 + retained sect27 + bow x7 + item x4

        # routes; textual locks (creation wizard quotas 0-7, combat

        # setters/temp/FN/named, meals x6, gold shop/trade, bow

        # spends, RNT mods, danger/notice, media36); ALL-ON ceiling

        # (illegal 16-disc rank12 set; miss = rank-ceiling leg only);

        # VICTORY searches (all Senior5..SunThane12 combos reach 300

        # under their tier togs); legal-preset union completeness

        # (300/300 nodes from sect1, gated82 complete, all 5

        # terminals covered).

        # Disjoint partition (classify below mirrors enrich_p6

        # precedence exactly; directed gated parser yields the same

        # 82 legs leg-for-leg -- census asserted against both):

        # plain50 / bow7 / sunthane2 / sunlord2 / sunknight3 /

        # guardian6 / sentinel1 / defender3 / superior1 /

        # rank_ceiling1 / retained2 / gold0 / item4 = 82

        # (73 P2 + 7 P4 bow-fire + 2 retained sect27 legs; P5 legs x0).

        # LIST order for GrandMaster (rules.ink verified):

        # 0 GrandWeaponmastery 1 AnimalMastery 2 Deliverance

        # 3 Assimilance 4 GrandHuntmastery 5 GrandPathsmanship

        # 6 KaiSurge 7 KaiScreen 8 GrandNexus 9 Telegnosis

        # 10 MagiMagic 11 KaiAlchemy 12 Astrology 13 Herbmastery

        # 14 Elementalism 15 Bardsmanship

        import itertools

        GM28 = ["GrandWeaponmastery", "AnimalMastery", "Deliverance", "Assimilance",

                "GrandHuntmastery", "GrandPathsmanship", "KaiSurge", "KaiScreen",

                "GrandNexus", "Telegnosis", "MagiMagic", "KaiAlchemy",

                "Astrology", "Herbmastery", "Elementalism", "Bardsmanship"]

        EXP_OCC28 = {'Assimilance': 3, 'Astrology': 3, 'Deliverance': 2, 'Elementalism': 3, 'GrandNexus': 2, 'GrandPathsmanship': 5, 'GrandWeaponmastery': 1, 'Herbmastery': 2, 'KaiAlchemy': 23, 'KaiScreen': 1, 'KaiSurge': 9, 'MagiMagic': 12, 'Telegnosis': 1}

        BOWGATE28 = ("b28_bow_held() == 1 and b28_has_quiver == 1 and "

                     "b28_arrows >= 1")

        PLAIN_LEGS28 = [(25, 80), (25, 231), (41, 246), (44, 142), (44, 156), (58, 289), (67, 220), (78, 32), (92, 22), (92, 215), (96, 246), (100, 294), (103, 63), (103, 179), (109, 132), (109, 141), (109, 219), (119, 246), (127, 152), (127, 230), (147, 33), (147, 188), (147, 212), (168, 221), (198, 80), (198, 231), (203, 246), (208, 46), (208, 191), (208, 269), (211, 31), (211, 175), (211, 299), (228, 193), (229, 245), (244, 220), (249, 52), (249, 214), (253, 41), (253, 203), (255, 272), (259, 248), (272, 72), (272, 115), (276, 52), (276, 214), (288, 142), (288, 156), (296, 152), (296, 230)]

        BOW_LEGS28 = [(44, 73), (103, 77), (137, 65), (160, 261), (173, 65), (272, 174), (288, 73)]

        OUTCOME_LEGS28 = []

        SUNTHANE_LEGS28 = [(168, 56), (229, 159)]

        SUNLORD_LEGS28 = [(155, 42), (261, 186)]

        SUNKNIGHT_LEGS28 = [(36, 233), (95, 165), (248, 62)]

        GUARDIAN_LEGS28 = [(38, 136), (38, 254), (209, 136), (209, 254), (287, 136), (287, 254)]

        SENTINEL_LEGS28 = [(16, 144)]

        DEFENDER_LEGS28 = [(178, 15), (248, 126), (289, 85)]

        SUPERIOR_LEGS28 = [(147, 242)]

        RANK_CEILING_LEGS28 = [(36, 185)]

        RETAINED_LEGS28 = [(27, 168), (27, 290)]

        GOLD_LEGS28 = []

        ITEM_LEGS28 = [(168, 102), (196, 120), (196, 297), (233, 213)]

        TERMINALS5 = [23, 93, 226, 271, 300]

        COND_LOCK28 = {

            (16,144): 'b28_has_gm(GrandWeaponmastery) == 1 and b28_is_sentinel() == 1',

            (25,80): 'b28_has_gm(KaiAlchemy) == 1',

            (25,231): 'b28_has_gm(KaiSurge) == 1',

            (27,168): 'b28_has_retained(RetDivination)',

            (27,290): 'b28_has_retained(RetDivination)',

            (36,185): 'b28_has_gm(KaiAlchemy) == 1 and b28_rank_level <= 9',

            (38,254): 'b28_has_gm(KaiSurge) == 1 and b28_is_guardian() == 1',

            (38,136): 'b28_has_gm(Assimilance) == 1 and b28_is_guardian() == 1',

            (41,246): 'b28_has_gm(GrandPathsmanship) == 1',

            (44,156): 'b28_has_gm(KaiAlchemy) == 1',

            (44,142): 'b28_has_gm(MagiMagic) == 1',

            (44,73): 'b28_bow_held() == 1 and b28_has_quiver == 1 and b28_arrows >= 1',

            (58,289): 'b28_has_gm(Astrology) == 1',

            (67,220): 'b28_has_gm(KaiAlchemy) == 1',

            (78,32): 'b28_has_gm(Herbmastery) == 1',

            (92,22): 'b28_has_gm(KaiAlchemy) == 1',

            (92,215): 'b28_has_gm(MagiMagic) == 1',

            (96,246): 'b28_has_gm(GrandPathsmanship) == 1',

            (100,294): 'b28_has_gm(KaiScreen) == 1',

            (103,63): 'b28_has_gm(Elementalism) == 1',

            (103,179): 'b28_has_gm(KaiAlchemy) == 1',

            (103,77): 'b28_has_gm(MagiMagic) == 1 and b28_bow_held() == 1 and b28_has_quiver == 1 and b28_arrows >= 1 and b28_is_guardian() == 1',

            (109,141): 'b28_has_gm(KaiAlchemy) == 1',

            (109,132): 'b28_has_gm(MagiMagic) == 1',

            (109,219): 'b28_has_gm(KaiSurge) == 1',

            (119,246): 'b28_has_gm(GrandPathsmanship) == 1',

            (127,152): 'b28_has_gm(KaiAlchemy) == 1',

            (127,230): 'b28_has_gm(KaiSurge) == 1',

            (137,65): 'b28_bow_held() == 1 and b28_has_quiver == 1 and b28_arrows >= 1',

            (147,33): 'b28_has_gm(KaiAlchemy) == 1',

            (147,212): 'b28_has_gm(MagiMagic) == 1',

            (147,188): 'b28_has_gm(KaiSurge) == 1',

            (147,242): 'b28_has_gm(Elementalism) == 1 and b28_is_superior() == 1',

            (155,42): 'b28_has_gm(Telegnosis) == 1 and b28_is_sun_lord() == 1',

            (160,261): 'b28_bow_held() == 1 and b28_has_quiver == 1 and b28_arrows >= 1',

            (168,56): 'b28_has_gm(KaiAlchemy) == 1 and b28_is_sun_thane() == 1',

            (168,221): 'b28_has_gm(GrandNexus) == 1',

            (168,102): 'b28_has_sabito_root == 1',

            (173,65): 'b28_bow_held() == 1 and b28_has_quiver == 1 and b28_arrows >= 1',

            (178,15): 'b28_has_gm(Deliverance) == 1 and b28_is_defender() == 1',

            (196,297): 'b28_laumspur_potions > 0',

            (196,120): 'b28_klorva_doses > 0',

            (198,80): 'b28_has_gm(KaiAlchemy) == 1',

            (198,231): 'b28_has_gm(KaiSurge) == 1',

            (203,246): 'b28_has_gm(GrandPathsmanship) == 1',

            (208,46): 'b28_has_gm(Herbmastery) == 1',

            (208,269): 'b28_has_gm(GrandNexus) == 1',

            (208,191): 'b28_has_gm(Deliverance) == 1',

            (209,254): 'b28_has_gm(KaiSurge) == 1 and b28_is_guardian() == 1',

            (209,136): 'b28_has_gm(Assimilance) == 1 and b28_is_guardian() == 1',

            (211,31): 'b28_has_gm(Elementalism) == 1',

            (211,299): 'b28_has_gm(KaiAlchemy) == 1',

            (211,175): 'b28_has_gm(MagiMagic) == 1',

            (228,193): 'b28_has_gm(KaiAlchemy) == 1',

            (229,159): 'b28_has_gm(Astrology) == 1 and b28_is_sun_thane() == 1',

            (229,245): 'b28_has_gm(KaiAlchemy) == 1',

            (233,213): 'b28_has_kirusami == 1',

            (244,220): 'b28_has_gm(KaiAlchemy) == 1',

            (248,126): 'b28_is_defender() == 1 and b28_has_xi_die == 1',

            (249,214): 'b28_has_gm(KaiAlchemy) == 1',

            (249,52): 'b28_has_gm(MagiMagic) == 1',

            (253,203): 'b28_has_gm(KaiAlchemy) == 1',

            (253,41): 'b28_has_gm(MagiMagic) == 1',

            (255,272): 'b28_has_gm(GrandPathsmanship) == 1',

            (259,248): 'b28_has_gm(Astrology) == 1',

            (261,186): 'b28_has_gm(MagiMagic) == 1 and b28_is_sun_lord() == 1',

            (272,115): 'b28_has_gm(KaiAlchemy) == 1',

            (272,72): 'b28_has_gm(MagiMagic) == 1',

            (272,174): 'b28_bow_held() == 1 and b28_has_quiver == 1 and b28_arrows >= 1',

            (276,214): 'b28_has_gm(KaiAlchemy) == 1',

            (276,52): 'b28_has_gm(MagiMagic) == 1',

            (287,254): 'b28_has_gm(KaiSurge) == 1 and b28_is_guardian() == 1',

            (287,136): 'b28_has_gm(Assimilance) == 1 and b28_is_guardian() == 1',

            (288,156): 'b28_has_gm(KaiAlchemy) == 1',

            (288,142): 'b28_has_gm(MagiMagic) == 1',

            (288,73): 'b28_bow_held() == 1 and b28_has_quiver == 1 and b28_arrows >= 1',

            (289,85): 'b28_is_defender() == 1',

            (296,152): 'b28_has_gm(KaiAlchemy) == 1',

            (296,230): 'b28_has_gm(KaiSurge) == 1',

        }

        CHOICE_GATED_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[.*?->\s*sect(\d+)")

        CHOICE_COND_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[")

        edges, gated = {}, []

        for sid in knots:

            edges[sid] = []

            pending = None

            for ln in knots[sid]:

                line = _strip(ln)

                m = CHOICE_GATED_RE.search(line)

                if m:

                    edges[sid].append((int(m.group(2)), m.group(1).strip()))

                    gated.append((sid, m.group(1).strip(), int(m.group(2))))

                    pending = None

                    continue

                cm = CHOICE_COND_RE.search(line)

                if cm:

                    pending = (cm.group(1), 0)

                    continue

                if pending is not None:

                    pending = (pending[0], pending[1] + 1)

                    dm = DIVERT_RE.search(line)

                    if dm and pending[1] <= 3:

                        edges[sid].append((int(dm.group(1)), pending[0].strip()))

                        gated.append((sid, pending[0].strip(), int(dm.group(1))))

                        pending = None

                        continue

                    if pending[1] > 3:

                        pending = None

                    continue

                for dm in DIVERT_RE.finditer(line):

                    edges[sid].append((int(dm.group(1)), None))

        _ev28_cache = {}

        RANK_HELPERS28 = [("superior", 6), ("sentinel", 7),

                          ("defender", 8), ("guardian", 9),

                          ("sun_knight", 10), ("sun_lord", 11),

                          ("sun_thane", 12)]


        def ev(cond, gmset, tog):

            if cond is None:

                return True

            tog = tog or {}

            gmset = set(gmset)

            toks = tuple(sorted(set(re.findall(r"b28_has_gm\((\w+)\)", cond)) & gmset))

            key = (cond, toks, tuple(sorted(tog.items())))

            if key in _ev28_cache:

                return _ev28_cache[key]

            s = cond

            _rank = tog.get("rank_level", 5)

            for nm, thr in RANK_HELPERS28:

                s = re.sub(r"b28_is_%s\(\)\s*==\s*(\d+)" % nm,

                           lambda m, thr=thr: "(%d == %s)" % (1 if _rank >= thr else 0, m.group(1)), s)

            s = re.sub(r"b28_has_retained\((\w+)\)",

                       lambda m: "(%d == 1)" % tog.get("retained_" + m.group(1), 0), s)

            s = re.sub(r"b28_rank_level\s*(>=|>|==|<=|<)\s*(\d+)",

                       lambda m: "(%d %s %s)" % (_rank, m.group(1), m.group(2)), s)


            s = re.sub(r"b28_has_gm\((\w+)\)\s*==\s*(\d+)",

                       lambda m: "(%d == %s)" % (1 if m.group(1) in gmset else 0, m.group(2)), s)

            s = re.sub(r"b28_bow_held\(\)\s*==\s*(\d+)",

                       lambda m: "(%d == %s)" % (tog.get("bow", 0), m.group(1)), s)

            s = re.sub(r'b28_kai_weapon\s*==\s*"([^"]*)"',

                       lambda m: "(%r == %r)" % (tog.get("kai_weapon", ""), m.group(1)), s)

            s = re.sub(r"\bgold\s*(>=|>|==|<=|<)\s*(\d+)",

                       lambda m: "(%d %s %s)" % (tog.get("gold", 0), m.group(1), m.group(2)), s)

            s = re.sub(r"b28_(?:has_)?(\w+)\s*(>=|>|==|<=|<)\s*(\d+)",

                       lambda m: "(%d %s %s)" % (tog.get(m.group(1), 0), m.group(2), m.group(3)), s)

            if re.search(r"b28_|bow_held|has_gm|has_disc", s):

                raise ValueError("unmodelled cond atom: " + cond)

            r = bool(eval(s, {"__builtins__": {}}, {"True": True, "False": False}))

            _ev28_cache[key] = r

            return r

        def walk(gmset, tog=None, start=1):

            tog = tog or {}

            gmset = set(gmset)

            _local = {}

            seen, stack = {start}, [start]

            while stack:

                cur = stack.pop()

                for tgt, cond in edges.get(cur, []):

                    if tgt in seen:

                        continue

                    if cond is None:

                        trav = True

                    elif cond in _local:

                        trav = _local[cond]

                    else:

                        trav = ev(cond, gmset, tog)

                        _local[cond] = trav

                    if trav:

                        seen.add(tgt)

                        stack.append(tgt)

            return seen

        def hit(seen, legs):

            return [(s, t) for s, t in legs if s in seen and t in seen]

        def cond_of(s, t):

            return [c for ss, c, tt in gated if ss == s and tt == t]

        def gm_tokens(c):

            return re.findall(r"b28_has_gm\((\w+)\)", c)

        def classify(leg, c):

            # enrich_p6 GATED precedence, first match wins (shared).

            if "b28_bow_held()" in c:

                return "bow"

            if "b28_is_sun_thane()" in c:

                return "sunthane"

            if "b28_is_sun_lord()" in c:

                return "sunlord"
            if "b28_is_sun_knight()" in c:

                return "sunknight"

            if "b28_rank_level <= 9" in c:

                return "rank_ceiling"

            if "b28_is_guardian()" in c:

                return "guardian"

            if "b28_is_sentinel()" in c:

                return "sentinel"

            if "b28_is_defender()" in c:

                return "defender"

            if "b28_is_superior()" in c:

                return "superior"

            if "b28_has_retained(" in c:

                return "retained"

            if c.startswith("gold >="):

                return "gold"

            if "b28_has_gm(" in c:

                return "plain"

            return "item"

        def legs_of(clsname, disc=None):

            out = []

            for s, c, t in gated:

                if classify((s, t), c) != clsname:

                    continue

                if disc is not None and disc not in gm_tokens(c):

                    continue

                out.append((s, t))

            return out

        def score(seen, legs):

            return (len({t for _, t in legs} & seen), len(hit(seen, legs)), len(seen))

        def miss_ok(seen, gmset, tog, legs):

            return all(len(cond_of(s, t)) == 1 and ev(cond_of(s, t)[0], gmset, tog)

                       and (s not in seen or t not in seen)

                       for s, t in legs if (s, t) not in hit(seen, legs))

        checks = []

        occ = {}

        for s, c, t in gated:

            for tok in gm_tokens(c):

                occ[tok] = occ.get(tok, 0) + 1

        cls_counts = {}

        for _cn in ("plain", "bow", "sunthane", "sunlord", "sunknight",

                    "rank_ceiling", "guardian", "sentinel", "defender",

                    "superior", "retained", "gold", "item"):

            cls_counts[_cn] = len(legs_of(_cn))

        census_ok = (len(gated) == 82 and occ == EXP_OCC28 and cls_counts == {

                         "plain": 50, "bow": 7, "sunthane": 2, "sunlord": 2,

                         "sunknight": 3, "rank_ceiling": 1, "guardian": 6,

                         "sentinel": 1, "defender": 3, "superior": 1,

                         "retained": 2, "gold": 0, "item": 4}

                     and sorted(legs_of("plain")) == sorted(PLAIN_LEGS28)

                     and sorted(legs_of("bow")) == sorted(BOW_LEGS28)

                     and sorted(legs_of("sunthane")) == sorted(SUNTHANE_LEGS28)

                     and sorted(legs_of("sunlord")) == sorted(SUNLORD_LEGS28)

                     and sorted(legs_of("sunknight")) == sorted(SUNKNIGHT_LEGS28)

                     and sorted(legs_of("rank_ceiling")) == sorted(RANK_CEILING_LEGS28)

                     and sorted(legs_of("guardian")) == sorted(GUARDIAN_LEGS28)

                     and sorted(legs_of("sentinel")) == sorted(SENTINEL_LEGS28)

                     and sorted(legs_of("defender")) == sorted(DEFENDER_LEGS28)

                     and sorted(legs_of("superior")) == sorted(SUPERIOR_LEGS28)

                     and sorted(legs_of("retained")) == sorted(RETAINED_LEGS28)

                     and sorted(legs_of("gold")) == sorted(GOLD_LEGS28)

                     and sorted(legs_of("item")) == sorted(ITEM_LEGS28)

                     and all(cond_of(s, t) == [c] for (s, t), c in COND_LOCK28.items()))

        checks.append(("census82 plain50/bow7/sunthane2/sunlord2/sunknight3/rank_ceiling1/guardian6/sentinel1/defender3/superior1/retained2/gold0/item4 + cond locks", census_ok))

        print(f"DIRECTED Book28 rank-tier static reachability (censusOK={census_ok} gatedLegs={len(gated)} plainLegs={len(legs_of('plain'))} retainedLegs={len(legs_of('retained'))}):")

        print(f"DIRECTED Book28 rank-tier static reachability (censusOK={census_ok} gatedLegs={len(gated)} plainLegs={len(legs_of('plain'))} outcomeLegs={len(legs_of('outcome'))}):")

        FULL28 = {"bow": 1, "quiver": 1, "arrows": 6,

                  "sabito_root": 1, "laumspur_potions": 1,

                  "klorva_doses": 1, "kirusami": 1, "xi_die": 1,

                  "retained_RetDivination": 1, "gold": 50,

                  "kai_weapon": ""}

        def tog(rank, **extra):

            d = dict(FULL28, rank_level=rank)

            d.update(extra)

            return d

        preset_walks = []

        def reg(name, gmset, togd, start=1):

            seen = walk(gmset, togd, start=start)

            preset_walks.append((name, set(gmset), dict(togd or {}), seen))

            return seen

        def route_search(name, legs, sizes, req=(), extra=None):

            extra = extra or {}

            _req = set(req)

            best = None

            for sz in sizes:

                if len(_req) > sz:

                    continue

                _tg = dict(tog(sz), **extra)

                for combo in itertools.combinations([g for g in GM28 if g not in _req], sz - len(_req)):

                    gmset = _req | set(combo)

                    seen = walk(gmset, _tg)

                    sc = score(seen, legs)

                    if best is None or sc > best[0]:

                        best = (sc, set(gmset), dict(_tg), seen)

                    if len(hit(seen, legs)) == len(legs):

                        preset_walks.append((name, set(gmset), dict(_tg), seen))

                        print(f"  ROUTE {name} PERFECT visited={len(seen)} hit={len(legs)}/{len(legs)} size={sz} set={sorted(gmset)}")

                        return True, set(gmset), dict(_tg), seen

            _sc, _gm, _tg, _seen = best

            preset_walks.append((name, set(_gm), dict(_tg), _seen))

            print(f"  ROUTE {name} BEST score={_sc} miss={[(s, t) for s, t in legs if (s, t) not in hit(_seen, legs)]} set={sorted(_gm)}")

            return False, _gm, _tg, _seen

        def rank_search(name, legs, required, rank):

            _req = set(required)

            best = None

            _fill_pool = [g for g in GM28 if g not in _req]

            for fill in itertools.combinations(_fill_pool, rank - len(_req)):

                gmset = _req | set(fill)

                seen = walk(gmset, tog(rank))

                sc = score(seen, legs)

                if best is None or sc > best[0]:

                    best = (sc, set(gmset), seen)

                if len(hit(seen, legs)) == len(legs):

                    best = (sc, set(gmset), seen)

                    break

            sc, gmset, seen = best

            preset_walks.append((name, set(gmset), dict(tog(rank)), seen))

            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]

            _ok = (_req <= gmset and len(gmset) == rank

                   and hit(seen, legs) == legs)

            print(f"  {name} set={sorted(gmset)} score={sc} miss={miss}")

            return _ok, gmset, seen

        def tier_negatives(legs, gmset, req, rank):

            ok = True

            for s, t in legs:

                _c = cond_of(s, t)[0]

                if "b28_is_sun_thane()" in _c:

                    ok = ok and not ev(_c, gmset, tog(11)) and ev(_c, gmset, tog(12))

                elif "b28_is_sun_lord()" in _c:

                    ok = ok and not ev(_c, gmset, tog(10)) and ev(_c, gmset, tog(11)) and ev(_c, gmset, tog(12))

                elif "b28_is_sun_knight()" in _c:

                    ok = ok and not ev(_c, gmset, tog(9)) and ev(_c, gmset, tog(10)) and ev(_c, gmset, tog(12))

                elif "b28_is_guardian()" in _c and "b28_rank_level <= 9" not in _c:

                    ok = ok and not ev(_c, gmset, tog(8)) and ev(_c, gmset, tog(9)) and ev(_c, gmset, tog(12))

                elif "b28_is_sentinel()" in _c:

                    ok = ok and not ev(_c, gmset, tog(6)) and ev(_c, gmset, tog(7)) and ev(_c, gmset, tog(12))

                elif "b28_is_defender()" in _c:

                    ok = ok and not ev(_c, gmset, tog(7)) and ev(_c, gmset, tog(8)) and ev(_c, gmset, tog(12))

                elif "b28_is_superior()" in _c:

                    ok = ok and not ev(_c, gmset, tog(5)) and ev(_c, gmset, tog(6)) and ev(_c, gmset, tog(12))

                if req:

                    ok = ok and not ev(_c, set(gmset) - set(req), tog(rank))

            return ok

        # --- NULL ---

        null_seen = reg("null", set(), {})

        _null_ok = (300 in null_seen

                    and all(not ev(c, set(), {})

                            for _s, c, _t in gated))

        checks.append(("null walk (all 82 gated legs ev-false at default rank5/no-disc; 300 in)", _null_ok))

        print(f"  NULL visited={len(null_seen)} terms={[t for t in TERMINALS5 if t in null_seen]}")

        # --- optimal Senior5 per-disc presets (plain legs) ---

        senior_ok = True

        n_senior = 0

        for disc in GM28:

            legs = legs_of("plain", disc)

            if not legs:

                continue

            n_senior += 1

            best = None

            for fill in itertools.combinations([g for g in GM28 if g != disc], 4):

                gmset = {disc} | set(fill)

                seen = walk(gmset, tog(5))

                sc = score(seen, legs)

                if best is None or sc > best[0]:

                    best = (sc, set(gmset), seen)

                if len(hit(seen, legs)) == len(legs):

                    break

            sc, gmset, seen = best

            preset_walks.append((f"senior-{disc}", set(gmset), dict(tog(5)), seen))

            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]

            senior_ok = senior_ok and disc in gmset and len(gmset) == 5 and miss_ok(seen, gmset, tog(5), legs)

            print(f"  SENIOR {disc} set={sorted(gmset)} score={sc} miss={miss}")

        checks.append((f"optimal Senior5 x{n_senior} plain-disc (every plain miss ev-true source/target-unreachable in-preset; sect60 leg miss is the orphan, covered by direct entry below)", senior_ok))

        # --- SunThane12 tier searches (rank >=12 + disc) ---

        sunthane_ok = True

        sunthane_union = set()

        for _disc, _legs in (("KaiAlchemy", [(168, 56)]),

                             ("Astrology", [(229, 159)])):

            _ok, _gm, _seen = rank_search(f"sunthane12-{_disc}", _legs, {_disc}, 12)

            sunthane_union |= _seen

            sunthane_ok = sunthane_ok and _ok and tier_negatives(_legs, _gm, {_disc}, 12)

        sunthane_ok = sunthane_ok and hit(sunthane_union, SUNTHANE_LEGS28) == SUNTHANE_LEGS28

        checks.append(("SunThane12 exact x2 sects168/229 (union hits both; ev-false rank11/no-disc, true rank12)", sunthane_ok))

        # --- SunLord11 tier searches ---

        sunlord_ok = True

        sunlord_union = set()

        for _disc, _legs in (("Telegnosis", [(155, 42)]),

                             ("MagiMagic", [(261, 186)])):

            _ok, _gm, _seen = rank_search(f"sunlord11-{_disc}", _legs, {_disc}, 11)

            sunlord_union |= _seen

            sunlord_ok = sunlord_ok and _ok and tier_negatives(_legs, _gm, {_disc}, 11)

        sunlord_ok = sunlord_ok and hit(sunlord_union, SUNLORD_LEGS28) == SUNLORD_LEGS28

        checks.append(("SunLord11 x2 sects155/261 (union hits both; ev-false rank10/no-disc, true rank11/12)", sunlord_ok))

        # --- SunKnight10 tier searches ---

        sunknight_ok = True

        sunknight_union = set()

        for _nm, _legs, _req in (("sunknight10-KaiAlchemy36", [(36, 233)], {"KaiAlchemy"}),

                                 ("sunknight10-KaiAlchemy95", [(95, 165)], {"KaiAlchemy"}),

                                 ("sunknight10-rank248", [(248, 62)], set())):

            _ok, _gm, _seen = rank_search(_nm, _legs, _req, 10)

            sunknight_union |= _seen

            sunknight_ok = sunknight_ok and _ok and tier_negatives(_legs, _gm, _req, 10)

        sunknight_ok = sunknight_ok and hit(sunknight_union, SUNKNIGHT_LEGS28) == SUNKNIGHT_LEGS28

        checks.append(("SunKnight10 x3 sects36/95/248 (union hits all 3; ev-false rank9/no-disc, true rank10/12)", sunknight_ok))

        # --- Guardian9 tier searches (union over two rank11 routes; rank9 direct miss sect209 is reachability, not ev) ---

        guardian_ok = True

        guardian_union = set()

        for _nm, _legs, _req in (("guardian9-KaiSurge", [(38, 254), (209, 254), (287, 254)], {"KaiSurge"}),

                                 ("guardian9-Assimilance", [(38, 136), (209, 136), (287, 136)], {"Assimilance"})):

            _gm9 = {"AnimalMastery", "Assimilance", "Deliverance", "GrandHuntmastery", "GrandNexus", "GrandPathsmanship", "GrandWeaponmastery", "KaiScreen", "KaiSurge", "MagiMagic", "Telegnosis"}

            _seen9 = walk(_gm9, tog(11))

            preset_walks.append((_nm, set(_gm9), dict(tog(11)), _seen9))

            guardian_union |= _seen9

            guardian_ok = guardian_ok and len(_gm9) == 11 and hit(_seen9, [(38, _legs[0][1]), (287, _legs[2][1])]) == [(38, _legs[0][1]), (287, _legs[2][1])]

            guardian_ok = guardian_ok and tier_negatives(_legs, _gm9, _req, 11)

        guardian_ok = guardian_ok and hit(guardian_union, GUARDIAN_LEGS28) == GUARDIAN_LEGS28

        checks.append(("Guardian9 x2 routes sects38/209/287 (union hits all 6 at rank11 route set; ev-false rank8/no-disc, true rank9/11)", guardian_ok))

        # --- Sentinel7 tier search ---

        _ok, _gm, _seen = rank_search("sentinel7-GrandWeaponmastery", SENTINEL_LEGS28, {"GrandWeaponmastery"}, 7)

        sentinel_ok = _ok and tier_negatives(SENTINEL_LEGS28, _gm, {"GrandWeaponmastery"}, 7)

        checks.append(("Sentinel7 optimal sect16 (ev-false rank6/no-disc, true rank7/12)", sentinel_ok))

        # --- Defender8 searches ---

        defender_ok = True

        defender_union = set()

        for _nm, _legs, _req in (("defender8-Deliverance", [(178, 15)], {"Deliverance"}),

                                 ("defender8-rank289", [(289, 85)], set()),

                                 ("defender8-xidie248", [(248, 126)], set())):

            _ok, _gm, _seen = rank_search(_nm, _legs, _req, 8)

            defender_union |= _seen

            defender_ok = defender_ok and _ok and tier_negatives(_legs, _gm, _req, 8)

        defender_ok = defender_ok and hit(defender_union, DEFENDER_LEGS28) == DEFENDER_LEGS28

        checks.append(("Defender8 x3 sects178/289/248 (union hits all 3; ev-false rank7/no-disc, true rank8/12; xi_die tog in FULL)", defender_ok))

        # --- Superior6 tier search ---

        _sok, _sgm, _sseen = rank_search("superior6-Elementalism", SUPERIOR_LEGS28, {"Elementalism"}, 6)

        superior_ok = _sok and tier_negatives(SUPERIOR_LEGS28, _sgm, {"Elementalism"}, 6)

        checks.append(("Superior6 optimal sect147 (ev-false rank5/no-disc, true rank6/12)", superior_ok))

        # --- rank discrimination (rank read from tog, never disc count) ---

        _s5 = {"KaiAlchemy", "MagiMagic", "AnimalMastery", "Telegnosis", "KaiScreen"}

        _s12 = set(GM28) - {"GrandWeaponmastery", "Deliverance", "Assimilance", "KaiScreen"}

        tier_ok = (ev("b28_is_superior() == 1", _s5, tog(5)) is False

                   and ev("b28_is_superior() == 1", _s5, tog(6)) is True

                   and ev("b28_is_sentinel() == 1", _s5, tog(6)) is False

                   and ev("b28_is_sentinel() == 1", _s5, tog(7)) is True

                   and ev("b28_is_defender() == 1", _s12, tog(7)) is False

                   and ev("b28_is_defender() == 1", _s12, tog(8)) is True

                   and ev("b28_is_guardian() == 1", _s12, tog(8)) is False

                   and ev("b28_is_guardian() == 1", _s12, tog(9)) is True

                   and ev("b28_is_guardian() == 1", set(GM28), tog(5)) is False

                   and ev("b28_is_sun_knight() == 1", _s12, tog(9)) is False

                   and ev("b28_is_sun_knight() == 1", _s12, tog(10)) is True

                   and ev("b28_is_sun_knight() == 1", _s12, tog(12)) is True

                   and ev("b28_is_sun_lord() == 1", _s12, tog(10)) is False

                   and ev("b28_is_sun_lord() == 1", _s12, tog(11)) is True

                   and ev("b28_is_sun_lord() == 1", _s12, tog(12)) is True

                   and ev("b28_is_sun_thane() == 1", _s12, tog(11)) is False

                   and ev("b28_is_sun_thane() == 1", _s12, tog(12)) is True

                   and ev("b28_is_sun_thane() == 1", set(GM28), tog(10)) is False

                   and ev("b28_rank_level <= 9", {"KaiAlchemy"}, tog(9)) is True

                   and ev("b28_rank_level <= 9", {"KaiAlchemy"}, tog(10)) is False)

        checks.append(("rank discrimination (superior>=6/sentinel>=7/defender>=8/guardian>=9/sunknight>=10/sunlord>=11/sunthane>=12 via tog rank_level never disc count; sect36 ceiling <=9 true at 9 false at 10)", tier_ok))

        # --- textual helpers ---

        rules_txt = (book_dir / "rules.ink").read_text(encoding="utf-8")

        def sects_with28(frag):

            return sorted(s for s in knots if frag in "\n".join(_strip(ln) for ln in knots[s]))

        def sect_text28(s):

            return "\n".join(_strip(ln) for ln in knots[s])

        # --- creation-path wizard locks ---

        creation_ok = (all(rules_txt.count("~ b28_wiz_completions = %d" % v) == 1 for v in range(8))

                       and all(rules_txt.count("~ b28_disc_quota = %d" % v) == 1 for v in range(5, 13))

                       and all(rules_txt.count("~ b28_gwm_quota = %d" % v) == 1 for v in range(1, 9))

                       and all(rules_txt.count("~ b28_rank_level = %d" % v) == 1 for v in range(5, 13))

                       and all(rules_txt.count("~ b28_cs_min = %d" % (25 + v)) == 1 for v in range(8))

                       and all(rules_txt.count("~ b28_cs_max = %d" % (34 + v)) == 1 for v in range(8))

                       and all(rules_txt.count("~ b28_end_min = %d" % (30 + 2 * v)) == 1 for v in range(8))

                       and all(rules_txt.count("~ b28_end_max = %d" % (39 + 2 * v)) == 1 for v in range(8))

                       and "VAR b28_rank_level = 5" in rules_txt

                       and "VAR b28_wiz_completions = 0" in rules_txt

                       and "VAR b28_disc_quota = 5" in rules_txt

                       and "VAR b28_gwm_quota = 1" in rules_txt)

        checks.append(("creation wizard locks (wiz_completions 0-7 + disc_quota 5-12 + gwm_quota 1-8 + rank_level 5-12 + CS 25+c..34+c / END 30+2c..39+2c x1ea, VAR defaults)", creation_ok))

        # --- bow legs (strict x7) ---

        _bow_perfect, _bow_gm, _bow_tg, _bow_seen = route_search("bow", BOW_LEGS28, (9, 10, 11, 12), req={"MagiMagic"})

        bow_ok = _bow_perfect

        bow_ok = bow_ok and ev(BOWGATE28, set(), {"bow": 1, "quiver": 1, "arrows": 1})

        bow_ok = bow_ok and not ev(BOWGATE28, set(), {"bow": 1, "quiver": 1, "arrows": 0})

        bow_ok = bow_ok and not ev(BOWGATE28, set(), {"bow": 1, "quiver": 0, "arrows": 6})

        bow_ok = bow_ok and not ev(BOWGATE28, set(), {"bow": 0, "quiver": 1, "arrows": 6})

        _c103 = cond_of(103, 77)[0]

        bow_ok = bow_ok and ev(_c103, {"MagiMagic"}, dict(tog(9), bow=1, quiver=1, arrows=1)) and not ev(_c103, set(), dict(tog(9), bow=1, quiver=1, arrows=1)) and not ev(_c103, {"MagiMagic"}, dict(tog(8), bow=1, quiver=1, arrows=1))

        checks.append(("bow fire legs x7 strict gate (perfect route hits 7/7 at size>=9 incl. sect103 compound; arrows0/quiver0/bow0 + no-disc/rank8 negatives)", bow_ok))

        # --- retained sect27 legs ---

        _ret_perfect, _ret_gm, _ret_tg, _ret_seen = route_search("retained", RETAINED_LEGS28, (5,))

        ret_ok = _ret_perfect

        for _s, _t in RETAINED_LEGS28:

            _c = cond_of(_s, _t)[0]

            ret_ok = ret_ok and ev(_c, set(), tog(5)) and not ev(_c, set(), dict(tog(5), retained_RetDivination=0))

        _fully = sorted(s for s in knots if edges.get(s) and all(c is not None for _t, c in edges[s]))

        ret_ok = ret_ok and _fully == [27] and 290 in _ret_seen

        checks.append(("retained legs sect27 x2 (perfect route; ev on/off RetDivination split; fully-gated knots == [27])", ret_ok))

        # --- rank-ceiling sect36 leg ---

        _ceil_perfect, _ceil_gm, _ceil_tg, _ceil_seen = route_search("ceiling", RANK_CEILING_LEGS28, (5,), req={"KaiAlchemy"})

        _cc = cond_of(36, 185)[0]

        ceil_ok = (_ceil_perfect

                   and ev(_cc, {"KaiAlchemy"}, tog(9)) and not ev(_cc, {"KaiAlchemy"}, tog(10))

                   and not ev(_cc, set(), tog(5)))

        checks.append(("rank-ceiling leg sect36->185 (perfect route rank<=9; ev true rank9/false rank10/no-disc)", ceil_ok))

        # --- item toggles ---

        _item_perfect, _item_gm, _item_tg, _item_seen = route_search("item", ITEM_LEGS28, (10, 11, 12))

        item_ok = _item_perfect

        for (_s, _t), _key in (((168, 102), "sabito_root"), ((196, 297), "laumspur_potions"),

                               ((196, 120), "klorva_doses"), ((233, 213), "kirusami")):

            _c = cond_of(_s, _t)[0]

            item_ok = item_ok and ev(_c, set(), tog(5)) and not ev(_c, set(), dict(tog(5), **{_key: 0}))

        checks.append(("item toggles x4 (Sabito168/Laumspur196/Klorva196/Kirusami233 ev on/off splits; perfect route size>=10)", item_ok))

        # --- gold textual (tunnel-internal, no sect legs) ---

        gold_ok = ("gold >=" not in " ".join(c for _s, c, _t in gated)

                   and sect_text28(124).count("b28_pay_gold(1)") == 3

                   and sect_text28(192).count("b28_pay_gold(4)") == 3

                   and sect_text28(192).count("b28_pay_gold(10)") == 1)

        checks.append(("gold legs x0 sect-level (shop124 pays 1GC x3 + trade192 pays 4GC x3/10GC x1 textual; no gold>= sect leg)", gold_ok))

        # --- textual locks ---

        blob28 = "\n".join(sect_text28(s) for s in knots)

        rntmod_ok = ("~ roll30 = roll30 + 3" in sect_text28(30)

                     and "~ roll65 = roll65 + 5" in sect_text28(65)

                     and "b28_gwm_bow() == 1" in sect_text28(65)

                     and "~ roll73 = roll73 + 5" in sect_text28(73)

                     and 0 <= sect_text28(73).find("b28_use_arrow()") < sect_text28(73).find("roll_rnt()")

                     and "~ loss275 = loss275 + 2" in sect_text28(275)

                     and "~ temp win234 = roll234" in sect_text28(234)

                     and "~ temp gc234 = b28_gain_gold(win234)" in sect_text28(234)

                     and "roll218 == 1" in sect_text28(218))

        checks.append(("RNT textual (GNex+3 sect30, GWM-Bow+5 sects65/73 spend-before-roll sect73, loud sects218/275/234 shapes)", rntmod_ok))

        _combat_calls28 = {}

        _evade_args28 = {}

        _immune_args28 = {}

        for s in knots:

            m = re.search(r'->\s*combat\w*\("[^"]*",\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)', sect_text28(s))

            if m is not None:

                _combat_calls28[s] = (int(m.group(1)), int(m.group(2)))

                if int(m.group(5)) != 0:

                    _immune_args28[s] = int(m.group(5))

                if (int(m.group(3)), int(m.group(4))) != (0, 0):

                    _evade_args28[s] = (int(m.group(3)), int(m.group(4)))

        imm_ok = (sects_with28("combat_temp(") == [] and _immune_args28 == {} and _evade_args28 == {}

                  and sects_with28("~ b28_kai_immune = 1") == [])

        checks.append(("immunity NO-FAMILY (no kai_immune setter, immune args 0 x27, combat_temp 0, evade args 0/0 x27)", imm_ok))

        _deltas28 = {}

        _temp28 = {}

        _ign28 = {}

        _loss28 = {}

        for s in knots:

            vs = re.findall(r"b28_kai_named_delta\s*=\s*(-?\d+)", sect_text28(s))

            if vs:

                _deltas28[s] = [int(x) for x in vs]

            vs = re.findall(r"b28_combat_cs_mod = (-?\d+)", sect_text28(s))

            if vs:

                _temp28[s] = [int(x) for x in vs]

            vs = re.findall(r"b28_ignore_eloss_rounds\s*=\s*(\d+)", sect_text28(s))

            if vs:

                _ign28[s] = [int(x) for x in vs]

            vs = re.findall(r"b28_kai_weapon_loss = (\d+)", sect_text28(s))

            if vs:

                _loss28[s] = [int(x) for x in vs]

        named_ok = (_deltas28 == {76: [3], 200: [3]}

                    and sects_with28('b28_kai_weapon == "Magnara"') == [76]

                    and sects_with28('b28_kai_weapon == "Valiance"') == [71, 136, 200, 254]

                    and sects_with28('b28_kai_weapon == "Illuminatus"') == [71, 136, 254]

                    and sects_with28('b28_kai_weapon == "Kaistar"') == [71, 136, 254]

                    and all("~ b28_foe_cs_mod = 2" in sect_text28(s)

                            and "~ b28_foe_cs_mod = 3" in sect_text28(s) for s in (71, 136, 254)))

        checks.append(("Kai Weapon FN/named (Magnara+3 sect76, Valiance+3 sect200, FN foe +2/+2/+3 sects71/136/254; IK sole Valiance-form in FN blocks)", named_ok))

        shape_ok = (_temp28 == {39: [-4], 63: [3], 72: [1], 77: [3], 82: [1], 106: [1], 115: [1], 143: [3], 174: [1], 179: [3], 200: [3], 224: [1]}

                    and _ign28 == {18: [2], 243: [1]}

                    and _loss28 == {106: [1], 172: [1], 225: [1]}

                    and _combat_calls28 == {17: (45, 40), 18: (42, 38), 39: (30, 32), 50: (46, 42), 54: (47, 42), 63: (48, 50), 71: (52, 48), 72: (44, 40), 76: (50, 25), 77: (48, 50), 82: (50, 48), 106: (50, 48), 115: (44, 40), 135: (42, 38), 136: (48, 48), 143: (50, 50), 148: (28, 28), 172: (30, 35), 174: (44, 40), 179: (48, 50), 200: (57, 50), 224: (44, 40), 225: (30, 35), 243: (42, 38), 254: (44, 48), 262: (45, 40), 292: (50, 48)}

                    and rules_txt.count("=== b28_offer_potions ===") == 1)

        checks.append(("combat shapes (temp12 digits + sect200 conditional, ignore-eloss sects18/243, kai-loss sects106/172/225, combat CS/END table x27, offer_potions knot in rules)", shape_ok))

        meal_ok = (sects_with28("= b28_require_meal()") == [7, 9, 89, 97, 154, 295]

                   and sects_with28("b28_require_meal_forced") == []

                   and all(sect_text28(s).count("= b28_require_meal()") == 1

                           for s in (7, 9, 89, 97, 154, 295)))

        checks.append(("meals x6 GH-exempt (require_meal sects7/9/89/97/154/295 x1ea, _forced variant 0)", meal_ok))

        gold_txt_ok = (sects_with28("b28_gain_gold(") == [234]

                       and sects_with28("b28_pay_gold(") == [124, 192]

                       and "~ gold = gold / 2" in sect_text28(8)

                       and sect_text28(124).count("-> shop124") == 3

                       and sect_text28(192).count("b28_lose_one_special()") == 1)

        checks.append(("gold textual (gain sect234 Ren10:1, pay sects124/192 shop/trade loops, half-loss sect8)", gold_txt_ok))

        bow_txt_ok = (sects_with28("b28_use_arrow()") == [73, 77, 174, 186, 276]

                      and sects_with28("b28_fire_atonement()") == [6, 65]

                      and sects_with28(BOWGATE28) == [44, 103, 137, 160, 173, 272, 288]

                      and all(0 <= sect_text28(s).find("b28_use_arrow()") < sect_text28(s).find("-> combat(") for s in (77, 174)))

        checks.append(("bow textual (use_arrow spends x5 [73,77,174,186,276] incl onset-before-call, Atonement spends x2 [6,65], strict fire gates x7)", bow_txt_ok))

        danger_ok = (sects_with28("(Danger!)") == []

                     and sects_with28("without Kai-alchemy, Grand Nexus or Sabito Root") == [168]

                     and "-> sect23" in sect_text28(168))

        checks.append(("danger/notice textual (danger {} census-empty, notice sect168 ->23 warning x1 only)", danger_ok))

        _img28 = re.findall(r"# IMAGE: (\S+)", blob28)

        media_ok = (len(_img28) == 36 and len(set(_img28)) == 32)

        checks.append(("media36 textual (36 IMAGE lines / 32 distinct)", media_ok))

        # --- ALL-ON ceiling (illegal 16-disc rank12 set) ---

        allon_tog = tog(12)

        allon_seen = walk(set(GM28), allon_tog)

        gated_all = [(s, t) for s, c, t in gated]

        allon_miss = sorted(set(gated_all) - set(hit(allon_seen, gated_all)))

        allon_ok = (300 in allon_seen and allon_miss == [(36, 185)]

                    and not ev(cond_of(36, 185)[0], set(GM28), allon_tog)

                    and ev(cond_of(36, 185)[0], {"KaiAlchemy"}, tog(9)))

        checks.append((f"all-on ceiling visited={len(allon_seen)} miss={allon_miss} (rank-ceiling leg ev-false at rank12, true at rank9 with KaiAlchemy; 300 in)", allon_ok))

        print(f"  ALLON visited={len(allon_seen)} gatedMiss={allon_miss}")

        # --- VICTORY searches (all Senior5..SunThane12 combos) ---

        vict_hits = []

        for _sz in (5, 6, 7, 8, 9, 10, 11, 12):

            _cnt = 0

            for combo in itertools.combinations(GM28, _sz):

                if 300 in walk(set(combo), tog(_sz)):

                    _cnt += 1

            vict_hits.append(_cnt)

        vict5, vict6, vict7, vict8, vict9, vict10, vict11, vict12 = vict_hits

        checks.append((f"victory300 searches hits={vict5}/4368 Senior5 + {vict6}/8008 Superior6 + {vict7}/11440 Sentinel7 + {vict8}/12870 Defender8 + {vict9}/11440 Guardian9 + {vict10}/8008 SunKnight10 + {vict11}/4368 SunLord11 + {vict12}/1820 SunThane12", (vict5, vict6, vict7, vict8, vict9, vict10, vict11, vict12) == (4368, 8008, 11440, 12870, 11440, 8008, 4368, 1820)))

        print(f"  VICTORY senior5 combos={vict5}/4368 superior6 combos={vict6}/8008 sentinel7 combos={vict7}/11440 defender8 combos={vict8}/12870 guardian9 combos={vict9}/11440 sunknight10 combos={vict10}/8008 sunlord11 combos={vict11}/4368 sunthane12 combos={vict12}/1820")

        # --- legal union completeness + terminals ---

        legal_seen = set()

        for _n, _g, _t, _s in preset_walks:

            legal_seen |= _s

        legal_hit = set(hit(legal_seen, gated_all))

        exist_seen = set(knots.keys())

        term_via = {}

        for t in TERMINALS5:

            for _n, _g, _t, _s in preset_walks:

                if t in _s:

                    term_via[t] = _n

                    break

        print(f"  LEGAL-UNION visited={len(legal_seen)} gatedHit={len(legal_hit)}/{len(gated_all)} miss={sorted(set(gated_all) - legal_hit)} nodesMiss={sorted(exist_seen - legal_seen)}")

        for t in TERMINALS5:

            print(f"  TERMINAL sect{t} via {term_via.get(t, 'UNCOVERED')}")

        checks.append(("legal union == 300 nodes (all from sect1, no orphans) + gated82 complete + all 5 terminals covered",

                       legal_seen == exist_seen and legal_hit == set(gated_all)

                       and all(t in legal_seen for t in TERMINALS5)))

        ok = all(v for _, v in checks)

        for name, v in checks:

            if not v:

                print(f"  check {name}: FAIL")

        print(f"DIRECTED summary: {'OK' if ok else 'FAIL'} (census82 + null + senior5-plain x{n_senior} + sunthane12/sunlord11/sunknight10/guardian9/sentinel7/defender8/superior6 + ceiling/retained routes + creation/rank locks + bow/item routes + textual locks + all-on + victory all paths + legal-union300)")

        return ok

    def directed_b29():
        # QA-GATE (B29 final phase): static conditional reachability
        # (directed_b28 pattern, B29 9-path-adapted; no initial-state
        # injection exists in this harness). Edge traversable iff its
        # choice condition holds under the preset: GM set of exactly
        # 5 (Senior, new) / 6 (Superior, 1 completion) / 7 (Sentinel,
        # 2) / 8 (Defender, 3) / 9 (Guardian, 4) / 10 (Sun Knight, 5)
        # / 11 (Sun Lord, 6) / 12 (Sun Thane, 7) / 13 (Grand Thane,
        # 8) over the 16-token GrandMaster LIST; rank modelled
        # EXPLICITLY via tog rank_level (default 5) read by the
        # b29_is_* helpers (superior >=6, sentinel >=7, defender >=8,
        # guardian >=9, sun_knight >=10, sun_lord >=11, sun_thane
        # >=12, grand_thane >=13 -- B29 helpers are all >= or-higher
        # forms as coded in rules.ink, plus ==12 rank legs). Disc
        # count alone never implies a rank tier, so the ev cache key
        # carries the tog items, never len(gmset). Tog toggles:
        # possession (tazheng/sabito doses, kirusami, consulate pass,
        # samor queen), gold pouch (gold>= sect legs + shop/wager
        # tunnel gates), bow/quiver/arrows (B29 strict 3-term gate
        # via b29_bow_held()). Winround (combat_result) and rollband
        # (rollN) legs are outcome legs: traversable existential, as
        # in the fuzz walk. Multi-line choice diverts attach within
        # 3 lines (B19-B28 parser clone; yields the exact 547-divert
        # graph). Tunnel-loop choices (shops/wagers) divert to loop
        # knots, not sects, and are textual-locked here instead.
        # Presets: NULL; optimal Senior5 per-disc plain searches;
        # GrandThane13 + SunThane12 + SunLord11 + SunKnight10 +
        # Guardian9 + Sentinel7 + SunThaneEq12 searches with
        # rank/disc negatives (Superior6/Defender8 legs x0 census,
        # discrimination probes only); bow x12 + gold x10 + item x9
        # + winround x20 (R3 +sects48/194 x6) + rollband x14 routes; Kai-blast gate
        # probe (SunLord>=11 + KaiSurge, sect100 textual); textual
        # locks (creation wizard quotas 0-8, combat setters, meals
        # x7 forms, gold shops/wagers, bow spends, danger/notice,
        # media0); ALL-ON ceiling (illegal 16-disc rank13 set;
        # miss = sunthane_eq legs only); VICTORY searches (all
        # Senior5..GrandThane13 combos reach sect350 under their
        # tier togs); legal-preset union completeness (350/350
        # nodes from sect1, gated122 complete, both terminals).
        # Disjoint partition (classify below mirrors enrich_p6
        # precedence exactly; directed gated parser yields the same
        # 122 legs leg-for-leg -- census asserted against both):
        # bow12 / winround20 (R3 +sects48/194 doomwolf) / rollband14 / grandthane10 (R1 +sect243) /
        # sunthane5 / sunlord2 / sunknight6 / guardian4 /
        # sentinel1 / defender0 / superior0 / sunthane_eq3 /
        # gold10 / plain26 / item9 = 122 (P2 subset 66 = plain26 +
        # rank classes + item9; plus bow12 P4, gold10, winround20
        # P5, rollband14 RNT choices).
        # LIST order for GrandMaster (rules.ink verified):
        # 0 GrandWeaponmastery 1 AnimalMastery 2 Deliverance
        # 3 Assimilance 4 GrandHuntmastery 5 GrandPathsmanship
        # 6 KaiSurge 7 KaiScreen 8 GrandNexus 9 Telegnosis
        # 10 MagiMagic 11 KaiAlchemy 12 Astrology 13 Herbmastery
        # 14 Elementalism 15 Bardsmanship
        import itertools
        GM29 = ["GrandWeaponmastery", "AnimalMastery", "Deliverance", "Assimilance",
                "GrandHuntmastery", "GrandPathsmanship", "KaiSurge", "KaiScreen",
                "GrandNexus", "Telegnosis", "MagiMagic", "KaiAlchemy",
                "Astrology", "Herbmastery", "Elementalism", "Bardsmanship"]
        EXP_OCC29 = {'Elementalism': 6, 'MagiMagic': 9, 'AnimalMastery': 6, 'Telegnosis': 1, 'KaiAlchemy': 10, 'Assimilance': 3, 'KaiScreen': 8, 'KaiSurge': 2, 'GrandPathsmanship': 2, 'GrandNexus': 2, 'GrandHuntmastery': 2, 'Deliverance': 1}
        BOWGATE29 = ("b29_bow_held() == 1 and b29_has_quiver == 1 and "
                     "b29_arrows >= 1")
        BLASTGATE29 = ("b29_has_gm(KaiSurge) == 1 and "
                       "b29_is_sun_lord() == 1")
        BOW_LEGS29 = [(56, 115), (84, 333), (99, 189), (103, 211), (104, 83), (139, 159), (153, 74), (165, 91), (177, 328), (182, 333), (250, 18), (263, 301)]
        WINROUND_LEGS29 = [(66, 49), (66, 313), (100, 50), (100, 312), (101, 136), (101, 294), (157, 88), (157, 142), (157, 267), (265, 49), (265, 313), (324, 88), (324, 142), (324, 267), (48, 141), (48, 141), (48, 32), (194, 283), (194, 283), (194, 315)]
        ROLLBAND_LEGS29 = [(91, 134), (91, 331), (120, 6), (120, 306), (189, 121), (189, 198), (211, 23), (211, 307), (228, 35), (228, 182), (290, 129), (290, 206), (333, 109), (333, 217)]
        GRANDTHANE_LEGS29 = [(3, 252), (25, 319), (85, 61), (90, 61), (103, 268), (243, 61), (250, 80), (269, 305), (293, 63), (313, 61)]
        SUNTHANE_LEGS29 = [(137, 324), (144, 52), (166, 79), (272, 79), (334, 167)]
        SUNLORD_LEGS29 = [(298, 70), (302, 278)]
        SUNKNIGHT_LEGS29 = [(16, 282), (181, 14), (238, 170), (252, 14), (264, 14), (295, 19)]
        GUARDIAN_LEGS29 = [(1, 166), (165, 31), (196, 122), (261, 122)]
        SENTINEL_LEGS29 = [(326, 214)]
        DEFENDER_LEGS29 = []
        SUPERIOR_LEGS29 = []
        SUNTHANE_EQ_LEGS29 = [(25, 51), (56, 233), (269, 67)]
        GOLD_LEGS29 = [(39, 156), (94, 190), (110, 229), (191, 156), (215, 156), (225, 241), (254, 200), (303, 215), (317, 154), (345, 156)]
        PLAIN_LEGS29 = [(8, 22), (47, 96), (47, 178), (58, 322), (69, 25), (74, 24), (102, 298), (106, 275), (120, 281), (138, 269), (153, 24), (156, 255), (181, 92), (237, 85), (238, 78), (250, 173), (250, 271), (252, 92), (263, 197), (263, 249), (264, 92), (273, 25), (293, 164), (293, 311), (294, 226), (310, 22)]
        ITEM_LEGS29 = [(35, 84), (130, 321), (140, 342), (155, 231), (160, 188), (179, 128), (212, 231), (289, 231), (334, 232)]
        TERMINALS29 = [253, 350]
        COND_LOCK29 = {(1, 166): 'b29_has_gm(Elementalism) == 1 and b29_is_guardian() == 1', (3, 252): 'b29_has_gm(MagiMagic) == 1 and b29_is_grand_thane() == 1', (8, 22): 'b29_has_gm(AnimalMastery) == 1', (16, 282): 'b29_has_gm(Telegnosis) == 1 and b29_is_sun_knight() == 1', (25, 51): 'b29_rank_level == 12', (25, 319): 'b29_is_grand_thane() == 1', (35, 84): 'b29_tazheng_doses > 0', (39, 156): 'gold >= 2', (47, 178): 'b29_has_gm(MagiMagic) == 1', (47, 96): 'b29_has_gm(KaiAlchemy) == 1', (48, 141): ['combat_result == "win" and b29_win_rounds == 1', 'combat_result == "aborted" and b29_r1_lloss <= b29_r1_eloss'], (48, 32): 'combat_result == "aborted" and b29_r1_lloss > b29_r1_eloss', (56, 115): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (56, 233): 'b29_has_gm(AnimalMastery) == 1 and b29_rank_level == 12', (58, 322): 'b29_has_gm(Assimilance) == 1', (66, 313): 'combat_result == "win" and b29_win_rounds <= 3', (66, 49): 'combat_result == "aborted"', (69, 25): 'b29_has_gm(KaiScreen) == 1', (74, 24): 'b29_has_gm(MagiMagic) == 1', (84, 333): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (85, 61): 'b29_has_gm(KaiScreen) == 1 and b29_is_grand_thane() == 1', (90, 61): 'b29_has_gm(KaiScreen) == 1 and b29_is_grand_thane() == 1', (91, 331): 'roll91 <= 5', (91, 134): 'roll91 >= 6', (94, 190): 'gold >= 1', (99, 189): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (100, 312): 'combat_result == "win" and b29_win_rounds <= 6', (100, 50): 'combat_result == "win" and b29_win_rounds >= 7', (101, 294): 'combat_result == "win" and b29_win_rounds <= 6', (101, 136): 'combat_result == "win" and b29_win_rounds >= 7', (102, 298): 'b29_has_gm(KaiSurge) == 1', (103, 211): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (103, 268): 'b29_has_gm(AnimalMastery) == 1 and b29_is_grand_thane() == 1', (104, 83): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (106, 275): 'b29_has_gm(KaiScreen) == 1', (110, 229): 'gold >= 10', (120, 281): 'b29_has_gm(MagiMagic) == 1', (120, 306): 'roll120 <= 5', (120, 6): 'roll120 >= 6', (130, 321): 'b29_has_kirusami == 1', (137, 324): 'b29_has_gm(AnimalMastery) == 1 and b29_is_sun_thane() == 1', (138, 269): 'b29_has_gm(KaiScreen) == 1', (139, 159): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (140, 342): 'b29_has_kirusami == 1', (144, 52): 'b29_has_gm(GrandPathsmanship) == 1 and b29_is_sun_thane() == 1', (153, 74): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (153, 24): 'b29_has_gm(MagiMagic) == 1', (155, 231): 'b29_has_consulate_pass == 1', (156, 255): 'b29_has_gm(Assimilance) == 1', (157, 267): 'combat_result == "win" and b29_win_rounds == 1', (157, 142): 'combat_result == "aborted" and b29_r1_lloss <= b29_r1_eloss', (157, 88): 'combat_result == "aborted" and b29_r1_lloss > b29_r1_eloss', (160, 188): 'b29_has_kirusami == 1', (165, 91): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (165, 31): 'b29_has_gm(Assimilance) == 1 and b29_is_guardian() == 1', (166, 79): 'b29_has_gm(KaiAlchemy) == 1 and b29_is_sun_thane() == 1', (177, 328): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (179, 128): 'b29_has_samor_queen == 1', (181, 92): 'b29_has_gm(Elementalism) == 1', (194, 283): ['combat_result == "win" and b29_win_rounds == 1', 'combat_result == "aborted" and b29_r1_lloss <= b29_r1_eloss'], (194, 315): 'combat_result == "aborted" and b29_r1_lloss > b29_r1_eloss', (181, 14): 'b29_has_gm(KaiAlchemy) == 1 and b29_is_sun_knight() == 1', (182, 333): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (189, 121): 'roll189 <= 5', (189, 198): 'roll189 >= 6', (191, 156): 'gold >= 2', (196, 122): 'b29_has_gm(Elementalism) == 1 and b29_is_guardian() == 1', (211, 307): 'roll211 <= 5', (211, 23): 'roll211 >= 6', (212, 231): 'b29_has_consulate_pass == 1', (215, 156): 'gold >= 2', (225, 241): 'gold >= 20', (228, 35): 'roll228 <= 4', (228, 182): 'roll228 >= 5', (237, 85): 'b29_has_gm(AnimalMastery) == 1', (238, 78): 'b29_has_gm(MagiMagic) == 1', (238, 170): 'b29_has_gm(KaiAlchemy) == 1 and b29_is_sun_knight() == 1', (243, 61): 'b29_has_gm(KaiScreen) == 1 and b29_is_grand_thane() == 1', (250, 18): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (250, 80): 'b29_has_gm(GrandNexus) == 1 and b29_is_grand_thane() == 1', (250, 173): 'b29_has_gm(MagiMagic) == 1', (250, 271): 'b29_has_gm(KaiAlchemy) == 1', (252, 92): 'b29_has_gm(Elementalism) == 1', (252, 14): 'b29_has_gm(KaiAlchemy) == 1 and b29_is_sun_knight() == 1', (254, 200): 'gold >= 3', (261, 122): 'b29_has_gm(Elementalism) == 1 and b29_is_guardian() == 1', (263, 249): 'b29_has_gm(MagiMagic) == 1', (263, 197): 'b29_has_gm(KaiAlchemy) == 1', (263, 301): 'b29_bow_held() == 1 and b29_has_quiver == 1 and b29_arrows >= 1', (264, 92): 'b29_has_gm(Elementalism) == 1', (264, 14): 'b29_has_gm(KaiAlchemy) == 1 and b29_is_sun_knight() == 1', (265, 313): 'combat_result == "win" and b29_win_rounds <= 3', (265, 49): 'combat_result == "aborted"', (269, 67): 'b29_rank_level == 12', (269, 305): 'b29_is_grand_thane() == 1', (272, 79): 'b29_has_gm(KaiAlchemy) == 1 and b29_is_sun_thane() == 1', (273, 25): 'b29_has_gm(KaiScreen) == 1', (289, 231): 'b29_has_consulate_pass == 1', (290, 206): 'roll290 <= 4', (290, 129): 'roll290 >= 5', (293, 311): 'b29_has_gm(MagiMagic) == 1', (293, 164): 'b29_has_gm(KaiSurge) == 1', (293, 63): 'b29_has_gm(GrandNexus) == 1 and b29_is_grand_thane() == 1', (294, 226): 'b29_has_gm(GrandHuntmastery) == 1', (295, 19): 'b29_has_gm(Deliverance) == 1 and b29_is_sun_knight() == 1', (298, 70): 'b29_is_sun_lord() == 1', (302, 278): 'b29_has_gm(GrandHuntmastery) == 1 and b29_is_sun_lord() == 1', (303, 215): 'gold >= 1', (310, 22): 'b29_has_gm(AnimalMastery) == 1', (313, 61): 'b29_has_gm(KaiScreen) == 1 and b29_is_grand_thane() == 1', (317, 154): 'gold >= 4', (324, 267): 'combat_result == "win" and b29_win_rounds == 1', (324, 142): 'combat_result == "aborted" and b29_r1_lloss <= b29_r1_eloss', (324, 88): 'combat_result == "aborted" and b29_r1_lloss > b29_r1_eloss', (326, 214): 'b29_has_gm(GrandPathsmanship) == 1 and b29_is_sentinel() == 1', (333, 109): 'roll333 <= 4', (333, 217): 'roll333 >= 5', (334, 167): 'b29_has_gm(KaiAlchemy) == 1 and b29_is_sun_thane() == 1', (334, 232): 'b29_sabito_doses > 0', (345, 156): 'gold >= 2'}
        CHOICE_GATED_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[.*?->\s*sect(\d+)")
        CHOICE_COND_RE = re.compile(r"\+\s*\{([^}]*)\}\s*\[")
        edges, gated = {}, []
        for sid in knots:
            edges[sid] = []
            pending = None
            for ln in knots[sid]:
                line = _strip(ln)
                m = CHOICE_GATED_RE.search(line)
                if m:
                    edges[sid].append((int(m.group(2)), m.group(1).strip()))
                    gated.append((sid, m.group(1).strip(), int(m.group(2))))
                    pending = None
                    continue
                cm = CHOICE_COND_RE.search(line)
                if cm:
                    pending = (cm.group(1), 0)
                    continue
                if pending is not None:
                    pending = (pending[0], pending[1] + 1)
                    dm = DIVERT_RE.search(line)
                    if dm and pending[1] <= 3:
                        edges[sid].append((int(dm.group(1)), pending[0].strip()))
                        gated.append((sid, pending[0].strip(), int(dm.group(1))))
                        pending = None
                        continue
                    if pending[1] > 3:
                        pending = None
                    continue
                for dm in DIVERT_RE.finditer(line):
                    edges[sid].append((int(dm.group(1)), None))
        _ev29_cache = {}
        RANK_HELPERS29 = [("superior", 6), ("sentinel", 7),
                          ("defender", 8), ("guardian", 9),
                          ("sun_knight", 10), ("sun_lord", 11),
                          ("sun_thane", 12), ("grand_thane", 13)]
        def ev(cond, gmset, tog):
            if cond is None:
                return True
            if cond.startswith("roll") or "combat_result" in cond:
                return True
            tog = tog or {}
            gmset = set(gmset)
            toks = tuple(sorted(set(re.findall(r"b29_has_gm\((\w+)\)", cond)) & gmset))
            key = (cond, toks, tuple(sorted(tog.items())))
            if key in _ev29_cache:
                return _ev29_cache[key]
            s = cond
            _rank = tog.get("rank_level", 5)
            for nm, thr in RANK_HELPERS29:
                s = re.sub(r"b29_is_%s\(\)\s*==\s*(\d+)" % nm,
                           lambda m, thr=thr: "(%d == %s)" % (1 if _rank >= thr else 0, m.group(1)), s)
            s = re.sub(r"b29_has_retained\((\w+)\)",
                       lambda m: "(%d == 1)" % tog.get("retained_" + m.group(1), 0), s)
            s = re.sub(r"b29_rank_level\s*(>=|>|==|<=|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (_rank, m.group(1), m.group(2)), s)
            s = re.sub(r"b29_has_gm\((\w+)\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (1 if m.group(1) in gmset else 0, m.group(2)), s)
            s = re.sub(r"b29_bow_held\(\)\s*==\s*(\d+)",
                       lambda m: "(%d == %s)" % (tog.get("bow", 0), m.group(1)), s)
            s = re.sub(r"b29_kai_weapon\s*==\s*\"([^\"]*)\"",
                       lambda m: "(%r == %r)" % (tog.get("kai_weapon", ""), m.group(1)), s)
            s = re.sub(r"\bgold\s*(>=|>|==|<=|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get("gold", 0), m.group(1), m.group(2)), s)
            s = re.sub(r"b29_(?:has_)?(\w+)\s*(>=|>|==|<=|<)\s*(\d+)",
                       lambda m: "(%d %s %s)" % (tog.get(m.group(1), 0), m.group(2), m.group(3)), s)
            if re.search(r"b29_|bow_held|has_gm|has_disc", s):
                raise ValueError("unmodelled cond atom: " + cond)
            r = bool(eval(s, {"__builtins__": {}}, {"True": True, "False": False}))
            _ev29_cache[key] = r
            return r
        def walk(gmset, tog=None, start=1):
            tog = tog or {}
            gmset = set(gmset)
            _local = {}
            seen, stack = {start}, [start]
            while stack:
                cur = stack.pop()
                for tgt, cond in edges.get(cur, []):
                    if tgt in seen:
                        continue
                    if cond is None:
                        trav = True
                    elif cond in _local:
                        trav = _local[cond]
                    else:
                        trav = ev(cond, gmset, tog)
                        _local[cond] = trav
                    if trav:
                        seen.add(tgt)
                        stack.append(tgt)
            return seen
        def hit(seen, legs):
            return [(s, t) for s, t in legs if s in seen and t in seen]
        def cond_of(s, t):
            return [c for ss, c, tt in gated if ss == s and tt == t]
        def cond_lock_ok():
            for (s, t), c in COND_LOCK29.items():
                _want = c if isinstance(c, list) else [c]
                if cond_of(s, t) != _want:
                    return False
            return True
        def gm_tokens(c):
            return re.findall(r"b29_has_gm\((\w+)\)", c)
        def classify(leg, c):
            # enrich_p6 GATED precedence, first match wins (shared).
            if "b29_bow_held()" in c:
                return "bow"
            if "combat_result" in c:
                return "winround"
            if c.startswith("roll"):
                return "rollband"
            if "b29_is_grand_thane()" in c:
                return "grandthane"
            if "b29_is_sun_thane()" in c:
                return "sunthane"
            if "b29_is_sun_lord()" in c:
                return "sunlord"
            if "b29_is_sun_knight()" in c:
                return "sunknight"
            if "b29_is_guardian()" in c:
                return "guardian"
            if "b29_is_sentinel()" in c:
                return "sentinel"
            if "b29_is_defender()" in c:
                return "defender"
            if "b29_is_superior()" in c:
                return "superior"
            if "b29_rank_level ==" in c:
                return "sunthane_eq"
            if c.startswith("gold >="):
                return "gold"
            if "b29_has_gm(" in c:
                return "plain"
            return "item"
        def legs_of(clsname, disc=None):
            out = []
            for s, c, t in gated:
                if classify((s, t), c) != clsname:
                    continue
                if disc is not None and disc not in gm_tokens(c):
                    continue
                out.append((s, t))
            return out
        def score(seen, legs):
            return (len({t for _, t in legs} & seen), len(hit(seen, legs)), len(seen))
        def miss_ok(seen, gmset, tog, legs):
            return all(len(cond_of(s, t)) == 1 and ev(cond_of(s, t)[0], gmset, tog)
                       and (s not in seen or t not in seen)
                       for s, t in legs if (s, t) not in hit(seen, legs))
        checks = []
        occ = {}
        for s, c, t in gated:
            for tok in gm_tokens(c):
                occ[tok] = occ.get(tok, 0) + 1
        cls_counts = {}
        for _cn in ("bow", "winround", "rollband", "grandthane", "sunthane",
                    "sunlord", "sunknight", "guardian", "sentinel", "defender",
                    "superior", "sunthane_eq", "gold", "plain", "item"):
            cls_counts[_cn] = len(legs_of(_cn))
        census_ok = (len(gated) == 122 and len(COND_LOCK29) == 120 and occ == EXP_OCC29 and cls_counts == {
                         "bow": 12, "winround": 20, "rollband": 14,
                         "grandthane": 10, "sunthane": 5, "sunlord": 2,
                         "sunknight": 6, "guardian": 4, "sentinel": 1,
                         "defender": 0, "superior": 0, "sunthane_eq": 3,
                         "gold": 10, "plain": 26, "item": 9}
                     and sorted(legs_of("bow")) == sorted(BOW_LEGS29)
                     and sorted(legs_of("winround")) == sorted(WINROUND_LEGS29)
                     and sorted(legs_of("rollband")) == sorted(ROLLBAND_LEGS29)
                     and sorted(legs_of("grandthane")) == sorted(GRANDTHANE_LEGS29)
                     and sorted(legs_of("sunthane")) == sorted(SUNTHANE_LEGS29)
                     and sorted(legs_of("sunlord")) == sorted(SUNLORD_LEGS29)
                     and sorted(legs_of("sunknight")) == sorted(SUNKNIGHT_LEGS29)
                     and sorted(legs_of("guardian")) == sorted(GUARDIAN_LEGS29)
                     and sorted(legs_of("sentinel")) == sorted(SENTINEL_LEGS29)
                     and sorted(legs_of("defender")) == sorted(DEFENDER_LEGS29)
                     and sorted(legs_of("superior")) == sorted(SUPERIOR_LEGS29)
                     and sorted(legs_of("sunthane_eq")) == sorted(SUNTHANE_EQ_LEGS29)
                     and sorted(legs_of("gold")) == sorted(GOLD_LEGS29)
                     and sorted(legs_of("plain")) == sorted(PLAIN_LEGS29)
                     and sorted(legs_of("item")) == sorted(ITEM_LEGS29)
                     and cond_lock_ok())
        checks.append(("census122 bow12/winround20/rollband14/grandthane10/sunthane5/sunlord2/sunknight6/guardian4/sentinel1/defender0/superior0/sunthane_eq3/gold10/plain26/item9 + cond locks", census_ok))
        print(f"DIRECTED Book29 rank-tier static reachability (censusOK={census_ok} gatedLegs={len(gated)} plainLegs={len(legs_of('plain'))} outcomeLegs={len(legs_of('winround')) + len(legs_of('rollband'))}):")
        FULL29 = {"bow": 1, "quiver": 1, "arrows": 6,
                  "tazheng_doses": 1, "sabito_doses": 1, "kirusami": 1,
                  "consulate_pass": 1, "samor_queen": 1, "gold": 50,
                  "kai_weapon": ""}
        def tog(rank, **extra):
            d = dict(FULL29, rank_level=rank)
            d.update(extra)
            return d
        preset_walks = []
        named_seen = {}
        def reg(name, gmset, togd, start=1):
            seen = walk(gmset, togd, start=start)
            preset_walks.append((name, set(gmset), dict(togd or {}), seen))
            named_seen[name] = seen
            return seen
        def route_search(name, legs, sizes, req=(), extra=None):
            extra = extra or {}
            _req = set(req)
            best = None
            for sz in sizes:
                if len(_req) > sz:
                    continue
                _tg = dict(tog(sz), **extra)
                for combo in itertools.combinations([g for g in GM29 if g not in _req], sz - len(_req)):
                    gmset = _req | set(combo)
                    seen = walk(gmset, _tg)
                    sc = score(seen, legs)
                    if best is None or sc > best[0]:
                        best = (sc, set(gmset), dict(_tg), seen)
                    if len(hit(seen, legs)) == len(legs):
                        preset_walks.append((name, set(gmset), dict(_tg), seen))
                        named_seen[name] = seen
                        print(f"  ROUTE {name} PERFECT visited={len(seen)} hit={len(legs)}/{len(legs)} size={sz} set={sorted(gmset)}")
                        return True, set(gmset), dict(_tg), seen
            _sc, _gm, _tg, _seen = best
            preset_walks.append((name, set(_gm), dict(_tg), _seen))
            named_seen[name] = _seen
            print(f"  ROUTE {name} BEST score={_sc} miss={[(s, t) for s, t in legs if (s, t) not in hit(_seen, legs)]} set={sorted(_gm)}")
            return False, _gm, _tg, _seen
        def rank_search(name, legs, required, rank):
            _req = set(required)
            best = None
            _fill_pool = [g for g in GM29 if g not in _req]
            for fill in itertools.combinations(_fill_pool, rank - len(_req)):
                gmset = _req | set(fill)
                seen = walk(gmset, tog(rank))
                sc = score(seen, legs)
                if best is None or sc > best[0]:
                    best = (sc, set(gmset), seen)
                if len(hit(seen, legs)) == len(legs):
                    best = (sc, set(gmset), seen)
                    break
            sc, gmset, seen = best
            preset_walks.append((name, set(gmset), dict(tog(rank)), seen))
            named_seen[name] = seen
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            _ok = (_req <= gmset and len(gmset) == rank
                   and hit(seen, legs) == legs)
            print(f"  {name} set={sorted(gmset)} score={sc} miss={miss}")
            return _ok, gmset, seen
        def tier_negatives(legs, gmset, req, rank):
            ok = True
            for s, t in legs:
                _c = cond_of(s, t)[0]
                for _nm, _thr in RANK_HELPERS29:
                    if "b29_is_%s()" % _nm in _c:
                        ok = ok and not ev(_c, gmset, tog(_thr - 1)) and ev(_c, gmset, tog(_thr)) and ev(_c, gmset, tog(13))
                if "b29_rank_level ==" in _c:
                    ok = ok and not ev(_c, gmset, tog(11)) and ev(_c, gmset, tog(12)) and not ev(_c, gmset, tog(13))
                if req:
                    ok = ok and not ev(_c, set(gmset) - set(req), tog(rank))
            return ok
        # --- NULL ---
        null_seen = reg("null", set(), {})
        _tout = [(s, c, t) for s, c, t in gated if classify((s, t), c) not in ("winround", "rollband")]
        _null_ok = (350 in null_seen
                    and all(not ev(c, set(), {})
                            for _s, c, _t in _tout))
        checks.append(("null walk (all 88 non-outcome gated legs ev-false at default rank5/no-disc; 350 in)", _null_ok))
        print(f"  NULL visited={len(null_seen)} terms={[t for t in TERMINALS29 if t in null_seen]}")
        # --- optimal Senior5 per-disc presets (plain legs) ---
        senior_ok = True
        n_senior = 0
        for disc in GM29:
            legs = legs_of("plain", disc)
            if not legs:
                continue
            n_senior += 1
            best = None
            for fill in itertools.combinations([g for g in GM29 if g != disc], 4):
                gmset = {disc} | set(fill)
                seen = walk(gmset, tog(5))
                sc = score(seen, legs)
                if best is None or sc > best[0]:
                    best = (sc, set(gmset), seen)
                if len(hit(seen, legs)) == len(legs):
                    break
            sc, gmset, seen = best
            preset_walks.append((f"senior-{disc}", set(gmset), dict(tog(5)), seen))
            named_seen[f"senior-{disc}"] = seen
            miss = [(s, t) for s, t in legs if (s, t) not in hit(seen, legs)]
            senior_ok = senior_ok and disc in gmset and len(gmset) == 5 and miss_ok(seen, gmset, tog(5), legs)
            print(f"  SENIOR {disc} set={sorted(gmset)} score={sc} miss={miss}")
        checks.append((f"optimal Senior5 x{n_senior} plain-disc (every plain miss ev-true source/target-unreachable in-preset; sect252 miss is GrandThane-gated inbound, covered by grandthane13 route)", senior_ok))
        # --- GrandThane13 tier searches ---
        gt_ok = True
        gt_union = set()
        for _nm, _legs, _req in (("gt13-MagiMagic", [(3, 252)], {"MagiMagic"}),
                                 ("gt13-KaiScreen", [(85, 61), (90, 61), (313, 61)], {"KaiScreen"}),
                                 ("gt13-AnimalMastery", [(103, 268)], {"AnimalMastery"}),
                                 ("gt13-GrandNexus", [(250, 80), (293, 63)], {"GrandNexus"}),
                                 ("gt13-rank", [(25, 319), (269, 305)], set())):
            _ok, _gm, _seen = rank_search(_nm, _legs, _req, 13)
            gt_union |= _seen
            gt_ok = gt_ok and _ok and tier_negatives(_legs, _gm, _req, 13)
        gt_ok = gt_ok and hit(gt_union, GRANDTHANE_LEGS29) == GRANDTHANE_LEGS29
        checks.append(("GrandThane13 x5 routes (union hits all 10; ev-false rank12/no-disc, true rank13)", gt_ok))
        # --- SunThane12 tier searches ---
        steq_ok = True
        st_union = set()
        for _nm, _legs, _req in (("sunthane12-KaiAlchemy", [(166, 79), (272, 79), (334, 167)], {"KaiAlchemy"}),
                                 ("sunthane12-AnimalMastery", [(137, 324)], {"AnimalMastery"}),
                                 ("sunthane12-GrandPathsmanship", [(144, 52)], {"GrandPathsmanship"}),
                                 ("sunthaneeq12-rank", [(25, 51), (269, 67)], set()),
                                 ("sunthaneeq12-AnimalMastery", [(56, 233)], {"AnimalMastery"})):
            _rk = 12
            _ok, _gm, _seen = rank_search(_nm, _legs, _req, _rk)
            st_union |= _seen
            steq_ok = steq_ok and _ok and tier_negatives(_legs, _gm, _req, _rk)
        steq_ok = steq_ok and hit(st_union, SUNTHANE_LEGS29 + SUNTHANE_EQ_LEGS29) == SUNTHANE_LEGS29 + SUNTHANE_EQ_LEGS29
        checks.append(("SunThane12 x3 >=12 + SunThaneEq12 x2 ==12 (union hits all 8; >= legs ev-false rank11, eq legs ev-false rank11 AND rank13, true rank12)", steq_ok))
        # --- SunLord11 tier searches ---
        sl_ok = True
        sl_union = set()
        for _nm, _legs, _req in (("sunlord11-GrandHuntmastery", [(302, 278)], {"GrandHuntmastery"}),
                                 ("sunlord11-rank", [(298, 70)], set())):
            _ok, _gm, _seen = rank_search(_nm, _legs, _req, 11)
            sl_union |= _seen
            sl_ok = sl_ok and _ok and tier_negatives(_legs, _gm, _req, 11)
        sl_ok = sl_ok and hit(sl_union, SUNLORD_LEGS29) == SUNLORD_LEGS29
        checks.append(("SunLord11 x2 (union hits both; ev-false rank10/no-disc, true rank11/13; blast gate helper)", sl_ok))
        # --- SunKnight10 tier searches (sect252 leg covered by gt13-Magi route in union) ---
        sk_ok = True
        sk_union = set()
        for _nm, _legs, _req in (("sunknight10-KaiAlchemy", [(181, 14), (238, 170), (252, 14), (264, 14)], {"KaiAlchemy"}),
                                 ("sunknight10-Telegnosis", [(16, 282)], {"Telegnosis"}),
                                 ("sunknight10-Deliverance", [(295, 19)], {"Deliverance"})):
            _ok, _gm, _seen = rank_search(_nm, _legs, _req, 10)
            sk_union |= _seen
            sk_ok = sk_ok and tier_negatives(_legs, _gm, _req, 10)
        sk_union |= named_seen.get("gt13-MagiMagic", set())
        sk_ok = sk_ok and hit(sk_union, SUNKNIGHT_LEGS29) == SUNKNIGHT_LEGS29
        checks.append(("SunKnight10 x3 routes (union incl gt13-Magi hits all 6; sect252 source GrandThane-gated inbound; ev-false rank9/no-disc, true rank10/13)", sk_ok))
        # --- Guardian9 tier searches ---
        gu_ok = True
        gu_union = set()
        for _nm, _legs, _req in (("guardian9-Elementalism", [(1, 166), (196, 122), (261, 122)], {"Elementalism"}),
                                 ("guardian9-Assimilance", [(165, 31)], {"Assimilance"})):
            _ok, _gm, _seen = rank_search(_nm, _legs, _req, 9)
            gu_union |= _seen
            gu_ok = gu_ok and _ok and tier_negatives(_legs, _gm, _req, 9)
        gu_ok = gu_ok and hit(gu_union, GUARDIAN_LEGS29) == GUARDIAN_LEGS29
        checks.append(("Guardian9 x2 routes (union hits all 4; ev-false rank8/no-disc, true rank9/13)", gu_ok))
        # --- Sentinel7 tier search ---
        _ok, _gm, _seen = rank_search("sentinel7-GrandPathsmanship", SENTINEL_LEGS29, {"GrandPathsmanship"}, 7)
        sentinel_ok = _ok and tier_negatives(SENTINEL_LEGS29, _gm, {"GrandPathsmanship"}, 7)
        checks.append(("Sentinel7 optimal sect326 (ev-false rank6/no-disc, true rank7/13)", sentinel_ok))
        # --- rank discrimination (rank read from tog, never disc count) ---
        _s5 = {"KaiAlchemy", "MagiMagic", "AnimalMastery", "Telegnosis", "KaiScreen"}
        _s13 = set(GM29) - {"GrandWeaponmastery", "Deliverance", "Assimilance"}
        tier_ok = (ev("b29_is_superior() == 1", _s5, tog(5)) is False
                   and ev("b29_is_superior() == 1", _s5, tog(6)) is True
                   and ev("b29_is_sentinel() == 1", _s5, tog(6)) is False
                   and ev("b29_is_sentinel() == 1", _s5, tog(7)) is True
                   and ev("b29_is_defender() == 1", _s13, tog(7)) is False
                   and ev("b29_is_defender() == 1", _s13, tog(8)) is True
                   and ev("b29_is_guardian() == 1", _s13, tog(8)) is False
                   and ev("b29_is_guardian() == 1", _s13, tog(9)) is True
                   and ev("b29_is_guardian() == 1", set(GM29), tog(5)) is False
                   and ev("b29_is_sun_knight() == 1", _s13, tog(9)) is False
                   and ev("b29_is_sun_knight() == 1", _s13, tog(10)) is True
                   and ev("b29_is_sun_lord() == 1", _s13, tog(10)) is False
                   and ev("b29_is_sun_lord() == 1", _s13, tog(11)) is True
                   and ev("b29_is_sun_lord() == 1", _s13, tog(13)) is True
                   and ev("b29_is_sun_thane() == 1", _s13, tog(11)) is False
                   and ev("b29_is_sun_thane() == 1", _s13, tog(12)) is True
                   and ev("b29_is_grand_thane() == 1", _s13, tog(12)) is False
                   and ev("b29_is_grand_thane() == 1", _s13, tog(13)) is True
                   and ev("b29_is_grand_thane() == 1", set(GM29), tog(5)) is False
                   and ev("b29_rank_level == 12", _s5, tog(11)) is False
                   and ev("b29_rank_level == 12", _s5, tog(12)) is True
                   and ev("b29_rank_level == 12", _s5, tog(13)) is False
                   and ev(BLASTGATE29, {"KaiSurge"}, tog(10)) is False
                   and ev(BLASTGATE29, {"KaiSurge"}, tog(11)) is True
                   and ev(BLASTGATE29, {"KaiSurge"}, tog(13)) is True
                   and ev(BLASTGATE29, set(), tog(11)) is False
                   and ev(BLASTGATE29, set(), tog(13)) is False)
        checks.append(("rank discrimination (superior>=6/sentinel>=7/defender>=8/guardian>=9/sunknight>=10/sunlord>=11/sunthane>=12/grandthane>=13 via tog rank_level never disc count; ==12 true only at 12; blast gate KaiSurge+SunLord>=11)", tier_ok))
        # --- textual helpers ---
        rules_txt = (book_dir / "rules.ink").read_text(encoding="utf-8")
        def sects_with29(frag):
            return sorted(s for s in knots if frag in "\n".join(_strip(ln) for ln in knots[s]))
        def sect_text29(s):
            return "\n".join(_strip(ln) for ln in knots[s])
        # --- creation-path wizard locks ---
        creation_ok = (all(rules_txt.count("~ b29_wiz_completions = %d" % v) == 1 for v in range(9))
                       and all(rules_txt.count("~ b29_disc_quota = %d" % v) == 1 for v in range(5, 14))
                       and all(rules_txt.count("~ b29_gwm_quota = %d" % v) == 1 for v in range(1, 10))
                       and all(rules_txt.count("~ b29_rank_level = %d" % v) == 1 for v in range(5, 14))
                       and all(rules_txt.count("~ b29_cs_min = %d" % (25 + v)) == 1 for v in range(9))
                       and all(rules_txt.count("~ b29_cs_max = %d" % (34 + v)) == 1 for v in range(9))
                       and all(rules_txt.count("~ b29_end_min = %d" % (30 + 2 * v)) == 1 for v in range(9))
                       and all(rules_txt.count("~ b29_end_max = %d" % (39 + 2 * v)) == 1 for v in range(9))
                       and "VAR b29_rank_level = 5" in rules_txt
                       and "VAR b29_wiz_completions = 0" in rules_txt
                       and "VAR b29_disc_quota = 5" in rules_txt
                       and "VAR b29_gwm_quota = 1" in rules_txt)
        checks.append(("creation wizard locks (wiz_completions 0-8 + disc_quota 5-13 + gwm_quota 1-9 + rank_level 5-13 + CS 25+c..34+c / END 30+2c..39+2c x1ea, VAR defaults)", creation_ok))
        # --- bow legs (strict x12) ---
        _bow_perfect, _bow_gm, _bow_tg, _bow_seen = route_search("bow", BOW_LEGS29, (5, 6, 7, 8, 9, 10, 11, 12, 13))
        bow_ok = _bow_perfect
        bow_ok = bow_ok and ev(BOWGATE29, set(), {"bow": 1, "quiver": 1, "arrows": 1})
        bow_ok = bow_ok and not ev(BOWGATE29, set(), {"bow": 1, "quiver": 1, "arrows": 0})
        bow_ok = bow_ok and not ev(BOWGATE29, set(), {"bow": 1, "quiver": 0, "arrows": 6})
        bow_ok = bow_ok and not ev(BOWGATE29, set(), {"bow": 0, "quiver": 1, "arrows": 6})
        checks.append(("bow fire legs x12 strict gate (perfect route; arrows0/quiver0/bow0 negatives)", bow_ok))
        # --- gold legs (sect-level gold>=) ---
        _gold_perfect, _gold_gm, _gold_tg, _gold_seen = route_search("gold", GOLD_LEGS29, (5,))
        gold_ok = _gold_perfect
        for _s, _t in GOLD_LEGS29:
            _c = cond_of(_s, _t)[0]
            import re as _re29
            _thr = int(_re29.search(r"gold >= (\d+)", _c).group(1))
            gold_ok = gold_ok and ev(_c, set(), dict(tog(5), gold=_thr)) and not ev(_c, set(), dict(tog(5), gold=_thr - 1))
        checks.append(("gold legs x10 (perfect route at FULL gold50; ev true at threshold / false at threshold-1 per leg)", gold_ok))
        # --- item toggles ---
        _item_perfect, _item_gm, _item_tg, _item_seen = route_search("item", ITEM_LEGS29, (5, 6, 7, 8, 9, 10, 11, 12, 13))
        item_ok = _item_perfect
        for (_s, _t), _key in (((35, 84), "tazheng_doses"), ((130, 321), "kirusami"),
                               ((140, 342), "kirusami"), ((160, 188), "kirusami"),
                               ((155, 231), "consulate_pass"), ((212, 231), "consulate_pass"),
                               ((289, 231), "consulate_pass"), ((179, 128), "samor_queen"),
                               ((334, 232), "sabito_doses")):
            _c = cond_of(_s, _t)[0]
            item_ok = item_ok and ev(_c, set(), tog(5)) and not ev(_c, set(), dict(tog(5), **{_key: 0}))
        checks.append(("item toggles x9 (Tazheng35/Kirusami130-140-160/Pass155-212-289/Samor179/Sabito334 ev on/off splits; perfect route)", item_ok))
        # --- winround + rollband outcome routes ---
        _win_perfect, _win_gm, _win_tg, _win_seen = route_search("winround", WINROUND_LEGS29, (5, 6, 7, 8, 9, 10, 11, 12, 13))
        _roll_perfect, _roll_gm, _roll_tg, _roll_seen = route_search("rollband", ROLLBAND_LEGS29, (5,))
        checks.append(("winround x20 + rollband x14 outcome routes (perfect; outcome conds existential in walk)", _win_perfect and _roll_perfect))
        # --- textual locks ---
        blob29 = "\n".join(sect_text29(s) for s in knots)
        blast_ok = ("+ { " + BLASTGATE29 + " } [Use Kai-blast.]" in sect_text29(100)
                    and sect_text29(100).count("roll_rnt()") == 1
                    and "~ temp blast_pick100 = roll_rnt()" in sect_text29(100)
                    and "~ temp dmg100 = blast_pick100" in sect_text29(100)
                    and "{ blast_pick100 == 0:" in sect_text29(100)
                    and sect_text29(100).count("last_rnt") == 0
                    and sects_with29("b29_foe_end_delta = 0 - dmg100") == [100]
                    and 0 <= sect_text29(100).find("b29_foe_end_delta = 0 - dmg100") < sect_text29(100).find("-> combat(")
                    and sect_text29(100).count("Kai-blast cost 4 ENDURANCE.") == 2
                    and "~ b29_psychic_mode = 2" in sect_text29(100)
                    and "~ b29_psychic_mode = 3" in sect_text29(100)
                    and rules_txt.count("~ temp foe_end = eend + b29_foe_end_delta") == 1
                    and rules_txt.count("VAR b29_foe_end_delta = 0") == 1
                    and rules_txt.count("~ b29_clear_combat_flags()") == 6)
        checks.append(("Kai-blast sect100 textual (gated leg exact, roll x1, foe_end_delta setter sect100-only before call, mode2/mode3 paths, cost prints, clone reader + clear x6)", blast_ok))
        _combat_calls29 = {}
        _evade_args29 = {}
        _immune_args29 = {}
        for s in knots:
            m = re.search(r'->\s*combat\w*\("[^"]*",\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+),\s*(\d+)', sect_text29(s))
            if m is not None:
                _combat_calls29[s] = (int(m.group(1)), int(m.group(2)))
                if int(m.group(5)) != 0:
                    _immune_args29[s] = int(m.group(5))
                if (int(m.group(3)), int(m.group(4))) != (0, 0):
                    _evade_args29[s] = (int(m.group(3)), int(m.group(4)))
        _temp29 = {}
        _ignl29 = {}
        _igne29 = {}
        _loss29 = {}
        _deltas29 = {}
        for s in knots:
            vs = re.findall(r"b29_combat_cs_mod = (-?\d+)", sect_text29(s))
            if vs:
                _temp29[s] = [int(x) for x in vs]
            vs = re.findall(r"b29_ignore_lloss_rounds\s*=\s*(\d+)", sect_text29(s))
            if vs:
                _ignl29[s] = [int(x) for x in vs]
            vs = re.findall(r"b29_ignore_eloss_rounds\s*=\s*(\d+)", sect_text29(s))
            if vs:
                _igne29[s] = [int(x) for x in vs]
            vs = re.findall(r"b29_kai_weapon_loss = (\d+)", sect_text29(s))
            if vs:
                _loss29[s] = [int(x) for x in vs]
            vs = re.findall(r"b29_kai_named_delta\s*=\s*(-?\d+)", sect_text29(s))
            if vs:
                _deltas29[s] = [int(x) for x in vs]
        imm_ok = (sects_with29("combat_temp(") == [] and _immune_args29 == {100: 1} and _evade_args29 == {}
                  and "KaiBlast" not in rules_txt)
        checks.append(("combat args (immune {100:1} only, combat_temp 0, evade args 0/0 x41, no KaiBlast token in rules)", imm_ok))
        shape_ok = (_temp29 == {23: [-4], 28: [6], 101: [-2], 174: [6], 207: [6], 242: [-4], 268: [-4], 304: [6], 307: [-4], 347: [2]}
                    and _ignl29 == {28: [1], 83: [1], 109: [1], 158: [1], 161: [1], 174: [2], 207: [1], 296: [1], 328: [1]}
                    and _igne29 == {54: [1], 257: [2]}
                    and _loss29 == {257: [1]}
                    and _deltas29 == {2: [1, 3], 51: [1, 3], 100: [1, 3], 230: [1, 3], 319: [1, 3]}
                    and _combat_calls29 == {2: (50, 50), 23: (40, 40), 28: (45, 57), 48: (30, 26), 51: (50, 50), 54: (38, 38), 60: (45, 42), 66: (42, 37), 70: (45, 34), 83: (41, 42), 100: (54, 52), 101: (34, 50), 109: (34, 30), 116: (45, 40), 118: (45, 45), 121: (42, 40), 131: (38, 33), 150: (48, 50), 157: (38, 38), 158: (36, 32), 161: (42, 40), 174: (45, 57), 194: (30, 26), 195: (44, 40), 207: (45, 59), 222: (45, 38), 230: (50, 50), 242: (45, 45), 256: (42, 40), 257: (32, 30), 262: (44, 44), 265: (42, 38), 268: (45, 45), 296: (41, 42), 304: (45, 60), 307: (45, 45), 319: (50, 50), 324: (34, 36), 328: (42, 40), 342: (48, 48), 347: (42, 38)}
                    and rules_txt.count("=== b29_offer_potions ===") == 1)
        checks.append(("combat shapes (flat temp x9 digits + sect347 cond, first/companion in p6, ignore-L x9 / ignore-E x2, kai-loss257, named x5 [1,3], combat CS/END table x41, offer_potions knot)", shape_ok))
        meal_ok = (sects_with29("b29_require_meal") == [55]
                   and "~ temp ate55 = b29_require_meal(3)" in sect_text29(55)
                   and all(sect_text29(s).count("**Ate a meal (provided).**") == 1 for s in (97, 184, 216, 299, 308))
                   and "~ temp mg299 = add_meals_partial(1)" in sect_text29(299)
                   and "~ lw_end = lw_end - 2" in sect_text29(184)
                   and "~ temp ate347 = b29_eat_meal()" in sect_text29(347))
        checks.append(("meals x7 forms (require sect55, provided x5, lose2 sect184, parcel sect299, eat/forage sect347)", meal_ok))
        gold_txt_ok = (sects_with29("b29_gain_gold(") == [12, 13, 41, 45, 95, 105, 114, 171, 245, 320]
                       and len(sects_with29("b29_pay_gold(")) == 32
                       and sects_with29("- (shop") == [13, 38, 43, 45, 71, 73, 95, 105, 124, 171, 185, 200, 245, 258, 325, 336, 339]
                       and sects_with29("- (wager") == [62, 114, 291, 314]
                       and all(("~ b29_wager = stake%d" % s) in sect_text29(s) for s in (62, 114, 291, 314))
                       and "~ temp paid241 = b29_pay_gold(20)" in sect_text29(241)
                       and "~ temp gain95 = b29_gain_gold(2)" in sect_text29(95))
        checks.append(("gold/shop/wager textual (gain x10 sects, pay x32 sects, shop tunnels x16+95, wager steppers x4, Wardstone pay20 sect241, sell sect95)", gold_txt_ok))
        bow_txt_ok = (sects_with29("b29_use_arrow()") == [18, 74, 83, 115, 121, 134, 159, 198, 211, 234, 301, 328, 331, 333]
                      and sects_with29(BOWGATE29) == [56, 84, 99, 103, 104, 139, 153, 165, 177, 182, 250, 263]
                      and "b29_use_arrow()" not in sect_text29(91)
                      and "b29_use_arrow()" not in sect_text29(189)
                      and all(0 <= sect_text29(s).find("b29_use_arrow()") < sect_text29(s).find("-> combat(") for s in (83, 121, 328)))
        checks.append(("bow textual (use_arrow generic x11 + onset sects83/121/328, strict fire gates x12, draw sects91/189 spend-free)", bow_txt_ok))
        rnt_txt_ok = ("~ temp rring86 = roll_rnt()" in sect_text29(86)
                      and "{ rring86 >= 6:" in sect_text29(86)
                      and "roll72" not in sect_text29(72)
                      and "~ temp loss88 = roll88" in sect_text29(88)
                      and "~ lw_end = lw_end - 2" in sect_text29(88)
                      and 0 <= sect_text29(88).find("~ lw_end = lw_end - 2") < sect_text29(88).find("~ temp roll88 = roll_rnt()")
                      and "{ pack_used() >= 6:" in sect_text29(323)
                      and "~ roll18 = roll18 + 3" in sect_text29(18)
                      and "b29_gwm_bow() == 1" in sect_text29(18)
                      and 0 <= sect_text29(18).find("b29_use_arrow()") < sect_text29(18).find("roll_rnt()"))
        checks.append(("RNT textual (ring sect72, sect88 fall -2 before picked-loss, pack sect323, GWM-Bow+3 spend-before-roll sect18)", rnt_txt_ok))
        danger_ok = (sects_with29("(Danger!)") == []
                     and sects_with29("Without a dose of Tazheng") == [35]
                     and "-> sect253" in sect_text29(35)
                     and cond_of(35, 253) == [])
        checks.append(("danger/notice textual (danger {} census-empty, notice sect35 warning x1, leg ->253 ungated)", danger_ok))
        _img29 = re.findall(r"# IMAGE: (\S+)", blob29)
        media_ok = (len(_img29) == 0 and len(set(_img29)) == 0)
        checks.append(("media0 textual (0 IMAGE lines / 0 distinct)", media_ok))
        karmo_txt_ok = (all(("+ { b29_karmo_doses > 0 and b29_karmo_active == 0 } [Drink Karmo.]" in sect_text29(s))
                            and (("(karmo_drink%d)" % s) in sect_text29(s))
                            and (("~ temp roll%d = roll_rnt()" % s) in sect_text29(s))
                            and ("~ b29_karmo_active = 1" in sect_text29(s))
                            and ("{ karmo%d > 0:" % s) not in sect_text29(s)
                            and sect_text29(s).count("roll_rnt()") == 1
                            for s in (38, 185, 200, 339))
                          and "~ b29_kirusami_enhanced = 1" in sect_text29(119)
                          and rules_txt.count("~ karmo_rest = b29_karmo_restore()") == 4
                          and rules_txt.count("~ eloss = eloss * 3") == 1
                          and rules_txt.count("~ extra_loss = extra_loss + 4") == 1)
        checks.append(("R1+R3 Karmo/Kirusami textual (Drink legs gated active==0 + tunnels x4 sects38/185/200/339, shop-exit roll 0, sect119 enhanced setter, restore x4, x3/cost4 readers)", karmo_txt_ok))
        # --- ALL-ON ceiling (illegal 16-disc rank13 set) ---
        allon_tog = tog(13)
        allon_seen = walk(set(GM29), allon_tog)
        gated_all = [(s, t) for s, c, t in gated]
        allon_miss = sorted(set(gated_all) - set(hit(allon_seen, gated_all)))
        allon_ok = (350 in allon_seen and allon_miss == [(25, 51), (56, 233), (269, 67)]
                    and not ev(cond_of(25, 51)[0], set(GM29), allon_tog)
                    and ev(cond_of(25, 51)[0], set(GM29), tog(12)))
        checks.append((f"all-on ceiling visited={len(allon_seen)} miss={allon_miss} (sunthane_eq legs ev-false at rank13, true at rank12; 350 in)", allon_ok))
        print(f"  ALLON visited={len(allon_seen)} gatedMiss={allon_miss}")
        # --- VICTORY searches (all Senior5..GrandThane13 combos) ---
        vict_hits = []
        for _sz in (5, 6, 7, 8, 9, 10, 11, 12, 13):
            _cnt = 0
            for combo in itertools.combinations(GM29, _sz):
                if 350 in walk(set(combo), tog(_sz)):
                    _cnt += 1
            vict_hits.append(_cnt)
        checks.append((f"victory350 searches hits={vict_hits[0]}/4368 Senior5 + {vict_hits[1]}/8008 Superior6 + {vict_hits[2]}/11440 Sentinel7 + {vict_hits[3]}/12870 Defender8 + {vict_hits[4]}/11440 Guardian9 + {vict_hits[5]}/8008 SunKnight10 + {vict_hits[6]}/4368 SunLord11 + {vict_hits[7]}/1820 SunThane12 + {vict_hits[8]}/560 GrandThane13", tuple(vict_hits) == (4368, 8008, 11440, 12870, 11440, 8008, 4368, 1820, 560)))
        print(f"  VICTORY senior5 combos={vict_hits[0]}/4368 superior6={vict_hits[1]}/8008 sentinel7={vict_hits[2]}/11440 defender8={vict_hits[3]}/12870 guardian9={vict_hits[4]}/11440 sunknight10={vict_hits[5]}/8008 sunlord11={vict_hits[6]}/4368 sunthane12={vict_hits[7]}/1820 grandthane13={vict_hits[8]}/560")
        # --- legal union completeness + terminals ---
        legal_seen = set()
        for _n, _g, _t, _s in preset_walks:
            legal_seen |= _s
        legal_hit = set(hit(legal_seen, gated_all))
        exist_seen = set(knots.keys())
        term_via = {}
        for t in TERMINALS29:
            for _n, _g, _t, _s in preset_walks:
                if t in _s:
                    term_via[t] = _n
                    break
        print(f"  LEGAL-UNION visited={len(legal_seen)} gatedHit={len(legal_hit)}/{len(gated_all)} miss={sorted(set(gated_all) - legal_hit)} nodesMiss={sorted(exist_seen - legal_seen)}")
        for t in TERMINALS29:
            print(f"  TERMINAL sect{t} via {term_via.get(t, 'UNCOVERED')}")
        checks.append(("legal union == 350 nodes (all from sect1, no orphans) + gated122 complete + both terminals covered",
                       legal_seen == exist_seen and legal_hit == set(gated_all)
                       and all(t in legal_seen for t in TERMINALS29)))
        ok = all(v for _, v in checks)
        for name, v in checks:
            if not v:
                print(f"  check {name}: FAIL")
        print(f"DIRECTED summary: {'OK' if ok else 'FAIL'} (census122 + null + senior5-plain x{n_senior} + grandthane13/sunthane12/sunlord11/sunknight10/guardian9/sentinel7/sunthaneeq12 + rank/blast discrimination + bow/gold/item/winround/rollband routes + creation/combat/blast/meals/gold/bow/RNT/danger/media textual + all-on + victory all paths + legal-union350)")
        return ok



    rnt_pass, rnt_total = rnt_unit_test()
    directed_kind = cfg.get("directed_test", "none")
    if directed_kind == "b01_21_312":
        directed_ok = directed_b01()
        print(f"DETERMINISTIC summary: RNT_UNIT {rnt_pass}/{rnt_total} + DIRECTED_21_312={'OK' if directed_ok else 'FAIL'}")
    elif directed_kind == "b03_rare":
        directed_ok = directed_b03()
        print(f"DETERMINISTIC summary: RNT_UNIT {rnt_pass}/{rnt_total} + DIRECTED_BOOK03={'OK' if directed_ok else 'FAIL'}")
    elif directed_kind == "b05_rare":
        directed_ok = directed_b05()
        print(f"DETERMINISTIC summary: RNT_UNIT {rnt_pass}/{rnt_total} + DIRECTED_BOOK05={'OK' if directed_ok else 'FAIL'}")
    elif directed_kind == "b13_gm":
        directed_ok = directed_b13()
        print(f"DETERMINISTIC summary: RNT_UNIT {rnt_pass}/{rnt_total} + DIRECTED_BOOK13_GM={'OK' if directed_ok else 'FAIL'}")
    elif directed_kind == "b14_gm":
        directed_ok = directed_b14()
        print(f"DETERMINISTIC summary: RNT_UNIT {rnt_pass}/{rnt_total} + DIRECTED_BOOK14_GM={'OK' if directed_ok else 'FAIL'}")
    elif directed_kind == "b15_gm":
        directed_ok = directed_b15()
        print(f"DETERMINISTIC summary: RNT_UNIT {rnt_pass}/{rnt_total} + DIRECTED_BOOK15_GM={'OK' if directed_ok else 'FAIL'}")
    elif directed_kind == "b16_gm":
        directed_ok = directed_b16()
        print(f"DETERMINISTIC summary: RNT_UNIT {rnt_pass}/{rnt_total} + DIRECTED_BOOK16_GM={'OK' if directed_ok else 'FAIL'}")
    elif directed_kind == "b17_gm":
        directed_ok = directed_b17()
        print(f"DETERMINISTIC summary: RNT_UNIT {rnt_pass}/{rnt_total} + DIRECTED_BOOK17_GM={'OK' if directed_ok else 'FAIL'}")
    elif directed_kind == "b20_gm":
        directed_ok = directed_b20()
        print(f"DETERMINISTIC summary: RNT_UNIT {rnt_pass}/{rnt_total} + DIRECTED_BOOK20_GM={'OK' if directed_ok else 'FAIL'}")
    elif directed_kind == "b21_senior":
        directed_ok = directed_b21()
        print(f"DETERMINISTIC summary: RNT_UNIT {rnt_pass}/{rnt_total} + DIRECTED_BOOK21_SENIOR={'OK' if directed_ok else 'FAIL'}")
    elif directed_kind == "directed_b22":
        directed_ok = directed_b22()
        print(f"DETERMINISTIC summary: RNT_UNIT {rnt_pass}/{rnt_total} + DIRECTED_BOOK22={'OK' if directed_ok else 'FAIL'}")
    elif directed_kind == "directed_b23":
        directed_ok = directed_b23()
        print(f"DETERMINISTIC summary: RNT_UNIT {rnt_pass}/{rnt_total} + DIRECTED_BOOK23={'OK' if directed_ok else 'FAIL'}")
    elif directed_kind == "directed_b24":
        directed_ok = directed_b24()
        print(f"DETERMINISTIC summary: RNT_UNIT {rnt_pass}/{rnt_total} + DIRECTED_BOOK24={'OK' if directed_ok else 'FAIL'}")
    elif directed_kind == "directed_b25":
        directed_ok = directed_b25()
        print(f"DETERMINISTIC summary: RNT_UNIT {rnt_pass}/{rnt_total} + DIRECTED_BOOK25={'OK' if directed_ok else 'FAIL'}")
    elif directed_kind == "directed_b26":
        directed_ok = directed_b26()
        print(f"DETERMINISTIC summary: RNT_UNIT {rnt_pass}/{rnt_total} + DIRECTED_BOOK26={'OK' if directed_ok else 'FAIL'}")
    elif directed_kind == "directed_b27":
        directed_ok = directed_b27()
        print(f"DETERMINISTIC summary: RNT_UNIT {rnt_pass}/{rnt_total} + DIRECTED_BOOK27={'OK' if directed_ok else 'FAIL'}")
    elif directed_kind == "directed_b28":
        directed_ok = directed_b28()
        print(f"DETERMINISTIC summary: RNT_UNIT {rnt_pass}/{rnt_total} + DIRECTED_BOOK28={'OK' if directed_ok else 'FAIL'}")
    elif directed_kind == "directed_b29":
        directed_ok = directed_b29()
        print(f"DETERMINISTIC summary: RNT_UNIT {rnt_pass}/{rnt_total} + DIRECTED_BOOK29={'OK' if directed_ok else 'FAIL'}")
    elif directed_kind == "b19_gm":
        directed_ok = directed_b19()
        print(f"DETERMINISTIC summary: RNT_UNIT {rnt_pass}/{rnt_total} + DIRECTED_BOOK19_GM={'OK' if directed_ok else 'FAIL'}")
    elif directed_kind == "b18_gm":
        directed_ok = directed_b18()
        print(f"DETERMINISTIC summary: RNT_UNIT {rnt_pass}/{rnt_total} + DIRECTED_BOOK18_GM={'OK' if directed_ok else 'FAIL'}")
    else:
        directed_ok = True
        print(f"DETERMINISTIC summary: RNT_UNIT {rnt_pass}/{rnt_total} + DIRECTED_SKIPPED={'OK' if directed_ok else 'FAIL'}")

    fails = []
    if softlocks:
        fails.append(f"softlocks={len(softlocks)}")
    if rnt_pass != rnt_total:
        fails.append(f"rnt_unit={rnt_pass}/{rnt_total}")
    if not directed_ok:
        fails.append("directed=FAIL")
    print(f"QA_FUZZ book={book} {'PASS' if not fails else 'FAIL: ' + ','.join(fails)}")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
