// combat_smoke.ink — combat tunnel test (no book text, committable).
INCLUDE ../../engine/crt.ink
INCLUDE ../../engine/toolkit.ink
INCLUDE ../rules.ink

Test 1: weak foe, no evade.
-> combat("Test Foe", 5, 6, 0, 0, 0) ->
Result1: {combat_result}. END {lw_end}.
Test 2: peer foe, evade allowed after 1 round (pick Evade = choice 1).
-> combat("Peer Foe", 12, 50, 1, 1, 0) ->
Result2: {combat_result}. END {lw_end}.
-> END
