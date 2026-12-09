// rules.ink - Book 14 per-book extensions + character-creation wizard(s).
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// P0: header scaffold (GrandMaster LIST + pack_cap=10 + pack stubs).
// P1: real combat (B13-pattern clones: combat/temp/win_branch/threshold) + b14_effective_cs
// (Grand Weaponmastery +5 replacing retained Weaponmastery +3, retained Psi-surge/Mindblast,
// GM Kai-surge toggle +8/-1 exclusive, GM Deliverance +20 at END<=8 once-per-book) + GM/retained
// discipline state + GWM mastered slots + Bow/ammo wiring + Guardian helper (count>=5) +
// psychic double/half + flat round-drain flags (sect census in decisions.log). P0 pack_cap kept.
// P2: multi-slot pack_used (per-book VAR toggles 1 slot each; Laumspur doses via pack LIST
// Herbs slot) + B14 item toggles/doses + b14_offer_weapon/bow + basic meals + lose-one loss
// + election once-only flags (sects23/50/131/320, footnotes 7/9/15).
// P3: Curing tick + Laumspur post-combat offer + meal/restore actual-delta upgrades (enrich_p3).
// WIZ: creation wizards at end of file (New 4-of-12 + Veteran 5; both paths set pack_cap=10 before any pack offer).

// P0/P1: Grand Master disciplines (12; the grand_master LIST is the 12 discipline booleans,
// all default absent; populated by the WIZ wizards. All Kai+Magnakai retained in the
// Retained list below, populated by default; toolkit disciplines stays ()).
LIST GrandMaster = GrandWeaponmastery, AnimalMastery, Deliverance, Assimilance, GrandHuntmastery, GrandPathsmanship, KaiSurge, KaiScreen, GrandNexus, Telegnosis, MagiMagic, KaiAlchemy
VAR grand_master = ()

=== function b14_has_gm(d) ===
~ return grand_master ? d

// P1: Guardian rank (5+ GM disciplines; New hero starts at 4, never Guardian).
=== function b14_gm_count() ===
~ return LIST_COUNT(grand_master)

=== function b14_is_guardian() ===
{ LIST_COUNT(grand_master) >= 5:
    ~ return 1
}
~ return 0

// P1: retained Kai/Magnakai disciplines (all auto-proficient for a Grand Master; B13 pattern).
LIST Retained = RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination
VAR retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)

=== function b14_has_retained(d) ===
~ return retained ? d

// P0/P1: pack count (toolkit calls pack_used/add_pack; single-slot count via pack_cap for this book).
// P2: multi-slot count (pack LIST + meals + P2 VAR toggles below, 1 slot each; Oede doses 1 slot).
=== function pack_used() ===
~ temp used14 = LIST_COUNT(pack) + meals
{ b14_has_rope == 1:
    ~ used14 = used14 + 1
}
{ b14_has_brass_key == 1:
    ~ used14 = used14 + 1
}
{ b14_has_copper_key == 1:
    ~ used14 = used14 + 1
}
{ b14_has_green_key == 1:
    ~ used14 = used14 + 1
}
{ b14_has_black_key == 1:
    ~ used14 = used14 + 1
}
{ b14_has_whistle == 1:
    ~ used14 = used14 + 1
}
{ b14_has_tinderbox == 1:
    ~ used14 = used14 + 1
}
{ b14_has_lantern == 1:
    ~ used14 = used14 + 1
}
{ b14_has_silver_bowl == 1:
    ~ used14 = used14 + 1
}
{ b14_has_hammer == 1:
    ~ used14 = used14 + 1
}
{ b14_has_vial_gold_dust == 1:
    ~ used14 = used14 + 1
}
{ b14_has_conch_shell == 1:
    ~ used14 = used14 + 1
}
{ b14_has_silver_flask == 1:
    ~ used14 = used14 + 1
}
{ b14_has_comb == 1:
    ~ used14 = used14 + 1
}
{ b14_has_wine == 1:
    ~ used14 = used14 + 1
}
{ b14_dose_oede > 0:
    ~ used14 = used14 + 1
}
~ return used14

=== function add_pack(item) ===
{ has_backpack == 0:
    ~ return 0
}
{ pack ? item:
    ~ return 0
}
{ pack_used() >= pack_cap:
    ~ return 0
}
~ pack += item
~ return 1

// P1: Grand Weaponmastery mastered-weapon slots (later wizard populates; default none).
// 10 slots; Short Sword maps to Sword at match time (no ShortSword weapon in the toolkit Armory).
LIST B14GWM = GWM_Axe, GWM_Sword, GWM_ShortSword, GWM_Dagger, GWM_Mace, GWM_Quarterstaff, GWM_Spear, GWM_Warhammer, GWM_Broadsword, GWM_Bow
VAR b14_gwm = ()

// P1: state (combat flags + GM hooks + Bow/ammo wiring; spends coded at P9 entry erases).
VAR b14_psi_immune = 0 // P1: Psi-surge ineffective this combat (set by enrich; cleared at exit)
VAR b14_kai_immune = 0 // P1: all psychic attack ineffective this combat (set by enrich; cleared at exit)
VAR b14_force_unarmed = 0
VAR b14_unarmed_rounds = 0 // P1: forced-unarmed rounds at combat start (clone parity; never set nonzero in B14, R2 audit)
VAR b14_win_rounds = 0
VAR b14_kai_surge = 0 // P1: Kai-surge toggle (auto-enabled at combat entry if KaiSurge held; cleared at exit)
VAR b14_kai_bonus = 8 // P1: Kai-surge CS bonus (reset to 8 at combat exit)
VAR b14_deliverance_used = 0 // P1: Deliverance once-per-book flag (source once/20-days simplified; no day counter exists)
VAR b14_has_bow = 0 // P1: Bow-held flag (set by P2 offers + WIZ wizards; silver via b14_has_silver_bow + b14_bow_held)
VAR b14_arrows = 0 // P1: arrow count (cap 6 via Quiver takes/wizards; spends at P9 entry erases)
VAR b14_has_silver_bow = 0 // WIZ/P9: Silver Bow of Duadon (Vet Special; fully wired P9: bow_held/weapons_total/offer swaps; declaration here so b14_bow_held can read it)
VAR b14_psychic_double = 0 // P1: double all psychic CS bonuses this combat (set by enrich; cleared at exit)
VAR b14_guardian_double = 0 // P1: double psychic bonuses only if Guardian+KaiSurge (set by enrich; cleared at exit)
VAR b14_kai_half = 0 // P1: Kai-surge CS bonus halved this combat (set by enrich; cleared at exit)
VAR b14_flat_lloss = 0 // P1: flat END loss every round added to CRT loss (set by enrich; cleared at exit)
VAR b14_abort_below12 = 0 // R1: sect128 abort fight at END<12 (set by enrich_p1 knot; cleared at combat exit)
VAR b14_has_rope = 0 // P2: Rope (Backpack, 1 space; takes sects76/114; gate sects164/277 RNT)

// ---------- P1: weapon bonuses ----------

=== function b14_wm_has_melee() ===
{ LIST_COUNT(weapons) > 0:
    ~ return 1
}
{ has_sommerswerd() == 1:
    ~ return 1
}
{ special ? MagicSpear:
    ~ return 1
}
~ return 0

=== function b14_gwm_has_melee() ===
{ weapons ? Axe and b14_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b14_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b14_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b14_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b14_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b14_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b14_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Quarterstaff and b14_gwm ? GWM_Quarterstaff:
    ~ return 1
}
{ weapons ? Spear and b14_gwm ? GWM_Spear:
    ~ return 1
}
{ weapons ? Warhammer and b14_gwm ? GWM_Warhammer:
    ~ return 1
}
{ weapons ? Broadsword and b14_gwm ? GWM_Broadsword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b14_gwm ? GWM_Sword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b14_gwm ? GWM_ShortSword:
    ~ return 1
}
{ special ? MagicSpear and b14_gwm ? GWM_Spear:
    ~ return 1
}
~ return 0

=== function b14_bonus_weaponmastery() ===
// P1: Grand Weaponmastery +5 with a mastered weapon REPLACES retained Weaponmastery +3
// (frontmatter footnote: replaced, not cumulative); retained +3 when GWM absent or
// the held weapon is not a mastered one. No bonus while forced unarmed.
{ b14_force_unarmed == 1:
    ~ return 0
}
{ b14_has_gm(GrandWeaponmastery) == 1 and b14_gwm_has_melee() == 1:
    ~ return 5
}
{ b14_has_retained(RetWeaponmastery) == 1 and b14_wm_has_melee() == 1:
    ~ return 3
}
~ return 0

=== function b14_gwm_bow() ===
// P1: Grand Weaponmastery with Bow mastered (bow-shot RNT sects add their sect number).
{ b14_has_gm(GrandWeaponmastery) == 1 and b14_gwm ? GWM_Bow:
    ~ return 1
}
~ return 0

