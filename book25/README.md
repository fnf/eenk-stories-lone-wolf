# Book 25 — Trail of the Wolf (25totw)

Complete through P6 + QA-GATE (see `decisions.log` p6-*/qa-*).
Print-faithful 5-path veteran wizard per ruling A (New Senior 5 discs /
1-completion Superior 6 / 2-completion Sentinel 7 / 3-completion
Defender 8 / 4-completion Guardian 9, GWM quota 1/2/3/4/5 scaling,
+1 disc/+1CS/+2END per completion; improved disciplines flags-only
incl. Guardian tier per ruling D, rank gates as >= rank level);
Gold Crowns only, pouch cap 50, no shops per ruling B; Kai Weapon
named-triggers-only per ruling C (Raumas/Kaistar/Spawnsmite/Alema/
Valiance/Firefall — the six weapons B25 sects name).
P1 coded: puzzle diverts sect219->12 / sects39/256/293/348->20 /
sects11/300->105 (no hub sect; combat39/RNT44 census locks, 566
diverts, 349/350 reachable with sect38 documented unreachable).
P2 coded: rank gates (Guardian sect87 + sect223 x2 + sect304,
Defender-or-higher sect20, Sentinel-or-higher sect238, Superior
sects91/139) + Duadon previous-adventure gates sects49/67/132/294/
325 ->255 + Kai Weapon asterisk lifecycle (set49 / clearers
341/294/132/229 / gate153), discipline/item possession gates, takes/
erases (Iron/Copper Keys, Kraan Pipe, Dargorse Buds, Black Amulet,
jars, loot tunnels sects101/109/330/333), RNT bands x44 (rank mods
sects47/318), forced meals x7, deterministic losses/restores +
readability split sect282, GC loot sects101/330 (+2GC ea).
P3 coded: 5-path wizard (New Senior5 / Superior6 / Sentinel7 /
Defender8 / Guardian9 with completions/GWM quotas and CS/END bounds
scaling, GC creation pouch, B25 kit Axe/Sword/Quiver/Flute/Dagger/
Bow/2-Meals/Rope/Laumspur/Broadsword), meal loud prints x4
GH-exempt, generic Curing x311 (healing 311/39 disjoint).
P4 coded: bow-strict fire gates x12 + sect276 second-shot gate x1 +
entry arrow spends x10, danger lock {} (0 choice legs to death
terminals, census-verified), media47 (20 ill kept 1:1 + 27 small
inserts / 27 sects / 12 distinct; frontmatter PNGs unpacked).
P5 coded: combat specials (immunity F1 Mindblast-only sect84 + F3
all-forms sects140/172/183/187/222, zombie survive-3 + Kai-screen-
absent -3 + Platinum total-pool -5 (R1 ruling) sects140/172/187/222, sect265 enemy-
ignore + own-loss double, sect312 blindness -15, evade-after-N x7,
sect237 win-rounds partition, Kai named deltas Raumas+1/Kaistar+2/
Spawnsmite+1/Alema+2/Valiance+3/Firefall+3 all asterisk-gated),
jar/Finglas post-combat offers, formal gate audit +3 legs (TODO
19 -> 0).
P6: final audit (`tools/enrich_p6.py`, 1240 fail-loud checks (1148 P6 + 35 R1 + 36 R2 + 20 R3 +1 tunnel-sweep lock):
structure 350 knots/566 diverts, terminals 8, combat39 tuples +
all P5 setter families, RNT44 bands + roll-mods + rank mods
sects47/318, END losses 50 sects/52 occ + restores 0 (R1: +sect312 coded loss), meals x7,
GC pays 0 / gains occ2, danger {}/notice {} unmoved, gated116
cond dict exact (plain65/bow13/item10/newdisc8/duadon5/guardian4/
asterisk2/outcome2/superior2/neither1/surgeorscreen1/defender1/
sentinel1/sixth1/gold0 + tunnel gates loot/hurl/forfeit/jars/
decanters/gnallia/takes), P5 LEGS x3 lock, asterisk lifecycle +
Duadon/rank complements, bow census x13/x10, loud census, 5-path
wizard/VAR263 (263 declared VARs / 261 b25_ / 129 b25_has_,
declaration counts) audits, capped Curing x311, media47
(ill1-20 + small1-12, frontmatter PNGs unpacked) + cover 480x800,
labels <=85/digit-free, pool-completeness locks (special/pack
losable; Platinum cap-exempt + Gnallia Meals-section exclusions),
qa_config finals asserted).
AUDIT-ONLY at P6: no coded chunk change (PATCHES empty) — the
source possess-turn audit found every positive possession leg
already gated at P2/P4/P5 (the 3 P5 gates were the last genuine
misses; remaining hits are complements kept open).
RNT loud-shape derivation locked at QA-GATE: rnt_mix_skip [] /
rnt_bespoke_skip [] / rnt_unit_loop_skip [] (every RNT knot
partitions clean under the bare-roll check; parity sects128/151
single-dest auto-pass; rank-mod sects47/318 bands partition bare
rolls 0-9).
QA-GATE: `directed_b25` in shared `tools/qa/qa_fuzz.py`
(`directed_test "directed_b25"`: census116 exact, optimal plain
Senior5 + Guardian9 per-disc presets, new-disc/Superior/Sentinel/
Defender/Guardian tier presets with rank read from the
b25_rank_level VAR, puzzle edges x7 + wrong legs, asterisk arc
153->225/341 both legs, Duadon routes x5 ->255, rank-gate sectors
87/223/304 Guardian + 20 Defender + 238 Sentinel + 91/139 Superior
positives with rank negatives, sect96 Sixth-Sense always-true leg,
outcome partition sect237 win-low/win-high, bow fire legs x13
(search), item toggles x10, NULL visited206, all-on miss3
(51->197/153->225/237->293 complements), victory searches
4368/4368 Senior5 + 8008/8008 Superior6 + 11440/11440 Sentinel7 +
12870/12870 Defender8 + 11440/11440 Guardian9 combos reach 350,
legal union 349 nodes (all sects except documented-unreachable
38) / 116 gated / 8 terminals) and Monte Carlo enabled with N2000
probes (`mc_expect` blocks39/knots39, evAllow7/temp0/all-else 0,
FAILMID37 allowlist (R1 count correction: 37 sects = combat39 minus 237/268), timeouts check True, evdead/sword/dbl/shield/
helm/waist held False, helm cs/end 0/0).
`eenk-converter.json` lonewolf25 `lastUpdateTime` recomputed from
git history post-landing (per-book pattern; see `decisions.log`
p6-converter).
R1 review (Dec 11, 4 parallel audits parent-verified: combat39 tuples +
RNT44 bands exact except GW-Bow condition, sect graph pure DAG
566 edges/349 reachable, prose 1 unexplained drop, gated116/VAR263
exact): sect312 explosion -3 END coded (was prose-only; END losses
50/52, loud Lost 50/44); GW-with-Bow mods sects161/198/272 now read
b25_gwm_bow() proficiency; Kai-Weapon asterisk guards added to the
five WM helpers (lost weapon granted RetWM/GWM terms on a live
sect222 path); Platinum Amulet ruled total-damage shield (pool 5
absorbed across rounds, decremented; was per-round flat; MC
FAILMID37 unchanged); sects251/296 losses reordered before
meal/forfeit per source; sect30 source list printed (takes remain
P2 FP); label sweep (gated Use-it x37 named, possess-claiming
complements x22 honest, rank complements x6, sect153 possession
sentences, sect276 Fire-another-Arrow); sect181 hurl pool +Flute
(Hurtled->Hurled), sect103 lose_last pool completed (+rope/flute/
tinderbox/pewter/spike), offerable-special pool +Black Amulet/Wolf
Brooch, pack_used duplicate term dropped; veteran Spike declaration
page (vet_pack_spike, gamerulz carry-over; sects57/108 leg live);
Obhanthor/Venell Grand-Huntmastery meal arm (fn9/fn14); rules.ink
comment census sweep; p6 checks 1148->1183. Deterministic JSON
982831B `83486f8b`/plain BIN 782624B `cb275149` byte-identical x2+restore,
snapshot BIN `17a5e4b1`/.media `d58a2704` unchanged/.eenk `c2f48e6d`
verified; qa_full/fuzz/MC PASS; B24 regression PASS md5-exact;
no engine/shared change (qa_fuzz untouched). Ruled-kept: sect96
automatic Sixth Sense, survive-3 print (B24 precedent), readability
split sect282 only (QA gate clean), Gnallia-first meal helpers +
post-combat-only jar surfacing (series precedent).
R2 review (Dec 11, 4 parallel audits parent-verified: wizard/rules state
0 live defects (Back-chain symmetric, reset union 263/263), combat39/
RNT44/Kai-named/clone-parity exact, prose/graph/media 0 unexplained
drops (2538 sentence units classified, DAG 566, media47 1:1), gated116/
VAR263 exact): pack_used() R1 comment sat mid-expression and Ink //
truncated the return, silently dropping 7 tail terms (keys/pipe/buds/
finglas/Gnallia/jar slots -- pack cap undercounted, jars counted 0);
comment moved + p6 lock now strips // (live R1 regression fixed);
sect265 doubling read literally (any END lost round 1 incl. surge
costs, post-surge reader x3 clones); generic-complement label sweep
extension (bare Do-not/Not/Nor-a/Choose-not x46 renamed from sibling
blocks, Duadon + sect168/201/211 dicts); sect181 hurl generic
tokens pruned 23->1 Torch (39->17 choices, TUNNEL_CONDS updated);
lose_last Laumspur branch before generic remove; rules/enrich comment
+ doc census sweep (p6 stale END/hurl/FAILMID strings, Platinum
wording); wizard Back-chain lock (23 vet targets) in enrich_p6;
p6 checks 1183->1219. Deterministic JSON 976788B `041cbba1`/plain BIN
777632B `22a42289` byte-identical x3 incl restore, snapshot BIN
`02b9911c`/.media `d58a2704` unchanged (no media change)/.eenk
`8d2aae9f` verified + plain restored; qa_full/fuzz/MC PASS (FAILMID37
unchanged); B24 regression PASS md5-exact; no engine/shared change
(qa_fuzz untouched, no gate set changed). Ruled-kept: sect42 rod wish
leg, name/kai Back absence (B24 parity), special-cap display-only,
pouch_rolled write-only parity, F1 Psi-surge open, Answer-N labels,
readability sect11 (<40 gate clean).

