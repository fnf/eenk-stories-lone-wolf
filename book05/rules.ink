// rules.ink - Book 05 per-book extensions + character-creation wizard(s).
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// P1: real combat (B4 port: combat/capped/temp/surprise/oneround) + B5 new
// (double/capped_parry/rnt_trap/capped_2evade) + b5_effective_cs (one-arm/MB4)
// + rank gates + one-arm/fought-elix/ignore2/entry-end/evade-target/item stubs.
// P0 pack_used/add_pack kept (single-slot). new_character stub kept for P4 (P10: stub long replaced, see P4 below).
// P2: multi-slot pack (pack_slots_used + VAR-flag mirrors, B4 parity) + one-arm
// setters + b5_effective_cs (Shield-suppress/Alether+2/Jakan offset) + Sword
// erase + confiscate/restore + Mace/Onyx/Tincture real + potions/consumables
// + B5 gear flags/offers + shops 154/27 + puzzles 331/58 + bleed/losses.
// P4: New pick-5 + up-to-4/7 outfitting + Veteran 6/7/8/9 (B4 pattern, rules-only).
// b5_undo8/9 + can_undo7/8/9 (engine learn caps at 7); new_character stub replaced.
// Veteran toggles: Helmet/Chainmail/Shield/Sword/Firesphere/Waistcoat/Onyx/Blue/
// Pendant-ever/Laumspur1/Backpack/Meals; No Seal/Ticket/Torch/B4-only/Graveweed.
// P10: Alether multi (b5_alether_n) + win_branch(+parry)/b5_win_rounds + bleed print + shops receipts + loss/weapon/cure gates + dead-guards + 388 >=2 + wizards Back + comments.

// P2: slot-aware pack (B5 VAR-flag mirrors; B4 parity). Toolkit calls this.
// RULING dose-merge: each Backpack type costs 1 slot no matter how many doses
// held (towel 2 slots); adding doses to a held type costs 0 new slots.
// No new LIST entries (engine untouched): B5-only items live in b5_has_* /
// b5_*_n VARs and are added to LIST_COUNT(pack)+meals below.
=== function pack_slots_used() ===
~ temp n = LIST_COUNT(pack) + meals
{ b5_has_prism == 1:
    ~ n = n + 1
}
{ b5_has_canteen == 1:
    ~ n = n + 1
}
{ b5_has_pipe == 1:
    ~ n = n + 1
}
{ b5_dart_n > 0:
    ~ n = n + 1
}
{ b5_has_arrow == 1:
    ~ n = n + 1
}
{ b5_oede_n > 0:
    ~ n = n + 1
}
{ b5_larnuma_n > 0:
    ~ n = n + 1
}
{ b5_rendalim_n > 0:
    ~ n = n + 1
}
{ b5_tincture_n > 0:
    ~ n = n + 1
}
{ b5_gallow_n > 0:
    ~ n = n + 1
}
{ b5_calacena_n > 0:
    ~ n = n + 1
}
{ b5_kourshah_n > 0:
    ~ n = n + 1
}
{ b5_has_towel == 1:
    ~ n = n + 2
}
{ b5_has_comb == 1:
    ~ n = n + 1
}
{ b5_has_hourglass == 1:
    ~ n = n + 1
}
// P10: Alether multi-dose counter (dose-merge, 1 slot if >0)
{ b5_alether_n > 0:
    ~ n = n + 1
}
~ return n

// P9: Backpack item count excluding Meals (sect19 gate; Towel counts 1 item, not 2 slots).
=== function b5_count_backpack_nonmeal() ===
~ temp n = LIST_COUNT(pack)
{ b5_has_prism == 1:
    ~ n = n + 1
}
{ b5_has_canteen == 1:
    ~ n = n + 1
}
{ b5_has_pipe == 1:
    ~ n = n + 1
}
{ b5_dart_n > 0:
    ~ n = n + 1
}
{ b5_has_arrow == 1:
    ~ n = n + 1
}
{ b5_oede_n > 0:
    ~ n = n + 1
}
{ b5_larnuma_n > 0:
    ~ n = n + 1
}
{ b5_rendalim_n > 0:
    ~ n = n + 1
}
{ b5_tincture_n > 0:
    ~ n = n + 1
}
{ b5_gallow_n > 0:
    ~ n = n + 1
}
{ b5_calacena_n > 0:
    ~ n = n + 1
}
{ b5_kourshah_n > 0:
    ~ n = n + 1
}
{ b5_has_towel == 1:
    ~ n = n + 1
}
{ b5_has_comb == 1:
    ~ n = n + 1
}
{ b5_has_hourglass == 1:
    ~ n = n + 1
}
// P10: Alether counter counts as 1 item (19 gate parity)
{ b5_alether_n > 0:
    ~ n = n + 1
}
~ return n

=== function pack_used() ===
~ return pack_slots_used()

=== function add_pack(item) ===
// P2: P0 logic kept (B5-mirror types have no pack LIST entries, so nothing to
// reject); now slot-aware via the new pack_used(). Toolkit calls this.
{ has_backpack == 0:
    ~ return 0
}
{ pack ? item:
    ~ return 0
}
{ pack_used() >= 8:
    ~ return 0
}
~ pack += item
~ return 1

// ---------- Book05 P1: state + helpers ----------
// One-arm Limbdeath flag (set 81/166, clear 2; stub P1, full P2).
VAR b5_one_arm = 0
=== function has_one_arm() ===
{ b5_one_arm == 1:
    ~ return 1
}
~ return 0

// Kwaraz MB+4 flag (caller sets 1 before combat, cleared on combat exit).
VAR b5_mb4 = 0

// Elix experience flag (57 checks, sets after win; dead flag - no revisit).
VAR b5_fought_elix = 0

// 226->334 surprise flag (ignore wounds R1-2 at 334).
VAR b5_ignore2 = 0
=== function b5_consume_ignore2() ===
{ b5_ignore2 == 1:
    ~ b5_ignore2 = 0
    ~ return 1
}
~ return 0

// 2-evade target (combat_capped_2evade sets 1/2; caller maps to diverts).
VAR b5_evade_target = 0
// P10: win_branch rounds (combat_win_branch sets on win/dead; caller branches win<=max vs slow-win).
VAR b5_win_rounds = 0

// Half-restore entry END (20/135 store, win/evade restore, 161 revive).
VAR b5_entry_end = 0
=== function b5_store_entry() ===
// P10: dead-guard
{ lw_dead == 1:
    ~ return 0
}
~ b5_entry_end = lw_end
~ return 1

=== function b5_restore_half() ===
// P10: dead-guard
{ lw_dead == 1:
    ~ return 0
}
~ temp lost = b5_entry_end - lw_end
{ lost < 0:
    ~ lost = 0
}
~ temp half = INT(lost / 2)
~ lw_end = lw_end + half
{ lw_end > b5_entry_end:
    ~ lw_end = b5_entry_end
}
~ return half

// Rank gates (rank ~= disciplines held; Guardian 7+, Aspirant 6+, Warmarn 8+, Savant 9).
=== function rank_guardian() ===
{ LIST_COUNT(disciplines) >= 7:
    ~ return 1
}
~ return 0

=== function rank_guardian_plus() ===
{ LIST_COUNT(disciplines) >= 7:
    ~ return 1
}
~ return 0

=== function rank_aspirant() ===
{ LIST_COUNT(disciplines) >= 6:
    ~ return 1
}
~ return 0

=== function rank_aspirant_plus() ===
{ LIST_COUNT(disciplines) >= 6:
    ~ return 1
}
~ return 0

=== function rank_warmarn() ===
{ LIST_COUNT(disciplines) >= 8:
    ~ return 1
}
~ return 0

=== function rank_warmarn_plus() ===
{ LIST_COUNT(disciplines) >= 8:
    ~ return 1
}
~ return 0

=== function rank_savant() ===
{ LIST_COUNT(disciplines) >= 9:
    ~ return 1
}
~ return 0

=== function rank_savant_plus() ===
{ LIST_COUNT(disciplines) >= 9:
    ~ return 1
}
~ return 0

=== function savant_plus() ===
{ LIST_COUNT(disciplines) >= 9:
    ~ return 1
}
~ return 0

// P2: real VAR-backed items (replace P1 stubs).
// Jewelled Mace: Special-carried bonus weapon (no pack slot, no Armory entry:
// engine untouched). RULING: the +5 applies only when wielded - callers add
// b5_mace_bonus(); it never auto-applies in b5_effective_cs (Sword-wielders
// must not stack it) and it does not itself prevent the unarmed -4 (see
// b5_is_armed ruling below; revisit if QA flags).
VAR b5_has_mace = 0
=== function has_jewelled_mace() ===
{ b5_has_mace == 1:
    ~ return 1
}
~ return 0

=== function b5_mace_bonus() ===
{ b5_has_mace == 1:
    ~ return 5
}
~ return 0

// Onyx Medallion: Special-carried gate item (no pack slot).
VAR b5_has_onyx = 0
=== function has_onyx_medallion() ===
{ b5_has_onyx == 1:
    ~ return 1
}
~ return 0

// Graveweed Tincture: Backpack doses, 1 slot if >0 (dose-merge ruling).
VAR b5_tincture_n = 0
=== function has_graveweed_tincture() ===
{ b5_tincture_n > 0:
    ~ return 1
}
~ return 0

// Effective CS (toolkit + one-arm -3 + one-arm Shield-suppress + Alether +2
// fix + Jakan +4 anti-unarmed offset + Kwaraz MB extra +2).
// RULING Jakan: toolkit unarmed_penalty() is engine-untouched, so Jakan
// cancels the -4 here (+4 when weapons empty but Jakan held and the -4
// actually applies: no Sommerswerd/MagicSpear, no suppress_unarmed).
=== function b5_effective_cs(immune_mb) ===
~ temp cs = effective_cs(immune_mb)
{ b5_one_arm == 1:
    ~ cs = cs - 3
}
{ b5_one_arm == 1 and special ? Shield:
    ~ cs = cs - 2
}
{ alether_active == 1:
    ~ cs = cs - 2
}
// P9: Jakan needs Arrow to use (source 56 must-possess-Arrow; Jakan alone no longer cancels unarmed).
{ LIST_COUNT(weapons) == 0 and b5_has_jakan == 1 and b5_has_arrow == 1 and has_sommerswerd() == 0 and suppress_unarmed == 0:
    { not (special ? MagicSpear):
        ~ cs = cs + 4
    }
}
{ b5_mb4 == 1 and has_disc(Mindblast) and immune_mb == 0:
    ~ cs = cs + 2
}
~ return cs

// P1: real combat (B4 port: combat/capped/temp/surprise/oneround + B5 new).
// Verbatim bodies incl dead-guards/stale-clears; B4 inline notes kept as provenance.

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
~ ratio = b5_effective_cs(immune_mb) - ecs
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b5_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b5_mb4 = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b5_mb4 = 0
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
    ~ b5_mb4 = 0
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
~ ratio = b5_effective_cs(immune_mb) - ecs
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b5_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b5_mb4 = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b5_mb4 = 0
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
    ~ b5_mb4 = 0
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
    ~ b5_mb4 = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ clear_potion()
    ~ clear_alether()
        ~ suppress_unarmed = 0
        ~ double_eloss = 0
        ~ b5_mb4 = 0 // P8: hygiene
        ~ combat_result = "timeout"
        ->->
    }
    { round < max_rounds:
        -> loop
    }
+ { round < max_rounds } [Fight to the end] **Fight to the end** ->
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
~ ratio = b5_effective_cs(immune_mb) - ecs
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b5_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b5_mb4 = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b5_mb4 = 0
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
    ~ b5_mb4 = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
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
~ ratio = b5_effective_cs(immune_mb) + eff_delta - ecs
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b5_effective_cs(immune_mb) + eff_delta} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b5_mb4 = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b5_mb4 = 0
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
    ~ b5_mb4 = 0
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
~ temp ratio = b5_effective_cs(immune_mb) - ecs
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
{""}**R1 {name} C{ecs} E{foe_end} vs you C{b5_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b5_mb4 = 0
    ~ combat_result = "dead"
    ->->
}
{""}**One round done (you -{lloss} / foe -{eloss}).**
~ clear_potion()
~ clear_alether()
~ suppress_unarmed = 0
~ double_eloss = 0
~ b5_mb4 = 0 // P7: mb4 stale-clear parity (win path)
~ combat_result = "win"
->->

