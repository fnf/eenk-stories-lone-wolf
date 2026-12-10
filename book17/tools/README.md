# book17/tools — enrich passes

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe pipeline re-run; p4 standalone
post-P5 errors on its stage-local danger census by design).

P1: `enrich_p1.py` — combat overrides (52 p.combat sects: plain/temp/
win_branch/threshold clones + sect-local flags), RNT coding (32 sects:
silent mods, loud picks, margin sect123), numbered riddle diverts
(sects69/213/322).
P2: `enrich_p2.py` — gates/takes/losses/gold/basic meals/nav/evade
rulings + Dessi Stone state + sect1 readability split; TODO 143->0
(B16 P2 pattern adapted to the B17 sparse census: 3 forced meals,
1 real gold txn, 0 weapon/bow take sects, Lune inert). Passes P3-P6 landed phase-by-phase (wizards/meal-heal, danger/
notice, media, bow, discipline gates, audit), each updating
`book.json`/`build.sh` and `decisions.log` as they landed (B16
pattern). R1 folded its fixes into the originating passes (no P7):
p1 sect75/77, p2 sect58/171, p3 curing sweep + Restored-0 guards,
p5 sect64 gate + 73 label renames, p6 locks (gates82, VAR63).
R2 folded likewise (no P7): p1 sects110/167/123/35/281, p2 sect171,
p5 decliner/label sweep, p6 locks (double2/sword flip) + rules Dessi gate.
R3 folded likewise (no P7): p1 sect77 spike-fight Somm suppression, p2 survivor
prints x35, p5 label sweep x11 legs, rules Dessi no-stack guard + latent parity,
p6 locks updated; public sync at R3 (B14-B16 pattern).
P3: `enrich_p3.py` — meal/restore upgrades (hunt-first loud sects
270/298/314, actual-delta restores sects16/155) + rules-census
validation of the P3 wizard block in `rules.ink` (New/Veteran
wizards, kit Broadsword, Vet fixed-8 Sun Thane, Sabito Vet-only,
Laumspur win-exit offer, tagazin reset).
P4: `enrich_p4.py` — danger/notice (danger suffixes sects64->238/
90->215, notice 0) + media (44 placements/33 distinct: 20 large ills
+ 24 small inserts, illstrat exact, cover-fit verified; packaging via
shared `tools/package_media.py`, not pipeline) + bow-strict (census
24: BOW1 x9 fire legs, entry erases x3 at sects244/281/287, Silver Bow
sync verified; B16 P5/P6/P9 mechanisms in one sectioned pass).
P5: `enrich_p5.py` — formal discipline-gate audit (B16 P10 pattern:
47 new visibility-only gates plain24/tier12/Somm9/item2, generic
Use-it renames x13 on new legs, census 81 gated (82 at R1) + 11 ruled-open;
history/mind open rulings, Sun Thane sole-inbound entry gates,
two-handed/Somm-bar/immunity proxy holds asserted fail-loud;
R1 rewrote the two-handed/Somm-bar bonus forms).
P6: `enrich_p6.py` — final audit-only invariants (`// P6:` unused;
PATCHES empty, writes nothing, fail-loud; B16-P11 pattern: structure
350/537, combat52/RNT32, danger2 (1 at R1), gates81 (82 at R1)/bow24 exact, meals/gold/
END-loss censuses, WIZ/VAR63/media44 locks, MC+directed final locks).

Pipeline (`book.json`, P6): gen_crt -> ingest -> draft -> enrich_p1 ->
enrich_p2 -> enrich_p3 -> enrich_p4 -> enrich_p5 -> enrich_p6 -> fix_bold_cond ->
compile -> qa (qa_full + qa_fuzz + qa_montecarlo).
Pipeline complete through P6 (= B16 P11 + QA-GATE).
