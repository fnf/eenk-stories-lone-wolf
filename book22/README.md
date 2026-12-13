# Book 22 — The Buccaneers of Shadaki (22tbos)

Complete through P6 + QA-GATE (see `decisions.log` p6-*/qa-*).
Series reset (Moonstone excluded from any Book 23 carry): veteran
Superior carry-over builder (completed Book 21) + new Senior
wizard (pick 5 of 16 GM disciplines, GWM exactly 1, kit pick 5
max 2 Weapons); Kai Weapon +5 base with NAMED triggers only
(situational table inert); single pouch, Nobles = Gold Crowns
alias; Curing capped at 10 END/adventure. NO
Sommerswerd/Platinum/Skarn wizard grants.
P1 coded: puzzle diverts sect2->80 / sect107->120 (+ combat25/
RNT38 census locks, 531 diverts, 0 unreachable).
P2 coded: gates/takes, Nobles single-pouch alias + shops
sects57/156/61 + sell tunnels 156/164/278, confiscation family
(gaol sects52/148/210/228/345, sect20, sect221 chain, sect223),
RNT bands x38, forced meals x8, restores sects15/119/267.
P3 coded: wizards (new Senior 5-of-16 + veteran Superior
carry-over builder, improved-discipline flags-only with sect234
base behaviour), meal loud prints x8, sects24/78 gates, capped
Curing x325 (healing 325/25 disjoint).
P4 coded: danger suffixes x5 legs (sects2/107/133/163/292,
danger lock {2:303, 107:158, 133:236, 163:316, 292:27}), bow-
strict fire gates x9 + entry arrow spends x6 new (sect247
spend-2 P2-held; sect274 GWM-Bow spend-before-roll; sect222 is
the Gaolers combat, no bow result), media44 (20 ill verified 1:1
+ 24 small inserts copied).
P5 coded: psychic immunity x7 in two families (Tzoog
Mindblast-only x5, Nigumu-sa all-forms x2), temp/named Kai
Weapon triggers (Valiance x11, Ulnarias/Spawnsmite sects67/166,
sect67 oxygen -4), Kholo double-psychic x2, ignore/unarmed/
forced-unarmed/timed-survival (Sesketera sects106/245) shapes,
Alether/Seota hooks, Talisman +2, discipline gate audit x40
legs (TODO 13 -> 0).
P6: final audit (`tools/enrich_p6.py`, 921 fail-loud (890 at P6/R1 + 21 R2 locks + 10 R3 locks) checks:
structure 350 knots/531 diverts, terminals 10, combat25 tuples +
all P5 setter families, RNT38 bands + roll-mods, END losses
40 sects/46 occ (R1 sect208) + restores, meals x8, gold pays 27 occ/14 sects,
danger lock unmoved, gated87 cond dict exact (plain46/superior3/
newdisc12/bow9/gold14/itemmisc3; R1 resp.), bow census, loud census,
Senior+Veteran wizard/VAR165 (165 declared VARs / 163 b22_ / 90
b22_has_, declaration counts) audits, capped Curing
x325, media44 (ill1-20 + small1-12, frontmatter PNGs unpacked) +
cover 480x800, labels <=85/digit-free, qa_config finals
asserted). One coded change at P6: sect174 Blanket leg gated on
`b22_has_blanket` (shop sect57 setter; P5 documented-open
discharged). Sect170 Barrakeesh history leg stays OPEN
documented (no visited setter exists; cross-book history legs
ungated in all prior books). Stale "TODO"-word comments in
enrich_p2/rules reworded: TODO sweep is literally zero.
QA-GATE: `directed_b22` in shared `tools/qa/qa_fuzz.py`
(`directed_test "directed_b22"`: census87 exact (83 at QA-GATE; R1 gates), 9 optimal
Senior5 per-disc presets + 3 new-disc presets + 9 optimal
Veteran6 per-disc presets + Veteran6 Superior-leg route, NULL
visited256, bow/gold/item routes, immunity/Kholo/named/oxygen/
shapes/Alether/Seota/confiscation/sect106/meals/gold-pay/finale
textual locks, all-on ceiling visited350 miss none, victory
search 4368/4368 Senior5 + 8008/8008 Veteran6 combos reach 350,
legal union 350 nodes / 87 gated / 10 terminals) and Monte
Carlo enabled with N2000 probes (`mc_expect` blocks25/knots25,
evAllow0/temp0/all-else 0, ALLOW25 = combat list, timeouts
check True, evdead/sword/dbl/shield/helm/waist held False,
helm cs/end 0/0).
`eenk-converter.json` lonewolf22 `lastUpdateTime` is
2026-12-11T08:56:18Z (its R3 commit — the last change to its
output-determining files; see the root README converter-manifest
rule. This supersedes the keep-cloned note in `decisions.log`
p6-converter).