// ---------- Book05 P1: combat with unconditional enemy-loss double (Itikar) ----------
// Same as combat() but eloss x2 always (K/0 unaffected). No Sword gate.
=== combat_double(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// Book05 P1: dead-entry guard (combat_double, parity with combat)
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
~ ratio = b5_effective_cs(immune_mb) - ecs
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
// Book05 P1: unconditional double (Itikar subdue; K/0 unaffected)
{ eloss < 999 and eloss > 0:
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b5_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b5_mb4 = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b5_mb4 = 0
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
    ~ b5_mb4 = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- Book05 P1: capped combat with R1 parry (ignore enemy loss R1) ----------
// Same as combat_capped() + R1 eloss=0 (incl K). Used sect4 (win<=4 vs timeout).
=== combat_capped_parry(name, ecs, eend, allow_evade, evade_rounds, immune_mb, max_rounds) ===
// Book05 P1: dead-entry guard (combat_capped_parry, parity with combat)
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
~ ratio = b5_effective_cs(immune_mb) - ecs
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
// Book05 P1: R1 parry (ignore all enemy loss incl K)
{ round == 1:
    ~ eloss = 0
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b5_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b5_mb4 = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b5_mb4 = 0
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
    ~ b5_mb4 = 0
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
    ~ b5_mb4 = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ clear_potion()
    ~ clear_alether()
        ~ suppress_unarmed = 0
        ~ double_eloss = 0
        ~ b5_mb4 = 0 // P8: hygiene
        ~ combat_result = "timeout"
        ->->
    }
    { round < max_rounds:
        -> loop
    }
+ { round < max_rounds } [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- Book05 P1: combat with RNT trap (357 plank fall) ----------
// Same as combat() + if combat RNT == trap_rnt any round, result "trapped" (caller -> fall).
// Trap checked after damage, overrides win same round (ruling: fall interrupts victory).
=== combat_rnt_trap(name, ecs, eend, allow_evade, evade_rounds, immune_mb, trap_rnt) ===
// Book05 P1: dead-entry guard (combat_rnt_trap, parity with combat)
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
~ ratio = b5_effective_cs(immune_mb) - ecs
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b5_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
{ rnt == trap_rnt and lw_dead == 0: // P7: trap only if alive (dead>trapped>win)
    {""}**Trapped! (RNT {rnt})**
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b5_mb4 = 0
    ~ combat_result = "trapped"
    ->->
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b5_mb4 = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b5_mb4 = 0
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
    ~ b5_mb4 = 0
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- Book05 P1: capped combat with 2 mid-evades (sect20 Horseman) ----------
// Same as combat_capped() but evade always allowed with 2 targets via b5_evade_target
// (1/2; caller maps to diverts). Evade offered after every round; timeout after max_rounds.
=== combat_capped_2evade(name, ecs, eend, immune_mb, max_rounds) ===
// Book05 P1: dead-entry guard (combat_capped_2evade, parity with combat)
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0 // Book03 P12: stale-clear (evade-chain hygiene)
~ capped_foe_end = 0 // Book03 P13: stale-clear (capped, carry-chain hygiene timeout->normal left stale)
~ b5_evade_target = 0 // Book05 P1: stale-clear (2-evade target)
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
~ ratio = b5_effective_cs(immune_mb) - ecs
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b5_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b5_mb4 = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b5_mb4 = 0
    ~ combat_result = "dead"
    ->->
}
// P9: sect20-only labels (sea vs surrender, source 20; Evade 1->142 sea, 2->176 surrender).
// P8 note corrected: auto is print-verbosity only (Fight-to-end sets auto=1, prompts still every round).
+ [Evade to sea (jump)] **Evade to sea (jump)** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b5_mb4 = 0
    ~ b5_evade_target = 1
    ~ combat_result = "evaded"
    ->->
+ [Evade by surrender] **Evade by surrender** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b5_mb4 = 0
    ~ b5_evade_target = 2
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ clear_potion()
    ~ clear_alether()
        ~ suppress_unarmed = 0
        ~ double_eloss = 0
        ~ b5_mb4 = 0 // P8: hygiene
        ~ combat_result = "timeout"
        ->->
    }
    { round < max_rounds:
        -> loop
    }
+ { round < max_rounds } [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- Book05 P10: fight-to-win then branch by rounds (4/91/168/355) ----------
// Same as combat() but no evade/timeout; records b5_win_rounds=round on win/dead.
// Caller branches win<=max (fast) vs slow-win. Clears potion/alether/suppress/double/b5_mb4 like combat.
=== combat_win_branch(name, ecs, eend, immune_mb, max_rounds) ===
// P10: dead-entry guard + stale-clears (parity with combat)
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b5_win_rounds = 0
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
~ ratio = b5_effective_cs(immune_mb) - ecs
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
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b5_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b5_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b5_mb4 = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b5_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b5_mb4 = 0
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

// Same as combat_win_branch() + R1 eloss=0 (incl K). Used sect4 (parry).
=== combat_win_branch_parry(name, ecs, eend, immune_mb, max_rounds) ===
// P10: dead-entry guard + stale-clears (parity with combat)
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b5_win_rounds = 0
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
~ ratio = b5_effective_cs(immune_mb) - ecs
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
// P10: R1 parry (ignore all enemy loss incl K)
{ round == 1:
    ~ eloss = 0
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b5_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b5_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b5_mb4 = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b5_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b5_mb4 = 0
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

// ---------- Book05 P2: one-arm + sword + confiscate + consumables ----------

// One-arm setters (set 81/166, clear 2).
=== function b5_set_one_arm() ===
// P10: dead-guard
{ lw_dead == 1:
    ~ return 0
}
~ b5_one_arm = 1
~ return 1

=== function b5_clear_one_arm() ===
// P10: dead-guard
{ lw_dead == 1:
    ~ return 0
}
~ b5_one_arm = 0
~ return 1

// Sword erase (350) + reclaim offer (400 if lost).
VAR b5_lost_sword = 0
=== function b5_erase_sword() ===
// P6: dead/has-Sword guards (no erase when dead or Sword absent).
{ lw_dead == 1:
    ~ return 0
}
{ special ? Sommerswerd == 0:
    ~ return 0
}
~ special -= Sommerswerd
~ b5_lost_sword = 1
~ return 1

=== offer_b5_sword ===
{ lw_dead == 1:
    ->->
}
{ b5_lost_sword == 0:
    ->->
}
{ special ? Sommerswerd:
    ->->
}
+ [Take Sommerswerd] **Take Sommerswerd** ->
    ~ add_special(Sommerswerd)
    // P9: clear lost flag on reclaim (harmless, no 2nd erase today).
    ~ b5_lost_sword = 0
    {""}**Reclaimed the Sommerswerd.**
    ->->
+ [Leave Sommerswerd] **Leave Sommerswerd** ->
    ->->

// ---------- Book05 P2: confiscate/restore (10/69/176 -> 14) ----------
// Snapshot stash (LISTs + ints + all 24 b5 gear VARs). b5_ever_pendant is
// deliberately NOT stashed: ever-obtained survives confiscation.
VAR b5_confiscated = 0
VAR b5_st_weapons = ()
VAR b5_st_pack = ()
VAR b5_st_special = ()
VAR b5_st_meals = 0
VAR b5_st_gold = 0
VAR b5_st_backpack = 0
VAR b5_st_laumspur = 0
VAR b5_st_healing = 0
VAR b5_st_laumspur_potion = 0
VAR b5_st_red = 0
VAR b5_st_onyx = 0
VAR b5_st_mace = 0
VAR b5_st_copper = 0
VAR b5_st_cube = 0
VAR b5_st_sash = 0
VAR b5_st_whistle = 0
VAR b5_st_gaoler = 0
VAR b5_st_herbpad = 0
VAR b5_st_prism = 0
VAR b5_st_canteen = 0
VAR b5_st_towel = 0
VAR b5_st_pipe = 0
VAR b5_st_dart = 0
VAR b5_st_arrow = 0
VAR b5_st_oede = 0
VAR b5_st_larnuma = 0
VAR b5_st_rendalim = 0
VAR b5_st_tincture = 0
VAR b5_st_gallow = 0
VAR b5_st_calacena = 0
VAR b5_st_kourshah = 0
VAR b5_st_comb = 0
VAR b5_st_hourglass = 0
VAR b5_st_jakan = 0
// P10: Alether multi-dose stash
VAR b5_st_alether = 0

=== function b5_confiscate() ===
// Snapshot everything + clear. Idempotent: 1 = seized, 0 = already held.
// P10: dead-guard
{ lw_dead == 1:
    ~ return 0
}
{ b5_confiscated == 1:
    ~ return 0
}
~ b5_st_weapons = weapons
~ b5_st_pack = pack
~ b5_st_special = special
~ b5_st_meals = meals
~ b5_st_gold = gold
~ b5_st_backpack = has_backpack
~ b5_st_laumspur = laumspur
~ b5_st_healing = healing_potion
~ b5_st_laumspur_potion = laumspur_potion
~ b5_st_red = red_laumspur
~ b5_st_onyx = b5_has_onyx
~ b5_st_mace = b5_has_mace
~ b5_st_copper = b5_has_copper
~ b5_st_cube = b5_has_cube
~ b5_st_sash = b5_has_sash
~ b5_st_whistle = b5_has_whistle
~ b5_st_gaoler = b5_has_gaoler
~ b5_st_herbpad = b5_has_herbpad
~ b5_st_prism = b5_has_prism
~ b5_st_canteen = b5_has_canteen
~ b5_st_towel = b5_has_towel
~ b5_st_pipe = b5_has_pipe
~ b5_st_dart = b5_dart_n
~ b5_st_arrow = b5_has_arrow
~ b5_st_oede = b5_oede_n
~ b5_st_larnuma = b5_larnuma_n
~ b5_st_rendalim = b5_rendalim_n
~ b5_st_tincture = b5_tincture_n
~ b5_st_gallow = b5_gallow_n
~ b5_st_calacena = b5_calacena_n
~ b5_st_kourshah = b5_kourshah_n
~ b5_st_comb = b5_has_comb
~ b5_st_hourglass = b5_has_hourglass
~ b5_st_jakan = b5_has_jakan
// P10: Alether stash
~ b5_st_alether = b5_alether_n
~ weapons = ()
~ pack = ()
~ special = ()
~ meals = 0
~ gold = 0
~ has_backpack = 0
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b5_has_onyx = 0
~ b5_has_mace = 0
~ b5_has_copper = 0
~ b5_has_cube = 0
~ b5_has_sash = 0
~ b5_has_whistle = 0
~ b5_has_gaoler = 0
~ b5_has_herbpad = 0
~ b5_has_prism = 0
~ b5_has_canteen = 0
~ b5_has_towel = 0
~ b5_has_pipe = 0
~ b5_dart_n = 0
~ b5_has_arrow = 0
~ b5_oede_n = 0
~ b5_larnuma_n = 0
~ b5_rendalim_n = 0
~ b5_tincture_n = 0
~ b5_gallow_n = 0
~ b5_calacena_n = 0
~ b5_kourshah_n = 0
~ b5_has_comb = 0
~ b5_has_hourglass = 0
~ b5_has_jakan = 0
// P10: Alether clear
~ b5_alether_n = 0
~ b5_confiscated = 1
~ return 1

=== function b5_restore() ===
// Additive merge back (post-confiscation pickups preserved; pack/weapon
// overflow allowed once per ruling - enrich must not force-drop). 1 = merged,
// 0 = never confiscated. Cycle-safe: flag resets for later seizures.
// P10: dead-guard
{ lw_dead == 1:
    ~ return 0
}
{ b5_confiscated == 0:
    ~ return 0
}
~ weapons = weapons + b5_st_weapons
~ pack = pack + b5_st_pack
~ special = special + b5_st_special
~ meals = meals + b5_st_meals
~ gold = gold + b5_st_gold
{ gold > 50:
    ~ gold = 50
}
~ laumspur = laumspur + b5_st_laumspur
~ healing_potion = healing_potion + b5_st_healing
~ laumspur_potion = laumspur_potion + b5_st_laumspur_potion
~ red_laumspur = red_laumspur + b5_st_red
{ b5_st_onyx == 1:
    ~ b5_has_onyx = 1
}
{ b5_st_mace == 1:
    ~ b5_has_mace = 1
}
{ b5_st_copper == 1:
    ~ b5_has_copper = 1
}
{ b5_st_cube == 1:
    ~ b5_has_cube = 1
}
{ b5_st_sash == 1:
    ~ b5_has_sash = 1
}
{ b5_st_whistle == 1:
    ~ b5_has_whistle = 1
}
{ b5_st_gaoler == 1:
    ~ b5_has_gaoler = 1
}
{ b5_st_herbpad == 1:
    ~ b5_has_herbpad = 1
}
{ b5_st_prism == 1:
    ~ b5_has_prism = 1
}
{ b5_st_canteen == 1:
    ~ b5_has_canteen = 1
}
{ b5_st_towel == 1:
    ~ b5_has_towel = 1
}
{ b5_st_pipe == 1:
    ~ b5_has_pipe = 1
}
{ b5_st_arrow == 1:
    ~ b5_has_arrow = 1
}
{ b5_st_comb == 1:
    ~ b5_has_comb = 1
}
{ b5_st_hourglass == 1:
    ~ b5_has_hourglass = 1
}
{ b5_st_jakan == 1:
    ~ b5_has_jakan = 1
}
~ b5_dart_n = b5_dart_n + b5_st_dart
~ b5_oede_n = b5_oede_n + b5_st_oede
~ b5_larnuma_n = b5_larnuma_n + b5_st_larnuma
~ b5_rendalim_n = b5_rendalim_n + b5_st_rendalim
~ b5_tincture_n = b5_tincture_n + b5_st_tincture
~ b5_gallow_n = b5_gallow_n + b5_st_gallow
~ b5_calacena_n = b5_calacena_n + b5_st_calacena
~ b5_kourshah_n = b5_kourshah_n + b5_st_kourshah
// P10: Alether merge
~ b5_alether_n = b5_alether_n + b5_st_alether
// P6: conditional merge preserves No-Backpack vets.
{ b5_st_backpack == 1 or has_backpack == 1:
    ~ has_backpack = 1
}
{ b5_st_backpack == 0 and has_backpack == 0:
    ~ has_backpack = 0
}
~ b5_st_weapons = ()
~ b5_st_pack = ()
~ b5_st_special = ()
~ b5_st_meals = 0
~ b5_st_gold = 0
~ b5_st_backpack = 0
~ b5_st_laumspur = 0
~ b5_st_healing = 0
~ b5_st_laumspur_potion = 0
~ b5_st_red = 0
~ b5_st_onyx = 0
~ b5_st_mace = 0
~ b5_st_copper = 0
~ b5_st_cube = 0
~ b5_st_sash = 0
~ b5_st_whistle = 0
~ b5_st_gaoler = 0
~ b5_st_herbpad = 0
~ b5_st_prism = 0
~ b5_st_canteen = 0
~ b5_st_towel = 0
~ b5_st_pipe = 0
~ b5_st_dart = 0
~ b5_st_arrow = 0
~ b5_st_oede = 0
~ b5_st_larnuma = 0
~ b5_st_rendalim = 0
~ b5_st_tincture = 0
~ b5_st_gallow = 0
~ b5_st_calacena = 0
~ b5_st_kourshah = 0
~ b5_st_comb = 0
~ b5_st_hourglass = 0
~ b5_st_jakan = 0
// P10: Alether stash clear
~ b5_st_alether = 0
~ b5_confiscated = 0
~ return 1

// ---------- Book05 P2: potions + consumables ----------
// Graveweed Tincture add/use (VAR declared with P1-stub replacement above).
=== function b5_add_tincture(n) ===
{ lw_dead == 1:
    ~ return 0
}
{ n <= 0:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ b5_tincture_n > 0:
    ~ b5_tincture_n = b5_tincture_n + n
    ~ return n
}
{ pack_used() >= 8:
    ~ return 0
}
~ b5_tincture_n = b5_tincture_n + n
~ return n

=== function b5_use_tincture() ===
{ lw_dead == 1:
    ~ return 0
}
{ b5_tincture_n <= 0:
    ~ return 0
}
~ b5_tincture_n = b5_tincture_n - 1
~ return 1

=== offer_b5_tincture(n) ===
// P10: D2 dead-by-design (shop154-only source; generic offer never called in sections)
{ lw_dead == 1:
    ->->
}
{ n <= 0:
    ->->
}
{ has_backpack == 0:
    ->->
}
+ { b5_tincture_n > 0 } [Take {n} Tincture] **Take {n} Tincture** ->
    ~ b5_add_tincture(n)
    {""}**Took {n} Graveweed Tincture ({b5_tincture_n} total).**
    ->->
+ { b5_tincture_n <= 0 and pack_used() + 1 <= 8 } [Take {n} Tincture] **Take {n} Tincture** ->
    ~ b5_add_tincture(n)
    {""}**Took {n} Graveweed Tincture ({b5_tincture_n} total).**
    ->->
+ [Leave Tincture] **Leave Tincture** ->
    ->->

// Laumspur Potion +4 (B4 port) + clears b5_bleed on a successful drink.
=== function drink_laumspur_potion() ===
{ lw_dead == 1:
    ~ return 0
}
{ laumspur_potion <= 0:
    ~ return 0
}
{ pack ? LaumspurPotion == 0:
    ~ return 0
}
// P6: allow cure at full END when bleeding (dose consumed, overheal clamped).
{ lw_end >= lw_end_max and b5_bleed == 0:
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
~ b5_bleed = 0
~ return 1

=== offer_laumspur_potion ===
// Post-combat only (B4 port, loop). Do not offer pre-combat.
{ lw_dead == 1:
    ->->
}
{ laumspur_potion <= 0:
    ->->
}
{ pack ? LaumspurPotion == 0:
    ->->
}
// P6: allow cure at full END when bleeding.
{ lw_end >= lw_end_max and b5_bleed == 0:
    ->->
}
- (loop)
{ laumspur_potion <= 0:
    ->->
}
{ pack ? LaumspurPotion == 0:
    ->->
}
// P6: allow cure at full END when bleeding.
{ lw_end >= lw_end_max and b5_bleed == 0:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Laumspur {laumspur_potion} doses.**
+ [Drink Laumspur Potion] **Drink Laumspur Potion** ->
    ~ drink_laumspur_potion()
    -> loop
+ [Keep Laumspur Potion] **Keep Laumspur Potion** ->
    ->->

// P8: bleed cure off-combat (Laumspur-only, full-END allowed when bleeding).
=== offer_b5_bleed_cure ===
{ lw_dead == 1:
    ->->
}
{ b5_bleed == 0:
    ->->
}
{ laumspur_potion <= 0:
    ->->
}
{ pack ? LaumspurPotion == 0:
    ->->
}
{""}**Infected wound (-2 END/section). Drink Laumspur to cure? END {lw_end}/{lw_end_max}, {laumspur_potion} doses.**
+ [Drink Laumspur to cure] **Drink Laumspur to cure** ->
    // P10: Cured gated on actual drink
    ~ temp _c = drink_laumspur_potion()
    { _c == 1:
        {""}**Cured infected wound.**
    }
    ->->
+ [Keep Laumspur] **Keep Laumspur** ->
    ->->

// P10: Alether multi-dose counter (dose-merge, 1 slot if >0; shops use counter, not pack LIST).
VAR b5_alether_n = 0
=== function b5_add_alether(n) ===
{ lw_dead == 1:
    ~ return 0
}
{ n <= 0:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ b5_alether_n > 0:
    ~ b5_alether_n = b5_alether_n + n
    ~ return n
}
{ pack_used() >= 8:
    ~ return 0
}
~ b5_alether_n = b5_alether_n + n
~ return n

// Alether +2 (B4 port; engine gives +4, b5_effective_cs subtracts 2 back).
=== function drink_alether() ===
// P10: consume pack first, then B5 counter (multi-dose)
{ lw_dead == 1:
    ~ return 0
}
{ alether_active == 1:
    ~ return 0
}
{ pack ? AletherPotion:
    ~ pack -= AletherPotion
    ~ alether_active = 1
    ~ return 1
}
{ b5_alether_n > 0:
    ~ b5_alether_n = b5_alether_n - 1
    ~ alether_active = 1
    ~ return 1
}
~ return 0

=== offer_alether ===
// P10: pack OR counter (multi-dose)
{ lw_dead == 1:
    ->->
}
{ pack ? AletherPotion == 0 and b5_alether_n <= 0:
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

// Larnuma +2 (capped, after-combat only). Backpack, 1 slot if >0.
VAR b5_larnuma_n = 0
=== function b5_add_larnuma(n) ===
{ lw_dead == 1:
    ~ return 0
}
{ n <= 0:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ b5_larnuma_n > 0:
    ~ b5_larnuma_n = b5_larnuma_n + n
    ~ return n
}
{ pack_used() >= 8:
    ~ return 0
}
~ b5_larnuma_n = b5_larnuma_n + n
~ return n

=== function b5_drink_larnuma() ===
{ lw_dead == 1:
    ~ return 0
}
{ b5_larnuma_n <= 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
~ b5_larnuma_n = b5_larnuma_n - 1
~ lw_end = lw_end + 2
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return 1

=== offer_b5_larnuma ===
{ lw_dead == 1:
    ->->
}
{ b5_larnuma_n <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ b5_larnuma_n <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Larnuma {b5_larnuma_n} doses.**
+ [Drink Larnuma] **Drink Larnuma** ->
    ~ b5_drink_larnuma()
    -> loop
+ [Keep Larnuma] **Keep Larnuma** ->
    ->->

// Rendalim +6 (capped, after-combat only). Backpack, 1 slot if >0.
VAR b5_rendalim_n = 0
=== function b5_add_rendalim(n) ===
{ lw_dead == 1:
    ~ return 0
}
{ n <= 0:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ b5_rendalim_n > 0:
    ~ b5_rendalim_n = b5_rendalim_n + n
    ~ return n
}
{ pack_used() >= 8:
    ~ return 0
}
~ b5_rendalim_n = b5_rendalim_n + n
~ return n

=== function b5_drink_rendalim() ===
{ lw_dead == 1:
    ~ return 0
}
{ b5_rendalim_n <= 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
~ b5_rendalim_n = b5_rendalim_n - 1
~ lw_end = lw_end + 6
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return 1

=== offer_b5_rendalim ===
{ lw_dead == 1:
    ->->
}
{ b5_rendalim_n <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ b5_rendalim_n <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Rendalim {b5_rendalim_n} doses.**
+ [Drink Rendalim] **Drink Rendalim** ->
    ~ b5_drink_rendalim()
    -> loop
+ [Keep Rendalim] **Keep Rendalim** ->
    ->->

// Oede +10 (capped, after-combat only) + give-away at 321. Backpack, 1 slot.
VAR b5_oede_n = 0
=== function has_oede() ===
{ b5_oede_n > 0:
    ~ return 1
}
~ return 0

=== function b5_add_oede(n) ===
{ lw_dead == 1:
    ~ return 0
}
{ n <= 0:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ b5_oede_n > 0:
    ~ b5_oede_n = b5_oede_n + n
    ~ return n
}
{ pack_used() >= 8:
    ~ return 0
}
~ b5_oede_n = b5_oede_n + n
~ return n

=== function b5_drink_oede() ===
{ lw_dead == 1:
    ~ return 0
}
{ b5_oede_n <= 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
~ b5_oede_n = b5_oede_n - 1
~ lw_end = lw_end + 10
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return 1

=== function b5_give_oede() ===
// Hand over 1 dose (consume at 321; enrich loops if all must go).
{ lw_dead == 1:
    ~ return 0
}
{ b5_oede_n <= 0:
    ~ return 0
}
~ b5_oede_n = b5_oede_n - 1
~ return 1

=== offer_b5_oede ===
{ lw_dead == 1:
    ->->
}
{ b5_oede_n <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ b5_oede_n <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Oede {b5_oede_n} doses.**
+ [Drink Oede] **Drink Oede** ->
    ~ b5_drink_oede()
    -> loop
+ [Keep Oede] **Keep Oede** ->
    ->->

=== offer_b5_oede_take(n) ===
{ lw_dead == 1:
    ->->
}
{ n <= 0:
    ->->
}
{ has_backpack == 0:
    ->->
}
+ { b5_oede_n > 0 } [Take {n} Oede] **Take {n} Oede** ->
    ~ b5_add_oede(n)
    {""}**Took {n} Oede ({b5_oede_n} total).**
    ->->
+ { b5_oede_n <= 0 and pack_used() + 1 <= 8 } [Take {n} Oede] **Take {n} Oede** ->
    ~ b5_add_oede(n)
    {""}**Took {n} Oede ({b5_oede_n} total).**
    ->->
+ [Leave Oede] **Leave Oede** ->
    ->->

// Gallowbrush / Calacena / Kourshah: add-only Backpack doses (1 slot if >0,
// shop take + found takes; no drink effect in this book).
VAR b5_gallow_n = 0
=== function has_gallow() ===
{ b5_gallow_n > 0:
    ~ return 1
}
~ return 0

=== function b5_add_gallow(n) ===
{ lw_dead == 1:
    ~ return 0
}
{ n <= 0:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ b5_gallow_n > 0:
    ~ b5_gallow_n = b5_gallow_n + n
    ~ return n
}
{ pack_used() >= 8:
    ~ return 0
}
~ b5_gallow_n = b5_gallow_n + n
~ return n

VAR b5_calacena_n = 0
=== function has_calacena() ===
{ b5_calacena_n > 0:
    ~ return 1
}
~ return 0

=== function b5_add_calacena(n) ===
{ lw_dead == 1:
    ~ return 0
}
{ n <= 0:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ b5_calacena_n > 0:
    ~ b5_calacena_n = b5_calacena_n + n
    ~ return n
}
{ pack_used() >= 8:
    ~ return 0
}
~ b5_calacena_n = b5_calacena_n + n
~ return n

VAR b5_kourshah_n = 0
=== function has_kourshah() ===
{ b5_kourshah_n > 0:
    ~ return 1
}
~ return 0

=== function b5_add_kourshah(n) ===
{ lw_dead == 1:
    ~ return 0
}
{ n <= 0:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ b5_kourshah_n > 0:
    ~ b5_kourshah_n = b5_kourshah_n + n
    ~ return n
}
{ pack_used() >= 8:
    ~ return 0
}
~ b5_kourshah_n = b5_kourshah_n + n
~ return n

=== offer_b5_gallow(n) ===
{ lw_dead == 1:
    ->->
}
{ n <= 0:
    ->->
}
{ has_backpack == 0:
    ->->
}
+ { b5_gallow_n > 0 } [Take {n} Gallowbrush] **Take {n} Gallowbrush** ->
    ~ b5_add_gallow(n)
    {""}**Took {n} Gallowbrush ({b5_gallow_n} total).**
    ->->
+ { b5_gallow_n <= 0 and pack_used() + 1 <= 8 } [Take {n} Gallowbrush] **Take {n} Gallowbrush** ->
    ~ b5_add_gallow(n)
    {""}**Took {n} Gallowbrush ({b5_gallow_n} total).**
    ->->
+ [Leave Gallowbrush] **Leave Gallowbrush** ->
    ->->

=== offer_b5_calacena(n) ===
{ lw_dead == 1:
    ->->
}
{ n <= 0:
    ->->
}
{ has_backpack == 0:
    ->->
}
+ { b5_calacena_n > 0 } [Take {n} Calacena] **Take {n} Calacena** ->
    ~ b5_add_calacena(n)
    {""}**Took {n} Calacena ({b5_calacena_n} total).**
    ->->
+ { b5_calacena_n <= 0 and pack_used() + 1 <= 8 } [Take {n} Calacena] **Take {n} Calacena** ->
    ~ b5_add_calacena(n)
    {""}**Took {n} Calacena ({b5_calacena_n} total).**
    ->->
+ [Leave Calacena] **Leave Calacena** ->
    ->->

=== offer_b5_kourshah(n) ===
{ lw_dead == 1:
    ->->
}
{ n <= 0:
    ->->
}
{ has_backpack == 0:
    ->->
}
+ { b5_kourshah_n > 0 } [Take {n} Kourshah] **Take {n} Kourshah** ->
    ~ b5_add_kourshah(n)
    {""}**Took {n} Kourshah ({b5_kourshah_n} total).**
    ->->
+ { b5_kourshah_n <= 0 and pack_used() + 1 <= 8 } [Take {n} Kourshah] **Take {n} Kourshah** ->
    ~ b5_add_kourshah(n)
    {""}**Took {n} Kourshah ({b5_kourshah_n} total).**
    ->->
+ [Leave Kourshah] **Leave Kourshah** ->
    ->->

// P8: Kourshah +4 (211 bottle, 1 dose restores further 4; Backpack, no bleed cure).
=== function b5_drink_kourshah() ===
{ lw_dead == 1:
    ~ return 0
}
{ b5_kourshah_n <= 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
~ b5_kourshah_n = b5_kourshah_n - 1
~ lw_end = lw_end + 4
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return 1

=== offer_b5_kourshah_drink ===
{ lw_dead == 1:
    ->->
}
{ b5_kourshah_n <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ b5_kourshah_n <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Kourshah {b5_kourshah_n} doses.**
+ [Drink Kourshah] **Drink Kourshah** ->
    ~ b5_drink_kourshah()
    -> loop
+ [Keep Kourshah] **Keep Kourshah** ->
    ->->

// Comb / Hourglass: add-only Backpack singles (1 slot each if held).
VAR b5_has_comb = 0
=== function has_comb() ===
{ b5_has_comb == 1:
    ~ return 1
}
~ return 0

=== function b5_add_comb() ===
{ lw_dead == 1:
    ~ return 0
}
{ b5_has_comb == 1:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ pack_used() + 1 > 8:
    ~ return 0
}
~ b5_has_comb = 1
~ return 1

VAR b5_has_hourglass = 0
=== function has_hourglass() ===
{ b5_has_hourglass == 1:
    ~ return 1
}
~ return 0

=== function b5_add_hourglass() ===
{ lw_dead == 1:
    ~ return 0
}
{ b5_has_hourglass == 1:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ pack_used() + 1 > 8:
    ~ return 0
}
~ b5_has_hourglass = 1
~ return 1

=== offer_b5_comb ===
{ lw_dead == 1:
    ->->
}
{ b5_has_comb == 1:
    ->->
}
{ has_backpack == 0:
    ->->
}
+ { pack_used() + 1 <= 8 } [Take Comb] **Take Comb** ->
    ~ b5_add_comb()
    {""}**Took Comb (1 slot).**
    ->->
+ [Leave Comb] **Leave Comb** ->
    ->->

=== offer_b5_hourglass ===
{ lw_dead == 1:
    ->->
}
{ b5_has_hourglass == 1:
    ->->
}
{ has_backpack == 0:
    ->->
}
+ { pack_used() + 1 <= 8 } [Take Hourglass] **Take Hourglass** ->
    ~ b5_add_hourglass()
    {""}**Took Hourglass (1 slot).**
    ->->
+ [Leave Hourglass] **Leave Hourglass** ->
    ->->

// ---------- Book05 P2: B5 gear flags + offers ----------
// Mace/Onyx adds + offers (VARs declared with P1-stub replacement above).
// Special-carried: no pack slot, no backpack requirement.
=== function b5_add_mace() ===
{ lw_dead == 1:
    ~ return 0
}
{ b5_has_mace == 1:
    ~ return 0
}
~ b5_has_mace = 1
~ return 1

=== function b5_add_onyx() ===
{ lw_dead == 1:
    ~ return 0
}
{ b5_has_onyx == 1:
    ~ return 0
}
~ b5_has_onyx = 1
~ return 1

=== offer_b5_mace ===
{ lw_dead == 1:
    ->->
}
{ b5_has_mace == 1:
    ->->
}
+ [Take Jewelled Mace] **Take Jewelled Mace** ->
    ~ b5_add_mace()
    {""}**Took Jewelled Mace (+5 CS when wielded).**
    ->->
+ [Leave Mace] **Leave Mace** ->
    ->->

=== offer_b5_onyx ===
// P10: D2 dead-by-design (Veteran-carryover only, no B5 pickup; offer never called in sections)
{ lw_dead == 1:
    ->->
}
{ b5_has_onyx == 1:
    ->->
}
+ [Take Onyx Medallion] **Take Onyx Medallion** ->
    ~ b5_add_onyx()
    {""}**Took Onyx Medallion.**
    ->->
+ [Leave Medallion] **Leave Medallion** ->
    ->->

// Copper Key: Special-carried, no pack slot.
VAR b5_has_copper = 0
=== function has_copper() ===
{ b5_has_copper == 1:
    ~ return 1
}
~ return 0

=== function b5_add_copper() ===
{ lw_dead == 1:
    ~ return 0
}
{ b5_has_copper == 1:
    ~ return 0
}
~ b5_has_copper = 1
~ return 1

=== offer_b5_copper ===
{ lw_dead == 1:
    ->->
}
{ b5_has_copper == 1:
    ->->
}
+ [Take Copper Key] **Take Copper Key** ->
    ~ b5_add_copper()
    {""}**Took Copper Key.**
    ->->
+ [Leave Key] **Leave Key** ->
    ->->

// Black Cube: Special-carried, no pack slot; detonated (cleared) at 229.
VAR b5_has_cube = 0
=== function has_cube() ===
{ b5_has_cube == 1:
    ~ return 1
}
~ return 0

=== function b5_add_cube() ===
{ lw_dead == 1:
    ~ return 0
}
{ b5_has_cube == 1:
    ~ return 0
}
~ b5_has_cube = 1
~ return 1

=== function b5_detonate_cube() ===
// P6: dead-guard.
{ lw_dead == 1:
    ~ return 0
}
{ b5_has_cube == 0:
    ~ return 0
}
~ b5_has_cube = 0
~ return 1

=== offer_b5_cube ===
{ lw_dead == 1:
    ->->
}
{ b5_has_cube == 1:
    ->->
}
+ [Take Black Cube] **Take Black Cube** ->
    ~ b5_add_cube()
    {""}**Took Black Cube.**
    ->->
+ [Leave Cube] **Leave Cube** ->
    ->->

// Whistle: Special-carried, no pack slot.
VAR b5_has_whistle = 0
=== function has_whistle() ===
{ b5_has_whistle == 1:
    ~ return 1
}
~ return 0

=== function b5_add_whistle() ===
{ lw_dead == 1:
    ~ return 0
}
{ b5_has_whistle == 1:
    ~ return 0
}
~ b5_has_whistle = 1
~ return 1

=== offer_b5_whistle ===
{ lw_dead == 1:
    ->->
}
{ b5_has_whistle == 1:
    ->->
}
+ [Take Whistle] **Take Whistle** ->
    ~ b5_add_whistle()
    {""}**Took Whistle.**
    ->->
+ [Leave Whistle] **Leave Whistle** ->
    ->->

// Sash: Special-carried, no pack slot.
VAR b5_has_sash = 0
=== function has_sash() ===
{ b5_has_sash == 1:
    ~ return 1
}
~ return 0

=== function b5_add_sash() ===
{ lw_dead == 1:
    ~ return 0
}
{ b5_has_sash == 1:
    ~ return 0
}
~ b5_has_sash = 1
~ return 1

=== offer_b5_sash ===
{ lw_dead == 1:
    ->->
}
{ b5_has_sash == 1:
    ->->
}
+ [Take Sash] **Take Sash** ->
    ~ b5_add_sash()
    {""}**Took Sash.**
    ->->
+ [Leave Sash] **Leave Sash** ->
    ->->

// Gaoler's Keys: Special-carried, no pack slot.
VAR b5_has_gaoler = 0
=== function has_gaoler() ===
{ b5_has_gaoler == 1:
    ~ return 1
}
~ return 0

=== function b5_add_gaoler() ===
{ lw_dead == 1:
    ~ return 0
}
{ b5_has_gaoler == 1:
    ~ return 0
}
~ b5_has_gaoler = 1
~ return 1

=== offer_b5_gaoler ===
{ lw_dead == 1:
    ->->
}
{ b5_has_gaoler == 1:
    ->->
}
+ [Take Gaoler Keys] **Take Gaoler Keys** ->
    ~ b5_add_gaoler()
    {""}**Took Gaoler Keys.**
    ->->
+ [Leave Keys] **Leave Keys** ->
    ->->

// Herb Pouch: Special-carried, no pack slot.
VAR b5_has_herbpad = 0
=== function has_herbpad() ===
{ b5_has_herbpad == 1:
    ~ return 1
}
~ return 0

=== function b5_add_herbpad() ===
{ lw_dead == 1:
    ~ return 0
}
{ b5_has_herbpad == 1:
    ~ return 0
}
~ b5_has_herbpad = 1
~ return 1

=== offer_b5_herbpad ===
{ lw_dead == 1:
    ->->
}
{ b5_has_herbpad == 1:
    ->->
}
+ [Take Herb Pouch] **Take Herb Pouch** ->
    ~ b5_add_herbpad()
    {""}**Took Herb Pouch.**
    ->->
+ [Leave Pouch] **Leave Pouch** ->
    ->->

// Crystal Prism: Backpack, 1 slot.
VAR b5_has_prism = 0
=== function has_prism() ===
{ b5_has_prism == 1:
    ~ return 1
}
~ return 0

=== function b5_add_prism() ===
{ lw_dead == 1:
    ~ return 0
}
{ b5_has_prism == 1:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ pack_used() + 1 > 8:
    ~ return 0
}
~ b5_has_prism = 1
~ return 1

=== offer_b5_prism ===
{ lw_dead == 1:
    ->->
}
{ b5_has_prism == 1:
    ->->
}
{ has_backpack == 0:
    ->->
}
+ { pack_used() + 1 <= 8 } [Take Crystal Prism] **Take Crystal Prism** ->
    ~ b5_add_prism()
    {""}**Took Crystal Prism (1 slot).**
    ->->
+ [Leave Prism] **Leave Prism** ->
    ->->

// Canteen: Backpack, 1 slot.
VAR b5_has_canteen = 0
=== function has_canteen() ===
{ b5_has_canteen == 1:
    ~ return 1
}
~ return 0

=== function b5_add_canteen() ===
{ lw_dead == 1:
    ~ return 0
}
{ b5_has_canteen == 1:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ pack_used() + 1 > 8:
    ~ return 0
}
~ b5_has_canteen = 1
~ return 1

=== offer_b5_canteen ===
{ lw_dead == 1:
    ->->
}
{ b5_has_canteen == 1:
    ->->
}
{ has_backpack == 0:
    ->->
}
+ { pack_used() + 1 <= 8 } [Take Canteen] **Take Canteen** ->
    ~ b5_add_canteen()
    {""}**Took Canteen (1 slot).**
    ->->
+ [Leave Canteen] **Leave Canteen** ->
    ->->

// Towel: Backpack, 2 slots.
VAR b5_has_towel = 0
=== function has_towel() ===
{ b5_has_towel == 1:
    ~ return 1
}
~ return 0

=== function b5_add_towel() ===
{ lw_dead == 1:
    ~ return 0
}
{ b5_has_towel == 1:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ pack_used() + 2 > 8:
    ~ return 0
}
~ b5_has_towel = 1
~ return 1

=== offer_b5_towel ===
{ lw_dead == 1:
    ->->
}
{ b5_has_towel == 1:
    ->->
}
{ has_backpack == 0:
    ->->
}
+ { pack_used() + 2 <= 8 } [Take Towel] **Take Towel** ->
    ~ b5_add_towel()
    {""}**Took Towel (2 slots).**
    ->->
+ [Leave Towel] **Leave Towel** ->
    ->->

// Blowpipe: Backpack, 1 slot.
VAR b5_has_pipe = 0
=== function has_pipe() ===
{ b5_has_pipe == 1:
    ~ return 1
}
~ return 0

=== function b5_add_pipe() ===
{ lw_dead == 1:
    ~ return 0
}
{ b5_has_pipe == 1:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ pack_used() + 1 > 8:
    ~ return 0
}
~ b5_has_pipe = 1
~ return 1

=== offer_b5_pipe ===
{ lw_dead == 1:
    ->->
}
{ b5_has_pipe == 1:
    ->->
}
{ has_backpack == 0:
    ->->
}
+ { pack_used() + 1 <= 8 } [Take Blowpipe] **Take Blowpipe** ->
    ~ b5_add_pipe()
    {""}**Took Blowpipe (1 slot).**
    ->->
+ [Leave Blowpipe] **Leave Blowpipe** ->
    ->->

// Darts: Backpack doses, 1 slot if >0 (dose-merge ruling).
VAR b5_dart_n = 0
=== function has_dart() ===
{ b5_dart_n > 0:
    ~ return 1
}
~ return 0

=== function b5_add_dart(n) ===
{ lw_dead == 1:
    ~ return 0
}
{ n <= 0:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ b5_dart_n > 0:
    ~ b5_dart_n = b5_dart_n + n
    ~ return n
}
{ pack_used() >= 8:
    ~ return 0
}
~ b5_dart_n = b5_dart_n + n
~ return n

=== function b5_fire_dart() ===
// Fire the blowpipe: consumes 1 dart on BOTH outcomes (hit or miss).
// P6: dead-guard.
{ lw_dead == 1:
    ~ return 0
}
{ b5_dart_n <= 0:
    ~ return 0
}
// P9: pipe required (source 101/3 pair, 325 gates both; enrich already gates).
{ b5_has_pipe == 0:
    ~ return 0
}
~ b5_dart_n = b5_dart_n - 1
~ return 1

=== offer_b5_dart(n) ===
{ lw_dead == 1:
    ->->
}
{ n <= 0:
    ->->
}
{ has_backpack == 0:
    ->->
}
+ { b5_dart_n > 0 } [Take {n} Darts] **Take {n} Darts** ->
    ~ b5_add_dart(n)
    {""}**Took {n} Darts ({b5_dart_n} total).**
    ->->
+ { b5_dart_n <= 0 and pack_used() + 1 <= 8 } [Take {n} Darts] **Take {n} Darts** ->
    ~ b5_add_dart(n)
    {""}**Took {n} Darts ({b5_dart_n} total).**
    ->->
+ [Leave Darts] **Leave Darts** ->
    ->->

// Arrow: Backpack, 1 slot.
VAR b5_has_arrow = 0
=== function has_arrow() ===
{ b5_has_arrow == 1:
    ~ return 1
}
~ return 0

=== function b5_add_arrow() ===
{ lw_dead == 1:
    ~ return 0
}
{ b5_has_arrow == 1:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ pack_used() + 1 > 8:
    ~ return 0
}
~ b5_has_arrow = 1
~ return 1

=== offer_b5_arrow ===
// P10: D2 dead-by-design (56 auto-take + immediate consume; generic offer never called)
{ lw_dead == 1:
    ->->
}
{ b5_has_arrow == 1:
    ->->
}
{ has_backpack == 0:
    ->->
}
+ { pack_used() + 1 <= 8 } [Take Arrow] **Take Arrow** ->
    ~ b5_add_arrow()
    {""}**Took Arrow (1 slot).**
    ->->
+ [Leave Arrow] **Leave Arrow** ->
    ->->

// Jakan (bone club): weapon-like flag, no pack slot. Counts as armed:
// b5_is_armed() is weapons non-empty OR jakan (display + gate helper).
// Toolkit unarmed_penalty() is engine-untouched; the -4 cancel lives in
// b5_effective_cs (+4 offset, see ruling there).
VAR b5_has_jakan = 0
=== function has_jakan() ===
{ b5_has_jakan == 1:
    ~ return 1
}
~ return 0

=== function b5_add_jakan() ===
{ lw_dead == 1:
    ~ return 0
}
{ b5_has_jakan == 1:
    ~ return 0
}
{ LIST_COUNT(weapons) >= 2:
    ~ return 0
}
~ b5_has_jakan = 1
~ return 1

=== function b5_is_armed() ===
// P6: Sword/Spear count as armed (unarmed-penalty cancel path).
{ has_sommerswerd() == 1:
    ~ return 1
}
{ special ? MagicSpear:
    ~ return 1
}
{ LIST_COUNT(weapons) > 0:
    ~ return 1
}
// P9: Jakan needs Arrow to count as armed (source 56).
{ b5_has_jakan == 1 and b5_has_arrow == 1:
    ~ return 1
}
~ return 0

=== offer_b5_jakan ===
// P10: I1 single-shot dead-weight post-56 (needs Arrow to use; none left after 56 shot; Drop via weapon offers)
{ lw_dead == 1:
    ->->
}
{ b5_has_jakan == 1:
    ->->
}
+ { LIST_COUNT(weapons) < 2 } [Take Jakan] **Take Jakan** ->
    ~ b5_add_jakan()
    // P9: needs Arrow to use (P9 armed fix).
    {""}**Took Jakan (needs Arrow to use).**
    ->->
+ [Leave Jakan] **Leave Jakan** ->
    ->->

// P8: Jakan-aware weapon caps (Jakan counts as 1 weapon slot).
=== offer_b5_weapon(w) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
{ b5_has_jakan == 0:
    -> offer_weapon(w) ->
    ->->
}
+ { LIST_COUNT(weapons) == 0 } [Take {w}] **Take {w}** ->
    // P10: Take gated on actual add (overflow defense)
    ~ temp _ok = add_weapon(w)
    { _ok == 1:
        {""}**Took {w}. Weapons: {weapons}.**
    }
    { _ok == 0:
        {""}**Cannot carry {w}.**
    }
    ->->
+ { LIST_COUNT(weapons) == 1 and weapons ? Axe } [Swap Axe for {w} (keep Jakan)] **Swap Axe for {w} (keep Jakan)** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) == 1 and weapons ? Sword } [Swap Sword for {w} (keep Jakan)] **Swap Sword for {w} (keep Jakan)** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) == 1 and weapons ? Dagger } [Swap Dagger for {w} (keep Jakan)] **Swap Dagger for {w} (keep Jakan)** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) == 1 and weapons ? Mace } [Swap Mace for {w} (keep Jakan)] **Swap Mace for {w} (keep Jakan)** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) == 1 and weapons ? Quarterstaff } [Swap Quarterstaff for {w} (keep Jakan)] **Swap Quarterstaff for {w} (keep Jakan)** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) == 1 and weapons ? Spear } [Swap Spear for {w} (keep Jakan)] **Swap Spear for {w} (keep Jakan)** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) == 1 and weapons ? Warhammer } [Swap Warhammer for {w} (keep Jakan)] **Swap Warhammer for {w} (keep Jakan)** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) == 1 and weapons ? Broadsword } [Swap Broadsword for {w} (keep Jakan)] **Swap Broadsword for {w} (keep Jakan)** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) == 1 and weapons ? BoneSword } [Swap BoneSword for {w} (keep Jakan)] **Swap BoneSword for {w} (keep Jakan)** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) == 1 } [Drop Jakan, take {w}] **Drop Jakan, take {w}** ->
    // P10: Drop-take gated (restore Jakan on fail)
    ~ b5_has_jakan = 0
    ~ temp _okd = add_weapon(w)
    { _okd == 0:
        ~ b5_has_jakan = 1
        {""}**Cannot carry {w}.**
    }
    { _okd == 1:
        {""}**Dropped Jakan, took {w}. Weapons: {weapons}.**
    }
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Axe } [Swap Axe for {w}] **Swap Axe for {w}** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Sword } [Swap Sword for {w}] **Swap Sword for {w}** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Dagger } [Swap Dagger for {w}] **Swap Dagger for {w}** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Mace } [Swap Mace for {w}] **Swap Mace for {w}** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff for {w}] **Swap Quarterstaff for {w}** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Spear } [Swap Spear for {w}] **Swap Spear for {w}** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Warhammer } [Swap Warhammer for {w}] **Swap Warhammer for {w}** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Broadsword } [Swap Broadsword for {w}] **Swap Broadsword for {w}** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? BoneSword } [Swap BoneSword for {w}] **Swap BoneSword for {w}** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ [Leave Weapon] **Leave Weapon** ->
    ->->

