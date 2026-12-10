# Book 16 — The Legacy of Vashna (16tlov)

P0+P1+P2+P3+WIZ+P5+P6+P9+P10+P11+QA-GATE: 350 sections, same Grand Master ruleset family as Book 15.
Real combat/RNT coded at P1 (`enrich_p1.py`: 36 combat / 37 RNT sects,
sect14 win_branch+evade, sect345 Deathstaff election); gates/takes/
gold/basic meals/riddle diverts/readability split coded at P2
(`enrich_p2.py`, TODO 0); meal-variant upgrades + retained Curing
ticks + restore actual-delta prints coded at P3 (`enrich_p3.py`).
New/Veteran creation wizards coded at WIZ (`rules.ink` entry tunnels:
New 4-of-12 GM + kit 4-of-9, Veteran fixed n=3 Sun Lord 7 + GWM 5,
Laumspur +4 post-combat drink/offer); plus P5 danger suffixes
(1 ungated leg: sect235 -> pure-death sect141; 7 pure-death terminals
+ sect350 victory censused, 0 entry notices coded) and Monte Carlo
enable (observed-good PARSE/ALLOW35 locks) via `tools/enrich_p5.py`,
plus P6 illustrations/small media (20 large verified 1:1 + 24 small
placements / 14 distinct files inserted at figure position, 0
sect-png specials, calibration 20/20) via `tools/enrich_p6.py`, plus
P9 bow strict/label/loud audit (census43 partitioned, BOW1 fire gates
x14 with open fallback siblings, entry arrow erases x8 0-safe loud,
GWM-Bow +5 fired-gated at sects120/198/301) via `tools/enrich_p9.py`,
plus P10 formal gate audit (56 new visibility-only gates with open
fallbacks, sect329 take-list coded, consumes/silver audits) via
`tools/enrich_p10.py`, plus P11 audit-only invariants (PATCHES empty,
writes nothing, generic=363 (R1; held R2); verdicts (a)-(n); P10-fix
sect21->294 KaiAlchemy gate coded + P11 locks updated to gates86/
GM-plain35, superseding the original gates85 finding) via
`tools/enrich_p11.py`, plus QA-GATE directed_b16 presets in
qa_fuzz (12 New + 7 Vet7 tier + null/possession/bow/Somm-Vet/
wield236/danger235/all-on ceiling over census86) + MC checks all
held False except timeouts (helm temp-flip mean fail at N=2000/
N=10000 despite Vet SilverHelm grant1; sword/dbl/shield/waist/
evdead census/blocker proofs in decisions.log) + legal-CS sanity
log-only (3/35 Vet-headline flagged) + packaging verified
(36-entry .media/.eenk; plain artifacts == baseline md5s).
Pipeline complete through QA-GATE; residual device QA only.
See `decisions.log`.

Pack cap: `engine/toolkit.ink` `VAR pack_cap` defaults to 8 (Books 1–12);
this book's wizards set `pack_cap = 10` in `b16_wiz_reset` on both paths
(Weapons 2 / Special 12 / Gold 50 / Quiver 6 unchanged) before any pack
offer. See `decisions.log` (`pack_cap`, `wiz-*`).

## Inputs (local-only, never commit)

`../Materials/16 - The Legacy of Vashna/xhtml/en/xhtml/lw/16tlov/sect*.htm`
(350 sections, via `../download_books.sh`, gitignored) + EPUB fallback.
Override location with `$LONEWOLF_MATERIALS`.
Cover: no loose `cover.jpg` in materials root; `cover_epub` 16tlov.epub
is present in Materials (`cover_src` cover.jpg fallback name only).

## Outputs

- `../engine/crt.ink` + `../engine/toolkit.ink` — shared engine (unchanged
  by this book; `gen_crt` regenerates `crt.ink` byte-identical).
- `rules.ink` — P0 stub + P1 combat clones (B15 pattern): GrandMaster
  LIST 12 + Retained LIST + `b16_has_gm`/`b16_has_retained` + Guardian
  (count>=5) / Sun Knight (>=6) / Sun Lord (>=7) helpers + multi-slot `pack_used` (P2) + `combat`/`combat_temp`/
  `combat_win_branch` (evade extension) + `b16_effective_cs` + WIZ
  New/Veteran wizard tunnels (`new_character` dispatcher, `b16_wiz_reset`
  gear reset, `drink_b16_laumspur`/`b16_offer_laumspur`).
