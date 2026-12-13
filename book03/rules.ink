// rules.ink - Book 03 per-book extensions + character-creation wizard(s).
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// B3 wizards + combat variants (Sword-gated double) + slot/red/special systems.
// P14: Alether Drink print + vet_meals pack-aware cap.

// tunnel-sweep: sect32 start_end/lost promoted temp->VAR (temp reads after
// tunnel returns crash inkcpp_cl 'Could not find variable'; sect32 Kalkoth
// multi-combat reads these after offer/combat tunnels + conditionals)
VAR b3_s32_start_end = 0
VAR b3_s32_lost = 0

=== function can_undo7(page) ===
{ LIST_COUNT(disciplines) != 6:
    ~ return 0
}
~ return 1

// ---------- Combat bonuses ----------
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

=== function pack_slots_for(item) ===
{ item == Rope:
    ~ return 2
}
{ item == Furs:
    ~ return 2
}
{ item == Tent:
    ~ return 3
}
~ return 1

=== function pack_slots_used() ===
~ temp n = LIST_COUNT(pack) + meals
{ pack ? Rope:
    ~ n = n + 1
}
{ pack ? Furs:
    ~ n = n + 1
}
{ pack ? Tent:
    ~ n = n + 2
}
~ return n

=== function pack_used() ===
~ return pack_slots_used()

=== function add_pack(item) ===
{ has_backpack == 0:
    ~ return 0
}
// P8: duplicate add returns 0.
{ pack ? item:
    ~ return 0
}
// Book03 P12: multi-slot reject (Rope2/Furs2/Tent3 must use add_pack_slots, no overflow)
{ item == Rope or item == Furs or item == Tent:
    ~ return 0
}
{ pack_used() >= 8:
    ~ return 0
}
~ pack += item
~ return 1

// Book03 P4: multi-slot add
=== function add_pack_slots(item, slots) ===
{ has_backpack == 0:
    ~ return 0
}
{ pack ? item:
    ~ return 0
}
// Book03 P12: slots validate (caller-trust fix, Tent slots=0 overflowed)
{ slots != pack_slots_for(item):
    ~ return 0
}
{ pack_slots_used() + slots > 8:
    ~ return 0
}
~ pack += item
~ return 1

=== function drink_laumspur_potion() ===
// Book02 P7: dead guard (parity with drink_potion/eat_laumspur)
// Book03 P8: Laumspur +4 (Book3 Potion of Laumspur, was Book2 +5)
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

// Book03 P10: Red concentrated helpers (1 slot, N doses, +5 post-combat)
=== function add_red_laumspur(n) ===
{ n <= 0:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ pack ? RedLaumspur:
    ~ red_laumspur = red_laumspur + n
    ~ return n
}
{ pack_used() >= 8:
    ~ return 0
}
~ pack += RedLaumspur
~ red_laumspur = red_laumspur + n
~ return n