=== offer_b5_buy_weapon(w, price) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
{ gold < price:
    ->->
}
{ b5_has_jakan == 0:
    -> offer_buy_weapon(w, price) ->
    ->->
}
+ { LIST_COUNT(weapons) == 0 } [Buy {w} {price}GC] **Buy {w} {price}GC** ->
    ~ add_gold(0 - price)
    ~ temp _ok = add_weapon(w)
    { _ok == 0:
        ~ add_gold(price)
        {""}**Cannot carry {w}.**
    }
    { _ok == 1:
        {""}**Bought {w} for {price}GC. Weapons: {weapons}.**
    }
    ->->
+ { LIST_COUNT(weapons) == 1 and weapons ? Axe } [Buy {w}, swap Axe (keep Jakan)] **Buy {w}, swap Axe (keep Jakan)** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Axe. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) == 1 and weapons ? Sword } [Buy {w}, swap Sword (keep Jakan)] **Buy {w}, swap Sword (keep Jakan)** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Sword. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) == 1 and weapons ? Dagger } [Buy {w}, swap Dagger (keep Jakan)] **Buy {w}, swap Dagger (keep Jakan)** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Dagger. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) == 1 and weapons ? Mace } [Buy {w}, swap Mace (keep Jakan)] **Buy {w}, swap Mace (keep Jakan)** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Mace. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) == 1 and weapons ? Quarterstaff } [Buy {w}, swap Quarterstaff (keep Jakan)] **Buy {w}, swap Quarterstaff (keep Jakan)** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Quarterstaff. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) == 1 and weapons ? Spear } [Buy {w}, swap Spear (keep Jakan)] **Buy {w}, swap Spear (keep Jakan)** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Spear. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) == 1 and weapons ? Warhammer } [Buy {w}, swap Warhammer (keep Jakan)] **Buy {w}, swap Warhammer (keep Jakan)** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Warhammer. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) == 1 and weapons ? Broadsword } [Buy {w}, swap Broadsword (keep Jakan)] **Buy {w}, swap Broadsword (keep Jakan)** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Broadsword. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) == 1 and weapons ? BoneSword } [Buy {w}, swap BoneSword (keep Jakan)] **Buy {w}, swap BoneSword (keep Jakan)** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped BoneSword. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) == 1 } [Buy {w}, drop Jakan] **Buy {w}, drop Jakan** ->
    ~ add_gold(0 - price)
    ~ b5_has_jakan = 0
    ~ temp _ok2 = add_weapon(w)
    { _ok2 == 0:
        ~ add_gold(price)
        ~ b5_has_jakan = 1
        {""}**Cannot carry {w}.**
    }
    { _ok2 == 1:
        {""}**Bought {w}, dropped Jakan. Weapons: {weapons}.**
    }
    ->->
