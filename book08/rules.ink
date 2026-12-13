// rules.ink - Book 08 per-book extensions + character-creation wizard(s).
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// P1: real combat (B6 port: combat/capped/surprise/temp/win_branch/rnt_trap) + b8_effective_cs (Weaponmastery+3/Psi/circles/Shield gates) + Bow RNT helper + Hunt/Nexus hooks + Resistance/venom/surprise/timed/Adgana. P2 bulk done (gold/item/nav/meal/shops); P11 review. // P11: comment fix
// P0 pack_used/add_pack kept (single-slot, P2 multi-VAR). P4: New/Veteran wizards (New 3/Superior + kit 5/10, Veteran 5/Tutelary + WM5, WM strict, circles max, Bow strict).

// P0: Magnakai disciplines (Kai-10 mastered, engine Disciplines untouched).
LIST Magnakai = Weaponmastery, AnimalControl, Curing, Invisibility, Huntmastery, Pathsmanship, PsiSurge, PsiScreen, Nexus, Divination
VAR magnakai = ()
=== function b8_has_disc(d) ===
~ return magnakai ? d

// ---------- Book08 P4: Weaponmastery mastered + wizard state ----------
// B8WM mastered list (New Superior picks 3, Veteran Tutelary picks 5; +1 per Magnakai book). WMSword covers BoneSword + Sommerswerd.
// WMBow gates RNT +3 strict (replaces P1 assume-Bow).
LIST B8WM = WMAxe, WMSword, WMDagger, WMMace, WMQuarterstaff, WMSpear, WMWarhammer, WMBroadsword, WMBow
VAR b8_wm = ()
VAR b8_undo1 = ()
VAR b8_undo2 = ()
VAR b8_undo3 = ()
VAR b8_undo4 = ()
VAR b8_undo5 = ()
VAR b8_wm_undo1 = ()
VAR b8_wm_undo2 = ()
VAR b8_wm_undo3 = ()
VAR b8_wm_undo4 = ()
VAR b8_wm_undo5 = ()
VAR b8_circle_applied = 0
VAR b8_safekept = 0
VAR b8_vet_carried = 0
VAR b8_vet_pouch = -1

// ---------- Book08 P1: state ----------
VAR b8_has_bow = 0
VAR b8_arrows = 0
VAR b8_psi_immune = 0
VAR b8_no_shield = 0
VAR b8_no_sword = 0
VAR b8_force_unarmed = 0
VAR b8_no_2h = 0 // P12 reserved (0 sets B8; B6-port 2H gate unused)
VAR b8_venom_mult = 0
VAR b8_round_drain = 0
VAR b8_double_enemy = 0 // P12 reserved (0 sets B8; double via toolkit double_eloss Sword-gated)
VAR b8_evade_max = 0 // P12 reserved (0 sets B8; evades use fixed rounds)
VAR b8_win_rounds = 0
VAR b8_adgana_doses = 0
VAR b8_adgana_active = 0
VAR b8_mace_bonus = 0 // P12 reserved (0 sets B8; B7-port Mace bonus; B8 Mace is 242-swap Special only) // P11: comment fix
VAR b8_adgana_used = 0
VAR b8_has_blanket = 0
VAR b8_has_robe = 0
VAR b8_has_towel = 0 // P13 reserved (no setter, 0 source hits B8)
VAR b8_psi_mult = 1
VAR b8_half_lloss = 0
VAR b8_ignore_first_eloss = 0
VAR b8_ignore_first_lloss = 0
VAR b8_unarmed_rounds = 0
VAR b8_cs_penalty71 = 0 // P13: write-only marker (71 -5CS inline; future -3 out-of-scope)
// B8 items (Backpack VARs count in pack_used; pocket-Specials do not)
VAR b8_has_pass = 0
VAR b8_has_lodestone = 0
VAR b8_has_grey_ring = 0
VAR b8_has_silver_bow = 0
VAR b8_has_silver_box = 0
VAR b8_silver_sacks = 0
VAR b8_has_tincture = 0
VAR b8_has_oede = 0
VAR b8_has_alether = 0
VAR b8_has_rendalim = 0
VAR b8_has_bowcase_wood = 0
VAR b8_has_bowcase_leather = 0
VAR b8_has_guards = 0
VAR b8_has_bowstring = 0
VAR b8_has_herdos = 0 // P12 reserved (write-only; B7 carry flag, 0 reads B8)
VAR b8_has_vial = 0
VAR b8_has_scroll = 0
VAR b8_has_tharro_map = 0
VAR b8_met_jako = 0 // P10: story flag (262 meet, 130 recall)
VAR b8_has_flask = 0
VAR b8_flask_draughts = 0

// ---------- Book08 P1: Lore-circles ----------
// Fire WM+Hunt +1/+2; Light Animal+Curing +0/+3; Solaris Invis+Hunt+Path +1/+3; Spirit Psi+Psi+Nexus+Div +3/+3.
=== function b8_circle_cs() ===
~ temp n = 0
{ b8_has_disc(Weaponmastery) and b8_has_disc(Huntmastery):
    ~ n = n + 1
}
{ b8_has_disc(Invisibility) and b8_has_disc(Huntmastery) and b8_has_disc(Pathsmanship):
    ~ n = n + 1
}
{ b8_has_disc(PsiSurge) and b8_has_disc(PsiScreen) and b8_has_disc(Nexus) and b8_has_disc(Divination):
    ~ n = n + 3
}
~ return n

=== function b8_circle_end() ===
~ temp n = 0
{ b8_has_disc(Weaponmastery) and b8_has_disc(Huntmastery):
    ~ n = n + 2
}
{ b8_has_disc(AnimalControl) and b8_has_disc(Curing):
    ~ n = n + 3
}
{ b8_has_disc(Invisibility) and b8_has_disc(Huntmastery) and b8_has_disc(Pathsmanship):
    ~ n = n + 3
}
{ b8_has_disc(PsiSurge) and b8_has_disc(PsiScreen) and b8_has_disc(Nexus) and b8_has_disc(Divination):
    ~ n = n + 3
}
~ return n

=== function b8_apply_circle_end() ===
// P4: idempotent via b8_circle_applied (revert before re-apply on Back loops). Raises max (lorecrcl additions to basic).
{ b8_circle_applied != 0:
    ~ return 0
}
~ temp b = b8_circle_end()
{ b > 0:
    ~ lw_end_max = lw_end_max + b
    ~ lw_end = lw_end + b
    ~ b8_circle_applied = b
}
~ return b

=== function b8_revert_circle_end() ===
// P4: revert circles END (Back-loop hygiene, finish_kit/vet_disc entry + review idempotent).
{ b8_circle_applied == 0:
    ~ return 0
}
~ lw_end_max = lw_end_max - b8_circle_applied
~ lw_end = lw_end - b8_circle_applied
{ lw_end < 1:
    ~ lw_end = 1
}
~ b8_circle_applied = 0
~ return 1

// ---------- Book08 P1: Weaponmastery +3 (P4 strict) ----------
// P4: mastered strict (replaces P1 assume-any). Melee +3 iff held weapon matches b8_wm (Sword covers Bone/Sommerswerd; Bow alone still -4 toolkit).
=== function b8_has_1h() ===
{ has_sommerswerd() == 1:
    ~ return 1
}
{ weapons ? Axe or weapons ? Sword or weapons ? Dagger or weapons ? Mace or weapons ? Warhammer or weapons ? BoneSword:
    ~ return 1
}
~ return 0

// P13 reserved (0 calls B8; sections use b8_wm ? WMBow inline).
=== function b8_wm_has_bow() ===
{ b8_wm ? WMBow:
    ~ return 1
}
~ return 0

=== function b8_wm_has_melee() ===
// P4: mastered melee held? Sword covers BoneSword/Sommerswerd. Sword wielded blocks non-Sword WM (one-weapon, B2 precedent).
{ has_sommerswerd() == 1 and b8_no_sword == 0:
    { b8_wm ? WMSword or b8_wm ? WMBroadsword:
        ~ return 1
    }
    ~ return 0
}
{ b8_wm ? WMAxe and weapons ? Axe:
    ~ return 1
}
{ b8_wm ? WMSword and weapons ? Sword:
    ~ return 1
}
{ b8_wm ? WMSword and weapons ? BoneSword:
    ~ return 1
}
{ b8_wm ? WMDagger and weapons ? Dagger:
    ~ return 1
}
{ b8_wm ? WMMace and weapons ? Mace:
    ~ return 1
}
{ b8_wm ? WMQuarterstaff and weapons ? Quarterstaff:
    ~ return 1
}
{ b8_wm ? WMSpear and weapons ? Spear:
    ~ return 1
}
{ b8_wm ? WMWarhammer and weapons ? Warhammer:
    ~ return 1
}
{ b8_wm ? WMBroadsword and weapons ? Broadsword:
    ~ return 1
}
{ (b8_wm ? WMSword or b8_wm ? WMBroadsword) and has_sommerswerd() == 1 and b8_no_sword == 0:
    ~ return 1
}
~ return 0

=== function b8_bonus_weaponmastery() ===
{ b8_has_disc(Weaponmastery) == 0:
    ~ return 0
}
{ b8_force_unarmed == 1:
    ~ return 0
}
{ b8_no_2h == 1 and b8_has_1h() == 0:
    ~ return 0
}
{ b8_wm_has_melee() == 1:
    ~ return 3
}
~ return 0

// ---------- Book08 P1: Psi-surge / Mindblast ----------
// PsiSurge discipline gives Psi-surge +4/-2END per round (needs END>6, not immune) exclusive with Mindblast +2 free (needs not immune). Per-enemy immune via immune_mb (Mindblast) + b8_psi_immune (Psi-surge caller flag).
=== function b8_bonus_psi(immune_mb) ===
{ b8_has_disc(PsiSurge) == 0:
    ~ return 0
}
{ immune_mb == 1 and b8_psi_immune == 1:
    ~ return 0
}
{ immune_mb == 1 and b8_psi_immune == 0:
    { lw_end > 6:
        ~ return 4 * b8_psi_mult
    }
    ~ return 0
}
{ immune_mb == 0 and b8_psi_immune == 1:
    ~ return 2 * b8_psi_mult
}
{ immune_mb == 0 and b8_psi_immune == 0:
    { lw_end > 6:
        ~ return 4 * b8_psi_mult
    }
    ~ return 2 * b8_psi_mult
}
~ return 0

=== function b8_psi_active(immune_mb) ===
// P10: cost whenever Psi-surge bonus live (mult-independent; x3 pays -2/R).
{ b8_has_disc(PsiSurge) == 0:
    ~ return 0
}
{ immune_mb == 1 and b8_psi_immune == 1:
    ~ return 0
}
{ immune_mb == 1 and b8_psi_immune == 0:
    { lw_end > 6:
        ~ return 1
    }
    ~ return 0
}
{ immune_mb == 0 and b8_psi_immune == 1:
    ~ return 0
}
{ immune_mb == 0 and b8_psi_immune == 0:
    { lw_end > 6:
        ~ return 1
    }
    ~ return 0
}
~ return 0

// ---------- Book08 P1: Adgana ----------
// 129 dose: +6 first combat used, +3 later combats (single B8 dose, later is future-book). Addiction RNT 0-1 -> permanent -4 basic END after a won combat.
=== function b8_bonus_adgana() ===
{ b8_adgana_active == 1 and b8_adgana_used == 0:
    ~ return 6
}
{ b8_adgana_active == 1:
    ~ return 3
}
~ return 0

