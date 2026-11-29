// rules.ink - Book 04 per-book extensions + character-creation wizard(s).
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// P4: choose_path + new_character_new (RNT stats, 5 discs, WS, pick-6/9 outfitting) + veteran_character (6/7/8 discs, steppers, WS, weapons, toggles, meals) + can_undo7/8 + b4_undo8. P1 combat/P2 torch/P3 Alether intact.
// P4 scope: B4 issue Map+Badge+gold RNT+10; New up to 6 of 9; Veteran 6/7/8 + carryover (Helmet/Chainmail/Shield/Sword/Firesphere/Waistcoat/Laumspur2/Gorn/Backpack/Meals, no Seal/Pendant).
// P7: b4_sync_torch_swap (repairs pooled-Torch mirror after toolkit swap offers; engine untouched).

// P2: slot-aware pack (torch count mirror + pick/shovel 2 slots each). Toolkit calls this.
=== function pack_slots_used() ===
~ temp n = LIST_COUNT(pack) + meals
{ b4_torch_count > 0:
    ~ n = n + b4_torch_count - 1
}
{ b4_torch_count <= 0 and pack ? Torch:
    ~ n = n - 1
}
{ b4_has_pick == 1:
    ~ n = n + 2
}
{ b4_has_shovel == 1:
    ~ n = n + 2
}
~ return n

=== function pack_used() ===
~ return pack_slots_used()

=== function add_pack(item) ===
{ has_backpack == 0:
    ~ return 0
}
{ pack ? item:
    ~ return 0
}
// P2: Torch must use add_torch (count mirror), no direct add
{ item == Torch:
    ~ return 0
}
{ pack_used() >= 8:
    ~ return 0
}
~ pack += item
~ return 1

// P1: real combat (B3 port: combat/capped/capped_carry/drain/surprise + temp/breath/oneround) + rank/pick-shovel helpers.