// P10: >=2 swap (overflow via restore, keep Jakan; mirrors offer_b5_weapon)
+ { LIST_COUNT(weapons) >= 2 and weapons ? Axe } [Buy {w}, swap Axe] **Buy {w}, swap Axe** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Axe. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Sword } [Buy {w}, swap Sword] **Buy {w}, swap Sword** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Sword. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Dagger } [Buy {w}, swap Dagger] **Buy {w}, swap Dagger** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Dagger. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Mace } [Buy {w}, swap Mace] **Buy {w}, swap Mace** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Mace. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Quarterstaff } [Buy {w}, swap Quarterstaff] **Buy {w}, swap Quarterstaff** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Quarterstaff. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Spear } [Buy {w}, swap Spear] **Buy {w}, swap Spear** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Spear. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Warhammer } [Buy {w}, swap Warhammer] **Buy {w}, swap Warhammer** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Warhammer. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Broadsword } [Buy {w}, swap Broadsword] **Buy {w}, swap Broadsword** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped Broadsword. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? BoneSword } [Buy {w}, swap BoneSword] **Buy {w}, swap BoneSword** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped BoneSword. Weapons: {weapons}.**
    ->->
+ [Skip] **Skip** ->
    ->->

// ---------- Book05 P2: Special offer + ever-pendant ----------
// Generic Take/Leave Special (B4 port; toolkit has take_special only).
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