// ---------- P1: psychic bonuses (Kai-surge / Psi-surge / Mindblast, mutually exclusive) ----------

=== function b14_kai_active(immune_mb) ===
{ b14_kai_surge == 0:
    ~ return 0
}
{ b14_has_gm(KaiSurge) == 0:
    ~ return 0
}
{ b14_kai_immune == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b14_psi_active(immune_mb) ===
{ b14_kai_active(immune_mb) == 1:
    ~ return 0
}
{ b14_has_gm(KaiSurge) == 1 and immune_mb == 0 and b14_kai_immune == 0:
    ~ return 0
}
{ b14_psi_immune == 1:
    ~ return 0
}
{ b14_kai_immune == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0


=== function b14_bonus_psychic(immune_mb) ===
// P1 priority (never simultaneous): Kai-surge toggle +8, else GM Kai-surge Mindblast +4 free,
// else retained Psi-surge +4 (cost 2/round in combat fns), else retained Mindblast +2 free.
// Gates: surge needs END>6; per-combat immunity flags above; immune_mb arg blocks Mindblast only.
// Sect variants: kai_half halves the Kai-surge bonus; psychic_double doubles any psychic bonus;
// guardian_double doubles any psychic bonus only at Guardian rank with KaiSurge held.
~ temp base = 0
~ temp is_kai = 0
{ b14_kai_active(immune_mb) == 1:
    ~ base = b14_kai_bonus
    ~ is_kai = 1
}
{ is_kai == 0 and b14_has_gm(KaiSurge) == 1 and immune_mb == 0 and b14_kai_immune == 0 and b14_psi_immune == 0:
    ~ base = 4
}
{ is_kai == 0 and base == 0 and b14_psi_active(immune_mb) == 1:
    ~ base = 4
}
{ is_kai == 0 and base == 0 and immune_mb == 0 and b14_kai_immune == 0 and b14_psi_immune == 0:
    ~ base = 2
}
{ is_kai == 1 and b14_kai_half == 1:
    ~ base = base / 2
}
{ b14_psychic_double == 1:
    ~ base = base * 2
}
{ b14_guardian_double == 1 and b14_is_guardian() == 1 and b14_has_gm(KaiSurge) == 1:
    ~ base = base * 2
}
~ return base

// ---------- P1: effective CS ----------

=== function b14_effective_cs(immune_mb) ===
~ temp cs = effective_cs(immune_mb)
// P1: forced-unarmed rounds: weapon bonuses off (Sommerswerd +8 cancelled here; WM/GWM
// suppressed in b14_bonus_weaponmastery).
{ b14_force_unarmed == 1:
    { has_sommerswerd() == 1:
        ~ cs = cs - 8
    }
}
// P1: retained Weaponmastery unarmed mastery (frontmatter: no CS loss bare-handed) undoes
// the toolkit -4 whenever genuinely weaponless (LIST empty, no Somm/MagicSpear, not
// already suppressed).
{ b14_has_retained(RetWeaponmastery) == 1 and suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
    ~ cs = cs + 4
}
~ cs = cs + b14_bonus_weaponmastery()
~ cs = cs + b14_bonus_psychic(immune_mb)
~ return cs

// ---------- P1: Bow / ammo helpers (takes wired P2/WIZ; strict-fire gates P9) ----------

// P10: silver-retention ruling (sects102/199): raw loss wording names only the generic Bow
// (0 Silver Bow sentences at either loss; sect102 erase parenthetical targets the Weapons
// List, and the Silver Bow is a frontmatter Special Item). Losses clear only the plain Bow
// flag (had-guarded); quiver retained, arrows already spent at P9 entry erases. A silver-only
// shooter retains the Silver Bow (B13-sect221 ruling style; see enrich_p10 header).
=== function b14_bow_held() ===
// P9: Silver Bow counts as held Bow for fire gates (B13 parity; B14 frontmatter-only, 0 in-sect offers).
{ b14_has_bow == 1:
    ~ return 1
}
{ b14_has_silver_bow == 1:
    ~ return 1
}
~ return 0

=== function b14_use_arrow() ===
{ b14_bow_held() == 0:
    ~ return 0
}
{ b14_arrows > 0:
    ~ b14_arrows = b14_arrows - 1
    ~ return 1
}
~ return 0

// ---------- P1: combat flag clearing (all exits) ----------

=== function b14_clear_combat_flags() ===
~ clear_potion()
~ clear_alether()
~ suppress_unarmed = 0
~ double_eloss = 0
~ b14_psi_immune = 0
~ b14_kai_immune = 0
~ b14_force_unarmed = 0
~ b14_unarmed_rounds = 0
~ b14_kai_surge = 0
~ b14_kai_bonus = 8
~ b14_psychic_double = 0
~ b14_guardian_double = 0
~ b14_kai_half = 0
~ b14_flat_lloss = 0
~ b14_abort_below12 = 0
~ return 1

// ---------- P1: combat ----------

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// P1: cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b14_win_rounds = 0
    ~ b14_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b14_win_rounds = 0
{ b14_has_gm(KaiSurge) == 1:
    ~ b14_kai_surge = 1
}
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp cs_now = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ temp psi_now = 0
~ temp kai_now = 0
~ temp psi_loss = 0
~ temp kai_loss = 0
~ combat_result = ""
- (loop)
~ round = round + 1
{ b14_unarmed_rounds > 0:
    { round <= b14_unarmed_rounds:
        ~ b14_force_unarmed = 1
    - else:
        ~ b14_force_unarmed = 0
    }
}
~ cs_now = b14_effective_cs(immune_mb)
~ ratio = b14_effective_cs(immune_mb) - ecs
~ kai_now = b14_kai_active(immune_mb)
~ psi_now = b14_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b14_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b14_flat_lloss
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
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
~ psi_loss = 0
~ kai_loss = 0
{ kai_now == 1 and lw_dead == 0:
    ~ kai_loss = 1
    ~ lw_end = lw_end - 1
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b14_has_gm(Deliverance) == 1 and b14_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b14_deliverance_used = 1
    ~ lw_end = lw_end + 20
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Deliverance +20 (END {lw_end}).**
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
{ auto == 1 and kai_loss > 0:
    {""}**Kai-surge -{kai_loss}.**
}
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{cs_now} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**You fall! Foe -{eloss}.**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ auto == 0 and kai_loss > 0:
    {""}**Kai-surge -{kai_loss}.**
}
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ b14_abort_below12 == 1 and lw_end < 12 and lw_dead == 0:
    {""}**ENDURANCE below 12 - break off the fight.**
    ~ b14_clear_combat_flags()
    -> sect105
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end}).**
    ~ b14_win_rounds = round
    ~ b14_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b14_win_rounds = round
    ~ b14_clear_combat_flags()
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
    ~ b14_win_rounds = round
    ~ b14_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: temp CS delta first N rounds ----------

=== combat_temp(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds) ===
{ lw_dead == 1:
    ~ b14_win_rounds = 0
    ~ b14_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b14_win_rounds = 0
{ b14_has_gm(KaiSurge) == 1:
    ~ b14_kai_surge = 1
}
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp cs_now = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ temp psi_now = 0
~ temp kai_now = 0
~ temp psi_loss = 0
~ temp kai_loss = 0
~ temp eff_delta = 0
~ combat_result = ""
- (loop)
~ round = round + 1
{ b14_unarmed_rounds > 0:
    { round <= b14_unarmed_rounds:
        ~ b14_force_unarmed = 1
    - else:
        ~ b14_force_unarmed = 0
    }
}
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
{ round > temp_rounds:
    ~ eff_delta = 0
}
~ cs_now = b14_effective_cs(immune_mb) + eff_delta
~ ratio = b14_effective_cs(immune_mb) + eff_delta - ecs
~ kai_now = b14_kai_active(immune_mb)
~ psi_now = b14_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b14_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b14_flat_lloss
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
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
~ psi_loss = 0
~ kai_loss = 0
{ kai_now == 1 and lw_dead == 0:
    ~ kai_loss = 1
    ~ lw_end = lw_end - 1
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b14_has_gm(Deliverance) == 1 and b14_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b14_deliverance_used = 1
    ~ lw_end = lw_end + 20
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Deliverance +20 (END {lw_end}).**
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
{ auto == 1 and kai_loss > 0:
    {""}**Kai-surge -{kai_loss}.**
}
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{cs_now} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**You fall! Foe -{eloss}.**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ auto == 0 and kai_loss > 0:
    {""}**Kai-surge -{kai_loss}.**
}
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end}).**
    ~ b14_win_rounds = round
    ~ b14_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b14_win_rounds = round
    ~ b14_clear_combat_flags()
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
    ~ b14_win_rounds = round
    ~ b14_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: win-branch (timed win by rounds; no evade) ----------