=== function drink_red_laumspur() ===
{ lw_dead == 1:
    ~ return 0
}
{ red_laumspur <= 0:
    ~ return 0
}
{ pack ? RedLaumspur == 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
~ red_laumspur = red_laumspur - 1
~ lw_end = lw_end + 5
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
{ red_laumspur == 0:
    ~ pack -= RedLaumspur
}
~ return 1

=== function add_silverhelm() ===
// Book03 P13: dead guard (parity with add_waistcoat, caller-responsibility hardening)
{ lw_dead == 1:
    ~ return 0
}
// Book03 P12: dup guard (parity with add_waistcoat, LIST no-op must report 0)
{ special ? SilverHelm:
    ~ return 0
}
{ special ? Helmet:
    ~ special -= Helmet
}
~ special += SilverHelm
~ return 1

=== function add_waistcoat() ===
// Book03 P13: dead guard (half-resurrect fix, +2 END when dead left END>0 with dead==1)
{ lw_dead == 1:
    ~ return 0
}
{ special ? Waistcoat:
    ~ return 0
}
~ special += Waistcoat
~ lw_end_max = lw_end_max + 2
~ lw_end = lw_end + 2
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return 1

=== function lose_backpack() ===
~ has_backpack = 0
~ pack = ()
~ meals = 0
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
// Book03 P10: Red clears with Backpack
~ red_laumspur = 0
~ return 1

=== function gain_backpack() ===
~ has_backpack = 1
~ return 1

// P4: Vordak duplicate handling (LIST cannot stack; 76+304 both give, 236 eats one).
=== function remove_one_backpack_no_weapons() ===
~ temp r = remove_one_pack_item()
{ r == 1:
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
~ return 0

=== function remove_two_backpack_items_or_meals() ===
~ remove_one_backpack_no_weapons()
~ remove_one_backpack_no_weapons()
~ return 1

=== function lose_wielded_weapon() ===
{ has_sommerswerd() == 1:
    ~ special -= Sommerswerd
    ~ return 1
}
{ special ? MagicSpear:
    ~ special -= MagicSpear
    ~ return 1
}
~ return remove_one_weapon()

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
~ ratio = effective_cs(immune_mb) - ecs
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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

// Book03 P10: Kalkoth variant (evade saves foe END to kalkoth_foe_end; win/dead clears)
=== combat_kalkoth(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// Book03 P12: dead-entry guard (combat_kalkoth, parity with offer_*/take_*)
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0 // Book03 P13: stale-clear (capped, carry-chain hygiene)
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
~ ratio = effective_cs(immune_mb) - ecs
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
    ~ kalkoth_foe_end = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ kalkoth_foe_end = 0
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
    ~ kalkoth_foe_end = foe_end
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
~ ratio = effective_cs(immune_mb) - ecs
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
~ ratio = effective_cs(immune_mb) - ecs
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
~ ratio = effective_cs(immune_mb) - ecs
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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

// ---------- Book03 P2: Javek venom combat (per-hit RNT save) ----------
// CRT eloss applies normally; any LW loss (incl K) converts to an RNT save:
// 0-8 = fangs in padding, no loss, continue; 9 = venom death (game_over path).
// Caller sets double_eloss if needed (cleared on exit like combat()).
=== combat_javek(name, ecs, eend) ===
// Book03 P12: dead-entry guard (combat_javek, parity with offer_*/take_*)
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
~ temp save = 0
~ temp auto = 0
~ combat_result = ""
- (loop)
~ round = round + 1
~ save = 0 // Book03 P12: save reset (no-loss round showed prior save)
~ ratio = effective_cs(1) - ecs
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
{ lloss > 0: // Book03 P12: save cond (>=999 subset of >0, identical)
    ~ save = roll_rnt()
    ~ last_save = save // Book03 P13: preserve last_rnt (was overwrite, lost combat RNT)
    { save == 9:
        ~ lw_end = 0
        ~ check_death()
    }
}
// Book03 P13: save display (0=no save, was save 0 confusing)
{ auto == 1 and eloss >= 999 and save == 0:
    {""}**R{round}: foe down (F{foe_end}), no save.**
}
{ auto == 1 and eloss >= 999 and save > 0:
    {""}**R{round}: foe down (F{foe_end}), save {save}.**
}
{ auto == 1 and eloss < 999 and save == 0:
    {""}**R{round}: foe -{eloss} (F{foe_end}), no save.**
}
{ auto == 1 and eloss < 999 and save > 0:
    {""}**R{round}: foe -{eloss} (F{foe_end}), save {save}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{effective_cs(1)} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eloss >= 999 and save == 0:
    {""}**Foe down! No save.**
}
{ auto == 0 and eloss >= 999 and save > 0:
    {""}**Foe down! Save {save}.**
}
{ auto == 0 and eloss < 999 and save == 0:
    {""}**Foe -{eloss}. No save.**
}
{ auto == 0 and eloss < 999 and save > 0:
    {""}**Foe -{eloss}. Save {save}.**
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
{ auto == 1:
    -> loop
}
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- Book03 P2: combat with allied per-round foe damage ----------
// Same as combat() + foe_dot subtracted from foe END each round after CRT
// (killing-round dot still applies; K round skips dot since foe already down).
=== combat_ally(name, ecs, eend, allow_evade, evade_rounds, immune_mb, foe_dot) ===
// Book03 P12: dead-entry guard (combat_ally, parity with offer_*/take_*)
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0 // Book03 P12: stale-clear (evade-chain hygiene)
~ capped_foe_end = 0 // Book03 P13: stale-clear (capped, carry-chain hygiene timeout->normal left stale)
{ foe_dot < 0:
    ~ foe_dot = 0
}
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ temp ally_hit = 0
~ combat_result = ""
- (loop)
~ round = round + 1
~ ratio = effective_cs(immune_mb) - ecs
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
~ ally_hit = 0
{ foe_end > 0 and foe_dot > 0:
    ~ ally_hit = foe_dot
    ~ foe_end = foe_end - ally_hit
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
    {""}**R{round}: foe -{eloss} ally -{ally_hit} / you fall (E{lw_end}/F{foe_end}).**
}
{ auto == 1 and eloss < 999 and lloss < 999:
    {""}**R{round}: foe -{eloss} ally -{ally_hit} you -{lloss} (E{lw_end}/F{foe_end}).**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**Foe -{eloss} ally -{ally_hit}. Blow mortal!**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss} ally -{ally_hit}. You -{lloss}.**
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
~ ratio = effective_cs(immune_mb) - ecs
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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

// ---------- P5 offer UI (take/leave + swap, potion/laumspur) ----------
// All tunnels return via ->->. Generic labels only, no book text.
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
    {""}**Drank Alether (+4 CS this combat).**
    ->->
+ [Keep Alether] **Keep Alether** ->
    ->->

=== offer_laumspur_potion ===
// Book02 P6: post-combat only (mirror offer_healing_potion). Do not offer pre-combat.
// Book03 P13: loop (was single-shot, 2nd dose unreachable)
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

// Book03 P10: Red concentrated post-combat (+5, gate 139 antidote doubles as heal)
=== offer_red_laumspur ===
// Book03 P13: loop (was single-shot, 2nd dose unreachable)
{ lw_dead == 1:
    ->->
}
{ red_laumspur <= 0:
    ->->
}
{ pack ? RedLaumspur == 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ red_laumspur <= 0:
    ->->
}
{ pack ? RedLaumspur == 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Red {red_laumspur} doses.**
+ [Drink Red Potion] **Drink Red Potion** ->
    ~ drink_red_laumspur()
    -> loop
+ [Keep Red Potion] **Keep Red Potion** ->
    ->->

=== offer_pack_slots(item, slots) ===
{ lw_dead == 1:
    ->->
}
{ has_backpack == 0:
    ->->
}
{ pack ? item:
    ->->
}
// Book03 P13: slots validate (offer, parity with add_pack_slots P12)
{ slots != pack_slots_for(item):
    ->->
}
+ { pack_slots_used() + slots <= 8 } [Take {item}] **Take {item}** ->
    ~ add_pack_slots(item, slots)
    {""}**Took {item}. Pack: {pack}.**
    ->->
+ { pack ? Rope and pack_slots_used() - 2 + slots <= 8 } [Swap Rope] **Swap Rope** ->
    ~ pack -= Rope
    ~ add_pack_slots(item, slots)
    {""}**Swapped Rope for {item}. Pack: {pack}.**
    ->->
+ { pack ? Furs and pack_slots_used() - 2 + slots <= 8 } [Swap Furs] **Swap Furs** ->
    ~ pack -= Furs
    ~ add_pack_slots(item, slots)
    {""}**Swapped Furs for {item}. Pack: {pack}.**
    ->->
+ { pack ? Tent and pack_slots_used() - 3 + slots <= 8 } [Swap Tent] **Swap Tent** ->
    ~ pack -= Tent
    ~ add_pack_slots(item, slots)
    {""}**Swapped Tent for {item}. Pack: {pack}.**
    ->->
+ { pack ? Potion and pack_slots_used() - 1 + slots <= 8 } [Swap Potion] **Swap Potion** ->
    ~ pack -= Potion
    ~ add_pack_slots(item, slots)
    {""}**Swapped Potion for {item}. Pack: {pack}.**
    ->->
+ { pack ? Key and pack_slots_used() - 1 + slots <= 8 } [Swap Key] **Swap Key** ->
    ~ pack -= Key
    ~ add_pack_slots(item, slots)
    {""}**Swapped Key for {item}. Pack: {pack}.**
    ->->
+ { pack ? Flask and pack_slots_used() - 1 + slots <= 8 } [Swap Flask] **Swap Flask** ->
    ~ pack -= Flask
    ~ add_pack_slots(item, slots)
    {""}**Swapped Flask for {item}. Pack: {pack}.**
    ->->
+ { pack ? Scroll and pack_slots_used() - 1 + slots <= 8 } [Swap Scroll] **Swap Scroll** ->
    ~ pack -= Scroll
    ~ add_pack_slots(item, slots)
    {""}**Swapped Scroll for {item}. Pack: {pack}.**
    ->->
+ { pack ? Gem and pack_slots_used() - 1 + slots <= 8 } [Swap Gem] **Swap Gem** ->
    ~ pack -= Gem
    ~ add_pack_slots(item, slots)
    {""}**Swapped Gem for {item}. Pack: {pack}.**
    ->->
+ { pack ? Amulet and pack_slots_used() - 1 + slots <= 8 } [Swap Amulet] **Swap Amulet** ->
    ~ pack -= Amulet
    ~ add_pack_slots(item, slots)
    {""}**Swapped Amulet for {item}. Pack: {pack}.**
    ->->
+ { pack ? Tinderbox and pack_slots_used() - 1 + slots <= 8 } [Swap Tinderbox] **Swap Tinderbox** ->
    ~ pack -= Tinderbox
    ~ add_pack_slots(item, slots)
    {""}**Swapped Tinderbox for {item}. Pack: {pack}.**
    ->->
+ { pack ? CrystalStar and pack_slots_used() - 1 + slots <= 8 } [Swap CrystalStar] **Swap CrystalStar** ->
    ~ pack -= CrystalStar
    ~ add_pack_slots(item, slots)
    {""}**Swapped CrystalStar for {item}. Pack: {pack}.**
    ->->
+ { pack ? Torch and pack_slots_used() - 1 + slots <= 8 } [Swap Torch] **Swap Torch** ->
    ~ pack -= Torch
    ~ add_pack_slots(item, slots)
    {""}**Swapped Torch for {item}. Pack: {pack}.**
    ->->
+ { pack ? GoldenKey and pack_slots_used() - 1 + slots <= 8 } [Swap GoldenKey] **Swap GoldenKey** ->
    ~ pack -= GoldenKey
    ~ add_pack_slots(item, slots)
    {""}**Swapped GoldenKey for {item}. Pack: {pack}.**
    ->->
+ { pack ? SilverKey and pack_slots_used() - 1 + slots <= 8 } [Swap SilverKey] **Swap SilverKey** ->
    ~ pack -= SilverKey
    ~ add_pack_slots(item, slots)
    {""}**Swapped SilverKey for {item}. Pack: {pack}.**
    ->->
+ { pack ? VordakGem and pack_slots_used() - 1 + slots <= 8 } [Swap VordakGem] **Swap VordakGem** ->
    ~ pack -= VordakGem
    ~ add_pack_slots(item, slots)
    {""}**Swapped VordakGem for {item}. Pack: {pack}.**
    ->->
+ { pack ? VordakGem2 and pack_slots_used() - 1 + slots <= 8 } [Swap VordakGem2] **Swap VordakGem2** ->
    ~ pack -= VordakGem2
    ~ add_pack_slots(item, slots)
    {""}**Swapped VordakGem2 for {item}. Pack: {pack}.**
    ->->
+ { pack ? OrangePotion and pack_slots_used() - 1 + slots <= 8 } [Swap OrangePotion] **Swap OrangePotion** ->
    ~ pack -= OrangePotion
    ~ add_pack_slots(item, slots)
    {""}**Swapped OrangePotion for {item}. Pack: {pack}.**
    ->->
+ { pack ? AletherPotion and pack_slots_used() - 1 + slots <= 8 } [Swap AletherPotion] **Swap AletherPotion** ->
    ~ pack -= AletherPotion
    ~ add_pack_slots(item, slots)
    {""}**Swapped AletherPotion for {item}. Pack: {pack}.**
    ->->
+ { pack ? GraveweedPotion and pack_slots_used() - 1 + slots <= 8 } [Swap GraveweedPotion] **Swap GraveweedPotion** ->
    ~ pack -= GraveweedPotion
    ~ add_pack_slots(item, slots)
    {""}**Swapped GraveweedPotion for {item}. Pack: {pack}.**
    ->->
+ { pack ? GallowbrushPotion and pack_slots_used() - 1 + slots <= 8 } [Swap GallowbrushPotion] **Swap GallowbrushPotion** ->
    ~ pack -= GallowbrushPotion
    ~ add_pack_slots(item, slots)
    {""}**Swapped GallowbrushPotion for {item}. Pack: {pack}.**
    ->->
+ { pack ? HealingPotion and pack_slots_used() - 1 + slots <= 8 } [Swap HealingPotion] **Swap HealingPotion** ->
    ~ pack -= HealingPotion
    ~ healing_potion = 0
    ~ add_pack_slots(item, slots)
    {""}**Swapped HealingPotion for {item}. Pack: {pack}.**
    ->->
+ { pack ? LaumspurPotion and pack_slots_used() - 1 + slots <= 8 } [Swap LaumspurPotion] **Swap LaumspurPotion** ->
    ~ pack -= LaumspurPotion
    ~ laumspur_potion = 0
    ~ add_pack_slots(item, slots)
    {""}**Swapped LaumspurPotion for {item}. Pack: {pack}.**
    ->->
+ { pack ? RedLaumspur and pack_slots_used() - 1 + slots <= 8 } [Swap RedLaumspur] **Swap RedLaumspur** ->
    ~ pack -= RedLaumspur
    ~ red_laumspur = 0
    ~ add_pack_slots(item, slots)
    {""}**Swapped RedLaumspur for {item}. Pack: {pack}.**
    ->->
+ { pack ? Herbs and pack_slots_used() - 1 + slots <= 8 } [Swap Herbs] **Swap Herbs** ->
    ~ pack -= Herbs
    ~ laumspur = 0
    ~ add_pack_slots(item, slots)
    {""}**Swapped Herbs for {item}. Pack: {pack}.**
    ->->
+ { meals > 0 and pack_slots_used() - 1 + slots <= 8 } [Swap Meal] **Swap Meal** ->
    ~ meals = meals - 1
    ~ add_pack_slots(item, slots)
    {""}**Swapped Meal for {item}. Pack: {pack}.**
    ->->
+ [Leave Item] **Leave Item** ->
    ->->

=== offer_red_laumspur_pickup(doses) ===
{ lw_dead == 1:
    ->->
}
{ has_backpack == 0:
    ->->
}
// Book03 P12: zero guard (offer_red_laumspur_pickup, no Take-0 UI)
{ doses <= 0:
    ->->
}
+ { pack ? RedLaumspur or pack_used() < 8 } [Take {doses} Red Potion] **Take {doses} Red Potion** ->
    ~ add_red_laumspur(doses)
    {""}**Took {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? Rope } [Swap Rope] **Swap Rope** ->
    ~ pack -= Rope
    ~ add_red_laumspur(doses)
    {""}**Swapped Rope for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? Potion } [Swap Potion] **Swap Potion** ->
    ~ pack -= Potion
    ~ add_red_laumspur(doses)
    {""}**Swapped Potion for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? Key } [Swap Key] **Swap Key** ->
    ~ pack -= Key
    ~ add_red_laumspur(doses)
    {""}**Swapped Key for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? Flask } [Swap Flask] **Swap Flask** ->
    ~ pack -= Flask
    ~ add_red_laumspur(doses)
    {""}**Swapped Flask for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? Scroll } [Swap Scroll] **Swap Scroll** ->
    ~ pack -= Scroll
    ~ add_red_laumspur(doses)
    {""}**Swapped Scroll for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? Gem } [Swap Gem] **Swap Gem** ->
    ~ pack -= Gem
    ~ add_red_laumspur(doses)
    {""}**Swapped Gem for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? Amulet } [Swap Amulet] **Swap Amulet** ->
    ~ pack -= Amulet
    ~ add_red_laumspur(doses)
    {""}**Swapped Amulet for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? Herbs } [Swap Herbs] **Swap Herbs** ->
    ~ pack -= Herbs
    ~ laumspur = 0
    ~ add_red_laumspur(doses)
    {""}**Swapped Herbs for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? Tinderbox } [Swap Tinderbox] **Swap Tinderbox** ->
    ~ pack -= Tinderbox
    ~ add_red_laumspur(doses)
    {""}**Swapped Tinderbox for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? CrystalStar } [Swap CrystalStar] **Swap CrystalStar** ->
    ~ pack -= CrystalStar
    ~ add_red_laumspur(doses)
    {""}**Swapped CrystalStar for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? Torch } [Swap Torch] **Swap Torch** ->
    ~ pack -= Torch
    ~ add_red_laumspur(doses)
    {""}**Swapped Torch for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? GoldenKey } [Swap GoldenKey] **Swap GoldenKey** ->
    ~ pack -= GoldenKey
    ~ add_red_laumspur(doses)
    {""}**Swapped GoldenKey for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? SilverKey } [Swap SilverKey] **Swap SilverKey** ->
    ~ pack -= SilverKey
    ~ add_red_laumspur(doses)
    {""}**Swapped SilverKey for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? VordakGem } [Swap VordakGem] **Swap VordakGem** ->
    ~ pack -= VordakGem
    ~ add_red_laumspur(doses)
    {""}**Swapped VordakGem for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? VordakGem2 } [Swap VordakGem2] **Swap VordakGem2** ->
    ~ pack -= VordakGem2
    ~ add_red_laumspur(doses)
    {""}**Swapped VordakGem2 for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? HealingPotion } [Swap HealingPotion] **Swap HealingPotion** ->
    ~ pack -= HealingPotion
    ~ healing_potion = 0
    ~ add_red_laumspur(doses)
    {""}**Swapped HealingPotion for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? LaumspurPotion } [Swap LaumspurPotion] **Swap LaumspurPotion** ->
    ~ pack -= LaumspurPotion
    ~ laumspur_potion = 0
    ~ add_red_laumspur(doses)
    {""}**Swapped LaumspurPotion for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? OrangePotion } [Swap OrangePotion] **Swap OrangePotion** ->
    ~ pack -= OrangePotion
    ~ add_red_laumspur(doses)
    {""}**Swapped OrangePotion for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? Furs } [Swap Furs] **Swap Furs** ->
    ~ pack -= Furs
    ~ add_red_laumspur(doses)
    {""}**Swapped Furs for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? Tent } [Swap Tent] **Swap Tent** ->
    ~ pack -= Tent
    ~ add_red_laumspur(doses)
    {""}**Swapped Tent for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? AletherPotion } [Swap AletherPotion] **Swap AletherPotion** ->
    ~ pack -= AletherPotion
    ~ add_red_laumspur(doses)
    {""}**Swapped AletherPotion for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? GraveweedPotion } [Swap GraveweedPotion] **Swap GraveweedPotion** ->
    ~ pack -= GraveweedPotion
    ~ add_red_laumspur(doses)
    {""}**Swapped GraveweedPotion for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and pack ? GallowbrushPotion } [Swap GallowbrushPotion] **Swap GallowbrushPotion** ->
    ~ pack -= GallowbrushPotion
    ~ add_red_laumspur(doses)
    {""}**Swapped GallowbrushPotion for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ { pack_used() >= 8 and not (pack ? RedLaumspur) and meals > 0 } [Swap Meal] **Swap Meal** ->
    ~ meals = meals - 1
    ~ add_red_laumspur(doses)
    {""}**Swapped Meal for {doses} Red Potion ({red_laumspur} doses).**
    ->->
