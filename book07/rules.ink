// rules.ink - Book 07 per-book extensions + character-creation wizard(s).
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// P1: real combat (B6 port: combat/capped/surprise/temp/win_branch/rnt_trap) + b7_effective_cs (Weaponmastery+3/Psi/circles/Shield gates) + Bow RNT helper + Hunt/Nexus hooks + Resistance/venom/surprise/timed/Adgana. No P2 bulk (gold/item/nav/meal/shops) port.
// P0 pack_used/add_pack kept (single-slot, P2 multi-VAR). P4: New/Veteran wizards (New 3/Superior + kit 5/10, Veteran 4/Primate + WM4, WM strict, circles max, Bow strict).

// P0: Magnakai disciplines (Kai-10 mastered, engine Disciplines untouched).
LIST Magnakai = Weaponmastery, AnimalControl, Curing, Invisibility, Huntmastery, Pathsmanship, PsiSurge, PsiScreen, Nexus, Divination
VAR magnakai = ()
=== function b7_has_disc(d) ===
~ return magnakai ? d

// ---------- Book07 P4: Weaponmastery mastered + wizard state ----------
// B7WM mastered list (New Superior picks 3, Veteran Primate picks 4; +1 per Magnakai book). WMSword covers BoneSword + Sommerswerd.
// WMBow gates RNT +3 strict (replaces P1 assume-Bow).
LIST B7WM = WMAxe, WMSword, WMDagger, WMMace, WMQuarterstaff, WMSpear, WMWarhammer, WMBroadsword, WMBow
VAR b7_wm = ()
VAR b7_undo1 = ()
VAR b7_undo2 = ()
VAR b7_undo3 = ()
VAR b7_undo4 = ()
VAR b7_wm_undo1 = ()
VAR b7_wm_undo2 = ()
VAR b7_wm_undo3 = ()
VAR b7_wm_undo4 = ()
VAR b7_circle_applied = 0
VAR b7_safekept = 0
VAR b7_vet_carried = 0
VAR b7_vet_pouch = -1

// ---------- Book07 P1: state ----------
VAR b7_has_bow = 0
VAR b7_arrows = 0
VAR b7_psi_immune = 0
VAR b7_no_shield = 0
VAR b7_no_sword = 0
VAR b7_force_unarmed = 0
VAR b7_no_2h = 0
VAR b7_venom_mult = 0
VAR b7_round_drain = 0
VAR b7_double_enemy = 0
VAR b7_evade_max = 0
VAR b7_win_rounds = 0
VAR b7_adgana_doses = 0
VAR b7_adgana_active = 0
VAR b7_mace_bonus = 0 // P7: Jewelled Mace whole-combat +5 (27, B5-253 footnote)
VAR b7_adgana_used = 0
VAR b7_adgana_addicted = 0 // P13: loud flag (Issue #3 follow-up, presentation-only)
VAR b7_adgana_save = -1 // P13: last addiction roll (presentation-only)
VAR b7_has_blanket = 0
VAR b7_has_robe = 0
VAR b7_has_towel = 0

// ---------- Book07 P1: Lore-circles ----------
// Fire WM+Hunt +1/+2; Light Animal+Curing +0/+3; Solaris Invis+Hunt+Path +1/+3; Spirit Psi+Psi+Nexus+Div +3/+3.
=== function b7_circle_cs() ===
~ temp n = 0
{ b7_has_disc(Weaponmastery) and b7_has_disc(Huntmastery):
    ~ n = n + 1
}
{ b7_has_disc(Invisibility) and b7_has_disc(Huntmastery) and b7_has_disc(Pathsmanship):
    ~ n = n + 1
}
{ b7_has_disc(PsiSurge) and b7_has_disc(PsiScreen) and b7_has_disc(Nexus) and b7_has_disc(Divination):
    ~ n = n + 3
}
~ return n

=== function b7_circle_end() ===
~ temp n = 0
{ b7_has_disc(Weaponmastery) and b7_has_disc(Huntmastery):
    ~ n = n + 2
}
{ b7_has_disc(AnimalControl) and b7_has_disc(Curing):
    ~ n = n + 3
}
{ b7_has_disc(Invisibility) and b7_has_disc(Huntmastery) and b7_has_disc(Pathsmanship):
    ~ n = n + 3
}
{ b7_has_disc(PsiSurge) and b7_has_disc(PsiScreen) and b7_has_disc(Nexus) and b7_has_disc(Divination):
    ~ n = n + 3
}
~ return n

=== function b7_apply_circle_end() ===
// P4: idempotent via b7_circle_applied (revert before re-apply on Back loops). Raises max (lorecrcl additions to basic).
{ b7_circle_applied != 0:
    ~ return 0
}
~ temp b = b7_circle_end()
{ b > 0:
    ~ lw_end_max = lw_end_max + b
    ~ lw_end = lw_end + b
    ~ b7_circle_applied = b
}
~ return b

=== function b7_revert_circle_end() ===
// P4: revert circles END (Back-loop hygiene, finish_kit/vet_disc entry + review idempotent).
{ b7_circle_applied == 0:
    ~ return 0
}
~ lw_end_max = lw_end_max - b7_circle_applied
~ lw_end = lw_end - b7_circle_applied
{ lw_end < 1:
    ~ lw_end = 1
}
~ b7_circle_applied = 0
~ return 1

// ---------- Book07 P1: Weaponmastery +3 (P4 strict) ----------
// P4: mastered strict (replaces P1 assume-any). Melee +3 iff held weapon matches b7_wm (Sword covers Bone/Sommerswerd; Bow alone still -4 toolkit).
=== function b7_has_1h() ===
{ has_sommerswerd() == 1:
    ~ return 1
}
{ weapons ? Axe or weapons ? Sword or weapons ? Dagger or weapons ? Mace or weapons ? Warhammer or weapons ? BoneSword:
    ~ return 1
}
~ return 0

=== function b7_wm_has_bow() ===
{ b7_wm ? WMBow:
    ~ return 1
}
~ return 0

=== function b7_wm_has_melee() ===
// P4: mastered melee held? Sword covers BoneSword/Sommerswerd. Sword wielded blocks non-Sword WM (one-weapon, B2 precedent).
{ has_sommerswerd() == 1 and b7_no_sword == 0:
    { b7_wm ? WMSword or b7_wm ? WMBroadsword:
        ~ return 1
    }
    ~ return 0
}
{ b7_wm ? WMAxe and weapons ? Axe:
    ~ return 1
}
{ b7_wm ? WMSword and weapons ? Sword:
    ~ return 1
}
{ b7_wm ? WMSword and weapons ? BoneSword:
    ~ return 1
}
{ b7_wm ? WMDagger and weapons ? Dagger:
    ~ return 1
}
{ b7_wm ? WMMace and weapons ? Mace:
    ~ return 1
}
{ b7_wm ? WMQuarterstaff and weapons ? Quarterstaff:
    ~ return 1
}
{ b7_wm ? WMSpear and weapons ? Spear:
    ~ return 1
}
{ b7_wm ? WMWarhammer and weapons ? Warhammer:
    ~ return 1
}
{ b7_wm ? WMBroadsword and weapons ? Broadsword:
    ~ return 1
}
{ (b7_wm ? WMSword or b7_wm ? WMBroadsword) and has_sommerswerd() == 1 and b7_no_sword == 0:
    ~ return 1
}
~ return 0

=== function b7_bonus_weaponmastery() ===
{ b7_has_disc(Weaponmastery) == 0:
    ~ return 0
}
{ b7_force_unarmed == 1:
    ~ return 0
}
{ b7_no_2h == 1 and b7_has_1h() == 0:
    ~ return 0
}
{ b7_wm_has_melee() == 1:
    ~ return 3
}
~ return 0

// ---------- Book07 P1: Psi-surge / Mindblast ----------
// PsiSurge discipline gives Psi-surge +4/-2END per round (needs END>6, not immune) exclusive with Mindblast +2 free (needs not immune). Per-enemy immune via immune_mb (Mindblast) + b7_psi_immune (Psi-surge caller flag).
=== function b7_bonus_psi(immune_mb) ===
{ b7_has_disc(PsiSurge) == 0:
    ~ return 0
}
{ immune_mb == 1 and b7_psi_immune == 1:
    ~ return 0
}
{ immune_mb == 1 and b7_psi_immune == 0:
    { lw_end > 6:
        ~ return 4
    }
    ~ return 0
}
{ immune_mb == 0 and b7_psi_immune == 1:
    ~ return 2
}
{ immune_mb == 0 and b7_psi_immune == 0:
    { lw_end > 6:
        ~ return 4
    }
    ~ return 2
}
~ return 0

=== function b7_psi_active(immune_mb) ===
{ b7_bonus_psi(immune_mb) == 4:
    ~ return 1
}
~ return 0

// ---------- Book07 P1: Adgana ----------
// 129 dose: +6 first combat used, +3 later combats (single B7 dose, later is future-book). Addiction RNT 0-1 -> permanent -4 basic END after a won combat.
=== function b7_bonus_adgana() ===
{ b7_adgana_active == 1 and b7_adgana_used == 0:
    ~ return 6
}
{ b7_adgana_active == 1:
    ~ return 3
}
~ return 0

=== function b7_adgana_check() ===
{ b7_adgana_active == 0:
    ~ b7_adgana_addicted = 0 // P13: clear stale loud flag
    ~ b7_adgana_save = -1 // P13: clear stale roll
    ~ return 0
}
~ b7_adgana_active = 0
~ b7_adgana_used = b7_adgana_used + 1
~ temp save = roll_rnt()
~ b7_adgana_save = save // P13: expose roll for loud feedback
~ b7_adgana_addicted = 0 // P13: reset loud flag
{ save <= 1:
    ~ b7_adgana_addicted = 1 // P13: flag for loud feedback
    ~ lw_end_max = lw_end_max - 4
    { lw_end_max < 1:
        ~ lw_end_max = 1
    }
    ~ lw_end = lw_end - 4
    { lw_end < 1:
        ~ lw_end = 1
    }
}
~ return 1

