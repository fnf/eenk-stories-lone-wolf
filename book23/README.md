# Book 23 — Mydnight's Hero (23mh)

Complete through P6 + QA-GATE + R1 + R2 + R3 reviews (see `decisions.log` p6-*/qa-*/r1-*/r2-*/r3-*).
Variable veteran wizard per ruling A (New Senior 5 discs / 1-completion
Superior 6 / 2-completion Sentinel 7, GWM quota 1/2/3 scaling, +1 disc/
+1CS/+2END per completion; improved disciplines flags-only per ruling
D); single internal Lune-unit pouch cap 200 per ruling B (1 Gold Crown
= 4 Lune, 10 Ren = 4 Lune; print each section's own currency word);
Kai Weapon named-triggers-only per ruling C.
P1 coded: puzzle diverts sect113->240 / sect178->75 / sect306->211
(+ combat17/RNT40 census locks, 524 diverts, 0 unreachable).
P2 coded: Sentinel gates x7 (sects63/73/184/198/200/292/335) +
discipline/item/gold/bow-possession gates, takes/erases, Lune shops
(sect166 buy / sect120 sell / sect246 loot) + sect37 exchange,
asterisk confiscation (sets sects130/247 + terminals 36/162, clears sects39/131/150/
211/324), RNT bands x40, forced meals x25, drains/restores +
readability splits x20.
P3 coded: variable wizard (New Senior 5-of-16 + veteran builder with
completions quota/bounds scaling; Creation pouch converted to Lune),
meal loud prints x24, sect1 Caeno gate, capped Curing x333
(healing 333/17 disjoint).
P4 coded: bow-strict fire gates x5 + entry arrow spends x5 (sects102/
135/278/286/345; arrows>=2 absent), sect118 notice lock (danger {}
census-verified), media56 (20 ill kept 1:1 + 36 small inserts / 12
distinct; frontmatter PNGs unpacked).
P5 coded: combat specials (Karvas whole-combat cs_mod=5 x8 + timed
sect25 +5 from round 4 / sect107 -5 round 1, immunity F1 Mindblast-only
x4 + F3 all-forms x2 via kai_immune, cannot-evade x3 via allow_evade=0,
sect60 single-round loss comparison, sect216 force-unarmed, Bandits
win-rounds gates x3, Kai named deltas Raumas+1/Kaistar+2/Valiance+3,
Alether offers x17), formal gate audit +4 legs (sect17 Kai-alchemy,
sect44/116 Seal, sect277 Golden Hunting Horn; TODO 19 -> 0).
R1 review: sect60 routing + gaolers unarmed fixed, one-shot loot/exch37/farm32/confiscation-arrow fixes, label sweep x59, p6 locks 1027->1120 checks (see `decisions.log` r1-*).
R2 review: confiscated arrows snapshot/restored (sect131 return + additive cell loot; R1 seize-zero overturned per source asterisk wording), sect60 record after surge costs, confiscated/forced bare-handed -4 uniformity + RetWM undo + Talisman seized guard, sect32 pay-what-you-can (no free crossing while Lune held), sect314 conditional Kai-screen print, dead Tinderbox sell leg dropped, wizard pouch reprint on Back-change, QA locks p6 1120->1199 checks (helper bodies, tunnel conds sects4/32/132/171/259/325, puzzle pairs, RNT guards x20 sects, bribe counter, item setters, directed victory equality), doc hygiene (see `decisions.log` r2-*).
R3 review: sect212 Special-loss pool completed with the ten wizard-declarable Specials (declared-only veterans could evade the loss), Riverboat Ticket erased at sect153 presentation, wizard Back-chain fix (vet_pack_rope) + vet_pouch raw-sum reprint key, latent confiscated/psi-immune guard uniformity, QA locks p6 1199->1246 checks (pool-completeness censuses, sell120 clear pairing, tunnel conds sects74/185/288, farm32 give-legs, arrows order, sect60 assign order, graph acyclicity + confiscation-window locks), doc hygiene (see `decisions.log` r3-*).
P6: final audit (`tools/enrich_p6.py`, 1247 fail-loud checks after R1+R2+R3 locks + tunnel-sweep lock:
structure 350 knots/524 diverts, terminals 8, combat17 tuples + all
P5 setter families, RNT40 bands + roll-mods, END losses 43 sects/48
occ + restores, meals x25, Lune pays occ18/10 sects + gains occ9/6
sects, danger {}/notice {118} unmoved, gated81 cond dict exact
(plain37/sentinel7/newdisc5/bow5/gold6/item12/combat-outcome9 +
tunnel gates shop166/sell120/loot246/exch37/bribe), bow census, loud
census, Senior+variable-Veteran wizard/VAR206 (206 declared VARs /
204 b23_ / 101 b23_has_, declaration counts; +8 R1 one-shot/budget +1 R2 arrows_saved +1 R3 vet_pouch_raw VARs) audits, capped Curing
x333, media56 (ill1-20 + small1-12, frontmatter PNGs unpacked) +
cover 480x800, labels <=85/digit-free, qa_config finals asserted).
AUDIT-ONLY at P6: no coded chunk change (PATCHES empty) — the source
possess-turn audit found every positive possession leg already gated
at P2/P4/P5 (67 legs; remaining hits are complements kept open), so
there is no B23 analogue of B22's sect174 residual gate. Sect266
both-legs-gold-gated stage reading stands (no decline leg in source).
Stale TODO-word comments in enrich_p2/enrich_p5 reworded: TODO sweep
is literally zero.
QA-GATE: `directed_b23` in shared `tools/qa/qa_fuzz.py`
(`directed_test "directed_b23"`: census81 exact, 8 optimal Senior5
per-disc presets + Elementalism new-disc preset + 8 optimal
Veteran6 per-disc presets + 5 Sentinel7 per-required-disc presets
(sentinel legs hit only under rank_sentinel=1 presets, incl.
sect184->306 puzzle entry), NULL visited246, bow/gold/item/outcome
routes, rank/immunity/named/shapes/Alether/confiscation/meals/
Lune/puzzle textual locks, all-on ceiling visited342 miss5
(win-high x3 + sect60 unequal-loss x2 ev-false at defaults),
victory search 4368/4368 Senior5 + 8008/8008 Veteran6 + 11440/11440
Sentinel7 combos reach 350, legal union 350 nodes / 81 gated /
8 terminals) and Monte Carlo enabled with N2000 probes
(`mc_expect` blocks17/knots17, evAllow0/temp0/all-else 0,
FAILMID13 allowlist, timeouts check True, evdead/sword/dbl/
shield/helm/waist held False, helm cs/end 0/0).
`eenk-converter.json` lonewolf23 `lastUpdateTime` is
2026-12-11T12:28:22Z (its R3 commit — the last change to its
output-determining files; see the root README converter-manifest
rule. This supersedes the keep-cloned note in `decisions.log`
p6-converter).

Locked at P1: 350 sections; terminals
[36, 147, 162, 225, 319, 339, 343, 350]; puzzles sects113/178/306
(numbered-entry diverts to sects240/75/211). `qa_config.py` locks:
expects 17/17/40 + lists, orphan_allow [], danger_choices {},
notice_texts {118}, readability_focus 20 locked sects, mech
allows []/[], rnt skips []/[]/[].

Deterministic JSON 1081173B `4d3ad2ee`, plain BIN 906416B
`d5091482` (SDE-pinned), snapshot BIN 906416B `7cf1ca96` (header
stamp differs in media mode), .media 745808B `688e745a` unchanged, .eenk
737075B `8481f574` — snapshot verified, then plain restored
(sidecars deleted first). R1/R2/R3-external numbers (gated81, media56,
combat17/RNT40, danger{}/notice{118}) unmoved. Build artefacts stay gitignored in
`build/` (see `decisions.log` p6-baseline/p6-final).

## Building

```bash
PYTHON=py SOURCE_DATE_EPOCH=1700000000 INKCPP_CL=<path-to-inkcpp_cl.exe> bash book23/build.sh
```

Set `SOURCE_DATE_EPOCH` (1700000000 in the recorded finals) for a
reproducible `.bin` hash; without it the inkcpp header stamp drifts
(the `.json` stays deterministic either way).

Pipeline (`book.json`): gen_crt -> ingest -> draft -> enrich_p1 ->
enrich_p2 -> enrich_p3 -> enrich_p4 -> enrich_p5 -> enrich_p6 ->
fix_bold_cond -> compile -> qa (qa_full + qa_fuzz + qa_montecarlo).
The full pipeline passes end-to-end at P6+QA-GATE (see
`decisions.log` p6-baseline). Without `inkcpp_cl` on
PATH/`$INKCPP_CL` the `.bin` step WARNs and keeps any stale `.bin`
(build still RC0, `.json` always rebuilt). For the device `.bin`,
point `INKCPP_CL` at eenky's `inkcpp_cl.exe` (see `../TOOLCHAIN.md`).

## Inputs (local-only, never commit)

`../Materials/23 - Mydnights Hero/xhtml/en/xhtml/lw/23mh/sect*.htm`
(350 sections, via `../download_books.sh`, gitignored) + EPUB fallback.
Override location with `$LONEWOLF_MATERIALS`.
Cover: `cover_epub` 23mh.epub (`cover_src` cover.jpg fallback name only).

## Outputs

- Generated `book23_full.ink`/`.json`/`.bin` (+ `.media`/`.eenk` sidecars
  when packaged) under `build/full/` — gitignored, never commit.
- `ingest_output/` — gitignored ingest metadata (no prose).