+ [Leave Red Potion] **Leave Red Potion** ->
    ->->

=== offer_special(s) ===
{ lw_dead == 1:
    ->->
}
{ special ? s:
    ->->
}
+ [Take {s}] **Take {s}** ->
    ~ add_special(s)
    {""}**Took {s}. Special: {special}.**
    ->->
+ [Leave Item] **Leave Item** ->
    ->->

=== take_pack_slots(item, slots) ===
{ lw_dead == 1:
    ->->
}
{ has_backpack == 0:
    {""}**No Backpack: cannot carry {item}.**
    ->->
}
{ pack ? item:
    {""}**Already have {item}. Pack: {pack}.**
    ->->
}
// Book03 P13: slots validate (take, parity with add_pack_slots P12)
{ slots != pack_slots_for(item):
    ->->
}
{ pack_slots_used() + slots > 8:
    {""}**No room for {item} ({slots} slots). Pack: {pack}.**
    ->->
}
~ add_pack_slots(item, slots)
{""}**Took {item}. Pack: {pack}.** // Book03 P13: bold prefix (consistency, was col0 bare)
->->

=== take_silverhelm ===
{ lw_dead == 1:
    ->->
}
{ special ? SilverHelm:
    {""}**Already have SilverHelm. Special: {special}.**
    ->->
}
~ temp _tsh_had_helm = 0
{ special ? Helmet:
    ~ _tsh_had_helm = 1
}
~ add_silverhelm()
{ _tsh_had_helm == 1:
    {""}**Discarded Helmet, Took SilverHelm (+2 CS). Special: {special}.**
- else:
    {""}**Took SilverHelm (+2 CS). Special: {special}.**
}
->->

