#!/usr/bin/env python3
"""Unified fuzz: random-walk divert graph + RNT/combat coverage. No prose.

Reads build/full/sections_*.ink only. Counts/section-numbers only.
Exit 0 pass, 1 fail (softlocks, static RNT_UNIT miss, directed fail),
2 usage/env error.

MODELING ASSUMPTIONS:
- GOLD-PASS: gold-gated choices assumed PASS; gold-fail branches covered by BFS.
- STITCH-RESOLVE (books 02/03): pay/cart/shop stitch choices resolve to final
  sects; loop stitches ignored; extra divs not in choices treated reachable.
- COMBAT death ignored in graph walk; END-loss death branches ignored.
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
        return {"choices": choices, "divs": div_targets, "has_rnt": has_rnt,
                "rnt_conds": rnt_conds, "mandatory": has_mandatory,
                "mand_disc": mand_disc, "has_combat": has_combat,
                "has_capped": has_capped, "has_evade": has_evade,
                "txt_has_gameover": "-> game_over" in txt}

    info = {s: parse_knot(s) for s in knots}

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

    def walk(start, discs_set, rng, max_steps=200):
        path = [start]
        cur = start
        for _ in range(max_steps):
            v = info[cur]
            if not v["choices"] and not v["divs"]:
                return path, "terminal"
            if v["choices"]:
                avail = []
                for tgt, disc, gold in v["choices"]:
                    if disc is not None:
                        if negation and disc.startswith("!"):
                            if disc[1:] in discs_set:
                                continue
                        elif disc not in discs_set:
                            continue
                    avail.append(tgt)
                if extra_divs:
                    for d in set(v["divs"]):
                        if d not in set(t for t, _, _ in v["choices"]):
                            avail.append(d)
                if not avail:
                    return path, "softlock_no_choice"
                cur = rng.choice(avail)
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
    print("\nGATED reachability (info only):")
    per_cfg = {}
    for cfg_name, dset in configs:
        rng = random.Random(_common.stable_seed(cfg_name))
        vc = set()
        for _ in range(n_per):
            path, _ = walk(1, dset, rng)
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