=== combat_win_branch(name, ecs, eend, immune_mb, max_rounds) ===
{ lw_dead == 1:
    ~ b14_win_rounds = 0
    ~ b14_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b14_win_rounds = 0
{ b14_has_gm(KaiSurge) == 1:
    ~ b14_kai_surge = 1
}
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp cs_now = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ temp psi_now = 0
~ temp kai_now = 0
~ temp psi_loss = 0
~ temp kai_loss = 0
~ combat_result = ""
- (loop)
~ round = round + 1
{ b14_unarmed_rounds > 0:
    { round <= b14_unarmed_rounds:
        ~ b14_force_unarmed = 1
    - else:
        ~ b14_force_unarmed = 0
    }
}
~ cs_now = b14_effective_cs(immune_mb)
~ ratio = b14_effective_cs(immune_mb) - ecs
~ kai_now = b14_kai_active(immune_mb)
~ psi_now = b14_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b14_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b14_flat_lloss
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
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
~ psi_loss = 0
~ kai_loss = 0
{ kai_now == 1 and lw_dead == 0:
    ~ kai_loss = 1
    ~ lw_end = lw_end - 1
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b14_has_gm(Deliverance) == 1 and b14_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b14_deliverance_used = 1
    ~ lw_end = lw_end + 20
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Deliverance +20 (END {lw_end}).**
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
{ auto == 1 and kai_loss > 0:
    {""}**Kai-surge -{kai_loss}.**
}
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{cs_now} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**You fall! Foe -{eloss}.**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ auto == 0 and kai_loss > 0:
    {""}**Kai-surge -{kai_loss}.**
}
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end}).**
    ~ b14_win_rounds = round
    ~ b14_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b14_win_rounds = round
    ~ b14_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and round >= max_rounds:
    {""}**Still fighting after {max_rounds} rounds.**
    ~ b14_win_rounds = round
    ~ b14_clear_combat_flags()
    ~ combat_result = "timeout"
    ->->
}
{ auto == 1:
    -> loop
}
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ b14_win_rounds = round
        ~ b14_clear_combat_flags()
        ~ combat_result = "timeout"
        ->->
    }
    { round < max_rounds:
        -> loop
    }