// ---------- Book07 P1: effective CS ----------
// Base toolkit effective_cs (Kai inert B7: disciplines empty; Shield/Sword/Unarmed live) + Magnakai Weaponmastery+3 + Psi/Mindblast + Circles + Adgana, minus per-combat suppressions.
=== function b7_effective_cs(immune_mb) ===
~ temp cs = effective_cs(immune_mb)
{ b7_no_shield == 1 and special ? Shield:
    ~ cs = cs - 2
}
{ b7_no_sword == 1 and has_sommerswerd() == 1 and suppress_unarmed == 0:
    ~ cs = cs - 8
}
{ b7_force_unarmed == 1:
    { has_sommerswerd() == 1 and b7_no_sword == 0 and suppress_unarmed == 0:
        ~ cs = cs - 8
    }
    { LIST_COUNT(weapons) > 0 or has_sommerswerd() == 1:
        ~ cs = cs - 4
    }
}
{ b7_no_2h == 1 and b7_has_1h() == 0:
    { LIST_COUNT(weapons) > 0:
        ~ cs = cs - 4
    }
}
~ cs = cs + b7_bonus_weaponmastery()
~ cs = cs + b7_bonus_psi(immune_mb)
~ cs = cs + b7_circle_cs()
~ cs = cs + b7_bonus_adgana()
// P7: Jewelled Mace whole-combat bonus (27 only, 0 elsewhere)
{ b7_mace_bonus > 0:
    ~ cs = cs + b7_mace_bonus
}
~ return cs

// ---------- Book07 P1: Bow / ammo (P4 strict) ----------
// Bow RNT bonus: Weaponmastery Bow +3 strict (P4 mastered: WM + WMBow + bow held). No Silver Bow in B7.
=== function b7_bow_held() ===
{ b7_has_bow == 1:
    ~ return 1
}
~ return 0

=== function b7_bow_bonus() ===
~ temp b = 0
{ b7_has_disc(Weaponmastery) and b7_wm ? WMBow and b7_bow_held() == 1:
    ~ b = b + 3
}
~ return b

// Ammo strict (P4): erase 1 if held, else 0 (Quiver 6 via wizard/kit; sections ignore return, fuzz-safe).
=== function b7_use_arrow() ===
{ b7_arrows > 0:
    ~ b7_arrows = b7_arrows - 1
    ~ return 1
}
~ return 0

// ---------- Book07 P1: Huntmastery / Nexus / rank hooks ----------
=== function b7_hunt_negates() ===
{ b7_has_disc(Huntmastery):
    ~ return 1
}
~ return 0

=== function b7_nexus_protects() ===
{ b7_has_disc(Nexus):
    ~ return 1
}
~ return 0

=== function b7_is_primate() ===
// Primate = 4th Magnakai rank (post-B6 veteran, 4+ discs). P4: wizards enable (New 3 Superior, Veteran 4 Primate).
{ LIST_COUNT(magnakai) >= 4:
    ~ return 1
}
~ return 0

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// Book07 P1: B6 port + B7 deltas (combat; Psi cost, venom x2/x3, round drain, ally/psi double, evade-max, Shield/Sword/2H/unarmed gates, Adgana).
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
~ temp psi_now = 0
~ temp psi_loss = 0
~ temp drain_loss = 0
~ combat_result = ""
// B7 P1: Adgana pre-combat offer (129 dose; +6 first / +3 later; addiction check on win).
{ b7_adgana_doses <= 0 or b7_adgana_active == 1:
    -> loop
}
+ [Take Adgana] **Take Adgana** ->
    ~ b7_adgana_doses = b7_adgana_doses - 1
    ~ b7_adgana_active = 1
    -> loop