// ---------- Book04 P1: combat core (ported from book03/rules.ink) ----------
// Verbatim bodies incl dead-guards/stale-clears; B3 inline notes kept as provenance.

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// Book03 P12: dead-entry guard (combat, parity with offer_*/take_*)
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0 // Book03 P12: stale-clear (evade-chain hygiene)
~ capped_foe_end = 0 // Book03 P13: stale-clear (capped, carry-chain hygiene timeout->normal left stale)
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ combat_result = ""
- (loop)
~ round = round + 1
~ ratio = b4_effective_cs(immune_mb) - ecs
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
// Book02 P2: undead double (caller sets double_eloss=1; K/0 unaffected)
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0: // Book03 P13: Sword-gate (undead double requires Sword, Helghast unconditional safe)
    ~ eloss = eloss * 2
}
{ eloss >= 999:
    ~ foe_end = 0
}
{ eloss < 999:
    ~ foe_end = foe_end - eloss
}
{ foe_end < 0:
    ~ foe_end = 0
}
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
{ auto == 1 and eloss >= 999 and lloss >= 999:
    {""}**R{round}: foe down / you fall (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss >= 999 and lloss < 999:
    {""}**R{round}: foe down / you -{lloss} (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss < 999 and lloss >= 999:
    {""}**R{round}: foe -{eloss} / you fall (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss < 999 and lloss < 999:
    {""}**R{round}: foe -{eloss} you -{lloss} (E{lw_end}/F{foe_end}).**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b4_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**Foe -{eloss}. Blow mortal!**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds:
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- Capped combat (win-within-N vs still-after-N; P2) ----------
// Same as combat() but if neither side is dead after max_rounds rounds,
// sets combat_result = "timeout" and returns (caller diverts to still-target).
// Evade offered once before forcing timeout (no extra round).
=== combat_capped(name, ecs, eend, allow_evade, evade_rounds, immune_mb, max_rounds) ===
// Book03 P12: dead-entry guard (combat_capped, parity with offer_*/take_*)
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0 // Book03 P12: stale-clear (evade-chain hygiene)
~ capped_foe_end = 0 // Book03 P13: stale-clear (capped, carry-chain hygiene timeout->normal left stale)
// P8: clamp max_rounds >= 1 (max==0 would timeout after 1 round unexpectedly).
{ max_rounds < 1:
    ~ max_rounds = 1
}
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ combat_result = ""
- (loop)
~ round = round + 1
~ ratio = b4_effective_cs(immune_mb) - ecs
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
// Book02 P2: undead double (caller sets double_eloss=1; K/0 unaffected)
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0: // Book03 P13: Sword-gate (undead double requires Sword, Helghast unconditional safe)
    ~ eloss = eloss * 2
}
{ eloss >= 999:
    ~ foe_end = 0
}
{ eloss < 999:
    ~ foe_end = foe_end - eloss
}
{ foe_end < 0:
    ~ foe_end = 0
}
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
{ auto == 1 and eloss >= 999 and lloss >= 999:
    {""}**R{round}: foe down / you fall (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss >= 999 and lloss < 999:
    {""}**R{round}: foe down / you -{lloss} (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss < 999 and lloss >= 999:
    {""}**R{round}: foe -{eloss} / you fall (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss < 999 and lloss < 999:
    {""}**R{round}: foe -{eloss} you -{lloss} (E{lw_end}/F{foe_end}).**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b4_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**Foe -{eloss}. Blow mortal!**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds:
    ~ auto = 0
}
{ auto == 1 and round >= max_rounds:
    {""}**Still fighting after {max_rounds} rounds.**
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "timeout"
    ->->
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ clear_potion()
    ~ clear_alether()
        ~ suppress_unarmed = 0
        ~ double_eloss = 0
        ~ combat_result = "timeout"
        ->->
    }
    { round < max_rounds:
        -> loop
    }
+ { round < max_rounds } [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- Book02 P2: combat with per-round END drain (Helghast Mindforce) ----------
// Same as combat() + drain/round unless Mindshield, applied after CRT before win/dead.
// drain: END lost per round (e.g., 2). Mutual kill -> dead (win requires foe<=0 and lw_dead==0).
=== combat_drain(name, ecs, eend, allow_evade, evade_rounds, immune_mb, drain) ===
// Book03 P12: dead-entry guard (combat_drain, parity with offer_*/take_*)
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0 // Book03 P12: stale-clear (evade-chain hygiene)
~ capped_foe_end = 0 // Book03 P13: stale-clear (capped, carry-chain hygiene timeout->normal left stale)
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ temp drain_loss = 0
~ combat_result = ""
- (loop)
~ round = round + 1
~ ratio = b4_effective_cs(immune_mb) - ecs
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0: // Book03 P13: Sword-gate (undead double requires Sword, Helghast unconditional safe)
    ~ eloss = eloss * 2
}
{ eloss >= 999:
    ~ foe_end = 0
}
{ eloss < 999:
    ~ foe_end = foe_end - eloss
}
{ foe_end < 0:
    ~ foe_end = 0
}
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
~ drain_loss = 0
{ lw_dead == 0 and not has_disc(Mindshield) and drain > 0:
    ~ drain_loss = drain
    ~ lw_end = lw_end - drain_loss
    ~ check_death()
}
{ auto == 1 and eloss >= 999 and lloss >= 999:
    {""}**R{round}: foe down / you fall (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss >= 999 and lloss < 999:
    {""}**R{round}: foe down / you -{lloss} (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss < 999 and lloss >= 999:
    {""}**R{round}: foe -{eloss} / you fall (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss < 999 and lloss < 999:
    {""}**R{round}: foe -{eloss} you -{lloss} (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and drain_loss > 0:
    {""}**Mindforce -{drain_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b4_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**Foe -{eloss}. Blow mortal!**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ auto == 0 and drain_loss > 0:
    {""}**Mindforce -{drain_loss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds:
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- Book02 P6: combat with free surprise rounds ----------
// Same as combat() + free_rounds (ignore all LW losses incl K when round<=free).
// free_rounds: number of opening rounds with no LW damage (e.g., 2).
=== combat_surprise(name, ecs, eend, allow_evade, evade_rounds, immune_mb, free_rounds) ===
// Book03 P12: dead-entry guard (combat_surprise, parity with offer_*/take_*)
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0 // Book03 P12: stale-clear (evade-chain hygiene)
~ capped_foe_end = 0 // Book03 P13: stale-clear (capped, carry-chain hygiene timeout->normal left stale)
// Book02 P7: clamp free_rounds >= 0 (mirror capped clamp)
{ free_rounds < 0:
    ~ free_rounds = 0
}
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ combat_result = ""
- (loop)
~ round = round + 1
~ ratio = b4_effective_cs(immune_mb) - ecs
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
// Book02 P6: free surprise rounds (ignore all LW losses incl K)
{ round <= free_rounds:
    ~ lloss = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0: // Book03 P13: Sword-gate (undead double requires Sword, Helghast unconditional safe)
    ~ eloss = eloss * 2
}
{ eloss >= 999:
    ~ foe_end = 0
}
{ eloss < 999:
    ~ foe_end = foe_end - eloss
}
{ foe_end < 0:
    ~ foe_end = 0
}
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
{ auto == 1 and eloss >= 999 and lloss >= 999:
    {""}**R{round}: foe down / you fall (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss >= 999 and lloss < 999:
    {""}**R{round}: foe down / you -{lloss} (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss < 999 and lloss >= 999:
    {""}**R{round}: foe -{eloss} / you fall (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss < 999 and lloss < 999:
    {""}**R{round}: foe -{eloss} you -{lloss} (E{lw_end}/F{foe_end}).**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b4_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**Foe -{eloss}. Blow mortal!**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds:
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- Book03 P2: capped combat with residual carryover ----------
// Same as combat_capped() but on timeout stores residual foe END in
// capped_foe_end so the caller can run a residual phase for routing-only
// (win-fast->A else timeout->residual->B). double_eloss handling kept.
=== combat_capped_carry(name, ecs, eend, allow_evade, evade_rounds, immune_mb, max_rounds) ===
// Book03 P12: dead-entry guard (combat_capped_carry, parity with offer_*/take_*)
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0 // Book03 P12: stale-clear (evade-chain hygiene)
~ capped_foe_end = 0 // Book03 P13: stale-clear (capped, carry-chain hygiene timeout->normal left stale)
// Book03 P7: capped stale reset (timeout legs set, all other exits clear)
~ capped_foe_end = 0
{ max_rounds < 1:
    ~ max_rounds = 1
}
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ combat_result = ""
- (loop)
~ round = round + 1
~ ratio = b4_effective_cs(immune_mb) - ecs
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0: // Book03 P13: Sword-gate (undead double requires Sword, Helghast unconditional safe)
    ~ eloss = eloss * 2
}
{ eloss >= 999:
    ~ foe_end = 0
}
{ eloss < 999:
    ~ foe_end = foe_end - eloss
}
{ foe_end < 0:
    ~ foe_end = 0
}
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
{ auto == 1 and eloss >= 999 and lloss >= 999:
    {""}**R{round}: foe down / you fall (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss >= 999 and lloss < 999:
    {""}**R{round}: foe down / you -{lloss} (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss < 999 and lloss >= 999:
    {""}**R{round}: foe -{eloss} / you fall (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss < 999 and lloss < 999:
    {""}**R{round}: foe -{eloss} you -{lloss} (E{lw_end}/F{foe_end}).**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b4_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**Foe -{eloss}. Blow mortal!**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    // Book03 P7: capped clear win
    ~ capped_foe_end = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    // Book03 P7: capped clear dead
    ~ capped_foe_end = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds:
    ~ auto = 0
}
{ auto == 1 and round >= max_rounds:
    {""}**Still fighting after {max_rounds} rounds.**
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ capped_foe_end = foe_end
    ~ combat_result = "timeout"
    ->->
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    // Book03 P7: capped clear evaded
    ~ capped_foe_end = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ clear_potion()
    ~ clear_alether()
        ~ suppress_unarmed = 0
        ~ double_eloss = 0
        ~ capped_foe_end = foe_end
        ~ combat_result = "timeout"
        ->->
    }
    { round < max_rounds:
        -> loop
    }
+ { round < max_rounds } [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- Book04 P1: combat with temporary CS delta (first N rounds) ----------
// Same as combat() + cs_delta added to the ratio while round <= temp_rounds.
// cs_delta: signed CS shift (e.g., -2). temp_rounds: opening rounds covered.
// Mutual kill -> dead (win requires foe<=0 and lw_dead==0).
=== combat_temp(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds) ===
// Book04 P1: dead-entry guard (combat_temp, parity with combat)
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0 // Book04 P1: stale-clear (evade-chain hygiene)
~ capped_foe_end = 0 // Book04 P1: stale-clear (capped, carry-chain hygiene)
{ temp_rounds < 0:
    ~ temp_rounds = 0
}
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ temp eff_delta = 0
~ combat_result = ""
- (loop)
~ round = round + 1
~ eff_delta = 0
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
~ ratio = b4_effective_cs(immune_mb) + eff_delta - ecs
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ eloss >= 999:
    ~ foe_end = 0
}
{ eloss < 999:
    ~ foe_end = foe_end - eloss
}
{ foe_end < 0:
    ~ foe_end = 0
}
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
{ auto == 1 and eloss >= 999 and lloss >= 999:
    {""}**R{round}: foe down / you fall (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss >= 999 and lloss < 999:
    {""}**R{round}: foe down / you -{lloss} (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss < 999 and lloss >= 999:
    {""}**R{round}: foe -{eloss} / you fall (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss < 999 and lloss < 999:
    {""}**R{round}: foe -{eloss} you -{lloss} (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eff_delta != 0:
    {""}**R{round}: temp CS {eff_delta}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b4_effective_cs(immune_mb) + eff_delta} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eff_delta != 0:
    {""}**Temp CS {eff_delta} (round {round}/{temp_rounds}).**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**Foe -{eloss}. Blow mortal!**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds:
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- Book04 P1: combat with RNT-derived delayed drain (breath) ----------
// Same as combat() + drain/round once round > breath_rounds (no gating).
// breath_rounds: RNT-derived safe rounds (caller maps 0=10, MoM+2).
// drain: END lost per round past the limit (e.g., 2).
=== combat_breath(name, ecs, eend, allow_evade, evade_rounds, immune_mb, breath_rounds, drain) ===
// Book04 P1: dead-entry guard (combat_breath, parity with combat)
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0 // Book04 P1: stale-clear (evade-chain hygiene)
~ capped_foe_end = 0 // Book04 P1: stale-clear (capped, carry-chain hygiene)
{ breath_rounds < 0:
    ~ breath_rounds = 0
}
{ drain < 0:
    ~ drain = 0
}
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ temp breath_loss = 0
~ combat_result = ""
- (loop)
~ round = round + 1
~ ratio = b4_effective_cs(immune_mb) - ecs
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ eloss >= 999:
    ~ foe_end = 0
}
{ eloss < 999:
    ~ foe_end = foe_end - eloss
}
{ foe_end < 0:
    ~ foe_end = 0
}
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
~ breath_loss = 0
{ lw_dead == 0 and round > breath_rounds and drain > 0:
    ~ breath_loss = drain
    ~ lw_end = lw_end - breath_loss
    ~ check_death()
}
{ auto == 1 and eloss >= 999 and lloss >= 999:
    {""}**R{round}: foe down / you fall (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss >= 999 and lloss < 999:
    {""}**R{round}: foe down / you -{lloss} (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss < 999 and lloss >= 999:
    {""}**R{round}: foe -{eloss} / you fall (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss < 999 and lloss < 999:
    {""}**R{round}: foe -{eloss} you -{lloss} (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and breath_loss > 0:
    {""}**Air -{breath_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b4_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**Foe -{eloss}. Blow mortal!**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ auto == 0 and breath_loss > 0:
    {""}**Air -{breath_loss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds:
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- Book04 P1: single-round combat (exposed CRT, no loop) ----------
// Exactly one CRT round, no Press-on/auto choices. Raw round losses land in
// oneround_eloss/oneround_lloss (K=999) for caller 3-way routing; the knot
// still applies both losses (K handling) and reports win/dead only.
VAR oneround_eloss = 0
VAR oneround_lloss = 0
=== combat_oneround(name, ecs, eend, immune_mb) ===
// Book04 P1: dead-entry guard (combat_oneround, parity with combat)
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0 // Book04 P1: stale-clear (evade-chain hygiene)
~ capped_foe_end = 0 // Book04 P1: stale-clear (capped, carry-chain hygiene)
~ oneround_eloss = 0
~ oneround_lloss = 0
~ temp foe_end = eend
~ temp ratio = b4_effective_cs(immune_mb) - ecs
~ last_ratio = ratio
~ temp col = ratio_to_col(ratio)
~ temp rnt = roll_rnt()
~ last_rnt = rnt
~ temp eloss = crt_enemy_loss(col, rnt)
~ temp lloss = crt_lw_loss(col, rnt)
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
~ oneround_eloss = eloss
~ oneround_lloss = lloss
{ eloss >= 999:
    ~ foe_end = 0
}
{ eloss < 999:
    ~ foe_end = foe_end - eloss
}
{ foe_end < 0:
    ~ foe_end = 0
}
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
{""}**R1 {name} C{ecs} E{foe_end} vs you C{b4_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
{ eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ eloss < 999 and lloss >= 999:
    {""}**Foe -{eloss}. Blow mortal!**
}
{ eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "dead"
    ->->
}
{""}**One round done (you -{lloss} / foe -{eloss}).**
~ clear_potion()
~ clear_alether()
~ suppress_unarmed = 0
~ double_eloss = 0
~ combat_result = "win"
->->

// ---------- Book04 P1: rank + gear-gate helpers ----------
// Kai rank Guardian+ approx (rank ~= disciplines held; Guardian ~= 7+).
=== function rank_guardian_plus() ===
{ LIST_COUNT(disciplines) >= 7:
    ~ return 1
}
~ return 0

// P5: rank gates (Aspirant+ ~= 6+, Warmarn+ ~= 8+; rank ~= disciplines held).
=== function rank_aspirant_plus() ===
{ LIST_COUNT(disciplines) >= 6:
    ~ return 1
}
~ return 0

=== function rank_warmarn_plus() ===
{ LIST_COUNT(disciplines) >= 8:
    ~ return 1
}
~ return 0

// Pick/Shovel gate flags (engine-untouched; item passes set these).
// P2: wired via offer_b4_pick/offer_b4_shovel (Shovel 167/213/269/322; Pick 213/322); backpack-loss clears via b4_lose_backpack.
VAR b4_has_pick = 0
VAR b4_has_shovel = 0
=== function has_pick_shovel() ===
{ b4_has_pick == 1 or b4_has_shovel == 1:
    ~ return 1
}
~ return 0

// ---------- Book04 P2: torch count + tools + badge (engine-untouched) ----------
VAR b4_torch_count = 0
VAR b4_has_badge = 1

=== function has_torch() ===
{ b4_torch_count > 0:
    ~ return 1
}
~ return 0

=== function torch_count() ===
~ return b4_torch_count

=== function has_tinderbox() ===
{ pack ? Tinderbox:
    ~ return 1
}
~ return 0

=== function has_firesphere() ===
{ special ? Firesphere:
    ~ return 1
}
~ return 0

=== function has_torch_tinder() ===
{ has_torch() == 1 and has_tinderbox() == 1:
    ~ return 1
}
~ return 0

=== function has_torch_tinder_or_fire() ===
{ has_torch_tinder() == 1:
    ~ return 1
}
{ has_firesphere() == 1:
    ~ return 1
}
~ return 0

=== function has_badge() ===
{ b4_has_badge == 1:
    ~ return 1
}
~ return 0

=== function b4_has_map() ===
{ special ? Map:
    ~ return 1
}
~ return 0

=== function add_torch(n) ===
{ lw_dead == 1:
    ~ return 0
}
{ n <= 0:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ pack_used() + n > 8:
    ~ return 0
}
~ b4_torch_count = b4_torch_count + n
{ not (pack ? Torch):
    ~ pack += Torch
}
~ return n

=== function add_torch_partial(n) ===
{ lw_dead == 1:
    ~ return 0
}
{ n <= 0:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
~ temp space = 8 - pack_used()
{ space <= 0:
    ~ return 0
}
{ space > n:
    ~ space = n
}
~ b4_torch_count = b4_torch_count + space
{ not (pack ? Torch):
    ~ pack += Torch
}
~ return space

=== function remove_one_b4_torch() ===
{ b4_torch_count <= 0:
    ~ return 0
}
~ b4_torch_count = b4_torch_count - 1
{ b4_torch_count <= 0:
    ~ b4_torch_count = 0
    { pack ? Torch:
        ~ pack -= Torch
    }
}
~ return 1

=== function sync_torch_mirror() ===
{ b4_torch_count > 0 and not (pack ? Torch):
    ~ pack += Torch
}
{ b4_torch_count <= 0 and pack ? Torch:
    ~ pack -= Torch
}
~ return 1

=== function b4_migrate_torch() ===
{ pack ? Torch and b4_torch_count <= 0:
    ~ b4_torch_count = 1
}
{ b4_torch_count > 0 and not (pack ? Torch):
    ~ pack += Torch
}
~ return b4_torch_count

// ---------- Book04 P7: Torch swap sync (engine-untouched) ----------
// Toolkit swap paths (offer_pack/offer_meals/offer_laumspur_potion_pickup)
// remove the pooled Torch mirror without touching b4_torch_count. Call this
// after every such offer in B4 sections: if the mirror is gone but spares
// remain, exactly one Torch was traded away -> decrement + re-mirror (P6-22
// semantics). Idempotent: synced state is a no-op.
=== function b4_sync_torch_swap() ===
{ b4_torch_count > 0 and not (pack ? Torch):
    ~ b4_torch_count = b4_torch_count - 1
    { b4_torch_count < 0:
        ~ b4_torch_count = 0
    }
    { b4_torch_count > 0:
        ~ pack += Torch
    }
}
~ return 1

=== function add_shovel() ===
{ lw_dead == 1:
    ~ return 0
}
{ b4_has_shovel == 1:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ pack_used() + 2 > 8:
    ~ return 0
}
~ b4_has_shovel = 1
~ return 1

=== function add_pick() ===
{ lw_dead == 1:
    ~ return 0
}
{ b4_has_pick == 1:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ pack_used() + 2 > 8:
    ~ return 0
}
~ b4_has_pick = 1
~ return 1

=== function remove_shovel() ===
{ b4_has_shovel == 0:
    ~ return 0
}
~ b4_has_shovel = 0
~ return 1

=== function remove_pick() ===
{ b4_has_pick == 0:
    ~ return 0
}
~ b4_has_pick = 0
~ return 1

// ---------- Book04 P9: tools-aware drop (sect22; engine-untouched) ----------
// Toolkit remove_one_backpack_item_or_meal is pack->meals->weapon, blind to
// B4 Pick/Shovel flags (2-slot Backpack items). Order pack->tools->meals->weapon
// (tools are Backpack items, dropped before consumable Meals; reachable via
// 269 Shovel ->145->162->117->22).
=== function remove_one_b4_incl_tools() ===
~ temp r = remove_one_pack_item()
{ r == 1:
    ~ return 1
}
{ b4_has_shovel == 1:
    ~ b4_has_shovel = 0
    ~ return 1
}
{ b4_has_pick == 1:
    ~ b4_has_pick = 0
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
~ return remove_one_weapon()

=== function clear_b4_tools() ===
~ b4_has_pick = 0
~ b4_has_shovel = 0
~ b4_torch_count = 0
{ pack ? Torch:
    ~ pack -= Torch
}
~ return 1

=== function b4_lose_backpack() ===
~ has_backpack = 0
~ pack = ()
~ meals = 0
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b4_torch_count = 0
~ b4_has_pick = 0
~ b4_has_shovel = 0
~ return 1

=== function b4_gain_backpack() ===
~ has_backpack = 1
~ return 1

=== offer_b4_torches(max_n) ===
{ lw_dead == 1:
    ->->
}
{ has_backpack == 0:
    ->->
}
{ max_n <= 0:
    ->->
}
+ { max_n >= 1 and pack_used() + 1 <= 8 } [Take 1 Torch] {""}**Take 1 Torch** ->
    ~ add_torch(1)
    {""}**Took 1 Torch ({b4_torch_count} total). Pack: {pack}.**
    ->->
+ { max_n >= 2 and pack_used() + 2 <= 8 } [Take 2 Torches] {""}**Take 2 Torches** ->
    ~ add_torch(2)
    {""}**Took 2 Torches ({b4_torch_count} total). Pack: {pack}.**
    ->->
+ { max_n >= 3 and pack_used() + 3 <= 8 } [Take 3 Torches] {""}**Take 3 Torches** ->
    ~ add_torch(3)
    {""}**Took 3 Torches ({b4_torch_count} total). Pack: {pack}.**
    ->->
+ { max_n >= 4 and pack_used() + 4 <= 8 } [Take 4 Torches] {""}**Take 4 Torches** ->
    ~ add_torch(4)
    {""}**Took 4 Torches ({b4_torch_count} total). Pack: {pack}.**
    ->->
+ { max_n >= 5 and pack_used() + 5 <= 8 } [Take 5 Torches] {""}**Take 5 Torches** ->
    ~ add_torch(5)
    {""}**Took 5 Torches ({b4_torch_count} total). Pack: {pack}.**
    ->->
+ { max_n >= 6 and pack_used() + 6 <= 8 } [Take 6 Torches] {""}**Take 6 Torches** ->
    ~ add_torch(6)
    {""}**Took 6 Torches ({b4_torch_count} total). Pack: {pack}.**
    ->->
+ [Take none] {""}**Take none** ->
    ->->

=== offer_b4_shovel ===
{ lw_dead == 1:
    ->->
}
{ has_backpack == 0:
    ->->
}
{ b4_has_shovel == 1:
    ->->
}
+ { pack_used() + 2 <= 8 } [Take Shovel] {""}**Take Shovel** ->
    ~ add_shovel()
    {""}**Took Shovel (2 slots).**
    ->->
+ [Leave Shovel] {""}**Leave Shovel** ->
    ->->

=== offer_b4_pick ===
{ lw_dead == 1:
    ->->
}
{ has_backpack == 0:
    ->->
}
{ b4_has_pick == 1:
    ->->
}
+ { pack_used() + 2 <= 8 } [Take Pick] {""}**Take Pick** ->
    ~ add_pick()
    {""}**Took Pick (2 slots).**
    ->->
+ [Leave Pick] {""}**Leave Pick** ->
    ->->

// ---------- Book04 P2: gate flags + Special offer (nav/holy/dagger/poison) ----------
// Gorn Cove visited (cross-book; veteran import wires later; Hunting OR this at 200).
VAR b4_visited_gorn_cove = 0
// Captain DVal Sword possession (generic Sword slot cannot distinguish; set at 222, cleared at 327/Sword-drop).
VAR b4_has_dval_sword = 0
=== function has_dval_sword() ===
{ b4_has_dval_sword == 1:
    ~ return 1
}
~ return 0
// Dagger of Vashna possession (endgame Special; engine SpecialGear has no slot; mundane Dagger untouched).
VAR b4_has_vashna_dagger = 0
=== function has_vashna_dagger() ===
{ b4_has_vashna_dagger == 1:
    ~ return 1
}
~ return 0
// P9: Veteran Laumspur intent (Yes survives No-Backpack Back-loop; auto-restores on Yes Backpack).
VAR b4_vet_laumspur_intent = 0
// Special take/leave offer (B3 port; Medallion at 10 needs optional take; toolkit has take_special only).
=== offer_special(s) ===
{ lw_dead == 1:
    ->->
}
{ special ? s:
    ->->
}
+ [Take {s}] {""}**Take {s}** ->
    ~ add_special(s)
    {""}**Took {s}. Special: {special}.**
    ->->
+ [Leave Item] {""}**Leave Item** ->
    ->->

// ---------- Book04 P3: Alether +2 + Laumspur potion +4 (B3 port, +2 delta) ----------
// B4 Alether +2 via b4_effective_cs (engine bonus_alether +4 minus 2 when active).
// All 8 B4 combats call b4_effective_cs (ratio + display consistent). Engine untouched.
=== function b4_effective_cs(immune_mb) ===
{ alether_active == 1:
    ~ return effective_cs(immune_mb) - 2
}
~ return effective_cs(immune_mb)

=== function drink_alether() ===
{ lw_dead == 1:
    ~ return 0
}
{ alether_active == 1:
    ~ return 0
}
{ pack ? AletherPotion == 0:
    ~ return 0
}
~ pack -= AletherPotion
~ alether_active = 1
~ return 1

=== offer_alether ===
{ lw_dead == 1:
    ->->
}
{ pack ? AletherPotion == 0:
    ->->
}
{ alether_active == 1:
    ->->
}
+ [Drink Alether] **Drink Alether** ->
    ~ drink_alether()
    {""}**Drank Alether (+2 CS this combat).**
    ->->
+ [Keep Alether] **Keep Alether** ->
    ->->

=== function drink_laumspur_potion() ===
// Book04 P3: Laumspur +4 (B3 port).
{ lw_dead == 1:
    ~ return 0
}
{ laumspur_potion <= 0:
    ~ return 0
}
{ pack ? LaumspurPotion == 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
~ laumspur_potion = laumspur_potion - 1
~ lw_end = lw_end + 4
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
{ laumspur_potion == 0:
    ~ pack -= LaumspurPotion
}
~ return 1

=== offer_laumspur_potion ===
// Book04 P3: post-combat only (B3 port, loop). Do not offer pre-combat.
{ lw_dead == 1:
    ->->
}
{ laumspur_potion <= 0:
    ->->
}
{ pack ? LaumspurPotion == 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ laumspur_potion <= 0:
    ->->
}
{ pack ? LaumspurPotion == 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Laumspur {laumspur_potion} doses.**
+ [Drink Laumspur Potion] **Drink Laumspur Potion** ->
    ~ drink_laumspur_potion()
    -> loop
+ [Keep Laumspur Potion] **Keep Laumspur Potion** ->
    ->->

// ---------- Book04 P4: character creation (New pick-6/9 + Veteran 6/7/8) ----------
// B3-superset, rules-only. Engine untouched (learn caps at 7, 8th via b4_undo8).
=== function can_undo7(page) ===
{ LIST_COUNT(disciplines) != 6:
    ~ return 0
}
~ return 1

=== function can_undo8(page) ===
{ LIST_COUNT(disciplines) != 7:
    ~ return 0
}
~ return 1

VAR b4_undo8 = ()

=== new_character ===
-> choose_path ->
->->

// Book04 P4: choose_path (New vs Veteran Books1-3).
=== choose_path ===
{""}**New hero or Veteran hero from Books 1-3?**
+ [New hero] **New hero** ->
    ~ veteran_mode = 0
    -> new_character_new ->
    ->->
+ [Veteran hero] **Veteran hero** ->
    ~ veteran_mode = 1
    -> veteran_character ->
    ->->

// Book04 P4: veteran_character (manual carryover; 6/7/8 discs, steppers, toggles).
// Ranges: CS 10-19, END base 20-29, Gold 0-50, Meals pack-aware. Weapons up to 2.
// END stepper is base, gear auto-adds (B3 P13). No Seal/Pendant (0-gate).
// Weapons Take/Drop paged 4+4 + Done + Back. 8th disc rules-only via b4_undo8.
=== veteran_character ===
~ disciplines = ()
~ lw_dead = 0
~ suppress_unarmed = 0
~ combat_result = ""
~ potion_active = 0
~ double_eloss = 0
~ baknar_oil = 0
~ bone_rib_plus = 0
~ capped_foe_end = 0
~ alether_active = 0
~ just_ate = 0
~ last_rnt = 0
~ last_ratio = 0
~ last_save = 0
~ got_238_token = 0
~ cart_won = 0
~ got_327_papers = 0
~ kalkoth1_end = 0
~ kalkoth2_end = 0
~ kalkoth3_end = 0
~ kalkoth_was2 = 0
~ kalkoth_foe_end = 0
~ v10_red = 0
~ v10_orange = 0
~ v10_green = 0
~ v10_black = 0
~ oneround_eloss = 0
~ oneround_lloss = 0
~ ws_weapon = Sword
~ lw_cs = 10
~ lw_end_max = 20
~ lw_end = 20
~ gold = roll_rnt() + 10
~ creation_bonus = -1
~ undo1 = ()
~ undo2 = ()
~ undo3 = ()
~ undo4 = ()
~ undo5 = ()
~ undo6 = ()
~ undo7 = ()
~ b4_undo8 = ()
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b4_torch_count = 0
~ b4_has_pick = 0
~ b4_has_shovel = 0
~ b4_has_badge = 1
~ b4_visited_gorn_cove = 0
~ b4_has_dval_sword = 0
~ b4_has_vashna_dagger = 0
~ b4_vet_laumspur_intent = 0
~ temp page = 0
~ temp ws_page = 0
~ temp w_page = 0
-> vet_cs
- (vet_cs)
{""}**Veteran: set COMBAT SKILL {lw_cs} (10-19, Shield auto +2 excluded).**
+ [CS -5] **CS -5** ->
    ~ lw_cs = lw_cs - 5
    { lw_cs < 10:
        ~ lw_cs = 10
    }
    { lw_cs > 19:
        ~ lw_cs = 19
    }
    -> vet_cs
+ [CS -1] **CS -1** ->
    ~ lw_cs = lw_cs - 1
    { lw_cs < 10:
        ~ lw_cs = 10
    }
    { lw_cs > 19:
        ~ lw_cs = 19
    }
    -> vet_cs
+ [CS +1] **CS +1** ->
    ~ lw_cs = lw_cs + 1
    { lw_cs < 10:
        ~ lw_cs = 10
    }
    { lw_cs > 19:
        ~ lw_cs = 19
    }
    -> vet_cs
+ [CS +5] **CS +5** ->
    ~ lw_cs = lw_cs + 5
    { lw_cs < 10:
        ~ lw_cs = 10
    }
    { lw_cs > 19:
        ~ lw_cs = 19
    }
    -> vet_cs
+ [Keep CS] **Keep CS** -> vet_end
+ [Back to path] **Back to path** -> choose_path
- (vet_end)
{""}**Veteran: set base ENDURANCE {lw_end_max} (20-29, gear auto-adds).**
+ [END -5] **END -5** ->
    ~ lw_end_max = lw_end_max - 5
    { lw_end_max < 20:
        ~ lw_end_max = 20
    }
    { lw_end_max > 29:
        ~ lw_end_max = 29
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END -1] **END -1** ->
    ~ lw_end_max = lw_end_max - 1
    { lw_end_max < 20:
        ~ lw_end_max = 20
    }
    { lw_end_max > 29:
        ~ lw_end_max = 29
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +1] **END +1** ->
    ~ lw_end_max = lw_end_max + 1
    { lw_end_max < 20:
        ~ lw_end_max = 20
    }
    { lw_end_max > 29:
        ~ lw_end_max = 29
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +5] **END +5** ->
    ~ lw_end_max = lw_end_max + 5
    { lw_end_max < 20:
        ~ lw_end_max = 20
    }
    { lw_end_max > 29:
        ~ lw_end_max = 29
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [Keep END] **Keep END** -> vet_gold
+ [Back] **Back** -> vet_cs
- (vet_gold)
{""}**Veteran: set Gold {gold} (0-50, include +10 pouch).**
+ [Gold -5] **Gold -5** ->
    ~ add_gold(-5)
    -> vet_gold
+ [Gold -1] **Gold -1** ->
    ~ add_gold(-1)
    -> vet_gold
+ [Gold +1] **Gold +1** ->
    ~ add_gold(1)
    -> vet_gold
+ [Gold +5] **Gold +5** ->
    ~ add_gold(5)
    -> vet_gold
+ [Keep Gold] **Keep Gold** -> vet_disc
+ [Back] **Back** -> vet_end
- (vet_disc)
// Book04 P4: dispatcher (Back from WS preserves 6/7/8).
{ LIST_COUNT(disciplines) >= 8:
    -> vet_disc8_review
}
{ LIST_COUNT(disciplines) >= 7:
    -> vet_disc7_review
}
{ LIST_COUNT(disciplines) >= 6:
    -> vet_disc_review
}
{""}**Choose 6 Kai Disciplines. ({6 - LIST_COUNT(disciplines)} left.) Picked: {disciplines}.**
+ { page == 0 and not has_disc(Camouflage) } [Camouflage] **Camouflage** -> learn(Camouflage) -> vet_disc
+ { page == 0 and not has_disc(Hunting) } [Hunting] **Hunting** -> learn(Hunting) -> vet_disc
+ { page == 0 and not has_disc(SixthSense) } [Sixth Sense] **Sixth Sense** -> learn(SixthSense) -> vet_disc
+ { page == 0 and not has_disc(Tracking) } [Tracking] **Tracking** -> learn(Tracking) -> vet_disc
+ { page == 0 and not has_disc(Healing) } [Healing] **Healing** -> learn(Healing) -> vet_disc
+ { page == 1 and not has_disc(Weaponskill) } [Weaponskill] **Weaponskill** -> learn(Weaponskill) -> vet_disc
+ { page == 1 and not has_disc(Mindshield) } [Mindshield] **Mindshield** -> learn(Mindshield) -> vet_disc
+ { page == 1 and not has_disc(Mindblast) } [Mindblast] **Mindblast** -> learn(Mindblast) -> vet_disc
+ { page == 1 and not has_disc(AnimalKinship) } [Animal Kinship] **Animal Kinship** -> learn(AnimalKinship) -> vet_disc
+ { page == 1 and not has_disc(MindOverMatter) } [Mind Over Matter] **Mind Over Matter** -> learn(MindOverMatter) -> vet_disc
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> vet_disc
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> vet_disc
+ { can_undo6(page) == 1 } [Undo last] **Undo last** -> undo_last_pick -> vet_disc
- (vet_disc_review)
{""}**Picked 6: {disciplines}.**
+ [Keep 6] **Keep 6** -> vet_ws
+ [Pick 7th] **Pick 7th** -> vet_disc7
+ [Undo last] **Undo last** -> undo_last_pick -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc7)
{ LIST_COUNT(disciplines) >= 8:
    -> vet_disc8_review
}
{ LIST_COUNT(disciplines) >= 7:
    -> vet_disc7_review
}
{""}**Choose 7th Kai Discipline. Picked: {disciplines}.**
+ { page == 0 and not has_disc(Camouflage) } [Camouflage] **Camouflage** -> learn(Camouflage) -> vet_disc7
+ { page == 0 and not has_disc(Hunting) } [Hunting] **Hunting** -> learn(Hunting) -> vet_disc7
+ { page == 0 and not has_disc(SixthSense) } [Sixth Sense] **Sixth Sense** -> learn(SixthSense) -> vet_disc7
+ { page == 0 and not has_disc(Tracking) } [Tracking] **Tracking** -> learn(Tracking) -> vet_disc7
+ { page == 0 and not has_disc(Healing) } [Healing] **Healing** -> learn(Healing) -> vet_disc7
+ { page == 1 and not has_disc(Weaponskill) } [Weaponskill] **Weaponskill** -> learn(Weaponskill) -> vet_disc7
+ { page == 1 and not has_disc(Mindshield) } [Mindshield] **Mindshield** -> learn(Mindshield) -> vet_disc7
+ { page == 1 and not has_disc(Mindblast) } [Mindblast] **Mindblast** -> learn(Mindblast) -> vet_disc7
+ { page == 1 and not has_disc(AnimalKinship) } [Animal Kinship] **Animal Kinship** -> learn(AnimalKinship) -> vet_disc7
+ { page == 1 and not has_disc(MindOverMatter) } [Mind Over Matter] **Mind Over Matter** -> learn(MindOverMatter) -> vet_disc7
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> vet_disc7
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> vet_disc7
+ { can_undo7(page) == 1 } [Undo last] **Undo last** -> undo_last_pick -> vet_disc
+ [Back to 6] **Back to 6** -> vet_disc_review
- (vet_disc7_review)
{""}**Picked 7: {disciplines}.**
+ [Keep 7] **Keep 7** -> vet_ws
+ [Pick 8th] **Pick 8th** -> vet_disc8
+ [Undo 7th] **Undo 7th** -> undo_last_pick -> vet_disc_review
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc8)
{ LIST_COUNT(disciplines) >= 8:
    -> vet_disc8_review
}
{""}**Choose 8th Kai Discipline. Picked: {disciplines}.**
+ { page == 0 and not has_disc(Camouflage) } [Camouflage] **Camouflage** ->
    ~ b4_undo8 = Camouflage
    ~ disciplines += Camouflage
    -> vet_disc8
+ { page == 0 and not has_disc(Hunting) } [Hunting] **Hunting** ->
    ~ b4_undo8 = Hunting
    ~ disciplines += Hunting
    -> vet_disc8
+ { page == 0 and not has_disc(SixthSense) } [Sixth Sense] **Sixth Sense** ->
    ~ b4_undo8 = SixthSense
    ~ disciplines += SixthSense
    -> vet_disc8
+ { page == 0 and not has_disc(Tracking) } [Tracking] **Tracking** ->
    ~ b4_undo8 = Tracking
    ~ disciplines += Tracking
    -> vet_disc8
+ { page == 0 and not has_disc(Healing) } [Healing] **Healing** ->
    ~ b4_undo8 = Healing
    ~ disciplines += Healing
    -> vet_disc8
+ { page == 1 and not has_disc(Weaponskill) } [Weaponskill] **Weaponskill** ->
    ~ b4_undo8 = Weaponskill
    ~ disciplines += Weaponskill
    -> vet_disc8
+ { page == 1 and not has_disc(Mindshield) } [Mindshield] **Mindshield** ->
    ~ b4_undo8 = Mindshield
    ~ disciplines += Mindshield
    -> vet_disc8
+ { page == 1 and not has_disc(Mindblast) } [Mindblast] **Mindblast** ->
    ~ b4_undo8 = Mindblast
    ~ disciplines += Mindblast
    -> vet_disc8
+ { page == 1 and not has_disc(AnimalKinship) } [Animal Kinship] **Animal Kinship** ->
    ~ b4_undo8 = AnimalKinship
    ~ disciplines += AnimalKinship
    -> vet_disc8
+ { page == 1 and not has_disc(MindOverMatter) } [Mind Over Matter] **Mind Over Matter** ->
    ~ b4_undo8 = MindOverMatter
    ~ disciplines += MindOverMatter
    -> vet_disc8
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> vet_disc8
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> vet_disc8
+ { can_undo8(page) == 1 } [Undo last] **Undo last** -> undo_last_pick -> vet_disc7
+ [Back to 7] **Back to 7** -> vet_disc7_review
- (vet_disc8_review)
{""}**Picked 8: {disciplines}.**
+ [Keep 8] **Keep 8** -> vet_ws
+ [Undo 8th] **Undo 8th** ->
    ~ disciplines -= b4_undo8
    ~ b4_undo8 = ()
    -> vet_disc7_review
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_ws)
{ has_disc(Weaponskill):
    -> vet_ws_pick
}
{""}**No Weaponskill. Continue to weapons.**
+ [Continue] **Continue** -> vet_weapons
+ [Back to disciplines] **Back to disciplines** -> vet_disc
- (vet_ws_pick)
{""}**Choose your Weaponskill weapon:**
+ { ws_page == 0 } [Axe] **Axe** -> set_ws(Axe) -> vet_weapons
+ { ws_page == 0 } [Sword] **Sword** -> set_ws(Sword) -> vet_weapons
+ { ws_page == 0 } [Dagger] **Dagger** -> set_ws(Dagger) -> vet_weapons
+ { ws_page == 0 } [Mace] **Mace** -> set_ws(Mace) -> vet_weapons
+ { ws_page == 0 } [More weapons...] **More weapons...** ->
    ~ ws_page = 1
    -> vet_ws_pick
+ { ws_page == 1 } [Quarterstaff] **Quarterstaff** -> set_ws(Quarterstaff) -> vet_weapons
+ { ws_page == 1 } [Spear] **Spear** -> set_ws(Spear) -> vet_weapons
+ { ws_page == 1 } [Warhammer] **Warhammer** -> set_ws(Warhammer) -> vet_weapons
+ { ws_page == 1 } [Broadsword] **Broadsword** -> set_ws(Broadsword) -> vet_weapons
+ { ws_page == 1 } [First weapons...] **First weapons...** ->
    ~ ws_page = 0
    -> vet_ws_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc
- (vet_weapons)
{""}**Veteran: carry up to 2 weapons. ({weapons}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and LIST_COUNT(weapons) < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and LIST_COUNT(weapons) < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and LIST_COUNT(weapons) < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and LIST_COUNT(weapons) < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and LIST_COUNT(weapons) < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and LIST_COUNT(weapons) < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and LIST_COUNT(weapons) < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and LIST_COUNT(weapons) < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 0 } [More weapons...] **More weapons...** ->
    ~ w_page = 1
    -> vet_weapons
+ { w_page == 1 } [First weapons...] **First weapons...** ->
    ~ w_page = 0
    -> vet_weapons
+ [Done] **Done** -> vet_weapons_done
+ [Back] **Back** -> vet_ws
- (vet_weapons_done)
// P8: no-weapons warning parity with New armoury_done.
{ LIST_COUNT(weapons) == 0:
    {""}**Warning: no Weapons - empty hands fight at -4.**
}
-> vet_special_helmet
- (vet_special_helmet)
{""}**Veteran: carry Helmet? (auto +2 END)**
+ [Yes Helmet] **Yes Helmet** ->
    { special ? Helmet == 0:
        ~ special += Helmet
        ~ lw_end_max = lw_end_max + 2
        ~ lw_end = lw_end + 2
        { lw_end > lw_end_max:
            ~ lw_end = lw_end_max
        }
    }
    -> vet_special_chain
+ [No Helmet] **No Helmet** ->
    { special ? Helmet:
        ~ special -= Helmet
        ~ lw_end_max = lw_end_max - 2
        ~ lw_end = lw_end - 2
        { lw_end < 1:
            ~ lw_end = 1
        }
    }
    -> vet_special_chain
+ [Back] **Back** -> vet_weapons
- (vet_special_chain)
{""}**Veteran: carry Chainmail? (auto +4 END)**
+ [Yes Chainmail] **Yes Chainmail** ->
    { special ? Chainmail == 0:
        ~ special += Chainmail
        ~ lw_end_max = lw_end_max + 4
        ~ lw_end = lw_end + 4
        { lw_end > lw_end_max:
            ~ lw_end = lw_end_max
        }
    }
    -> vet_special_shield
+ [No Chainmail] **No Chainmail** ->
    { special ? Chainmail:
        ~ special -= Chainmail
        ~ lw_end_max = lw_end_max - 4
        ~ lw_end = lw_end - 4
        { lw_end < 1:
            ~ lw_end = 1
        }
    }
    -> vet_special_shield
+ [Back] **Back** -> vet_special_helmet
- (vet_special_shield)
{""}**Veteran: carry Shield? (Book2 Armoury +2 CS)**
+ [Yes Shield] **Yes Shield** ->
    ~ special += Shield
    -> vet_special_sword
+ [No Shield] **No Shield** ->
    ~ special -= Shield
    -> vet_special_sword
+ [Back] **Back** -> vet_special_chain
- (vet_special_sword)
// Book04 P4: Sommerswerd carryover (+8 CS, gates 168/246).
{""}**Veteran: carry Sommerswerd? (+8 CS)**
+ [Yes Sommerswerd] **Yes Sommerswerd** ->
    ~ special += Sommerswerd
    -> vet_special_fire
+ [No Sommerswerd] **No Sommerswerd** ->
    ~ special -= Sommerswerd
    -> vet_special_fire
+ [Back] **Back** -> vet_special_shield
- (vet_special_fire)
// Book04 P4: Firesphere carryover-only (gates 29/117/168/270, never granted B4).
{""}**Veteran: carry Firesphere?**
+ [Yes Firesphere] **Yes Firesphere** ->
    ~ special += Firesphere
    -> vet_special_waistcoat
+ [No Firesphere] **No Firesphere** ->
    ~ special -= Firesphere
    -> vet_special_waistcoat
+ [Back] **Back** -> vet_special_sword
- (vet_special_waistcoat)
// Book04 P4: Waistcoat B3 carryover (auto +2 END, stacks Chainmail).
{""}**Veteran: carry Waistcoat? (Book3 issue, auto +2 END)**
+ [Yes Waistcoat] **Yes Waistcoat** ->
    { special ? Waistcoat == 0:
        ~ special += Waistcoat
        ~ lw_end_max = lw_end_max + 2
        ~ lw_end = lw_end + 2
        { lw_end > lw_end_max:
            ~ lw_end = lw_end_max
        }
    }
    -> vet_gorn
+ [No Waistcoat] **No Waistcoat** ->
    { special ? Waistcoat:
        ~ special -= Waistcoat
        ~ lw_end_max = lw_end_max - 2
        ~ lw_end = lw_end - 2
        { lw_end < 1:
            ~ lw_end = 1
        }
    }
    -> vet_gorn
+ [Back] **Back** -> vet_special_fire
- (vet_gorn)
// Book04 P4: Gorn Cove visited (B2 sect168, gate 200 Hunting OR Gorn).
{""}**Veteran: visited Gorn Cove?**
+ [Yes Gorn Cove] **Yes Gorn Cove** ->
    ~ b4_visited_gorn_cove = 1
    -> vet_special_laumspur
+ [No Gorn Cove] **No Gorn Cove** ->
    ~ b4_visited_gorn_cove = 0
    -> vet_special_laumspur
+ [Back] **Back** -> vet_special_waistcoat
- (vet_special_laumspur)
// Book04 P4: Laumspur Potion B4 issue (+4, 2 doses, Backpack, before Backpack).
{""}**Veteran: carry Laumspur Potion? (Book4 issue +4, 2 doses)**
+ [Yes Laumspur] **Yes Laumspur** ->
    ~ b4_vet_laumspur_intent = 1
    ~ pack -= LaumspurPotion
    ~ laumspur_potion = 0
    ~ add_laumspur_potion(2)
    // P8: silent-fail guard (add fails with No Backpack; P9 auto-restores on Yes Backpack).
    { has_backpack == 0:
        {""}**No Backpack yet: pick Yes Backpack next to auto-carry Laumspur.**
    }
    -> vet_pack
+ [No Laumspur] **No Laumspur** ->
    ~ b4_vet_laumspur_intent = 0
    ~ pack -= LaumspurPotion
    ~ laumspur_potion = 0
    -> vet_pack
+ [Back] **Back** -> vet_gorn
- (vet_pack)
{""}**Veteran: carry Backpack?**
+ [Yes Backpack] **Yes Backpack** ->
    ~ has_backpack = 1
    // P9: restore Yes-intent lost in No-Backpack Back-loop (add failed with has_backpack==0).
    { b4_vet_laumspur_intent == 1 and laumspur_potion == 0:
        ~ add_laumspur_potion(2)
        {""}**Laumspur Potion restored (2 doses).**
    }
    -> vet_meals
+ [No Backpack] **No Backpack** ->
    ~ has_backpack = 0
    ~ meals = 0
    ~ pack = ()
    ~ laumspur = 0
    ~ healing_potion = 0
    ~ laumspur_potion = 0
    ~ red_laumspur = 0
    ~ b4_torch_count = 0
    ~ b4_has_pick = 0
    ~ b4_has_shovel = 0
    -> vet_meals
+ [Back] **Back** -> vet_special_laumspur
- (vet_meals)
{ has_backpack == 0:
    -> vet_meals_nopack
}
{ pack_used() > 8:
    ~ meals = meals - (pack_used() - 8)
}
~ temp pack_now_vet = pack_used()
~ temp max_meals_vet = 8 - (pack_now_vet - meals)
{""}**Veteran: set Meals {meals} (0-{max_meals_vet}, Pack {pack_now_vet}/8).**
+ [Meals -5] **Meals -5** ->
    ~ meals = meals - 5
    { meals < 0:
        ~ meals = 0
    }
    { pack_used() > 8:
        ~ meals = meals - (pack_used() - 8)
    }
    -> vet_meals
+ [Meals -1] **Meals -1** ->
    ~ meals = meals - 1
    { meals < 0:
        ~ meals = 0
    }
    { pack_used() > 8:
        ~ meals = meals - (pack_used() - 8)
    }
    -> vet_meals
+ [Meals +1] **Meals +1** ->
    ~ meals = meals + 1
    { meals < 0:
        ~ meals = 0
    }
    { pack_used() > 8:
        ~ meals = meals - (pack_used() - 8)
    }
    -> vet_meals
+ [Meals +5] **Meals +5** ->
    ~ meals = meals + 5
    { meals < 0:
        ~ meals = 0
    }
    { pack_used() > 8:
        ~ meals = meals - (pack_used() - 8)
    }
    -> vet_meals
+ [Keep Meals] **Keep Meals** -> vet_review
+ [Back] **Back** -> vet_pack
- (vet_meals_nopack)
// P8: No-backpack escape (was one-way auto-divert trap).
~ meals = 0
{""}**No Backpack: Meals 0.**
+ [Continue] **Continue** -> vet_review
+ [Back] **Back** -> vet_pack
- (vet_review)
{""}**Veteran hero ready. Disciplines: {disciplines}. WS {ws_weapon}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}. Weapons {weapons}. Meals {meals}/8, Pack {pack}, Special {special}. Backpack {has_backpack}.**
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ lw_end = lw_end_max
~ special += Map
~ b4_has_badge = 1
~ special -= Seal
~ special -= Pendant
{""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}.**
{""}**Disciplines: {disciplines}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
->->

=== new_character_new ===
// Book04 P4: full reset for restart/re-entry.
~ disciplines = ()
~ lw_dead = 0
~ suppress_unarmed = 0
~ combat_result = ""
~ potion_active = 0
~ double_eloss = 0
~ baknar_oil = 0
~ bone_rib_plus = 0
~ capped_foe_end = 0
~ alether_active = 0
~ just_ate = 0
~ last_rnt = 0
~ last_ratio = 0
~ last_save = 0
~ got_238_token = 0
~ cart_won = 0
~ got_327_papers = 0
~ red_laumspur = 0
~ kalkoth1_end = 0
~ kalkoth2_end = 0
~ kalkoth3_end = 0
~ kalkoth_was2 = 0
~ kalkoth_foe_end = 0
~ v10_red = 0
~ v10_orange = 0
~ v10_green = 0
~ v10_black = 0
~ oneround_eloss = 0
~ oneround_lloss = 0
~ ws_weapon = Sword
~ lw_cs = roll_rnt() + 10
~ lw_end_max = roll_rnt() + 20
~ lw_end = lw_end_max
~ gold = roll_rnt() + 10
~ creation_bonus = -1
~ undo1 = ()
~ undo2 = ()
~ undo3 = ()
~ undo4 = ()
~ undo5 = ()
~ undo6 = ()
~ undo7 = ()
~ b4_undo8 = ()
~ veteran_mode = 0
// P8: clear cross-path Vet gear (Vet Chainmail +4 stale corrupts New stats via finish_kit revert).
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b4_torch_count = 0
~ b4_has_pick = 0
~ b4_has_shovel = 0
~ b4_has_badge = 1
~ b4_visited_gorn_cove = 0
~ b4_has_dval_sword = 0
~ b4_has_vashna_dagger = 0
~ b4_vet_laumspur_intent = 0
~ temp page = 0
~ temp ws_page = 0
~ temp kit_page = 0
~ temp kit_picks = 0
-> stats_stage
- (stats_stage)
{""}**Your COMBAT SKILL is {lw_cs}. Your ENDURANCE is {lw_end_max}. Your Belt Pouch holds {gold} Gold Crowns.**
+ [Back to path] **Back to path** -> choose_path
+ [Keep stats] **Keep stats** -> pick
+ [Reroll stats] **Reroll stats** ->
    ~ lw_cs = roll_rnt() + 10
    ~ lw_end_max = roll_rnt() + 20
    ~ lw_end = lw_end_max
    ~ gold = roll_rnt() + 10
    ~ creation_bonus = -1
    -> stats_stage
- (pick)
{ LIST_COUNT(disciplines) >= 5:
    -> review
}
{""}**Choose 5 Kai Disciplines. ({5 - LIST_COUNT(disciplines)} left.) Picked: {disciplines}.**
+ { page == 0 and not has_disc(Camouflage) } [Camouflage] **Camouflage** -> learn(Camouflage) -> pick
+ { page == 0 and not has_disc(Hunting) } [Hunting] **Hunting** -> learn(Hunting) -> pick
+ { page == 0 and not has_disc(SixthSense) } [Sixth Sense] **Sixth Sense** -> learn(SixthSense) -> pick
+ { page == 0 and not has_disc(Tracking) } [Tracking] **Tracking** -> learn(Tracking) -> pick
+ { page == 0 and not has_disc(Healing) } [Healing] **Healing** -> learn(Healing) -> pick
+ { page == 1 and not has_disc(Weaponskill) } [Weaponskill] **Weaponskill** -> learn(Weaponskill) -> pick
+ { page == 1 and not has_disc(Mindshield) } [Mindshield] **Mindshield** -> learn(Mindshield) -> pick
+ { page == 1 and not has_disc(Mindblast) } [Mindblast] **Mindblast** -> learn(Mindblast) -> pick
+ { page == 1 and not has_disc(AnimalKinship) } [Animal Kinship] **Animal Kinship** -> learn(AnimalKinship) -> pick
+ { page == 1 and not has_disc(MindOverMatter) } [Mind Over Matter] **Mind Over Matter** -> learn(MindOverMatter) -> pick
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> pick
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> pick
+ { can_undo(page) == 1 } [Undo last] **Undo last** -> undo_last_pick -> pick
- (review)
{""}**Picked 5: {disciplines}.**
+ [Keep disciplines] **Keep disciplines** -> kit
+ [Undo last] **Undo last** -> undo_last_pick -> pick
- (kit)
{ has_disc(Weaponskill):
    -> ws_pick
}
-> finish_kit
- (ws_pick)
{""}**Choose your Weaponskill weapon:**
+ { ws_page == 0 } [Axe] **Axe** -> set_ws(Axe) -> finish_kit
+ { ws_page == 0 } [Sword] **Sword** -> set_ws(Sword) -> finish_kit
+ { ws_page == 0 } [Dagger] **Dagger** -> set_ws(Dagger) -> finish_kit
+ { ws_page == 0 } [Mace] **Mace** -> set_ws(Mace) -> finish_kit
+ { ws_page == 0 } [More weapons...] **More weapons...** ->
    ~ ws_page = 1
    -> ws_pick
+ { ws_page == 1 } [Quarterstaff] **Quarterstaff** -> set_ws(Quarterstaff) -> finish_kit
+ { ws_page == 1 } [Spear] **Spear** -> set_ws(Spear) -> finish_kit
+ { ws_page == 1 } [Warhammer] **Warhammer** -> set_ws(Warhammer) -> finish_kit
+ { ws_page == 1 } [Broadsword] **Broadsword** -> set_ws(Broadsword) -> finish_kit
+ { ws_page == 1 } [First weapons...] **First weapons...** ->
    ~ ws_page = 0
    -> ws_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
// Book04 P4: baseline (Backpack+Map+Badge free, Meals 0, Gold RNT+10 already).
// Chainmail revert (B3 Waistcoat-revert pattern, Back-loop leak fix).
{ special ? Chainmail:
    ~ lw_end_max = lw_end_max - 4
    ~ lw_end = lw_end - 4
    { lw_end < 1:
        ~ lw_end = 1
    }
}
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ special -= Pendant
~ special -= Seal
~ b4_has_badge = 1
~ has_backpack = 1
~ laumspur = 0
~ potion_active = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b4_torch_count = 0
~ b4_has_pick = 0
~ b4_has_shovel = 0
~ b4_visited_gorn_cove = 0
~ b4_has_dval_sword = 0
~ b4_has_vashna_dagger = 0
~ kit_picks = 0
~ kit_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 6:
    -> armoury_done
}
// Book04 P4: outfitting pick up to 6 of 9 (2-pot/5-rat count 1 pick each).
{""}**Outfitting: take up to 6 ({6 - kit_picks} left). Weapons {weapons}. Meals {meals}. Pack {pack}. Special {special}.**
+ { kit_page == 0 and not (weapons ? Warhammer) and LIST_COUNT(weapons) < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Dagger) and LIST_COUNT(weapons) < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and laumspur_potion == 0 and pack_used() + 1 <= 8 } [2 Laumspur Potions] **2 Laumspur Potions** ->
    ~ add_laumspur_potion(2)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Sword) and LIST_COUNT(weapons) < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Spear) and LIST_COUNT(weapons) < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and meals == 0 and pack_used() + 5 <= 8 } [5 Rations] **5 Rations** ->
    ~ add_meals(5)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Mace) and LIST_COUNT(weapons) < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (special ? Chainmail) } [Chainmail (+4 END)] **Chainmail (+4 END)** ->
    ~ special += Chainmail
    ~ lw_end_max = lw_end_max + 4
    ~ lw_end = lw_end + 4
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (special ? Shield) } [Shield (+2 CS)] **Shield (+2 CS)** ->
    ~ special += Shield
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 } [More gear...] **More gear...** ->
    ~ kit_page = 1
    -> armoury_pick
+ { kit_page == 0 } [Done] **Done** -> armoury_done
+ { kit_page == 0 } [Back to disciplines] **Back to disciplines** -> review
+ { kit_page == 1 } [First gear...] **First gear...** ->
    ~ kit_page = 0
    -> armoury_pick
+ { kit_page == 1 } [Done] **Done** -> armoury_done
+ { kit_page == 1 } [Back to disciplines] **Back to disciplines** -> review
- (armoury_done)
{ LIST_COUNT(weapons) == 0:
    {""}**Warning: no Weapons - empty hands fight at -4.**
}
{""}**Outfitting done. You keep a Backpack, a Map, and a Badge.**
{""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}.**
{""}**Disciplines: {disciplines}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
+ [Keep hero] **Keep hero** ->->
// P10: Back escape (Done-early committed with no return; picks preserved, no finish re-entry).
+ [Back to outfitting] **Back to outfitting** -> armoury_pick
+ [Restart New] **Restart New** -> new_character_new
