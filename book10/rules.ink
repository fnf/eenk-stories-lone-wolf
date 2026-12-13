// rules.ink - Book 10 per-book extensions + character-creation wizard(s).
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// P1: real combat (B09-pattern: combat/capped/surprise/temp/win_branch) + b10_effective_cs (Weaponmastery+3/Psi/circles/Shield gates) + Bow RNT helper + Fire/Solaris hooks + venom/unarmed/timed. P0 pack/wizard kept.
// P2: gates/bulk (Lune/Kika econ + backpack/special takes + meal helper + stash + offers + light helpers).
// P3: meal/heal (Curing tick + Hunt/plain require_meal + Laumspur +4 win-only + Alether +2 pre-combat).
// P4: wizards (New 3/Superior + WM 3 + kit 5/10, Veteran 7/Mentora + WM 7 + carry, paged <=8, 7-deep undo).

// P0: Magnakai disciplines (Kai-10 mastered, engine Disciplines untouched).
LIST Magnakai = Weaponmastery, AnimalControl, Curing, Invisibility, Huntmastery, Pathsmanship, PsiSurge, PsiScreen, Nexus, Divination
VAR magnakai = ()

// P1: Weaponmastery mastered list (P4 wizards populate; strict checks).
LIST B10WM = WMAxe, WMSword, WMDagger, WMMace, WMQuarterstaff, WMSpear, WMWarhammer, WMBroadsword, WMBow
VAR b10_wm = ()

// P4: wizard undo stacks (7-deep: New 3 + Veteran 7) + Veteran pouch state + Vashna carry.
VAR b10_undo1 = ()
VAR b10_undo2 = ()
VAR b10_undo3 = ()
VAR b10_undo4 = ()
VAR b10_undo5 = ()
VAR b10_undo6 = ()
VAR b10_undo7 = ()
VAR b10_wm_undo1 = ()
VAR b10_wm_undo2 = ()
VAR b10_wm_undo3 = ()
VAR b10_wm_undo4 = ()
VAR b10_wm_undo5 = ()
VAR b10_wm_undo6 = ()
VAR b10_wm_undo7 = ()
VAR b10_safekept = 0
VAR b10_vet_carried = 0
VAR b10_vet_pouch = -1
VAR b10_has_vashna = 0

// P1: state (Bow/ammo + combat flags + timed + circles).
VAR b10_has_bow = 0
VAR b10_arrows = 0
VAR b10_psi_immune = 0
VAR b10_psychic_mult = 1 // P20: psychic bonus x2/x3 (81/254 double/triple, 1 normal)
VAR b10_halve_lloss = 0 // P20: halve LW END losses (172 Jarel-draws-half)
VAR b10_no_shield = 0
VAR b10_no_sword = 0
VAR b10_force_unarmed = 0
VAR b10_venom_mult = 0
VAR b10_win_rounds = 0
VAR b10_unarmed_rounds = 0
VAR b10_no_shield_rounds = 0
VAR b10_circle_applied = 0
// P3: Alether one-combat flag (+2; toolkit alether_active is +4, never reused).
VAR b10_alether_active = 0

// P2: economy + takes + flags (backpack-counted vs Special pocket split).
VAR b10_lune = 0
VAR b10_kika = 0
VAR b10_has_bottle = 0
VAR b10_has_blanket = 0
VAR b10_has_lantern = 0
VAR b10_laumwort = 0
VAR b10_has_bullwhip = 0
VAR b10_has_medal = 0
VAR b10_has_signetring = 0
VAR b10_has_blackkey = 0
VAR b10_has_skeletonkey = 0
VAR b10_has_gorodonthorn = 0
VAR b10_has_quiver = 0
VAR b10_stornlands = 0
VAR b10_stripped = 0
VAR b10_stashed_bow = 0
VAR b10_stashed_arrows = 0
VAR b10_stashed_quiver = 0
VAR b10_stashed_bottle = 0
VAR b10_stashed_blanket = 0
VAR b10_stashed_lantern = 0
VAR b10_stashed_laumwort = 0
VAR b10_stashed_bullwhip = 0
VAR b10_stashed_medal = 0
VAR b10_stashed_signetring = 0
VAR b10_stashed_blackkey = 0
VAR b10_stashed_skeletonkey = 0
VAR b10_stashed_gorodonthorn = 0
VAR b10_stashed_vashna = 0
VAR b10_stashed_weapons = ()
VAR b10_stashed_pack = ()
VAR b10_stashed_special = ()
// tunnel-sweep: win_branch save/restore promoted temp->VAR (temp read in an
// assignment after tunnel return + conditionals crashes inkcpp_cl
// 'Could not find variable'; sect245 restores lw_cs from this)
VAR b10_saved245 = 0

=== function b10_has_disc(d) ===
~ return magnakai ? d

// P2: multi-slot pack (toolkit LIST + meals + b10 backpack VARs; Quiver/Special pocket excluded).
=== function pack_used() ===
~ temp n = LIST_COUNT(pack) + meals
{ b10_has_bottle == 1:
    ~ n = n + 1
}
{ b10_has_blanket == 1:
    ~ n = n + 1
}
{ b10_has_lantern == 1:
    ~ n = n + 1
}
{ b10_laumwort > 0:
    ~ n = n + 1
}
~ return n

=== function add_pack(item) ===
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

=== function b10_circle_cs() ===
~ temp n = 0
{ b10_has_disc(Weaponmastery) and b10_has_disc(Huntmastery):
    ~ n = n + 1
}
{ b10_has_disc(Invisibility) and b10_has_disc(Huntmastery) and b10_has_disc(Pathsmanship):
    ~ n = n + 1
}
{ b10_has_disc(PsiSurge) and b10_has_disc(PsiScreen) and b10_has_disc(Nexus) and b10_has_disc(Divination):
    ~ n = n + 3
}
~ return n

=== function b10_circle_end() ===
~ temp n = 0
{ b10_has_disc(Weaponmastery) and b10_has_disc(Huntmastery):
    ~ n = n + 2
}
{ b10_has_disc(AnimalControl) and b10_has_disc(Curing):
    ~ n = n + 3
}
{ b10_has_disc(Invisibility) and b10_has_disc(Huntmastery) and b10_has_disc(Pathsmanship):
    ~ n = n + 3
}
{ b10_has_disc(PsiSurge) and b10_has_disc(PsiScreen) and b10_has_disc(Nexus) and b10_has_disc(Divination):
    ~ n = n + 3
}
~ return n

=== function b10_apply_circle_end() ===
{ b10_circle_applied != 0:
    ~ return 0
}
~ temp b = b10_circle_end()
{ b > 0:
    ~ lw_end_max = lw_end_max + b
    ~ lw_end = lw_end + b
    ~ b10_circle_applied = b
}
~ return b

=== function b10_revert_circle_end() ===
{ b10_circle_applied == 0:
    ~ return 0
}
~ lw_end_max = lw_end_max - b10_circle_applied
~ lw_end = lw_end - b10_circle_applied
{ lw_end < 1:
    ~ lw_end = 1
}
~ b10_circle_applied = 0
~ return 1

=== function b10_has_fire() ===
{ b10_has_disc(Weaponmastery) and b10_has_disc(Huntmastery):
    ~ return 1
}
~ return 0

=== function b10_has_solaris() ===
{ b10_has_disc(Invisibility) and b10_has_disc(Huntmastery) and b10_has_disc(Pathsmanship):
    ~ return 1
}
~ return 0

=== function b10_has_spirit() ===
{ b10_has_disc(PsiSurge) and b10_has_disc(PsiScreen) and b10_has_disc(Nexus) and b10_has_disc(Divination):
    ~ return 1
}
~ return 0

=== function b10_is_primate() ===
{ LIST_COUNT(magnakai) >= 4:
    ~ return 1
}
~ return 0

=== function b10_is_tutelary() ===
{ LIST_COUNT(magnakai) >= 5:
    ~ return 1
}
~ return 0

=== function b10_is_principalin() ===
{ LIST_COUNT(magnakai) >= 6:
    ~ return 1
}
~ return 0

// ---------- P2: weapons/light/stash helpers ----------

=== function b10_has_1h() ===
{ has_sommerswerd() == 1:
    ~ return 1
}
// P21: Vashna counts 1-hand (Dagger; was ignored rare)
{ b10_has_vashna == 1:
    ~ return 1
}
{ weapons ? Axe or weapons ? Sword or weapons ? Dagger or weapons ? Mace or weapons ? Warhammer or weapons ? BoneSword:
    ~ return 1
}
~ return 0

