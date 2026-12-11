#!/usr/bin/env python3
"""Unified P8 QA — structural only, NEVER prints prose. Book-1-only behaviour.

Shared code gated by per-book config: books with p8_enabled=false print SKIP
and exit 0. Toolkit/CRT paths come from the book config (default
bookNN/toolkit.ink) so a later engine/ move is a config change.
Exit 0 pass/SKIP, 1 fail, 2 usage/env error.
"""
import argparse
import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import _common


def main():
    ap = argparse.ArgumentParser(description="unified qa_p8 (book-1-only behaviour)")
    _common.add_book_args(ap)
    args = ap.parse_args()
    book_dir = _common.resolve_book_dir(args, __file__)
    cfg = _common.load_qa_config(book_dir)
    book = cfg.get("book", "?")
    if not cfg.get("p8_enabled", False):
        print(f"BOOK {book} P8 SKIP (book-1-only checks; no gate for this book)")
        sys.exit(0)
    print(f"BOOK {book} dir={book_dir.name}")
    full = book_dir / "build" / "full"
    toolkit_cfg = cfg.get("toolkit_path", ["../engine/toolkit.ink", "rules.ink"])
    if isinstance(toolkit_cfg, str):
        toolkit_cfg = [toolkit_cfg]
    toolkits = [book_dir / p for p in toolkit_cfg]
    crt_p = book_dir / cfg.get("crt_path", "../engine/crt.ink")
    main_p = full / ("book%s_full.ink" % book)
    chunks = _common.chunk_paths(book_dir)
    fails = []

    def check(name, ok, detail=""):
        print(f"{'PASS' if ok else 'FAIL'} {name} {detail}")
        if not ok:
            fails.append(name)

    for toolkit in toolkits:
        if not toolkit.exists():
            print(f"ERROR missing toolkit: {toolkit}", file=sys.stderr)
            sys.exit(2)
    tk = "\n".join(t.read_text(encoding="utf-8") for t in toolkits)
    crt = crt_p.read_text(encoding="utf-8") if crt_p.exists() else ""
    main = main_p.read_text(encoding="utf-8") if main_p.exists() else ""
    for nm, txt in (("toolkit", tk), ("crt", crt), ("main", main)):
        n = len(re.findall(r"//\s*TODO\(", txt))
        check(f"S1 TODO {nm}", n == 0, f"count={n}")
    choice_lbl = re.compile(r"^\s*\+\s*(?:\{[^}]*\}\s*)*\[(.*?)\]", re.M)
    longs = [x for x in choice_lbl.findall(tk) if len("[" + x + "]") > 90]
    check("S1 toolkit labels", len(longs) == 0, f"long={len(longs)}")
    for offer in ["offer_pack", "offer_meals", "offer_laumspur_pickup", "offer_vordak", "offer_weapon"]:
        m = re.search(rf"=== {offer}.*?(?==== |\Z)", tk, re.S)
        if m:
            nstatic = len(re.findall(r"^\s*\+", m.group(0), re.M))
            print(f"INFO {offer} static_choices={nstatic}")
    check("S1 game_over DONE", "-> DONE" in tk, "")
    check("S1 main start", "-> new_character ->" in main and "-> sect1" in main, "")
    check("S1 main intro", "=== book_intro ===" in main and "-> book_intro" in main and "Begin your journey." in main and "=== story_so_far ===" in main and "-> story_so_far" in main and "+ [The Story So Far.]" not in main, "")
    _seg8 = main.split("=== book_intro ===", 1)[1].split("===", 1)[0] if "=== book_intro ===" in main else ""
    _first8 = next((ln.strip() for ln in _seg8.splitlines() if ln.strip()), "")
    check("S1 title bold", _first8.startswith(chr(123) + chr(34) * 2 + chr(125) + "**"), "")
    tail350 = chunks[2].read_text(encoding="utf-8").split("=== sect350 ===")[1:]
    check("S3 victory BACK", "Press BACK" in "".join(tail350), "sect350")
    check("S3 game_over BACK", "press back" in tk.lower(), "toolkit game_over")
    jf = full / cfg.get("full_json", "book%s_full.json" % book)
    if jf.exists():
        b = jf.stat().st_size
        over = b - 400 * 1024
        print(f"INFO size JSON={b} ({b / 1024:.1f}KB) SRAM400KB delta={over:+d} {'OVER-WARN' if over > 0 else 'fits'}")
        print(f"INFO size est .bin ~{b * 0.81 / 1024:.0f}KB vs cache 3.375MB fits")
        d = json.loads(jf.read_text(encoding="utf-8-sig"))
        check("S2 JSON keys", set(d.keys()) >= {"inkVersion", "root", "listDefs"}, f"keys={list(d.keys())}")
    else:
        check("S2 JSON exists", False, "missing")
    knot_re = _common.KNOT_RE
    knots = {}
    for p in chunks:
        cur = None
        for raw in p.read_text(encoding="utf-8").splitlines():
            m = knot_re.match(raw.strip())
            if m:
                cur = int(m.group(1))
                knots[cur] = []
                continue
            if cur is not None:
                knots[cur].append(raw)

    def body_chars(lines):
        c = 0
        for ln in lines:
            s = ln.strip()
            if not s or s.startswith(("~", "{", "}", "-", "+", "#", "/", "->")):
                continue
            c += len(s) + 1
        return c

    long20 = sorted([(s, round(body_chars(v) / 60, 1)) for s, v in knots.items() if body_chars(v) / 60 > 20], key=lambda x: -x[1])
    print(f"INFO S4 >20w count={len(long20)} list={long20}")
    check("S4 longknot matches log", {s for s, _ in long20} >= {7, 131, 349, 350}, f"got={[s for s, _ in long20]}")
    over30 = []
    for s, v in knots.items():
        w = body_chars(v) / 60
        nch = sum(1 for ln in v if ln.strip().startswith("+"))
        total = w + nch * 1.5
        if total > 30:
            over30.append((s, round(total, 1), round(w, 1), nch))
    over30.sort(key=lambda x: -x[1])
    print(f"INFO S4 body+choices>30 count={len(over30)} list={over30[:10]}")
    all_chunks = "".join(p.read_text(encoding="utf-8") for p in chunks)
    n_strip = all_chunks.count("~ healing_potion = 0")
    print(f"INFO S5 healing_potion=0 sites={n_strip} (want >=6: 5 strips + 188)")
    check("S5 strips healing reset", n_strip >= 6, f"count={n_strip}")
    m236 = re.search(r"=== sect236 ===.*?(?==== |\Z)", all_chunks, re.S)
    check("S5 236 floor", m236 and "lw_cs < 0" in m236.group(0), "")
    m_meals = re.search(r"=== offer_meals.*?(?==== |\Z)", tk, re.S).group(0)
    check("S5 meals no quest swap", not any(q in m_meals for q in ["pack ? GoldenKey", "pack ? SilverKey", "pack ? VordakGem"]), "")
    for o in ["offer_pack", "offer_laumspur_pickup", "offer_vordak"]:
        mo = re.search(rf"=== {o}.*?(?==== |\Z)", tk, re.S).group(0)
        check(f"S5 {o} Swap-Meal", "[Swap Meal]" in mo, "")
    # r12 deferred QA asserts (Dec 11): strips preserve gold/special
    # (pack/weapons/meals/backpack cleared, pouch+Specials untouched),
    # and the two single-inbound targets stay single-inbound.
    _strip_bad = [sid for sid in (162, 174, 205, 258, 294)
                  if sid not in knots or re.search(r"~\s*(?:temp\s+)?(?:gold|special)\s*=",
                                                    "\n".join(knots[sid]))]
    check("S5 strips preserve gold/special", not _strip_bad, f"bad={_strip_bad}")
    _inb = {}
    for _ln in all_chunks.splitlines():
        if _ln.strip().startswith("//"):
            continue
        for _tgt in (12, 46):
            if re.search(rf"->\s*sect{_tgt}\b", _ln):
                _inb[_tgt] = _inb.get(_tgt, 0) + 1
    check("S5 single-inbound 12/46", _inb == {12: 1, 46: 1}, f"got={_inb}")
    check("S5 vordak labels", "[Swap VordakGem2]" not in tk and "[Swap VordakGem]" not in tk, "")
    for mk in ["P8: stack-based", "P8: dead/active guards", "P8: duplicate", "P8: non-positive", "P8: 3rd add",
               "P8: prefer dropping non-WS", "P8: free Hunting", "P8: dead + full-END", "P8: clamp max_rounds",
               "P8: callers offer before EACH", "P8: quest items", "P8: Healing Potion pickup helper", "P8: full reset"]:
        check(f"S5 marker {mk[:30]}", mk in tk, "")
    n_clear = tk.count("~ clear_potion()")
    n_sup = tk.count("~ suppress_unarmed = 0")
    print(f"INFO suppress: clears={n_clear} resets={n_sup}")
    check("S5 suppress auto-clear", n_clear == 8 and n_sup >= 8, f"clear={n_clear} sup={n_sup}")
    multi = []
    for s, v in knots.items():
        if "\n".join(v).count("-> offer_potion ->") >= 2:
            multi.append(s)
    check("S5 potion multi-offer", sorted(multi) == [112, 136, 138, 180, 253, 260, 336], f"got={sorted(multi)}")
    print(f"P8 QA {'PASS' if not fails else 'FAIL: ' + ','.join(fails)}")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
