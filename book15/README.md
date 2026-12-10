# Book 15 — The Darke Crusade (15tdc)

P0 scaffold + P1 combat/RNT + P2 gates/takes/meals/diverts + P3
meal-variant/Curing/Laumspur/Alether/restore upgrades: 350 sections,
same Grand Master ruleset family as Book 14. Real combat
(combat/temp/win_branch clones) and RNT coding via `tools/enrich_p1.py`,
plus P2 item toggles/offers/losses/basic meals/Guardian+Sun-Knight
gates/numbered diverts/readability splits via `tools/enrich_p2.py`, and
P3 hunt-first loud meal prints + retained Curing ticks (316) + Laumspur
post-combat offers (34) + Alether pre-combat offers (33, sect244 excluded R1 no-potions-prior; +2 CS one combat)
+ actual-delta restores via `tools/enrich_p3.py`, are in (draft TODO 0);
plus WIZ New/Veteran creation wizards (B14 clone; Veteran Sun Knight
6 picks/GWM 4, Kika start 0, Strength election sects121/297 coded);
plus P5 danger suffixes (2 legs: sects209/291 -> pure-death terminals;
6 pure-death terminals + 350 victory censused, 0 entry notices coded)
and Monte Carlo enable (observed-good PARSE/ALLOW locks) via
`tools/enrich_p5.py`, plus P6 illustrations/small media (20 large
verified 1:1 + 24 small placements / 14 distinct files inserted at
figure position, 0 sect-png specials, calibration 20/20) via
`tools/enrich_p6.py`, plus P9 bow strict/label/loud audit (census
56 bow sects partitioned; BOW1 fire gates x11 + BOW3 x2 inbound
47/343->sect180 (R1 total-3 chain: hub entry spends 2, aim 1),
0-safe entry arrow erases x9 + hub2, sect270 GWM-Bow +5)
via `tools/enrich_p9.py`, plus P10 formal gate audit (GM plain legs
26 formalized visibility-only with open fallbacks, retained 0,
rank/Somm/SilverRod/END-safe legs x1ea, consumes audit 0-safe,
silver-retention ruling at sect203; danger legs kept ungated-coded)
via `tools/enrich_p10.py`, plus P11 audit-only invariants (fail-loud,
writes nothing; combat34/RNT35/danger/bow56/gates67/meals23/loud/WIZ/
media44 classes locked exact, P10 judgment calls verdict-proven,
directed/MC flags held for QA-GATE) via `tools/enrich_p11.py`, plus
QA-GATE directed_b15 presets in qa_fuzz (12 New + 5 Vet tier + null/
possession/bow/Somm-Vet/dualOR/sect158/END/all-on ceiling) + MC helm
check flipped True (sword/dbl/shield/waist/evdead held False, census
proofs in decisions.log) + boss legal-CS sanity log-only + packaging
verified (36-entry .media/.eenk; plain artifacts == P11 baseline md5s).
Pipeline complete through QA-GATE; residual device QA only.
See `decisions.log`.

Pack cap: `engine/toolkit.ink` `VAR pack_cap` defaults to 8 (Books 1–12);
this book's `new_character` sets `pack_cap = 10` (Weapons 2 /
Special 12 / Gold 50 unchanged). Both wizard paths set
`pack_cap = 10` (via `b15_wiz_reset`) before any pack offer. See
`decisions.log` (`pack_cap`, `wiz-*`).

## Inputs (local-only, never commit)

`../Materials/15 - The Darke Crusade/xhtml/en/xhtml/lw/15tdc/sect*.htm`
(350 sections, via `../download_books.sh`, gitignored) + EPUB fallback.
Override location with `$LONEWOLF_MATERIALS`.
Cover: no loose `cover.jpg` in materials root; `cover_epub` 15tdc.epub
is present in Materials (`cover_src` cover.jpg fallback name only).

## Outputs

- `../engine/crt.ink` + `../engine/toolkit.ink` — shared engine (unchanged
  by this book).
- `rules.ink` — GrandMaster LIST 12 + Retained LIST +
  `b15_has_gm`/`b15_has_retained` + Guardian helper (count>=5) +
  Sun-Knight helper (count>=6) + multi-slot `pack_used`/`add_pack` via
  `pack_cap` + P1 combat clones
  (`combat`/`combat_temp`/`combat_win_branch`, `b15_effective_cs`) +
  P2 item toggles/offers/basic meals/lose-one/Kika + WIZ
  `new_character` dispatcher + New/Veteran wizards (`pack_cap=10` both
  paths; gear reset clears all toggles/Kika) + P3 block
  (`b15_curing_tick`, `drink_b15_laumspur`/`offer_b15_laumspur`,
  `offer_b15_alether` + `b15_bonus_alether` pending->active transfers).