// Pendant ever-obtained (survives confiscate; enrich sets via
// b5_note_pendant() at 221/288/382 gates + veteran import).
VAR b5_ever_pendant = 0
=== function has_ever_pendant() ===
{ b5_ever_pendant == 1:
    ~ return 1
}
~ return 0

=== function b5_note_pendant() ===
// P10: dead-guard (defense; gates called alive)
{ lw_dead == 1:
    ~ return 0
}
{ special ? Pendant:
    ~ b5_ever_pendant = 1
}
~ return b5_ever_pendant

// ---------- Book05 P2: shops 154 + 27 (stepper, max 3 choices) ----------
// Per-dose buy loops. Laumspur reuses the pack LIST entry; Alether uses B5 counter (P10 multi, was pack single);
// all other shop goods use B5 VARs (dose-merge: extra doses cost no new slot).
// Stepper UI (Buy / Next item / Done) keeps every gather loop-safe.
=== function b5_shop154_canbuy(sel) ===
{ has_backpack == 0:
    ~ return 0
}
{ sel == 0:
    // P10: Alether multi (counter, dose-merge; was single-dose pack gate)
    { gold < 4:
        ~ return 0
    }
    { b5_alether_n <= 0 and pack_used() >= 8:
        ~ return 0
    }
    ~ return 1
}
{ sel == 1:
    { gold < 2:
        ~ return 0
    }
    { b5_gallow_n <= 0 and pack_used() >= 8:
        ~ return 0
    }
    ~ return 1
}
{ sel == 2:
    { gold < 5:
        ~ return 0
    }
    { laumspur_potion <= 0 and pack ? LaumspurPotion == 0 and pack_used() >= 8:
        ~ return 0
    }
    ~ return 1
}
{ sel == 3:
    { gold < 3:
        ~ return 0
    }
    { b5_larnuma_n <= 0 and pack_used() >= 8:
        ~ return 0
    }
    ~ return 1
}
{ sel == 4:
    { gold < 1:
        ~ return 0
    }
    { b5_tincture_n <= 0 and pack_used() >= 8:
        ~ return 0
    }
    ~ return 1
}
{ sel == 5:
    { gold < 2:
        ~ return 0
    }
    { b5_calacena_n <= 0 and pack_used() >= 8:
        ~ return 0
    }
    ~ return 1
}
~ return 0

=== function b5_shop154_buy(sel) ===
// P10: dead-guard
{ lw_dead == 1:
    ~ return 0
}
{ sel == 0:
    ~ add_gold(0 - 4)
    // P10: Alether via counter (was pack single-dose)
    // P7: refund on add-fail (desync defense).
    ~ temp _ok0 = b5_add_alether(1)
    { _ok0 == 0:
        ~ add_gold(4)
        ~ return 0
    }
    ~ return 1
}
{ sel == 1:
    ~ add_gold(0 - 2)
    // P7: refund on add-fail (desync defense).
    ~ temp _ok1 = b5_add_gallow(1)
    { _ok1 == 0:
        ~ add_gold(2)
        ~ return 0
    }
    ~ return 1
}
{ sel == 2:
    ~ add_gold(0 - 5)
    // P7: refund on add-fail (desync defense).
    ~ temp _ok2 = add_laumspur_potion(1)
    { _ok2 == 0:
        ~ add_gold(5)
        ~ return 0
    }
    ~ return 1
}
{ sel == 3:
    ~ add_gold(0 - 3)
    // P7: refund on add-fail (desync defense).
    ~ temp _ok3 = b5_add_larnuma(1)
    { _ok3 == 0:
        ~ add_gold(3)
        ~ return 0
    }
    ~ return 1
}
{ sel == 4:
    ~ add_gold(0 - 1)
    // P7: refund on add-fail (desync defense).
    ~ temp _ok4 = b5_add_tincture(1)
    { _ok4 == 0:
        ~ add_gold(1)
        ~ return 0
    }
    ~ return 1
}
{ sel == 5:
    ~ add_gold(0 - 2)
    // P7: refund on add-fail (desync defense).
    ~ temp _ok5 = b5_add_calacena(1)
    { _ok5 == 0:
        ~ add_gold(2)
        ~ return 0
    }
    ~ return 1
}
~ return 0

=== offer_b5_shop154 ===
{ lw_dead == 1:
    ->->
}
~ temp sel = 0
~ temp heldtxt = ""
- (loop)
{ has_backpack == 0:
    {""}**No Backpack - cannot buy.**
}
{ sel == 0:
    // P10: Alether held count (counter, was pack yes/no)
    {""}**Shop: Alether Potion (+2 CS, one combat) - 4GC (held: {b5_alether_n}). Purse: {gold}GC.**
}
{ sel == 1:
    {""}**Shop: Gallowbrush dose - 2GC (held: {b5_gallow_n}). Purse: {gold}GC.**
}
{ sel == 2:
    {""}**Shop: Laumspur Potion dose (+4 END) - 5GC (held: {laumspur_potion}). Purse: {gold}GC.**
}
{ sel == 3:
    {""}**Shop: Larnuma dose (+2 END) - 3GC (held: {b5_larnuma_n}). Purse: {gold}GC.**
}
{ sel == 4:
    {""}**Shop: Graveweed Tincture dose - 1GC (held: {b5_tincture_n}). Purse: {gold}GC.**
}
{ sel == 5:
    {""}**Shop: Calacena dose - 2GC (held: {b5_calacena_n}). Purse: {gold}GC.**
}
+ { b5_shop154_canbuy(sel) == 1 } [Buy 1] **Buy 1** ->
    // P10: named receipts gated on actual buy
    ~ temp _ok = b5_shop154_buy(sel)
    { _ok == 1 and sel == 0:
        {""}**Bought Alether (held: {b5_alether_n}). Purse: {gold}GC.**
    }
    { _ok == 1 and sel == 1:
        {""}**Bought Gallowbrush (held: {b5_gallow_n}). Purse: {gold}GC.**
    }
    { _ok == 1 and sel == 2:
        {""}**Bought Laumspur (held: {laumspur_potion}). Purse: {gold}GC.**
    }
    { _ok == 1 and sel == 3:
        {""}**Bought Larnuma (held: {b5_larnuma_n}). Purse: {gold}GC.**
    }
    { _ok == 1 and sel == 4:
        {""}**Bought Tincture (held: {b5_tincture_n}). Purse: {gold}GC.**
    }
    { _ok == 1 and sel == 5:
        {""}**Bought Calacena (held: {b5_calacena_n}). Purse: {gold}GC.**
    }
    { _ok == 0:
        {""}**Cannot carry (purse: {gold}GC).**
    }
    -> loop
+ [Next item] **Next item** ->
    ~ sel = sel + 1
    { sel > 5:
        ~ sel = 0
    }
    -> loop
+ [Done] **Done** ->
    ->->

=== function b5_shop27_canbuy(sel) ===
{ has_backpack == 0:
    ~ return 0
}
{ sel == 0:
    { gold < 3:
        ~ return 0
    }
    { b5_larnuma_n <= 0 and pack_used() >= 8:
        ~ return 0
    }
    ~ return 1
}
{ sel == 1:
    { gold < 5:
        ~ return 0
    }
    { laumspur_potion <= 0 and pack ? LaumspurPotion == 0 and pack_used() >= 8:
        ~ return 0
    }
    ~ return 1
}
{ sel == 2:
    { gold < 7:
        ~ return 0
    }
    { b5_rendalim_n <= 0 and pack_used() >= 8:
        ~ return 0
    }
    ~ return 1
}
~ return 0

=== function b5_shop27_buy(sel) ===
// P10: dead-guard
{ lw_dead == 1:
    ~ return 0
}
{ sel == 0:
    ~ add_gold(0 - 3)
    // P7: refund on add-fail (desync defense).
    ~ temp _ok0 = b5_add_larnuma(1)
    { _ok0 == 0:
        ~ add_gold(3)
        ~ return 0
    }
    ~ return 1
}
{ sel == 1:
    ~ add_gold(0 - 5)
    // P7: refund on add-fail (desync defense).
    ~ temp _ok1 = add_laumspur_potion(1)
    { _ok1 == 0:
        ~ add_gold(5)
        ~ return 0
    }
    ~ return 1
}
{ sel == 2:
    ~ add_gold(0 - 7)
    // P7: refund on add-fail (desync defense).
    ~ temp _ok2 = b5_add_rendalim(1)
    { _ok2 == 0:
        ~ add_gold(7)
        ~ return 0
    }
    ~ return 1
}
~ return 0

=== offer_b5_shop27 ===
{ lw_dead == 1:
    ->->
}
~ temp sel = 0
- (loop)
{ has_backpack == 0:
    {""}**No Backpack - cannot buy.**
}
{ sel == 0:
    {""}**Shop: Larnuma dose (+2 END) - 3GC (held: {b5_larnuma_n}). Purse: {gold}GC.**
}
{ sel == 1:
    {""}**Shop: Laumspur Potion dose (+4 END) - 5GC (held: {laumspur_potion}). Purse: {gold}GC.**
}
{ sel == 2:
    {""}**Shop: Rendalim dose (+6 END) - 7GC (held: {b5_rendalim_n}). Purse: {gold}GC.**
}
+ { b5_shop27_canbuy(sel) == 1 } [Buy 1] **Buy 1** ->
    // P10: named receipts gated on actual buy
    ~ temp _ok = b5_shop27_buy(sel)
    { _ok == 1 and sel == 0:
        {""}**Bought Larnuma (held: {b5_larnuma_n}). Purse: {gold}GC.**
    }
    { _ok == 1 and sel == 1:
        {""}**Bought Laumspur (held: {laumspur_potion}). Purse: {gold}GC.**
    }
    { _ok == 1 and sel == 2:
        {""}**Bought Rendalim (held: {b5_rendalim_n}). Purse: {gold}GC.**
    }
    { _ok == 0:
        {""}**Cannot carry (purse: {gold}GC).**
    }
    -> loop
+ [Next item] **Next item** ->
    ~ sel = sel + 1
    { sel > 2:
        ~ sel = 0
    }
    -> loop