R3 review Dec 11: 4 fresh audits parent-verified (numeric source-first
re-derivation 0 live defects: END 52 occ/50 sects, meals x7, gold x2,
combat39/RNT44/Kai x6 exact; wizard per-page Back-rollback + illegal-start
trace 0 live defects, VAR263/263 reset union; prose 0 drops/artifacts in
703-choice built-output scan). Fixes: label survivors renamed in
enrich_p2 -- "or do not." derivation (sects203/271 + sect253 honest
Do-not forms), sects167/220/224 Nor-either/any complements + sect29
Use-neither (sibling-derived Choose-not forms), bare Continue. branches
sects43/124, pronoun Avoid-them/Attack-them sects215/295/327/335;
enrich_p6 frag/pool locks now count comment-stripped rules.ink (roll_rnt
+20 live want 4->3: the 4th was a comment -- the R2 pack_used class);
wizard Back lock rebuilt as per-stitch table x34 (was existence-only
over 23 targets); dead locals removed (p2 _hurl181 sid, p3 gen_curing
discard, p4 deque import, p6 seen); rules.ink predecessor comments
repointed to B25 facts (exch37/Silver Bow/timed gate/Alether/combat_temp/
sect80 reader, sect288 reset parentheticals dropped, pay_gold/is_senior
0-caller notes); tools README rank-gates x7 sects/x8 legs.
p6 checks 1219->1239. Deterministic JSON 976890B `b743edf3`/plain BIN
777744B `e6db4cb9` byte-identical x3 incl restore, snapshot BIN
`9235246e`/.media `d58a2704` unchanged/.eenk `c0daf70e` verified + plain
restored; qa_full/fuzz/MC PASS (FAILMID37 unchanged); B24 regression
PASS md5-exact; no engine/shared change (qa_fuzz untouched).

