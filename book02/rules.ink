// rules.ink - Book 02 per-book extensions + character-creation wizard(s).
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// B2 wizards + drain/surprise + LaumspurPotion +5.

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

=== function drink_laumspur_potion() ===
// Book02 P7: dead guard (parity with drink_potion/eat_laumspur)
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
~ lw_end = lw_end + 5
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
{ laumspur_potion == 0:
    ~ pack -= LaumspurPotion
}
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
// Book02 P2: undead double (caller sets double_eloss=1; K/0 unaffected)
{ double_eloss == 1 and eloss < 999 and eloss > 0:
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
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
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
{ double_eloss == 1 and eloss < 999 and eloss > 0:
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
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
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
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ clear_potion()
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
// Clamp drain >= 0 (parity with capped max_rounds / surprise free_rounds).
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
{ double_eloss == 1 and eloss < 999 and eloss > 0:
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
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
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
{ double_eloss == 1 and eloss < 999 and eloss > 0:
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
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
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
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P5 offer UI (take/leave + swap, potion/laumspur) ----------
// All tunnels return via ->->. Generic labels only, no book text.
=== offer_laumspur_potion ===
// Book02 P6: post-combat only (mirror offer_healing_potion). Do not offer pre-combat.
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
+ [Drink Laumspur Potion] **Drink Laumspur Potion** ->
    ~ drink_laumspur_potion()
    ->->
+ [Keep Laumspur Potion] **Keep Laumspur Potion** ->
    ->->

=== new_character ===
-> choose_path ->
->->

// Book02 P10: choose_path (New vs Veteran, device buttons).
=== choose_path ===
{""}**New hero or Veteran hero from Book 1?**
+ [New hero] **New hero** ->
    ~ veteran_mode = 0
    -> new_character_new ->
    ->->
+ [Veteran hero] **Veteran hero** ->
    ~ veteran_mode = 1
    -> veteran_character ->
    ->->

// Book02 P10: veteran_character (manual carryover; 6 disciplines, steppers, toggles).
// No book prose. Ranges: CS 10-19, ENDmax 20-29, Gold 0-50, Meals 0-8. Weapons up to 2.
// NOTE: Helmet/Chainmail toggles set Special only; END stepper is final (include bonus manually).
// NOTE P14: New-Outfitter Chainmail gives up to ENDmax 33; Veteran end-stepper max
// is 29. The book gives one static END roll; New applies the waisted-Chainmail
// +4 after the roll while Veteran folds it into the manual entry. Leave both
// as-is (rules-correct per footnote; do not clamp New down to Veteran).
// Weapons use Take/Drop toggle (paged 4+4 + Done) so mispicks are fixable within 6-choice limit.
=== veteran_character ===
~ disciplines = ()
~ lw_dead = 0
~ suppress_unarmed = 0
~ combat_result = ""
~ potion_active = 0
~ double_eloss = 0
~ last_rnt = 0
~ last_ratio = 0
~ got_238_token = 0
~ cart_won = 0
~ got_327_papers = 0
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
~ special += Seal
~ has_backpack = 1
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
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
- (vet_end)
{""}**Veteran: set ENDURANCE {lw_end_max} (20-29, include Helmet +2 / Chainmail +4).**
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
+ [Keep disciplines] **Keep disciplines** -> vet_ws
+ [Undo last] **Undo last** -> undo_last_pick -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_ws)
{ has_disc(Weaponskill):
    -> vet_ws_pick
}
{""}**No Weaponskill. Continue to weapons.**
+ [Continue] **Continue** -> vet_weapons
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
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
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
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
+ [Done] **Done** -> vet_special_pendant
- (vet_special_pendant)
{""}**Veteran: carry Pendant?**
+ [Yes Pendant] **Yes Pendant** ->
    ~ special += Pendant
    -> vet_special_helmet
+ [No Pendant] **No Pendant** ->
    ~ special -= Pendant
    -> vet_special_helmet
+ [Back] **Back** -> vet_weapons
- (vet_special_helmet)
{""}**Veteran: carry Helmet? (END includes +2)**
+ [Yes Helmet] **Yes Helmet** ->
    ~ special += Helmet
    -> vet_special_chain
+ [No Helmet] **No Helmet** ->
    ~ special -= Helmet
    -> vet_special_chain
+ [Back] **Back** -> vet_special_pendant
- (vet_special_chain)
{""}**Veteran: carry Chainmail? (END includes +4)**
+ [Yes Chainmail] **Yes Chainmail** ->
    ~ special += Chainmail
    -> vet_special_shield
+ [No Chainmail] **No Chainmail** ->
    ~ special -= Chainmail
    -> vet_special_shield
+ [Back] **Back** -> vet_special_helmet
- (vet_special_shield)
{""}**Veteran: carry Shield? (Armoury +2 CS)**
+ [Yes Shield] **Yes Shield** ->
    ~ special += Shield
    -> vet_pack
+ [No Shield] **No Shield** ->
    ~ special -= Shield
    -> vet_pack
+ [Back] **Back** -> vet_special_chain
- (vet_pack)
{""}**Veteran: carry Backpack?**
+ [Yes Backpack] **Yes Backpack** ->
    ~ has_backpack = 1
    -> vet_meals
+ [No Backpack] **No Backpack** ->
    ~ has_backpack = 0
    ~ meals = 0
    -> vet_meals
+ [Back] **Back** -> vet_special_shield
- (vet_meals)
{ has_backpack == 0:
    ~ meals = 0
    -> vet_review
}
{""}**Veteran: set Meals {meals} (0-8).**
+ [Meals -5] **Meals -5** ->
    ~ meals = meals - 5
    { meals < 0:
        ~ meals = 0
    }
    { meals > 8:
        ~ meals = 8
    }
    -> vet_meals
+ [Meals -1] **Meals -1** ->
    ~ meals = meals - 1
    { meals < 0:
        ~ meals = 0
    }
    { meals > 8:
        ~ meals = 8
    }
    -> vet_meals
+ [Meals +1] **Meals +1** ->
    ~ meals = meals + 1
    { meals < 0:
        ~ meals = 0
    }
    { meals > 8:
        ~ meals = 8
    }
    -> vet_meals
+ [Meals +5] **Meals +5** ->
    ~ meals = meals + 5
    { meals < 0:
        ~ meals = 0
    }
    { meals > 8:
        ~ meals = 8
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
~ special += Seal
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
~ last_rnt = 0
~ last_ratio = 0
~ got_238_token = 0
~ cart_won = 0
~ got_327_papers = 0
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
~ undo7 = ()
~ temp page = 0
~ temp ws_page = 0
~ temp kit_page = 0
~ temp kit_picks = 0
-> stats_stage
- (stats_stage)
{""}**Your COMBAT SKILL is {lw_cs}. Your ENDURANCE is {lw_end_max}. Your Belt Pouch holds {gold} Gold Crowns.**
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
// Book02 P11: Book2 New baseline (no Axe/bonus; Backpack+Map+Seal free, Meals 0, Gold RNT+10 already)
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ special += Seal
// Book02 P10: Pendant absent (New), Seal present (P11 keeps)
~ special -= Pendant
~ has_backpack = 1
~ laumspur = 0
~ potion_active = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ kit_picks = 0
~ kit_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 2:
    -> armoury_done
}
{""}**Armoury: take any 2 ({2 - kit_picks} left). Weapons {weapons}. Meals {meals}. Special {special}.**
+ { kit_page == 0 and not (weapons ? Sword) } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and meals == 0 } [Two Meals] **Two Meals** ->
    ~ add_meals(2)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (special ? Chainmail) } [Chainmail (+4 END)] **Chainmail (+4 END)** ->
    ~ special += Chainmail
    ~ lw_end_max = lw_end_max + 4
    ~ lw_end = lw_end + 4
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Mace) } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and healing_potion == 0 } [Healing Potion] **Healing Potion** ->
    ~ add_healing_potion(1)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Quarterstaff) } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Spear) } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (special ? Shield) } [Shield (+2 CS)] **Shield (+2 CS)** ->
    ~ special += Shield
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
+ { kit_page == 1 } [First gear...] **First gear...** ->
    ~ kit_page = 0
    -> armoury_pick
+ { kit_page == 1 } [Done] **Done** -> armoury_done
- (armoury_done)
{ LIST_COUNT(weapons) == 0:
    {""}**Warning: no Weapons - empty hands fight at -4.**
}
{""}**Royal Armoury issue. You keep a Backpack, a Map, and the Seal of Hammerdal.**
{""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}.**
{""}**Disciplines: {disciplines}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
->->