+ [Done] **Done** ->
    ->->

// ---------- Book05 P2: puzzles 331 + 58 (button-only steppers) ----------
// 331: 3 dials 0-9; N==373 sets b5_puzzle331_ok=1. Wrong answers retry-loop
// P6: must-solve single exit (Step-away removed, no softlock). Enrich diverts on the flag.
VAR b5_puzzle331_ok = 0
=== b5_puzzle_331 ===
{ lw_dead == 1:
    ->->
}
~ temp d1 = 0
~ temp d2 = 0
~ temp d3 = 0
- (digit1)
{""}**Lock: first dial {d1}.**
+ [+] **+** ->
    ~ d1 = d1 + 1
    { d1 > 9:
        ~ d1 = 0
    }
    -> digit1
+ [OK] **OK** ->
    -> digit2
- (digit2)
{""}**Lock: second dial {d2}.**
+ [+] **+** ->
    ~ d2 = d2 + 1
    { d2 > 9:
        ~ d2 = 0
    }
    -> digit2
+ [OK] **OK** ->
    -> digit3
- (digit3)
{""}**Lock: third dial {d3}.**
+ [+] **+** ->
    ~ d3 = d3 + 1
    { d3 > 9:
        ~ d3 = 0
    }
    -> digit3
+ [OK] **OK** ->
    -> confirm
- (confirm)
{ d1 * 100 + d2 * 10 + d3 == 373:
    ~ b5_puzzle331_ok = 1
    {""}**The lock clicks open.**
    ->->
}
{""}**Wrong combination ({d1}{d2}{d3}).**
// P6: single-exit must-solve (Step-away removed).
+ [Try again] **Try again** ->
    -> digit1

// 58: dial 1-200; Confirm sets b5_puzzle58_result (67 = right -> sect67,
// anything else -> sect98); Don't attempt sets 156 (-> sect156). Enrich maps
// the code to the divert. b5_knows67 only shows a hint line.
VAR b5_knows67 = 0
VAR b5_puzzle58_result = 0
=== b5_puzzle_58 ===
{ lw_dead == 1:
    ->->
}
~ temp v = 1
- (adjust)
{ b5_knows67 == 1:
    {""}**You recall the number 67.**
}
{""}**Dial: {v} (1-200).**
+ [+1] **+1** ->
    ~ v = v + 1
    { v > 200:
        ~ v = 1
    }
    -> adjust
+ [+10] **+10** ->
    ~ v = v + 10
    { v > 200:
        ~ v = v - 200
    }
    -> adjust
+ [-1] **-1** ->
    ~ v = v - 1
    { v < 1:
        ~ v = 200
    }
    -> adjust
+ [Done] **Done** ->
    -> decide
- (decide)
{""}**Dial set to {v}.**
+ [Confirm] **Confirm** ->
    { v == 67:
        ~ b5_puzzle58_result = 67
    }
    { v != 67:
        ~ b5_puzzle58_result = 98
    }
    ->->
+ [Keep adjusting] **Keep adjusting** ->
    -> adjust
+ [Don't attempt] **Don't attempt** ->
    ~ b5_puzzle58_result = 156
    ->->

// ---------- Book05 P2: bleed + backpack losses ----------
// Bleed flag (set by enrich at wound sections; cleared by Laumspur drink).
VAR b5_bleed = 0
=== function b5_bleed_tick() ===
// P6: dead-guard (no tick when dead).
// P10: return==dead flag (1 when dead, 0 otherwise; no return change)
{ lw_dead == 1:
    ~ return 1
}
{ b5_bleed == 0:
    ~ return 0
}
~ lw_end = lw_end - 2
// P10: bleed tick loud (only when bleeding, before death-check)
{""}**Infected wound: -2 END (now {lw_end}/{lw_end_max}).**
~ check_death()
~ return lw_dead

// Deterministic single B5-item loss, least-critical-first (whole stacks go,
// mirroring remove_one_pack_item clearing whole dose counts).
=== function b5_remove_one_b5item() ===
// P10: dead-guard
{ lw_dead == 1:
    ~ return 0
}
{ b5_has_comb == 1:
    ~ b5_has_comb = 0
    ~ return 1
}
{ b5_has_hourglass == 1:
    ~ b5_has_hourglass = 0
    ~ return 1
}
{ b5_gallow_n > 0:
    ~ b5_gallow_n = 0
    ~ return 1
}
{ b5_calacena_n > 0:
    ~ b5_calacena_n = 0
    ~ return 1
}
{ b5_kourshah_n > 0:
    ~ b5_kourshah_n = 0
    ~ return 1
}
{ b5_larnuma_n > 0:
    ~ b5_larnuma_n = 0
    ~ return 1
}
{ b5_rendalim_n > 0:
    ~ b5_rendalim_n = 0
    ~ return 1
}
{ b5_tincture_n > 0:
    ~ b5_tincture_n = 0
    ~ return 1
}
{ b5_oede_n > 0:
    ~ b5_oede_n = 0
    ~ return 1
}
{ b5_dart_n > 0:
    ~ b5_dart_n = 0
    ~ return 1
}
{ b5_has_arrow == 1:
    ~ b5_has_arrow = 0
    ~ return 1
}
{ b5_has_pipe == 1:
    ~ b5_has_pipe = 0
    ~ return 1
}
{ b5_has_prism == 1:
    ~ b5_has_prism = 0
    ~ return 1
}
{ b5_has_canteen == 1:
    ~ b5_has_canteen = 0
    ~ return 1
}
{ b5_has_towel == 1:
    ~ b5_has_towel = 0
    ~ return 1
}
~ return 0

// Deterministic single Special loss (270 fallback only). RULING: the
// Sommerswerd is never auto-lost; Pendant loss does not clear ever-flag.
=== function b5_remove_one_special() ===
// P10: dead-guard
{ lw_dead == 1:
    ~ return 0
}
{ special ? Ticket:
    ~ special -= Ticket
    ~ return 1
}
{ special ? Ring:
    ~ special -= Ring
    ~ return 1
}
{ special ? Statuette:
    ~ special -= Statuette
    ~ return 1
}
{ special ? Orb:
    ~ special -= Orb
    ~ return 1
}
{ special ? Crystal:
    ~ special -= Crystal
    ~ return 1
}
{ special ? WhitePass:
    ~ special -= WhitePass
    ~ return 1
}
{ special ? RedPass:
    ~ special -= RedPass
    ~ return 1
}
{ special ? Medallion:
    ~ special -= Medallion
    ~ return 1
}
{ special ? Cloak:
    ~ special -= Cloak
    ~ return 1
}
{ special ? OrnateKey:
    ~ special -= OrnateKey
    ~ return 1
}
{ special ? GlowingCrystal:
    ~ special -= GlowingCrystal
    ~ return 1
}
{ special ? Diamond:
    ~ special -= Diamond
    ~ return 1
}
{ special ? BlueDisc:
    ~ special -= BlueDisc
    ~ return 1
}
{ special ? BlueTriangle:
    ~ special -= BlueTriangle
    ~ return 1
}
{ special ? Effigy:
    ~ special -= Effigy
    ~ return 1
}
{ special ? Bracelet:
    ~ special -= Bracelet
    ~ return 1
}
{ special ? Firesphere:
    ~ special -= Firesphere
    ~ return 1
}
{ special ? SilverHelm:
    ~ special -= SilverHelm
    ~ return 1
}
{ special ? Waistcoat:
    ~ special -= Waistcoat
    ~ return 1
}
{ special ? Helmet:
    ~ special -= Helmet
    ~ return 1
}
{ special ? Chainmail:
    ~ special -= Chainmail
    ~ return 1
}
{ special ? Shield:
    ~ special -= Shield
    ~ return 1
}
{ special ? Map:
    ~ special -= Map
    ~ return 1
}
{ special ? Seal:
    ~ special -= Seal
    ~ return 1
}
{ special ? Pendant:
    ~ special -= Pendant
    ~ return 1
}
{ special ? MagicSpear:
    ~ special -= MagicSpear
    ~ return 1
}
// P9: B5 Special VARs (270 fallback includes B5 Specials; least-critical-first).
{ b5_has_herbpad == 1:
    ~ b5_has_herbpad = 0
    ~ return 1
}
{ b5_has_gaoler == 1:
    ~ b5_has_gaoler = 0
    ~ return 1
}
{ b5_has_whistle == 1:
    ~ b5_has_whistle = 0
    ~ return 1
}
{ b5_has_cube == 1:
    ~ b5_has_cube = 0
    ~ return 1
}
{ b5_has_sash == 1:
    ~ b5_has_sash = 0
    ~ return 1
}
{ b5_has_copper == 1:
    ~ b5_has_copper = 0
    ~ return 1
}
{ b5_has_onyx == 1:
    ~ b5_has_onyx = 0
    ~ return 1
}
{ b5_has_mace == 1:
    ~ b5_has_mace = 0
    ~ return 1
}
~ return 0

// Single deterministic loss step: pack -> B5 -> meals? -> weapon -> special?.
// allow_meal: 0 = exclude meals (sect19), 1 = include, 2 = include + Special
// fallback (sect270). Sect40 also zeroes gold - handled in enrich.
=== function b5_lose_one(allow_meal) ===
// P10: dead-guard
{ lw_dead == 1:
    ~ return 0
}
~ temp r = remove_one_pack_item()
{ r == 1:
    ~ return 1
}
~ r = b5_remove_one_b5item()
{ r == 1:
    ~ return 1
}
{ allow_meal >= 1 and meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
// P9: Weapon fallback only for 270 (allow 2); 19/40 never lose Weapons + Jakan-aware.
{ allow_meal == 2:
    ~ r = remove_one_weapon()
    { r == 1:
        ~ return 1
    }
    { b5_has_jakan == 1:
        ~ b5_has_jakan = 0
        ~ return 1
    }
    ~ return b5_remove_one_special()
}
~ return 0

// Lose up to n items (unrolled: Ink functions stay straight-line, B4 parity).
// Returns count actually lost.
=== function b5_lose_backpack_n(n, allow_meal) ===
// P10: dead-guard
{ lw_dead == 1:
    ~ return 0
}
{ n <= 0:
    ~ return 0
}
~ temp lost = 0
~ temp stopped = 0
~ temp r = 0
{ stopped == 0 and lost < n:
    ~ r = b5_lose_one(allow_meal)
    { r == 1:
        ~ lost = lost + 1
    }
    { r == 0:
        ~ stopped = 1
    }
}
{ stopped == 0 and lost < n:
    ~ r = b5_lose_one(allow_meal)
    { r == 1:
        ~ lost = lost + 1
    }
    { r == 0:
        ~ stopped = 1
    }
}
{ stopped == 0 and lost < n:
    ~ r = b5_lose_one(allow_meal)
    { r == 1:
        ~ lost = lost + 1
    }
    { r == 0:
        ~ stopped = 1
    }
}
{ stopped == 0 and lost < n:
    ~ r = b5_lose_one(allow_meal)
    { r == 1:
        ~ lost = lost + 1
    }
    { r == 0:
        ~ stopped = 1
    }
}
{ stopped == 0 and lost < n:
    ~ r = b5_lose_one(allow_meal)
    { r == 1:
        ~ lost = lost + 1
    }
    { r == 0:
        ~ stopped = 1
    }
}
{ stopped == 0 and lost < n:
    ~ r = b5_lose_one(allow_meal)
    { r == 1:
        ~ lost = lost + 1
    }
    { r == 0:
        ~ stopped = 1
    }
}
{ stopped == 0 and lost < n:
    ~ r = b5_lose_one(allow_meal)
    { r == 1:
        ~ lost = lost + 1
    }
    { r == 0:
        ~ stopped = 1
    }
}
{ stopped == 0 and lost < n:
    ~ r = b5_lose_one(allow_meal)
    { r == 1:
        ~ lost = lost + 1
    }
    { r == 0:
        ~ stopped = 1
    }
}
{ stopped == 0 and lost < n:
    ~ r = b5_lose_one(allow_meal)
    { r == 1:
        ~ lost = lost + 1
    }
    { r == 0:
        ~ stopped = 1
    }
}
{ stopped == 0 and lost < n:
    ~ r = b5_lose_one(allow_meal)
    { r == 1:
        ~ lost = lost + 1
    }
    { r == 0:
        ~ stopped = 1
    }
}
{ stopped == 0 and lost < n:
    ~ r = b5_lose_one(allow_meal)
    { r == 1:
        ~ lost = lost + 1
    }
    { r == 0:
        ~ stopped = 1
    }
}
{ stopped == 0 and lost < n:
    ~ r = b5_lose_one(allow_meal)
    { r == 1:
        ~ lost = lost + 1
    }
    { r == 0:
        ~ stopped = 1
    }
}
~ return lost

// Choice UI: player picks the loss category (max 4 choices), deterministic
// within a category. Special fallback (allow_meal 2) stays automatic.
=== function b5_has_any_item() ===
{ LIST_COUNT(pack) > 0:
    ~ return 1
}
{ b5_has_comb == 1 or b5_has_hourglass == 1 or b5_gallow_n > 0 or b5_calacena_n > 0 or b5_kourshah_n > 0 or b5_larnuma_n > 0 or b5_rendalim_n > 0 or b5_tincture_n > 0 or b5_oede_n > 0 or b5_dart_n > 0 or b5_has_arrow == 1 or b5_has_pipe == 1 or b5_has_prism == 1 or b5_has_canteen == 1 or b5_has_towel == 1:
    ~ return 1
}
~ return 0
// P6: B5-only presence check (b5_has_any_item also sees pack LIST).
=== function b5_has_b5_item() ===
{ b5_has_comb == 1 or b5_has_hourglass == 1 or b5_gallow_n > 0 or b5_calacena_n > 0 or b5_kourshah_n > 0 or b5_larnuma_n > 0 or b5_rendalim_n > 0 or b5_tincture_n > 0 or b5_oede_n > 0 or b5_dart_n > 0 or b5_has_arrow == 1 or b5_has_pipe == 1 or b5_has_prism == 1 or b5_has_canteen == 1 or b5_has_towel == 1:
    ~ return 1
}
~ return 0

=== b5_choose_loss(allow_meal) ===
{ lw_dead == 1:
    ->->
}
+ { LIST_COUNT(pack) > 0 } [Lose Backpack item] **Lose Backpack item** ->
    ~ remove_one_pack_item()
    {""}**Lost a Backpack item.**
    ->->
+ { b5_has_b5_item() == 1 } [Lose B5 item] **Lose B5 item** -> // P6: B5-only gate (was any-item trap)
    ~ b5_remove_one_b5item()
    {""}**Lost a B5 item.**
    ->->
+ { allow_meal >= 1 and meals > 0 } [Lose Meal] **Lose Meal** ->
    ~ meals = meals - 1
    {""}**Lost 1 Meal.**
    ->->
// P9: Weapon only for 270 fallback stage (19 never; 270 only when pack/B5/meals empty) + Jakan-aware.
+ { allow_meal == 2 and (LIST_COUNT(weapons) > 0 or b5_has_jakan == 1) and LIST_COUNT(pack) == 0 and b5_has_b5_item() == 0 and meals == 0 } [Lose Weapon] **Lose Weapon** ->
    ~ temp _w9 = remove_one_weapon()
    { _w9 == 0 and b5_has_jakan == 1:
        ~ b5_has_jakan = 0
        ~ _w9 = 1
    }
    {""}**Lost a Weapon.**
    ->->
{ allow_meal == 2:
    // P7: Special fallback print (was silent).
    // P10: Nothing-left feedback when fallback misses
    ~ temp _s7 = b5_remove_one_special()
    { _s7 == 1:
        {""}**Lost a Special Item.**
    }
    { _s7 == 0:
        {""}**Nothing left to lose.**
    }
}
->->

=== function b5_lose_weapon_and_special() ===
// P10: 270 empty-Backpack fallback (Weapon+Special, Jakan-aware, prints)
{ lw_dead == 1:
    ~ return 0
}
~ temp lost = 0
~ temp _w = remove_one_weapon()
{ _w == 1:
    ~ lost = lost + 1
    {""}**Lost a Weapon.**
}
{ _w == 0 and b5_has_jakan == 1:
    ~ b5_has_jakan = 0
    ~ lost = lost + 1
    {""}**Lost a Weapon.**
}
~ temp _s = b5_remove_one_special()
{ _s == 1:
    ~ lost = lost + 1
    {""}**Lost a Special Item.**
}
{ lost == 0:
    {""}**Nothing left to lose.**
}
~ return lost

=== offer_b5_lose_n(n, allow_meal) ===
{ lw_dead == 1:
    ->->
}
{ n <= 0:
    ->->
}
~ temp left = n
- (loop)
{ left <= 0:
    ->->
}
-> b5_choose_loss(allow_meal) ->
~ left = left - 1
-> loop

// ---------- Book05 P4: character creation (New pick-5 discs + up-to-4 kit + Veteran 6/7/8/9) ----------
// P10: I4 fix (was pick-5/7 ambiguous; New is 5 discs + up-to-4 kit, Veteran 6/7/8/9 discs)
// B4-superset, rules-only. Engine untouched (learn caps at 7, 8th/9th via b5_undo8/9).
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

=== function can_undo9(page) ===
// P10: W3 in-9th-undo-8th (vet_disc9 holds 8 before 9th pick; Undo removes 8th via b5_undo8)
{ LIST_COUNT(disciplines) != 8:
    ~ return 0
}
~ return 1

VAR b5_undo8 = ()
VAR b5_undo9 = ()
VAR b5_vet_laumspur_intent = 0

=== new_character ===
-> choose_path ->
->->

// Book05 P4: choose_path (New vs Veteran Books1-4).
=== choose_path ===
{"\""}**New hero or Veteran hero from Books 1-4?**
+ [New hero] **New hero** ->
    ~ veteran_mode = 0
    -> new_character_new ->
    ->->
+ [Veteran hero] **Veteran hero** ->
    ~ veteran_mode = 1
    -> veteran_character ->
    ->->

// Book05 P4: veteran_character (manual carryover; 6/7/8/9 discs, steppers, toggles).
// Ranges: CS 10-19, END base 20-29, Gold 0-50, Meals pack-aware. Weapons up to 2.
// END stepper is base, gear auto-adds (B3 P13). No Seal (0-gate); Pendant kept.
// Weapons Take/Drop paged 4+4 + Done + Back. 8th/9th disc rules-only via b5_undo8/9.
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
~ b5_undo8 = ()
~ b5_undo9 = ()
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b5_one_arm = 0
~ b5_mb4 = 0
~ b5_fought_elix = 0
~ b5_ignore2 = 0
~ b5_evade_target = 0
~ b5_entry_end = 0
~ b5_has_mace = 0
~ b5_has_onyx = 0
~ b5_tincture_n = 0
~ b5_lost_sword = 0
~ b5_confiscated = 0
~ b5_st_weapons = ()
~ b5_st_pack = ()
~ b5_st_special = ()
~ b5_st_meals = 0
~ b5_st_gold = 0
~ b5_st_backpack = 0
~ b5_st_laumspur = 0
~ b5_st_healing = 0
~ b5_st_laumspur_potion = 0
~ b5_st_red = 0
~ b5_st_onyx = 0
~ b5_st_mace = 0
~ b5_st_copper = 0
~ b5_st_cube = 0
~ b5_st_sash = 0
~ b5_st_whistle = 0
~ b5_st_gaoler = 0
~ b5_st_herbpad = 0
~ b5_st_prism = 0
~ b5_st_canteen = 0
~ b5_st_towel = 0
~ b5_st_pipe = 0
~ b5_st_dart = 0
~ b5_st_arrow = 0
~ b5_st_oede = 0
~ b5_st_larnuma = 0
~ b5_st_rendalim = 0
~ b5_st_tincture = 0
~ b5_st_gallow = 0
~ b5_st_calacena = 0
~ b5_st_kourshah = 0
~ b5_st_comb = 0
~ b5_st_hourglass = 0
~ b5_st_jakan = 0
// P10: Alether + win_rounds resets
~ b5_st_alether = 0
~ b5_alether_n = 0
~ b5_win_rounds = 0
~ b5_larnuma_n = 0
~ b5_rendalim_n = 0
~ b5_oede_n = 0
~ b5_gallow_n = 0
~ b5_calacena_n = 0
~ b5_kourshah_n = 0
~ b5_has_comb = 0
~ b5_has_hourglass = 0
~ b5_has_copper = 0
~ b5_has_cube = 0
~ b5_has_whistle = 0
~ b5_has_sash = 0
~ b5_has_gaoler = 0
~ b5_has_herbpad = 0
~ b5_has_prism = 0
~ b5_has_canteen = 0
~ b5_has_towel = 0
~ b5_has_pipe = 0
~ b5_dart_n = 0
~ b5_has_arrow = 0
~ b5_has_jakan = 0
~ b5_ever_pendant = 0
~ b5_puzzle331_ok = 0
~ b5_knows67 = 0
~ b5_puzzle58_result = 0
~ b5_bleed = 0
~ b5_vet_laumspur_intent = 0
~ temp page = 0
~ temp ws_page = 0
~ temp w_page = 0
-> vet_cs
- (vet_cs)
{"\""}**Veteran: set COMBAT SKILL {lw_cs} (10-19, Shield auto +2 excluded).**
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
{"\""}**Veteran: set base ENDURANCE {lw_end_max} (20-29, gear auto-adds).**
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
{"\""}**Veteran: set Gold {gold} (0-50, include +10 pouch).**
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
// Book05 P4: dispatcher (Back from WS preserves 6/7/8/9).
{ LIST_COUNT(disciplines) >= 9:
    -> vet_disc9_review
}
{ LIST_COUNT(disciplines) >= 8:
    -> vet_disc8_review
}
{ LIST_COUNT(disciplines) >= 7:
    -> vet_disc7_review
}
{ LIST_COUNT(disciplines) >= 6:
    -> vet_disc_review
}
{"\""}**Choose 6 Kai Disciplines. ({6 - LIST_COUNT(disciplines)} left.) Picked: {disciplines}.**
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
// P10: Back to Gold (W1, at loop limit 8: 5 discs + More/First + Undo + Back)
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc_review)
{"\""}**Picked 6: {disciplines}.**
+ [Keep 6] **Keep 6** -> vet_ws
+ [Pick 7th] **Pick 7th** -> vet_disc7
+ [Undo last] **Undo last** -> undo_last_pick -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc7)
{ LIST_COUNT(disciplines) >= 9:
    -> vet_disc9_review
}
{ LIST_COUNT(disciplines) >= 8:
    -> vet_disc8_review
}
{ LIST_COUNT(disciplines) >= 7:
    -> vet_disc7_review
}
{"\""}**Choose 7th Kai Discipline. Picked: {disciplines}.**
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
{"\""}**Picked 7: {disciplines}.**
+ [Keep 7] **Keep 7** -> vet_ws
+ [Pick 8th] **Pick 8th** -> vet_disc8
+ [Undo 7th] **Undo 7th** -> undo_last_pick -> vet_disc_review
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc8)
{ LIST_COUNT(disciplines) >= 9:
    -> vet_disc9_review
}
{ LIST_COUNT(disciplines) >= 8:
    -> vet_disc8_review
}
{"\""}**Choose 8th Kai Discipline. Picked: {disciplines}.**
+ { page == 0 and not has_disc(Camouflage) } [Camouflage] **Camouflage** ->
    ~ b5_undo8 = Camouflage
    ~ disciplines += Camouflage
    -> vet_disc8