Preliminary later-phase rulings (recorded in `decisions.log`
p0-rulings-deferred, superseding clone behaviour where they
conflict): veteran carry-over print-faithful; single pouch
with Nobles=Gold alias; named Kai Weapon triggers only.

Locked at P1: 350 sections; terminals
[9, 27, 44, 158, 162, 236, 303, 316, 321, 350]; puzzle-gated
finale via sect214 RNT -> sects2/107 -> answers 80/120 -> sect15
-> sect350 (coded at P1). `qa_config.py` locks: expects
25/25/38 + lists, orphan_allow [], danger lock above,
readability_focus [1, 119, 49, 8], mech allows []/[], rnt
skips []/[]/[].

R1 review (Dec 11, see `decisions.log` r1-*): sect208 -4 END coded
(enrich_p2, was draft-missed); sect347 Kai-alchemy leg gated +
sects23/30/232 buy legs gold-gated (census83->87); sect140 BOW2 gate
(enrich_p4); label sweep x37 via enrich_p5 R1_RENAMES; confiscated
pack consumables blocked at sects207/222 (rules offer knots); sect164/
223 special pool aligned with offerable gate (+Kutyan/Temujun/Iron
Skull); Iron Key removed from pack accounting (rules); Kholo double
narrows to named Kai-surge/Mindblast forms (rules); sect223 print
actual gold lost; directed Senior toggles purified (qa_fuzz); doc
hygiene Books 1-22. Curing silent tick + sect156 6-arrow pack gate +
wish legs sects31/242/243/277 ruled-kept (see decisions.log).

R2 review (Dec 11, see `decisions.log` r2-*): fresh-lens audits
(numeric sweep 0 defects); Nhang Doll sect126 legs carry buy-toggle
pack form (full-pack 11th-slot bypass fixed); Seota offer entry
guards mirror loop-top (usable under gear confiscation, held under
total); sect7/206 loot prints actual-of-nominal; quiver sell/erase
strands arrows=0 (sect156 rebuy unblocked); label sweep x40 via
enrich_p5 R2_RENAMES; QA textual locks for R1+R2 fixes in
enrich_p6 (922 checks incl. tunnel-sweep lock) + directed_b22 COND_LOCK sect232/126.
R3: Bow/Silver Bow join weapon loss/sale pools (sects54/164); sect164
pack sale generic pool (Meals last-resort); label sweep x5 (sect170
Not., crossing fares x3, sect278 leave); offer header Cowana segment
dropped (0 B22 setters); rename-text + behaviour QA locks in p6.
Deterministic JSON 939649B `4fa0dfa1`, plain BIN 778720B
`e90bc27f`, .media unchanged `a6588504` (delete sidecars before
plain restore).

## Building

```bash
PYTHON=py bash book22/build.sh
```

Pipeline (`book.json`): gen_crt -> ingest -> draft -> enrich_p1 ->
enrich_p2 -> enrich_p3 -> enrich_p4 -> enrich_p5 -> enrich_p6 ->
fix_bold_cond -> compile -> qa (qa_full + qa_fuzz + qa_montecarlo).
The full pipeline passes end-to-end at P6+QA-GATE (see
`decisions.log` qa-baseline). Without `inkcpp_cl` on
PATH/`$INKCPP_CL` the `.bin` step WARNs and keeps any stale `.bin`
(build still RC0, `.json` always rebuilt). For the device `.bin`,
point `INKCPP_CL` at eenky's `inkcpp_cl.exe` (see `../TOOLCHAIN.md`).

## Inputs (local-only, never commit)

`../Materials/22 - The Buccaneers of Shadaki/xhtml/en/xhtml/lw/22tbos/sect*.htm`
(350 sections, via `../download_books.sh`, gitignored) + EPUB fallback.
Override location with `$LONEWOLF_MATERIALS`.
Cover: `cover_epub` 22tbos.epub (`cover_src` cover.jpg fallback name only).

## Outputs

- Generated `book22_full.ink`/`.json`/`.bin` (+ `.media`/`.eenk` sidecars
  when packaged) under `build/full/` — gitignored, never commit.
- `ingest_output/` — gitignored ingest metadata (no prose).