=== function b10_wm_has_melee() ===
{ has_sommerswerd() == 1 and b10_no_sword == 0:
    { b10_wm ? WMSword or b10_wm ? WMBroadsword:
        ~ return 1
    }
    ~ return 0
}
{ b10_wm ? WMAxe and weapons ? Axe:
    ~ return 1
}
{ b10_wm ? WMSword and weapons ? Sword:
    ~ return 1
}
{ b10_wm ? WMSword and weapons ? BoneSword:
    ~ return 1
}
{ b10_wm ? WMDagger and weapons ? Dagger:
    ~ return 1
}
// P21: Vashna counts Dagger for WM (was ignored rare)
{ b10_wm ? WMDagger and b10_has_vashna == 1:
    ~ return 1
}
{ b10_wm ? WMMace and weapons ? Mace:
    ~ return 1
}
{ b10_wm ? WMQuarterstaff and weapons ? Quarterstaff:
    ~ return 1
}
{ b10_wm ? WMSpear and weapons ? Spear:
    ~ return 1
}
{ b10_wm ? WMWarhammer and weapons ? Warhammer:
    ~ return 1
}
{ b10_wm ? WMBroadsword and weapons ? Broadsword:
    ~ return 1
}
{ (b10_wm ? WMSword or b10_wm ? WMBroadsword) and has_sommerswerd() == 1 and b10_no_sword == 0:
    ~ return 1
}
~ return 0

=== function b10_bonus_weaponmastery() ===
{ b10_has_disc(Weaponmastery) == 0:
    ~ return 0
}
{ b10_force_unarmed == 1:
    ~ return 0
}
{ b10_wm_has_melee() == 1:
    ~ return 3
}
~ return 0

// ---------- P1: Psi-surge / Mindblast (+4/-2 vs +2 free, exclusive) ----------

=== function b10_bonus_psi(immune_mb) ===
{ b10_has_disc(PsiSurge) == 0:
    ~ return 0
}
{ immune_mb == 1 and b10_psi_immune == 1:
    ~ return 0
}
{ immune_mb == 1 and b10_psi_immune == 0:
    { lw_end > 6:
        ~ return 4 * b10_psychic_mult
    }
    ~ return 0
}
{ immune_mb == 0 and b10_psi_immune == 1:
    ~ return 2 * b10_psychic_mult
}
{ immune_mb == 0 and b10_psi_immune == 0:
    { lw_end > 6:
        ~ return 4 * b10_psychic_mult
    }
    ~ return 2 * b10_psychic_mult
}
~ return 0

=== function b10_psi_active(immune_mb) ===
{ b10_has_disc(PsiSurge) == 0:
    ~ return 0
}
{ immune_mb == 1 and b10_psi_immune == 1:
    ~ return 0
}
{ immune_mb == 1 and b10_psi_immune == 0:
    { lw_end > 6:
        ~ return 1
    }
    ~ return 0
}
{ immune_mb == 0 and b10_psi_immune == 1:
    ~ return 0
}
{ immune_mb == 0 and b10_psi_immune == 0:
    { lw_end > 6:
        ~ return 1
    }
    ~ return 0
}
~ return 0

// ---------- P1: effective CS (toolkit base + WM + Psi + circles - suppressions) ----------

=== function b10_effective_cs(immune_mb) ===
~ temp cs = effective_cs(immune_mb)
{ b10_no_shield == 1 and special ? Shield:
    ~ cs = cs - 2
}
{ b10_no_sword == 1 and has_sommerswerd() == 1 and suppress_unarmed == 0:
    ~ cs = cs - 8
}
// P21: Vashna armed (cancel toolkit -4 when Vashna-only; was ignored rare)
{ b10_has_vashna == 1 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
    ~ cs = cs + 4
}
{ b10_force_unarmed == 1:
    { has_sommerswerd() == 1 and b10_no_sword == 0 and suppress_unarmed == 0:
        ~ cs = cs - 8
    }
    { LIST_COUNT(weapons) > 0 or has_sommerswerd() == 1 or special ? MagicSpear or b10_has_vashna == 1:
        ~ cs = cs - 4
    }
}
~ cs = cs + b10_bonus_weaponmastery()
~ cs = cs + b10_bonus_psi(immune_mb)
~ cs = cs + b10_circle_cs()
~ cs = cs + b10_bonus_alether()
// P18: WM gate (was missing, fn14 requires Weaponmastery for -2 vs -4)
{ LIST_COUNT(magnakai) >= 5 and b10_has_disc(Weaponmastery) == 1 and has_sommerswerd() == 0 and special ? MagicSpear == 0 and ((LIST_COUNT(weapons) == 0 and b10_has_vashna == 0) or b10_force_unarmed == 1): // P21: Vashna armed excludes +2 (forced still +2)
    ~ cs = cs + 2
}
~ return cs

// ---------- P1: Bow / ammo (strict held; 0-safe consume) ----------

=== function b10_bow_held() ===
{ b10_has_bow == 1:
    ~ return 1
}
~ return 0

=== function b10_use_arrow() ===
{ b10_arrows > 0:
    ~ b10_arrows = b10_arrows - 1
    ~ return 1
}
~ return 0