Locked at P1: 350 sections; terminals
[61, 227, 249, 269, 297, 323, 336, 350]; puzzles sects219/39/256/
293/348/11/300 (numbered-entry diverts to sects12/20/105).
`qa_config.py` locks: expects 39/39/44 + lists, orphan_allow [38]
(sect38 documented unreachable, fn7), danger_choices {},
notice_texts {}, readability_focus [282], mech allows []/[], rnt
skips []/[]/[].

Deterministic JSON 976890B `b743edf3`, plain BIN 777744B
`e6db4cb9` (SDE-pinned; byte-identical on rebuild x3 incl. restore), snapshot BIN
777744B `9235246e` (header stamp differs in media mode), .media
746592B `d58a2704` (unchanged by R1/R2/R3), .eenk 690368B `c0daf70e` — snapshot verified,
then plain restored (sidecars deleted first). (R3 finals; R2 finals were
JSON 976788B `041cbba1`/BIN 777632B `22a42289`; R1 finals were
JSON 982831B `83486f8b`/BIN 782624B `cb275149`; P6 finals were JSON
977035B `71718506`/BIN 778432B `e0e1d429`.)
Build artefacts stay gitignored in `build/` (see `decisions.log`
p6-baseline/p6-final).

## Building

```bash
PYTHON=py SOURCE_DATE_EPOCH=1700000000 INKCPP_CL=<path-to-inkcpp_cl.exe> bash book25/build.sh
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

`../Materials/25 - Trail of the Wolf/xhtml/en/xhtml/lw/25totw/sect*.htm`
(350 sections, via `../download_books.sh`, gitignored) + EPUB fallback.
Override location with `$LONEWOLF_MATERIALS`.
Cover: `cover_epub` 25totw.epub (`cover_src` cover.jpg fallback name only).

## Outputs

- Generated `book25_full.ink`/`.json`/`.bin` (+ `.media`/`.eenk` sidecars
  when packaged) under `build/full/` — gitignored, never commit.
- `ingest_output/` — gitignored ingest metadata (no prose).
