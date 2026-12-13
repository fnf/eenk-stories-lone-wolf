# Book 19 — Wolf's Bane (19wb)

P0: scaffold (Book 18 pattern) + P1 combat/RNT/puzzle overrides
(`tools/enrich_p1.py`, 32 combats verified plain at P1 -- temps/
psychic/Somm/cannot-evade deferred, coded P5/P6; 46 RNT incl. sect72
loud pick-by-text + sect120 4-way bands, GWM-Bow sect87; 6 numbered
puzzle diverts 18/320->23, 177->130, 210->10, 251->64, 252->60 --
the 5 puzzle-answer orphans gained inbounds here). P2:
gates/takes/meals/losses (`tools/enrich_p2.py`, TODO 124->19; Platinum
Amulet sect1 gate + sect302 forced record, armoury sect149 rack,
Naphtha/Iron Disc chains, takes/forced/erases, uncoded losses +
survivor prints x38, restored sects30/104/216, 5 forced GH-exempt
meals + 2 meal gains, readability splits sects80/112/238/251/300/323;
gold TODOs all FP -- B19 has 0 Gold Crown transactions and 0 Lune
sects, so the B18 gold/shop/confiscation/Lune layer was dropped
wholesale) + `rules.ink` P2 toggles + Grand Crown helper.
P3: wizards + meal/restore upgrades (`tools/enrich_p3.py` 5 hunted
meal prints loud + actual-delta restores sects30/104/216/341;
`rules.ink` New 4-of-12 with Broadsword-in kit (4-of-9, Quarterstaff
out) + Veteran fixed-n=6 Grand Crown any-10/GWM8 CS31-40/END42-51
with Platinum Vet-only toggle and parity offers removed; Curing
tick not coded, dormant fn retained). P4: danger/notice + media +
bow-strict (`tools/enrich_p4.py`: danger legs at P4 sects18/75/177/252/340
ungated-coded {(18:242), (75:221), (177:269), (252:303), (340:221)} (final
danger3 {(18:242),(177:269),(252:303)} after R1 capped sects75/340),
notice 0, media 41 placements/34 distinct (20 ill + 21 small inserts),
bow census 57 with pure-fire BOW1 x6 + BOW2 x2 and arrival erases x6
(targets 87/106/136x2/138/196/209), combo legs deferred P5;
`rules.ink` unchanged, helpers from P1/P3). P5: formal
discipline-gate audit + deferred combat mechanics
(`tools/enrich_p5.py`: gated census 94 = plain29/tier33+below-comp6/
combo-bow6/Somm5/item4/weapon3/pure-bow8 with Grand Crown tier
gates-only x12 and no bare-handed auto term, psychic immunity 2
families psi10-except/kai6-all, temps sects237/276, Somm +4 sects
3/162/201 + gates x5, duel sect304 bespoke via combat_duel,
sect193 cannot-evade confirmed; 532-leg partition fail-loud).
P6: final audit (`tools/enrich_p6.py` audit-only invariants except
sect311 evade coding, 280 checks (266 at P6/R1 +3 R2 locks +10 R3 locks +1 tunnel-sweep lock): 532 diverts, gates94 exact, bow
erases, VAR94 locks; evade primary-15 audit with sect311
evade-after-4-rounds coded closing TODO 1->0; sect72 loud stanza
locked; sect120 enrolled rnt_mix_skip[87,120,122] + sects17/284
rnt_unit_loop_skip[17,284] with with-mods enumeration in enrich_p6;
veteran n=6 + Somm final audit PASS (0 defects); Curing tick left
dormant per B18-initial-P6 disposition (p6-curing-deferred-R,
healing 318/32 held; R1 superseded dormancy, tick x317 excl. duel sect304); with-media pack verified 36 entries, sidecars
removed to plain convention). See `decisions.log`.

