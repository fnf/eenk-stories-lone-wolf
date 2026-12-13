# Book 20 — The Curse of Naar (20tcon)

Complete through P6 + QA-GATE + R1–R6 (see `decisions.log` p6-*/qa-*/r1-*/r2-*/r3-*/r4-*/r5-*/r6-*).
P1: combat26/RNT44 coded incl. Skarn-Ska combat_temp sects64/185/211,
numbered puzzle diverts 239->10, 297/338->57 (orphans 10/57 fed);
Sommerswerd +4 stacking toolkit +8 (total +12, user-locked ruling).
P2: gates/takes/Platinum/Gold-live (gated pre-census 44, portal pays
103:2/195:1/257:1/143:1/309:2, sects129/151 drains, 5 forced meals,
readability splits x11). P3: wizards (New 4-of-12, kit 4-of-10 with
Quarterstaff AND Broadsword; Veteran fixed-n=7 Sun Prince any-11-of-12
+ any-9 GWM, CS32-41/END44-53; Platinum in-book-only, no wizard
toggle) + loud meal prints + Curing tick left dormant (wired at R1).
P4: danger25/notice239 + media47 (20 ill + 27 small, 32 distinct;
qurtstff.png frontmatter-only, left unpacked) + bow-strict census.
P5: formal gate audit (gated130 = pre44 + new86), psychic immunity
THREE families (A except-blast/ray x11, C except-ray-only x3, B all
x4), Kai-ray coded (Sun Prince + KaiSurge, foe -15 / self -4,
END>10, once/combat), Sun Prince tier gates-only (sects146/228/329),
temp mods x14, undead/psychic doubles, ignore-rounds sect282,
threshold-stop sects64/185, Sommerswerd/Skarn-Ska (global +5) audits.
P6: final audit (`tools/enrich_p6.py`, audit-only, 833 checks at R6 + tunnel-sweep crashfix lock):
RNT_UNIT locks sects15/83 rnt_mix_skip + sects48/229/281/303
rnt_unit_loop_skip (44/44); qurtstff final unpacked; laumspur
threshold/ray omission held by parent ruling (tunnels x2 locked).
QA-GATE: `directed_b20` in shared `tools/qa/qa_fuzz.py`
(`directed_test "b20_gm"`: census134 exact at R4, 11 New4 + 11 Vet11
Sun-Prince-derived presets, rank discrimination, platinum/Skarn/
Somm/Sun-Prince/puzzle/live-Gold/bow/sect283/edged/END route
presets incl. Kai-ray textual locks, all-on ceiling, victory
searches, legal union 350 nodes / 134 gated / 21 terminals) and
Monte Carlo enabled with N2000 probes (`mc_expect` blocks26/knots26,
evAllow1/temp11/double1/thresh2, ALLOW26, timeouts+sword checks
True, evdead/shield/helm/waist held False; shared
`qa_montecarlo.py` additive h9 threshold-parser extension).
R1: numeric re-sweep vs source 0 discrepancies; Curing tick wired
x324 (healing 324/26 held); label-honesty renames x79. R4:
3 RNT mods restored (sects181/208/335), portal second-coin gold
gates sects143/257, print guards (sect315/48/129/151/307), label
sweep x28 (total renames 126). R5: re-audits clean
(numeric/prints/clones/wizard 0 live defects); label residuals x6
(sects63/58/290/41/265/261; total renames 132), doc hygiene. R6:
sect222/291 result arrow spends coded (p4), sect260 quiver grant
on Arrows take (p2, closes P4 LOUD edge), label residuals x2
(sects243/77; total renames 134). R2:
wizard-reset/clone/sequential audits clean. R3: deterministic
x2 builds + packaged snapshot; final JSON 920421B bf958428 (R6),
qa_full/qa_fuzz/qa_montecarlo PASS, B16–B19 regressions PASS.

## Building

```bash
PYTHON=py bash book20/build.sh
```

Pipeline (`book.json`): gen_crt -> ingest -> draft -> enrich_p1 ->
enrich_p2 -> enrich_p3 -> enrich_p4 -> enrich_p5 -> enrich_p6 ->
fix_bold_cond -> compile -> qa (qa_full + qa_fuzz + qa_montecarlo).
Without `inkcpp_cl` on PATH/`$INKCPP_CL` the `.bin` step WARNs and
keeps any stale `.bin` (build still RC0, `.json` always rebuilt).
For the device `.bin`, point `INKCPP_CL` at eenky's `inkcpp_cl.exe`
(e.g. `/tmp/eenky-ink-win/inkcpp_cl.exe`); add `--with-media`
(`.media` sidecar, 34 entries) and/or `--with-eenk` (`.eenk`
package) for SD install. `SOURCE_DATE_EPOCH=1700000000` pins
bin/zip timestamps for byte-identical packaged rebuilds.

Pack cap: `engine/toolkit.ink` `VAR pack_cap` defaults to 8 (Books 1-12);
this book's `b20_wiz_reset` sets `pack_cap = 10` on both wizard paths
before any pack offer (Weapons 2 / Special 12 / Gold 50 / Quiver 6
unchanged; dispatcher sets it at entry). See `decisions.log`
(`pack_cap`).

Key mechanics: Sun Prince tier (11 disciplines; Kai-ray is the one
mechanically coded tier power, all other Sun Prince improvements
narrative), live Gold Crowns (portal spends/gates/drains — B20
currency is live, unlike B19's inert gold), Platinum Amulet
in-book-only (gates sects50->180, 258/341->53; no wizard toggle),
Skarn-Ska (sect50 record +5 CS global, sect temps stack), Sommerswerd
+12 total while wielded, Curing +1 per non-combat section (R1),
forced meals x5 (Grand-Huntmastery-exempt).

## Inputs (local-only, never commit)

`../Materials/20 - The Curse of Naar/xhtml/en/xhtml/lw/20tcon/sect*.htm`
(350 sections, via `../download_books.sh`, gitignored) + EPUB fallback.
Override location with `$LONEWOLF_MATERIALS`.
Cover: no loose `cover.jpg` in materials root or source dir;
`cover_epub` 20tcon.epub (`cover_src` cover.jpg fallback name only;
draft extracts the EPUB cover at 480x800).

## Outputs

- `../engine/crt.ink` + `../engine/toolkit.ink` — shared engine (unchanged
  by this book; `gen_crt` regenerates `crt.ink` byte-identical).
- `rules.ink` — GrandMaster LIST 12 + Retained LIST + `b20_has_gm`/
  `b20_has_retained` + rank helpers (Guardian>=5 .. Sun Prince>=11) +
  `pack_used`/`add_pack` via `pack_cap` + combat clones (plain/temp/
  threshold, Kai-ray choice in all three) + psychic-immunity families +
  bonus helpers (Sommerswerd +4, Skarn-Ska +5) + cure/meal/gold/pack-loss
  helpers + both wizard paths (New 4-of-12 kit 4-of-10; Veteran Sun
  Prince any-11 + GWM any-9).
- Generated `book20_full.ink`/`.json`/`.bin` (+ `.media`/`.eenk` sidecars
  when packaged) under `build/full/` — gitignored, never commit.
- `ingest_output/` — gitignored ingest metadata (no prose).
