// smoke.ink — engine compile smoke test (no book text, committable).
INCLUDE ../../engine/crt.ink
INCLUDE ../../engine/toolkit.ink
INCLUDE ../rules.ink

Smoke start. CS {lw_cs} END {lw_end}/{lw_end_max} gold {gold}.
~ temp r = roll_rnt()
Rolled {r}. Col for ratio -3: {ratio_to_col(-3)}. Enemy loss col6 rnt5: {crt_enemy_loss(6, 5)}. LW loss col6 rnt5: {crt_lw_loss(6, 5)}.
Pack used: {pack_used()}. Has healing: {has_disc(Healing)}.
-> END