- `book.json` — committable build config (pipeline + INCLUDEs + signals,
  data only). INCLUDEs, in order: `../../../engine/crt.ink`,
  `../../../engine/toolkit.ink`, `../../rules.ink`.
  Pipeline (P11): gen_crt->ingest->draft->enrich_p1->enrich_p2->enrich_p3->enrich_p5->enrich_p6->enrich_p9->enrich_p10->enrich_p11->fix_bold_cond->compile->qa.
  QA: qa_full + qa_fuzz + qa_montecarlo.
- `decisions.log` — committable rulings (section + topic, no prose quotes).
- `ingest_output/` — LOCAL-ONLY link graph + inventories (gitignored).
- `build/` — LOCAL-ONLY compiler outputs (`.json`/`.bin` when built,
  gitignored).
- `tools/` — `enrich_p1.py` (P1 combat/RNT) + `enrich_p2.py`
  (P2 gates/takes/meals/diverts/split) + `enrich_p3.py` (P3 meal
  variants/Curing ticks/restore actual-delta) + `enrich_p5.py`
  (P5 danger suffixes) + `enrich_p6.py` (P6 illustrations/small media,
  20 large verified 1:1 + 24 small / 14 distinct, 0 sect-png) +
  `enrich_p9.py` (P9 bow strict/label/loud audit: census43, BOW1 x14,
  entry erases x8, GWM-Bow sects120/198/301, sect330 held) +
  `enrich_p10.py` (P10 formal gate audit: 56 new gates, sect329 takes,
  consumes/silver audits) +
  `enrich_p11.py` (P11 audit-only invariants: PATCHES empty, writes
  nothing; P10-fix locks gates86/GM-plain35). R1 review (2026-12-10,
  enrich_p1/p2/p3/p9/p10/p11 + rules.ink): omitted RNT mods coded
  sects7/74/162/171/263/331, sect21 refill fee, sect226 full fur slate
  as Backpack toggles, sect287/62 gold gates, sect293 optional meal
  gather, sect109 Bow burst + sect308 wielded erases, sect345 fn17
  GWM alternative + possession gate, sect1 Scroll, survivor Lost
  prints x28, honest/named labels x58; see `decisions.log` r1-*.
  R2 review (2026-12-10, enrich_p1/p2/p3/p10/p11 + rules.ink): sect345
  fn17 possession gate + Sommerswerd suppression, Paid/Lost/Took-0
  print guards, honest/named labels x8 + amount-named take labels,
  special-count/reset hygiene; see `decisions.log` r2-*.
  R3 review (2026-12-10, enrich_p1/p2/p3/p9/p10/p11 + rules.ink): sect82
  0-print guard, vet-pouch 0-print guard + Silver-Bow offer early-exit,
  named Leave companions x28/25, rank-gate complements closed x16 +
  sects29/252/65 labels, hygiene; see `decisions.log` r3-*.
- `qa_config.py` — committable per-book QA data (P1: expects locked
  36/37/37 + combat/RNT lists, rnt_mix_skip [2,74,285], rnt_unit_loop_skip
  [121,330], orphan_allow [] (riddle diverts coded at P2),
  readability_focus [105], mech allows emptied at P2,
  danger {235:141}, notice {} (0 coded), montecarlo_enabled True
  (observed-good expect/ALLOW35, timeouts checked zero, other MC
  checks held False QA-GATE), directed_test "b16_gm"
  (DIRECTED_BOOK16_GM OK), readability_fail True
  cloned; see docstring).

## Pipeline

One-command: `./build.sh` (thin wrapper for `python ../tools/build.py --book 16`)
or `python ../tools/build.py --book 16 [--skip-qa] [--skip-compile]
[--skip-compile-bin] [--cover PATH] [--thumbnail PATH] [--with-media]
[--with-eenk]`.
Exact steps from `book.json`:

`../tools/gen_crt.py --book 16` -> `../tools/ingest.py --book 16` ->
`../tools/draft.py --book 16 --force` ->
`book16/tools/enrich_p1.py` -> `book16/tools/enrich_p2.py` -> `book16/tools/enrich_p3.py` -> `book16/tools/enrich_p5.py` -> `book16/tools/enrich_p6.py` -> `book16/tools/enrich_p9.py` -> `book16/tools/enrich_p10.py` -> `book16/tools/enrich_p11.py` ->
`../tools/fix_bold_cond.py --book 16` ->
`build/full/book16_full.ink` -> `inklecate -o .json` -> `inkcpp_cl -o .bin`
-> QA (`python ../tools/qa/qa_*.py --book 16`)