// ---------- Death ----------
=== new_character ===
-> choose_path ->
->->

// Book02 P10: choose_path (New vs Veteran, device buttons).
=== choose_path ===
{""}**New hero or Veteran hero from Books 1-2?**
+ [New hero] **New hero** ->
    ~ veteran_mode = 0
    -> new_character_new ->
    ->->
+ [Veteran hero] **Veteran hero** ->
    ~ veteran_mode = 1
    -> veteran_character ->
    ->->

// Book03 P8: veteran_character (manual carryover; 6-or-7 disciplines, steppers, toggles, no Seal).
// No book prose. Ranges: CS 10-19, ENDmax 20-29, Gold 0-50, Meals 0-8. Weapons up to 2.
// NOTE: Helmet/Chainmail toggles set Special only; END stepper is final (include bonus manually).
// Weapons use Take/Drop toggle (paged 4+4 + Done) so mispicks are fixable within 6-choice limit.
=== veteran_character ===
~ disciplines = ()
~ lw_dead = 0
~ suppress_unarmed = 0
~ combat_result = ""
~ potion_active = 0
~ double_eloss = 0
~ baknar_oil = 0
// Book03 P6: rib-blade reset
~ bone_rib_plus = 0
~ capped_foe_end = 0
~ alether_active = 0
~ just_ate = 0
~ last_rnt = 0
~ last_ratio = 0
~ last_save = 0 // Book03 P13: Javek save reset
~ got_238_token = 0
~ cart_won = 0
~ got_327_papers = 0
// Book03 P10: Kalkoth reset (vet top)
~ kalkoth1_end = 0
~ kalkoth2_end = 0
~ kalkoth3_end = 0
~ kalkoth_was2 = 0
~ kalkoth_foe_end = 0
// Book03 P11: v10 once-only reset (vet top)
~ v10_red = 0
~ v10_orange = 0
~ v10_green = 0
~ v10_black = 0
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
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
// Book03 P8: no Seal (Book2-only, 0 mentions in Book3)
~ has_backpack = 1
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
// Book03 P10: Red + Kalkoth reset (vet re-entry)
// Book03 P11: dedup (kalkoth already reset in vet-top above, keep red + v10 here)
// Book03 P13: v10 dedup (already reset in vet-top above, keep red only here)
~ red_laumspur = 0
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
// Book03 P13: Back-to-path (vet, New<->Vet fixable)
+ [Back to path] **Back to path** -> choose_path
- (vet_end)
{""}**Veteran: set base ENDURANCE {lw_end_max} (20-29, gear auto-adds).** // Book03 P13: base (was include-manual)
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
// Book03 P8: vet_disc 7-forward (Back from WS with 7)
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
+ [Undo 7th] **Undo 7th** -> undo_last_pick -> vet_disc_review
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_ws)
{ has_disc(Weaponskill):
    -> vet_ws_pick
}
{""}**No Weaponskill. Continue to weapons.**
+ [Continue] **Continue** -> vet_weapons
+ [Back to disciplines] **Back to disciplines** -> vet_disc // Book03 P8: dispatcher (6/7)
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
+ [Back to disciplines] **Back to disciplines** -> vet_disc // Book03 P8: dispatcher (6/7)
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
+ [Done] **Done** -> vet_special_helmet // Book03 P8: no Pendant (0 mentions in Book3)
// Book03 P12: weapons Back (WS mis-pick fixable without full restart)
+ [Back] **Back** -> vet_ws
- (vet_special_helmet)
// Book03 P13: auto-END (helmet, was manual include Yes-after-low mis-stated)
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
// Book03 P13: auto-END (chainmail, was manual include)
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
// Book03 P8: Sommerswerd carryover (Book2 relic, +8 CS, gates 29/42/146/150/170/242/272/328)
{""}**Veteran: carry Sommerswerd? (+8 CS)**
+ [Yes Sommerswerd] **Yes Sommerswerd** ->
    ~ special += Sommerswerd
    -> vet_special_waistcoat