+ { round < max_rounds } [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: threshold-evade (elective evade once foe END <= threshold) ----------

=== combat_threshold(name, ecs, eend, allow_evade, evade_rounds, immune_mb, threshold) ===
{ lw_dead == 1:
    ~ b14_win_rounds = 0
    ~ b14_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b14_win_rounds = 0
{ b14_has_gm(KaiSurge) == 1:
    ~ b14_kai_surge = 1
}
~ temp foe_end = eend
~ temp round = 0
~ temp rnt = 0
~ temp ratio = 0
~ temp cs_now = 0
~ temp col = 6
~ temp eloss = 0
~ temp lloss = 0
~ temp auto = 0
~ temp psi_now = 0
~ temp kai_now = 0
~ temp psi_loss = 0
~ temp kai_loss = 0
~ combat_result = ""
- (loop)
~ round = round + 1
{ b14_unarmed_rounds > 0:
    { round <= b14_unarmed_rounds:
        ~ b14_force_unarmed = 1
    - else:
        ~ b14_force_unarmed = 0
    }
}
~ cs_now = b14_effective_cs(immune_mb)
~ ratio = b14_effective_cs(immune_mb) - ecs
~ kai_now = b14_kai_active(immune_mb)
~ psi_now = b14_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b14_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b14_flat_lloss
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
{ lloss >= 999:
    ~ lw_end = 0
    ~ check_death()
}
{ lloss < 999 and lloss > 0:
    ~ lw_end = lw_end - lloss
    ~ check_death()
}
~ psi_loss = 0
~ kai_loss = 0
{ kai_now == 1 and lw_dead == 0:
    ~ kai_loss = 1
    ~ lw_end = lw_end - 1
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b14_has_gm(Deliverance) == 1 and b14_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b14_deliverance_used = 1
    ~ lw_end = lw_end + 20
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    {""}**Deliverance +20 (END {lw_end}).**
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
{ auto == 1 and kai_loss > 0:
    {""}**Kai-surge -{kai_loss}.**
}
{ auto == 1 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ auto == 0:
    {""}**R{round} {name} C{ecs} E{foe_end} vs you C{cs_now} E{lw_end} - {ratio}/{rnt}.**
}
{ auto == 0 and eloss >= 999 and lloss >= 999:
    {""}**Foe down! Blow mortal!**
}
{ auto == 0 and eloss >= 999 and lloss < 999:
    {""}**Foe down! You -{lloss}.**
}
{ auto == 0 and eloss < 999 and lloss >= 999:
    {""}**You fall! Foe -{eloss}.**
}
{ auto == 0 and eloss < 999 and lloss < 999:
    {""}**Foe -{eloss}. You -{lloss}.**
}
{ auto == 0 and kai_loss > 0:
    {""}**Kai-surge -{kai_loss}.**
}
{ auto == 0 and psi_loss > 0:
    {""}**Psi-surge -{psi_loss}.**
}
{ foe_end <= 0 and lw_dead == 0:
    {""}**Victory over {name}! (END left: {lw_end}).**
    ~ b14_win_rounds = round
    ~ b14_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b14_win_rounds = round
    ~ b14_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and foe_end > threshold:
    -> loop
}
+ { allow_evade == 1 and foe_end <= threshold } [Evade!] **Evade!** ->
    ~ b14_win_rounds = round
    ~ b14_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop


// ---------- P2: item toggles / doses / flags (B14 census in decisions.log) ----------

VAR b14_has_brass_key = 0 // P2: Brass Key (Backpack, 1 space)
VAR b14_has_copper_key = 0 // P2: Copper Key (Backpack, 1 space)
VAR b14_has_green_key = 0 // P2: Green Key (Backpack sect76 / Special sect276 record; 1 toggle, counted 1 space)
VAR b14_has_black_key = 0 // P2: Black Key (Backpack, 1 space)
VAR b14_has_whistle = 0 // P2: Whistle (Backpack, 1 space)
VAR b14_has_tinderbox = 0 // P2: Tinderbox (Backpack, 1 space)
VAR b14_has_lantern = 0 // P2: Lantern (Backpack, 1 space)
VAR b14_has_silver_bowl = 0 // P2: Silver Bowl (Backpack, 1 space)
VAR b14_has_hammer = 0 // P2: Hammer (Backpack, 1 space)
VAR b14_has_vial_gold_dust = 0 // P2: Vial of Gold Dust (Backpack, 1 space; no GC amount in source)
VAR b14_has_conch_shell = 0 // P2: Conch Shell (Backpack, 1 space)
VAR b14_has_silver_flask = 0 // P2: Silver Flask (Backpack, 1 space)
VAR b14_has_comb = 0 // P2: Comb (Backpack, 1 space)
VAR b14_has_wine = 0 // P2: Bottle of Wine (Backpack, 1 space)
VAR b14_has_torch = 0 // P2: Torch (carry-over toggle; 0 take sects in B14; R1: wizard-accounted vs pack_cap, narrative pack_used unchanged)
VAR b14_has_statuette_zagarna = 0 // P2: Statuette of Zagarna (Special pocket, no slot)
VAR b14_has_statuette_slutar = 0 // P2: Statuette of Slutar (Special pocket, no slot)
VAR b14_has_quiver = 0 // P2: Quiver (Special pocket; Arrows cap 6)
VAR b14_has_vashna = 0 // P2: Dagger of Vashna (Vet Special carry-over toggle; wizard phase sets)
VAR b14_has_helshezag = 0 // P2: Helshezag (Vet Special carry-over toggle; wizard phase sets)
VAR b14_has_jewelled_mace = 0 // P2: Jewelled Mace (Vet Special carry-over toggle; wizard phase sets)
VAR b14_has_uniform = 0 // P2: Drakkarim uniform worn (margin item, taken sect70 / disposed sect186)
VAR b14_dose_oede = 0 // P2: Oede doses held (1 Backpack slot while >0; consumed sect306)
VAR b14_elected_kai_alchemy = 0 // P2: Kai-alchemy election used once this book (sects23/50/131)
VAR b14_elected_magi_magic = 0 // P2: Magi-magic election used once this book (sects50/131/320)
VAR b14_last_starve = 3 // P2: actual END lost by last starve (clamped when END<3)
VAR b14_lost_item = "" // P2: named-loss report set by b14_lose_one_pack_item (caller prints it)

// ---------- P2/P9: weapons total / offers (2-slot incl Bow + Vet Silver Bow; B13 pattern, silver synced P9) ----------

=== function b14_weapons_total() ===
// P2/P9: 2-weapon cap counts the Bow and Vet Silver Bow alongside LIST weapons (synced with b14_wiz_weapons_total).
~ return LIST_COUNT(weapons) + b14_has_bow + b14_has_silver_bow

=== b14_offer_weapon(w) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
+ { b14_weapons_total() < 2 } [Take {w}.] **Take {w}.** ->
    ~ add_weapon(w)
    {""}**Took {w}. Weapons: {weapons}.**
    ->->
+ [Leave Weapon.] **Leave Weapon.** ->
    ->->
+ { b14_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { b14_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { b14_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { b14_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { b14_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { b14_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { b14_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { b14_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { b14_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ { b14_weapons_total() >= 2 and b14_has_bow == 1 } [Swap Bow.] **Swap Bow.** ->
    ~ b14_has_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Bow for {w}. Weapons: {weapons}.**
    ->->
+ { b14_weapons_total() >= 2 and b14_has_silver_bow == 1 } [Swap Silver Bow.] **Swap Silver Bow.** ->
    ~ b14_has_silver_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Silver Bow of Duadon for {w}. Weapons: {weapons}.**
    ->->

=== b14_offer_bow ===
// P2: 0 call sites in B14 narrative take sects (bow is kit/wizard + losses sects102/199); kept for wizard phase.
{ lw_dead == 1:
    ->->
}
{ b14_has_bow == 1:
    ->->
}
+ { b14_weapons_total() < 2 } [Take Bow.] **Take Bow.** ->
    ~ b14_has_bow = 1
    {""}**Took Bow.**
    ->->
+ [Leave Weapon.] **Leave Weapon.** ->
    ->->
+ { b14_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ b14_has_bow = 1
    {""}**Swapped Axe for Bow.**
    ->->
+ { b14_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ b14_has_bow = 1
    {""}**Swapped Sword for Bow.**
    ->->
+ { b14_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ b14_has_bow = 1
    {""}**Swapped Dagger for Bow.**
    ->->
+ { b14_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ b14_has_bow = 1
    {""}**Swapped Mace for Bow.**
    ->->
+ { b14_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ b14_has_bow = 1
    {""}**Swapped Quarterstaff for Bow.**
    ->->
+ { b14_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ b14_has_bow = 1
    {""}**Swapped Spear for Bow.**
    ->->
+ { b14_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ b14_has_bow = 1
    {""}**Swapped Warhammer for Bow.**
    ->->
+ { b14_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ b14_has_bow = 1
    {""}**Swapped Broadsword for Bow.**
    ->->
+ { b14_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ b14_has_bow = 1
    {""}**Swapped BoneSword for Bow.**
    ->->
+ { b14_weapons_total() >= 2 and b14_has_silver_bow == 1 } [Swap Silver Bow.] **Swap Silver Bow.** ->
    ~ b14_has_silver_bow = 0
    ~ b14_has_bow = 1
    {""}**Swapped Silver Bow of Duadon for Bow.**
    ->->

// ---------- P2: basic meal structures (exempt -> Meals -> starve -3; P3 upgrades variants) ----------

=== function b14_require_meal() ===
// P2: Grand Huntmastery hunt (2, no meal eaten) -> Meals (1) -> starve -3 END (0).
// P3: GH exemption per raw meal-sentence template (sects7/115/190/278/298/304); plain eat sects 0, no plain variant coded.
{ b14_has_gm(GrandHuntmastery) == 1:
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ lw_end > 3:
    ~ b14_last_starve = 3
- else:
    ~ b14_last_starve = lw_end
}
~ lw_end = lw_end - 3
~ check_death()
~ return 0

=== function b14_require_meal_ghgn() ===
// P2 sect86 variant: exemption needs Grand Huntmastery AND Grand Nexus (source wording).
// P3: dual template verified (sect86: Grand Huntmastery and Grand Nexus in the meal sentence).
{ b14_has_gm(GrandHuntmastery) == 1 and b14_has_gm(GrandNexus) == 1:
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ lw_end > 3:
    ~ b14_last_starve = 3
- else:
    ~ b14_last_starve = lw_end
}
~ lw_end = lw_end - 3
~ check_death()
~ return 0

// ---------- P3: retained Curing tick + Laumspur post-combat offer ----------

// P3: Curing +1 per non-combat section (fought==0 only; dead/full/retained guards).
// Amount 1 source: Book01 discplnz Healing entry (retained skill; B14 discplnz retained list qualitative only). Toolkit end_section_healing inert here (disciplines ()).
=== function b14_curing_tick(fought) ===
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b14_has_retained(RetCuring) == 0:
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

// P3: Laumspur +4 END after combat only (equipmnt list; sect76 list sentence agrees: dose, after combat; never pre-combat, caller win-gates). Doses tracked in toolkit laumspur (P2 take sect76 x3 doses, Herbs slot).
=== function drink_b14_laumspur() ===
{ lw_dead == 1:
    ~ return 0
}
{ laumspur <= 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
~ laumspur = laumspur - 1
~ lw_end = lw_end + 4
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
{ laumspur == 0:
    ~ pack -= Herbs
}
~ return 1

=== offer_b14_laumspur ===
// P3: post-combat offer (win-only caller gate in knots). Laumspur after combat only.
// Returns instantly at 0 doses or full END; loops until doses spent or END full.
{ lw_dead == 1:
    ->->
}
{ laumspur <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ laumspur <= 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Laumspur {laumspur} doses.**
+ { laumspur > 0 } [Drink Laumspur.] **Drink Laumspur.** ->
    ~ temp lb_before14 = lw_end
    ~ drink_b14_laumspur()
    {""}**Drank Laumspur (+{lw_end - lb_before14} END). (END: {lw_end})**
    -> loop
+ [Keep Laumspur.] **Keep Laumspur.** ->
    ->->

// ---------- P2: pack-item loss (lose one item; deterministic order, named print) ----------

=== function b14_lose_one_pack_item() ===
// P2 deterministic order kept; sets b14_lost_item (caller prints it loud). Exact list-position
// loss (sects9/165/342 first item, sect112 No.3) impossible: toggles unordered (B13 precedent).
{ pack ? Herbs:
    ~ pack -= Herbs
    ~ laumspur = 0
    ~ b14_lost_item = "Laumspur"
    ~ return 1
}
{ b14_has_rope == 1:
    ~ b14_has_rope = 0
    ~ b14_lost_item = "Rope"
    ~ return 1
}
{ b14_has_brass_key == 1:
    ~ b14_has_brass_key = 0
    ~ b14_lost_item = "Brass Key"
    ~ return 1
}
{ b14_has_copper_key == 1:
    ~ b14_has_copper_key = 0
    ~ b14_lost_item = "Copper Key"
    ~ return 1
}
{ b14_has_green_key == 1:
    ~ b14_has_green_key = 0
    ~ b14_lost_item = "Green Key"
    ~ return 1
}
{ b14_has_black_key == 1:
    ~ b14_has_black_key = 0
    ~ b14_lost_item = "Black Key"
    ~ return 1
}
{ b14_has_whistle == 1:
    ~ b14_has_whistle = 0
    ~ b14_lost_item = "Whistle"
    ~ return 1
}
{ b14_has_tinderbox == 1:
    ~ b14_has_tinderbox = 0
    ~ b14_lost_item = "Tinderbox"
    ~ return 1
}
{ b14_has_lantern == 1:
    ~ b14_has_lantern = 0
    ~ b14_lost_item = "Lantern"
    ~ return 1
}
{ b14_has_silver_bowl == 1:
    ~ b14_has_silver_bowl = 0
    ~ b14_lost_item = "Silver Bowl"
    ~ return 1
}
{ b14_has_hammer == 1:
    ~ b14_has_hammer = 0
    ~ b14_lost_item = "Hammer"
    ~ return 1
}
{ b14_has_vial_gold_dust == 1:
    ~ b14_has_vial_gold_dust = 0
    ~ b14_lost_item = "Vial of Gold Dust"
    ~ return 1
}
{ b14_has_conch_shell == 1:
    ~ b14_has_conch_shell = 0
    ~ b14_lost_item = "Conch Shell"
    ~ return 1
}
{ b14_has_silver_flask == 1:
    ~ b14_has_silver_flask = 0
    ~ b14_lost_item = "Silver Flask"
    ~ return 1
}
{ b14_has_comb == 1:
    ~ b14_has_comb = 0
    ~ b14_lost_item = "Comb"
    ~ return 1
}
{ b14_has_wine == 1:
    ~ b14_has_wine = 0
    ~ b14_lost_item = "Bottle of Wine"
    ~ return 1
}
{ b14_dose_oede > 0:
    ~ b14_dose_oede = 0
    ~ b14_lost_item = "Oede"
    ~ return 1
}
{ remove_one_pack_item() == 1:
    ~ b14_lost_item = "Backpack Item"
    ~ return 1
}
~ b14_lost_item = ""
~ return 0

// ---------- WIZ: character creation (New 4-of-12 GM + GWM 2-of-10 + kit 5-of-9, Veteran 5-of-12 + GWM 3 + carry-over) ----------
// Source numbers (frontmatter): New CS 25+RNT, END 30+RNT, Gold 20+RNT (RNT 0 counts 0);
// pick exactly 4 of 12 Grand Master Disciplines (rank Defender); Grand Weaponmastery
// picks exactly 2 mastered weapons of 10; kit exactly 5 of 9 + Map/Backpack free (Quiver 6 Arrows,
// 4 Meals, Rope, Laumspur 1 dose, Sword/Bow/Axe/Spear/Dagger; Weapons cap 2, Backpack cap 10).
// Veteran: CS/END steppers 26-35/32-41 (= New ranges 25-34/30-39 + Guardian excess +1/+2 folded
// into bounds, see decisions.log wiz-stepper-bounds); carried Gold 0-50 + pouch roll RNT+20 capped 50;
// fresh pick 5 GM + GWM 3 (all Kai/Magnakai retained); Weapons <=2 + Bow/Quiver6; 10 Special carry-overs
// (gamerulz list) Yes/No chain; Backpack Rope/Laumspur1/Torch/Oede1/Meals stepper (pack cap 10).
// Both paths: pack_cap=10 before any pack offer, retained populated, Deliverance/Kai-surge flags reset.
// B13 wizard clone-adapt: dispatcher choose_path, paged pickers (visible <=8), undo stacks, steppers.

VAR b14_undo1 = ()
VAR b14_undo2 = ()
VAR b14_undo3 = ()
VAR b14_undo4 = ()
VAR b14_gwm_undo1 = ()
VAR b14_gwm_undo2 = ()
VAR b14_pouch_rolled = 0 // WIZ: Veteran pouch RNT+20 roll-once flag (Back loops must not re-roll)
VAR b14_undo5 = ()
VAR b14_gwm_undo3 = ()
// P9: b14_has_silver_bow VAR declared early (near b14_has_bow) so b14_bow_held/weapons_total can read it; WIZ toggle code below unchanged.
VAR b14_has_silver_bracers = 0 // WIZ: Silver Bracers (Vet Special carry-over, inert in B14)
VAR b14_has_kagonite = 0 // WIZ: Kagonite Chainmail (Vet Special carry-over, inert in B14)
VAR b14_has_scabbard = 0 // WIZ: Korlinium Scabbard (Vet Special carry-over, inert in B14)

// WIZ: rank is discipline-count derived (levels list; Defender 4, Guardian 5, then +1 per discipline).
// P1 helpers b14_gm_count/b14_is_guardian (count>=5) already cover wizard rank use; no rank stepper (B13 pattern).

// WIZ: gear reset (keeps stats/disciplines; New finish_kit + common reset share this).
=== function b14_reset_gear() ===
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ b14_has_bow = 0
~ b14_arrows = 0
~ b14_has_quiver = 0
~ b14_has_rope = 0
~ b14_has_brass_key = 0
~ b14_has_copper_key = 0
~ b14_has_green_key = 0
~ b14_has_black_key = 0
~ b14_has_whistle = 0
~ b14_has_tinderbox = 0
~ b14_has_lantern = 0
~ b14_has_silver_bowl = 0
~ b14_has_hammer = 0
~ b14_has_vial_gold_dust = 0
~ b14_has_conch_shell = 0
~ b14_has_silver_flask = 0
~ b14_has_comb = 0
~ b14_has_wine = 0
~ b14_has_torch = 0
~ b14_has_statuette_zagarna = 0
~ b14_has_statuette_slutar = 0
~ b14_has_vashna = 0
~ b14_has_helshezag = 0
~ b14_has_jewelled_mace = 0
~ b14_has_silver_bow = 0
~ b14_has_silver_bracers = 0
~ b14_has_kagonite = 0
~ b14_has_scabbard = 0
~ b14_has_uniform = 0
~ b14_dose_oede = 0
~ b14_elected_kai_alchemy = 0
~ b14_elected_magi_magic = 0
~ b14_lost_item = ""
~ b14_last_starve = 3
~ return 1

// WIZ: common creation reset (both paths; caller then sets CS/END/Gold/mode).
=== function b14_wiz_reset() ===
~ pack_cap = 10
~ disciplines = ()
~ grand_master = ()
~ b14_gwm = ()
~ retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)
~ veteran_mode = 0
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
~ ws_weapon = Sword
~ creation_bonus = -1
~ undo1 = ()
~ undo2 = ()
~ undo3 = ()
~ undo4 = ()
~ undo5 = ()
~ undo6 = ()
~ undo7 = ()
~ b14_undo1 = ()
~ b14_undo2 = ()
~ b14_undo3 = ()
~ b14_undo4 = ()
~ b14_undo5 = ()
~ b14_gwm_undo1 = ()
~ b14_gwm_undo2 = ()
~ b14_gwm_undo3 = ()
~ b14_pouch_rolled = 0
~ b14_psi_immune = 0
~ b14_kai_immune = 0
~ b14_force_unarmed = 0
~ b14_unarmed_rounds = 0
~ b14_win_rounds = 0
~ b14_kai_surge = 0
~ b14_kai_bonus = 8
~ b14_deliverance_used = 0
~ b14_psychic_double = 0
~ b14_guardian_double = 0
~ b14_kai_half = 0
~ b14_flat_lloss = 0
~ b14_abort_below12 = 0
~ b14_reset_gear()
~ return 1

// ---------- WIZ: picker helpers (B12 pattern: page param unused, undo is count-based) ----------

=== function b14_gm_can_undo(quota) ===
{ LIST_COUNT(grand_master) == 0:
    ~ return 0
}
{ LIST_COUNT(grand_master) >= quota:
    ~ return 0
}
~ return 1

=== b14_learn_gm(d) ===
~ temp n = LIST_COUNT(grand_master)
{ n == 0:
    ~ b14_undo1 = d
}
{ n == 1:
    ~ b14_undo2 = d
}
{ n == 2:
    ~ b14_undo3 = d
}
{ n == 3:
    ~ b14_undo4 = d
}
{ n == 4:
    ~ b14_undo5 = d
}
~ grand_master += d
->->

=== b14_undo_gm ===
~ temp n = LIST_COUNT(grand_master)
{ n == 5:
    ~ grand_master -= b14_undo5
    ~ b14_undo5 = ()
}
{ n == 4:
    ~ grand_master -= b14_undo4
    ~ b14_undo4 = ()
}
{ n == 3:
    ~ grand_master -= b14_undo3
    ~ b14_undo3 = ()
}
{ n == 2:
    ~ grand_master -= b14_undo2
    ~ b14_undo2 = ()
}
{ n == 1:
    ~ grand_master -= b14_undo1
    ~ b14_undo1 = ()
}
->->

=== function b14_gwm_can_undo(quota) ===
{ LIST_COUNT(b14_gwm) == 0:
    ~ return 0
}
{ LIST_COUNT(b14_gwm) >= quota:
    ~ return 0
}
~ return 1

=== b14_gwm_learn(w) ===
~ temp n = LIST_COUNT(b14_gwm)
{ n == 0:
    ~ b14_gwm_undo1 = w
}
{ n == 1:
    ~ b14_gwm_undo2 = w
}
{ n == 2:
    ~ b14_gwm_undo3 = w
}
~ b14_gwm += w
->->

=== b14_gwm_undo ===
~ temp n = LIST_COUNT(b14_gwm)
{ n == 3:
    ~ b14_gwm -= b14_gwm_undo3
    ~ b14_gwm_undo3 = ()
}
{ n == 2:
    ~ b14_gwm -= b14_gwm_undo2
    ~ b14_gwm_undo2 = ()
}
{ n == 1:
    ~ b14_gwm -= b14_gwm_undo1
    ~ b14_gwm_undo1 = ()
}
->->

=== function b14_wiz_weapons_total() ===
// WIZ/P9: wizard-local 2-slot count incl. Vet Silver Bow (formula synced identical to b14_weapons_total at P9; kept for wizard call sites).
~ return LIST_COUNT(weapons) + b14_has_bow + b14_has_silver_bow

=== function b14_can_take_bow() ===
{ b14_bow_held() == 1:
    ~ return 0
}
{ b14_wiz_weapons_total() >= 2:
    ~ return 0
}
~ return 1

// ---------- WIZ: dispatcher (draft flow: start -> new_character -> sect1) ----------

=== new_character ===
~ pack_cap = 10
-> choose_path ->
->->

=== choose_path ===
{""}**New hero or Veteran hero?**
+ [New hero] **New hero** ->
    ~ veteran_mode = 0
    -> new_character_new ->
    ->->
+ [Veteran hero] **Veteran hero** ->
    ~ veteran_mode = 1
    -> veteran_character ->
    ->->

// Veteran: CS/END steppers (26-35/32-41) + carried Gold 0-50 + pouch RNT+20 (once, cap 50)
// + fresh 5 GM + GWM 3 + Weapons <=2 + Bow/Quiver6 + 10 Specials Yes/No + Rope/Laumspur/Torch/Oede/Meals.
=== veteran_character ===
~ b14_wiz_reset()
~ veteran_mode = 1
~ lw_cs = 26
~ lw_end_max = 32
~ lw_end = 32
~ gold = 0
~ temp page = 0
~ temp wm_page = 0
~ temp w_page = 0
-> vet_cs
- (vet_cs)
{""}**Veteran: set COMBAT SKILL {lw_cs} (26-35).**
+ [CS -5] **CS -5** ->
    ~ lw_cs = lw_cs - 5
    { lw_cs < 26:
        ~ lw_cs = 26
    }
    { lw_cs > 35:
        ~ lw_cs = 35
    }
    -> vet_cs
+ [CS -1] **CS -1** ->
    ~ lw_cs = lw_cs - 1
    { lw_cs < 26:
        ~ lw_cs = 26
    }
    { lw_cs > 35:
        ~ lw_cs = 35
    }
    -> vet_cs
+ [CS +1] **CS +1** ->
    ~ lw_cs = lw_cs + 1
    { lw_cs < 26:
        ~ lw_cs = 26
    }
    { lw_cs > 35:
        ~ lw_cs = 35
    }
    -> vet_cs
+ [CS +5] **CS +5** ->
    ~ lw_cs = lw_cs + 5
    { lw_cs < 26:
        ~ lw_cs = 26
    }
    { lw_cs > 35:
        ~ lw_cs = 35
    }
    -> vet_cs
+ [Keep CS] **Keep CS** -> vet_end
+ [Back to path] **Back to path** -> choose_path
- (vet_end)
{""}**Veteran: set ENDURANCE {lw_end_max} (32-41).**
+ [END -5] **END -5** ->
    ~ lw_end_max = lw_end_max - 5
    { lw_end_max < 32:
        ~ lw_end_max = 32
    }
    { lw_end_max > 41:
        ~ lw_end_max = 41
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END -1] **END -1** ->
    ~ lw_end_max = lw_end_max - 1
    { lw_end_max < 32:
        ~ lw_end_max = 32
    }
    { lw_end_max > 41:
        ~ lw_end_max = 41
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +1] **END +1** ->
    ~ lw_end_max = lw_end_max + 1
    { lw_end_max < 32:
        ~ lw_end_max = 32
    }
    { lw_end_max > 41:
        ~ lw_end_max = 41
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +5] **END +5** ->
    ~ lw_end_max = lw_end_max + 5
    { lw_end_max < 32:
        ~ lw_end_max = 32
    }
    { lw_end_max > 41:
        ~ lw_end_max = 41
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [Keep END] **Keep END** -> vet_gold
+ [Back] **Back** -> vet_cs
- (vet_gold)
{""}**Veteran: set carried Gold {gold} (0-50). Pouch roll on Keep.**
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
+ [Keep Gold] **Keep Gold** -> vet_pouch
+ [Back] **Back** -> vet_end
- (vet_pouch)
~ temp pouch = 0
~ temp pouch_before14 = gold
{ b14_pouch_rolled == 0:
    ~ pouch = roll_rnt() + 20
    ~ add_gold(pouch)
    ~ b14_pouch_rolled = 1
    {""}**Pouch +{gold - pouch_before14} Gold Crowns. Gold {gold}/50.**
}
-> vet_disc
- (vet_disc)
{ LIST_COUNT(grand_master) >= 5:
    -> vet_disc_review
}
// WIZ: clear stale GWM when Grand Weaponmastery absent (Back/Undo paths, B12 R1 pattern).
{ b14_has_gm(GrandWeaponmastery) == 0:
    ~ b14_gwm = ()
    ~ b14_gwm_undo1 = ()
    ~ b14_gwm_undo2 = ()
    ~ b14_gwm_undo3 = ()
}
{""}**Veteran: choose 5 Grand Master Disciplines. ({5 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}. Rank Kai Grand Guardian.**
+ { page == 0 and not b14_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b14_learn_gm(GrandWeaponmastery) -> vet_disc
+ { page == 0 and not b14_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b14_learn_gm(AnimalMastery) -> vet_disc
+ { page == 0 and not b14_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b14_learn_gm(Deliverance) -> vet_disc
+ { page == 0 and not b14_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b14_learn_gm(Assimilance) -> vet_disc
+ { page == 1 and not b14_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b14_learn_gm(GrandHuntmastery) -> vet_disc
+ { page == 1 and not b14_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b14_learn_gm(GrandPathsmanship) -> vet_disc
+ { page == 1 and not b14_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b14_learn_gm(KaiSurge) -> vet_disc
+ { page == 1 and not b14_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b14_learn_gm(KaiScreen) -> vet_disc
+ { page == 2 and not b14_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b14_learn_gm(GrandNexus) -> vet_disc
+ { page == 2 and not b14_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b14_learn_gm(Telegnosis) -> vet_disc
+ { page == 2 and not b14_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b14_learn_gm(MagiMagic) -> vet_disc
+ { page == 2 and not b14_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b14_learn_gm(KaiAlchemy) -> vet_disc
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> vet_disc
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> vet_disc
+ { page == 1 } [More disciplines...] **More disciplines...** ->
    ~ page = 2
    -> vet_disc
+ { page == 2 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> vet_disc
+ { b14_gm_can_undo(5) == 1 } [Undo last] **Undo last** -> b14_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc_review)
{""}**Picked 5: {grand_master}. Rank Kai Grand Guardian.**
+ [Keep disciplines] **Keep disciplines** -> vet_gwm_check
+ [Undo last] **Undo last** -> b14_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_gwm_check)
{ b14_has_gm(GrandWeaponmastery):
    -> vet_gwm_pick
- else:
    ~ b14_gwm = ()
    ~ b14_gwm_undo1 = ()
    ~ b14_gwm_undo2 = ()
    ~ b14_gwm_undo3 = ()
    -> vet_weapons
}
- (vet_gwm_pick)
{ LIST_COUNT(b14_gwm) >= 3:
    -> vet_gwm_review
}
{""}**Grand Weaponmastery: choose 3 weapons. ({3 - LIST_COUNT(b14_gwm)} left.) Picked: {b14_gwm}.**
+ { wm_page == 0 and not (b14_gwm ? GWM_Axe) } [Axe] **Axe** -> b14_gwm_learn(GWM_Axe) -> vet_gwm_pick
+ { wm_page == 0 and not (b14_gwm ? GWM_Sword) } [Sword] **Sword** -> b14_gwm_learn(GWM_Sword) -> vet_gwm_pick
+ { wm_page == 0 and not (b14_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b14_gwm_learn(GWM_ShortSword) -> vet_gwm_pick
+ { wm_page == 0 and not (b14_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b14_gwm_learn(GWM_Dagger) -> vet_gwm_pick
+ { wm_page == 0 and not (b14_gwm ? GWM_Mace) } [Mace] **Mace** -> b14_gwm_learn(GWM_Mace) -> vet_gwm_pick
+ { wm_page == 1 and not (b14_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b14_gwm_learn(GWM_Quarterstaff) -> vet_gwm_pick
+ { wm_page == 1 and not (b14_gwm ? GWM_Spear) } [Spear] **Spear** -> b14_gwm_learn(GWM_Spear) -> vet_gwm_pick
+ { wm_page == 1 and not (b14_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b14_gwm_learn(GWM_Warhammer) -> vet_gwm_pick
+ { wm_page == 1 and not (b14_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b14_gwm_learn(GWM_Broadsword) -> vet_gwm_pick
+ { wm_page == 1 and not (b14_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b14_gwm_learn(GWM_Bow) -> vet_gwm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_gwm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_gwm_pick
+ { b14_gwm_can_undo(3) == 1 } [Undo last] **Undo last** -> b14_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_gwm_review)
{""}**Grand Weaponmastery 3: {b14_gwm}.**
+ [Keep weapons] **Keep weapons** -> vet_weapons
+ [Undo last] **Undo last** -> b14_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_weapons)
{""}**Veteran: carry up to 2 Weapons (Bow and Silver Bow count). ({weapons} Bow {b14_has_bow} Silver Bow {b14_has_silver_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b14_wiz_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b14_wiz_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b14_wiz_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b14_wiz_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b14_wiz_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b14_wiz_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b14_wiz_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b14_wiz_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b14_wiz_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
    ~ add_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 0 } [More weapons...] **More weapons...** ->
    ~ w_page = 1
    -> vet_weapons
+ { w_page == 1 } [First weapons...] **First weapons...** ->
    ~ w_page = 0
    -> vet_weapons
+ [Done] **Done** -> vet_bow
+ [Back] **Back** -> vet_disc_review
- (vet_bow)
{""}**Veteran: carry Bow? (counts to 2 Weapon slots.)**
+ { b14_has_bow == 1 or b14_wiz_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b14_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b14_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
{""}**Veteran: carry Quiver (6 Arrows, Special slung)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b14_has_quiver = 1
    ~ b14_arrows = 6
    -> vet_sp_somm
+ [No Quiver] **No Quiver** ->
    ~ b14_has_quiver = 0
    ~ b14_arrows = 0
    -> vet_sp_somm
+ [Back] **Back** -> vet_bow
- (vet_sp_somm)
{""}**Veteran: carry Sommerswerd? (+8 CS, Special)**
+ [Yes Sommerswerd] **Yes Sommerswerd** ->
    ~ special += Sommerswerd
    -> vet_sp_helm
+ [No Sommerswerd] **No Sommerswerd** ->
    ~ special -= Sommerswerd
    -> vet_sp_helm
+ [Back] **Back** -> vet_quiver
- (vet_sp_helm)
{""}**Veteran: carry Silver Helm? (+2 CS, Special)**
+ [Yes Silver Helm] **Yes Silver Helm** ->
    ~ special += SilverHelm
    -> vet_sp_crystal
+ [No Silver Helm] **No Silver Helm** ->
    ~ special -= SilverHelm
    -> vet_sp_crystal
+ [Back] **Back** -> vet_sp_somm
- (vet_sp_crystal)
{""}**Veteran: carry Crystal Star Pendant? (Special)**
+ [Yes Crystal Star Pendant] **Yes Crystal Star Pendant** ->
    ~ special += Pendant
    -> vet_sp_vashna
+ [No Crystal Star Pendant] **No Crystal Star Pendant** ->
    ~ special -= Pendant
    -> vet_sp_vashna
+ [Back] **Back** -> vet_sp_helm
- (vet_sp_vashna)
{""}**Veteran: carry Dagger of Vashna? (Special)**
+ [Yes Dagger of Vashna] **Yes Dagger of Vashna** ->
    ~ b14_has_vashna = 1
    -> vet_sp_bracers
+ [No Dagger of Vashna] **No Dagger of Vashna** ->
    ~ b14_has_vashna = 0
    -> vet_sp_bracers
+ [Back] **Back** -> vet_sp_crystal
- (vet_sp_bracers)
{""}**Veteran: carry Silver Bracers? (Special)**
+ [Yes Silver Bracers] **Yes Silver Bracers** ->
    ~ b14_has_silver_bracers = 1
    -> vet_sp_jewelmace
+ [No Silver Bracers] **No Silver Bracers** ->
    ~ b14_has_silver_bracers = 0
    -> vet_sp_jewelmace
+ [Back] **Back** -> vet_sp_vashna
- (vet_sp_jewelmace)
{""}**Veteran: carry Jewelled Mace? (Special)**
+ [Yes Jewelled Mace] **Yes Jewelled Mace** ->
    ~ b14_has_jewelled_mace = 1
    -> vet_sp_silverbow
+ [No Jewelled Mace] **No Jewelled Mace** ->
    ~ b14_has_jewelled_mace = 0
    -> vet_sp_silverbow
+ [Back] **Back** -> vet_sp_bracers
- (vet_sp_silverbow)
{""}**Veteran: carry Silver Bow of Duadon? (counts to 2 Weapon slots)**
+ { b14_wiz_weapons_total() < 2 or b14_has_silver_bow == 1 } [Yes Silver Bow] **Yes Silver Bow** ->
    ~ b14_has_silver_bow = 1
    -> vet_sp_helshezag
+ [No Silver Bow] **No Silver Bow** ->
    ~ b14_has_silver_bow = 0
    -> vet_sp_helshezag
+ [Back] **Back** -> vet_sp_jewelmace
- (vet_sp_helshezag)
{""}**Veteran: carry Helshezag? (Special)**
+ [Yes Helshezag] **Yes Helshezag** ->
    ~ b14_has_helshezag = 1
    -> vet_sp_kagonite
+ [No Helshezag] **No Helshezag** ->
    ~ b14_has_helshezag = 0
    -> vet_sp_kagonite
+ [Back] **Back** -> vet_sp_silverbow
- (vet_sp_kagonite)
{""}**Veteran: carry Kagonite Chainmail? (Special)**
+ [Yes Kagonite Chainmail] **Yes Kagonite Chainmail** ->
    ~ b14_has_kagonite = 1
    -> vet_sp_scabbard
+ [No Kagonite Chainmail] **No Kagonite Chainmail** ->
    ~ b14_has_kagonite = 0
    -> vet_sp_scabbard
+ [Back] **Back** -> vet_sp_helshezag
- (vet_sp_scabbard)
{""}**Veteran: carry Korlinium Scabbard? (Special)**
+ [Yes Korlinium Scabbard] **Yes Korlinium Scabbard** ->
    ~ b14_has_scabbard = 1
    -> vet_pack_rope
+ [No Korlinium Scabbard] **No Korlinium Scabbard** ->
    ~ b14_has_scabbard = 0
    -> vet_pack_rope
+ [Back] **Back** -> vet_sp_kagonite
- (vet_pack_rope)
{""}**Veteran: carry Rope? (Backpack)**
+ { has_backpack == 1 and (b14_has_rope == 1 or pack_used() + 1 <= pack_cap) } [Yes Rope] **Yes Rope** ->
    ~ b14_has_rope = 1
    -> vet_pack_laumspur
+ [No Rope] **No Rope** ->
    ~ b14_has_rope = 0
    -> vet_pack_laumspur
+ [Back] **Back** -> vet_sp_scabbard
- (vet_pack_laumspur)
{""}**Veteran: carry Laumspur Potion? (Backpack, 1 dose, +4 END after combat)**
+ { has_backpack == 1 and (laumspur > 0 or pack_used() + 1 <= pack_cap) } [Yes Laumspur] **Yes Laumspur** ->
    { laumspur == 0:
        ~ add_laumspur(1)
    }
    -> vet_pack_torch
+ [No Laumspur] **No Laumspur** ->
    ~ laumspur = 0
    ~ pack -= Herbs
    -> vet_pack_torch
+ [Back] **Back** -> vet_pack_rope
- (vet_pack_torch)
{""}**Veteran: carry Torch? (carry-over)**
+ { has_backpack == 1 and (b14_has_torch == 1 or pack_used() + 1 <= pack_cap) } [Yes Torch] **Yes Torch** ->
    ~ b14_has_torch = 1
    -> vet_pack_oede
+ [No Torch] **No Torch** ->
    ~ b14_has_torch = 0
    -> vet_pack_oede
+ [Back] **Back** -> vet_pack_laumspur
- (vet_pack_oede)
{""}**Veteran: carry Oede? (1 dose)**
+ { has_backpack == 1 and (b14_dose_oede == 1 or pack_used() + b14_has_torch + 1 <= pack_cap) } [Yes Oede] **Yes Oede** ->
    ~ b14_dose_oede = 1
    -> vet_meals
+ [No Oede] **No Oede** ->
    ~ b14_dose_oede = 0
    -> vet_meals
+ [Back] **Back** -> vet_pack_torch
- (vet_meals)
{ pack_used() + b14_has_torch > pack_cap:
    ~ meals = meals - (pack_used() + b14_has_torch - pack_cap)
}
{ meals < 0:
    ~ meals = 0
}
~ temp pack_now_vet = pack_used() + b14_has_torch
~ temp max_meals_vet = pack_cap - (pack_now_vet - meals)
{""}**Veteran: set Meals {meals} (0-{max_meals_vet}, Pack {pack_now_vet}/10).**
+ [Meals -5] **Meals -5** ->
    ~ meals = meals - 5
    { meals < 0:
        ~ meals = 0
    }
    { pack_used() + b14_has_torch > pack_cap:
        ~ meals = meals - (pack_used() + b14_has_torch - pack_cap)
    }
    -> vet_meals
+ [Meals -1] **Meals -1** ->
    ~ meals = meals - 1
    { meals < 0:
        ~ meals = 0
    }
    { pack_used() + b14_has_torch > pack_cap:
        ~ meals = meals - (pack_used() + b14_has_torch - pack_cap)
    }
    -> vet_meals
+ [Meals +1] **Meals +1** ->
    ~ meals = meals + 1
    { meals < 0:
        ~ meals = 0
    }
    { pack_used() + b14_has_torch > pack_cap:
        ~ meals = meals - (pack_used() + b14_has_torch - pack_cap)
    }
    -> vet_meals
+ [Meals +5] **Meals +5** ->
    ~ meals = meals + 5
    { meals < 0:
        ~ meals = 0
    }
    { pack_used() + b14_has_torch > pack_cap:
        ~ meals = meals - (pack_used() + b14_has_torch - pack_cap)
    }
    -> vet_meals
+ [Keep Meals] **Keep Meals** -> vet_review
+ [Back] **Back** -> vet_pack_oede
- (vet_review)
{ LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0:
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b14_bow_held() == 1 and b14_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - find Quiver in adventure.**
}
~ temp pack_now_review = pack_used() + b14_has_torch
{""}**Veteran hero ready. Grand Master: {grand_master}. GWM {b14_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}. Weapons {weapons}. Bow {b14_has_bow}. Silver Bow {b14_has_silver_bow}. Arrows {b14_arrows}. Meals {meals}, Pack {pack_now_review}/10, Special {special}. Rank Kai Grand Guardian.**
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ lw_end = lw_end_max
~ special += Map
~ temp pack_now_finish = pack_used() + b14_has_torch
{""}**Meals {meals}, Pack {pack_now_finish}/10, Special {special}, Weapons {weapons}, Bow {b14_has_bow}, Silver Bow {b14_has_silver_bow}, Arrows {b14_arrows}. Torch {b14_has_torch}. Oede doses {b14_dose_oede}.**
{""}**Grand Master: {grand_master}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
->->

// New: RNT CS 25+/END 30+/Gold 20+ (reroll at stats) + pick 4 GM + GWM 2 + kit exactly 5-of-9 + Map.
=== new_character_new ===
~ b14_wiz_reset()
~ lw_cs = roll_rnt() + 25
~ lw_end_max = roll_rnt() + 30
~ lw_end = lw_end_max
~ gold = roll_rnt() + 20
~ temp page = 0
~ temp wm_page = 0
~ temp kit_page = 0
~ temp kit_picks = 0
-> stats_stage
- (stats_stage)
{""}**Your COMBAT SKILL is {lw_cs}. Your ENDURANCE is {lw_end_max}. Your Belt Pouch holds {gold} Gold Crowns. You are Kai Grand Defender (choose 4 Grand Master Disciplines).**
+ [Back to path] **Back to path** -> choose_path
+ [Keep stats] **Keep stats** -> pick
+ [Reroll stats] **Reroll stats** ->
    ~ lw_cs = roll_rnt() + 25
    ~ lw_end_max = roll_rnt() + 30
    ~ lw_end = lw_end_max
    ~ gold = roll_rnt() + 20
    -> stats_stage
- (pick)
{ LIST_COUNT(grand_master) >= 4:
    -> review
}
// WIZ: clear stale GWM when Grand Weaponmastery absent (Back/Undo paths, B12 R1 pattern).
{ b14_has_gm(GrandWeaponmastery) == 0:
    ~ b14_gwm = ()
    ~ b14_gwm_undo1 = ()
    ~ b14_gwm_undo2 = ()
    ~ b14_gwm_undo3 = ()
}
{""}**Choose 4 Grand Master Disciplines. ({4 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}.**
+ { page == 0 and not b14_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b14_learn_gm(GrandWeaponmastery) -> pick
+ { page == 0 and not b14_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b14_learn_gm(AnimalMastery) -> pick
+ { page == 0 and not b14_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b14_learn_gm(Deliverance) -> pick
+ { page == 0 and not b14_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b14_learn_gm(Assimilance) -> pick
+ { page == 1 and not b14_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b14_learn_gm(GrandHuntmastery) -> pick
+ { page == 1 and not b14_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b14_learn_gm(GrandPathsmanship) -> pick
+ { page == 1 and not b14_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b14_learn_gm(KaiSurge) -> pick
+ { page == 1 and not b14_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b14_learn_gm(KaiScreen) -> pick
+ { page == 2 and not b14_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b14_learn_gm(GrandNexus) -> pick
+ { page == 2 and not b14_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b14_learn_gm(Telegnosis) -> pick
+ { page == 2 and not b14_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b14_learn_gm(MagiMagic) -> pick
+ { page == 2 and not b14_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b14_learn_gm(KaiAlchemy) -> pick
+ { page == 0 } [More disciplines...] **More disciplines...** ->
    ~ page = 1
    -> pick
+ { page == 1 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> pick
+ { page == 1 } [More disciplines...] **More disciplines...** ->
    ~ page = 2
    -> pick
+ { page == 2 } [First disciplines...] **First disciplines...** ->
    ~ page = 0
    -> pick
+ { b14_gm_can_undo(4) == 1 } [Undo last] **Undo last** -> b14_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (review)
{""}**Picked 4: {grand_master}. Rank Kai Grand Defender.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b14_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b14_has_gm(GrandWeaponmastery):
    -> wm_pick
- else:
    ~ b14_gwm = ()
    ~ b14_gwm_undo1 = ()
    ~ b14_gwm_undo2 = ()
    ~ b14_gwm_undo3 = ()
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b14_gwm) >= 2:
    -> wm_review
}
{""}**Grand Weaponmastery: choose 2 weapons. ({2 - LIST_COUNT(b14_gwm)} left.) Picked: {b14_gwm}.**
+ { wm_page == 0 and not (b14_gwm ? GWM_Axe) } [Axe] **Axe** -> b14_gwm_learn(GWM_Axe) -> wm_pick
+ { wm_page == 0 and not (b14_gwm ? GWM_Sword) } [Sword] **Sword** -> b14_gwm_learn(GWM_Sword) -> wm_pick
+ { wm_page == 0 and not (b14_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b14_gwm_learn(GWM_ShortSword) -> wm_pick
+ { wm_page == 0 and not (b14_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b14_gwm_learn(GWM_Dagger) -> wm_pick
+ { wm_page == 0 and not (b14_gwm ? GWM_Mace) } [Mace] **Mace** -> b14_gwm_learn(GWM_Mace) -> wm_pick
+ { wm_page == 1 and not (b14_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b14_gwm_learn(GWM_Quarterstaff) -> wm_pick
+ { wm_page == 1 and not (b14_gwm ? GWM_Spear) } [Spear] **Spear** -> b14_gwm_learn(GWM_Spear) -> wm_pick
+ { wm_page == 1 and not (b14_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b14_gwm_learn(GWM_Warhammer) -> wm_pick
+ { wm_page == 1 and not (b14_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b14_gwm_learn(GWM_Broadsword) -> wm_pick
+ { wm_page == 1 and not (b14_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b14_gwm_learn(GWM_Bow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ { b14_gwm_can_undo(2) == 1 } [Undo last] **Undo last** -> b14_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Grand Weaponmastery 2: {b14_gwm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b14_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b14_reset_gear()
~ kit_picks = 0
~ kit_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 5:
    -> armoury_done
}
{""}**Outfitting: choose exactly 5 of 9 ({5 - kit_picks} left). Weapons {weapons}. Bow {b14_has_bow}. Arrows {b14_arrows}. Meals {meals}. Pack {pack}. Special {special}. Map and Backpack free.**
+ { kit_page == 0 and not (weapons ? Sword) and b14_wiz_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b14_can_take_bow() == 1 } [Bow] **Bow** ->
    ~ b14_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b14_has_quiver == 0 } [Quiver (6 Arrows)] **Quiver (6 Arrows)** ->
    ~ b14_has_quiver = 1
    ~ b14_arrows = 6
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Axe) and b14_wiz_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and meals == 0 and pack_used() + 4 <= pack_cap } [4 Meals] **4 Meals** ->
    ~ add_meals(4)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b14_has_rope == 0 and pack_used() + 1 <= pack_cap } [Rope] **Rope** ->
    ~ b14_has_rope = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and laumspur == 0 and pack ? Herbs == 0 and pack_used() + 1 <= pack_cap } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->
    ~ add_laumspur(1)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Spear) and b14_wiz_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Dagger) and b14_wiz_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 } [More gear...] **More gear...** ->
    ~ kit_page = 1
    -> armoury_pick
+ { kit_page == 0 } [Back to disciplines] **Back to disciplines** -> review
+ { kit_page == 1 } [First gear...] **First gear...** ->
    ~ kit_page = 0
    -> armoury_pick
+ { kit_page == 1 } [Back to disciplines] **Back to disciplines** -> review
- (armoury_done)
~ lw_end = lw_end_max
{ LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0:
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b14_bow_held() == 1 and b14_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - find Quiver in adventure.**
}
{""}**Outfitting done. You keep a Backpack and a Map. Rank Kai Grand Defender.**
~ temp pack_now_new = pack_used()
{""}**Meals {meals}, Pack {pack_now_new}/10, Special {special}, Weapons {weapons}, Bow {b14_has_bow}, Arrows {b14_arrows}.**
{""}**Grand Master: {grand_master}. GWM {b14_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}.**
+ [Keep hero] **Keep hero** ->->
+ [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new