- `book.json` — committable build config (pipeline + INCLUDEs + signals,
  data only). INCLUDEs, in order: `../../../engine/crt.ink`,
  `../../../engine/toolkit.ink`, `../../rules.ink`.
  Pipeline (P11): gen_crt→ingest→draft→enrich_p1→enrich_p2→enrich_p3→enrich_p5→enrich_p6→enrich_p9→enrich_p10→enrich_p11→fix_bold_cond→compile→qa.
  QA: qa_full + qa_fuzz + qa_montecarlo.
- `decisions.log` — committable rulings (section + topic, no prose quotes).
- `ingest_output/` — LOCAL-ONLY link graph + inventories (gitignored).
- `build/` — LOCAL-ONLY compiler outputs (`.json`/`.bin` when built,
  gitignored).
- `tools/` — `enrich_p1.py` (P1 combat/RNT) + `enrich_p2.py` (P2
  gates/takes/offers/losses/basic meals/diverts/splits) + `enrich_p3.py`
  (P3 meals/Curing/doses/restores) + `enrich_p5.py` (P5 danger suffixes,
  0 notices) + `enrich_p6.py` (P6 illustrations/small media,
  20 large verified 1:1 + 24 small / 14 distinct, 0 sect-png) +
  `enrich_p9.py` (P9 bow strict/label/loud audit: census56, BOW1 x11
  + BOW3 x2 inbound gates (R1), arrow erases x9 + hub180x2, sect270 GWM-Bow +5) +
  `enrich_p10.py` (P10 formal gate audit: census GM44 legs, 26
  formalized visibility-only/open-fallback, retained 0, Somm/Rank/
  SilverRod/END-safe x1ea, consumes+silver rulings) + `enrich_p11.py` (P11
  audit-only invariants: PATCHES empty/writes nothing, fail-loud locks on
  generated graph, judgment-call verdicts, MC/directed QA-GATE locks) + README.
- `qa_config.py` — committable per-book QA data (P5 locks: expects
  34/34/35 + lists held, orphan_allow [72,194] by-design unreachable,
  readability_focus [25,140], mech allows emptied, danger
  {209:181, 291:334}, notice {} (0 coded), MC enabled (observed-good
  expect/ALLOW34, timeouts checked, helm True cs2), directed_test
  "b15_gm" (DIRECTED_BOOK15_GM OK); see docstring).

## Pipeline

One-command: `./build.sh` (thin wrapper for `python ../tools/build.py --book 15`)
or `python ../tools/build.py --book 15 [--skip-qa] [--skip-compile]
[--skip-compile-bin] [--cover PATH] [--thumbnail PATH] [--with-media]
[--with-eenk]`.
Exact steps from `book.json`:

`../tools/gen_crt.py --book 15` → `../tools/ingest.py --book 15` →
`../tools/draft.py --book 15 --force` → `tools/enrich_p1.py` →
`tools/enrich_p2.py` → `tools/enrich_p3.py` → `tools/enrich_p5.py` → `tools/enrich_p6.py` →
`tools/enrich_p9.py` → `tools/enrich_p10.py` → `tools/enrich_p11.py` →
`../tools/fix_bold_cond.py --book 15` →
`build/full/book15_full.ink` → `inklecate -o .json` → `inkcpp_cl -o .bin`
→ QA (`python ../tools/qa/qa_*.py --book 15`)

Re-running the draft wipes enrich output; always re-run enrich passes after.
Compilers: set `$INKLECATE` + `$INKCPP_CL` explicitly
(missing `INKCPP_CL` = WARN + no `.bin`); `$SOURCE_DATE_EPOCH=1700000000`
pins header/zip (see `../TOOLCHAIN.md`).

## QA locks (P5, held through QA-GATE)

- qa_full: PASS all gates — todo 0, expects locked combat 34/34, RNT 35
  held, orphans excl allow [] (allow [72,194] by-design), readability
  focus sects25/140 split (34.9/30.3 wrapped), mech_untodoed/nodigit
  effective [] (allows emptied), danger 2 legs (209/181, 291/334),
  notice 0 knots, rnt_partition/bold/heading/intro ok.
- qa_fuzz: PASS, RNT_UNIT 35/35 (mix_skip sect105 parity,
  unit_loop sect147), visited 348/350 unvisited [72,194];
  `directed_test` "b15_gm" (DIRECTED_BOOK15_GM OK: 12 New + 5 Vet tier +
  null/possession/bow/somm-vet/dualOR/sect158/END + all-on ceiling
  vis348 miss[72,194], gated66/66).