+ [No Sommerswerd] **No Sommerswerd** ->
    ~ special -= Sommerswerd
    -> vet_special_waistcoat
+ [Back] **Back** -> vet_special_shield
- (vet_special_waistcoat)
// Book03 P8: Waistcoat Book3 issue (+2 END, END manual, Special only)
// Book03 P13: auto-END (waistcoat, was manual include)
{""}**Veteran: carry Waistcoat? (Book3 issue, auto +2 END)**
+ [Yes Waistcoat] **Yes Waistcoat** ->
    ~ add_waistcoat()
    -> vet_special_laumspur
+ [No Waistcoat] **No Waistcoat** ->
    { special ? Waistcoat:
        ~ special -= Waistcoat
        ~ lw_end_max = lw_end_max - 2
        ~ lw_end = lw_end - 2
        { lw_end < 1:
            ~ lw_end = 1
        }
    }
    -> vet_special_laumspur
+ [Back] **Back** -> vet_special_sword
- (vet_special_laumspur)
// Book03 P8: Laumspur Potion Book3 issue (+4, 1 dose, Backpack)
{""}**Veteran: carry Laumspur Potion? (Book3 issue +4, 1 dose)**
+ [Yes Laumspur] **Yes Laumspur** ->
    ~ pack -= LaumspurPotion
    ~ laumspur_potion = 0
    ~ add_laumspur_potion(1)
    -> vet_pack