Re-running the draft wipes enrich output; always re-run the full enrich
pipeline after (see `book.json` `pipeline`).
Compilers: set `$INKLECATE` + `$INKCPP_CL` explicitly
(missing `INKCPP_CL` = WARN + no `.bin`); `$SOURCE_DATE_EPOCH=1700000000`
pins header/zip (see `../TOOLCHAIN.md`).

## QA locks (P11/QA-GATE, held through R3)

- qa_full: combat/RNT expects locked 36/37/37 + passing; TODO 0;
  readability sect105 split (focus [105]); mech allows emptied;
  orphan_allow [] (riddle diverts coded), danger 1 leg (235/141),
  notice 0 knots. See `decisions.log` `p5-qa` for the observed gate
  list. (WIZ held all QA data; P5 locks danger/MC as above; P6 held
  all QA data, doc-note only; P9/P10 held all QA data, doc-note only.)
- qa_fuzz: PASS, RNT_UNIT 37/37, visited 348/350 unvisited
  [211,258] sampling-only; `directed_test` "b16_gm"
  (DIRECTED_BOOK16_GM OK: 12 New + 7 Vet7 tier +
  null/possession/bow/somm-vet/wield236/danger235 + all-on
  ceiling vis350, gated86/86; legal union 82/86 miss4 locked).
- qa_montecarlo: enabled (P5), PASS — PARSE 37 blocks/36 knots,
  evAllow 9, temp 18, winbranch 1, all other PARSE fields 0;
  ALLOW35 (harness-mid<=5; sect180 mid 7.8 excluded); timeouts
  checked zero; evdead/sword/dbl/shield/helm/waist checks held
  False (QA-GATE census/blocker/experiment proofs, see
  `decisions.log` qa-gate-*; helm held False/cs0 on temp-flip
  mean-fail evidence despite Vet SilverHelm grant1).

## Media

44 IMAGE placements / 34 distinct inline PNGs in `build/full`: 20 large
illustrations 1:1 (ill1->sect11 … ill20->sect345), 24 small placements /
14 distinct files, 0 sect-png specials. Cover 480x800 from EPUB
(180804B). Packaging is NOT in the default pipeline:
`build.py --book 16 --with-media` produces the `.media` (ENKM, flags=3:
34 inline + cover + thumbnail = 36 entries); verify separately
with `package_media.py --book 16 --check` (see `decisions.log`
p6-media-build). Map/frontmatter art stays skipped v1.

## Status

- [x] P0: scaffold + registration + draft compile (see `decisions.log`
  `p0-baseline`)
- [x] P1: numeric combat/RNT triage + real combat rules (expects lock)
- [x] P2: gates + takes/meals/diverts + readability splits (TODO 0)
- [x] P3: meal variants/healing (GH hunt-first loud x8, Curing ticks
  314, restore actual-delta sects46/58/89/117/155/207/293/335; no
  Laumspur/Alether/Wine machinery, 0-census)
- [x] WIZ: New/Veteran wizards (New CS25-34/END30-39/Gold20-29 GM4/GWM2/
  kit4-of-9; Vet Sun Lord GM7/GWM5 CS28-37/END36-45 + carry-over sets;
  pack_cap=10 both paths; Laumspur +4 post-combat dose wired)
- [x] P5: danger/notice census + Monte Carlo enable (danger 1 leg
  sect235, notice 0 coded, MC observed-good locks; see
  decisions.log p5-*)
- [x] P6: illustrations/small media (44 placements / 34 distinct
  PNGs + cover, calibration 20/20; see decisions.log p6-*)
- [x] P9: bow strict/label/loud audit (census43, BOW1 x14, erases x8;
  see decisions.log p9-*)
- [x] P10: formal gate audit + sect329 takes + consumes/silver audits
  (56 new gates, fully-gated none; see decisions.log p10-*)
- [x] P11: audit invariants (see decisions.log p11-*) + P10-fix/P11-fix
  sect21 gate, gates86/GM-plain35 locks (p10-fix-sect21/p11-fix)
