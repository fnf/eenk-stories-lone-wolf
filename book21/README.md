# Book 21 — The Voyage of the Moonstone (21votm)

Complete through P6 + QA-GATE + R1 + R2 reviews (see `decisions.log` p6-*/qa-*/r1-*/r2-*).
Series reset: Senior Kai Grand Master, new-only wizard (pick 5 of
16 GM disciplines, GWM mastery exactly 1, kit pick 5 max 2 Weapons
with Flute in / Broadsword out); Kai Weapon +5 base (situational
bonuses inert); Gold live; Moonstone forced Special at sect1;
Curing capped at 10 END/adventure. NO Veteran/carry-over/
Sommerswerd/Platinum/Skarn wizard grants.
P1: combat23/RNT30 census locked; puzzle diverts 40->23, 174->125
(+ sect251 footnote link ->321).
P2: gates/takes/gold/shops/meals (12 forced GH-exempt sects),
readability splits x8, END losses/restores coded.
P3: Senior wizard (CS RNT+25 / END RNT+30 / Gold RNT+20) + loud
meal prints + RNT-15 coded + capped Curing tick wired x327
(healing 327/23 disjoint).
P4: bow-strict fire gates x7 + arrow spends x7 + danger {187:18}
(1 leg) + media verify (20 ill placements, frontmatter PNGs
unpacked).
P5: formal gate audit (37 new legs; gated96 total after R1 gold legs + R3 sect7 leg), psychic
immunity THREE families (F1 Mindblast-only x9, F2 all-but-Kai-
surge x3, F3 all-psychic x1 sect50), temp mods x5, evade-after-3
sects21/331, sect31 win-rounds partition, sect33 Bow-delete
ruling (weapons confiscation includes Bow; Quiver/Arrows kept),
Alether pre-combat offers x23, Cowana post-combat tunnel.
P6: final audit (`tools/enrich_p6.py`, audit-only, 819 checks after R3 locks (811 after R2, 794 after R1):
structure 350/537 diverts, combat23, RNT30 bands, END losses
41 sects/45 occ + restores x9, meals x12, gold pays 51 occ/25
sects, danger {187:18}, gated96 cond dict exact, bow census,
loud census, wizard/VAR137/media20/labels locks, qa_config
finals asserted). P6-fix: enrich_p2 RNT sects55/91/157/283
renamed pick/tot vars -> roll<SID> so qa_fuzz RNT_UNIT
partitions 30/30 (semantics unchanged).
QA-GATE: `directed_b21` in shared `tools/qa/qa_fuzz.py`
(`directed_test "b21_senior"`: census96 plain44/newdisc14/
barditem1/bow7/gold18/winrounds2/itemmisc10 exact, 9 optimal
Senior5 per-disc presets + 4 new-disc presets, NULL visited230,
bow/gold/win-rounds/item/barditem routes, immunity/temp/Alether/
Cowana/sect33 textual locks, all-on ceiling
miss=(31,195)+(155,214), victory search 4368/4368 Senior5 combos
reach 350, legal union 350 nodes / 95 gated / 5 terminals) and
Monte Carlo enabled with N2000 probes (`mc_expect`
blocks23/knots23, evAllow2/temp5, ALLOW23, timeouts check True,
evdead/sword/dbl/shield/helm/waist held False, helm cs/end 0/0).
R1 review: Kai Weapon unarmed-penalty cancel (Kai-only builds
netted +1 not +5) + RetWM undo term; RNT END-mod sects292/308
restored; room barter sects34/321 single-pack; gold gates
sects6/24/155 (gated95); treasure-sale actual-delta prints; meal
"Takes up to" labels; shop-arrow Quiver grants sects142/151
(closes P4 LOUD edge); label sweep x75 (enrich_p5 R1_RENAMES);
dead wm_pick Undo removed; p3 wizard completeness asserts; doc
hygiene (rules header, qa_config, root Books 1-21 strings).
R2 review: LIVE crash fix -- bare `->->` tunnel-returns in weave
branches of sects30/132/142/155/184/242/249/317 (16 lines, normal-divert
knots) crash inkcpp_cl (pop_frame, B29 sect291 class; minimal-pattern
repro rc1) -- removed at enrich_p2 templates (branches fall through to
the gather); p6 zero-`->->` chunk lock. Label round 2: gold-take
"up to" + singular Crown (sects30/132/184), shop price singulars,
sects6/24/282/251 gate+complement labels, deduct periods sects51/197.
Kit picks increment only on add_* success x6; enrich_p3 audits
strengthened (exact-16 GM LIST, value-exact reset audit); stale
B20-clone comments corrected; shared harness gold-cap comment trap
fixed (B21 first ledger run, violations=0). Sect182 single-crown
offering coding HELD (P2 deterministic-single ruling re-confirmed).
Curing tick stays silent (B19/B20 precedent); MC held-False
checks held, no flips (N2000 numbers identical).
R3 review: print-plural round 3 (_gold_spend/_gold_gain/
_treasure_sale-total conditional singulars); sect7 haggle-after-
buy closed (b21_bought7 visit marker gates decline->79; gated96,
directed_b21 census96); sect155 Bow+Kai Weapon sell legs added
("any Weapon"/"any Special" pool completeness); kit refusal
prints x6 + dead b21_gwm_can_undo removed; enrich_p3 audits
strengthened (kit_ok gate blocks, sync placement, mixed-entry
census); shared qa_fuzz directed comments refreshed.
Deterministic x2 builds RC0 (SOURCE_DATE_EPOCH=1700000000):
JSON 926540B md5 01efa66ebffd (supersedes R2 920741B 3e027a26, R1
914401B e7387653 and the post-list-rollout intermediate
915350B 2373e959); qa_full/qa_fuzz/
qa_montecarlo PASS; harness B21 advance/rnt0/rnt9/random+ledger PASS
violations=0 (advance obs73 as at R2; snapshot-restore equivalent;
no shared-engine change at R3, no neighbour regression owed).
`package_media --check` PASS (20 inline ill + cover); with-media
snapshot verified at R3 (INKCPP_CL eenky-0.2.7-win): BIN 780928B
7f28f6f5, .media 663150B cfe850df (unchanged), .eenk 667801B
561b85e6; sidecars removed + plain restored (JSON unchanged).

## Building

```bash
PYTHON=py bash book21/build.sh
```

Pipeline (`book.json`): gen_crt -> ingest -> draft -> enrich_p1 ->
enrich_p2 -> enrich_p3 -> enrich_p4 -> enrich_p5 -> enrich_p6 ->
fix_bold_cond -> compile -> qa (qa_full + qa_fuzz + qa_montecarlo).
Without `inkcpp_cl` on PATH/`$INKCPP_CL` the `.bin` step WARNs and
keeps any stale `.bin` (build still RC0, `.json` always rebuilt).
For the device `.bin`, point `INKCPP_CL` at eenky's `inkcpp_cl.exe`
(see `../TOOLCHAIN.md`).

## Inputs (local-only, never commit)

`../Materials/21 - Voyage of the Moonstone/xhtml/en/xhtml/lw/21votm/sect*.htm`
(350 sections, via `../download_books.sh`, gitignored) + EPUB fallback.
Override location with `$LONEWOLF_MATERIALS`.
Cover: `cover_epub` 21votm.epub (`cover_src` cover.jpg fallback name only).

## Outputs

- Generated `book21_full.ink`/`.json`/`.bin` (+ `.media`/`.eenk` sidecars
  when packaged) under `build/full/` — gitignored, never commit.
- `ingest_output/` — gitignored ingest metadata (no prose).