+ { page == 0 and not has_disc(Hunting) } [Hunting] **Hunting** ->
    ~ b5_undo8 = Hunting
    ~ disciplines += Hunting
    -> vet_disc8
+ { page == 0 and not has_disc(SixthSense) } [Sixth Sense] **Sixth Sense** ->
    ~ b5_undo8 = SixthSense
    ~ disciplines += SixthSense
    -> vet_disc8
+ { page == 0 and not has_disc(Tracking) } [Tracking] **Tracking** ->
    ~ b5_undo8 = Tracking
    ~ disciplines += Tracking
    -> vet_disc8
+ { page == 0 and not has_disc(Healing) } [Healing] **Healing** ->
    ~ b5_undo8 = Healing
    ~ disciplines += Healing
    -> vet_disc8
+ { page == 1 and not has_disc(Weaponskill) } [Weaponskill] **Weaponskill** ->
    ~ b5_undo8 = Weaponskill
    ~ disciplines += Weaponskill
    -> vet_disc8
+ { page == 1 and not has_disc(Mindshield) } [Mindshield] **Mindshield** ->
    ~ b5_undo8 = Mindshield
    ~ disciplines += Mindshield
    -> vet_disc8
+ { page == 1 and not has_disc(Mindblast) } [Mindblast] **Mindblast** ->
    ~ b5_undo8 = Mindblast
    ~ disciplines += Mindblast
    -> vet_disc8
+ { page == 1 and not has_disc(AnimalKinship) } [Animal Kinship] **Animal Kinship** ->
    ~ b5_undo8 = AnimalKinship
    ~ disciplines += AnimalKinship
    -> vet_disc8
+ { page == 1 and not has_disc(MindOverMatter) } [Mind Over Matter] **Mind Over Matter** ->
    ~ b5_undo8 = MindOverMatter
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
{"\""}**Picked 8: {disciplines}.**
+ [Keep 8] **Keep 8** -> vet_ws
+ [Pick 9th] **Pick 9th** -> vet_disc9
+ [Undo 8th] **Undo 8th** ->
    ~ disciplines -= b5_undo8
    ~ b5_undo8 = ()
    -> vet_disc7_review
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc9)
{ LIST_COUNT(disciplines) >= 9:
    -> vet_disc9_review
}
{"\""}**Choose 9th Kai Discipline. Picked: {disciplines}.**
+ { page == 0 and not has_disc(Camouflage) } [Camouflage] **Camouflage** ->
    ~ b5_undo9 = Camouflage
    ~ disciplines += Camouflage
    -> vet_disc9
+ { page == 0 and not has_disc(Hunting) } [Hunting] **Hunting** ->
    ~ b5_undo9 = Hunting
    ~ disciplines += Hunting
    -> vet_disc9
+ { page == 0 and not has_disc(SixthSense) } [Sixth Sense] **Sixth Sense** ->
    ~ b5_undo9 = SixthSense
    ~ disciplines += SixthSense
    -> vet_disc9
+ { page == 0 and not has_disc(Tracking) } [Tracking] **Tracking** ->
    ~ b5_undo9 = Tracking
    ~ disciplines += Tracking
    -> vet_disc9
+ { page == 0 and not has_disc(Healing) } [Healing] **Healing** ->
    ~ b5_undo9 = Healing
    ~ disciplines += Healing
    -> vet_disc9
+ { page == 1 and not has_disc(Weaponskill) } [Weaponskill] **Weaponskill** ->
    ~ b5_undo9 = Weaponskill
    ~ disciplines += Weaponskill
    -> vet_disc9
+ { page == 1 and not has_disc(Mindshield) } [Mindshield] **Mindshield** ->
    ~ b5_undo9 = Mindshield
    ~ disciplines += Mindshield
    -> vet_disc9
+ { page == 1 and not has_disc(Mindblast) } [Mindblast] **Mindblast** ->
    ~ b5_undo9 = Mindblast
    ~ disciplines += Mindblast
    -> vet_disc9
+ { page == 1 and not has_disc(AnimalKinship) } [Animal Kinship] **Animal Kinship** ->
    ~ b5_undo9 = AnimalKinship
    ~ disciplines += AnimalKinship
    -> vet_disc9
+ { page == 1 and not has_disc(MindOverMatter) } [Mind Over Matter] **Mind Over Matter** ->
    ~ b5_undo9 = MindOverMatter
    ~ disciplines += MindOverMatter
    -> vet_disc9
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> vet_disc9
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> vet_disc9
+ { can_undo9(page) == 1 } [Undo last] **Undo last** ->
    ~ disciplines -= b5_undo8
    ~ b5_undo8 = ()
    -> vet_disc8
+ [Back to 8] **Back to 8** -> vet_disc8_review
- (vet_disc9_review)
{"\""}**Picked 9: {disciplines}.**
+ [Keep 9] **Keep 9** -> vet_ws
+ [Undo 9th] **Undo 9th** ->
    ~ disciplines -= b5_undo9
    ~ b5_undo9 = ()
    -> vet_disc8_review
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_ws)
{ has_disc(Weaponskill):
    -> vet_ws_pick
}
{"\""}**No Weaponskill. Continue to weapons.**
+ [Continue] **Continue** -> vet_weapons
+ [Back to disciplines] **Back to disciplines** -> vet_disc
- (vet_ws_pick)
{"\""}**Choose your Weaponskill weapon:**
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
{"\""}**Veteran: carry up to 2 weapons. ({weapons}.)**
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
{ LIST_COUNT(weapons) == 0:
    {"\""}**Warning: no Weapons - empty hands fight at -4.**
}
-> vet_special_helmet
- (vet_special_helmet)
// P10: W4 END stacking intentional (base 20-29 + Helmet2 + Chainmail4 + Waistcoat2 = max 37)
{"\""}**Veteran: carry Helmet? (auto +2 END)**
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
{"\""}**Veteran: carry Chainmail? (auto +4 END)**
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
{"\""}**Veteran: carry Shield? (Book2 Armoury +2 CS)**
+ [Yes Shield] **Yes Shield** ->
    ~ special += Shield
    -> vet_special_sword
+ [No Shield] **No Shield** ->
    ~ special -= Shield
    -> vet_special_sword
+ [Back] **Back** -> vet_special_chain
- (vet_special_sword)
// Book05 P4: Sommerswerd carryover (+8 CS).
{"\""}**Veteran: carry Sommerswerd? (+8 CS)**
+ [Yes Sommerswerd] **Yes Sommerswerd** ->
    ~ special += Sommerswerd
    -> vet_special_fire