- [x] QA-GATE: directed_b16 presets (census gated86 locked,
  Guardian/SunKnight/SunLord derived-tier proofs, wield236 +
  danger235 ungated + sect93 GP-only discriminated, END0/or0
  locked empty, ceiling vis350 gated86/86) + MC checks held
  False except timeouts (helm temp-flip mean 0.6->0.6 FAIL
  helmMean N=2000/N=10000 held cs0; sword/dbl vacuous,
  shield/waist grants0, evdead non-vacuous-fail) + legal-CS
  sanity log-only (3/35 Vet-headline, 8/35 New flagged) +
  packaging (.media 754080B/36 entries + .eenk 652974B QA-GATE-era, superseded by R1/R2 bullets below; FNV
  0 missing/0 extra; plain md5s == baseline); see
  decisions.log qa-gate-*
- [x] R1 review (2026-12-10): omitted RNT mods sects7/74/162/171/263/331
  coded; sect21 refill fee (fn6 pay-or-item-or-disregard), sect226 fur
  slate completed (WhiteWolf18/Kalkoth20/Corvayl35 + Backpack toggles
  x7, gold/pack-gated), sect287 pay-10 + sect62 horse-fee gold gates,
  sect293 optional meal gather; sect109 plain-Bow burst erase +
  sect308 wielded Bow/Quarterstaff erases (Silver retained); sect345
  fn17 GWM-QS/Spear +5 alternative (delta345=15) + Use-leg possession
  gate + bare-handed Deathstaff guard; sect1 Scroll recorded;
  survivor Lost prints x28; honest/named fallback labels x58;
  p11 exact locks updated; hygiene sweep (root README/TOOLCHAIN/
  qa_config comments, B13/B14 build.sh modes); see decisions.log r1-*
- [x] R2 review (2026-12-10): sect345 fn17 +5 possession-gated (held
  Quarterstaff, or held Spear/MagicSpear) + Sommerswerd +8 suppressed
  while Deathstaff wielded; Paid-0 guards sects332/169/64 + Lost-0
  sect38 + Took-0 pouch-full guards sects33/188/247/329; sect83
  complement label closed + sect153 Otherwise named + sects200/314/
  338/349 Neither/None spelled out + sect21/47 offer labels +
  amount-named take labels (sects24/188/247/289/293/329) + wizard
  Leave {w}/Bow labels; special_count silver->scroll fix +
  reset_gear potion/alether clears + latent-flag comment fixes; doc
  hygiene (p11 docstring census, generic363, QA-GATE eenk size
  superseded note, qa_config R1/R2 paras, tools/qa/README lists);
  JSON811947 b5fabe81/BIN680064 9ac98874 deterministic x2 plain +
  packaged (identical md5s), MEDIA754080/EENK657477 local-only in
  build/full; qa_full/fuzz (directed census86 held)/MC PASS, enrich
  p1-p11 reruns idempotent, B13/B14/B15 fuzz regression PASS; see
  decisions.log r2-*
- [x] R3 review (2026-12-10): rank-gated fallback complements closed x16
  (sects3/30/60/87/111/128/133/205/276/283/297/309/319/320/326/344 elective
  disjunct added) + sect29 [Make no attack on Cadak.] + sect252/65 labels;
  [Leave it.] x28 + **Left it.** x25 named per item (sects24/188/247/289/
  293/329, p2/p10 helpers + p11 exact-name locks); sect82 Erased-0 print
  guarded + vet_pouch Pouch-0 guard + sect62 fee-disregarded wording;
  b16_offer_bow early-exit on b16_bow_held() (Silver-Bow-only Veterans no
  longer offered a plain Bow); wizard Special counts marked incl. toggles;
  latent-flag/dead-MagicSpear comments + doc hygiene (tools README R1+R2+R3,
  p3 list-count, p1/p2 deferral rulings, p9 quiver knots, rules take lists);
  see decisions.log r3-*; JSON813421 e4ed31d8/BIN681392 30ae1cda
  deterministic x2 plain + packaged (identical md5s), MEDIA754080/EENK658292
  local-only in build/full; qa_full/fuzz (directed census86 held)/MC PASS
  x3, enrich reruns idempotent, B13/B14/B15 fuzz regression PASS
- [ ] Device QA (scroll/save/rewind on device)