Pipeline complete through P6: gen_crt -> ingest -> draft -> enrich_p1 ->
enrich_p2 -> enrich_p3 -> enrich_p4 -> enrich_p5 -> enrich_p6 ->
fix_bold_cond -> compile -> qa (qa_full + qa_fuzz + qa_montecarlo;
`qa_full` PASS at P6 with TODO 0, `qa_fuzz` PASS with RNT_UNIT 46/46).
QA-GATE (after P6): `directed_b19` in shared `tools/qa/qa_fuzz.py`
enabled (`directed_test "b19_gm"`: census94 exact, 12 New4 + 10 Vet10
Grand-Crown-derived presets, rank discrimination, possession/weapon/
bow/combo/somm-vet/victory presets, puzzle+danger legs, sect72/duel/
psychic-family/meal textual locks -- see `decisions.log` qa-directed)
and Monte Carlo enabled with real N2000 probes (`mc_expect` 32/32/
evAllow1/temp5, ALLOW31, timeouts check True on tot_t=0 probe (R1:
False, tot_t=14397 capped timeouts), all other MC checks False
held -- see `decisions.log` qa-mc-*). Full
suite PASS: `qa_full` (TODO 0), `qa_fuzz` (RNT_UNIT 46/46,
DIRECTED_BOOK19_GM OK), `qa_montecarlo` (ASSERT PASS), B16/B17/B18
regressions PASS; deterministic JSON 898404B b62c8f51 (unchanged
from P6 baseline, 0 story bytes at QA-GATE). Curing tick stays
dormant at QA-GATE, wired at R1 x317 (r1-curing). QA-GATE committed
153c03d; R1 review followed (see decisions.log r1-*; R1 final JSON
919156B f7d7cc4c/BIN plain 765904B be8c7ba9). R2 review followed
(see decisions.log r2-*; R2 final JSON 920130B e419c6cf/BIN plain
766624B 826d4fc6, .media unchanged 8639f1f1, P6 audit 269 checks). R3 review followed (see decisions.log r3-*; R3 final JSON 922762B b7efa59d/BIN plain 768512B c0ca2fac, .media unchanged 8639f1f1, P6 audit 279 checks; public snapshot taken at R3).

Pack cap: `engine/toolkit.ink` `VAR pack_cap` defaults to 8 (Books 1-12);
this book's `b19_wiz_reset` sets `pack_cap = 10` on both wizard paths
before any pack offer (Weapons 2 / Special 12 / Gold 50 / Quiver 6
unchanged; dispatcher sets it at entry). See `decisions.log`
(`pack_cap`, `wiz-reset`).

## Inputs (local-only, never commit)

`../Materials/19 - Wolfs Bane/xhtml/en/xhtml/lw/19wb/sect*.htm`
(350 sections, via `../download_books.sh`, gitignored) + EPUB fallback.
Override location with `$LONEWOLF_MATERIALS`.
Cover: no loose `cover.jpg` in materials root or source dir; `cover_epub`
19wb.epub is present in Materials (`cover_src` cover.jpg fallback name
only; draft extracts the EPUB cover at 480x800).

## Outputs

- `../engine/crt.ink` + `../engine/toolkit.ink` — shared engine (unchanged
  by this book; `gen_crt` regenerates `crt.ink` byte-identical).
- `rules.ink` — GrandMaster LIST 12 + Retained LIST +
  `b19_has_gm`/`b19_has_retained` + rank helpers (Guardian/Sun Knight/
  Sun Lord/Sun Thane/Grand Thane/Grand Crown) + multi-slot
  `pack_used`/`add_pack` via `pack_cap` (P2) + P1 combat clones
  (combat/temp) + P5 `combat_duel` clone + P2 toggles/offers/
  `b19_require_meal`/loss helpers + P3 wizards (New/Veteran dispatcher,
  kit, carry-over, Laumspur offer) + `b19_special_count` + inert
  parity toggles (0 gold transactions; gold helpers never called
  from knots).
- Generated `book19_full.ink`/`.json`/`.bin` (+ `.media`/`.eenk` sidecars
  when packaged) under `build/full/` — gitignored, never commit.
- `ingest_output/` — gitignored P0 ingest metadata (no prose).
