# book08/tools — enrich passes (P15 DONE, RNT presentation)

- `enrich_p1.py` — combat/RNT mechanics (37/39, venom/temp/win_branch/capped; 53 sids; RNT 16 true).
- `enrich_p2.py` — gates+bulk (TODO 101→0, Path/Div/Psi/Dagger/Meal/Bow/Pass/SilverBow/Rendalim/fare/fortune gates, Lune takes, meals, riddles 112/126/141/338→3/16/59/7, splits 1/350; 89 sids+2).
- `enrich_p3.py` — meal/heal (b8_require_meal Hunt-first + generic Curing 313 + heal-post 37 win-only; 7 explicit).
- `enrich_p5.py` — danger9 (31/132/142/211/216/258/283/337/344) + notices 211/283 (+258 in P10 → total 3) (2+9).
- `enrich_p6.py` — small 13 placements (11 unique, s5/s11 reuse) + cover/thumb verify.
- `enrich_p9.py` — review: Bow 14 strict + arrow 10 erases + Fireseed 5 gates/3 consumes + forced 13 + healing 3 (=16) gates/consumes + labels (Use-it/Throw/Crush/Prefer/Do-so/have-no/Laumspur) + loud 16 (67 sids).
- `enrich_p10.py` — review2: 21 discipline gates + 123/194/204/305 item gates + 214 labels + 130 flag + 258 notice + 168/201 caps + jar37 (31 sids + generic36).
- `enrich_p11.py` — review3: Sword4/Lodestone/Pass gates + 305/242 choices + 269 toolkit + 287/13 combat + loud2/labels4/caps2 (18 sids).
- `enrich_p12.py` — review4: single-potion 331/349/178/156 + 87/269 Bow-kept + 269 Mace + 258/187 Bow loud + 89/299 board + 214 taxonomy + 143/37/194 labels + 64/321 multi-Sack + 306 Map/Meal + 312 Scroll + 168 top-up (19 sids).
- `enrich_p13.py` — review5: Alether pre-offer x38 (74 excluded) + 214 gates/fallback + 116 gate + 316/242 have-ring + 269 branch + 135/107 labels + 87/42/228/191/202 guards + 13/74 revert + 241 comment (15 sids + generic38).
- `enrich_p14.py` — review6: 13 cap6 + 258 gate + 316 afford + 269 comments (4 sids).
- `enrich_p15.py` — RNT presentation (Issue #3 follow-up, verify 16/16 + loud sweep 18/86, arrows verify-only; 0 patched).

No p4 by design (rules-only: creation wizards + WM 9-pick + kit/carryover + circles in `rules.ink` 4045L). No p7 (B7-only follow-up, N/A B8) / p8 (unused number, both books jump p7/p6→p9) by design.
P9 touches sections only (no rules change; END-revert survey 13/74 verified).
P10 touches sections + rules (R1/Psi/Tutelary/Bow-held/Vet SilverBow-Helm-Mace/quiver/Press-on/met-jako).
P11 touches sections + rules (Alether+2/towel-wipe/comments/flask + Sword/Lodestone/Pass/305/242/269/287/13/loud/labels/caps).
P12 touches sections + rules (Tutelary-fix/Bow-loss/offer-guard/reserved + consume-guards/Bow-kept/Mace/Sack/Map/labels/top-up).
P13 touches sections + rules (Alether-pre/meals/Vet/reserved + gates/guards/labels/revert) + harness sync (p2/p9/p10 supersede-skips, p9 331 check, p11 comments).
P14 touches sections + rules (win_branch-timeout + 13/258/316/269).
P15 touches sections only (RNT verify + loud sweep 18/86; no rules change).
VAR-pack swaps stay leave-only (B7 precedent).

Per-book op lists by design (must not embed book text). Argless by design
(they resolve their book dir from `__file__`); never hardcode book paths
that `book.json` already provides. Idempotent (markers, safe re-run).