- qa_montecarlo: enabled (P5), PASS — PARSE 34 blocks/34 knots,
  evAllow 0, temp 5, winbranch 2, all other fields 0; ALLOW34
  (all combat sects harness-mid<=5); timeouts checked zero;
  helm check True (mean 0.2->0.8 faithful +2 CS); sword/dbl/shield/
  waist/evdead checks held False (QA-GATE census/blocker proofs, see
  `decisions.log` qa-gate-*).

## Media

44 IMAGE placements / 34 distinct inline PNGs in `build/full`: 20 large
illustrations 1:1 (ill1->sect5 … ill20->sect343), 24 small placements /
14 distinct files, 0 sect-png specials. Cover 480x800 from EPUB
(158972B). Packaging is NOT in the default pipeline:
`build.py --book 15 --with-media` produces the `.media` (ENKM, flags=3:
34 inline + cover + thumbnail = 36 entries, 765889B); verify separately
with `package_media.py --book 15 --check` (see `decisions.log`
p6-media-build). Map/frontmatter art stays skipped v1.

## Status

- [x] P0: scaffold + registration + draft compile (350 sects, 510 ingest
  edges, 7 terminals; see `decisions.log` p0-baseline)
- [x] P1: numeric combat/RNT triage + real combat rules + enrich_p1 +
  orphan/discipline/Kika census (see `decisions.log` p1-* entries)
- [x] P2: gates + bulk takes/offers/losses + basic meals + numbered
  diverts + readability splits sects25/140 (TODO 0; see decisions.log
  p2-* entries)
- [x] P3: meal-variant upgrades + Curing ticks + Laumspur/Alether dose
  use + restore actual-delta prints (TODO 0; see decisions.log p3-*
  entries)
- [x] WIZ: New/Veteran creation wizards (Sun-Knight Veteran 6/GWM 4,
  Kika start 0, sects59/289 true Sun-Knight guards, sects121/297
  Strength election; `pack_cap=10` both paths; see decisions.log wiz-*)
- [x] P5: danger/notice census + Monte Carlo enable (danger 2 legs
  sects209/291, notice 0 coded, MC observed-good locks; see
  decisions.log p5-*)
- [x] P6: illustrations/small media (44 placements / 34 distinct
  PNGs + cover, calibration 20/20; see decisions.log p6-*)
- [x] P9: bow strict/label/loud audit (census56 partitioned, BOW1
  x12 + BOW3 x1 fire gates, erases x9, sect270 GWM-Bow +5; see
  decisions.log p9-*)
- [x] P10: formal discipline/possession/Sommerswerd gate audit +
  consumes audit + silver-retention ruling (GM26 formalized,
  retained 0, danger locks held; see decisions.log p10-*)
- [x] P11: audit-only invariants, fail-loud (350/497, combat34/RNT35,
  danger2/notice0, bow56, gates66, meals23, loud/WIZ/media44 locked
  exact; judgment calls (a)-(e) verified-as-coded, no gate fix;
  directed none + MC checks held for QA-GATE; see decisions.log p11-*)
- [x] QA-GATE: directed_b15 presets (census gated66 locked, Guardian/
  SunKnight derived-tier proofs, sect158 complement + dual-OR + END209
  discriminated, ceiling vis348 miss[72,194] gated66/66) + MC helm
  flipped True (mean 0.2->0.8), sword/dbl/shield/waist/evdead held
  False + boss sanity log-only (2/34 tasked flagged) + packaging
  (.media 765889B/36 entries + .eenk, plain md5s == P11 baseline);
  see decisions.log qa-gate-*
- [x] R1 review (Dec 10): sect134 Kai-screen-conditional -5, sect244
  Alether pre-combat exclusion (33 offers), sect180 total-3 arrow
  chain (inbound BOW3 x2, hub entry spend 2, aim BOW1), survivor
  Lost prints x20, named Use-it labels x8 + sect203 honest leg,
  sect156/203 print guards, pack-loss Meal last-resort branch,
  wiz_reset ignore-flag clear, enrich_p11 exact R1 locks
  (generic 327->371); see decisions.log r1-* entries
- [x] R2 review (Dec 10): sect292 Oede/Sabito gate + sect212 consume
  (Vet carry-over dose), Jadin missile bonus at sects81/86/345,
  sect59 Guardian+1 latent branch, sect156 guarded wipe prints,
  wizard display counts + reset census lock, gates67;
  see decisions.log r2-* entries
- [x] R3 review (Dec 10): Jadin missile bonus wired sects93/115
  (81/86/345 held; sect93 enemy bolts aimed at you and Prarg, sect115
  musket shot), honest negation labels (10 rank-only truncated labels
  expanded to full named disjunctions incl sect291 danger label,
  sect22 Mastership word restored, 7 bare [Do not.] legs named),
  enrich_p11 exact R3 locks; negation complements kept open (series
  open-fallback policy); see decisions.log r3-* entries
- [ ] Device QA (scroll/save/rewind on device)