+ [Begin combat] **Begin combat** -> loop
- (loop)
~ round = round + 1
~ ratio = b7_effective_cs(immune_mb) - ecs
~ psi_now = b7_psi_active(immune_mb)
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
{ b7_double_enemy == 1 and eloss < 999 and eloss > 0:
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
// B7 P1: venom/corrode multiply LW loss (caller sets mult 2/3 when gate disc absent).
{ b7_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b7_venom_mult
}
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
~ psi_loss = 0
~ drain_loss = 0
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
    ~ check_death()
}
{ b7_round_drain > 0 and lw_dead == 0:
    ~ drain_loss = b7_round_drain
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
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 1 and drain_loss > 0:
    {""}**Drain -{drain_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b7_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0 and drain_loss > 0:
    {""}**Drain -{drain_loss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ b7_adgana_check()
    // P13: loud addiction feedback (Issue #3 follow-up, presentation-only)
    { b7_adgana_addicted == 1:
        {""}**Adgana addiction (roll {b7_adgana_save}): -4 END. (END: {lw_end})**
    }
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b7_psi_immune = 0
    ~ b7_no_shield = 0
    ~ b7_no_sword = 0
    ~ b7_round_drain = 0
    ~ b7_evade_max = 0
    ~ b7_force_unarmed = 0
    ~ b7_no_2h = 0
    ~ b7_venom_mult = 0
    ~ b7_double_enemy = 0
    ~ b7_adgana_active = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b7_psi_immune = 0
    ~ b7_no_shield = 0
    ~ b7_no_sword = 0
    ~ b7_round_drain = 0
    ~ b7_evade_max = 0
    ~ b7_force_unarmed = 0
    ~ b7_no_2h = 0
    ~ b7_venom_mult = 0
    ~ b7_double_enemy = 0
    ~ b7_adgana_active = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds and (b7_evade_max == 0 or round <= b7_evade_max):
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds and (b7_evade_max == 0 or round <= b7_evade_max) } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b7_psi_immune = 0
    ~ b7_no_shield = 0
    ~ b7_no_sword = 0
    ~ b7_round_drain = 0
    ~ b7_evade_max = 0
    ~ b7_force_unarmed = 0
    ~ b7_no_2h = 0
    ~ b7_venom_mult = 0
    ~ b7_double_enemy = 0
    ~ b7_adgana_check() // P7: addiction on evaded (129 resolved-combat)
    // P13: loud addiction feedback (Issue #3 follow-up, presentation-only)
    { b7_adgana_addicted == 1:
        {""}**Adgana addiction (roll {b7_adgana_save}): -4 END. (END: {lw_end})**
    }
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
// Book07 P1: B6 port + B7 deltas (capped win-within-N vs timeout; same per-round set).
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
~ temp psi_now = 0
~ temp psi_loss = 0
~ temp drain_loss = 0
~ combat_result = ""
// B7 P1: Adgana pre-combat offer (129 dose; +6 first / +3 later; addiction check on win).
{ b7_adgana_doses <= 0 or b7_adgana_active == 1:
    -> loop
}
+ [Take Adgana] **Take Adgana** ->
    ~ b7_adgana_doses = b7_adgana_doses - 1
    ~ b7_adgana_active = 1
    -> loop
+ [Begin combat] **Begin combat** -> loop
- (loop)
~ round = round + 1
~ ratio = b7_effective_cs(immune_mb) - ecs
~ psi_now = b7_psi_active(immune_mb)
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
{ b7_double_enemy == 1 and eloss < 999 and eloss > 0:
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
// B7 P1: venom/corrode multiply LW loss (caller sets mult 2/3 when gate disc absent).
{ b7_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b7_venom_mult
}
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
~ psi_loss = 0
~ drain_loss = 0
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
    ~ check_death()
}
{ b7_round_drain > 0 and lw_dead == 0:
    ~ drain_loss = b7_round_drain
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
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 1 and drain_loss > 0:
    {""}**Drain -{drain_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b7_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0 and drain_loss > 0:
    {""}**Drain -{drain_loss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ b7_adgana_check()
    // P13: loud addiction feedback (Issue #3 follow-up, presentation-only)
    { b7_adgana_addicted == 1:
        {""}**Adgana addiction (roll {b7_adgana_save}): -4 END. (END: {lw_end})**
    }
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b7_psi_immune = 0
    ~ b7_no_shield = 0
    ~ b7_no_sword = 0
    ~ b7_round_drain = 0
    ~ b7_evade_max = 0
    ~ b7_force_unarmed = 0
    ~ b7_no_2h = 0
    ~ b7_venom_mult = 0
    ~ b7_double_enemy = 0
    ~ b7_adgana_active = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b7_psi_immune = 0
    ~ b7_no_shield = 0
    ~ b7_no_sword = 0
    ~ b7_round_drain = 0
    ~ b7_evade_max = 0
    ~ b7_force_unarmed = 0
    ~ b7_no_2h = 0
    ~ b7_venom_mult = 0
    ~ b7_double_enemy = 0
    ~ b7_adgana_active = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds and (b7_evade_max == 0 or round <= b7_evade_max):
    ~ auto = 0
}
{ auto == 1 and round >= max_rounds:
    {""}**Still fighting after {max_rounds} rounds.**
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b7_psi_immune = 0
    ~ b7_no_shield = 0
    ~ b7_no_sword = 0
    ~ b7_round_drain = 0
    ~ b7_evade_max = 0
    ~ b7_force_unarmed = 0
    ~ b7_no_2h = 0
    ~ b7_venom_mult = 0
    ~ b7_double_enemy = 0
    ~ b7_adgana_check() // P7: addiction on timeout (129 resolved-combat)
    // P13: loud addiction feedback (Issue #3 follow-up, presentation-only)
    { b7_adgana_addicted == 1:
        {""}**Adgana addiction (roll {b7_adgana_save}): -4 END. (END: {lw_end})**
    }
    ~ combat_result = "timeout"
    ->->
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds and (b7_evade_max == 0 or round <= b7_evade_max) } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b7_psi_immune = 0
    ~ b7_no_shield = 0
    ~ b7_no_sword = 0
    ~ b7_round_drain = 0
    ~ b7_evade_max = 0
    ~ b7_force_unarmed = 0
    ~ b7_no_2h = 0
    ~ b7_venom_mult = 0
    ~ b7_double_enemy = 0
    ~ b7_adgana_check() // P7: addiction on evaded (129 resolved-combat)
    // P13: loud addiction feedback (Issue #3 follow-up, presentation-only)
    { b7_adgana_addicted == 1:
        {""}**Adgana addiction (roll {b7_adgana_save}): -4 END. (END: {lw_end})**
    }
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ clear_potion()
    ~ clear_alether()
        ~ suppress_unarmed = 0
        ~ double_eloss = 0
        ~ b7_psi_immune = 0
    ~ b7_no_shield = 0
    ~ b7_no_sword = 0
    ~ b7_round_drain = 0
    ~ b7_evade_max = 0 // P8: hygiene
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
// Book07 P1: B6 port + B7 deltas (surprise free rounds; same per-round set).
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
~ temp psi_now = 0
~ temp psi_loss = 0
~ temp drain_loss = 0
~ combat_result = ""
// B7 P1: Adgana pre-combat offer (129 dose; +6 first / +3 later; addiction check on win).
{ b7_adgana_doses <= 0 or b7_adgana_active == 1:
    -> loop
}
+ [Take Adgana] **Take Adgana** ->
    ~ b7_adgana_doses = b7_adgana_doses - 1
    ~ b7_adgana_active = 1
    -> loop
+ [Begin combat] **Begin combat** -> loop
- (loop)
~ round = round + 1
~ ratio = b7_effective_cs(immune_mb) - ecs
~ psi_now = b7_psi_active(immune_mb)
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
{ b7_double_enemy == 1 and eloss < 999 and eloss > 0:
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
// B7 P1: venom/corrode multiply LW loss (caller sets mult 2/3 when gate disc absent).
{ b7_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b7_venom_mult
}
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
~ psi_loss = 0
~ drain_loss = 0
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
    ~ check_death()
}
{ b7_round_drain > 0 and lw_dead == 0:
    ~ drain_loss = b7_round_drain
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
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 1 and drain_loss > 0:
    {""}**Drain -{drain_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b7_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0 and drain_loss > 0:
    {""}**Drain -{drain_loss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ b7_adgana_check()
    // P13: loud addiction feedback (Issue #3 follow-up, presentation-only)
    { b7_adgana_addicted == 1:
        {""}**Adgana addiction (roll {b7_adgana_save}): -4 END. (END: {lw_end})**
    }
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b7_psi_immune = 0
    ~ b7_no_shield = 0
    ~ b7_no_sword = 0
    ~ b7_round_drain = 0
    ~ b7_evade_max = 0
    ~ b7_force_unarmed = 0
    ~ b7_no_2h = 0
    ~ b7_venom_mult = 0
    ~ b7_double_enemy = 0
    ~ b7_adgana_active = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b7_psi_immune = 0
    ~ b7_no_shield = 0
    ~ b7_no_sword = 0
    ~ b7_round_drain = 0
    ~ b7_evade_max = 0
    ~ b7_force_unarmed = 0
    ~ b7_no_2h = 0
    ~ b7_venom_mult = 0
    ~ b7_double_enemy = 0
    ~ b7_adgana_active = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds and (b7_evade_max == 0 or round <= b7_evade_max):
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds and (b7_evade_max == 0 or round <= b7_evade_max) } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b7_psi_immune = 0
    ~ b7_no_shield = 0
    ~ b7_no_sword = 0
    ~ b7_round_drain = 0
    ~ b7_evade_max = 0
    ~ b7_force_unarmed = 0
    ~ b7_no_2h = 0
    ~ b7_venom_mult = 0
    ~ b7_double_enemy = 0
    ~ b7_adgana_check() // P7: addiction on evaded (129 resolved-combat)
    // P13: loud addiction feedback (Issue #3 follow-up, presentation-only)
    { b7_adgana_addicted == 1:
        {""}**Adgana addiction (roll {b7_adgana_save}): -4 END. (END: {lw_end})**
    }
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
// Book07 P1: B6 port + B7 deltas (temp CS delta first N rounds; same per-round set).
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
~ temp psi_now = 0
~ temp psi_loss = 0
~ temp drain_loss = 0
~ temp eff_delta = 0
~ combat_result = ""
// B7 P1: Adgana pre-combat offer (129 dose; +6 first / +3 later; addiction check on win).
{ b7_adgana_doses <= 0 or b7_adgana_active == 1:
    -> loop
}
+ [Take Adgana] **Take Adgana** ->
    ~ b7_adgana_doses = b7_adgana_doses - 1
    ~ b7_adgana_active = 1
    -> loop
+ [Begin combat] **Begin combat** -> loop
- (loop)
~ round = round + 1
~ eff_delta = 0
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
~ ratio = b7_effective_cs(immune_mb) + eff_delta - ecs
~ psi_now = b7_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b7_double_enemy == 1 and eloss < 999 and eloss > 0:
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
// B7 P1: venom/corrode multiply LW loss (caller sets mult 2/3 when gate disc absent).
{ b7_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b7_venom_mult
}
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
~ psi_loss = 0
~ drain_loss = 0
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
    ~ check_death()
}
{ b7_round_drain > 0 and lw_dead == 0:
    ~ drain_loss = b7_round_drain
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
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 1 and drain_loss > 0:
    {""}**Drain -{drain_loss}.**
}
{ auto == 1 and eff_delta != 0:
    {""}**R{round}: temp CS {eff_delta}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b7_effective_cs(immune_mb) + eff_delta} E{lw_end} - {ratio}/{rnt}.**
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
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0 and drain_loss > 0:
    {""}**Drain -{drain_loss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ b7_adgana_check()
    // P13: loud addiction feedback (Issue #3 follow-up, presentation-only)
    { b7_adgana_addicted == 1:
        {""}**Adgana addiction (roll {b7_adgana_save}): -4 END. (END: {lw_end})**
    }
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b7_psi_immune = 0
    ~ b7_no_shield = 0
    ~ b7_no_sword = 0
    ~ b7_round_drain = 0
    ~ b7_evade_max = 0
    ~ b7_force_unarmed = 0
    ~ b7_no_2h = 0
    ~ b7_venom_mult = 0
    ~ b7_double_enemy = 0
    ~ b7_adgana_active = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b7_psi_immune = 0
    ~ b7_no_shield = 0
    ~ b7_no_sword = 0
    ~ b7_round_drain = 0
    ~ b7_evade_max = 0
    ~ b7_force_unarmed = 0
    ~ b7_no_2h = 0
    ~ b7_venom_mult = 0
    ~ b7_double_enemy = 0
    ~ b7_adgana_active = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds and (b7_evade_max == 0 or round <= b7_evade_max):
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds and (b7_evade_max == 0 or round <= b7_evade_max) } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b7_psi_immune = 0
    ~ b7_no_shield = 0
    ~ b7_no_sword = 0
    ~ b7_round_drain = 0
    ~ b7_evade_max = 0
    ~ b7_force_unarmed = 0
    ~ b7_no_2h = 0
    ~ b7_venom_mult = 0
    ~ b7_double_enemy = 0
    ~ b7_adgana_check() // P7: addiction on evaded (129 resolved-combat)
    // P13: loud addiction feedback (Issue #3 follow-up, presentation-only)
    { b7_adgana_addicted == 1:
        {""}**Adgana addiction (roll {b7_adgana_save}): -4 END. (END: {lw_end})**
    }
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

=== combat_rnt_trap(name, ecs, eend, allow_evade, evade_rounds, immune_mb, trap_rnt) ===
// Book07 P1: B6 port + B7 deltas (rnt-trap; same per-round set).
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
~ temp psi_now = 0
~ temp psi_loss = 0
~ temp drain_loss = 0
~ combat_result = ""
// B7 P1: Adgana pre-combat offer (129 dose; +6 first / +3 later; addiction check on win).
{ b7_adgana_doses <= 0 or b7_adgana_active == 1:
    -> loop
}
+ [Take Adgana] **Take Adgana** ->
    ~ b7_adgana_doses = b7_adgana_doses - 1
    ~ b7_adgana_active = 1
    -> loop
+ [Begin combat] **Begin combat** -> loop
- (loop)
~ round = round + 1
~ ratio = b7_effective_cs(immune_mb) - ecs
~ psi_now = b7_psi_active(immune_mb)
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
{ b7_double_enemy == 1 and eloss < 999 and eloss > 0:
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
// B7 P1: venom/corrode multiply LW loss (caller sets mult 2/3 when gate disc absent).
{ b7_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b7_venom_mult
}
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
~ psi_loss = 0
~ drain_loss = 0
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
    ~ check_death()
}
{ b7_round_drain > 0 and lw_dead == 0:
    ~ drain_loss = b7_round_drain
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
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 1 and drain_loss > 0:
    {""}**Drain -{drain_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b7_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0 and drain_loss > 0:
    {""}**Drain -{drain_loss}.**
}
{ rnt == trap_rnt: // B6 P8: trap wins even if dead (trapped>dead>win)
    {""}**Trapped! (RNT {rnt})**
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b7_psi_immune = 0
    ~ b7_no_shield = 0
    ~ b7_no_sword = 0
    ~ b7_round_drain = 0
    ~ b7_evade_max = 0
    ~ b7_force_unarmed = 0
    ~ b7_no_2h = 0
    ~ b7_venom_mult = 0
    ~ b7_double_enemy = 0
    ~ b7_adgana_check() // P7: addiction on trapped (129 resolved-combat)
    // P13: loud addiction feedback (Issue #3 follow-up, presentation-only)
    { b7_adgana_addicted == 1:
        {""}**Adgana addiction (roll {b7_adgana_save}): -4 END. (END: {lw_end})**
    }
    ~ combat_result = "trapped"
    ->->
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ b7_adgana_check()
    // P13: loud addiction feedback (Issue #3 follow-up, presentation-only)
    { b7_adgana_addicted == 1:
        {""}**Adgana addiction (roll {b7_adgana_save}): -4 END. (END: {lw_end})**
    }
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b7_psi_immune = 0
    ~ b7_no_shield = 0
    ~ b7_no_sword = 0
    ~ b7_round_drain = 0
    ~ b7_evade_max = 0
    ~ b7_force_unarmed = 0
    ~ b7_no_2h = 0
    ~ b7_venom_mult = 0
    ~ b7_double_enemy = 0
    ~ b7_adgana_active = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b7_psi_immune = 0
    ~ b7_no_shield = 0
    ~ b7_no_sword = 0
    ~ b7_round_drain = 0
    ~ b7_evade_max = 0
    ~ b7_force_unarmed = 0
    ~ b7_no_2h = 0
    ~ b7_venom_mult = 0
    ~ b7_double_enemy = 0
    ~ b7_adgana_active = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds and (b7_evade_max == 0 or round <= b7_evade_max):
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds and (b7_evade_max == 0 or round <= b7_evade_max) } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b7_psi_immune = 0
    ~ b7_no_shield = 0
    ~ b7_no_sword = 0
    ~ b7_round_drain = 0
    ~ b7_evade_max = 0
    ~ b7_force_unarmed = 0
    ~ b7_no_2h = 0
    ~ b7_venom_mult = 0
    ~ b7_double_enemy = 0
    ~ b7_adgana_check() // P7: addiction on evaded (129 resolved-combat)
    // P13: loud addiction feedback (Issue #3 follow-up, presentation-only)
    { b7_adgana_addicted == 1:
        {""}**Adgana addiction (roll {b7_adgana_save}): -4 END. (END: {lw_end})**
    }
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

=== combat_win_branch(name, ecs, eend, immune_mb, max_rounds) ===
// Book07 P1: B6 port + B7 deltas (win_branch timed-win via b7_win_rounds; same per-round set).
// B6 P10 port: dead-entry guard + stale-clears (parity with combat)
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b7_win_rounds = 0
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ temp psi_now = 0
~ temp psi_loss = 0
~ temp drain_loss = 0
~ combat_result = ""
// B7 P1: Adgana pre-combat offer (129 dose; +6 first / +3 later; addiction check on win).
{ b7_adgana_doses <= 0 or b7_adgana_active == 1:
    -> loop
}
+ [Take Adgana] **Take Adgana** ->
    ~ b7_adgana_doses = b7_adgana_doses - 1
    ~ b7_adgana_active = 1
    -> loop
+ [Begin combat] **Begin combat** -> loop
- (loop)
~ round = round + 1
~ ratio = b7_effective_cs(immune_mb) - ecs
~ psi_now = b7_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b7_double_enemy == 1 and eloss < 999 and eloss > 0:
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
// B7 P1: venom/corrode multiply LW loss (caller sets mult 2/3 when gate disc absent).
{ b7_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b7_venom_mult
}
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
~ psi_loss = 0
~ drain_loss = 0
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
    ~ check_death()
}
{ b7_round_drain > 0 and lw_dead == 0:
    ~ drain_loss = b7_round_drain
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
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 1 and drain_loss > 0:
    {""}**Drain -{drain_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b7_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0 and drain_loss > 0:
    {""}**Drain -{drain_loss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ b7_adgana_check()
    // P13: loud addiction feedback (Issue #3 follow-up, presentation-only)
    { b7_adgana_addicted == 1:
        {""}**Adgana addiction (roll {b7_adgana_save}): -4 END. (END: {lw_end})**
    }
    ~ b7_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b7_psi_immune = 0
    ~ b7_no_shield = 0
    ~ b7_no_sword = 0
    ~ b7_round_drain = 0
    ~ b7_evade_max = 0
    ~ b7_force_unarmed = 0
    ~ b7_no_2h = 0
    ~ b7_venom_mult = 0
    ~ b7_double_enemy = 0
    ~ b7_adgana_active = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b7_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b7_psi_immune = 0
    ~ b7_no_shield = 0
    ~ b7_no_sword = 0
    ~ b7_round_drain = 0
    ~ b7_evade_max = 0
    ~ b7_force_unarmed = 0
    ~ b7_no_2h = 0
    ~ b7_venom_mult = 0
    ~ b7_double_enemy = 0
    ~ b7_adgana_active = 0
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

// ---------- Book06 P3: threshold + win_branch_evade ----------

=== function pack_used() ===
// P2: toolkit pack + meals + B7 Backpack VAR slots (Lantern/Wine/Water/Sabito/BluePills/Blanket/Robe/Towel/Laumspur8). Toolkit calls this.
~ return LIST_COUNT(pack) + meals + b7_has_lantern + b7_has_wine + b7_has_water + b7_has_sabito + b7_has_bluepills + b7_has_blanket + b7_has_robe + b7_has_towel + b7_laumspur8

=== function add_pack(item) ===
// P0 single-slot (multi-slot reject arrives with ports). Toolkit calls this (VordakGem).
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

// ---------- Book07 P2: state ----------
// Slots: Lantern/Wine/Water/Sabito/BluePills/Blanket/Robe/Towel/Laumspur8 = Backpack (pack_used). Fireseeds/Quiver+arrows/Skeleton/Gold/Power-keys/Parchment/Whistle/Amulet/Lorestone pocket-Special (VAR, no slot). Diamond/Shield/Helmet/Waistcoat/Sword/Firesphere = toolkit Special.
VAR b7_fireseeds = 0
VAR b7_has_lantern = 0
VAR b7_has_wine = 0
VAR b7_has_water = 0
VAR b7_has_sabito = 0
VAR b7_has_bluepills = 0
VAR b7_laumspur8 = 0
VAR b7_has_power_key = 0
VAR b7_has_skeleton_key = 0
VAR b7_has_gold_key = 0
VAR b7_has_parchment = 0
VAR b7_has_whistle = 0
VAR b7_has_amulet = 0
VAR b7_has_quiver = 0
VAR b7_has_jewelled_mace = 0
VAR b7_has_lorestone = 0
VAR b7_doomstone_destroyed = 0
VAR b7_knows_123 = 0
VAR b7_stashed_weapons = ()
VAR b7_stashed_bow = 0
VAR b7_stashed_arrows = 0
VAR b7_stashed_quiver = 0
VAR b7_stashed_sword = 0
VAR b7_stashed_spear = 0 // P7: MagicSpear snapshot (stash/restore parity)
VAR b7_stripped = 0

// ---------- Book07 P2: helpers ----------
=== function b7_weapons_total() ===
// Hands slots: melee LIST + Bow (B6 port; max 2).
~ return LIST_COUNT(weapons) + b7_has_bow

=== function b7_remove_one_weapon() ===
// P12: prefer dropping non-WM weapon (protect +3 bonus); tail returns 0. B7 port of toolkit remove_one_weapon Pass 1 (Kai inert B7, checks b7_wm; Sword covers BoneSword).
{ LIST_COUNT(weapons) == 0:
    ~ return 0
}
// Pass 1: non-WM weapons first.
{ weapons ? Axe and not (b7_has_disc(Weaponmastery) and b7_wm ? WMAxe):
    ~ weapons -= Axe
    ~ return 1
}
{ weapons ? Dagger and not (b7_has_disc(Weaponmastery) and b7_wm ? WMDagger):
    ~ weapons -= Dagger
    ~ return 1
}
{ weapons ? Mace and not (b7_has_disc(Weaponmastery) and b7_wm ? WMMace):
    ~ weapons -= Mace
    ~ return 1
}
{ weapons ? Quarterstaff and not (b7_has_disc(Weaponmastery) and b7_wm ? WMQuarterstaff):
    ~ weapons -= Quarterstaff
    ~ return 1
}
{ weapons ? Spear and not (b7_has_disc(Weaponmastery) and b7_wm ? WMSpear):
    ~ weapons -= Spear
    ~ return 1
}
{ weapons ? Warhammer and not (b7_has_disc(Weaponmastery) and b7_wm ? WMWarhammer):
    ~ weapons -= Warhammer
    ~ return 1
}
{ weapons ? Sword and not (b7_has_disc(Weaponmastery) and b7_wm ? WMSword):
    ~ weapons -= Sword
    ~ return 1
}
{ weapons ? Broadsword and not (b7_has_disc(Weaponmastery) and b7_wm ? WMBroadsword):
    ~ weapons -= Broadsword
    ~ return 1
}
{ weapons ? BoneSword and not (b7_has_disc(Weaponmastery) and b7_wm ? WMSword):
    ~ weapons -= BoneSword
    ~ return 1
}
// Pass 2: only WM weapon left (or no WM) - drop in fixed order.
{ weapons ? Axe:
    ~ weapons -= Axe
    ~ return 1
}
{ weapons ? Dagger:
    ~ weapons -= Dagger
    ~ return 1
}
{ weapons ? Mace:
    ~ weapons -= Mace
    ~ return 1
}
{ weapons ? Quarterstaff:
    ~ weapons -= Quarterstaff
    ~ return 1
}
{ weapons ? Spear:
    ~ weapons -= Spear
    ~ return 1
}
{ weapons ? Warhammer:
    ~ weapons -= Warhammer
    ~ return 1
}
{ weapons ? Sword:
    ~ weapons -= Sword
    ~ return 1
}
{ weapons ? Broadsword:
    ~ weapons -= Broadsword
    ~ return 1
}
{ weapons ? BoneSword:
    ~ weapons -= BoneSword
    ~ return 1
}
~ return 0

=== function b7_has_light() ===
// Firesphere OR Lantern OR Torch+Tinderbox (16/107/258/348).
{ special ? Firesphere:
    ~ return 1
}
{ b7_has_lantern == 1:
    ~ return 1
}
{ pack ? Torch and pack ? Tinderbox:
    ~ return 1
}
~ return 0

=== function b7_stash_weapons() ===
// 264/335 strip: snapshot weapons + Bow/arrows/quiver + Sommerswerd/MagicSpear, then clear. Backpack/gold/Specials kept (111). Idempotent: 1 = seized, 0 = already held.
{ lw_dead == 1:
    ~ return 0
}
{ b7_stripped == 1:
    ~ return 0
}
~ b7_stashed_weapons = weapons
~ b7_stashed_bow = b7_has_bow
~ b7_stashed_arrows = b7_arrows
~ b7_stashed_quiver = b7_has_quiver
{ special ? Sommerswerd:
    ~ b7_stashed_sword = 1
    ~ special -= Sommerswerd
}
{ special ? MagicSpear:
    ~ b7_stashed_spear = 1 // P7: snapshot spear
    ~ special -= MagicSpear
}
~ weapons = ()
~ b7_has_bow = 0
~ b7_arrows = 0
~ b7_has_quiver = 0
~ b7_stripped = 1
~ return 1

=== function b7_restore_weapons() ===
// 15 restore: additive merge back (maze pickups preserved). 1 = merged, 0 = never stripped. Cycle-safe.
{ lw_dead == 1:
    ~ return 0
}
{ b7_stripped == 0:
    ~ return 0
}
~ weapons = weapons + b7_stashed_weapons
{ b7_stashed_bow == 1:
    ~ b7_has_bow = 1
}
~ b7_arrows = b7_arrows + b7_stashed_arrows
// P9: quiver cap 6 (15 additive merge safety; 56 parity)
{ b7_arrows > 6:
    ~ b7_arrows = 6
}
{ b7_stashed_quiver == 1:
    ~ b7_has_quiver = 1
}
{ b7_stashed_sword == 1:
    ~ special += Sommerswerd
}
{ b7_stashed_spear == 1: // P7: restore spear
    ~ special += MagicSpear
}
~ b7_stashed_weapons = ()
~ b7_stashed_bow = 0
~ b7_stashed_arrows = 0
~ b7_stashed_quiver = 0
~ b7_stashed_sword = 0
~ b7_stashed_spear = 0 // P7
~ b7_stripped = 0
~ return 1

=== function b7_take_helmet() ===
// 148 Helmet +2 END when worn; exclusive vs Silver Helm (fn8). 1 = took, 0 = refused/dup.
{ special ? SilverHelm:
    ~ return 0
}
{ special ? Helmet:
    ~ return 0
}
~ special += Helmet
~ lw_end_max = lw_end_max + 2
~ lw_end = lw_end + 2
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return 1

=== function b7_take_waistcoat() ===
// 148 Waistcoat +2 END when worn. 1 = took, 0 = dup.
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

// ---------- Book07 P2: offers (B6-port shapes, engine untouched) ----------
=== b7_offer_weapon(w) ===
// Bow-aware weapon offer (toolkit ignores Bow; total<2 + swap-Bow).
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
+ { b7_weapons_total() < 2 } [Take {w}] **Take {w}** ->
    ~ add_weapon(w)
    {""}**Took {w}. Weapons: {weapons}.**
    ->->
+ { b7_weapons_total() >= 2 and weapons ? Axe } [Swap Axe] **Swap Axe** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { b7_weapons_total() >= 2 and weapons ? Sword } [Swap Sword] **Swap Sword** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { b7_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger] **Swap Dagger** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { b7_weapons_total() >= 2 and weapons ? Mace } [Swap Mace] **Swap Mace** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { b7_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff] **Swap Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { b7_weapons_total() >= 2 and weapons ? Spear } [Swap Spear] **Swap Spear** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { b7_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer] **Swap Warhammer** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { b7_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword] **Swap Broadsword** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { b7_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword] **Swap BoneSword** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ { b7_weapons_total() >= 2 and b7_has_bow == 1 } [Swap Bow] **Swap Bow** ->
    ~ b7_has_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Bow for {w}. Weapons: {weapons}.**
    ->->
+ [Leave {w}] **Leave {w}** ->
    ->->

=== b7_offer_bow ===
// 56 Bow (hand slot; swaps a melee when full).
{ lw_dead == 1:
    ->->
}
{ b7_has_bow == 1:
    ->->
}
+ { b7_weapons_total() < 2 } [Take Bow] **Take Bow** ->
    ~ b7_has_bow = 1
    {""}**Took Bow.**
    ->->
+ { b7_weapons_total() >= 2 and weapons ? Axe } [Swap Axe for Bow] **Swap Axe for Bow** ->
    ~ drop_weapon(Axe)
    ~ b7_has_bow = 1
    {""}**Swapped Axe for Bow.**
    ->->
+ { b7_weapons_total() >= 2 and weapons ? Sword } [Swap Sword for Bow] **Swap Sword for Bow** ->
    ~ drop_weapon(Sword)
    ~ b7_has_bow = 1
    {""}**Swapped Sword for Bow.**
    ->->
+ { b7_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger for Bow] **Swap Dagger for Bow** ->
    ~ drop_weapon(Dagger)
    ~ b7_has_bow = 1
    {""}**Swapped Dagger for Bow.**
    ->->
+ { b7_weapons_total() >= 2 and weapons ? Mace } [Swap Mace for Bow] **Swap Mace for Bow** ->
    ~ drop_weapon(Mace)
    ~ b7_has_bow = 1
    {""}**Swapped Mace for Bow.**
    ->->
+ { b7_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff for Bow] **Swap Quarterstaff for Bow** ->
    ~ drop_weapon(Quarterstaff)
    ~ b7_has_bow = 1
    {""}**Swapped Quarterstaff for Bow.**
    ->->
+ { b7_weapons_total() >= 2 and weapons ? Spear } [Swap Spear for Bow] **Swap Spear for Bow** ->
    ~ drop_weapon(Spear)
    ~ b7_has_bow = 1
    {""}**Swapped Spear for Bow.**
    ->->
+ { b7_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer for Bow] **Swap Warhammer for Bow** ->
    ~ drop_weapon(Warhammer)
    ~ b7_has_bow = 1
    {""}**Swapped Warhammer for Bow.**
    ->->
+ { b7_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword for Bow] **Swap Broadsword for Bow** ->
    ~ drop_weapon(Broadsword)
    ~ b7_has_bow = 1
    {""}**Swapped Broadsword for Bow.**
    ->->
+ { b7_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword for Bow] **Swap BoneSword for Bow** ->
    ~ drop_weapon(BoneSword)
    ~ b7_has_bow = 1
    {""}**Swapped BoneSword for Bow.**
    ->->
+ [Leave Bow] **Leave Bow** ->
    ->->

=== b7_offer_wine ===
// Wine flask (Backpack; 56/148). Pack-full: leave only (no VAR swap UI P2).
{ lw_dead == 1:
    ->->
}
{ b7_has_wine == 1:
    ->->
}
+ { has_backpack == 1 and pack_used() < 8 } [Take Wine] **Take Wine** ->
    ~ b7_has_wine = 1
    {""}**Took Flask of Wine (Backpack).**
    ->->
+ [Leave Wine] **Leave Wine** ->
    ->->

=== b7_offer_water ===
// Water bottle (Backpack; 227).
{ lw_dead == 1:
    ->->
}
{ b7_has_water == 1:
    ->->
}
+ { has_backpack == 1 and pack_used() < 8 } [Take Water] **Take Water** ->
    ~ b7_has_water = 1
    {""}**Took Bottle of Water (Backpack).**
    ->->
+ [Leave Water] **Leave Water** ->
    ->->

=== b7_offer_blanket ===
// Blanket (Backpack; 148/227; 257 wrap +1).
{ lw_dead == 1:
    ->->
}
{ b7_has_blanket == 1:
    ->->
}
+ { has_backpack == 1 and pack_used() < 8 } [Take Blanket] **Take Blanket** ->
    ~ b7_has_blanket = 1
    {""}**Took Blanket (Backpack).**
    ->->
+ [Leave Blanket] **Leave Blanket** ->
    ->->

=== b7_offer_robe ===
// Red Robe hooded (Backpack; 199; 257 wrap +1).
{ lw_dead == 1:
    ->->
}
{ b7_has_robe == 1:
    ->->
}
+ { has_backpack == 1 and pack_used() < 8 } [Take Red Robe] **Take Red Robe** ->
    ~ b7_has_robe = 1
    {""}**Took Red Robe (Backpack).**
    ->->
+ [Leave Red Robe] **Leave Red Robe** ->
    ->->

=== b7_offer_bluepills ===
// Vial of Blue Pills (Backpack; 227; 43 identifies to Sabito).
{ lw_dead == 1:
    ->->
}
{ b7_has_bluepills == 1 or b7_has_sabito == 1:
    ->->
}
+ { has_backpack == 1 and pack_used() < 8 } [Take Blue Pills] **Take Blue Pills** ->
    ~ b7_has_bluepills = 1
    {""}**Took Vial of Blue Pills (Backpack).**
    ->->
+ [Leave Blue Pills] **Leave Blue Pills** ->
    ->->

=== b7_offer_laumspur8 ===
// Laumspur jar +8 (Backpack; 15; drink P3 heal suite).
{ lw_dead == 1:
    ->->
}
{ b7_laumspur8 == 1:
    ->->
}
+ { has_backpack == 1 and pack_used() < 8 } [Take Laumspur jar] **Take Laumspur jar** ->
    ~ b7_laumspur8 = 1
    {""}**Took Laumspur jar +8 (Backpack).**
    ->->
+ [Leave Laumspur jar] **Leave Laumspur jar** ->
    ->->

=== b7_offer_amulet ===
// Platinum Amulet wrist Special (15; heat-guard effect P3+).
{ lw_dead == 1:
    ->->
}
{ b7_has_amulet == 1:
    ->->
}
+ [Take Amulet] **Take Amulet** ->
    ~ b7_has_amulet = 1
    {""}**Took Platinum Amulet (Special, wrist).**
    ->->
+ [Leave Amulet] **Leave Amulet** ->
    ->->

=== b7_offer_gold_key ===
// Gold Key pocket Special (271; 274 gate, 333 consumed).
{ lw_dead == 1:
    ->->
}
{ b7_has_gold_key == 1:
    ->->
}
+ [Take Gold Key] **Take Gold Key** ->
    ~ b7_has_gold_key = 1
    {""}**Took Gold Key (Special).**
    ->->
+ [Leave Gold Key] **Leave Gold Key** ->
    ->->

=== b7_offer_power_key ===
// Power-key pocket Special (227; dup-safe vs sect1 grant).
{ lw_dead == 1:
    ->->
}
{ b7_has_power_key == 1:
    ->->
}
+ [Take Power-key] **Take Power-key** ->
    ~ b7_has_power_key = 1
    {""}**Took Power-key (Special).**
    ->->
+ [Leave Power-key] **Leave Power-key** ->
    ->->

=== b7_offer_helmet ===
// 148 Helmet +2 END (exclusive Silver Helm).
{ lw_dead == 1:
    ->->
}
{ special ? Helmet:
    ->->
}
+ { special ? SilverHelm == 0 } [Take Helmet] **Take Helmet** ->
    ~ b7_take_helmet()
    // P6: loud END values (B2/B5 parity, display-only)
    {""}**Took Helmet +2 END (Special). END: {lw_end}/{lw_end_max}.**
    ->->
+ [Leave Helmet] **Leave Helmet** ->
    ->->

=== b7_offer_waistcoat ===
// 148 Waistcoat +2 END.
{ lw_dead == 1:
    ->->
}
{ special ? Waistcoat:
    ->->
}
+ [Take Waistcoat] **Take Waistcoat** ->
    ~ b7_take_waistcoat()
    // P6: loud END values (B2/B5 parity, display-only)
    {""}**Took Waistcoat +2 END (Special). END: {lw_end}/{lw_end_max}.**
    ->->
+ [Leave Waistcoat] **Leave Waistcoat** ->
    ->->

// ---------- Book07 P3: Curing tick + Hunt meal + heal suite + B7-aware loss ----------
// Curing +1/section non-combat (discplnz; B6 port). fought==0 only; dead/full/disc guards.
=== function b7_curing_tick(fought) ===
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b7_has_disc(Curing) == 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
~ lw_end = lw_end + 1
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return 1

// Hunt-first unconditional meal (B6 parity; P2 sect5 indoors ruling reversed: Hunt 2 even indoors).
// No Laumspur-as-Meal (unlike toolkit require_meal). 2=hunted 1=ate 0=starved(-3).
=== function b7_require_meal() ===
{ b7_has_disc(Huntmastery):
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
~ lw_end = lw_end - 3
~ check_death()
~ return 0

// Solaris = Invisibility+Huntmastery+Pathsmanship (lorecrcl; 216 gate 244).
=== function b7_has_solaris() ===
{ b7_has_disc(Invisibility) and b7_has_disc(Huntmastery) and b7_has_disc(Pathsmanship):
    ~ return 1
}
~ return 0

// Heat-safe = Nexus skill or Platinum Amulet wrist Special (15 take; 90 gate 24, else 324).
=== function b7_heat_safe() ===
{ b7_has_disc(Nexus):
    ~ return 1
}
{ b7_has_amulet == 1:
    ~ return 1
}
~ return 0

// Laumspur Potion +4 (148 pickup; B6/B5 port, loop offer for heal-post).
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
// P3: post-combat only (B6 port, loop). Do not offer pre-combat.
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

// Laumspur jar +8 single dose (15 Backpack; B6 Taunor pattern: drink fn + drink offer).
=== function b7_drink_laumspur8() ===
{ lw_dead == 1:
    ~ return 0
}
{ b7_laumspur8 <= 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
~ b7_laumspur8 = 0
~ lw_end = lw_end + 8
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return 1

=== offer_b7_laumspur8_drink ===
// P3: post-combat only (jar single-dose; pickup is b7_offer_laumspur8).
{ lw_dead == 1:
    ->->
}
{ b7_laumspur8 <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ b7_laumspur8 <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Laumspur jar +8.**
+ [Drink Laumspur jar] **Drink Laumspur jar** ->
    ~ b7_drink_laumspur8()
    -> loop
+ [Keep Laumspur jar] **Keep Laumspur jar** ->
    ->->

// B7-aware single-item loss (B6 port shape; 131/158). Least-critical-first:
// Wine/Water (261 single-gate) > Blanket/Robe/Towel (257 +1 opt) > toolkit pool >
// BluePills/Sabito (43/60/184/230 chain) > Lantern (light) > Laumspur8 (heal).
// Quiver/Fireseeds/keys pocket-Specials excluded (not Backpack per source).
=== function b7_remove_one_pack_item() ===
{ b7_has_wine == 1:
    ~ b7_has_wine = 0
    ~ return 1
}
{ b7_has_water == 1:
    ~ b7_has_water = 0
    ~ return 1
}
{ b7_has_blanket == 1:
    ~ b7_has_blanket = 0
    ~ return 1
}
{ b7_has_robe == 1:
    ~ b7_has_robe = 0
    ~ return 1
}
{ b7_has_towel == 1:
    ~ b7_has_towel = 0
    ~ return 1
}
~ temp r = remove_one_pack_item()
{ r == 1:
    ~ return 1
}
{ b7_has_bluepills == 1:
    ~ b7_has_bluepills = 0
    ~ return 1
}
{ b7_has_sabito == 1:
    ~ b7_has_sabito = 0
    ~ return 1
}
{ b7_has_lantern == 1:
    ~ b7_has_lantern = 0
    ~ return 1
}
{ b7_laumspur8 == 1:
    ~ b7_laumspur8 = 0
    ~ return 1
}
~ return 0

// ---------- Book07 P4: wizard helpers (rules-only, engine untouched) ----------
=== function b7_can_undo(page) ===
{ LIST_COUNT(magnakai) == 0:
    ~ return 0
}
{ LIST_COUNT(magnakai) >= 4:
    ~ return 0
}
~ return 1

=== b7_learn(d) ===
~ temp n = LIST_COUNT(magnakai)
{ n == 0:
    ~ b7_undo1 = d
}
{ n == 1:
    ~ b7_undo2 = d
}
{ n == 2:
    ~ b7_undo3 = d
}
{ n == 3:
    ~ b7_undo4 = d
}
~ magnakai += d
->->

=== b7_undo_last_pick ===
~ temp n = LIST_COUNT(magnakai)
{ n == 4:
    ~ magnakai -= b7_undo4
    ~ b7_undo4 = ()
}
{ n == 3:
    ~ magnakai -= b7_undo3
    ~ b7_undo3 = ()
}
{ n == 2:
    ~ magnakai -= b7_undo2
    ~ b7_undo2 = ()
}
{ n == 1:
    ~ magnakai -= b7_undo1
    ~ b7_undo1 = ()
}
->->

=== function b7_wm_can_undo(page) ===
{ LIST_COUNT(b7_wm) == 0:
    ~ return 0
}
{ LIST_COUNT(b7_wm) >= 4:
    ~ return 0
}
~ return 1

=== b7_wm_learn(w) ===
~ temp n = LIST_COUNT(b7_wm)
{ n == 0:
    ~ b7_wm_undo1 = w
}
{ n == 1:
    ~ b7_wm_undo2 = w
}
{ n == 2:
    ~ b7_wm_undo3 = w
}
{ n == 3:
    ~ b7_wm_undo4 = w
}
~ b7_wm += w
->->

=== b7_wm_undo_last_pick ===
~ temp n = LIST_COUNT(b7_wm)
{ n == 4:
    ~ b7_wm -= b7_wm_undo4
    ~ b7_wm_undo4 = ()
}
{ n == 3:
    ~ b7_wm -= b7_wm_undo3
    ~ b7_wm_undo3 = ()
}
{ n == 2:
    ~ b7_wm -= b7_wm_undo2
    ~ b7_wm_undo2 = ()
}
{ n == 1:
    ~ b7_wm -= b7_wm_undo1
    ~ b7_wm_undo1 = ()
}
->->

=== function b7_can_take_bow() ===
{ b7_bow_held() == 1:
    ~ return 0
}
{ b7_weapons_total() >= 2:
    ~ return 0
}
~ return 1

=== function b7_has_arrows() ===
{ b7_arrows > 0:
    ~ return 1
}
~ return 0

// ---------- Book07 P4: character creation (New pick-3 + WM 3-pick + kit 5/10 + Veteran 4/Primate carryover) ----------
// B6 pattern, rules-only. Engine untouched. New rank Kai Master Superior (3 Magnakai). Veteran rank Primate (4 Magnakai, +1 bonus per Magnakai book).
// New: RNT CS/END/gold + pick 3/10 + WM 3/9 (Bow gates RNT) + kit 5/10 (Sword/Mace/Dagger/Bow/Quiver6/Rope/Laumspur1/Lantern/Meals3/Fireseeds3, Bow counts, Quiver Special, Fireseeds pocket) + circles max + Map/Backpack free.
// Veteran: CS/END steppers + carried Gold + RNT+10 pouch cap50 safekept + discard Kai + pick 4 fresh + WM 4-pick + weapons 2 total + Bow/Quiver + Shield/Sword/Firesphere/Helmet/Chainmail/Waistcoat/Crystals + Backpack/Meals + circles max (Spirit completable, Fire+Solaris stack) + Map.
// Backpack/Meals ruling: New Backpack free, Meals via kit; Veteran Backpack Yes/No (No clears pack/meals/B7 pack VARs), Meals stepper pack-aware. Hunt skip via b7_require_meal (P3), not toolkit.
// Sommerswerd: Special-not-Weapon (+8 toolkit, 279 Sword is ordinary vault blade). Crystals: carried Specials (no B6-212 horse in B7).
// B6-only reset 0, not carryover: Small Silver Key/Brass Whistle/Varetta Map/Cess/Ring/Brooch/Lorestone(Varetta)/Silver Bow/Jakan/Bronin/Taunor/Alether/Wine/Mirror/Rendalim. B7 Whistle is Silver (186 find); B7 Lorestone is Herdos (138/149/250/267 take, Varetta lore-only via tssf).
=== new_character ===
-> choose_path ->
->->

// Book07 P4: choose_path (New vs Veteran Book6).
=== choose_path ===
{""}**New hero or Veteran hero from Book 6?**
+ [New hero] **New hero** ->
    ~ veteran_mode = 0
    -> new_character_new ->
    ->->
+ [Veteran hero] **Veteran hero** ->
    ~ veteran_mode = 1
    -> veteran_character ->
    ->->

// Book07 P4: veteran_character (manual carryover; 4 Magnakai fresh, WM 4-pick, steppers, toggles).
// Ranges: CS 10-19, END base 20-29, Gold carried 0-50 + RNT+10 pouch cap50 safekeeping. Kai discarded (disciplines=(), mastered inert). Rank Primate.
// Weapons up to 2 + Bow/Quiver separate (Bow counts to 2 via total, Quiver Special slung). Specials: Helmet/Chainmail/Shield/Sword/Firesphere/Waistcoat/Crystal/GlowingCrystal.
=== veteran_character ===
~ disciplines = ()
~ magnakai = ()
~ b7_wm = ()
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
~ gold = 10
~ creation_bonus = -1
~ undo1 = ()
~ undo2 = ()
~ undo3 = ()
~ undo4 = ()
~ undo5 = ()
~ undo6 = ()
~ undo7 = ()
~ b7_undo1 = ()
~ b7_undo2 = ()
~ b7_undo3 = ()
~ b7_undo4 = ()
~ b7_wm_undo1 = ()
~ b7_wm_undo2 = ()
~ b7_wm_undo3 = ()
~ b7_wm_undo4 = ()
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b7_has_bow = 0
~ b7_arrows = 0
~ b7_psi_immune = 0
~ b7_no_shield = 0
~ b7_no_sword = 0
~ b7_force_unarmed = 0
~ b7_no_2h = 0
~ b7_venom_mult = 0
~ b7_round_drain = 0
~ b7_double_enemy = 0
~ b7_evade_max = 0
~ b7_win_rounds = 0
~ b7_adgana_doses = 0
~ b7_adgana_active = 0
~ b7_adgana_used = 0
~ b7_adgana_addicted = 0 // P13: reset loud flag
~ b7_adgana_save = -1 // P13: reset roll
~ b7_has_blanket = 0
~ b7_has_robe = 0
~ b7_has_towel = 0
~ b7_fireseeds = 0
~ b7_has_lantern = 0
~ b7_has_wine = 0
~ b7_has_water = 0
~ b7_has_sabito = 0
~ b7_has_bluepills = 0
~ b7_laumspur8 = 0
~ b7_has_power_key = 0
~ b7_has_skeleton_key = 0
~ b7_has_gold_key = 0
~ b7_has_parchment = 0
~ b7_has_whistle = 0
~ b7_has_amulet = 0
~ b7_has_quiver = 0
~ b7_has_jewelled_mace = 0
~ b7_has_lorestone = 0
~ b7_doomstone_destroyed = 0
~ b7_knows_123 = 0
~ b7_stashed_weapons = ()
~ b7_stashed_bow = 0
~ b7_stashed_arrows = 0
~ b7_stashed_quiver = 0
~ b7_stashed_sword = 0
~ b7_stripped = 0
~ b7_circle_applied = 0
~ b7_safekept = 0
~ b7_vet_carried = 0
~ b7_vet_pouch = -1
~ temp page = 0
~ temp wm_page = 0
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
{""}**Veteran: set base ENDURANCE {lw_end_max} (20-29, gear/circles auto-add).**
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
{""}**Veteran: set carried Gold {gold} (0-50, before +RNT+10 pouch).**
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
+ [Keep Gold] **Keep Gold** ->
    ~ b7_vet_carried = gold
    -> vet_gold_pouch
+ [Back] **Back** -> vet_end
- (vet_gold_pouch)
// P4: sticky pouch (roll once, Back reuses).
{ b7_vet_pouch == -1:
    ~ b7_vet_pouch = roll_rnt() + 10
}
~ temp pouch = b7_vet_pouch
~ temp total = gold + pouch
~ b7_safekept = 0
{ total > 50:
    ~ b7_safekept = total - 50
    ~ gold = 50
- else:
    ~ gold = total
}
{""}**Pouch RNT+10 = {pouch}. Carried {b7_vet_carried} + pouch = {total}, Pouch {gold}, Safekept {b7_safekept} (max 50, excess at Monastery).**
+ [Keep pouch] **Keep pouch** -> vet_disc
+ [Back to carried] **Back to carried** ->
    ~ gold = b7_vet_carried
    ~ b7_safekept = 0
    -> vet_gold
- (vet_disc)
{ LIST_COUNT(magnakai) >= 4:
    -> vet_disc_review
}
~ b7_revert_circle_end()
{""}**Veteran: choose 4 Magnakai (fresh, Kai discarded, +1 bonus). ({4 - LIST_COUNT(magnakai)} left.) Picked: {magnakai}.**
+ { page == 0 and not b7_has_disc(Weaponmastery) } [Weaponmastery] **Weaponmastery** -> b7_learn(Weaponmastery) -> vet_disc
+ { page == 0 and not b7_has_disc(AnimalControl) } [Animal Control] **Animal Control** -> b7_learn(AnimalControl) -> vet_disc
+ { page == 0 and not b7_has_disc(Curing) } [Curing] **Curing** -> b7_learn(Curing) -> vet_disc
+ { page == 0 and not b7_has_disc(Invisibility) } [Invisibility] **Invisibility** -> b7_learn(Invisibility) -> vet_disc
+ { page == 0 and not b7_has_disc(Huntmastery) } [Huntmastery] **Huntmastery** -> b7_learn(Huntmastery) -> vet_disc
+ { page == 1 and not b7_has_disc(Pathsmanship) } [Pathsmanship] **Pathsmanship** -> b7_learn(Pathsmanship) -> vet_disc
+ { page == 1 and not b7_has_disc(PsiSurge) } [Psi-surge] **Psi-surge** -> b7_learn(PsiSurge) -> vet_disc
+ { page == 1 and not b7_has_disc(PsiScreen) } [Psi-screen] **Psi-screen** -> b7_learn(PsiScreen) -> vet_disc
+ { page == 1 and not b7_has_disc(Nexus) } [Nexus] **Nexus** -> b7_learn(Nexus) -> vet_disc
+ { page == 1 and not b7_has_disc(Divination) } [Divination] **Divination** -> b7_learn(Divination) -> vet_disc
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> vet_disc
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> vet_disc
+ { b7_can_undo(page) == 1 } [Undo last] **Undo last** -> b7_undo_last_pick -> vet_disc
+ [Back to Gold] **Back to Gold** ->
    ~ gold = b7_vet_carried
    ~ b7_safekept = 0
    -> vet_gold
- (vet_disc_review)
{""}**Picked 4: {magnakai}. Kai discarded.**
+ [Keep 4] **Keep 4** -> vet_wm_check
+ [Undo last] **Undo last** -> b7_undo_last_pick -> vet_disc
+ [Back to Gold] **Back to Gold** ->
    ~ gold = b7_vet_carried
    ~ b7_safekept = 0
    -> vet_gold
- (vet_wm_check)
{ b7_has_disc(Weaponmastery):
    -> vet_wm_pick
- else:
    -> vet_weapons
}
- (vet_wm_pick)
{ LIST_COUNT(b7_wm) >= 4:
    -> vet_wm_review
}
{""}**Veteran Weaponmastery: choose 4 weapons. ({4 - LIST_COUNT(b7_wm)} left.) Picked: {b7_wm}.**
+ { wm_page == 0 and not (b7_wm ? WMAxe) } [Axe] **Axe** -> b7_wm_learn(WMAxe) -> vet_wm_pick
+ { wm_page == 0 and not (b7_wm ? WMSword) } [Sword (covers Bone Sword)] **Sword (covers Bone Sword)** -> b7_wm_learn(WMSword) -> vet_wm_pick
+ { wm_page == 0 and not (b7_wm ? WMDagger) } [Dagger] **Dagger** -> b7_wm_learn(WMDagger) -> vet_wm_pick
+ { wm_page == 0 and not (b7_wm ? WMMace) } [Mace] **Mace** -> b7_wm_learn(WMMace) -> vet_wm_pick
+ { wm_page == 0 and not (b7_wm ? WMQuarterstaff) } [Quarterstaff] **Quarterstaff** -> b7_wm_learn(WMQuarterstaff) -> vet_wm_pick
+ { wm_page == 1 and not (b7_wm ? WMSpear) } [Spear] **Spear** -> b7_wm_learn(WMSpear) -> vet_wm_pick
+ { wm_page == 1 and not (b7_wm ? WMWarhammer) } [Warhammer] **Warhammer** -> b7_wm_learn(WMWarhammer) -> vet_wm_pick
+ { wm_page == 1 and not (b7_wm ? WMBroadsword) } [Broadsword] **Broadsword** -> b7_wm_learn(WMBroadsword) -> vet_wm_pick
+ { wm_page == 1 and not (b7_wm ? WMBow) } [Bow (RNT +3)] **Bow (RNT +3)** -> b7_wm_learn(WMBow) -> vet_wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_wm_pick
+ { b7_wm_can_undo(wm_page) == 1 } [Undo last] **Undo last** -> b7_wm_undo_last_pick -> vet_wm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc
- (vet_wm_review)
{""}**Weaponmastery 4: {b7_wm}.**
+ [Keep weapons] **Keep weapons** -> vet_weapons
+ [Undo last] **Undo last** -> b7_wm_undo_last_pick -> vet_wm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc
- (vet_weapons)
{""}**Veteran: carry up to 2 weapons (Bow counts). ({weapons} Bow {b7_has_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b7_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b7_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b7_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b7_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b7_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b7_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b7_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b7_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b7_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
    ~ add_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 0 } [More weapons...] **More weapons...** ->
    ~ w_page = 1
    -> vet_weapons
+ { w_page == 1 } [First weapons...] **First weapons...** ->
    ~ w_page = 0
    -> vet_weapons
+ [Done] **Done** -> vet_weapons_done
+ [Back] **Back** -> vet_disc_review
- (vet_weapons_done)
-> vet_bow
- (vet_bow)
{""}**Veteran: carry Bow? (counts to 2, needs Quiver+Arrow to use).**
+ { b7_has_bow == 1 or b7_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b7_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b7_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
{ b7_weapons_total() == 0:
    {""}**Warning: no Weapons - empty hands fight at -4 (Bow alone still -4).**
}
{""}**Veteran: carry Quiver (6 Arrows, Special slung)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b7_has_quiver = 1
    ~ b7_arrows = 6
    -> vet_special_helmet
+ [No Quiver] **No Quiver** ->
    ~ b7_has_quiver = 0
    ~ b7_arrows = 0
    -> vet_special_helmet
+ [Back] **Back** -> vet_bow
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
+ [Back] **Back** -> vet_quiver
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
{""}**Veteran: carry Shield? (+2 CS)**
+ [Yes Shield] **Yes Shield** ->
    ~ special += Shield
    -> vet_special_sword
+ [No Shield] **No Shield** ->
    ~ special -= Shield
    -> vet_special_sword
+ [Back] **Back** -> vet_special_chain
- (vet_special_sword)
{""}**Veteran: carry Sommerswerd? (+8 CS, Special-not-Weapon)**
+ [Yes Sommerswerd] **Yes Sommerswerd** ->
    ~ special += Sommerswerd
    -> vet_special_fire
+ [No Sommerswerd] **No Sommerswerd** ->
    ~ special -= Sommerswerd
    -> vet_special_fire
+ [Back] **Back** -> vet_special_shield
- (vet_special_fire)
{""}**Veteran: carry Firesphere? (light)**
+ [Yes Firesphere] **Yes Firesphere** ->
    ~ special += Firesphere
    -> vet_special_waistcoat
+ [No Firesphere] **No Firesphere** ->
    ~ special -= Firesphere
    -> vet_special_waistcoat
+ [Back] **Back** -> vet_special_sword
- (vet_special_waistcoat)
{""}**Veteran: carry Waistcoat? (auto +2 END)**
+ [Yes Waistcoat] **Yes Waistcoat** ->
    { special ? Waistcoat == 0:
        ~ special += Waistcoat
        ~ lw_end_max = lw_end_max + 2
        ~ lw_end = lw_end + 2
        { lw_end > lw_end_max:
            ~ lw_end = lw_end_max
        }
    }
    -> vet_special_crystal
+ [No Waistcoat] **No Waistcoat** ->
    { special ? Waistcoat:
        ~ special -= Waistcoat
        ~ lw_end_max = lw_end_max - 2
        ~ lw_end = lw_end - 2
        { lw_end < 1:
            ~ lw_end = 1
        }
    }
    -> vet_special_crystal
+ [Back] **Back** -> vet_special_fire
- (vet_special_crystal)
{""}**Veteran: carry Crystal?**
+ [Yes Crystal] **Yes Crystal** ->
    ~ special += Crystal
    -> vet_special_glow
+ [No Crystal] **No Crystal** ->
    ~ special -= Crystal
    -> vet_special_glow
+ [Back] **Back** -> vet_special_waistcoat
- (vet_special_glow)
{""}**Veteran: carry Glowing Crystal?**
+ [Yes Glowing Crystal] **Yes Glowing Crystal** ->
    ~ special += GlowingCrystal
    -> vet_pack
+ [No Glowing Crystal] **No Glowing Crystal** ->
    ~ special -= GlowingCrystal
    -> vet_pack
+ [Back] **Back** -> vet_special_crystal
- (vet_pack)
{""}**Veteran: carry Backpack?**
+ [Yes Backpack] **Yes Backpack** ->
    ~ has_backpack = 1
    -> vet_meals
+ [No Backpack] **No Backpack** ->
    ~ has_backpack = 0
    ~ meals = 0
    ~ pack = ()
    ~ laumspur = 0
    ~ healing_potion = 0
    ~ laumspur_potion = 0
    ~ red_laumspur = 0
    ~ b7_has_lantern = 0
    ~ b7_has_wine = 0
    ~ b7_has_water = 0
    ~ b7_has_sabito = 0
    ~ b7_has_bluepills = 0
    ~ b7_has_blanket = 0
    ~ b7_has_robe = 0
    ~ b7_has_towel = 0
    ~ b7_laumspur8 = 0
    -> vet_meals
+ [Back] **Back** -> vet_special_glow
- (vet_meals)
{ has_backpack == 0:
    -> vet_meals_nopack
}
{ pack_used() > 8:
    ~ meals = meals - (pack_used() - 8)
}
{ meals < 0:
    ~ meals = 0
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
~ meals = 0
{""}**No Backpack: Meals 0.**
+ [Continue] **Continue** -> vet_review
+ [Back] **Back** -> vet_pack
- (vet_review)
~ b7_revert_circle_end()
~ b7_apply_circle_end()
{""}**Veteran hero ready. Magnakai: {magnakai}. WM {b7_wm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold} (Safekept {b7_safekept}). Weapons {weapons}. Bow {b7_has_bow}. Arrows {b7_arrows}. Meals {meals}/8, Pack {pack}, Special {special}. Backpack {has_backpack}. Rank Primate. Kai discarded.**
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ lw_end = lw_end_max
~ special += Map
~ special -= Seal
{""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}, Bow {b7_has_bow}, Arrows {b7_arrows}.**
{""}**Magnakai: {magnakai}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
->->

=== new_character_new ===
// Book07 P4: full reset for restart/re-entry.
~ disciplines = ()
~ magnakai = ()
~ b7_wm = ()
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
~ b7_undo1 = ()
~ b7_undo2 = ()
~ b7_undo3 = ()
~ b7_undo4 = ()
~ b7_wm_undo1 = ()
~ b7_wm_undo2 = ()
~ b7_wm_undo3 = ()
~ b7_wm_undo4 = ()
~ veteran_mode = 0
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b7_has_bow = 0
~ b7_arrows = 0
~ b7_psi_immune = 0
~ b7_no_shield = 0
~ b7_no_sword = 0
~ b7_force_unarmed = 0
~ b7_no_2h = 0
~ b7_venom_mult = 0
~ b7_round_drain = 0
~ b7_double_enemy = 0
~ b7_evade_max = 0
~ b7_win_rounds = 0
~ b7_adgana_doses = 0
~ b7_adgana_active = 0
~ b7_adgana_used = 0
~ b7_adgana_addicted = 0 // P13: reset loud flag
~ b7_adgana_save = -1 // P13: reset roll
~ b7_has_blanket = 0
~ b7_has_robe = 0
~ b7_has_towel = 0
~ b7_fireseeds = 0
~ b7_has_lantern = 0
~ b7_has_wine = 0
~ b7_has_water = 0
~ b7_has_sabito = 0
~ b7_has_bluepills = 0
~ b7_laumspur8 = 0
~ b7_has_power_key = 0
~ b7_has_skeleton_key = 0
~ b7_has_gold_key = 0
~ b7_has_parchment = 0
~ b7_has_whistle = 0
~ b7_has_amulet = 0
~ b7_has_quiver = 0
~ b7_has_jewelled_mace = 0
~ b7_has_lorestone = 0
~ b7_doomstone_destroyed = 0
~ b7_knows_123 = 0
~ b7_stashed_weapons = ()
~ b7_stashed_bow = 0
~ b7_stashed_arrows = 0
~ b7_stashed_quiver = 0
~ b7_stashed_sword = 0
~ b7_stripped = 0
~ b7_circle_applied = 0
~ b7_safekept = 0
~ b7_vet_carried = 0
~ b7_vet_pouch = -1
~ temp page = 0
~ temp wm_page = 0
~ temp kit_page = 0
~ temp kit_picks = 0
-> stats_stage
- (stats_stage)
{""}**Your COMBAT SKILL is {lw_cs}. Your ENDURANCE is {lw_end_max}. Your Belt Pouch holds {gold} Gold Crowns. You are Kai Master Superior (pick 3 Magnakai).**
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
{ LIST_COUNT(magnakai) >= 3:
    -> review
}
{""}**Choose 3 Magnakai Disciplines. ({3 - LIST_COUNT(magnakai)} left.) Picked: {magnakai}.**
+ { page == 0 and not b7_has_disc(Weaponmastery) } [Weaponmastery] **Weaponmastery** -> b7_learn(Weaponmastery) -> pick
+ { page == 0 and not b7_has_disc(AnimalControl) } [Animal Control] **Animal Control** -> b7_learn(AnimalControl) -> pick
+ { page == 0 and not b7_has_disc(Curing) } [Curing] **Curing** -> b7_learn(Curing) -> pick
+ { page == 0 and not b7_has_disc(Invisibility) } [Invisibility] **Invisibility** -> b7_learn(Invisibility) -> pick
+ { page == 0 and not b7_has_disc(Huntmastery) } [Huntmastery] **Huntmastery** -> b7_learn(Huntmastery) -> pick
+ { page == 1 and not b7_has_disc(Pathsmanship) } [Pathsmanship] **Pathsmanship** -> b7_learn(Pathsmanship) -> pick
+ { page == 1 and not b7_has_disc(PsiSurge) } [Psi-surge] **Psi-surge** -> b7_learn(PsiSurge) -> pick
+ { page == 1 and not b7_has_disc(PsiScreen) } [Psi-screen] **Psi-screen** -> b7_learn(PsiScreen) -> pick
+ { page == 1 and not b7_has_disc(Nexus) } [Nexus] **Nexus** -> b7_learn(Nexus) -> pick
+ { page == 1 and not b7_has_disc(Divination) } [Divination] **Divination** -> b7_learn(Divination) -> pick
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> pick
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> pick
+ { b7_can_undo(page) == 1 } [Undo last] **Undo last** -> b7_undo_last_pick -> pick
- (review)
{""}**Picked 3: {magnakai}.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b7_undo_last_pick -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b7_has_disc(Weaponmastery):
    -> wm_pick
- else:
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b7_wm) >= 3:
    -> wm_review
}
{""}**Weaponmastery: choose 3 weapons. ({3 - LIST_COUNT(b7_wm)} left.) Picked: {b7_wm}. Bow gates RNT +3.**
+ { wm_page == 0 and not (b7_wm ? WMAxe) } [Axe] **Axe** -> b7_wm_learn(WMAxe) -> wm_pick
+ { wm_page == 0 and not (b7_wm ? WMSword) } [Sword (covers Bone Sword)] **Sword (covers Bone Sword)** -> b7_wm_learn(WMSword) -> wm_pick
+ { wm_page == 0 and not (b7_wm ? WMDagger) } [Dagger] **Dagger** -> b7_wm_learn(WMDagger) -> wm_pick
+ { wm_page == 0 and not (b7_wm ? WMMace) } [Mace] **Mace** -> b7_wm_learn(WMMace) -> wm_pick
+ { wm_page == 0 and not (b7_wm ? WMQuarterstaff) } [Quarterstaff] **Quarterstaff** -> b7_wm_learn(WMQuarterstaff) -> wm_pick
+ { wm_page == 1 and not (b7_wm ? WMSpear) } [Spear] **Spear** -> b7_wm_learn(WMSpear) -> wm_pick
+ { wm_page == 1 and not (b7_wm ? WMWarhammer) } [Warhammer] **Warhammer** -> b7_wm_learn(WMWarhammer) -> wm_pick
+ { wm_page == 1 and not (b7_wm ? WMBroadsword) } [Broadsword] **Broadsword** -> b7_wm_learn(WMBroadsword) -> wm_pick
+ { wm_page == 1 and not (b7_wm ? WMBow) } [Bow (RNT +3)] **Bow (RNT +3)** -> b7_wm_learn(WMBow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ { b7_wm_can_undo(wm_page) == 1 } [Undo last] **Undo last** -> b7_wm_undo_last_pick -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Weaponmastery 3: {b7_wm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b7_wm_undo_last_pick -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b7_revert_circle_end()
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
~ b7_has_bow = 0
~ b7_arrows = 0
~ b7_has_quiver = 0
~ b7_fireseeds = 0
~ b7_has_lantern = 0
~ b7_has_wine = 0
~ b7_has_water = 0
~ b7_has_sabito = 0
~ b7_has_bluepills = 0
~ b7_has_blanket = 0
~ b7_has_robe = 0
~ b7_has_towel = 0
~ b7_laumspur8 = 0
~ b7_has_power_key = 0
~ b7_has_skeleton_key = 0
~ b7_has_gold_key = 0
~ b7_has_parchment = 0
~ b7_has_whistle = 0
~ b7_has_amulet = 0
~ b7_has_jewelled_mace = 0
~ b7_has_lorestone = 0
~ b7_doomstone_destroyed = 0
~ b7_knows_123 = 0
~ kit_picks = 0
~ kit_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 5:
    -> armoury_done
}
{""}**Outfitting: take up to 5 ({5 - kit_picks} left). Weapons {weapons}. Bow {b7_has_bow}. Arrows {b7_arrows}. Meals {meals}. Pack {pack}. Special {special}.**
+ { kit_page == 0 and not (weapons ? Sword) and b7_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Mace) and b7_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Dagger) and b7_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b7_can_take_bow() == 1 } [Bow] **Bow** ->
    ~ b7_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b7_has_quiver == 0 } [Quiver (6 Arrows)] **Quiver (6 Arrows)** ->
    ~ b7_has_quiver = 1
    ~ b7_arrows = 6
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and pack ? Rope == 0 and pack_used() + 1 <= 8 } [Rope] **Rope** ->
    ~ add_pack(Rope)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and laumspur_potion == 0 and pack_used() + 1 <= 8 } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->
    ~ add_laumspur_potion(1)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 2 and b7_has_lantern == 0 and pack_used() + 1 <= 8 } [Lantern] **Lantern** ->
    ~ b7_has_lantern = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 2 and meals == 0 and pack_used() + 3 <= 8 } [3 Meals] **3 Meals** ->
    ~ add_meals(3)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 2 and b7_fireseeds == 0 } [3 Fireseeds] **3 Fireseeds** ->
    ~ b7_fireseeds = 3
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 } [More gear...] **More gear...** ->
    ~ kit_page = 1
    -> armoury_pick
+ { kit_page == 0 } [Done] **Done** -> armoury_done
+ { kit_page == 0 } [Back to disciplines] **Back to disciplines** -> review
+ { kit_page == 1 } [More gear...] **More gear...** ->
    ~ kit_page = 2
    -> armoury_pick
+ { kit_page == 1 } [First gear...] **First gear...** ->
    ~ kit_page = 0
    -> armoury_pick
+ { kit_page == 1 } [Done] **Done** -> armoury_done
+ { kit_page == 1 } [Back to disciplines] **Back to disciplines** -> review
+ { kit_page == 2 } [First gear...] **First gear...** ->
    ~ kit_page = 0
    -> armoury_pick
+ { kit_page == 2 } [Done] **Done** -> armoury_done
+ { kit_page == 2 } [Back to disciplines] **Back to disciplines** -> review
- (armoury_done)
{ LIST_COUNT(weapons) == 0:
    {""}**Warning: no Weapons - empty hands fight at -4 (Bow alone still -4).**
}
{ b7_has_bow == 1 and b7_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - find Quiver in adventure.**
}
~ b7_revert_circle_end()
~ b7_apply_circle_end()
{""}**Outfitting done. You keep a Backpack and a Map of Dessi. Rank Kai Master Superior.**
{""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}, Bow {b7_has_bow}, Arrows {b7_arrows}.**
{""}**Magnakai: {magnakai}. WM {b7_wm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
+ [Keep hero] **Keep hero** ->->
+ {kit_picks < 5} [Back to outfitting] **Back to outfitting** -> armoury_pick
+ {kit_picks > 0} [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new


