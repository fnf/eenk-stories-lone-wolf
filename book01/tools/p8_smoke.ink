// p8_smoke.ink — P8 guard tests (no book text, committable).
// Exercises duplicate/zero/full/dead/WS-protect/helpers. No choices (functions only).
// Compile: inklecate p8_smoke.ink. Sim-run in eenky, verify all PASS.
INCLUDE ../../engine/crt.ink
INCLUDE ../../engine/toolkit.ink
INCLUDE ../rules.ink

P8 smoke start.
~ temp fails = 0
// Duplicate weapon (Sword twice; start kit has Axe).
~ temp r1 = add_weapon(Sword)
~ temp r2 = add_weapon(Sword)
{ r1 == 1 and r2 == 0:
Dup-weapon PASS (1,0).
- else:
~ fails = fails + 1
Dup-weapon FAIL ({r1},{r2}).
}
// Duplicate pack (Rope twice).
~ temp r3 = add_pack(Rope)
~ temp r4 = add_pack(Rope)
{ r3 == 1 and r4 == 0:
Dup-pack PASS.
- else:
~ fails = fails + 1
Dup-pack FAIL ({r3},{r4}).
}
// Zero/negative meals + laumspur (no slot created).
~ temp m0 = meals
~ temp r5 = add_meals(0)
~ temp r6 = add_meals(-1)
~ temp r7 = add_laumspur(0)
{ r5 == 0 and r6 == 0 and r7 == 0 and meals == m0 and not (pack ? Herbs):
Zero-req PASS.
- else:
~ fails = fails + 1
Zero-req FAIL ({r5},{r6},{r7}).
}
// Vordak 3rd (pack has Rope only + meals; space available).
~ temp v1 = add_vordak_gem()
~ temp v2 = add_vordak_gem()
~ temp v3 = add_vordak_gem()
{ v1 == 1 and v2 == 1 and v3 == 0:
Vordak-3rd PASS.
- else:
~ fails = fails + 1
Vordak-3rd FAIL ({v1},{v2},{v3}).
}
// Eat at full (no waste).
~ lw_end = lw_end_max
~ laumspur = 1
~ pack += Herbs
~ temp r8 = eat_laumspur()
{ r8 == 0 and laumspur == 1:
Eat-full PASS.
- else:
~ fails = fails + 1
Eat-full FAIL ({r8},{laumspur}).
}
~ pack -= Herbs
~ laumspur = 0
// Drink when active (no consume).
~ pack += Potion
~ potion_active = 1
~ temp r9 = drink_potion()
{ r9 == 0 and (pack ? Potion):
Drink-active PASS.
- else:
~ fails = fails + 1
Drink-active FAIL ({r9}).
}
~ potion_active = 0
~ pack -= Potion
// can_undo stack-based (page ignored).
~ disciplines = ()
~ temp u0 = can_undo(0)
~ disciplines += Hunting
~ disciplines += Tracking
~ temp u1 = can_undo(0)
~ temp u2 = can_undo(1)
{ u0 == 0 and u1 == 1 and u2 == 1:
Undo PASS ({u0},{u1},{u2}).
- else:
~ fails = fails + 1
Undo FAIL ({u0},{u1},{u2}).
}
~ disciplines = ()
// WS-protect remove (Axe+Sword, WS Sword -> drops Axe first).
~ disciplines += Weaponskill
~ ws_weapon = Sword
~ weapons = (Axe)
~ weapons += Sword
~ temp rm = remove_one_weapon()
{ rm == 1 and (weapons ? Sword) and not (weapons ? Axe):
WS-protect PASS.
- else:
~ fails = fails + 1
WS-protect FAIL (rm={rm} w={weapons}).
}
~ disciplines = ()
// Healing helper merge + zero.
~ temp h1 = add_healing_potion(1)
~ temp h2 = add_healing_potion(1)
~ temp h0 = add_healing_potion(0)
{ h1 == 1 and h2 == 1 and healing_potion == 2 and h0 == 0:
HealHelper PASS.
- else:
~ fails = fails + 1
HealHelper FAIL ({h1},{h2},{h0} n={healing_potion}).
}
P8 smoke done. Fails: {fails}.
-> END