+ [No Laumspur] **No Laumspur** ->
    ~ pack -= LaumspurPotion
    ~ laumspur_potion = 0
    -> vet_pack
+ [Back] **Back** -> vet_special_waistcoat
- (vet_pack)
{""}**Veteran: carry Backpack?**
+ [Yes Backpack] **Yes Backpack** ->
    ~ has_backpack = 1
    -> vet_meals
+ [No Backpack] **No Backpack** ->
    // Book03 P8: pack-No clears (Laumspur/Meals/Pack need Backpack)
    ~ has_backpack = 0
    ~ meals = 0
    ~ pack = ()
    ~ laumspur = 0
    ~ healing_potion = 0
    ~ laumspur_potion = 0
    ~ red_laumspur = 0
    -> vet_meals
+ [Back] **Back** -> vet_special_laumspur
- (vet_meals)
{ has_backpack == 0:
    ~ meals = 0
    -> vet_review
}
// P14: pack-aware cap (Laumspur 1 slot + Meals 8 overflowed pack to 9)
{ pack_slots_used() > 8:
    ~ meals = meals - (pack_slots_used() - 8)
}
~ temp pack_now_vet = pack_slots_used()
~ temp max_meals_vet = 8 - (pack_now_vet - meals)
{""}**Veteran: set Meals {meals} (0-{max_meals_vet}, Pack {pack_now_vet}/8).**
+ [Meals -5] **Meals -5** ->
    ~ meals = meals - 5
    { meals < 0:
        ~ meals = 0
    }
    { pack_slots_used() > 8:
        ~ meals = meals - (pack_slots_used() - 8)
    }
    -> vet_meals