// ---------- P1: combat ----------

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
{ lw_dead == 1:
    // P19: clear flags on entry-dead (was result-only, parity with other exits)
    ~ clear_potion()
    ~ clear_alether()
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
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
~ combat_result = ""
- (loop)
~ round = round + 1
{ b10_unarmed_rounds > 0:
    { round <= b10_unarmed_rounds:
        ~ b10_force_unarmed = 1
    - else:
        ~ b10_force_unarmed = 0
    }
}
{ b10_no_shield_rounds > 0:
    { round <= b10_no_shield_rounds:
        ~ b10_no_shield = 1
    - else:
        ~ b10_no_shield = 0
    }
}
~ ratio = b10_effective_cs(immune_mb) - ecs
~ psi_now = b10_psi_active(immune_mb)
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
{ b10_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b10_venom_mult
}
{ b10_halve_lloss == 1 and lloss < 999 and lloss > 0: // P20: 172 halve LW losses (rounded down)
    ~ lloss = INT(lloss / 2)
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
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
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
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b10_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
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
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: temp CS delta first N rounds ----------

=== combat_temp(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds) ===
{ lw_dead == 1:
    // P19: clear flags on entry-dead (was result-only, parity with other exits)
    ~ clear_potion()
    ~ clear_alether()
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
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
~ temp eff_delta = 0
~ combat_result = ""
- (loop)
~ round = round + 1
{ b10_unarmed_rounds > 0:
    { round <= b10_unarmed_rounds:
        ~ b10_force_unarmed = 1
    - else:
        ~ b10_force_unarmed = 0
    }
}
{ b10_no_shield_rounds > 0:
    { round <= b10_no_shield_rounds:
        ~ b10_no_shield = 1
    - else:
        ~ b10_no_shield = 0
    }
}
~ eff_delta = 0
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
~ ratio = b10_effective_cs(immune_mb) + eff_delta - ecs
~ psi_now = b10_psi_active(immune_mb)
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
{ b10_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b10_venom_mult
}
{ b10_halve_lloss == 1 and lloss < 999 and lloss > 0: // P20: 172 halve LW losses (rounded down)
    ~ lloss = INT(lloss / 2)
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
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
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
{ auto == 0:
    // P19: display eff+delta (was eff only, ratio already includes delta)
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b10_effective_cs(immune_mb)+eff_delta} E{lw_end} - {ratio}/{rnt}.**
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
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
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
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: capped (timeout after max_rounds) ----------

=== combat_capped(name, ecs, eend, allow_evade, evade_rounds, immune_mb, max_rounds) ===
{ lw_dead == 1:
    // P19: clear flags on entry-dead (was result-only, parity with other exits)
    ~ clear_potion()
    ~ clear_alether()
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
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
~ temp psi_now = 0
~ temp psi_loss = 0
~ combat_result = ""
- (loop)
~ round = round + 1
{ b10_unarmed_rounds > 0:
    { round <= b10_unarmed_rounds:
        ~ b10_force_unarmed = 1
    - else:
        ~ b10_force_unarmed = 0
    }
}
{ b10_no_shield_rounds > 0:
    { round <= b10_no_shield_rounds:
        ~ b10_no_shield = 1
    - else:
        ~ b10_no_shield = 0
    }
}
~ ratio = b10_effective_cs(immune_mb) - ecs
~ psi_now = b10_psi_active(immune_mb)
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
{ b10_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b10_venom_mult
}
{ b10_halve_lloss == 1 and lloss < 999 and lloss > 0: // P20: 172 halve LW losses (rounded down)
    ~ lloss = INT(lloss / 2)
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
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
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
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b10_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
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
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
    ~ combat_result = "timeout"
    ->->
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ clear_potion()
        ~ clear_alether()
        ~ b10_alether_active = 0 // P3: Alether one-combat clear
        ~ suppress_unarmed = 0
        ~ double_eloss = 0
        ~ b10_psi_immune = 0
        ~ b10_no_shield = 0
        ~ b10_no_sword = 0
        ~ b10_force_unarmed = 0
        ~ b10_venom_mult = 0
        ~ b10_unarmed_rounds = 0
        ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
        ~ combat_result = "timeout"
        ->->
    }
    { round < max_rounds:
        -> loop
    }
+ { round < max_rounds } [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: surprise (free opening rounds ignore LW loss) ----------

=== combat_surprise(name, ecs, eend, allow_evade, evade_rounds, immune_mb, free_rounds) ===
{ lw_dead == 1:
    // P19: clear flags on entry-dead (was result-only, parity with other exits)
    ~ clear_potion()
    ~ clear_alether()
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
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
~ combat_result = ""
- (loop)
~ round = round + 1
{ b10_unarmed_rounds > 0:
    { round <= b10_unarmed_rounds:
        ~ b10_force_unarmed = 1
    - else:
        ~ b10_force_unarmed = 0
    }
}
{ b10_no_shield_rounds > 0:
    { round <= b10_no_shield_rounds:
        ~ b10_no_shield = 1
    - else:
        ~ b10_no_shield = 0
    }
}
~ ratio = b10_effective_cs(immune_mb) - ecs
~ psi_now = b10_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ round <= free_rounds:
    ~ lloss = 0
}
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
{ b10_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b10_venom_mult
}
{ b10_halve_lloss == 1 and lloss < 999 and lloss > 0: // P20: 172 halve LW losses (rounded down)
    ~ lloss = INT(lloss / 2)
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
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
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
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b10_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ clear_potion()
    ~ clear_alether()
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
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
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: win_branch (timed-win via b10_win_rounds, no evade) ----------

=== combat_win_branch(name, ecs, eend, immune_mb, max_rounds) ===
{ lw_dead == 1:
    // P19: clear flags on entry-dead (was result-only, parity with other exits)
    ~ clear_potion()
    ~ clear_alether()
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b10_win_rounds = 0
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
~ temp eff_delta = 0
~ combat_result = ""
- (loop)
~ round = round + 1
{ b10_unarmed_rounds > 0:
    { round <= b10_unarmed_rounds:
        ~ b10_force_unarmed = 1
    - else:
        ~ b10_force_unarmed = 0
    }
}
{ b10_no_shield_rounds > 0:
    { round <= b10_no_shield_rounds:
        ~ b10_no_shield = 1
    - else:
        ~ b10_no_shield = 0
    }
}
~ ratio = b10_effective_cs(immune_mb) - ecs
~ psi_now = b10_psi_active(immune_mb)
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
{ b10_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b10_venom_mult
}
{ b10_halve_lloss == 1 and lloss < 999 and lloss > 0: // P20: 172 halve LW losses (rounded down)
    ~ lloss = INT(lloss / 2)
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
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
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
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b10_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ b10_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b10_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and round >= max_rounds:
    {""}**Still fighting after {max_rounds} rounds.**
    ~ b10_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
    ~ combat_result = "timeout"
    ->->
}
{ auto == 1:
    -> loop
}
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ b10_win_rounds = round
        ~ clear_potion()
        ~ clear_alether()
        ~ b10_alether_active = 0 // P3: Alether one-combat clear
        ~ suppress_unarmed = 0
        ~ double_eloss = 0
        ~ b10_psi_immune = 0
        ~ b10_no_shield = 0
        ~ b10_no_sword = 0
        ~ b10_force_unarmed = 0
        ~ b10_venom_mult = 0
        ~ b10_unarmed_rounds = 0
        ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
        ~ combat_result = "timeout"
        ->->
    }
    { round < max_rounds:
        -> loop
    }
+ { round < max_rounds } [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- Dec 11: win_branch_temp (win_branch + first-N-rounds CS delta; B10 sect28 -3 R1 unless Huntmastery, was whole-fight lw_cs approx) ----------

=== combat_win_branch_temp(name, ecs, eend, immune_mb, max_rounds, cs_delta, temp_rounds) ===
{ lw_dead == 1:
    // P19: clear flags on entry-dead (was result-only, parity with other exits)
    ~ clear_potion()
    ~ clear_alether()
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b10_win_rounds = 0
{ max_rounds < 1:
    ~ max_rounds = 1
}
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
~ temp eff_delta = 0
~ combat_result = ""
- (loop)
~ round = round + 1
{ b10_unarmed_rounds > 0:
    { round <= b10_unarmed_rounds:
        ~ b10_force_unarmed = 1
    - else:
        ~ b10_force_unarmed = 0
    }
}
{ b10_no_shield_rounds > 0:
    { round <= b10_no_shield_rounds:
        ~ b10_no_shield = 1
    - else:
        ~ b10_no_shield = 0
    }
}
~ eff_delta = 0
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
~ ratio = b10_effective_cs(immune_mb) + eff_delta - ecs
~ psi_now = b10_psi_active(immune_mb)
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
{ b10_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b10_venom_mult
}
{ b10_halve_lloss == 1 and lloss < 999 and lloss > 0: // P20: 172 halve LW losses (rounded down)
    ~ lloss = INT(lloss / 2)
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
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - psi_loss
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
{ auto == 0:
    // Dec 11: display eff+delta (was eff only, ratio already includes delta)
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b10_effective_cs(immune_mb)+eff_delta} E{lw_end} - {ratio}/{rnt}.**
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
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ b10_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b10_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and round >= max_rounds:
    {""}**Still fighting after {max_rounds} rounds.**
    ~ b10_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ b10_alether_active = 0 // P3: Alether one-combat clear
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b10_psi_immune = 0
    ~ b10_no_shield = 0
    ~ b10_no_sword = 0
    ~ b10_force_unarmed = 0
    ~ b10_venom_mult = 0
    ~ b10_unarmed_rounds = 0
    ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
    ~ combat_result = "timeout"
    ->->
}
{ auto == 1:
    -> loop
}
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ b10_win_rounds = round
        ~ clear_potion()
        ~ clear_alether()
        ~ b10_alether_active = 0 // P3: Alether one-combat clear
        ~ suppress_unarmed = 0
        ~ double_eloss = 0
        ~ b10_psi_immune = 0
        ~ b10_no_shield = 0
        ~ b10_no_sword = 0
        ~ b10_force_unarmed = 0
        ~ b10_venom_mult = 0
        ~ b10_unarmed_rounds = 0
        ~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
        ~ combat_result = "timeout"
        ->->
    }
    { round < max_rounds:
        -> loop
    }
+ { round < max_rounds } [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P2: weapon/bow offers (2-slot incl Bow) ----------

=== function b10_is_mentora() ===
{ LIST_COUNT(magnakai) >= 7:
    ~ return 1
}
~ return 0

// ---------- P4: wizard helpers (rules-only, engine untouched) ----------
=== function b10_can_undo(page) ===
{ LIST_COUNT(magnakai) == 0:
    ~ return 0
}
{ LIST_COUNT(magnakai) >= 7:
    ~ return 0
}
~ return 1

=== b10_learn(d) ===
~ temp n = LIST_COUNT(magnakai)
{ n == 0:
    ~ b10_undo1 = d
}
{ n == 1:
    ~ b10_undo2 = d
}
{ n == 2:
    ~ b10_undo3 = d
}
{ n == 3:
    ~ b10_undo4 = d
}
{ n == 4:
    ~ b10_undo5 = d
}
{ n == 5:
    ~ b10_undo6 = d
}
{ n == 6:
    ~ b10_undo7 = d
}
~ magnakai += d
->->

=== b10_undo_last_pick ===
~ temp n = LIST_COUNT(magnakai)
{ n == 7:
    ~ magnakai -= b10_undo7
    ~ b10_undo7 = ()
}
{ n == 6:
    ~ magnakai -= b10_undo6
    ~ b10_undo6 = ()
}
{ n == 5:
    ~ magnakai -= b10_undo5
    ~ b10_undo5 = ()
}
{ n == 4:
    ~ magnakai -= b10_undo4
    ~ b10_undo4 = ()
}
{ n == 3:
    ~ magnakai -= b10_undo3
    ~ b10_undo3 = ()
}
{ n == 2:
    ~ magnakai -= b10_undo2
    ~ b10_undo2 = ()
}
{ n == 1:
    ~ magnakai -= b10_undo1
    ~ b10_undo1 = ()
}
->->

=== function b10_wm_can_undo(page) ===
{ LIST_COUNT(b10_wm) == 0:
    ~ return 0
}
{ LIST_COUNT(b10_wm) >= 7:
    ~ return 0
}
~ return 1

=== b10_wm_learn(w) ===
~ temp n = LIST_COUNT(b10_wm)
{ n == 0:
    ~ b10_wm_undo1 = w
}
{ n == 1:
    ~ b10_wm_undo2 = w
}
{ n == 2:
    ~ b10_wm_undo3 = w
}
{ n == 3:
    ~ b10_wm_undo4 = w
}
{ n == 4:
    ~ b10_wm_undo5 = w
}
{ n == 5:
    ~ b10_wm_undo6 = w
}
{ n == 6:
    ~ b10_wm_undo7 = w
}
~ b10_wm += w
->->

=== b10_wm_undo_last_pick ===
~ temp n = LIST_COUNT(b10_wm)
{ n == 7:
    ~ b10_wm -= b10_wm_undo7
    ~ b10_wm_undo7 = ()
}
{ n == 6:
    ~ b10_wm -= b10_wm_undo6
    ~ b10_wm_undo6 = ()
}
{ n == 5:
    ~ b10_wm -= b10_wm_undo5
    ~ b10_wm_undo5 = ()
}
{ n == 4:
    ~ b10_wm -= b10_wm_undo4
    ~ b10_wm_undo4 = ()
}
{ n == 3:
    ~ b10_wm -= b10_wm_undo3
    ~ b10_wm_undo3 = ()
}
{ n == 2:
    ~ b10_wm -= b10_wm_undo2
    ~ b10_wm_undo2 = ()
}
{ n == 1:
    ~ b10_wm -= b10_wm_undo1
    ~ b10_wm_undo1 = ()
}
->->

=== function b10_can_take_bow() ===
{ b10_bow_held() == 1:
    ~ return 0
}
{ b10_weapons_total() >= 2:
    ~ return 0
}
~ return 1

// ---------- P4: character creation (New 3/Superior + WM 3 + kit 5/10, Veteran 7/Mentora + WM 7 + carry) ----------
// Ranks: Superior 3 (New) -> Primate 4 -> Tutelary 5 -> Principalin 6 -> Mentora 7 (B10 Veteran from B9, +1 per Magnakai book).
// New: RNT CS/END/gold + pick 3/10 + WM 3/9 + kit 5/10 (Sword/Bow/Quiver6/Rope/Laumspur1/Lantern/Mace/Meals3/Dagger/Alether1) + circles max + Map/Backpack free + reset b10_alether_active.
// Veteran: CS/END steppers + carried Gold + RNT+10 pouch cap50 safekept + discard Kai + pick 7 fresh + WM 7 + weapons 2 + Bow/Quiver6 + Sommerswerd/Firesphere/Shield/Vashna + Backpack/Bottle/Blanket/Lantern/Laumwort/Lune/Kika/Meals pack-aware + circles max + Map (SkeletonKey excluded).
// Limits: 2 Weapons incl Bow, 8 Backpack incl Meals, 50GC pouch + Lune/Kika side-pouches, Quiver/Vashna pocket-Special. Hunt skip via b10_require_meal (P3), not toolkit.
=== new_character ===
-> choose_path ->
->->

=== choose_path ===
{""}**New hero or Veteran hero from Book 9?**
+ [New hero] **New hero** ->
    ~ veteran_mode = 0
    -> new_character_new ->
    ->->
+ [Veteran hero] **Veteran hero** ->
    ~ veteran_mode = 1
    -> veteran_character ->
    ->->

// Veteran from Book 9: manual carryover, 7 Magnakai fresh (Kai discarded), WM 7, steppers, toggles.
// Ranges: CS 10-19, END base 20-29, Gold carried 0-50 + pouch RNT+10 cap50. Rank Mentora.
=== veteran_character ===
~ disciplines = ()
~ magnakai = ()
~ b10_wm = ()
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
~ b10_undo1 = ()
~ b10_undo2 = ()
~ b10_undo3 = ()
~ b10_undo4 = ()
~ b10_undo5 = ()
~ b10_undo6 = ()
~ b10_undo7 = ()
~ b10_wm_undo1 = ()
~ b10_wm_undo2 = ()
~ b10_wm_undo3 = ()
~ b10_wm_undo4 = ()
~ b10_wm_undo5 = ()
~ b10_wm_undo6 = ()
~ b10_wm_undo7 = ()
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b10_has_bow = 0
~ b10_arrows = 0
~ b10_psi_immune = 0
~ b10_no_shield = 0
~ b10_no_sword = 0
~ b10_force_unarmed = 0
~ b10_venom_mult = 0
~ b10_win_rounds = 0
~ b10_unarmed_rounds = 0
~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
~ b10_circle_applied = 0
~ b10_alether_active = 0
~ b10_lune = 0
~ b10_kika = 0
~ b10_has_bottle = 0
~ b10_has_blanket = 0
~ b10_has_lantern = 0
~ b10_laumwort = 0
~ b10_has_bullwhip = 0
~ b10_has_medal = 0
~ b10_has_signetring = 0
~ b10_has_blackkey = 0
~ b10_has_skeletonkey = 0
~ b10_has_gorodonthorn = 0
~ b10_has_quiver = 0
~ b10_has_vashna = 0
~ b10_stornlands = 0
~ b10_stripped = 0
~ b10_stashed_bow = 0
~ b10_stashed_arrows = 0
~ b10_stashed_quiver = 0
~ b10_stashed_bottle = 0
~ b10_stashed_blanket = 0
~ b10_stashed_lantern = 0
~ b10_stashed_laumwort = 0
~ b10_stashed_bullwhip = 0
~ b10_stashed_medal = 0
~ b10_stashed_signetring = 0
~ b10_stashed_blackkey = 0
~ b10_stashed_skeletonkey = 0
~ b10_stashed_gorodonthorn = 0
~ b10_stashed_vashna = 0
~ b10_stashed_weapons = ()
~ b10_stashed_pack = ()
~ b10_stashed_special = ()
~ b10_safekept = 0
~ b10_vet_carried = 0
~ b10_vet_pouch = -1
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
{""}**Veteran: set base ENDURANCE {lw_end_max} (20-29, circles auto-add).**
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
    ~ b10_vet_carried = gold
    -> vet_gold_pouch
+ [Back] **Back** -> vet_end
- (vet_gold_pouch)
{ b10_vet_pouch == -1:
    ~ b10_vet_pouch = roll_rnt() + 10
}
~ temp pouch = b10_vet_pouch
~ temp total = gold + pouch
~ b10_safekept = 0
{ total > 50:
    ~ b10_safekept = total - 50
    ~ gold = 50
- else:
    ~ gold = total
}
{""}**Pouch RNT+10 = {pouch}. Carried {b10_vet_carried} + pouch = {total}, Pouch {gold}, Safekept {b10_safekept} (max 50, excess at Monastery).**
+ [Keep pouch] **Keep pouch** -> vet_disc
+ [Back to carried] **Back to carried** ->
    ~ gold = b10_vet_carried
    ~ b10_safekept = 0
    -> vet_gold
- (vet_disc)
{ LIST_COUNT(magnakai) >= 7:
    -> vet_disc_review
}
~ b10_revert_circle_end()
{""}**Veteran: choose 7 Magnakai (fresh, Kai discarded, +1 bonus). ({7 - LIST_COUNT(magnakai)} left.) Picked: {magnakai}.**
+ { page == 0 and not b10_has_disc(Weaponmastery) } [Weaponmastery] **Weaponmastery** -> b10_learn(Weaponmastery) -> vet_disc
+ { page == 0 and not b10_has_disc(AnimalControl) } [Animal Control] **Animal Control** -> b10_learn(AnimalControl) -> vet_disc
+ { page == 0 and not b10_has_disc(Curing) } [Curing] **Curing** -> b10_learn(Curing) -> vet_disc
+ { page == 0 and not b10_has_disc(Invisibility) } [Invisibility] **Invisibility** -> b10_learn(Invisibility) -> vet_disc
+ { page == 0 and not b10_has_disc(Huntmastery) } [Huntmastery] **Huntmastery** -> b10_learn(Huntmastery) -> vet_disc
+ { page == 1 and not b10_has_disc(Pathsmanship) } [Pathsmanship] **Pathsmanship** -> b10_learn(Pathsmanship) -> vet_disc
+ { page == 1 and not b10_has_disc(PsiSurge) } [Psi-surge] **Psi-surge** -> b10_learn(PsiSurge) -> vet_disc
+ { page == 1 and not b10_has_disc(PsiScreen) } [Psi-screen] **Psi-screen** -> b10_learn(PsiScreen) -> vet_disc
+ { page == 1 and not b10_has_disc(Nexus) } [Nexus] **Nexus** -> b10_learn(Nexus) -> vet_disc
+ { page == 1 and not b10_has_disc(Divination) } [Divination] **Divination** -> b10_learn(Divination) -> vet_disc
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> vet_disc
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> vet_disc
+ { b10_can_undo(page) == 1 } [Undo last] **Undo last** -> b10_undo_last_pick -> vet_disc
+ [Back to Gold] **Back to Gold** ->
    ~ gold = b10_vet_carried
    ~ b10_safekept = 0
    -> vet_gold
- (vet_disc_review)
{""}**Picked 7: {magnakai}. Kai discarded.**
+ [Keep 7] **Keep 7** -> vet_wm_check
+ [Undo last] **Undo last** -> b10_undo_last_pick -> vet_disc
+ [Back to Gold] **Back to Gold** ->
    ~ gold = b10_vet_carried
    ~ b10_safekept = 0
    -> vet_gold
- (vet_wm_check)
{ b10_has_disc(Weaponmastery):
    -> vet_wm_pick
- else:
    -> vet_weapons
}
- (vet_wm_pick)
{ LIST_COUNT(b10_wm) >= 7:
    -> vet_wm_review
}
{""}**Weaponmastery: choose 7 weapons. ({7 - LIST_COUNT(b10_wm)} left.) Picked: {b10_wm}. Bow gates RNT +3.**
+ { wm_page == 0 and not (b10_wm ? WMAxe) } [Axe] **Axe** -> b10_wm_learn(WMAxe) -> vet_wm_pick
+ { wm_page == 0 and not (b10_wm ? WMSword) } [Sword (covers Bone Sword)] **Sword (covers Bone Sword)** -> b10_wm_learn(WMSword) -> vet_wm_pick
+ { wm_page == 0 and not (b10_wm ? WMDagger) } [Dagger] **Dagger** -> b10_wm_learn(WMDagger) -> vet_wm_pick
+ { wm_page == 0 and not (b10_wm ? WMMace) } [Mace] **Mace** -> b10_wm_learn(WMMace) -> vet_wm_pick
+ { wm_page == 0 and not (b10_wm ? WMQuarterstaff) } [Quarterstaff] **Quarterstaff** -> b10_wm_learn(WMQuarterstaff) -> vet_wm_pick
+ { wm_page == 1 and not (b10_wm ? WMSpear) } [Spear] **Spear** -> b10_wm_learn(WMSpear) -> vet_wm_pick
+ { wm_page == 1 and not (b10_wm ? WMWarhammer) } [Warhammer] **Warhammer** -> b10_wm_learn(WMWarhammer) -> vet_wm_pick
+ { wm_page == 1 and not (b10_wm ? WMBroadsword) } [Broadsword] **Broadsword** -> b10_wm_learn(WMBroadsword) -> vet_wm_pick
+ { wm_page == 1 and not (b10_wm ? WMBow) } [Bow (RNT +3)] **Bow (RNT +3)** -> b10_wm_learn(WMBow) -> vet_wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_wm_pick
+ { b10_wm_can_undo(wm_page) == 1 } [Undo last] **Undo last** -> b10_wm_undo_last_pick -> vet_wm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc
- (vet_wm_review)
{""}**Weaponmastery 7: {b10_wm}.**
+ [Keep weapons] **Keep weapons** -> vet_weapons
+ [Undo last] **Undo last** -> b10_wm_undo_last_pick -> vet_wm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc
- (vet_weapons)
{""}**Veteran: carry up to 2 weapons (Bow counts). ({weapons} Bow {b10_has_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b10_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b10_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b10_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b10_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b10_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b10_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b10_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b10_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b10_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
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
+ { b10_has_bow == 1 or b10_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b10_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b10_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
{ b10_weapons_total() == 0:
    {""}**Warning: no Weapons - empty hands fight at -4 (Bow alone still -4).**
}
{""}**Veteran: carry Quiver (6 Arrows, Special slung)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b10_has_quiver = 1
    ~ b10_arrows = 6
    -> vet_special_sword
+ [No Quiver] **No Quiver** ->
    ~ b10_has_quiver = 0
    ~ b10_arrows = 0
    -> vet_special_sword
+ [Back] **Back** -> vet_bow
- (vet_special_sword)
{""}**Veteran: carry Sommerswerd? (+8 CS, Special-not-Weapon)**
+ [Yes Sommerswerd] **Yes Sommerswerd** ->
    ~ special += Sommerswerd
    -> vet_special_fire
+ [No Sommerswerd] **No Sommerswerd** ->
    ~ special -= Sommerswerd
    -> vet_special_fire
+ [Back] **Back** -> vet_quiver
- (vet_special_fire)
{""}**Veteran: carry Firesphere? (light)**
+ [Yes Firesphere] **Yes Firesphere** ->
    ~ special += Firesphere
    -> vet_special_shield
+ [No Firesphere] **No Firesphere** ->
    ~ special -= Firesphere
    -> vet_special_shield
+ [Back] **Back** -> vet_special_sword
- (vet_special_shield)
{""}**Veteran: carry Shield? (+2 CS)**
+ [Yes Shield] **Yes Shield** ->
    ~ special += Shield
    -> vet_special_vashna
+ [No Shield] **No Shield** ->
    ~ special -= Shield
    -> vet_special_vashna
+ [Back] **Back** -> vet_special_fire
- (vet_special_vashna)
{""}**Veteran: carry Dagger of Vashna? (pocket-Special)**
+ [Yes Vashna] **Yes Vashna** ->
    ~ b10_has_vashna = 1
    -> vet_pack
+ [No Vashna] **No Vashna** ->
    ~ b10_has_vashna = 0
    -> vet_pack
+ [Back] **Back** -> vet_special_shield
- (vet_pack)
{""}**Veteran: carry Backpack?**
+ [Yes Backpack] **Yes Backpack** ->
    ~ has_backpack = 1
    -> vet_pack_bottle
+ [No Backpack] **No Backpack** ->
    ~ has_backpack = 0
    ~ meals = 0
    ~ pack = ()
    ~ laumspur = 0
    ~ healing_potion = 0
    ~ laumspur_potion = 0
    ~ red_laumspur = 0
    ~ b10_has_bottle = 0
    ~ b10_has_blanket = 0
    ~ b10_has_lantern = 0
    ~ b10_laumwort = 0
    -> vet_lune
+ [Back] **Back** -> vet_special_vashna
- (vet_pack_bottle)
{""}**Veteran: carry Bottle of Water? (Backpack)**
+ {has_backpack == 1 and pack_used() + 1 <= 8} [Yes Bottle] **Yes Bottle** ->
    ~ b10_has_bottle = 1
    -> vet_pack_blanket
+ [No Bottle] **No Bottle** ->
    ~ b10_has_bottle = 0
    -> vet_pack_blanket
+ [Back] **Back** -> vet_pack
- (vet_pack_blanket)
{""}**Veteran: carry Blanket? (Backpack)**
+ {has_backpack == 1 and pack_used() + 1 <= 8} [Yes Blanket] **Yes Blanket** ->
    ~ b10_has_blanket = 1
    -> vet_pack_lantern
+ [No Blanket] **No Blanket** ->
    ~ b10_has_blanket = 0
    -> vet_pack_lantern
+ [Back] **Back** -> vet_pack_bottle
- (vet_pack_lantern)
{""}**Veteran: carry Lantern? (Backpack, light)**
+ {has_backpack == 1 and pack_used() + 1 <= 8} [Yes Lantern] **Yes Lantern** ->
    ~ b10_has_lantern = 1
    -> vet_laumwort
+ [No Lantern] **No Lantern** ->
    ~ b10_has_lantern = 0
    -> vet_laumwort
+ [Back] **Back** -> vet_pack_blanket
- (vet_laumwort)
{""}**Veteran: set Laumwort {b10_laumwort} (0-3 doses, 1 Backpack slot).**
+ [Laumwort -3] **Laumwort -3** ->
    ~ b10_laumwort = b10_laumwort - 3
    { b10_laumwort < 0:
        ~ b10_laumwort = 0
    }
    -> vet_laumwort
+ [Laumwort -1] **Laumwort -1** ->
    ~ b10_laumwort = b10_laumwort - 1
    { b10_laumwort < 0:
        ~ b10_laumwort = 0
    }
    -> vet_laumwort
+ {b10_laumwort > 0 or pack_used() < 8} [Laumwort +1] **Laumwort +1** ->
    ~ b10_laumwort = b10_laumwort + 1
    { b10_laumwort > 3:
        ~ b10_laumwort = 3
    }
    -> vet_laumwort
+ {b10_laumwort > 0 or pack_used() < 8} [Laumwort +3] **Laumwort +3** ->
    ~ b10_laumwort = b10_laumwort + 3
    { b10_laumwort > 3:
        ~ b10_laumwort = 3
    }
    -> vet_laumwort
+ [Keep Laumwort] **Keep Laumwort** -> vet_lune
+ [Back] **Back** -> vet_pack_lantern
- (vet_lune)
{""}**Veteran: set Lune {b10_lune} (0-50, side-pouch 4L=1C).**
+ [Lune -5] **Lune -5** ->
    ~ b10_lune = b10_lune - 5
    { b10_lune < 0:
        ~ b10_lune = 0
    }
    -> vet_lune
+ [Lune -1] **Lune -1** ->
    ~ b10_lune = b10_lune - 1
    { b10_lune < 0:
        ~ b10_lune = 0
    }
    -> vet_lune
+ [Lune +1] **Lune +1** ->
    ~ b10_lune = b10_lune + 1
    { b10_lune > 50:
        ~ b10_lune = 50
    }
    -> vet_lune
+ [Lune +5] **Lune +5** ->
    ~ b10_lune = b10_lune + 5
    { b10_lune > 50:
        ~ b10_lune = 50
    }
    -> vet_lune
+ [Keep Lune] **Keep Lune** -> vet_kika
+ [Back] **Back** -> vet_laumwort
- (vet_kika)
{""}**Veteran: set Kika {b10_kika} (0-200, side-pouch 10K=1C).**
+ [Kika -20] **Kika -20** ->
    ~ b10_kika = b10_kika - 20
    { b10_kika < 0:
        ~ b10_kika = 0
    }
    -> vet_kika
+ [Kika -5] **Kika -5** ->
    ~ b10_kika = b10_kika - 5
    { b10_kika < 0:
        ~ b10_kika = 0
    }
    -> vet_kika
+ [Kika +5] **Kika +5** ->
    ~ b10_kika = b10_kika + 5
    { b10_kika > 200:
        ~ b10_kika = 200
    }
    -> vet_kika
+ [Kika +20] **Kika +20** ->
    ~ b10_kika = b10_kika + 20
    { b10_kika > 200:
        ~ b10_kika = 200
    }
    -> vet_kika
+ [Keep Kika] **Keep Kika** -> vet_meals
+ [Back] **Back** -> vet_lune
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
+ [Back] **Back** -> vet_kika
- (vet_meals_nopack)
~ meals = 0
{""}**No Backpack: Meals 0.**
+ [Continue] **Continue** -> vet_review
+ [Back] **Back** -> vet_kika
- (vet_review)
~ b10_revert_circle_end()
~ b10_apply_circle_end()
{""}**Veteran hero ready. Magnakai: {magnakai}. WM {b10_wm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold} (Safekept {b10_safekept}). Weapons {weapons}. Bow {b10_has_bow}. Arrows {b10_arrows}. Bottle {b10_has_bottle}. Blanket {b10_has_blanket}. Lantern {b10_has_lantern}. Laumwort {b10_laumwort}. Lune {b10_lune}. Kika {b10_kika}. Vashna {b10_has_vashna}. Meals {meals}/8, Pack {pack}, Special {special}. Backpack {has_backpack}. Rank Mentora. Kai discarded.**
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ lw_end = lw_end_max
~ special += Map
{""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}, Bow {b10_has_bow}, Arrows {b10_arrows}.**
{""}**Magnakai: {magnakai}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
->->

=== new_character_new ===
~ disciplines = ()
~ magnakai = ()
~ b10_wm = ()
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
~ b10_undo1 = ()
~ b10_undo2 = ()
~ b10_undo3 = ()
~ b10_undo4 = ()
~ b10_undo5 = ()
~ b10_undo6 = ()
~ b10_undo7 = ()
~ b10_wm_undo1 = ()
~ b10_wm_undo2 = ()
~ b10_wm_undo3 = ()
~ b10_wm_undo4 = ()
~ b10_wm_undo5 = ()
~ b10_wm_undo6 = ()
~ b10_wm_undo7 = ()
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
~ b10_has_bow = 0
~ b10_arrows = 0
~ b10_psi_immune = 0
~ b10_no_shield = 0
~ b10_no_sword = 0
~ b10_force_unarmed = 0
~ b10_venom_mult = 0
~ b10_win_rounds = 0
~ b10_unarmed_rounds = 0
~ b10_no_shield_rounds = 0
    ~ b10_psychic_mult = 1 // P20 clear
    ~ b10_halve_lloss = 0 // P20 clear
~ b10_circle_applied = 0
~ b10_alether_active = 0
~ b10_lune = 0
~ b10_kika = 0
~ b10_has_bottle = 0
~ b10_has_blanket = 0
~ b10_has_lantern = 0
~ b10_laumwort = 0
~ b10_has_bullwhip = 0
~ b10_has_medal = 0
~ b10_has_signetring = 0
~ b10_has_blackkey = 0
~ b10_has_skeletonkey = 0
~ b10_has_gorodonthorn = 0
~ b10_has_quiver = 0
~ b10_has_vashna = 0
~ b10_stornlands = 0
~ b10_stripped = 0
~ b10_stashed_bow = 0
~ b10_stashed_arrows = 0
~ b10_stashed_quiver = 0
~ b10_stashed_bottle = 0
~ b10_stashed_blanket = 0
~ b10_stashed_lantern = 0
~ b10_stashed_laumwort = 0
~ b10_stashed_bullwhip = 0
~ b10_stashed_medal = 0
~ b10_stashed_signetring = 0
~ b10_stashed_blackkey = 0
~ b10_stashed_skeletonkey = 0
~ b10_stashed_gorodonthorn = 0
~ b10_stashed_vashna = 0
~ b10_stashed_weapons = ()
~ b10_stashed_pack = ()
~ b10_stashed_special = ()
~ b10_safekept = 0
~ b10_vet_carried = 0
~ b10_vet_pouch = -1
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
+ { page == 0 and not b10_has_disc(Weaponmastery) } [Weaponmastery] **Weaponmastery** -> b10_learn(Weaponmastery) -> pick
+ { page == 0 and not b10_has_disc(AnimalControl) } [Animal Control] **Animal Control** -> b10_learn(AnimalControl) -> pick
+ { page == 0 and not b10_has_disc(Curing) } [Curing] **Curing** -> b10_learn(Curing) -> pick
+ { page == 0 and not b10_has_disc(Invisibility) } [Invisibility] **Invisibility** -> b10_learn(Invisibility) -> pick
+ { page == 0 and not b10_has_disc(Huntmastery) } [Huntmastery] **Huntmastery** -> b10_learn(Huntmastery) -> pick
+ { page == 1 and not b10_has_disc(Pathsmanship) } [Pathsmanship] **Pathsmanship** -> b10_learn(Pathsmanship) -> pick
+ { page == 1 and not b10_has_disc(PsiSurge) } [Psi-surge] **Psi-surge** -> b10_learn(PsiSurge) -> pick
+ { page == 1 and not b10_has_disc(PsiScreen) } [Psi-screen] **Psi-screen** -> b10_learn(PsiScreen) -> pick
+ { page == 1 and not b10_has_disc(Nexus) } [Nexus] **Nexus** -> b10_learn(Nexus) -> pick
+ { page == 1 and not b10_has_disc(Divination) } [Divination] **Divination** -> b10_learn(Divination) -> pick
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> pick
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> pick
+ { b10_can_undo(page) == 1 } [Undo last] **Undo last** -> b10_undo_last_pick -> pick
- (review)
{""}**Picked 3: {magnakai}.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b10_undo_last_pick -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b10_has_disc(Weaponmastery):
    -> wm_pick
- else:
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b10_wm) >= 3:
    -> wm_review
}
{""}**Weaponmastery: choose 3 weapons. ({3 - LIST_COUNT(b10_wm)} left.) Picked: {b10_wm}. Bow gates RNT +3.**
+ { wm_page == 0 and not (b10_wm ? WMAxe) } [Axe] **Axe** -> b10_wm_learn(WMAxe) -> wm_pick
+ { wm_page == 0 and not (b10_wm ? WMSword) } [Sword (covers Bone Sword)] **Sword (covers Bone Sword)** -> b10_wm_learn(WMSword) -> wm_pick
+ { wm_page == 0 and not (b10_wm ? WMDagger) } [Dagger] **Dagger** -> b10_wm_learn(WMDagger) -> wm_pick
+ { wm_page == 0 and not (b10_wm ? WMMace) } [Mace] **Mace** -> b10_wm_learn(WMMace) -> wm_pick
+ { wm_page == 0 and not (b10_wm ? WMQuarterstaff) } [Quarterstaff] **Quarterstaff** -> b10_wm_learn(WMQuarterstaff) -> wm_pick
+ { wm_page == 1 and not (b10_wm ? WMSpear) } [Spear] **Spear** -> b10_wm_learn(WMSpear) -> wm_pick
+ { wm_page == 1 and not (b10_wm ? WMWarhammer) } [Warhammer] **Warhammer** -> b10_wm_learn(WMWarhammer) -> wm_pick
+ { wm_page == 1 and not (b10_wm ? WMBroadsword) } [Broadsword] **Broadsword** -> b10_wm_learn(WMBroadsword) -> wm_pick
+ { wm_page == 1 and not (b10_wm ? WMBow) } [Bow (RNT +3)] **Bow (RNT +3)** -> b10_wm_learn(WMBow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ { b10_wm_can_undo(wm_page) == 1 } [Undo last] **Undo last** -> b10_wm_undo_last_pick -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Weaponmastery 3: {b10_wm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b10_wm_undo_last_pick -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b10_revert_circle_end()
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ potion_active = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b10_has_bow = 0
~ b10_arrows = 0
~ b10_has_quiver = 0
~ b10_alether_active = 0
~ b10_has_bottle = 0
~ b10_has_blanket = 0
~ b10_has_lantern = 0
~ b10_laumwort = 0
~ b10_has_bullwhip = 0
~ b10_has_medal = 0
~ b10_has_signetring = 0
~ b10_has_blackkey = 0
~ b10_has_skeletonkey = 0
~ b10_has_gorodonthorn = 0
~ b10_has_vashna = 0
~ b10_stornlands = 0
~ b10_lune = 0
~ b10_kika = 0
~ kit_picks = 0
~ kit_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 5:
    -> armoury_done
}
{""}**Outfitting: take up to 5 ({5 - kit_picks} left). Weapons {weapons}. Bow {b10_has_bow}. Arrows {b10_arrows}. Meals {meals}. Pack {pack}. Special {special}.**
+ { kit_page == 0 and not (weapons ? Sword) and b10_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Mace) and b10_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Dagger) and b10_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b10_can_take_bow() == 1 } [Bow] **Bow** ->
    ~ b10_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b10_has_quiver == 0 } [Quiver (6 Arrows)] **Quiver (6 Arrows)** ->
    ~ b10_has_quiver = 1
    ~ b10_arrows = 6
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
+ { kit_page == 2 and b10_has_lantern == 0 and pack_used() + 1 <= 8 } [Lantern] **Lantern** ->
    ~ b10_has_lantern = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 2 and meals == 0 and pack_used() + 3 <= 8 } [3 Meals] **3 Meals** ->
    ~ add_meals(3)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 2 and pack ? AletherPotion == 0 and pack_used() + 1 <= 8 } [Alether Potion (1 dose)] **Alether Potion (1 dose)** ->
    ~ add_pack(AletherPotion)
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
{ b10_has_bow == 1 and b10_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - find Quiver in adventure.**
}
~ b10_revert_circle_end()
~ b10_apply_circle_end()
{""}**Outfitting done. You keep a Backpack and a Map of Ghatan. Rank Kai Master Superior.**
{""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}, Bow {b10_has_bow}, Arrows {b10_arrows}.**
{""}**Magnakai: {magnakai}. WM {b10_wm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
+ [Keep hero] **Keep hero** ->->
+ {kit_picks < 5} [Back to outfitting] **Back to outfitting** -> armoury_pick
+ {kit_picks > 0} [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new

// ---------- P2: weapons/light/meal/stash helpers ----------

=== function b10_weapons_total() ===
~ return LIST_COUNT(weapons) + b10_has_bow

=== function b10_remove_one_weapon() ===
{ LIST_COUNT(weapons) == 0 and b10_has_bow == 0 and special ? MagicSpear == 0:
    ~ return 0
}
{ weapons ? Axe and not (b10_has_disc(Weaponmastery) and b10_wm ? WMAxe):
    ~ weapons -= Axe
    ~ return 1
}
{ weapons ? Dagger and not (b10_has_disc(Weaponmastery) and b10_wm ? WMDagger):
    ~ weapons -= Dagger
    ~ return 1
}
{ weapons ? Mace and not (b10_has_disc(Weaponmastery) and b10_wm ? WMMace):
    ~ weapons -= Mace
    ~ return 1
}
{ weapons ? Quarterstaff and not (b10_has_disc(Weaponmastery) and b10_wm ? WMQuarterstaff):
    ~ weapons -= Quarterstaff
    ~ return 1
}
{ weapons ? Spear and not (b10_has_disc(Weaponmastery) and b10_wm ? WMSpear):
    ~ weapons -= Spear
    ~ return 1
}
{ weapons ? Warhammer and not (b10_has_disc(Weaponmastery) and b10_wm ? WMWarhammer):
    ~ weapons -= Warhammer
    ~ return 1
}
{ weapons ? Sword and not (b10_has_disc(Weaponmastery) and b10_wm ? WMSword):
    ~ weapons -= Sword
    ~ return 1
}
{ weapons ? Broadsword and not (b10_has_disc(Weaponmastery) and b10_wm ? WMBroadsword):
    ~ weapons -= Broadsword
    ~ return 1
}
{ weapons ? BoneSword and not (b10_has_disc(Weaponmastery) and b10_wm ? WMSword):
    ~ weapons -= BoneSword
    ~ return 1
}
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
{ b10_has_bow == 1:
    ~ b10_has_bow = 0
    ~ return 1
}
{ special ? MagicSpear:
    ~ special -= MagicSpear
    ~ return 1
}
~ return 0

=== function b10_remove_one_pack_item() ===
{ pack ? Rope:
    ~ pack -= Rope
    ~ return 1
}
{ pack ? Flask:
    ~ pack -= Flask
    ~ return 1
}
{ pack ? Torch:
    ~ pack -= Torch
    ~ return 1
}
{ pack ? Tinderbox:
    ~ pack -= Tinderbox
    ~ return 1
}
{ pack ? Key:
    ~ pack -= Key
    ~ return 1
}
{ pack ? Scroll:
    ~ pack -= Scroll
    ~ return 1
}
{ pack ? Gem:
    ~ pack -= Gem
    ~ return 1
}
{ pack ? Amulet:
    ~ pack -= Amulet
    ~ return 1
}
{ pack ? Herbs:
    ~ pack -= Herbs
    ~ return 1
}
{ pack ? CrystalStar:
    ~ pack -= CrystalStar
    ~ return 1
}
{ pack ? Potion:
    ~ pack -= Potion
    ~ return 1
}
{ pack ? LaumspurPotion:
    ~ pack -= LaumspurPotion
    ~ laumspur_potion = 0
    ~ return 1
}
// P3: AletherPotion removable (kit Backpack 1 dose; was stranded vs 43/265/340).
{ pack ? AletherPotion:
    ~ pack -= AletherPotion
    ~ return 1
}
{ b10_has_bottle == 1:
    ~ b10_has_bottle = 0
    ~ return 1
}
{ b10_has_blanket == 1:
    ~ b10_has_blanket = 0
    ~ return 1
}
{ b10_has_lantern == 1:
    ~ b10_has_lantern = 0
    ~ return 1
}
{ b10_laumwort > 0:
    ~ b10_laumwort = 0
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
~ return 0

=== function b10_has_light() ===
{ special ? Firesphere:
    ~ return 1
}
{ b10_has_lantern == 1:
    ~ return 1
}
{ pack ? Torch and pack ? Tinderbox:
    ~ return 1
}
~ return 0

// Hunt-first meal (equipmnt: Huntmastery never ticks off a Meal when instructed).
// Laumwort fallback: 1 dose +2 END capped (meal-equivalent).
// Returns 3=laumwort 2=hunted 1=ate 0=starved(-3).
=== function b10_require_meal() ===
{ b10_has_disc(Huntmastery):
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ b10_laumwort > 0:
    ~ b10_laumwort = b10_laumwort - 1
    ~ lw_end = lw_end + 2
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    ~ return 3
}
~ lw_end = lw_end - 3
~ check_death()
~ return 0

// ---------- P3: meal/heal (Curing tick + Hunt/plain meals + Laumspur +4 win-only + Alether +2 pre-combat) ----------
// Toolkit require_meal Laumspur-fallback inert B10 (Herbs/laumspur never granted; Laumspur is LaumspurPotion kit 1 dose).
// Toolkit alether_active (+4) never reused B10 (B10 Alether is +2); b10_alether_active owns the bonus.

// Alether +2 CS this combat (equipmnt: swallowed immediately prior, lasts one combat, 1 dose).
=== function b10_bonus_alether() ===
{ b10_alether_active == 1:
    ~ return 2
}
~ return 0

// Curing +1 per non-combat section (discplnz; fought==0 only; dead/full/disc guards).
=== function b10_curing_tick(fought) ===
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b10_has_disc(Curing) == 0:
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

// Plain meal (no Hunt exemption; Meal else Laumwort 1 dose +2 capped else -3).
// Returns 3=laumwort 1=ate 0=starved(-3). Provided for pattern completeness;
// all 10 B10 meal sids are wilderness Hunt-exempt (equipmnt universal + discplnz
// even-wasteland), so P3 uses b10_require_meal() everywhere; plain unused.
=== function b10_require_meal_plain() ===
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ b10_laumwort > 0:
    ~ b10_laumwort = b10_laumwort - 1
    ~ lw_end = lw_end + 2
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    ~ return 3
}
~ lw_end = lw_end - 3
~ check_death()
~ return 0

// Laumspur Potion +4 (kit 1 dose Backpack; equipmnt after-combat only, never pre-combat).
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
// P3: post-combat only (win-only caller gates). Do not offer pre-combat.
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

// Alether Potion +2 CS one combat (kit 1 dose Backpack; equipmnt immediately-prior only).
=== function b10_swallow_alether() ===
{ lw_dead == 1:
    ~ return 0
}
{ b10_alether_active == 1:
    ~ return 0
}
{ pack ? AletherPotion == 0:
    ~ return 0
}
~ pack -= AletherPotion
~ b10_alether_active = 1
~ return 1

=== offer_b10_alether ===
// P3: pre-combat only (generic sweep inserts before every combat call).
{ lw_dead == 1:
    ->->
}
{ pack ? AletherPotion == 0:
    ->->
}
{ b10_alether_active == 1:
    ->->
}
+ [Swallow Alether] **Swallow Alether** ->
    ~ b10_swallow_alether()
    {""}**Swallowed Alether (+2 CS this combat).**
    ->->
+ [Keep Alether] **Keep Alether** ->
    ->->

// Stash pattern (B09 parity). B10 has no mass-confiscation section; provided for
// pattern completeness, currently unused by any section knot.
=== function b10_stash_all() ===
{ b10_stripped == 1:
    ~ return 0
}
~ b10_stashed_weapons = weapons
~ b10_stashed_pack = pack
~ b10_stashed_special = special
~ b10_stashed_bow = b10_has_bow
~ b10_stashed_arrows = b10_arrows
~ b10_stashed_quiver = b10_has_quiver
~ b10_stashed_bottle = b10_has_bottle
~ b10_stashed_blanket = b10_has_blanket
~ b10_stashed_lantern = b10_has_lantern
~ b10_stashed_laumwort = b10_laumwort
~ b10_stashed_bullwhip = b10_has_bullwhip
~ b10_stashed_medal = b10_has_medal
~ b10_stashed_signetring = b10_has_signetring
~ b10_stashed_blackkey = b10_has_blackkey
~ b10_stashed_skeletonkey = b10_has_skeletonkey
~ b10_stashed_gorodonthorn = b10_has_gorodonthorn
~ b10_stashed_vashna = b10_has_vashna
~ weapons = ()
~ pack = ()
~ special = ()
~ b10_has_bow = 0
~ b10_arrows = 0
~ b10_has_quiver = 0
~ b10_has_bottle = 0
~ b10_has_blanket = 0
~ b10_has_lantern = 0
~ b10_laumwort = 0
~ b10_has_bullwhip = 0
~ b10_has_medal = 0
~ b10_has_signetring = 0
~ b10_has_blackkey = 0
~ b10_has_skeletonkey = 0
~ b10_has_gorodonthorn = 0
~ b10_has_vashna = 0
~ b10_stripped = 1
~ return 1

=== function b10_restore_all() ===
{ b10_stripped == 0:
    ~ return 0
}
~ weapons = weapons + b10_stashed_weapons
~ pack = pack + b10_stashed_pack
~ special = special + b10_stashed_special
{ b10_stashed_bow == 1:
    ~ b10_has_bow = 1
}
~ b10_arrows = b10_arrows + b10_stashed_arrows
{ b10_stashed_quiver == 1:
    ~ b10_has_quiver = 1
}
{ b10_stashed_bottle == 1:
    ~ b10_has_bottle = 1
}
{ b10_stashed_blanket == 1:
    ~ b10_has_blanket = 1
}
{ b10_stashed_lantern == 1:
    ~ b10_has_lantern = 1
}
~ b10_laumwort = b10_laumwort + b10_stashed_laumwort
{ b10_stashed_bullwhip == 1:
    ~ b10_has_bullwhip = 1
}
{ b10_stashed_medal == 1:
    ~ b10_has_medal = 1
}
{ b10_stashed_signetring == 1:
    ~ b10_has_signetring = 1
}
{ b10_stashed_blackkey == 1:
    ~ b10_has_blackkey = 1
}
{ b10_stashed_skeletonkey == 1:
    ~ b10_has_skeletonkey = 1
}
{ b10_stashed_gorodonthorn == 1:
    ~ b10_has_gorodonthorn = 1
}
{ b10_stashed_vashna == 1:
    ~ b10_has_vashna = 1
}
~ b10_stashed_weapons = ()
~ b10_stashed_pack = ()
~ b10_stashed_special = ()
~ b10_stashed_bow = 0
~ b10_stashed_arrows = 0
~ b10_stashed_quiver = 0
~ b10_stashed_bottle = 0
~ b10_stashed_blanket = 0
~ b10_stashed_lantern = 0
~ b10_stashed_laumwort = 0
~ b10_stashed_bullwhip = 0
~ b10_stashed_medal = 0
~ b10_stashed_signetring = 0
~ b10_stashed_blackkey = 0
~ b10_stashed_skeletonkey = 0
~ b10_stashed_gorodonthorn = 0
~ b10_stashed_vashna = 0
~ b10_stripped = 0
~ return 1

// ---------- P2: weapon/bow offers (2-slot incl Bow) ----------

=== b10_offer_weapon(w) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
+ { b10_weapons_total() < 2 } [Take {w}] **Take {w}** ->
    ~ add_weapon(w)
    {""}**Took {w}. Weapons: {weapons}.**
    ->->
+ { b10_weapons_total() >= 2 and weapons ? Axe } [Swap Axe] **Swap Axe** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { b10_weapons_total() >= 2 and weapons ? Sword } [Swap Sword] **Swap Sword** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { b10_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger] **Swap Dagger** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { b10_weapons_total() >= 2 and weapons ? Mace } [Swap Mace] **Swap Mace** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { b10_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff] **Swap Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { b10_weapons_total() >= 2 and weapons ? Spear } [Swap Spear] **Swap Spear** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { b10_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer] **Swap Warhammer** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { b10_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword] **Swap Broadsword** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { b10_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword] **Swap BoneSword** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ { b10_weapons_total() >= 2 and b10_has_bow == 1 } [Swap Bow] **Swap Bow** ->
    ~ b10_has_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Bow for {w}. Weapons: {weapons}.**
    ->->
+ [Leave Weapon] **Leave Weapon** ->
    ->->

=== b10_offer_bow ===
{ lw_dead == 1:
    ->->
}
{ b10_has_bow == 1:
    ->->
}
+ { b10_weapons_total() < 2 } [Take Bow] **Take Bow** ->
    ~ b10_has_bow = 1
    {""}**Took Bow.**
    ->->
+ { b10_weapons_total() >= 2 and weapons ? Axe } [Swap Axe] **Swap Axe** ->
    ~ drop_weapon(Axe)
    ~ b10_has_bow = 1
    {""}**Swapped Axe for Bow.**
    ->->
+ { b10_weapons_total() >= 2 and weapons ? Sword } [Swap Sword] **Swap Sword** ->
    ~ drop_weapon(Sword)
    ~ b10_has_bow = 1
    {""}**Swapped Sword for Bow.**
    ->->
+ { b10_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger] **Swap Dagger** ->
    ~ drop_weapon(Dagger)
    ~ b10_has_bow = 1
    {""}**Swapped Dagger for Bow.**
    ->->
+ { b10_weapons_total() >= 2 and weapons ? Mace } [Swap Mace] **Swap Mace** ->
    ~ drop_weapon(Mace)
    ~ b10_has_bow = 1
    {""}**Swapped Mace for Bow.**
    ->->
+ { b10_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff] **Swap Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    ~ b10_has_bow = 1
    {""}**Swapped Quarterstaff for Bow.**
    ->->
+ { b10_weapons_total() >= 2 and weapons ? Spear } [Swap Spear] **Swap Spear** ->
    ~ drop_weapon(Spear)
    ~ b10_has_bow = 1
    {""}**Swapped Spear for Bow.**
    ->->
+ { b10_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer] **Swap Warhammer** ->
    ~ drop_weapon(Warhammer)
    ~ b10_has_bow = 1
    {""}**Swapped Warhammer for Bow.**
    ->->
+ { b10_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword] **Swap Broadsword** ->
    ~ drop_weapon(Broadsword)
    ~ b10_has_bow = 1
    {""}**Swapped Broadsword for Bow.**
    ->->
+ { b10_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword] **Swap BoneSword** ->
    ~ drop_weapon(BoneSword)
    ~ b10_has_bow = 1
    {""}**Swapped BoneSword for Bow.**
    ->->
+ [Leave Bow] **Leave Bow** ->
    ->->