+ [No Sommerswerd] **No Sommerswerd** ->
    ~ special -= Sommerswerd
    -> vet_special_fire
+ [Back] **Back** -> vet_special_shield
- (vet_special_fire)
// Book05 P4: Firesphere carryover-only (never granted B5).
{"\""}**Veteran: carry Firesphere?**
+ [Yes Firesphere] **Yes Firesphere** ->
    ~ special += Firesphere
    -> vet_special_waistcoat
+ [No Firesphere] **No Firesphere** ->
    ~ special -= Firesphere
    -> vet_special_waistcoat
+ [Back] **Back** -> vet_special_sword
- (vet_special_waistcoat)
// Book05 P4: Waistcoat B3 carryover (auto +2 END, stacks Chainmail).
{"\""}**Veteran: carry Waistcoat? (Book3 issue, auto +2 END)**
+ [Yes Waistcoat] **Yes Waistcoat** ->
    { special ? Waistcoat == 0:
        ~ special += Waistcoat
        ~ lw_end_max = lw_end_max + 2
        ~ lw_end = lw_end + 2
        { lw_end > lw_end_max:
            ~ lw_end = lw_end_max
        }
    }
    -> vet_special_onyx
+ [No Waistcoat] **No Waistcoat** ->
    { special ? Waistcoat:
        ~ special -= Waistcoat
        ~ lw_end_max = lw_end_max - 2
        ~ lw_end = lw_end - 2
        { lw_end < 1:
            ~ lw_end = 1
        }
    }
    -> vet_special_onyx
+ [Back] **Back** -> vet_special_fire
- (vet_special_onyx)
// Book05 P4: Onyx Medallion Veteran-carryover only (no B5 pickup).
{"\""}**Veteran: carry Onyx Medallion? (Veteran-only)**
+ [Yes Onyx] **Yes Onyx** ->
    ~ b5_has_onyx = 1
    -> vet_special_blue
+ [No Onyx] **No Onyx** ->
    ~ b5_has_onyx = 0
    -> vet_special_blue
+ [Back] **Back** -> vet_special_waistcoat
- (vet_special_blue)
// Book05 P4: Blue Triangle carryover.
{"\""}**Veteran: carry Blue Triangle?**
+ [Yes Blue Triangle] **Yes Blue Triangle** ->
    ~ special += BlueTriangle
    -> vet_special_pendant
+ [No Blue Triangle] **No Blue Triangle** ->
    ~ special -= BlueTriangle
    -> vet_special_pendant
+ [Back] **Back** -> vet_special_onyx
- (vet_special_pendant)
// Book05 P4: Crystal Star Pendant import (held + ever-flag; No clears both).
{"\""}**Veteran: carry Crystal Star Pendant?**
+ [Yes Pendant] **Yes Pendant** ->
    ~ special += Pendant
    ~ b5_ever_pendant = 1
    -> vet_special_laumspur
+ [No Pendant] **No Pendant** ->
    ~ special -= Pendant
    ~ b5_ever_pendant = 0
    -> vet_special_laumspur
+ [Back] **Back** -> vet_special_blue
- (vet_special_laumspur)
// Book05 P4: Laumspur Potion 1 dose +4 (Backpack, before Backpack toggle).
{"\""}**Veteran: carry Laumspur Potion? (1 dose +4)**
+ [Yes Laumspur] **Yes Laumspur** ->
    ~ b5_vet_laumspur_intent = 1
    ~ pack -= LaumspurPotion
    ~ laumspur_potion = 0
    ~ add_laumspur_potion(1)
    // P4: silent-fail guard (add fails with No Backpack; auto-restores on Yes Backpack).
    { has_backpack == 0:
        {"\""}**No Backpack yet: pick Yes Backpack next to auto-carry Laumspur.**
    }
    -> vet_pack
+ [No Laumspur] **No Laumspur** ->
    ~ b5_vet_laumspur_intent = 0
    ~ pack -= LaumspurPotion
    ~ laumspur_potion = 0
    -> vet_pack
+ [Back] **Back** -> vet_special_pendant
- (vet_pack)
{"\""}**Veteran: carry Backpack?**
+ [Yes Backpack] **Yes Backpack** ->
    ~ has_backpack = 1
    // P4: restore Yes-intent lost in No-Backpack Back-loop (add failed with has_backpack==0).
    { b5_vet_laumspur_intent == 1 and laumspur_potion == 0:
        ~ add_laumspur_potion(1)
        {"\""}**Laumspur Potion restored (1 dose).**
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
    ~ b5_tincture_n = 0
    ~ b5_larnuma_n = 0
    ~ b5_rendalim_n = 0
    ~ b5_oede_n = 0
    ~ b5_gallow_n = 0
    ~ b5_calacena_n = 0
    ~ b5_kourshah_n = 0
    ~ b5_has_comb = 0
    ~ b5_has_hourglass = 0
    ~ b5_has_prism = 0
    ~ b5_has_canteen = 0
    ~ b5_has_towel = 0
    ~ b5_has_pipe = 0
    ~ b5_dart_n = 0
    ~ b5_has_arrow = 0
    ~ b5_has_copper = 0
    ~ b5_has_cube = 0
    ~ b5_has_sash = 0
    ~ b5_has_whistle = 0
    ~ b5_has_gaoler = 0
    ~ b5_has_herbpad = 0
    -> vet_meals
+ [Back] **Back** -> vet_special_laumspur
- (vet_meals)
{ has_backpack == 0:
    -> vet_meals_nopack
}
{ pack_used() > 8:
    ~ meals = meals - (pack_used() - 8)
}
// P6: clamp negative meals (pack-overflow correction can undershoot).
{ meals < 0:
    ~ meals = 0
}
~ temp pack_now_vet = pack_used()
~ temp max_meals_vet = 8 - (pack_now_vet - meals)
{"\""}**Veteran: set Meals {meals} (0-{max_meals_vet}, Pack {pack_now_vet}/8).**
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
// P4: No-backpack escape (B4 parity, no one-way trap).
~ meals = 0
{"\""}**No Backpack: Meals 0.**
+ [Continue] **Continue** -> vet_review
+ [Back] **Back** -> vet_pack
- (vet_review)
{"\""}**Veteran hero ready. Disciplines: {disciplines}. WS {ws_weapon}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}. Weapons {weapons}. Meals {meals}/8, Pack {pack}, Special {special}. Backpack {has_backpack}. Onyx {b5_has_onyx}, EverPendant {b5_ever_pendant}.**
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ lw_end = lw_end_max
~ special += Map
~ special -= Seal
{"\""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}.**
{"\""}**Disciplines: {disciplines}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
->->

=== new_character_new ===
// Book05 P4: full reset for restart/re-entry.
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
~ b5_undo8 = ()
~ b5_undo9 = ()
~ veteran_mode = 0
// P4: clear cross-path Vet gear (Vet bonuses stale corrupt New stats via finish_kit revert).
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b5_one_arm = 0
~ b5_mb4 = 0
~ b5_fought_elix = 0
~ b5_ignore2 = 0
~ b5_evade_target = 0
~ b5_entry_end = 0
~ b5_has_mace = 0
~ b5_has_onyx = 0
~ b5_tincture_n = 0
~ b5_lost_sword = 0
~ b5_confiscated = 0
~ b5_st_weapons = ()
~ b5_st_pack = ()
~ b5_st_special = ()
~ b5_st_meals = 0
~ b5_st_gold = 0
~ b5_st_backpack = 0
~ b5_st_laumspur = 0
~ b5_st_healing = 0
~ b5_st_laumspur_potion = 0
~ b5_st_red = 0
~ b5_st_onyx = 0
~ b5_st_mace = 0
~ b5_st_copper = 0
~ b5_st_cube = 0
~ b5_st_sash = 0
~ b5_st_whistle = 0
~ b5_st_gaoler = 0
~ b5_st_herbpad = 0
~ b5_st_prism = 0
~ b5_st_canteen = 0
~ b5_st_towel = 0
~ b5_st_pipe = 0
~ b5_st_dart = 0
~ b5_st_arrow = 0
~ b5_st_oede = 0
~ b5_st_larnuma = 0
~ b5_st_rendalim = 0
~ b5_st_tincture = 0
~ b5_st_gallow = 0
~ b5_st_calacena = 0
~ b5_st_kourshah = 0
~ b5_st_comb = 0
~ b5_st_hourglass = 0
~ b5_st_jakan = 0
// P10: Alether + win_rounds resets
~ b5_st_alether = 0
~ b5_alether_n = 0
~ b5_win_rounds = 0
~ b5_larnuma_n = 0
~ b5_rendalim_n = 0
~ b5_oede_n = 0
~ b5_gallow_n = 0
~ b5_calacena_n = 0
~ b5_kourshah_n = 0
~ b5_has_comb = 0
~ b5_has_hourglass = 0
~ b5_has_copper = 0
~ b5_has_cube = 0
~ b5_has_whistle = 0
~ b5_has_sash = 0
~ b5_has_gaoler = 0
~ b5_has_herbpad = 0
~ b5_has_prism = 0
~ b5_has_canteen = 0
~ b5_has_towel = 0
~ b5_has_pipe = 0
~ b5_dart_n = 0
~ b5_has_arrow = 0
~ b5_has_jakan = 0
~ b5_ever_pendant = 0
~ b5_puzzle331_ok = 0
~ b5_knows67 = 0
~ b5_puzzle58_result = 0
~ b5_bleed = 0
~ b5_vet_laumspur_intent = 0
~ temp page = 0
~ temp ws_page = 0
~ temp kit_page = 0
~ temp kit_picks = 0
-> stats_stage
- (stats_stage)
{"\""}**Your COMBAT SKILL is {lw_cs}. Your ENDURANCE is {lw_end_max}. Your Belt Pouch holds {gold} Gold Crowns.**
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
{"\""}**Choose 5 Kai Disciplines. ({5 - LIST_COUNT(disciplines)} left.) Picked: {disciplines}.**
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
{"\""}**Picked 5: {disciplines}.**
+ [Keep disciplines] **Keep disciplines** -> kit
+ [Undo last] **Undo last** -> undo_last_pick -> pick
// P10: Back to stats (W2)
+ [Back to stats] **Back to stats** -> stats_stage
- (kit)
{ has_disc(Weaponskill):
    -> ws_pick
}
-> finish_kit
- (ws_pick)
{"\""}**Choose your Weaponskill weapon:**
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
// Book05 P4: baseline (Backpack+Map free, Meals 0, Gold RNT+10 already).
// Chainmail/Helmet/Waistcoat revert (B3/B4 pattern, Back-loop leak fix).
{ special ? Chainmail:
    ~ lw_end_max = lw_end_max - 4
    ~ lw_end = lw_end - 4
    { lw_end < 1:
        ~ lw_end = 1
    }
}
{ special ? Helmet:
    ~ lw_end_max = lw_end_max - 2
    ~ lw_end = lw_end - 2
    { lw_end < 1:
        ~ lw_end = 1
    }
}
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
~ special -= Pendant
~ special -= Seal
~ has_backpack = 1
~ laumspur = 0
~ potion_active = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b5_one_arm = 0
~ b5_mb4 = 0
~ b5_fought_elix = 0
~ b5_ignore2 = 0
~ b5_evade_target = 0
~ b5_entry_end = 0
~ b5_has_mace = 0
~ b5_has_onyx = 0
~ b5_tincture_n = 0
~ b5_lost_sword = 0
~ b5_confiscated = 0
~ b5_st_weapons = ()
~ b5_st_pack = ()
~ b5_st_special = ()
~ b5_st_meals = 0
~ b5_st_gold = 0
~ b5_st_backpack = 0
~ b5_st_laumspur = 0
~ b5_st_healing = 0
~ b5_st_laumspur_potion = 0
~ b5_st_red = 0
~ b5_st_onyx = 0
~ b5_st_mace = 0
~ b5_st_copper = 0
~ b5_st_cube = 0
~ b5_st_sash = 0
~ b5_st_whistle = 0
~ b5_st_gaoler = 0
~ b5_st_herbpad = 0
~ b5_st_prism = 0
~ b5_st_canteen = 0
~ b5_st_towel = 0
~ b5_st_pipe = 0
~ b5_st_dart = 0
~ b5_st_arrow = 0
~ b5_st_oede = 0
~ b5_st_larnuma = 0
~ b5_st_rendalim = 0
~ b5_st_tincture = 0
~ b5_st_gallow = 0
~ b5_st_calacena = 0
~ b5_st_kourshah = 0
~ b5_st_comb = 0
~ b5_st_hourglass = 0
~ b5_st_jakan = 0
// P10: Alether + win_rounds resets
~ b5_st_alether = 0
~ b5_alether_n = 0
~ b5_win_rounds = 0
~ b5_larnuma_n = 0
~ b5_rendalim_n = 0
~ b5_oede_n = 0
~ b5_gallow_n = 0
~ b5_calacena_n = 0
~ b5_kourshah_n = 0
~ b5_has_comb = 0
~ b5_has_hourglass = 0
~ b5_has_copper = 0
~ b5_has_cube = 0
~ b5_has_whistle = 0
~ b5_has_sash = 0
~ b5_has_gaoler = 0
~ b5_has_herbpad = 0
~ b5_has_prism = 0
~ b5_has_canteen = 0
~ b5_has_towel = 0
~ b5_has_pipe = 0
~ b5_dart_n = 0
~ b5_has_arrow = 0
~ b5_has_jakan = 0
~ b5_ever_pendant = 0
~ b5_undo8 = ()
~ b5_undo9 = ()
~ b5_vet_laumspur_intent = 0
~ b5_puzzle331_ok = 0
~ b5_knows67 = 0
~ b5_puzzle58_result = 0
~ b5_bleed = 0
~ kit_picks = 0
~ kit_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 4:
    -> armoury_done
}
// Book05 P4: outfitting pick up to 4 of 7 (Rations count 1 pick).
{"\""}**Outfitting: take up to 4 ({4 - kit_picks} left). Weapons {weapons}. Meals {meals}. Pack {pack}. Special {special}.**
+ { kit_page == 0 and not (weapons ? Dagger) and LIST_COUNT(weapons) < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and laumspur_potion == 0 and pack_used() + 1 <= 8 } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->
    ~ add_laumspur_potion(1)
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
+ { kit_page == 1 and meals == 0 and pack_used() + 2 <= 8 } [2 Special Rations] **2 Special Rations** ->
    ~ add_meals(2)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Mace) and LIST_COUNT(weapons) < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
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
    {"\""}**Warning: no Weapons - empty hands fight at -4.**
}
{"\""}**Outfitting done. You keep a Backpack and a Map.**
{"\""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}.**
{"\""}**Disciplines: {disciplines}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
// P7: full-kit Back restarts outfitting (pick UI bounces when 4/4, no drop UI).
+ [Keep hero] **Keep hero** ->->
+ {kit_picks < 4} [Back to outfitting] **Back to outfitting** -> armoury_pick
+ {kit_picks >= 4} [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new