+ [Meals -1] **Meals -1** ->
    ~ meals = meals - 1
    { meals < 0:
        ~ meals = 0
    }
    { pack_slots_used() > 8:
        ~ meals = meals - (pack_slots_used() - 8)
    }
    -> vet_meals
+ [Meals +1] **Meals +1** ->
    ~ meals = meals + 1
    { meals < 0:
        ~ meals = 0
    }
    { pack_slots_used() > 8:
        ~ meals = meals - (pack_slots_used() - 8)
    }
    -> vet_meals
+ [Meals +5] **Meals +5** ->
    ~ meals = meals + 5
    { meals < 0:
        ~ meals = 0
    }
    { pack_slots_used() > 8:
        ~ meals = meals - (pack_slots_used() - 8)
    }
    -> vet_meals
+ [Keep Meals] **Keep Meals** -> vet_review
+ [Back] **Back** -> vet_pack
- (vet_review)
{""}**Veteran hero ready. Disciplines: {disciplines}. WS {ws_weapon}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}. Weapons {weapons}. Meals {meals}/8, Pack {pack}, Special {special}. Backpack {has_backpack}.**
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character // P12: full reset via re-entry (was vet_cs, kept discs/weapons)
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ lw_end = lw_end_max
// Book03 P8: no Seal (Book2-only)
{""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}.**
{""}**Disciplines: {disciplines}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
->->

