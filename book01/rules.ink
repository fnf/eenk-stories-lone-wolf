// rules.ink - Book 01 per-book extensions + character-creation wizard(s).
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// B1 wizard + combat pair + count pack fns (verbatim B1).

=== function pack_used() ===
~ return LIST_COUNT(pack) + meals

=== function add_pack(item) ===
{ has_backpack == 0:
    ~ return 0
}
// P8: duplicate add returns 0.
{ pack ? item:
    ~ return 0
}
{ pack_used() >= 8:
    ~ return 0
}
~ pack += item
~ return 1

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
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
    ~ suppress_unarmed = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ suppress_unarmed = 0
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
    ~ suppress_unarmed = 0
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
    ~ suppress_unarmed = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ suppress_unarmed = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds:
    ~ auto = 0
}
{ auto == 1 and round >= max_rounds:
    {""}**Still fighting after {max_rounds} rounds.**
    ~ clear_potion()
    ~ suppress_unarmed = 0
    ~ combat_result = "timeout"
    ->->
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ suppress_unarmed = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ clear_potion()
    ~ suppress_unarmed = 0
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
=== new_character ===
// P8: full reset for restart/re-entry (lw_dead/disciplines/suppress/combat/potion/ws).
~ disciplines = ()
~ lw_dead = 0
~ suppress_unarmed = 0
~ combat_result = ""
~ potion_active = 0
~ ws_weapon = Sword
~ lw_cs = roll_rnt() + 10
~ lw_end_max = roll_rnt() + 20
~ lw_end = lw_end_max
~ gold = roll_rnt()
~ creation_bonus = roll_rnt()
~ undo1 = ()
~ undo2 = ()
~ undo3 = ()
~ undo4 = ()
~ undo5 = ()
~ temp page = 0
~ temp ws_page = 0
-> stats_stage
- (stats_stage)
{""}**Your COMBAT SKILL is {lw_cs}. Your ENDURANCE is {lw_end_max}. Your Belt Pouch holds {gold} Gold Crowns.**
+ [Keep stats] **Keep stats** -> pick
+ [Reroll stats] **Reroll stats** ->
    ~ lw_cs = roll_rnt() + 10
    ~ lw_end_max = roll_rnt() + 20
    ~ lw_end = lw_end_max
    ~ gold = roll_rnt()
    ~ creation_bonus = roll_rnt()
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
~ weapons = (Axe)
~ pack = ()
~ meals = 1
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ potion_active = 0
~ healing_potion = 0
{ creation_bonus == 0:
    ~ add_weapon(Sword)
    {""}**Bonus equipment: extra Sword.**
}
{ creation_bonus == 1:
    ~ special += Helmet
    ~ lw_end_max = lw_end_max + 2
    ~ lw_end = lw_end + 2
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Bonus equipment: Helmet (+2 END).**
}
{ creation_bonus == 2:
    ~ add_meals(2)
    {""}**Bonus equipment: 2 extra Meals.**
}
{ creation_bonus == 3:
    ~ special += Chainmail
    ~ lw_end_max = lw_end_max + 4
    ~ lw_end = lw_end + 4
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Bonus equipment: Chainmail (+4 END).**
}
{ creation_bonus == 4:
    ~ add_weapon(Mace)
    {""}**Bonus equipment: extra Mace.**
}
{ creation_bonus == 5:
    ~ pack += HealingPotion
    ~ healing_potion = 1
    {""}**Bonus equipment: Healing Potion (+4 END, post-combat use).**
}
{ creation_bonus == 6:
    ~ add_weapon(Spear)
    {""}**Bonus equipment: extra Spear.**
}
{ creation_bonus == 7:
    ~ add_weapon(Quarterstaff)
    {""}**Bonus equipment: extra Quarterstaff.**
}
{ creation_bonus == 8:
    ~ add_gold(12)
    {""}**Bonus equipment: extra Gold.**
}
{ creation_bonus == 9:
    ~ add_weapon(Broadsword)
    {""}**Bonus equipment: extra Broadsword.**
}
{""}**You take an Axe, a Backpack, and a Map.**
{""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}.**
{""}**Disciplines: {disciplines}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
->->

// ---------- Exchange-only weapon offer (B1 sect307) ----------
// Explicit per-held-weapon Exchange + Leave. Guards: dead/already-have/0-weapons skip silent (no state change).
// Max visible 3 (2 held + Leave); static 9 (8 Exchange + Leave) safe button-only.
=== offer_weapon_exchange(w) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
{ LIST_COUNT(weapons) == 0:
    ->->
}
+ { weapons ? Axe } [Exchange Axe] **Exchange Axe** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { weapons ? Sword } [Exchange Sword] **Exchange Sword** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { weapons ? Dagger } [Exchange Dagger] **Exchange Dagger** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { weapons ? Mace } [Exchange Mace] **Exchange Mace** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { weapons ? Quarterstaff } [Exchange Quarterstaff] **Exchange Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { weapons ? Spear } [Exchange Spear] **Exchange Spear** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { weapons ? Broadsword } [Exchange Broadsword] **Exchange Broadsword** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { weapons ? BoneSword } [Exchange BoneSword] **Exchange BoneSword** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ [Leave Weapon] **Leave Weapon** ->
    ->->