=== function b8_adgana_check() ===
{ b8_adgana_active == 0:
    ~ return 0
}
~ b8_adgana_active = 0
~ b8_adgana_used = b8_adgana_used + 1
~ temp save = roll_rnt()
{ save <= 1:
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

// ---------- Book08 P1: effective CS ----------
// Base toolkit effective_cs (Kai inert B8: disciplines empty; Shield/Sword/Unarmed live) + Magnakai Weaponmastery+3 + Psi/Mindblast + Circles + Adgana, minus per-combat suppressions.
=== function b8_effective_cs(immune_mb) ===
~ temp cs = effective_cs(immune_mb)
// P11: Alether +2 B8 (toolkit bonus_alether +4; correct -2 when active).
{ alether_active == 1:
    ~ cs = cs - 2
}
{ b8_no_shield == 1 and special ? Shield:
    ~ cs = cs - 2
}
{ b8_no_sword == 1 and has_sommerswerd() == 1 and suppress_unarmed == 0:
    ~ cs = cs - 8
}
{ b8_force_unarmed == 1:
    { has_sommerswerd() == 1 and b8_no_sword == 0 and suppress_unarmed == 0:
        ~ cs = cs - 8
    }
    { LIST_COUNT(weapons) > 0 or has_sommerswerd() == 1:
        ~ cs = cs - 4
    }
}
{ b8_no_2h == 1 and b8_has_1h() == 0:
    { LIST_COUNT(weapons) > 0:
        ~ cs = cs - 4
    }
}
~ cs = cs + b8_bonus_weaponmastery()
~ cs = cs + b8_bonus_psi(immune_mb)
~ cs = cs + b8_circle_cs()
~ cs = cs + b8_bonus_adgana()
// B8 Tutelary: unarmed -2 instead of -4 (toolkit applies -4; compensate +2 when bare)
// P10: comp also when force-dropped (force_unarmed; weapons retained on chart). P12: drop unarmed_rounds disjunct (true whole combat, leaked +2 past R2 at 252/323; force_unarmed is per-round).
{ LIST_COUNT(magnakai) >= 5 and has_sommerswerd() == 0 and special ? MagicSpear == 0 and (LIST_COUNT(weapons) == 0 or b8_force_unarmed == 1):
    ~ cs = cs + 2
}
// P12 reserved: Jewelled Mace whole-combat bonus (B7-port; 0 calls B8, never set; footnote 60 forbids substitution).
{ b8_mace_bonus > 0:
    ~ cs = cs + b8_mace_bonus
}
~ return cs

// ---------- Book08 P1: Bow / ammo (P4 strict) ----------
// Bow RNT bonus: Weaponmastery Bow +3 strict (P4 mastered: WM + WMBow + bow held). Silver Bow counts as held (P10 Vet carryover), no extra bonus (B7 parity).
=== function b8_bow_held() ===
// P10: Silver Bow counts as Bow (Vet carryover; 168/304 chain; no extra RNT bonus B7 parity).
{ b8_has_bow == 1:
    ~ return 1
}
{ b8_has_silver_bow == 1:
    ~ return 1
}
~ return 0

=== function b8_bow_bonus() ===
// P12 reserved (0 calls; sections use WM+WMBow+held inline per RNT).
~ temp b = 0
{ b8_has_disc(Weaponmastery) and b8_wm ? WMBow and b8_bow_held() == 1:
    ~ b = b + 3
}
~ return b

// Ammo strict (P4): erase 1 if held, else 0 (Quiver 6 via wizard/kit; sections ignore return, fuzz-safe).
=== function b8_use_arrow() ===
{ b8_arrows > 0:
    ~ b8_arrows = b8_arrows - 1
    ~ return 1
}
~ return 0

// ---------- Book08 P1: Huntmastery / Nexus / rank hooks ----------
// P13 reserved (0 calls B8; sections use b8_has_disc(Huntmastery) inline).
=== function b8_hunt_negates() ===
{ b8_has_disc(Huntmastery):
    ~ return 1
}
~ return 0

// P13 reserved (0 calls B8; sections use b8_has_disc(Nexus) inline).
=== function b8_nexus_protects() ===
{ b8_has_disc(Nexus):
    ~ return 1
}
~ return 0

=== function b8_is_primate() ===
// Primate = 4th rank (4+ discs); Tutelary = 5th rank (5+ discs, post-B7 veteran). P4: New 3 Superior, Veteran 5 Tutelary.
{ LIST_COUNT(magnakai) >= 4:
    ~ return 1
}
~ return 0

=== function b8_is_tutelary() ===
{ LIST_COUNT(magnakai) >= 5:
    ~ return 1
}
~ return 0

=== function b8_has_spirit() ===
{ b8_has_disc(PsiSurge) and b8_has_disc(PsiScreen) and b8_has_disc(Nexus) and b8_has_disc(Divination):
    ~ return 1
}
~ return 0

=== function b8_has_fire_light() ===
{ b8_has_disc(Weaponmastery) and b8_has_disc(Huntmastery) and b8_has_disc(AnimalControl) and b8_has_disc(Curing):
    ~ return 1
}
~ return 0

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// Book08 P1: B6 port + B8 deltas (combat; Psi cost, venom x2/x3, round drain, ally/psi double, evade-max, Shield/Sword/2H/unarmed gates, Adgana).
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
// B8 P1: Adgana pre-combat offer (129 dose; +6 first / +3 later; addiction check on win).
{ b8_adgana_doses <= 0 or b8_adgana_active == 1:
    -> loop
}
+ [Take Adgana] **Take Adgana** ->
    ~ b8_adgana_doses = b8_adgana_doses - 1
    ~ b8_adgana_active = 1
    -> loop
+ [Begin combat] **Begin combat** -> loop
- (loop)
~ round = round + 1
{ b8_unarmed_rounds > 0:
    { round <= b8_unarmed_rounds:
        ~ b8_force_unarmed = 1
    - else:
        ~ b8_force_unarmed = 0
    }
}
~ ratio = b8_effective_cs(immune_mb) - ecs
~ psi_now = b8_psi_active(immune_mb)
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
{ b8_double_enemy == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
// P10: R1 eloss ignore before foe-END update (R1-K suppressed, foe untouched R1).
{ b8_ignore_first_eloss == 1 and round == 1:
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
// B8 P1: venom/corrode multiply LW loss (caller sets mult 2/3 when gate disc absent).
{ b8_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b8_venom_mult
}
{ b8_ignore_first_lloss == 1 and round == 1:
    ~ lloss = 0
}
{ b8_half_lloss == 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss / 2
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
{ b8_round_drain > 0 and lw_dead == 0:
    ~ drain_loss = b8_round_drain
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b8_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b8_adgana_check()
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b8_psi_immune = 0
    ~ b8_no_shield = 0
    ~ b8_no_sword = 0
    ~ b8_round_drain = 0
    ~ b8_evade_max = 0
    ~ b8_force_unarmed = 0
    ~ b8_no_2h = 0
    ~ b8_venom_mult = 0
    ~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
    ~ b8_adgana_active = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b8_psi_immune = 0
    ~ b8_no_shield = 0
    ~ b8_no_sword = 0
    ~ b8_round_drain = 0
    ~ b8_evade_max = 0
    ~ b8_force_unarmed = 0
    ~ b8_no_2h = 0
    ~ b8_venom_mult = 0
    ~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
    ~ b8_adgana_active = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds and (b8_evade_max == 0 or round <= b8_evade_max):
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds and (b8_evade_max == 0 or round <= b8_evade_max) } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b8_psi_immune = 0
    ~ b8_no_shield = 0
    ~ b8_no_sword = 0
    ~ b8_round_drain = 0
    ~ b8_evade_max = 0
    ~ b8_force_unarmed = 0
    ~ b8_no_2h = 0
    ~ b8_venom_mult = 0
    ~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
    ~ b8_adgana_check() // P7: addiction on evaded (129 resolved-combat)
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
// Book08 P1: B6 port + B8 deltas (capped win-within-N vs timeout; same per-round set).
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
// B8 P1: Adgana pre-combat offer (129 dose; +6 first / +3 later; addiction check on win).
{ b8_adgana_doses <= 0 or b8_adgana_active == 1:
    -> loop
}
+ [Take Adgana] **Take Adgana** ->
    ~ b8_adgana_doses = b8_adgana_doses - 1
    ~ b8_adgana_active = 1
    -> loop
+ [Begin combat] **Begin combat** -> loop
- (loop)
~ round = round + 1
{ b8_unarmed_rounds > 0:
    { round <= b8_unarmed_rounds:
        ~ b8_force_unarmed = 1
    - else:
        ~ b8_force_unarmed = 0
    }
}
~ ratio = b8_effective_cs(immune_mb) - ecs
~ psi_now = b8_psi_active(immune_mb)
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
{ b8_double_enemy == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
// P10: R1 eloss ignore before foe-END update (R1-K suppressed, foe untouched R1).
{ b8_ignore_first_eloss == 1 and round == 1:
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
// B8 P1: venom/corrode multiply LW loss (caller sets mult 2/3 when gate disc absent).
{ b8_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b8_venom_mult
}
{ b8_ignore_first_lloss == 1 and round == 1:
    ~ lloss = 0
}
{ b8_half_lloss == 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss / 2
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
{ b8_round_drain > 0 and lw_dead == 0:
    ~ drain_loss = b8_round_drain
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b8_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b8_adgana_check()
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b8_psi_immune = 0
    ~ b8_no_shield = 0
    ~ b8_no_sword = 0
    ~ b8_round_drain = 0
    ~ b8_evade_max = 0
    ~ b8_force_unarmed = 0
    ~ b8_no_2h = 0
    ~ b8_venom_mult = 0
    ~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
    ~ b8_adgana_active = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b8_psi_immune = 0
    ~ b8_no_shield = 0
    ~ b8_no_sword = 0
    ~ b8_round_drain = 0
    ~ b8_evade_max = 0
    ~ b8_force_unarmed = 0
    ~ b8_no_2h = 0
    ~ b8_venom_mult = 0
    ~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
    ~ b8_adgana_active = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds and (b8_evade_max == 0 or round <= b8_evade_max):
    ~ auto = 0
}
{ auto == 1 and round >= max_rounds:
    {""}**Still fighting after {max_rounds} rounds.**
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b8_psi_immune = 0
    ~ b8_no_shield = 0
    ~ b8_no_sword = 0
    ~ b8_round_drain = 0
    ~ b8_evade_max = 0
    ~ b8_force_unarmed = 0
    ~ b8_no_2h = 0
    ~ b8_venom_mult = 0
    ~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
    ~ b8_adgana_check() // P7: addiction on timeout (129 resolved-combat)
    ~ combat_result = "timeout"
    ->->
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds and (b8_evade_max == 0 or round <= b8_evade_max) } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b8_psi_immune = 0
    ~ b8_no_shield = 0
    ~ b8_no_sword = 0
    ~ b8_round_drain = 0
    ~ b8_evade_max = 0
    ~ b8_force_unarmed = 0
    ~ b8_no_2h = 0
    ~ b8_venom_mult = 0
    ~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
    ~ b8_adgana_check() // P7: addiction on evaded (129 resolved-combat)
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ clear_potion()
        ~ clear_alether()
        ~ suppress_unarmed = 0
        ~ double_eloss = 0
        ~ b8_psi_immune = 0
        ~ b8_no_shield = 0
        ~ b8_no_sword = 0
        ~ b8_round_drain = 0
        ~ b8_evade_max = 0
        ~ b8_force_unarmed = 0
        ~ b8_no_2h = 0
        ~ b8_venom_mult = 0
        ~ b8_double_enemy = 0
        ~ b8_psi_mult = 1
        ~ b8_half_lloss = 0
        ~ b8_ignore_first_eloss = 0
        ~ b8_ignore_first_lloss = 0
        ~ b8_unarmed_rounds = 0
        ~ b8_adgana_check()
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
// P13: 0 calls B8 (B6-port template; MC surprise 0).
// Book08 P1: B6 port + B8 deltas (surprise free rounds; same per-round set).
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
// B8 P1: Adgana pre-combat offer (129 dose; +6 first / +3 later; addiction check on win).
{ b8_adgana_doses <= 0 or b8_adgana_active == 1:
    -> loop
}
+ [Take Adgana] **Take Adgana** ->
    ~ b8_adgana_doses = b8_adgana_doses - 1
    ~ b8_adgana_active = 1
    -> loop
+ [Begin combat] **Begin combat** -> loop
- (loop)
~ round = round + 1
{ b8_unarmed_rounds > 0:
    { round <= b8_unarmed_rounds:
        ~ b8_force_unarmed = 1
    - else:
        ~ b8_force_unarmed = 0
    }
}
~ ratio = b8_effective_cs(immune_mb) - ecs
~ psi_now = b8_psi_active(immune_mb)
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
{ b8_double_enemy == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
// P10: R1 eloss ignore before foe-END update (R1-K suppressed, foe untouched R1).
{ b8_ignore_first_eloss == 1 and round == 1:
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
// B8 P1: venom/corrode multiply LW loss (caller sets mult 2/3 when gate disc absent).
{ b8_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b8_venom_mult
}
{ b8_ignore_first_lloss == 1 and round == 1:
    ~ lloss = 0
}
{ b8_half_lloss == 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss / 2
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
{ b8_round_drain > 0 and lw_dead == 0:
    ~ drain_loss = b8_round_drain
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b8_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b8_adgana_check()
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b8_psi_immune = 0
    ~ b8_no_shield = 0
    ~ b8_no_sword = 0
    ~ b8_round_drain = 0
    ~ b8_evade_max = 0
    ~ b8_force_unarmed = 0
    ~ b8_no_2h = 0
    ~ b8_venom_mult = 0
    ~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
    ~ b8_adgana_active = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b8_psi_immune = 0
    ~ b8_no_shield = 0
    ~ b8_no_sword = 0
    ~ b8_round_drain = 0
    ~ b8_evade_max = 0
    ~ b8_force_unarmed = 0
    ~ b8_no_2h = 0
    ~ b8_venom_mult = 0
    ~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
    ~ b8_adgana_active = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds and (b8_evade_max == 0 or round <= b8_evade_max):
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds and (b8_evade_max == 0 or round <= b8_evade_max) } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b8_psi_immune = 0
    ~ b8_no_shield = 0
    ~ b8_no_sword = 0
    ~ b8_round_drain = 0
    ~ b8_evade_max = 0
    ~ b8_force_unarmed = 0
    ~ b8_no_2h = 0
    ~ b8_venom_mult = 0
    ~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
    ~ b8_adgana_check() // P7: addiction on evaded (129 resolved-combat)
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
// Book08 P1: B6 port + B8 deltas (temp CS delta first N rounds; same per-round set).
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
// B8 P1: Adgana pre-combat offer (129 dose; +6 first / +3 later; addiction check on win).
{ b8_adgana_doses <= 0 or b8_adgana_active == 1:
    -> loop
}
+ [Take Adgana] **Take Adgana** ->
    ~ b8_adgana_doses = b8_adgana_doses - 1
    ~ b8_adgana_active = 1
    -> loop
+ [Begin combat] **Begin combat** -> loop
- (loop)
~ round = round + 1
{ b8_unarmed_rounds > 0:
    { round <= b8_unarmed_rounds:
        ~ b8_force_unarmed = 1
    - else:
        ~ b8_force_unarmed = 0
    }
}
~ eff_delta = 0
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
~ ratio = b8_effective_cs(immune_mb) + eff_delta - ecs
~ psi_now = b8_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b8_double_enemy == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
// P10: R1 eloss ignore before foe-END update (R1-K suppressed, foe untouched R1).
{ b8_ignore_first_eloss == 1 and round == 1:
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
// B8 P1: venom/corrode multiply LW loss (caller sets mult 2/3 when gate disc absent).
{ b8_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b8_venom_mult
}
{ b8_ignore_first_lloss == 1 and round == 1:
    ~ lloss = 0
}
{ b8_half_lloss == 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss / 2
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
{ b8_round_drain > 0 and lw_dead == 0:
    ~ drain_loss = b8_round_drain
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b8_effective_cs(immune_mb) + eff_delta} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b8_adgana_check()
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b8_psi_immune = 0
    ~ b8_no_shield = 0
    ~ b8_no_sword = 0
    ~ b8_round_drain = 0
    ~ b8_evade_max = 0
    ~ b8_force_unarmed = 0
    ~ b8_no_2h = 0
    ~ b8_venom_mult = 0
    ~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
    ~ b8_adgana_active = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b8_psi_immune = 0
    ~ b8_no_shield = 0
    ~ b8_no_sword = 0
    ~ b8_round_drain = 0
    ~ b8_evade_max = 0
    ~ b8_force_unarmed = 0
    ~ b8_no_2h = 0
    ~ b8_venom_mult = 0
    ~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
    ~ b8_adgana_active = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds and (b8_evade_max == 0 or round <= b8_evade_max):
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds and (b8_evade_max == 0 or round <= b8_evade_max) } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b8_psi_immune = 0
    ~ b8_no_shield = 0
    ~ b8_no_sword = 0
    ~ b8_round_drain = 0
    ~ b8_evade_max = 0
    ~ b8_force_unarmed = 0
    ~ b8_no_2h = 0
    ~ b8_venom_mult = 0
    ~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
    ~ b8_adgana_check() // P7: addiction on evaded (129 resolved-combat)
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
// P13: 0 calls B8 (B6-port template; MC rntTrap 0).
// Book08 P1: B6 port + B8 deltas (rnt-trap; same per-round set).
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
// B8 P1: Adgana pre-combat offer (129 dose; +6 first / +3 later; addiction check on win).
{ b8_adgana_doses <= 0 or b8_adgana_active == 1:
    -> loop
}
+ [Take Adgana] **Take Adgana** ->
    ~ b8_adgana_doses = b8_adgana_doses - 1
    ~ b8_adgana_active = 1
    -> loop
+ [Begin combat] **Begin combat** -> loop
- (loop)
~ round = round + 1
{ b8_unarmed_rounds > 0:
    { round <= b8_unarmed_rounds:
        ~ b8_force_unarmed = 1
    - else:
        ~ b8_force_unarmed = 0
    }
}
~ ratio = b8_effective_cs(immune_mb) - ecs
~ psi_now = b8_psi_active(immune_mb)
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
{ b8_double_enemy == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
// P10: R1 eloss ignore before foe-END update (R1-K suppressed, foe untouched R1).
{ b8_ignore_first_eloss == 1 and round == 1:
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
// B8 P1: venom/corrode multiply LW loss (caller sets mult 2/3 when gate disc absent).
{ b8_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b8_venom_mult
}
{ b8_ignore_first_lloss == 1 and round == 1:
    ~ lloss = 0
}
{ b8_half_lloss == 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss / 2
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
{ b8_round_drain > 0 and lw_dead == 0:
    ~ drain_loss = b8_round_drain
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b8_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b8_psi_immune = 0
    ~ b8_no_shield = 0
    ~ b8_no_sword = 0
    ~ b8_round_drain = 0
    ~ b8_evade_max = 0
    ~ b8_force_unarmed = 0
    ~ b8_no_2h = 0
    ~ b8_venom_mult = 0
    ~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
    ~ b8_adgana_check() // P7: addiction on trapped (129 resolved-combat)
    ~ combat_result = "trapped"
    ->->
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end})**
    ~ b8_adgana_check()
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b8_psi_immune = 0
    ~ b8_no_shield = 0
    ~ b8_no_sword = 0
    ~ b8_round_drain = 0
    ~ b8_evade_max = 0
    ~ b8_force_unarmed = 0
    ~ b8_no_2h = 0
    ~ b8_venom_mult = 0
    ~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
    ~ b8_adgana_active = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b8_psi_immune = 0
    ~ b8_no_shield = 0
    ~ b8_no_sword = 0
    ~ b8_round_drain = 0
    ~ b8_evade_max = 0
    ~ b8_force_unarmed = 0
    ~ b8_no_2h = 0
    ~ b8_venom_mult = 0
    ~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
    ~ b8_adgana_active = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds and (b8_evade_max == 0 or round <= b8_evade_max):
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds and (b8_evade_max == 0 or round <= b8_evade_max) } [Evade!] **Evade!** ->
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b8_psi_immune = 0
    ~ b8_no_shield = 0
    ~ b8_no_sword = 0
    ~ b8_round_drain = 0
    ~ b8_evade_max = 0
    ~ b8_force_unarmed = 0
    ~ b8_no_2h = 0
    ~ b8_venom_mult = 0
    ~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
    ~ b8_adgana_check() // P7: addiction on evaded (129 resolved-combat)
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

=== combat_win_branch(name, ecs, eend, immune_mb, max_rounds) ===
// P14: max_rounds timeout (13 total<=6 abort at 7; win_rounds set on timeout; P13 unused superseded).
// Book08 P1: B6 port + B8 deltas (win_branch timed-win via b8_win_rounds; same per-round set).
// B6 P10 port: dead-entry guard + stale-clears (parity with combat)
{ lw_dead == 1:
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b8_win_rounds = 0
// P14: clamp max_rounds >= 1 (mirror capped; max==0 would timeout after 1).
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
// B8 P1: Adgana pre-combat offer (129 dose; +6 first / +3 later; addiction check on win).
{ b8_adgana_doses <= 0 or b8_adgana_active == 1:
    -> loop
}
+ [Take Adgana] **Take Adgana** ->
    ~ b8_adgana_doses = b8_adgana_doses - 1
    ~ b8_adgana_active = 1
    -> loop
+ [Begin combat] **Begin combat** -> loop
- (loop)
~ round = round + 1
{ b8_unarmed_rounds > 0:
    { round <= b8_unarmed_rounds:
        ~ b8_force_unarmed = 1
    - else:
        ~ b8_force_unarmed = 0
    }
}
~ ratio = b8_effective_cs(immune_mb) - ecs
~ psi_now = b8_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b8_double_enemy == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
// P10: R1 eloss ignore before foe-END update (R1-K suppressed, foe untouched R1).
{ b8_ignore_first_eloss == 1 and round == 1:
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
// B8 P1: venom/corrode multiply LW loss (caller sets mult 2/3 when gate disc absent).
{ b8_venom_mult > 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss * b8_venom_mult
}
{ b8_ignore_first_lloss == 1 and round == 1:
    ~ lloss = 0
}
{ b8_half_lloss == 1 and lloss < 999 and lloss > 0:
    ~ lloss = lloss / 2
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
{ b8_round_drain > 0 and lw_dead == 0:
    ~ drain_loss = b8_round_drain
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
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{b8_effective_cs(immune_mb)} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b8_adgana_check()
    ~ b8_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b8_psi_immune = 0
    ~ b8_no_shield = 0
    ~ b8_no_sword = 0
    ~ b8_round_drain = 0
    ~ b8_evade_max = 0
    ~ b8_force_unarmed = 0
    ~ b8_no_2h = 0
    ~ b8_venom_mult = 0
    ~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
    ~ b8_adgana_active = 0
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b8_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b8_psi_immune = 0
    ~ b8_no_shield = 0
    ~ b8_no_sword = 0
    ~ b8_round_drain = 0
    ~ b8_evade_max = 0
    ~ b8_force_unarmed = 0
    ~ b8_no_2h = 0
    ~ b8_venom_mult = 0
    ~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
    ~ b8_adgana_active = 0
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and round >= max_rounds:
    {""}**Still fighting after {max_rounds} rounds.**
    ~ b8_win_rounds = round
    ~ clear_potion()
    ~ clear_alether()
    ~ suppress_unarmed = 0
    ~ double_eloss = 0
    ~ b8_psi_immune = 0
    ~ b8_no_shield = 0
    ~ b8_no_sword = 0
    ~ b8_round_drain = 0
    ~ b8_evade_max = 0
    ~ b8_force_unarmed = 0
    ~ b8_no_2h = 0
    ~ b8_venom_mult = 0
    ~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
    ~ b8_adgana_active = 0
    ~ b8_adgana_check() // P14: addiction on timeout (capped parity)
    ~ combat_result = "timeout"
    ->->
}
{ auto == 1:
    -> loop
}
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ b8_win_rounds = round
        ~ clear_potion()
        ~ clear_alether()
        ~ suppress_unarmed = 0
        ~ double_eloss = 0
        ~ b8_psi_immune = 0
        ~ b8_no_shield = 0
        ~ b8_no_sword = 0
        ~ b8_round_drain = 0
        ~ b8_evade_max = 0
        ~ b8_force_unarmed = 0
        ~ b8_no_2h = 0
        ~ b8_venom_mult = 0
        ~ b8_double_enemy = 0
        ~ b8_psi_mult = 1
        ~ b8_half_lloss = 0
        ~ b8_ignore_first_eloss = 0
        ~ b8_ignore_first_lloss = 0
        ~ b8_unarmed_rounds = 0
        ~ b8_adgana_active = 0
        ~ b8_adgana_check()
        ~ combat_result = "timeout"
        ->->
    }
    { round < max_rounds:
        -> loop
    }
+ { round < max_rounds } [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// Same as combat_win_branch() + R1 eloss=0 (incl K). // P13: B6-port template (B8 sect4 is Bow second-shot, not parry).

// ---------- Book06 P3: threshold + win_branch_evade ----------

=== function pack_used() ===
// P2: toolkit pack + meals + B8 Backpack VAR slots. Toolkit calls this.
~ return LIST_COUNT(pack) + meals + b8_has_lantern + b8_has_wine + b8_has_water + b8_has_sabito + b8_has_bluepills + b8_has_blanket + b8_has_robe + b8_has_towel + b8_laumspur8 + b8_has_silver_box + b8_silver_sacks + b8_has_tincture + b8_has_oede + b8_has_alether + b8_has_rendalim + b8_has_bowcase_wood + b8_has_bowcase_leather + b8_has_guards + b8_has_bowstring + b8_has_flask

=== function add_pack(item) ===
// P2 multi-slot (P0 single superseded). Toolkit calls this (VordakGem). // P11: comment fix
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

// ---------- Book08 P2: state ----------
// Slots: Lantern/Wine/Water/Sabito/BluePills/Blanket/Robe/Towel/Laumspur8 + P2 SilverBox/Sacks/Tincture/Oede/Alether/Rendalim/BowcaseWood/Leather/Guards/Bowstring/Flask = Backpack (pack_used). Fireseeds/Quiver+arrows pocket-Special (VAR, no slot). Shield/Helmet/Chainmail/Sword/Firesphere/Waistcoat/Crystal/Glowing/SilverHelm = toolkit Special. // P11: comment fix
VAR b8_fireseeds = 0
VAR b8_has_lantern = 0
VAR b8_has_wine = 0
VAR b8_has_water = 0
VAR b8_has_sabito = 0
VAR b8_has_bluepills = 0
VAR b8_laumspur8 = 0
VAR b8_has_power_key = 0
VAR b8_has_skeleton_key = 0
VAR b8_has_gold_key = 0
VAR b8_has_parchment = 0
VAR b8_has_whistle = 0
VAR b8_has_amulet = 0
VAR b8_has_quiver = 0 // P10: count 0-2 (2nd quiver for 7-12 arrows; 1-quiver cap 6)
VAR b8_has_jewelled_mace = 0
VAR b8_has_lorestone = 0
VAR b8_doomstone_destroyed = 0 // P13 reserved (init-only, 0 reads B8)
VAR b8_knows_123 = 0 // P13 reserved (init-only, 0 reads B8)
VAR b8_stashed_weapons = ()
VAR b8_stashed_bow = 0
VAR b8_stashed_arrows = 0
VAR b8_stashed_quiver = 0
VAR b8_stashed_sword = 0
VAR b8_stashed_spear = 0 // P7: MagicSpear snapshot (stash/restore parity)
VAR b8_stripped = 0
// tunnel-sweep: win_branch save/restore promoted temp->VAR (temp read in an
// assignment after tunnel return + conditionals crashes inkcpp_cl
// 'Could not find variable'; sects13/74 restore lw_cs from these)
VAR b8_saved13 = 0
VAR b8_saved74 = 0

// ---------- Book08 P2: helpers ----------
=== function b8_weapons_total() ===
// Hands slots: melee LIST + Bow (B6 port; max 2).
~ return LIST_COUNT(weapons) + b8_has_bow

=== function b8_remove_one_weapon() ===
// P12: prefer dropping non-WM weapon (protect +3 bonus); Bow when melee empty (258/187; Bow is Weapons List, SilverBow Special untouched); tail returns 0. B8 port of toolkit remove_one_weapon Pass 1 (Kai inert B8, checks b8_wm; Sword covers BoneSword).
{ LIST_COUNT(weapons) == 0 and b8_has_bow == 0:
    ~ return 0
}
// Pass 1: non-WM weapons first.
{ weapons ? Axe and not (b8_has_disc(Weaponmastery) and b8_wm ? WMAxe):
    ~ weapons -= Axe
    ~ return 1
}
{ weapons ? Dagger and not (b8_has_disc(Weaponmastery) and b8_wm ? WMDagger):
    ~ weapons -= Dagger
    ~ return 1
}
{ weapons ? Mace and not (b8_has_disc(Weaponmastery) and b8_wm ? WMMace):
    ~ weapons -= Mace
    ~ return 1
}
{ weapons ? Quarterstaff and not (b8_has_disc(Weaponmastery) and b8_wm ? WMQuarterstaff):
    ~ weapons -= Quarterstaff
    ~ return 1
}
{ weapons ? Spear and not (b8_has_disc(Weaponmastery) and b8_wm ? WMSpear):
    ~ weapons -= Spear
    ~ return 1
}
{ weapons ? Warhammer and not (b8_has_disc(Weaponmastery) and b8_wm ? WMWarhammer):
    ~ weapons -= Warhammer
    ~ return 1
}
{ weapons ? Sword and not (b8_has_disc(Weaponmastery) and b8_wm ? WMSword):
    ~ weapons -= Sword
    ~ return 1
}
{ weapons ? Broadsword and not (b8_has_disc(Weaponmastery) and b8_wm ? WMBroadsword):
    ~ weapons -= Broadsword
    ~ return 1
}
{ weapons ? BoneSword and not (b8_has_disc(Weaponmastery) and b8_wm ? WMSword):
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
// P12: Bow-only hero (258/187); SilverBow Special untouched.
{ b8_has_bow == 1:
    ~ b8_has_bow = 0
    ~ return 1
}
~ return 0

=== function b8_has_light() ===
// Firesphere OR Lantern (B8 194 light gate; Torch leg dead, unobtainable). // P13: comment fix
{ special ? Firesphere:
    ~ return 1
}
{ b8_has_lantern == 1:
    ~ return 1
}
{ pack ? Torch and pack ? Tinderbox:
    ~ return 1
}
~ return 0

=== function b8_stash_weapons() ===
// P10: B7-port stash template (B7 264/335/111 refs; B8 0 calls, unused). Snapshot weapons + Bow/arrows/quiver + Sommerswerd/MagicSpear, then clear. Idempotent.
{ lw_dead == 1:
    ~ return 0
}
{ b8_stripped == 1:
    ~ return 0
}
~ b8_stashed_weapons = weapons
~ b8_stashed_bow = b8_has_bow
~ b8_stashed_arrows = b8_arrows
~ b8_stashed_quiver = b8_has_quiver
{ special ? Sommerswerd:
    ~ b8_stashed_sword = 1
    ~ special -= Sommerswerd
}
{ special ? MagicSpear:
    ~ b8_stashed_spear = 1 // P7: snapshot spear
    ~ special -= MagicSpear
}
~ weapons = ()
~ b8_has_bow = 0
~ b8_arrows = 0
~ b8_has_quiver = 0
~ b8_stripped = 1
~ return 1

=== function b8_restore_weapons() ===
// P10: B7-port restore template (B7 15 ref; B8 0 calls, unused). Additive merge back. Cycle-safe.
{ lw_dead == 1:
    ~ return 0
}
{ b8_stripped == 0:
    ~ return 0
}
~ weapons = weapons + b8_stashed_weapons
{ b8_stashed_bow == 1:
    ~ b8_has_bow = 1
}
~ b8_arrows = b8_arrows + b8_stashed_arrows
// P10: cap 6/quiver (12 with 2nd; P9 15/56 B7 refs stale, B8 0 calls).
{ b8_stashed_quiver > b8_has_quiver:
    ~ b8_has_quiver = b8_stashed_quiver
}
{ b8_has_quiver >= 2 and b8_arrows > 12:
    ~ b8_arrows = 12
}
{ b8_has_quiver < 2 and b8_arrows > 6:
    ~ b8_arrows = 6
}
{ b8_stashed_sword == 1:
    ~ special += Sommerswerd
}
{ b8_stashed_spear == 1: // P7: restore spear
    ~ special += MagicSpear
}
~ b8_stashed_weapons = ()
~ b8_stashed_bow = 0
~ b8_stashed_arrows = 0
~ b8_stashed_quiver = 0
~ b8_stashed_sword = 0
~ b8_stashed_spear = 0 // P7
~ b8_stripped = 0
~ return 1

=== function b8_take_helmet() ===
// 148 Helmet +2 END when worn; exclusive vs Silver Helm (fn8). 1 = took, 0 = refused/dup. // P13: B7-port, 0 calls B8.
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

=== function b8_take_waistcoat() ===
// 148 Waistcoat +2 END when worn. 1 = took, 0 = dup. // P13: B7-port, 0 calls B8.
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

// ---------- Book08 P2: offers (B6-port shapes, engine untouched) ----------
=== b8_offer_weapon(w) ===
// Bow-aware weapon offer (toolkit ignores Bow; total<2 + swap-Bow).
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
+ { b8_weapons_total() < 2 } [Take {w}] **Take {w}** ->
    ~ add_weapon(w)
    {""}**Took {w}. Weapons: {weapons}.**
    ->->
+ { b8_weapons_total() >= 2 and weapons ? Axe } [Swap Axe] **Swap Axe** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { b8_weapons_total() >= 2 and weapons ? Sword } [Swap Sword] **Swap Sword** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { b8_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger] **Swap Dagger** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { b8_weapons_total() >= 2 and weapons ? Mace } [Swap Mace] **Swap Mace** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { b8_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff] **Swap Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { b8_weapons_total() >= 2 and weapons ? Spear } [Swap Spear] **Swap Spear** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { b8_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer] **Swap Warhammer** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { b8_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword] **Swap Broadsword** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { b8_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword] **Swap BoneSword** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ { b8_weapons_total() >= 2 and b8_has_bow == 1 } [Swap Bow] **Swap Bow** ->
    ~ b8_has_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Bow for {w}. Weapons: {weapons}.**
    ->->
+ [Leave {w}] **Leave {w}** ->
    ->->

=== b8_offer_bow ===
// 201 Bow (hand slot; swaps a melee when full). // P13: sole call 201.
{ lw_dead == 1:
    ->->
}
{ b8_has_bow == 1:
    ->->
}
// P12: SilverBow counts as held (168 parity; 201 double-Bow block).
{ b8_has_silver_bow == 1:
    ->->
}
+ { b8_weapons_total() < 2 } [Take Bow] **Take Bow** ->
    ~ b8_has_bow = 1
    {""}**Took Bow.**
    ->->
+ { b8_weapons_total() >= 2 and weapons ? Axe } [Swap Axe for Bow] **Swap Axe for Bow** ->
    ~ drop_weapon(Axe)
    ~ b8_has_bow = 1
    {""}**Swapped Axe for Bow.**
    ->->
+ { b8_weapons_total() >= 2 and weapons ? Sword } [Swap Sword for Bow] **Swap Sword for Bow** ->
    ~ drop_weapon(Sword)
    ~ b8_has_bow = 1
    {""}**Swapped Sword for Bow.**
    ->->
+ { b8_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger for Bow] **Swap Dagger for Bow** ->
    ~ drop_weapon(Dagger)
    ~ b8_has_bow = 1
    {""}**Swapped Dagger for Bow.**
    ->->
+ { b8_weapons_total() >= 2 and weapons ? Mace } [Swap Mace for Bow] **Swap Mace for Bow** ->
    ~ drop_weapon(Mace)
    ~ b8_has_bow = 1
    {""}**Swapped Mace for Bow.**
    ->->
+ { b8_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff for Bow] **Swap Quarterstaff for Bow** ->
    ~ drop_weapon(Quarterstaff)
    ~ b8_has_bow = 1
    {""}**Swapped Quarterstaff for Bow.**
    ->->
+ { b8_weapons_total() >= 2 and weapons ? Spear } [Swap Spear for Bow] **Swap Spear for Bow** ->
    ~ drop_weapon(Spear)
    ~ b8_has_bow = 1
    {""}**Swapped Spear for Bow.**
    ->->
+ { b8_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer for Bow] **Swap Warhammer for Bow** ->
    ~ drop_weapon(Warhammer)
    ~ b8_has_bow = 1
    {""}**Swapped Warhammer for Bow.**
    ->->
+ { b8_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword for Bow] **Swap Broadsword for Bow** ->
    ~ drop_weapon(Broadsword)
    ~ b8_has_bow = 1
    {""}**Swapped Broadsword for Bow.**
    ->->
+ { b8_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword for Bow] **Swap BoneSword for Bow** ->
    ~ drop_weapon(BoneSword)
    ~ b8_has_bow = 1
    {""}**Swapped BoneSword for Bow.**
    ->->
+ [Leave Bow] **Leave Bow** ->
    ->->

=== b8_offer_wine ===
// Wine flask (Backpack; 56/148). Pack-full: leave only (no VAR swap UI P2). // P13 reserved (0 calls B8).
{ lw_dead == 1:
    ->->
}
{ b8_has_wine == 1:
    ->->
}
+ { has_backpack == 1 and pack_used() < 8 } [Take Wine] **Take Wine** ->
    ~ b8_has_wine = 1
    {""}**Took Flask of Wine (Backpack).**
    ->->
+ [Leave Wine] **Leave Wine** ->
    ->->

=== b8_offer_water ===
// Water bottle (Backpack; 227). // P13 reserved (0 calls B8).
{ lw_dead == 1:
    ->->
}
{ b8_has_water == 1:
    ->->
}
+ { has_backpack == 1 and pack_used() < 8 } [Take Water] **Take Water** ->
    ~ b8_has_water = 1
    {""}**Took Bottle of Water (Backpack).**
    ->->
+ [Leave Water] **Leave Water** ->
    ->->

=== b8_offer_blanket ===
// Blanket (Backpack; 148/227; 257 wrap +1). // P13 reserved (0 calls B8).
{ lw_dead == 1:
    ->->
}
{ b8_has_blanket == 1:
    ->->
}
+ { has_backpack == 1 and pack_used() < 8 } [Take Blanket] **Take Blanket** ->
    ~ b8_has_blanket = 1
    {""}**Took Blanket (Backpack).**
    ->->
+ [Leave Blanket] **Leave Blanket** ->
    ->->

=== b8_offer_robe ===
// Red Robe hooded (Backpack; 199; 257 wrap +1). // P13 reserved (0 calls B8).
{ lw_dead == 1:
    ->->
}
{ b8_has_robe == 1:
    ->->
}
+ { has_backpack == 1 and pack_used() < 8 } [Take Red Robe] **Take Red Robe** ->
    ~ b8_has_robe = 1
    {""}**Took Red Robe (Backpack).**
    ->->
+ [Leave Red Robe] **Leave Red Robe** ->
    ->->

=== b8_offer_bluepills ===
// Vial of Blue Pills (Backpack; 227; 43 identifies to Sabito). // P13 reserved (0 calls B8).
{ lw_dead == 1:
    ->->
}
{ b8_has_bluepills == 1 or b8_has_sabito == 1:
    ->->
}
+ { has_backpack == 1 and pack_used() < 8 } [Take Blue Pills] **Take Blue Pills** ->
    ~ b8_has_bluepills = 1
    {""}**Took Vial of Blue Pills (Backpack).**
    ->->
+ [Leave Blue Pills] **Leave Blue Pills** ->
    ->->

=== b8_offer_laumspur8 ===
// Laumspur jar +8 (Backpack; 15; drink P3 heal suite). // P13 reserved (0 calls B8).
{ lw_dead == 1:
    ->->
}
{ b8_laumspur8 == 1:
    ->->
}
+ { has_backpack == 1 and pack_used() < 8 } [Take Laumspur jar] **Take Laumspur jar** ->
    ~ b8_laumspur8 = 1
    {""}**Took Laumspur jar +8 (Backpack).**
    ->->
+ [Leave Laumspur jar] **Leave Laumspur jar** ->
    ->->

=== b8_offer_amulet ===
// Platinum Amulet wrist Special (15; heat-guard effect P3+). // P13 reserved (0 calls B8).
{ lw_dead == 1:
    ->->
}
{ b8_has_amulet == 1:
    ->->
}
+ [Take Amulet] **Take Amulet** ->
    ~ b8_has_amulet = 1
    {""}**Took Platinum Amulet (Special, wrist).**
    ->->
+ [Leave Amulet] **Leave Amulet** ->
    ->->

=== b8_offer_gold_key ===
// Gold Key pocket Special (271; 274 gate, 333 consumed). // P13 reserved (0 calls B8).
{ lw_dead == 1:
    ->->
}
{ b8_has_gold_key == 1:
    ->->
}
+ [Take Gold Key] **Take Gold Key** ->
    ~ b8_has_gold_key = 1
    {""}**Took Gold Key (Special).**
    ->->
+ [Leave Gold Key] **Leave Gold Key** ->
    ->->

=== b8_offer_power_key ===
// Power-key pocket Special (227; dup-safe vs sect1 grant). // P13 reserved (0 calls B8).
{ lw_dead == 1:
    ->->
}
{ b8_has_power_key == 1:
    ->->
}
+ [Take Power-key] **Take Power-key** ->
    ~ b8_has_power_key = 1
    {""}**Took Power-key (Special).**
    ->->
+ [Leave Power-key] **Leave Power-key** ->
    ->->

=== b8_offer_helmet ===
// 148 Helmet +2 END (exclusive Silver Helm). // P13: B7-port, 0 calls B8.
{ lw_dead == 1:
    ->->
}
{ special ? Helmet:
    ->->
}
+ { special ? SilverHelm == 0 } [Take Helmet] **Take Helmet** ->
    ~ b8_take_helmet()
    // P6: loud END values (B2/B5 parity, display-only)
    {""}**Took Helmet +2 END (Special). END: {lw_end}/{lw_end_max}.**
    ->->
+ [Leave Helmet] **Leave Helmet** ->
    ->->

=== b8_offer_waistcoat ===
// 148 Waistcoat +2 END. // P13: B7-port, 0 calls B8.
{ lw_dead == 1:
    ->->
}
{ special ? Waistcoat:
    ->->
}
+ [Take Waistcoat] **Take Waistcoat** ->
    ~ b8_take_waistcoat()
    // P6: loud END values (B2/B5 parity, display-only)
    {""}**Took Waistcoat +2 END (Special). END: {lw_end}/{lw_end_max}.**
    ->->
+ [Leave Waistcoat] **Leave Waistcoat** ->
    ->->

// ---------- Book08 P3: Curing tick + Hunt meal + heal suite + B8-aware loss ----------
// Curing +1/section non-combat (discplnz; B6 port). fought==0 only; dead/full/disc guards.
=== function b8_curing_tick(fought) ===
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b8_has_disc(Curing) == 0:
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
=== function b8_require_meal() ===
{ b8_has_disc(Huntmastery):
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
~ lw_end = lw_end - 3
~ check_death()
~ return 0

// P12 reserved: Solaris = Invisibility+Huntmastery+Pathsmanship (lorecrcl; 0 calls B8, circles via b8_circle_cs).
=== function b8_has_solaris() ===
{ b8_has_disc(Invisibility) and b8_has_disc(Huntmastery) and b8_has_disc(Pathsmanship):
    ~ return 1
}
~ return 0

// P12 reserved: Heat-safe = Nexus or Platinum Amulet (B7-port; 0 calls B8, B7 sect refs only).
=== function b8_heat_safe() ===
{ b8_has_disc(Nexus):
    ~ return 1
}
{ b8_has_amulet == 1:
    ~ return 1
}
~ return 0

// Laumspur Potion +4 (42 pickup; loop offer for heal-post). // P11: comment fix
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

// Laumspur jar +8 reserved (0 B8 source, 0 obtainable; gates/offers inert, template parity). // P11: comment fix
=== function b8_drink_laumspur8() ===
{ lw_dead == 1:
    ~ return 0
}
{ b8_laumspur8 <= 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
~ b8_laumspur8 = 0
~ lw_end = lw_end + 8
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return 1

=== offer_b8_laumspur8_drink ===
// P3: post-combat only (jar single-dose; pickup is b8_offer_laumspur8).
{ lw_dead == 1:
    ->->
}
{ b8_laumspur8 <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ b8_laumspur8 <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Laumspur jar +8.**
+ [Drink Laumspur jar] **Drink Laumspur jar** ->
    ~ b8_drink_laumspur8()
    -> loop
+ [Keep Laumspur jar] **Keep Laumspur jar** ->
    ->->

// B8 Tincture +2 single dose (42 Backpack; cures korovax at 156).
=== function b8_drink_tincture() ===
{ lw_dead == 1:
    ~ return 0
}
{ b8_has_tincture <= 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
~ b8_has_tincture = 0
~ lw_end = lw_end + 2
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return 1

=== offer_b8_tincture ===
{ lw_dead == 1:
    ->->
}
{ b8_has_tincture <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ b8_has_tincture <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Tincture +2.**
+ [Drink Tincture] **Drink Tincture** ->
    ~ b8_drink_tincture()
    -> loop
+ [Keep Tincture] **Keep Tincture** ->
    ->->

// B8 Flask Larnuma +3 per draught, 2 draughts (228 Backpack).
=== function b8_drink_flask() ===
{ lw_dead == 1:
    ~ return 0
}
{ b8_has_flask <= 0:
    ~ return 0
}
{ b8_flask_draughts <= 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
~ b8_flask_draughts = b8_flask_draughts - 1
~ lw_end = lw_end + 3
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
{ b8_flask_draughts <= 0:
    ~ b8_has_flask = 0
}
~ return 1

=== offer_b8_flask ===
{ lw_dead == 1:
    ->->
}
{ b8_has_flask <= 0:
    ->->
}
{ b8_flask_draughts <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ b8_has_flask <= 0:
    ->->
}
{ b8_flask_draughts <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Flask {b8_flask_draughts}x+3.**
+ [Drink Flask] **Drink Flask** ->
    ~ b8_drink_flask()
    -> loop
+ [Keep Flask] **Keep Flask** ->
    ->->

// B8 Rendalim +6 single dose (42 Backpack).
=== function b8_drink_rendalim() ===
{ lw_dead == 1:
    ~ return 0
}
{ b8_has_rendalim <= 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
~ b8_has_rendalim = 0
~ lw_end = lw_end + 6
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
~ return 1

=== offer_b8_rendalim ===
{ lw_dead == 1:
    ->->
}
{ b8_has_rendalim <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ b8_has_rendalim <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Rendalim +6.**
+ [Drink Rendalim] **Drink Rendalim** ->
    ~ b8_drink_rendalim()
    -> loop
+ [Keep Rendalim] **Keep Rendalim** ->
    ->->

// B8 Alether +2 CS one combat (42 Backpack; pre-drink, toolkit alether_active).
=== function b8_drink_alether() ===
{ lw_dead == 1:
    ~ return 0
}
{ b8_has_alether <= 0:
    ~ return 0
}
{ alether_active == 1:
    ~ return 0
}
~ b8_has_alether = 0
~ alether_active = 1
~ return 1

=== offer_b8_alether ===
{ lw_dead == 1:
    ->->
}
{ b8_has_alether <= 0:
    ->->
}
{ alether_active == 1:
    ->->
}
{""}**Alether +2 CS next combat.**
+ [Drink Alether] **Drink Alether** ->
    ~ b8_drink_alether()
    ->->
+ [Keep Alether] **Keep Alether** ->
    ->->

// B8-aware single-item loss (269 Backpack fallback; Pass kept, Map deletable, Meals last). Least-critical-first: // P13: comment fix
// Bowstring/Guards/Cases/Sacks/Box > Wine/Water/Blanket/Robe/Towel > toolkit pool >
// BluePills/Sabito/Oede/Tincture/Rendalim/Alether/Flask > Lantern (light) > Laumspur8 (heal) > Meals. // P13: meals tail
// Quiver/Fireseeds/keys pocket-Specials excluded (not Backpack per source).
=== function b8_remove_one_pack_item() ===
{ b8_has_bowstring == 1:
    ~ b8_has_bowstring = 0
    ~ return 1
}
{ b8_has_guards == 1:
    ~ b8_has_guards = 0
    ~ return 1
}
{ b8_has_bowcase_leather == 1:
    ~ b8_has_bowcase_leather = 0
    ~ return 1
}
{ b8_has_bowcase_wood == 1:
    ~ b8_has_bowcase_wood = 0
    ~ return 1
}
{ b8_silver_sacks > 0:
    ~ b8_silver_sacks = b8_silver_sacks - 1
    ~ return 1
}
{ b8_has_silver_box == 1:
    ~ b8_has_silver_box = 0
    ~ return 1
}
{ b8_has_wine == 1:
    ~ b8_has_wine = 0
    ~ return 1
}
{ b8_has_water == 1:
    ~ b8_has_water = 0
    ~ return 1
}
{ b8_has_blanket == 1:
    ~ b8_has_blanket = 0
    ~ return 1
}
{ b8_has_robe == 1:
    ~ b8_has_robe = 0
    ~ return 1
}
{ b8_has_towel == 1:
    ~ b8_has_towel = 0
    ~ return 1
} // P11: stray wizard-reset block removed (VAR-wipe latent, no towel setter)
~ temp r = remove_one_pack_item()
{ r == 1:
    ~ return 1
}
{ b8_has_bluepills == 1:
    ~ b8_has_bluepills = 0
    ~ return 1
}
{ b8_has_sabito == 1:
    ~ b8_has_sabito = 0
    ~ return 1
}
{ b8_has_oede == 1:
    ~ b8_has_oede = 0
    ~ return 1
}
{ b8_has_tincture == 1:
    ~ b8_has_tincture = 0
    ~ return 1
}
{ b8_has_rendalim == 1:
    ~ b8_has_rendalim = 0
    ~ return 1
}
{ b8_has_alether == 1:
    ~ b8_has_alether = 0
    ~ return 1
}
{ b8_has_flask == 1:
    ~ b8_has_flask = 0
    ~ b8_flask_draughts = 0
    ~ return 1
}
{ b8_has_lantern == 1:
    ~ b8_has_lantern = 0
    ~ return 1
}
{ b8_laumspur8 == 1:
    ~ b8_laumspur8 = 0
    ~ return 1
}
// P13: Meals count as Backpack (269 meals-only fallback; M2 fix)
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
~ return 0

// ---------- Book08 P4: wizard helpers (rules-only, engine untouched) ----------
=== function b8_can_undo(page) ===
{ LIST_COUNT(magnakai) == 0:
    ~ return 0
}
{ LIST_COUNT(magnakai) >= 5:
    ~ return 0
}
~ return 1

=== b8_learn(d) ===
~ temp n = LIST_COUNT(magnakai)
{ n == 0:
    ~ b8_undo1 = d
}
{ n == 1:
    ~ b8_undo2 = d
}
{ n == 2:
    ~ b8_undo3 = d
}
{ n == 3:
    ~ b8_undo4 = d
}
{ n == 4:
    ~ b8_undo5 = d
}
~ magnakai += d
->->

=== b8_undo_last_pick ===
~ temp n = LIST_COUNT(magnakai)
{ n == 5:
    ~ magnakai -= b8_undo5
    ~ b8_undo5 = ()
}
{ n == 4:
    ~ magnakai -= b8_undo4
    ~ b8_undo4 = ()
}
{ n == 3:
    ~ magnakai -= b8_undo3
    ~ b8_undo3 = ()
}
{ n == 2:
    ~ magnakai -= b8_undo2
    ~ b8_undo2 = ()
}
{ n == 1:
    ~ magnakai -= b8_undo1
    ~ b8_undo1 = ()
}
->->

=== function b8_wm_can_undo(page) ===
{ LIST_COUNT(b8_wm) == 0:
    ~ return 0
}
{ LIST_COUNT(b8_wm) >= 5:
    ~ return 0
}
~ return 1

=== b8_wm_learn(w) ===
~ temp n = LIST_COUNT(b8_wm)
{ n == 0:
    ~ b8_wm_undo1 = w
}
{ n == 1:
    ~ b8_wm_undo2 = w
}
{ n == 2:
    ~ b8_wm_undo3 = w
}
{ n == 3:
    ~ b8_wm_undo4 = w
}
{ n == 4:
    ~ b8_wm_undo5 = w
}
~ b8_wm += w
->->

=== b8_wm_undo_last_pick ===
~ temp n = LIST_COUNT(b8_wm)
{ n == 5:
    ~ b8_wm -= b8_wm_undo5
    ~ b8_wm_undo5 = ()
}
{ n == 4:
    ~ b8_wm -= b8_wm_undo4
    ~ b8_wm_undo4 = ()
}
{ n == 3:
    ~ b8_wm -= b8_wm_undo3
    ~ b8_wm_undo3 = ()
}
{ n == 2:
    ~ b8_wm -= b8_wm_undo2
    ~ b8_wm_undo2 = ()
}
{ n == 1:
    ~ b8_wm -= b8_wm_undo1
    ~ b8_wm_undo1 = ()
}
->->

=== function b8_can_take_bow() ===
{ b8_bow_held() == 1:
    ~ return 0
}
{ b8_weapons_total() >= 2:
    ~ return 0
}
~ return 1

// P13 reserved (0 calls B8; sections use b8_arrows > 0 inline).
=== function b8_has_arrows() ===
{ b8_arrows > 0:
    ~ return 1
}
~ return 0

// ---------- Book08 P4: character creation (New pick-3 + WM 3-pick + kit 5/10 + Veteran 5/Tutelary carryover) ---------- // P10: comment fix
// B6 pattern, rules-only. Engine untouched. New rank Kai Master Superior (3 Magnakai). Veteran rank Tutelary (5 Magnakai, +1 bonus per Magnakai book). // P10: comment fix
// New: RNT CS/END/gold + pick 3/10 + WM 3/9 (Bow gates RNT) + kit 5/10 (Sword/Mace/Dagger/Bow/Quiver6/Rope/Laumspur1/Lantern/Meals3/Fireseeds3, Bow counts, Quiver Special, Fireseeds pocket) + circles max + Map/Backpack free.
// Veteran: CS/END steppers + carried Gold + RNT+10 pouch cap50 safekept + discard Kai + pick 5 fresh + WM 5-pick + weapons 2 total + Bow/Quiver/SilverBow + Shield/Sword/Firesphere/Helmet/SilverHelm/Chainmail/Waistcoat/Crystals/Mace + Backpack/Meals + circles max (Spirit completable, Fire+Solaris stack) + Map. // P10: comment fix
// Backpack/Meals ruling: New Backpack free, Meals via kit; Veteran Backpack Yes/No (No clears pack/meals/B8 pack VARs), Meals stepper pack-aware. Hunt skip via b8_require_meal (P3), not toolkit.
// Sommerswerd: Special-not-Weapon (+8 toolkit, 279 Sword is ordinary vault blade). Crystals: carried Specials (no B6-212 horse in B8).
// B6-only reset 0, not carryover: Small Silver Key/Brass Whistle/Varetta Map/Cess/Ring/Brooch/Lorestone(Varetta)/Jakan/Bronin/Taunor/Wine/Mirror. B8 finds in-book: Alether/Rendalim/SilverBow (42/87), Lorestone Ohrido (100 restore). // P11: comment fix
=== new_character ===
-> choose_path ->
->->

// Book08 P4: choose_path (New vs Veteran Book7). // P10: prompt fix
=== choose_path ===
{""}**New hero or Veteran hero from Book 7?**
+ [New hero] **New hero** ->
    ~ veteran_mode = 0
    -> new_character_new ->
    ->->
+ [Veteran hero] **Veteran hero** ->
    ~ veteran_mode = 1
    -> veteran_character ->
    ->->

// Book08 P4: veteran_character (manual carryover; 5 Magnakai fresh, WM 5-pick, steppers, toggles). // P10: comment fix
// Ranges: CS 10-19, END base 20-29, Gold carried 0-50 + RNT+10 pouch cap50 safekeeping. Kai discarded (disciplines=(), mastered inert). Rank Tutelary. // P10: comment fix
// Weapons up to 2 + Bow/Quiver/SilverBow separate (Bow counts to 2 via total, Quiver Special slung, SilverBow Special). Specials: Helmet/SilverHelm/Chainmail/Shield/Sword/Firesphere/Waistcoat/Crystal/GlowingCrystal/Mace. // P10: comment fix
=== veteran_character ===
~ disciplines = ()
~ magnakai = ()
~ b8_wm = ()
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
~ b8_undo1 = ()
~ b8_undo2 = ()
~ b8_undo3 = ()
~ b8_undo4 = ()
~ b8_undo5 = ()
~ b8_wm_undo1 = ()
~ b8_wm_undo2 = ()
~ b8_wm_undo3 = ()
~ b8_wm_undo4 = ()
~ b8_wm_undo5 = ()
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b8_has_bow = 0
~ b8_arrows = 0
~ b8_psi_immune = 0
~ b8_no_shield = 0
~ b8_no_sword = 0
~ b8_force_unarmed = 0
~ b8_no_2h = 0
~ b8_venom_mult = 0
~ b8_round_drain = 0
~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
~ b8_evade_max = 0
~ b8_win_rounds = 0
~ b8_adgana_doses = 0
~ b8_adgana_active = 0
~ b8_adgana_used = 0
~ b8_has_blanket = 0
~ b8_has_robe = 0
~ b8_has_towel = 0
~ b8_psi_mult = 1
~ b8_half_lloss = 0
~ b8_ignore_first_eloss = 0
~ b8_ignore_first_lloss = 0
~ b8_unarmed_rounds = 0
~ b8_cs_penalty71 = 0
~ b8_has_pass = 0
~ b8_has_lodestone = 0
~ b8_has_grey_ring = 0
~ b8_has_silver_bow = 0
~ b8_has_silver_box = 0
~ b8_silver_sacks = 0
~ b8_has_tincture = 0
~ b8_has_oede = 0
~ b8_has_alether = 0
~ b8_has_rendalim = 0
~ b8_has_bowcase_wood = 0
~ b8_has_bowcase_leather = 0
~ b8_has_guards = 0
~ b8_has_bowstring = 0
~ b8_has_herdos = 0
~ b8_has_vial = 0
~ b8_has_scroll = 0
~ b8_has_tharro_map = 0
~ b8_has_flask = 0
~ b8_flask_draughts = 0
~ b8_fireseeds = 0
~ b8_has_lantern = 0
~ b8_has_wine = 0
~ b8_has_water = 0
~ b8_has_sabito = 0
~ b8_has_bluepills = 0
~ b8_laumspur8 = 0
~ b8_has_power_key = 0
~ b8_has_skeleton_key = 0
~ b8_has_gold_key = 0
~ b8_has_parchment = 0
~ b8_has_whistle = 0
~ b8_has_amulet = 0
~ b8_has_quiver = 0
~ b8_has_jewelled_mace = 0
~ b8_met_jako = 0
~ b8_has_lorestone = 0
~ b8_doomstone_destroyed = 0
~ b8_knows_123 = 0
~ b8_stashed_weapons = ()
~ b8_stashed_bow = 0
~ b8_stashed_arrows = 0
~ b8_stashed_quiver = 0
~ b8_stashed_sword = 0
~ b8_stripped = 0
~ b8_circle_applied = 0
~ b8_safekept = 0
~ b8_vet_carried = 0
~ b8_vet_pouch = -1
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
    ~ b8_vet_carried = gold
    -> vet_gold_pouch
+ [Back] **Back** -> vet_end
- (vet_gold_pouch)
// P4: sticky pouch (roll once, Back reuses).
{ b8_vet_pouch == -1:
    ~ b8_vet_pouch = roll_rnt() + 10
}
~ temp pouch = b8_vet_pouch
~ temp total = gold + pouch
~ b8_safekept = 0
{ total > 50:
    ~ b8_safekept = total - 50
    ~ gold = 50
- else:
    ~ gold = total
}
{""}**Pouch RNT+10 = {pouch}. Carried {b8_vet_carried} + pouch = {total}, Pouch {gold}, Safekept {b8_safekept} (max 50, excess at Monastery).**
+ [Keep pouch] **Keep pouch** -> vet_disc
+ [Back to carried] **Back to carried** ->
    ~ gold = b8_vet_carried
    ~ b8_safekept = 0
    -> vet_gold
- (vet_disc)
{ LIST_COUNT(magnakai) >= 5:
    -> vet_disc_review
}
~ b8_revert_circle_end()
{""}**Veteran: choose 5 Magnakai (fresh, Kai discarded, +1 bonus). ({5 - LIST_COUNT(magnakai)} left.) Picked: {magnakai}.**
+ { page == 0 and not b8_has_disc(Weaponmastery) } [Weaponmastery] **Weaponmastery** -> b8_learn(Weaponmastery) -> vet_disc
+ { page == 0 and not b8_has_disc(AnimalControl) } [Animal Control] **Animal Control** -> b8_learn(AnimalControl) -> vet_disc
+ { page == 0 and not b8_has_disc(Curing) } [Curing] **Curing** -> b8_learn(Curing) -> vet_disc
+ { page == 0 and not b8_has_disc(Invisibility) } [Invisibility] **Invisibility** -> b8_learn(Invisibility) -> vet_disc
+ { page == 0 and not b8_has_disc(Huntmastery) } [Huntmastery] **Huntmastery** -> b8_learn(Huntmastery) -> vet_disc
+ { page == 1 and not b8_has_disc(Pathsmanship) } [Pathsmanship] **Pathsmanship** -> b8_learn(Pathsmanship) -> vet_disc
+ { page == 1 and not b8_has_disc(PsiSurge) } [Psi-surge] **Psi-surge** -> b8_learn(PsiSurge) -> vet_disc
+ { page == 1 and not b8_has_disc(PsiScreen) } [Psi-screen] **Psi-screen** -> b8_learn(PsiScreen) -> vet_disc
+ { page == 1 and not b8_has_disc(Nexus) } [Nexus] **Nexus** -> b8_learn(Nexus) -> vet_disc
+ { page == 1 and not b8_has_disc(Divination) } [Divination] **Divination** -> b8_learn(Divination) -> vet_disc
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> vet_disc
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> vet_disc
+ { b8_can_undo(page) == 1 } [Undo last] **Undo last** -> b8_undo_last_pick -> vet_disc
+ [Back to Gold] **Back to Gold** ->
    ~ gold = b8_vet_carried
    ~ b8_safekept = 0
    -> vet_gold
- (vet_disc_review)
{""}**Picked 5: {magnakai}. Kai discarded.**
+ [Keep 5] **Keep 5** -> vet_wm_check
+ [Undo last] **Undo last** -> b8_undo_last_pick -> vet_disc
+ [Back to Gold] **Back to Gold** ->
    ~ gold = b8_vet_carried
    ~ b8_safekept = 0
    -> vet_gold
- (vet_wm_check)
{ b8_has_disc(Weaponmastery):
    -> vet_wm_pick
- else:
    -> vet_weapons
}
- (vet_wm_pick)
{ LIST_COUNT(b8_wm) >= 5:
    -> vet_wm_review
}
{""}**Veteran Weaponmastery: choose 5 weapons. ({5 - LIST_COUNT(b8_wm)} left.) Picked: {b8_wm}.**
+ { wm_page == 0 and not (b8_wm ? WMAxe) } [Axe] **Axe** -> b8_wm_learn(WMAxe) -> vet_wm_pick
+ { wm_page == 0 and not (b8_wm ? WMSword) } [Sword (covers Bone Sword)] **Sword (covers Bone Sword)** -> b8_wm_learn(WMSword) -> vet_wm_pick
+ { wm_page == 0 and not (b8_wm ? WMDagger) } [Dagger] **Dagger** -> b8_wm_learn(WMDagger) -> vet_wm_pick
+ { wm_page == 0 and not (b8_wm ? WMMace) } [Mace] **Mace** -> b8_wm_learn(WMMace) -> vet_wm_pick
+ { wm_page == 0 and not (b8_wm ? WMQuarterstaff) } [Quarterstaff] **Quarterstaff** -> b8_wm_learn(WMQuarterstaff) -> vet_wm_pick
+ { wm_page == 1 and not (b8_wm ? WMSpear) } [Spear] **Spear** -> b8_wm_learn(WMSpear) -> vet_wm_pick
+ { wm_page == 1 and not (b8_wm ? WMWarhammer) } [Warhammer] **Warhammer** -> b8_wm_learn(WMWarhammer) -> vet_wm_pick
+ { wm_page == 1 and not (b8_wm ? WMBroadsword) } [Broadsword] **Broadsword** -> b8_wm_learn(WMBroadsword) -> vet_wm_pick
+ { wm_page == 1 and not (b8_wm ? WMBow) } [Bow (RNT +3)] **Bow (RNT +3)** -> b8_wm_learn(WMBow) -> vet_wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_wm_pick
+ { b8_wm_can_undo(wm_page) == 1 } [Undo last] **Undo last** -> b8_wm_undo_last_pick -> vet_wm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc
- (vet_wm_review)
{""}**Weaponmastery 5: {b8_wm}.**
+ [Keep weapons] **Keep weapons** -> vet_weapons
+ [Undo last] **Undo last** -> b8_wm_undo_last_pick -> vet_wm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc
- (vet_weapons)
{""}**Veteran: carry up to 2 weapons (Bow counts). ({weapons} Bow {b8_has_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b8_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b8_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b8_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b8_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b8_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b8_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b8_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b8_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b8_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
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
+ { b8_has_bow == 1 or b8_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b8_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b8_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
{ b8_weapons_total() == 0:
    {""}**Warning: no Weapons - empty hands fight at -4 (Bow alone still -4).**
}
{""}**Veteran: carry Quiver (6 Arrows, Special slung)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b8_has_quiver = 1
    ~ b8_arrows = 6
    -> vet_silverbow
+ [No Quiver] **No Quiver** ->
    ~ b8_has_quiver = 0
    ~ b8_arrows = 0
    -> vet_silverbow
+ [Back] **Back** -> vet_bow
- (vet_silverbow)
// P10: B6 Silver Bow carryover (B7 dropped, B8 168/304 chain; counts as Bow, no extra bonus).
{""}**Veteran: carry Silver Bow of Duadon? (Special, counts as Bow for gates).**
+ [Yes Silver Bow] **Yes Silver Bow** ->
    ~ b8_has_silver_bow = 1
    -> vet_special_silverhelm
+ [No Silver Bow] **No Silver Bow** ->
    ~ b8_has_silver_bow = 0
    -> vet_special_silverhelm
+ [Back] **Back** -> vet_quiver
- (vet_special_silverhelm)
// P10: Silver Helm carryover (Special +2CS toolkit, exclusive vs Helmet +2END; 242 swap).
{""}**Veteran: carry Silver Helm? (+2 CS, exclusive vs Helmet)**
+ [Yes Silver Helm] **Yes Silver Helm** ->
    { special ? Helmet:
        ~ special -= Helmet
        ~ lw_end_max = lw_end_max - 2
        ~ lw_end = lw_end - 2
        { lw_end < 1:
            ~ lw_end = 1
        }
    }
    ~ special += SilverHelm
    -> vet_special_helmet
+ [No Silver Helm] **No Silver Helm** ->
    ~ special -= SilverHelm
    -> vet_special_helmet
+ [Back] **Back** -> vet_silverbow
- (vet_special_helmet)
{""}**Veteran: carry Helmet? (auto +2 END, skipped if Silver Helm worn)**
+ [Yes Helmet] **Yes Helmet** ->
    { special ? SilverHelm == 0 and special ? Helmet == 0:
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
+ [Back] **Back** -> vet_special_silverhelm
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
    -> vet_special_mace
+ [No Glowing Crystal] **No Glowing Crystal** ->
    ~ special -= GlowingCrystal
    -> vet_special_mace
+ [Back] **Back** -> vet_special_crystal
- (vet_special_mace)
// P10: Jewelled Mace carryover (Special VAR; 242 swap). // P13: no combat bonus (b8_mace_bonus reserved 0).
{""}**Veteran: carry Jewelled Mace? (Special)**
+ [Yes Mace] **Yes Mace** ->
    ~ b8_has_jewelled_mace = 1
    -> vet_pack
+ [No Mace] **No Mace** ->
    ~ b8_has_jewelled_mace = 0
    -> vet_pack
+ [Back] **Back** -> vet_special_glow
- (vet_pack)
{""}**Veteran: carry Backpack?**
+ [Yes Backpack] **Yes Backpack** ->
    ~ has_backpack = 1
    -> vet_pack_lantern
+ [No Backpack] **No Backpack** ->
    ~ has_backpack = 0
    ~ meals = 0
    ~ pack = ()
    ~ laumspur = 0
    ~ healing_potion = 0
    ~ laumspur_potion = 0
    ~ red_laumspur = 0
    ~ b8_has_lantern = 0
    ~ b8_has_wine = 0
    ~ b8_has_water = 0
    ~ b8_has_sabito = 0
    ~ b8_has_bluepills = 0
    ~ b8_has_blanket = 0
    ~ b8_has_robe = 0
    ~ b8_has_towel = 0
    ~ b8_has_silver_box = 0
    ~ b8_silver_sacks = 0
    ~ b8_has_tincture = 0
    ~ b8_has_oede = 0
    ~ b8_has_alether = 0
    ~ b8_has_rendalim = 0
    ~ b8_has_bowcase_wood = 0
    ~ b8_has_bowcase_leather = 0
    ~ b8_has_guards = 0
    ~ b8_has_bowstring = 0
    ~ b8_has_flask = 0
    ~ b8_flask_draughts = 0
    ~ b8_laumspur8 = 0 // P11: flask clears added (moot pre-0, hygiene)
    -> vet_meals
+ [Back] **Back** -> vet_special_mace
- (vet_pack_lantern)
// P13: Veteran Lantern carryover (Backpack light; Firesphere alternative; M4 fix)
{""}**Veteran: carry Lantern? (Backpack, light)**
+ {has_backpack == 1 and pack_used() + 1 <= 8} [Yes Lantern] **Yes Lantern** ->
    ~ b8_has_lantern = 1
    -> vet_pack_oede
+ [No Lantern] **No Lantern** ->
    ~ b8_has_lantern = 0
    -> vet_pack_oede
+ [Back] **Back** -> vet_pack
- (vet_pack_oede)
// P13: Veteran Oede carryover (Backpack herb; B7 carry; gates 156/261/268/317/331 live; M5 fix)
{""}**Veteran: carry Oede herb? (Backpack)**
+ {has_backpack == 1 and pack_used() + 1 <= 8} [Yes Oede] **Yes Oede** ->
    ~ b8_has_oede = 1
    -> vet_meals
+ [No Oede] **No Oede** ->
    ~ b8_has_oede = 0
    -> vet_meals
+ [Back] **Back** -> vet_pack_lantern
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
+ [Back] **Back** -> vet_pack_oede
- (vet_meals_nopack)
~ meals = 0
{""}**No Backpack: Meals 0.**
+ [Continue] **Continue** -> vet_review
+ [Back] **Back** -> vet_pack
- (vet_review)
~ b8_revert_circle_end()
~ b8_apply_circle_end()
{""}**Veteran hero ready. Magnakai: {magnakai}. WM {b8_wm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold} (Safekept {b8_safekept}). Weapons {weapons}. Bow {b8_has_bow}. SilverBow {b8_has_silver_bow}. Mace {b8_has_jewelled_mace}. Arrows {b8_arrows}. Meals {meals}/8, Pack {pack}, Special {special}. Backpack {has_backpack}. Rank Tutelary. Kai discarded.**
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ lw_end = lw_end_max
~ special += Map
~ special -= Seal
{""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}, Bow {b8_has_bow}, Arrows {b8_arrows}.**
{""}**Magnakai: {magnakai}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
->->

=== new_character_new ===
// Book08 P4: full reset for restart/re-entry.
~ disciplines = ()
~ magnakai = ()
~ b8_wm = ()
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
~ b8_undo1 = ()
~ b8_undo2 = ()
~ b8_undo3 = ()
~ b8_undo4 = ()
~ b8_undo5 = ()
~ b8_wm_undo1 = ()
~ b8_wm_undo2 = ()
~ b8_wm_undo3 = ()
~ b8_wm_undo4 = ()
~ b8_wm_undo5 = ()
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
~ b8_has_bow = 0
~ b8_arrows = 0
~ b8_psi_immune = 0
~ b8_no_shield = 0
~ b8_no_sword = 0
~ b8_force_unarmed = 0
~ b8_no_2h = 0
~ b8_venom_mult = 0
~ b8_round_drain = 0
~ b8_double_enemy = 0
    ~ b8_psi_mult = 1
    ~ b8_half_lloss = 0
    ~ b8_ignore_first_eloss = 0
    ~ b8_ignore_first_lloss = 0
    ~ b8_unarmed_rounds = 0
~ b8_evade_max = 0
~ b8_win_rounds = 0
~ b8_adgana_doses = 0
~ b8_adgana_active = 0
~ b8_adgana_used = 0
~ b8_has_blanket = 0
~ b8_has_robe = 0
~ b8_has_towel = 0
~ b8_psi_mult = 1
~ b8_half_lloss = 0
~ b8_ignore_first_eloss = 0
~ b8_ignore_first_lloss = 0
~ b8_unarmed_rounds = 0
~ b8_cs_penalty71 = 0
~ b8_has_pass = 0
~ b8_has_lodestone = 0
~ b8_has_grey_ring = 0
~ b8_has_silver_bow = 0
~ b8_has_silver_box = 0
~ b8_silver_sacks = 0
~ b8_has_tincture = 0
~ b8_has_oede = 0
~ b8_has_alether = 0
~ b8_has_rendalim = 0
~ b8_has_bowcase_wood = 0
~ b8_has_bowcase_leather = 0
~ b8_has_guards = 0
~ b8_has_bowstring = 0
~ b8_has_herdos = 0
~ b8_has_vial = 0
~ b8_has_scroll = 0
~ b8_has_tharro_map = 0
~ b8_has_flask = 0
~ b8_flask_draughts = 0
~ b8_fireseeds = 0
~ b8_has_lantern = 0
~ b8_has_wine = 0
~ b8_has_water = 0
~ b8_has_sabito = 0
~ b8_has_bluepills = 0
~ b8_laumspur8 = 0
~ b8_has_power_key = 0
~ b8_has_skeleton_key = 0
~ b8_has_gold_key = 0
~ b8_has_parchment = 0
~ b8_has_whistle = 0
~ b8_has_amulet = 0
~ b8_has_quiver = 0
~ b8_has_jewelled_mace = 0
~ b8_met_jako = 0
~ b8_has_lorestone = 0
~ b8_doomstone_destroyed = 0
~ b8_knows_123 = 0
~ b8_stashed_weapons = ()
~ b8_stashed_bow = 0
~ b8_stashed_arrows = 0
~ b8_stashed_quiver = 0
~ b8_stashed_sword = 0
~ b8_stripped = 0
~ b8_circle_applied = 0
~ b8_safekept = 0
~ b8_vet_carried = 0
~ b8_vet_pouch = -1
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
+ { page == 0 and not b8_has_disc(Weaponmastery) } [Weaponmastery] **Weaponmastery** -> b8_learn(Weaponmastery) -> pick
+ { page == 0 and not b8_has_disc(AnimalControl) } [Animal Control] **Animal Control** -> b8_learn(AnimalControl) -> pick
+ { page == 0 and not b8_has_disc(Curing) } [Curing] **Curing** -> b8_learn(Curing) -> pick
+ { page == 0 and not b8_has_disc(Invisibility) } [Invisibility] **Invisibility** -> b8_learn(Invisibility) -> pick
+ { page == 0 and not b8_has_disc(Huntmastery) } [Huntmastery] **Huntmastery** -> b8_learn(Huntmastery) -> pick
+ { page == 1 and not b8_has_disc(Pathsmanship) } [Pathsmanship] **Pathsmanship** -> b8_learn(Pathsmanship) -> pick
+ { page == 1 and not b8_has_disc(PsiSurge) } [Psi-surge] **Psi-surge** -> b8_learn(PsiSurge) -> pick
+ { page == 1 and not b8_has_disc(PsiScreen) } [Psi-screen] **Psi-screen** -> b8_learn(PsiScreen) -> pick
+ { page == 1 and not b8_has_disc(Nexus) } [Nexus] **Nexus** -> b8_learn(Nexus) -> pick
+ { page == 1 and not b8_has_disc(Divination) } [Divination] **Divination** -> b8_learn(Divination) -> pick
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> pick
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> pick
+ { b8_can_undo(page) == 1 } [Undo last] **Undo last** -> b8_undo_last_pick -> pick
- (review)
{""}**Picked 3: {magnakai}.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b8_undo_last_pick -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b8_has_disc(Weaponmastery):
    -> wm_pick
- else:
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b8_wm) >= 3:
    -> wm_review
}
{""}**Weaponmastery: choose 3 weapons. ({3 - LIST_COUNT(b8_wm)} left.) Picked: {b8_wm}. Bow gates RNT +3.**
+ { wm_page == 0 and not (b8_wm ? WMAxe) } [Axe] **Axe** -> b8_wm_learn(WMAxe) -> wm_pick
+ { wm_page == 0 and not (b8_wm ? WMSword) } [Sword (covers Bone Sword)] **Sword (covers Bone Sword)** -> b8_wm_learn(WMSword) -> wm_pick
+ { wm_page == 0 and not (b8_wm ? WMDagger) } [Dagger] **Dagger** -> b8_wm_learn(WMDagger) -> wm_pick
+ { wm_page == 0 and not (b8_wm ? WMMace) } [Mace] **Mace** -> b8_wm_learn(WMMace) -> wm_pick
+ { wm_page == 0 and not (b8_wm ? WMQuarterstaff) } [Quarterstaff] **Quarterstaff** -> b8_wm_learn(WMQuarterstaff) -> wm_pick
+ { wm_page == 1 and not (b8_wm ? WMSpear) } [Spear] **Spear** -> b8_wm_learn(WMSpear) -> wm_pick
+ { wm_page == 1 and not (b8_wm ? WMWarhammer) } [Warhammer] **Warhammer** -> b8_wm_learn(WMWarhammer) -> wm_pick
+ { wm_page == 1 and not (b8_wm ? WMBroadsword) } [Broadsword] **Broadsword** -> b8_wm_learn(WMBroadsword) -> wm_pick
+ { wm_page == 1 and not (b8_wm ? WMBow) } [Bow (RNT +3)] **Bow (RNT +3)** -> b8_wm_learn(WMBow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ { b8_wm_can_undo(wm_page) == 1 } [Undo last] **Undo last** -> b8_wm_undo_last_pick -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Weaponmastery 3: {b8_wm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b8_wm_undo_last_pick -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b8_revert_circle_end()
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
~ b8_has_bow = 0
~ b8_arrows = 0
~ b8_has_quiver = 0
~ b8_fireseeds = 0
~ b8_has_lantern = 0
~ b8_has_wine = 0
~ b8_has_water = 0
~ b8_has_sabito = 0
~ b8_has_bluepills = 0
~ b8_has_blanket = 0
~ b8_has_robe = 0
~ b8_has_towel = 0
~ b8_psi_mult = 1
~ b8_half_lloss = 0
~ b8_ignore_first_eloss = 0
~ b8_ignore_first_lloss = 0
~ b8_unarmed_rounds = 0
~ b8_cs_penalty71 = 0
~ b8_has_pass = 0
~ b8_has_lodestone = 0
~ b8_has_grey_ring = 0
~ b8_has_silver_bow = 0
~ b8_has_silver_box = 0
~ b8_silver_sacks = 0
~ b8_has_tincture = 0
~ b8_has_oede = 0
~ b8_has_alether = 0
~ b8_has_rendalim = 0
~ b8_has_bowcase_wood = 0
~ b8_has_bowcase_leather = 0
~ b8_has_guards = 0
~ b8_has_bowstring = 0
~ b8_has_herdos = 0
~ b8_has_vial = 0
~ b8_has_scroll = 0
~ b8_has_tharro_map = 0
~ b8_has_flask = 0
~ b8_flask_draughts = 0
~ b8_laumspur8 = 0
~ b8_has_power_key = 0
~ b8_has_skeleton_key = 0
~ b8_has_gold_key = 0
~ b8_has_parchment = 0
~ b8_has_whistle = 0
~ b8_has_amulet = 0
~ b8_has_jewelled_mace = 0
~ b8_met_jako = 0
~ b8_has_lorestone = 0
~ b8_doomstone_destroyed = 0
~ b8_knows_123 = 0
~ kit_picks = 0
~ kit_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 5:
    -> armoury_done
}
{""}**Outfitting: take up to 5 ({5 - kit_picks} left). Weapons {weapons}. Bow {b8_has_bow}. Arrows {b8_arrows}. Meals {meals}. Pack {pack}. Special {special}.**
+ { kit_page == 0 and not (weapons ? Sword) and b8_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Mace) and b8_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Dagger) and b8_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b8_can_take_bow() == 1 } [Bow] **Bow** ->
    ~ b8_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b8_has_quiver == 0 } [Quiver (6 Arrows)] **Quiver (6 Arrows)** ->
    ~ b8_has_quiver = 1
    ~ b8_arrows = 6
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
+ { kit_page == 2 and b8_has_lantern == 0 and pack_used() + 1 <= 8 } [Lantern] **Lantern** ->
    ~ b8_has_lantern = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 2 and meals == 0 and pack_used() + 3 <= 8 } [3 Meals] **3 Meals** ->
    ~ add_meals(3)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 2 and b8_fireseeds == 0 } [3 Fireseeds] **3 Fireseeds** ->
    ~ b8_fireseeds = 3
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
{ b8_has_bow == 1 and b8_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - find Quiver in adventure.**
}
~ b8_revert_circle_end()
~ b8_apply_circle_end()
{""}**Outfitting done. You keep a Backpack and a Map of Dessi. Rank Kai Master Superior.**
{""}**Meals {meals}/8, Pack {pack}, Special {special}, Weapons {weapons}, Bow {b8_has_bow}, Arrows {b8_arrows}.**
{""}**Magnakai: {magnakai}. WM {b8_wm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
+ [Keep hero] **Keep hero** ->->
+ {kit_picks < 5} [Back to outfitting] **Back to outfitting** -> armoury_pick
+ {kit_picks > 0} [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new