=== new_character_new ===
// P8: full reset for restart/re-entry (lw_dead/disciplines/suppress/combat/potion/ws).
~ disciplines = ()
~ lw_dead = 0
~ suppress_unarmed = 0
~ combat_result = ""
~ potion_active = 0
~ double_eloss = 0
~ baknar_oil = 0
// Book03 P6: rib-blade reset
~ bone_rib_plus = 0
~ capped_foe_end = 0
~ alether_active = 0
~ just_ate = 0
~ last_rnt = 0
~ last_ratio = 0
~ last_save = 0 // Book03 P13: Javek save reset
~ got_238_token = 0
~ cart_won = 0
~ got_327_papers = 0
// Book03 P10: Red + Kalkoth reset (new)
~ red_laumspur = 0
~ kalkoth1_end = 0
~ kalkoth2_end = 0
~ kalkoth3_end = 0
~ kalkoth_was2 = 0
~ kalkoth_foe_end = 0
// Book03 P11: v10 once-only reset (new)
~ v10_red = 0
~ v10_orange = 0
~ v10_green = 0
~ v10_black = 0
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
// Book02 P10: new clears undo6 (Veteran re-entry safety)
~ undo6 = ()
// Book03 P8: new clears undo7
~ undo7 = ()
~ temp page = 0
~ temp ws_page = 0
~ temp kit_page = 0
~ temp kit_picks = 0
-> stats_stage
- (stats_stage)
{""}**Your COMBAT SKILL is {lw_cs}. Your ENDURANCE is {lw_end_max}. Your Belt Pouch holds {gold} Gold Crowns.**
// Book03 P13: Back-to-path (New<->Vet fixable, re-entry resets safe)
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
// NOTE: free-choice weapon vs RNT-random is intentional UX deviation (see decisions.log).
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
// Book03 P8: Book3 New baseline (Backpack+Map free, Meals 0, Gold RNT+10 already, no Seal)
// Book03 P13: Waistcoat revert (Back-loop leak, pick->Back->re-pick gave +4)
{ special ? Waistcoat:
    ~ lw_end_max = lw_end_max - 2
    ~ lw_end = lw_end - 2
    { lw_end < 1:
        ~ lw_end = 1
    }
}
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
// Book03 P8: Pendant absent (New), Seal absent (Book2-only)
~ special -= Pendant
~ special -= Seal
~ has_backpack = 1
~ laumspur = 0
~ potion_active = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ kit_picks = 0
~ kit_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 2:
    -> armoury_done
}
// Book03 P8: Anskaven outfitting (Book3 pick-2, Short Sword maps Sword)
{""}**Outfitting: take any 2 ({2 - kit_picks} left). Weapons {weapons}. Meals {meals}. Special {special}.**
+ { kit_page == 0 and not (weapons ? Sword) } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (special ? Waistcoat) } [Waistcoat (+2 END)] **Waistcoat (+2 END)** ->
    ~ add_waistcoat()
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Spear) } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Mace) } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Warhammer) } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Axe) } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and laumspur_potion == 0 } [Laumspur Potion] **Laumspur Potion** ->
    ~ add_laumspur_potion(1)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Quarterstaff) } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and meals == 0 } [Special Rations] **Special Rations** ->
    ~ add_meals(1)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Broadsword) } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 } [More gear...] **More gear...** ->
    ~ kit_page = 1
    -> armoury_pick
+ { kit_page == 0 } [Done] **Done** -> armoury_done
// Book03 P12: outfitter Back (New discs/WS fixable, picks reset via finish_kit)
+ { kit_page == 0 } [Back to disciplines] **Back to disciplines** -> review
+ { kit_page == 1 } [First gear...] **First gear...** ->
    ~ kit_page = 0
    -> armoury_pick
+ { kit_page == 1 } [Done] **Done** -> armoury_done
+ { kit_page == 1 } [Back to disciplines] **Back to disciplines** -> review // Book03 P12: outfitter Back p1
- (armoury_done)
{ LIST_COUNT(weapons) == 0:
    {""}**Warning: no Weapons - empty hands fight at -4.**
}
{""}**Anskaven outfitting. You keep winter clothes, a Backpack, and a Map of Kalte.**
{""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}.**
{""}**Disciplines: {disciplines}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
// Book03 P12: new restart (mirrors vet_review Restart Veteran)
+ [Keep hero] **Keep hero** ->->
+ [Restart New] **Restart New** -> new_character_new

