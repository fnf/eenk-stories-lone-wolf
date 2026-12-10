// rules.ink - Book 20 per-book extensions + character-creation wizard(s).
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// P0 (Dec 10): scaffold cloned from book19 generic machinery with b20_
// renames; B19-final sect coding NOT carried over. Enrich passes p1-p6 are
// inert placeholders at P0 (re-derived per pass P1-P6); this file keeps only
// inert/draft-equivalent wiring needed for the draft-stage build: Grand
// Master/Retained lists + rank helpers, pack_used/add_pack, combat state
// VARs (all 0 = inert parity), generic bonus helpers, the plain combat()
// clone, laumspur drink/offer (inert parity, 0 setters at P0).
// P3: wizard pickers coded (New 4-of-12 GM + GWM 2 + kit 4-of-10;
// Veteran fixed n=7 Sun Prince any-11-of-12 + any-9 GWM, CS32-41/
// END44-53; no Platinum wizard toggle -- in-book-only per parent ruling).
// Combat variants: plain (P0), temp (P1), threshold (P5, sects64/185);
// offers/losses/meals helpers are P2. Kai-ray (Sun Prince, once/combat)
// is coded in every combat clone loop gather at P5. See decisions.log.
// P0: Grand Master disciplines (12; the grand_master LIST is the 12 discipline
// booleans, all default absent; populated by the wizard phase (P3). All
// Kai+Magnakai retained in the Retained list below, populated by default;
// toolkit disciplines stays ()).
LIST GrandMaster = GrandWeaponmastery, AnimalMastery, Deliverance, Assimilance, GrandHuntmastery, GrandPathsmanship, KaiSurge, KaiScreen, GrandNexus, Telegnosis, MagiMagic, KaiAlchemy
VAR grand_master = ()

=== function b20_has_gm(d) ===
~ return grand_master ? d

// Rank helpers (GM discipline counts). B20 ranks: Defender=4 (New start),
// Guardian=5, Sun Knight=6, Sun Lord=7, Sun Thane=8, Grand Thane=9,
// Grand Crown=10, Sun Prince=11 (Veteran start: any-11-of-12 picks, P3;
// no fixed set hardcoded at P0 -- see decisions.log wizards_todo).
=== function b20_gm_count() ===
~ return LIST_COUNT(grand_master)

=== function b20_is_guardian() ===
{ LIST_COUNT(grand_master) >= 5:
    ~ return 1
}
~ return 0

// Sun Knight rank helper (6+ GM disciplines; tier gate uses land at P5 audit).
=== function b20_is_sun_knight() ===
{ LIST_COUNT(grand_master) >= 6:
    ~ return 1
}
~ return 0

// Sun Lord rank helper (7+ GM disciplines; tier coded ONLY as entry
// gates at the P5 audit, no improved-tier attack hooks).
=== function b20_is_sun_lord() ===
{ LIST_COUNT(grand_master) >= 7:
    ~ return 1
}
~ return 0

// Sun Thane rank helper (8+ GM disciplines); Veteran picks 11 (always
// >=8 tier-true) and New picks 4 (never). Tier audit coded at P5.
=== function b20_is_sun_thane() ===
{ LIST_COUNT(grand_master) >= 8:
    ~ return 1
}
~ return 0

// Grand Thane rank helper (9+ GM disciplines); tier legs coded at the
// P2 TODO-sect partition + P5 audit. Veteran picks 11 (>=9 tier-true);
// New picks 4, never.
=== function b20_is_grand_thane() ===
{ LIST_COUNT(grand_master) >= 9:
    ~ return 1
}
~ return 0

// Grand Crown rank helper (10+ GM disciplines); tier/gate audit at P5.
// Veteran picks 11 (>=10 tier-true); New picks 4, never.
=== function b20_is_grand_crown() ===
{ LIST_COUNT(grand_master) >= 10:
    ~ return 1
}
~ return 0

// Sun Prince rank helper (11+ GM disciplines; P0 stub anticipating the
// Veteran any-11-of-12 instantiation at P3. No gate/coding uses at P0;
// Sun Prince tier mechanics are P5 scope per investigation.)
=== function b20_is_sun_prince() ===
{ LIST_COUNT(grand_master) >= 11:
    ~ return 1
}
~ return 0


// Retained Kai/Magnakai disciplines (all auto-proficient for a Grand Master;
// B16 pattern).
LIST Retained = RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination
VAR retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)

=== function b20_has_retained(d) ===
~ return retained ? d

// P2: multi-slot count (pack LIST + meals + P2 Backpack VAR toggles below,
// 1 slot each, Platinum Ingot 2 slots). Toolkit calls pack_used/add_pack;
// cap via pack_cap (=10).
=== function pack_used() ===
~ return LIST_COUNT(pack) + meals + b20_has_rope + b20_has_sabito + b20_has_stone_bowl + b20_has_crystal_tiara + b20_has_coil_rope + b20_has_small_sack + b20_has_spyglass + b20_has_iron_key + b20_has_talisman_of_ishir + b20_has_matho_potion + b20_has_oede + b20_has_tinderbox + b20_has_blanket + b20_has_boar_whip + b20_has_hammer + b20_has_lantern + b20_has_mirror + b20_has_tobacco + b20_has_military_pass + b20_has_map_palmyrion + b20_has_flask_of_aquas + b20_has_naphtha_bomb + b20_has_platinum_ingot + b20_has_platinum_ingot + b20_has_shamath_potion + b20_has_muntaag_honey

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

// ---------- P0: combat state (inert parity defaults; sect setters are P1/P5) ----------

LIST B20GWM = GWM_Axe, GWM_Sword, GWM_ShortSword, GWM_Dagger, GWM_Mace, GWM_Quarterstaff, GWM_Spear, GWM_Warhammer, GWM_Broadsword, GWM_Bow
VAR b20_gwm = ()


VAR b20_psi_immune = 0
VAR b20_kai_immune = 0
// P5: family-C except-Kai-ray-only (sects30/94/197): Kai-surge/Kai-blast/
// Psi-surge/Mindblast blocked, Kai-ray open; family-A psi_immune blocks
// Kai-surge but not Kai-blast/Kai-ray; family-B kai_immune blocks all
VAR b20_ray_only = 0
// P5: Kai-ray once-per-combat latch (reset at every combat-clone entry)
VAR b20_kai_ray_used = 0
VAR b20_force_unarmed = 0
VAR b20_unarmed_rounds = 0
VAR b20_win_rounds = 0
VAR b20_kai_surge = 0
VAR b20_kai_bonus = 8
VAR b20_deliverance_used = 0
VAR b20_has_bow = 0
VAR b20_arrows = 0
VAR b20_psychic_double = 0
VAR b20_guardian_double = 0
VAR b20_kai_half = 0
VAR b20_flat_lloss = 0
VAR b20_somm_barred = 0
VAR b20_twohand_gate = 0
VAR b20_undead_double = 0
VAR b20_spike_dagger = 0
VAR b20_ignore_rounds = 0
VAR b20_kai_cost = 1
VAR b20_tagazin_margin = 0
VAR b20_capped_lw_loss = 0
VAR b20_capped_foe_loss = 0

=== function b20_wm_has_melee() ===
{ LIST_COUNT(weapons) > 0:
    ~ return 1
}
{ b20_spike_dagger == 1:
    ~ return 1
}
{ has_sommerswerd() == 1 and b20_somm_barred == 0:
    ~ return 1
}
{ special ? MagicSpear:
    ~ return 1
}
~ return 0

=== function b20_gwm_has_melee() ===
{ weapons ? Axe and b20_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b20_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b20_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b20_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b20_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b20_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b20_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Quarterstaff and b20_gwm ? GWM_Quarterstaff:
    ~ return 1
}
{ weapons ? Spear and b20_gwm ? GWM_Spear:
    ~ return 1
}
{ weapons ? Warhammer and b20_gwm ? GWM_Warhammer:
    ~ return 1
}
{ weapons ? Broadsword and b20_gwm ? GWM_Broadsword:
    ~ return 1
}
{ b20_spike_dagger == 1 and b20_gwm ? GWM_Dagger:
    ~ return 1
}
{ has_sommerswerd() == 1 and b20_somm_barred == 0 and b20_gwm ? GWM_Sword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b20_somm_barred == 0 and b20_gwm ? GWM_ShortSword:
    ~ return 1
}
{ special ? MagicSpear and b20_gwm ? GWM_Spear:
    ~ return 1
}
~ return 0

=== function b20_has_1h() ===
// P0 clone: possession proxy for a usable one-handed melee weapon (no wielded-weapon
// state exists in B20 rules/toolkit; earlier-book proxy precedent): any 1H weapon
// in the weapons LIST, the Sommerswerd, or a MagicSpear counts. Broadsword /
// Quarterstaff / Spear are the two-handed tokens (parity classification; 0 B20 setters, R1).
// P5 final (token audit): 1H tokens = Armory minus Broadsword/Quarterstaff/
// Spear plus Somm/MagicSpear (MagicSpear 0 grants in B20, parity term);
// Broadsword is the B20 P3 kit 2H weapon (kit swap coded at P3); Quarterstaff
// remains a GWM-mastery/carried token only (never a B20 kit pick).
// R1 parity: Somm term barred-guarded + spike_dagger term (latent parity with
// b20_wm_has_melee/b20_gwm_has_melee; setter sets disjoint today).
{ weapons ? Axe:
    ~ return 1
}
{ weapons ? Sword:
    ~ return 1
}
{ weapons ? Dagger:
    ~ return 1
}
{ weapons ? Mace:
    ~ return 1
}
{ weapons ? Warhammer:
    ~ return 1
}
{ weapons ? BoneSword:
    ~ return 1
}
{ b20_spike_dagger == 1:
    ~ return 1
}
{ has_sommerswerd() == 1 and b20_somm_barred == 0:
    ~ return 1
}
{ special ? MagicSpear:
    ~ return 1
}
~ return 0

=== function b20_gwm_has_1h() ===
// R1 parity: GWM mastered one-handed melee held (B17 two-handed-leg
// helper, 0 B20 setters): b20_gwm_has_melee tokens restricted to
// 1H weapons + Somm-as-Sword (suppressed while Somm-barred) + MagicSpear.
// R1 parity: spike_dagger-as-Dagger term added (parity; disjoint today).
{ weapons ? Axe and b20_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b20_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b20_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b20_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b20_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b20_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b20_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Warhammer and b20_gwm ? GWM_Warhammer:
    ~ return 1
}
{ b20_spike_dagger == 1 and b20_gwm ? GWM_Dagger:
    ~ return 1
}
{ has_sommerswerd() == 1 and b20_somm_barred == 0 and b20_gwm ? GWM_Sword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b20_somm_barred == 0 and b20_gwm ? GWM_ShortSword:
    ~ return 1
}
{ special ? MagicSpear and b20_gwm ? GWM_Spear:
    ~ return 1
}
~ return 0

=== function b20_bonus_weaponmastery() ===
// Grand Weaponmastery +5 with a mastered weapon REPLACES retained Weaponmastery +3
// (frontmatter footnote: replaced, not cumulative); retained +3 when GWM absent or
// the held weapon is not a mastered one. No bonus while forced unarmed.
// R1 parity (B17 two-handed fix; 0 B20 setters): the source bars USING a two-handed weapon,
// it does not cancel the bonus. Qualified (GWM + Sun Knight+) may use any held
// weapon incl. two-handed -> normal bonus below. Unqualified fights
// one-handed -> bonus only via a held one-handed weapon (GWM mastered 1H +5,
// else retained +3 via b20_has_1h). Possession proxy kept (no wielded state).
{ b20_force_unarmed == 1:
    ~ return 0
}
{ b20_twohand_gate == 1:
    { b20_has_gm(GrandWeaponmastery) == 1 and b20_is_sun_knight() == 1:
        { b20_gwm_has_melee() == 1:
            ~ return 5
        }
        { b20_has_retained(RetWeaponmastery) == 1 and b20_wm_has_melee() == 1:
            ~ return 3
        }
        ~ return 0
    }
    { b20_has_gm(GrandWeaponmastery) == 1 and b20_gwm_has_1h() == 1:
        ~ return 5
    }
    { b20_has_retained(RetWeaponmastery) == 1 and b20_has_1h() == 1:
        ~ return 3
    }
    ~ return 0
}
{ b20_has_gm(GrandWeaponmastery) == 1 and b20_gwm_has_melee() == 1:
    ~ return 5
}
{ b20_has_retained(RetWeaponmastery) == 1 and b20_wm_has_melee() == 1:
    ~ return 3
}
~ return 0

=== function b20_gwm_bow() ===
// Grand Weaponmastery with Bow mastered (bow-shot RNT mods land at P1/P4).
{ b20_has_gm(GrandWeaponmastery) == 1 and b20_gwm ? GWM_Bow:
    ~ return 1
}
~ return 0

// ---------- psychic bonuses (Kai-surge / Psi-surge / Mindblast, mutually exclusive) ----------

=== function b20_kai_active(immune_mb) ===
{ b20_kai_surge == 0:
    ~ return 0
}
{ b20_has_gm(KaiSurge) == 0:
    ~ return 0
}
{ b20_kai_immune == 1:
    ~ return 0
}
{ b20_psi_immune == 1:
    ~ return 0
}
{ b20_ray_only == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b20_psi_active(immune_mb) ===
{ b20_kai_active(immune_mb) == 1:
    ~ return 0
}
{ b20_has_gm(KaiSurge) == 1 and immune_mb == 0 and b20_kai_immune == 0:
    ~ return 0
}
{ b20_psi_immune == 1:
    ~ return 0
}
{ b20_kai_immune == 1:
    ~ return 0
}
{ b20_ray_only == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b20_bonus_psychic(immune_mb) ===
// P1 priority (never simultaneous): Kai-surge toggle +8, else GM Kai-surge Mindblast +4 free,
// else retained Psi-surge +4 (cost 2/round in combat fns), else retained Mindblast +2 free.
// Gates: surge needs END>6; per-combat immunity flags above; immune_mb arg blocks Mindblast only.
// B20 P5 immunity families (B18 R3/B19 shapes): psi_immune (family-A
// except-Kai-blast/Kai-ray x11) blocks Kai-surge +8, retained Psi-surge
// and retained Mindblast; the GM Kai-blast +4 branch below stays open
// (source excepts Kai-blast) and Kai-ray stays open (combat clones).
// ray_only (family-C except-Kai-ray-only x3) additionally blocks the
// Kai-blast +4 branch. kai_immune (family-B immune-to-all x4) blocks
// every psychic form incl Kai-ray (combat-clone guard).
// Sect variants: kai_half halves any psychic bonus (0 B20 setters; source halve census 0, R1 re-verified); psychic_double doubles any psychic bonus;
// guardian_double doubles any psychic bonus only at Guardian rank with KaiSurge held.
~ temp base = 0
~ temp is_kai = 0
{ b20_kai_active(immune_mb) == 1:
    ~ base = b20_kai_bonus
    ~ is_kai = 1
}
{ is_kai == 0 and b20_has_gm(KaiSurge) == 1 and immune_mb == 0 and b20_kai_immune == 0 and b20_ray_only == 0:
    ~ base = 4
}
{ is_kai == 0 and base == 0 and b20_psi_active(immune_mb) == 1:
    ~ base = 4
}
{ is_kai == 0 and base == 0 and immune_mb == 0 and b20_kai_immune == 0 and b20_psi_immune == 0 and b20_ray_only == 0:
    ~ base = 2
}
{ b20_kai_half == 1:
    ~ base = base / 2
}
{ b20_psychic_double == 1:
    ~ base = base * 2
}
{ b20_guardian_double == 1 and b20_is_guardian() == 1 and b20_has_gm(KaiSurge) == 1:
    ~ base = base * 2
}
~ return base

=== function b20_effective_cs(immune_mb) ===
~ temp cs = effective_cs(immune_mb)
// P1 parity: forced-unarmed rounds (0 B20 setters): weapon bonuses off (Sommerswerd +8
// cancelled here; WM/GWM suppressed in b20_bonus_weaponmastery).
{ b20_force_unarmed == 1:
    { has_sommerswerd() == 1:
        ~ cs = cs - 8
    }
}
// P1 parity: Sommerswerd barred this combat (0 B20 setters --
// B20 bars the Sommerswerd nowhere; reader only): Sommerswerd +8
// suppressed (player fights with another weapon; no wielded-weapon state).
{ b20_somm_barred == 1:
    { has_sommerswerd() == 1:
        ~ cs = cs - 8
    }
}
// P1 (user-locked ruling, decisions.log p1-somm): Sommerswerd +4 CS in ALL
// combats while wielded, stacking the toolkit +8 (source gamerulz fn3 /
// sect90 fn8 wording "in addition to all other combat bonuses for this
// Special Item"; B18 sects98/344 + B19 P5 Somm+4 precedent is stacking).
// Parent ruling extends the B19 footnote-only (Plane of Darkness) scope to
// every combat; suppressed under the same force-unarmed/barred guards that
// cancel the toolkit +8 above. Full Sommerswerd audit re-verifies at P5.
{ has_sommerswerd() == 1 and b20_force_unarmed == 0 and b20_somm_barred == 0:
    ~ cs = cs + 4
}
// P5 audit (sect50 record sentence): Skarn-Ska +5 CS in all combats
// while possessed/wielded (stacks the sect temps at sects64/185/211, whose
// texts read "in addition to all other combat bonuses for this Special
// Item"); suppressed while forced unarmed (possession proxy, no
// wielded-weapon state -- as for the Sommerswerd +4 above).
{ b20_has_skarn_ska == 1 and b20_force_unarmed == 0:
    ~ cs = cs + 5
}
// Retained Weaponmastery unarmed mastery (frontmatter: no CS loss bare-handed) undoes
// the toolkit -4 whenever genuinely weaponless (LIST empty, no Somm/MagicSpear
// (parity-dead term in B20, 0 grants), not already suppressed).
{ b20_has_retained(RetWeaponmastery) == 1 and suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
    ~ cs = cs + 4
}
~ cs = cs + b20_bonus_weaponmastery()
~ cs = cs + b20_bonus_psychic(immune_mb)
~ return cs

// ---------- Bow / ammo helpers (takes wired at P2/P3; strict-fire gates/spends at P4) ----------

=== function b20_bow_held() ===
// Plain Bow or Vet Silver Bow of Duadon (bow_held sync at P3 wizard;
// strict firing gates/spends coded at P4).
{ b20_has_bow == 1:
    ~ return 1
}
{ b20_has_silver_bow == 1:
    ~ return 1
}
~ return 0

=== function b20_use_arrow() ===
{ b20_bow_held() == 0:
    ~ return 0
}
{ b20_arrows > 0:
    ~ b20_arrows = b20_arrows - 1
    ~ return 1
}
~ return 0


// ---------- P2: item toggles (B20 census in decisions.log p2-items) ----------

// ---------- P0: item toggles (inert parity placeholders; re-derived at P2) ----------

VAR b20_has_rope = 0
VAR b20_has_sabito = 0
VAR b20_has_stone_bowl = 0
VAR b20_has_crystal_tiara = 0
VAR b20_has_coil_rope = 0
VAR b20_has_small_sack = 0
VAR b20_has_spyglass = 0
VAR b20_has_iron_key = 0
VAR b20_has_talisman_of_ishir = 0
VAR b20_has_matho_potion = 0
VAR b20_has_oede = 0
VAR b20_has_tinderbox = 0
VAR b20_has_blanket = 0
VAR b20_has_boar_whip = 0
VAR b20_has_hammer = 0
VAR b20_has_lantern = 0
VAR b20_has_mirror = 0
VAR b20_has_tobacco = 0
VAR b20_has_military_pass = 0
VAR b20_has_map_palmyrion = 0
VAR b20_has_flask_of_aquas = 0
VAR b20_has_naphtha_bomb = 0
VAR b20_has_platinum_ingot = 0
VAR b20_has_quiver = 0
VAR b20_has_onyx_key = 0
VAR b20_has_green_gem = 0
VAR b20_has_platinum_amulet = 0
VAR b20_has_power_spike = 0
VAR b20_has_korlinium = 0
VAR b20_has_dessi = 0
VAR b20_undead_foe = 0
VAR b20_last_starve = 3
VAR b20_lost_item = ""
VAR b20_has_vashna = 0
VAR b20_has_helshezag = 0
VAR b20_has_silver_bow = 0
VAR b20_has_silver_bracers = 0
VAR b20_has_jewelled_mace = 0
VAR b20_has_kagonite = 0
VAR b20_has_sun_crystal = 0
VAR b20_has_silver_seal = 0
VAR b20_has_helmet = 0
VAR b20_has_breastplate = 0
VAR b20_has_iron_disc = 0
VAR b20_has_bronze_disc = 0
VAR b20_has_ruby_ring = 0
VAR b20_has_gold_cup = 0
VAR b20_has_black_clasp = 0
VAR b20_has_wolfs_bane_amulet = 0
VAR b20_has_skarn_ska = 0 // P1: Skarn-Ska possession (0 setters at P1; take coded at P2 sect307->50, gates/audit P5)
VAR b20_has_tome_of_darkness = 0 // P2(B20): Tome of Darkness (Special; forced records sects53/89/180/296, cap exception no-discard; erased sect150)
VAR b20_has_kunae_ring = 0 // P2(B20): Kunae Ring (Special pocket, runic 20; forced record sect100; sect239 gate; erased sect57)
VAR b20_has_nzapok_amulet = 0 // P2(B20): Nza'pok Amulet (Special pocket, runic 6; forced record sect139; erased sect57)
VAR b20_has_scarab_wingless_dragon = 0 // P2(B20): Scarab of the Wingless Dragon (Special pocket, runic 31; forced record sect155; erased sect57)
VAR b20_has_blue_diamond = 0 // P2(B20): Blue Diamond (Special pocket; optional take sect269; gates sects220/331; combat temps P5)
VAR b20_has_shamath_potion = 0 // P2(B20): Shamath's Potion (Backpack, 1 space counted in pack_used; optional takes sects253/286; gates sects60/272; drink sect315, thrown sect256)
VAR b20_has_muntaag_honey = 0 // P2(B20): Muntaag Honey (Backpack, 1 space counted in pack_used; optional takes sects112/191/236/285; gate sect268; hurled sect159)
// P2(B20) cap-exception note: b20_has_platinum_amulet / b20_has_tome_of_darkness /
// b20_has_korlinium are recorded even at the Special maximum (source: need not
// discard another Special Item in its favour) -- forced records set the toggle
// unconditionally, gates read the toggle, and b20_special_count() is display-only
// (cap 12 unenforced, series precedent).

// ---------- P2: weapons total / offers (2-slot incl Bow; armoury sect260) ----------

=== function b20_weapons_total() ===
// P2: 2-weapon cap counts the Bow and the Silver Bow alongside LIST weapons
// (Silver Bow synced at P3 wizard; b20_has_silver_bow inert until then).
~ return LIST_COUNT(weapons) + b20_has_bow + b20_has_silver_bow

=== b20_offer_weapon(w) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
+ { b20_weapons_total() < 2 } [Take {w}.] **Take {w}.** ->
    ~ add_weapon(w)
    {""}**Took {w}. Weapons: {weapons}.**
    ->->
+ [Leave {w}.] **Leave {w}.** ->
    ->->
+ { b20_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { b20_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { b20_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { b20_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { b20_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { b20_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { b20_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { b20_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { b20_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ { b20_weapons_total() >= 2 and b20_has_bow == 1 } [Swap Bow.] **Swap Bow.** ->
    ~ b20_has_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Bow for {w}. Weapons: {weapons}.**
    ->->
+ { b20_weapons_total() >= 2 and b20_has_silver_bow == 1 } [Swap Silver Bow.] **Swap Silver Bow.** ->
    ~ b20_has_silver_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Silver Bow for {w}. Weapons: {weapons}.**
    ->->

=== b20_offer_bow ===
// P2 basic offer (bow-strict firing gates/spends coded at P4); early-exit
// when a Bow is already held so no duplicate offer is made.
{ lw_dead == 1:
    ->->
}
{ b20_bow_held() == 1:
    ->->
}
+ { b20_weapons_total() < 2 } [Take Bow.] **Take Bow.** ->
    ~ b20_has_bow = 1
    {""}**Took Bow. Weapons: {weapons} Bow {b20_has_bow}.**
    ->->
+ [Leave the Bow.] **Leave the Bow.** ->
    ->->
+ { b20_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ b20_has_bow = 1
    {""}**Swapped Sword for Bow. Weapons: {weapons} Bow {b20_has_bow}.**
    ->->
+ { b20_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ b20_has_bow = 1
    {""}**Swapped Broadsword for Bow. Weapons: {weapons} Bow {b20_has_bow}.**
    ->->
+ { b20_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ b20_has_bow = 1
    {""}**Swapped Axe for Bow. Weapons: {weapons} Bow {b20_has_bow}.**
    ->->
+ { b20_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ b20_has_bow = 1
    {""}**Swapped Dagger for Bow. Weapons: {weapons} Bow {b20_has_bow}.**
    ->->
+ { b20_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ b20_has_bow = 1
    {""}**Swapped Mace for Bow. Weapons: {weapons} Bow {b20_has_bow}.**
    ->->
+ { b20_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ b20_has_bow = 1
    {""}**Swapped Quarterstaff for Bow. Weapons: {weapons} Bow {b20_has_bow}.**
    ->->
+ { b20_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ b20_has_bow = 1
    {""}**Swapped Spear for Bow. Weapons: {weapons} Bow {b20_has_bow}.**
    ->->
+ { b20_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ b20_has_bow = 1
    {""}**Swapped Warhammer for Bow. Weapons: {weapons} Bow {b20_has_bow}.**
    ->->
+ { b20_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ b20_has_bow = 1
    {""}**Swapped BoneSword for Bow. Weapons: {weapons} Bow {b20_has_bow}.**
    ->->

// ---------- P2: basic meal structure (exempt -> eat 1 Meal -> starve -3; P3 upgrades prints) ----------

=== function b20_require_meal() ===
// P2: Grand Huntmastery hunt (return 2, no meal eaten) -> Meals (1) ->
// starve -3 END (0, actual delta in b20_last_starve). B20 census (p2-meals):
// exactly 5 forced GH-exempt sects (88/95/158/196/204), all eat-a-Meal-or-
// lose-3 unless Grand Huntmastery in source. P3 owns print/variant upgrades
// per B19 split (B19 P2 coded this basic shape, P3 upgraded prints).
{ b20_has_gm(GrandHuntmastery) == 1:
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ lw_end > 3:
    ~ b20_last_starve = 3
- else:
    ~ b20_last_starve = lw_end
}
~ lw_end = lw_end - b20_last_starve
~ check_death()
~ return 0

// ---------- R1: Curing tick (B17/B18/B19 R1 precedent; supersedes P3 dormancy) ----------

=== function b20_curing_tick(fought) ===
// R1: Curing +1 END per section in which no combat was fought
// (retained RetCuring; dead/full/fought guards, capped at lw_end_max).
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b20_has_retained(RetCuring) == 0:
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

// ---------- P2: LIVE Gold (toolkit add_gold caps 50 / floors 0; spend helper) ----------
// B20 Gold is LIVE (supersedes B19 inert gold): gains via toolkit add_gold(n)
// (cap 50), spends via b20_pay_gold(n) below (returns actual paid), possession
// gates read `gold > 0` at the call sites. Census in decisions.log p2-gold.

=== function b20_pay_gold(n) ===
// P2: pay up to n Gold Crowns (add_gold clamps at 0); returns actual paid.
~ temp before = gold
~ temp neg = 0 - n
~ add_gold(neg)
~ return before - gold

// ---------- P2: pack item losses (deterministic order, named print) ----------

=== function b20_lose_one_pack_item() ===
// P2 deterministic order; sets b20_lost_item (caller prints it loud). Exact
// list-position / own-choice losses (sects129/151 choice, sect8 first-three,
// sect330 last-three) are inexpressible with unordered toggles: deterministic
// first-held ruling (B16/B19 P2 precedent). Meals are the last-resort pool.
{ pack ? Herbs:
    ~ pack -= Herbs
    ~ laumspur = 0
    ~ b20_lost_item = "Laumspur"
    ~ return 1
}
{ b20_has_rope == 1:
    ~ b20_has_rope = 0
    ~ b20_lost_item = "Rope"
    ~ return 1
}
{ b20_has_coil_rope == 1:
    ~ b20_has_coil_rope = 0
    ~ b20_lost_item = "Coil of Oiled Rope"
    ~ return 1
}
{ b20_has_stone_bowl == 1:
    ~ b20_has_stone_bowl = 0
    ~ b20_lost_item = "Stone Bowl"
    ~ return 1
}
{ b20_has_crystal_tiara == 1:
    ~ b20_has_crystal_tiara = 0
    ~ b20_lost_item = "Crystal Tiara"
    ~ return 1
}
{ b20_has_small_sack == 1:
    ~ b20_has_small_sack = 0
    ~ b20_lost_item = "Small Sack"
    ~ return 1
}
{ b20_has_spyglass == 1:
    ~ b20_has_spyglass = 0
    ~ b20_lost_item = "Spyglass"
    ~ return 1
}
{ b20_has_iron_key == 1:
    ~ b20_has_iron_key = 0
    ~ b20_lost_item = "Iron Key"
    ~ return 1
}
{ b20_has_sabito == 1:
    ~ b20_has_sabito = 0
    ~ b20_lost_item = "Sabito"
    ~ return 1
}
{ b20_has_talisman_of_ishir == 1:
    ~ b20_has_talisman_of_ishir = 0
    ~ b20_lost_item = "Talisman of Ishir"
    ~ return 1
}
{ b20_has_matho_potion == 1:
    ~ b20_has_matho_potion = 0
    ~ b20_lost_item = "Matho's Potion"
    ~ return 1
}
{ b20_has_oede == 1:
    ~ b20_has_oede = 0
    ~ b20_lost_item = "Oede herb"
    ~ return 1
}
{ b20_has_tinderbox == 1:
    ~ b20_has_tinderbox = 0
    ~ b20_lost_item = "Tinderbox"
    ~ return 1
}
{ b20_has_blanket == 1:
    ~ b20_has_blanket = 0
    ~ b20_lost_item = "Blanket"
    ~ return 1
}
{ b20_has_boar_whip == 1:
    ~ b20_has_boar_whip = 0
    ~ b20_lost_item = "Boar Whip"
    ~ return 1
}
{ b20_has_hammer == 1:
    ~ b20_has_hammer = 0
    ~ b20_lost_item = "Hammer"
    ~ return 1
}
{ b20_has_lantern == 1:
    ~ b20_has_lantern = 0
    ~ b20_lost_item = "Lantern"
    ~ return 1
}
{ b20_has_mirror == 1:
    ~ b20_has_mirror = 0
    ~ b20_lost_item = "Mirror"
    ~ return 1
}
{ b20_has_tobacco == 1:
    ~ b20_has_tobacco = 0
    ~ b20_lost_item = "Tobacco"
    ~ return 1
}
{ b20_has_military_pass == 1:
    ~ b20_has_military_pass = 0
    ~ b20_lost_item = "Military Pass"
    ~ return 1
}
{ b20_has_map_palmyrion == 1:
    ~ b20_has_map_palmyrion = 0
    ~ b20_lost_item = "Map of Palmyrion"
    ~ return 1
}
{ b20_has_flask_of_aquas == 1:
    ~ b20_has_flask_of_aquas = 0
    ~ b20_lost_item = "Flask of Aquas"
    ~ return 1
}
{ b20_has_naphtha_bomb == 1:
    ~ b20_has_naphtha_bomb = 0
    ~ b20_lost_item = "Naphtha Bomb"
    ~ return 1
}
{ b20_has_shamath_potion == 1:
    ~ b20_has_shamath_potion = 0
    ~ b20_lost_item = "Shamath's Potion"
    ~ return 1
}
{ b20_has_muntaag_honey == 1:
    ~ b20_has_muntaag_honey = 0
    ~ b20_lost_item = "Muntaag Honey"
    ~ return 1
}
{ b20_has_platinum_ingot == 1:
    ~ b20_has_platinum_ingot = 0
    ~ b20_lost_item = "Platinum Ingot"
    ~ return 1
}
{ remove_one_pack_item() == 1:
    ~ b20_lost_item = "Backpack Item"
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ b20_lost_item = "Meal"
    ~ return 1
}
~ b20_lost_item = ""
~ return 0

=== b20_lose_n_pack_items(n) ===
// P2: lose up to n Backpack items, printing each loss loud. Caller tunnels
// in (`-> b20_lose_n_pack_items(n) ->`); returns when n lost or pool empty.
~ temp cntln = 0
~ temp gotln = 0
- (loop)
{ cntln >= n:
    ->->
}
~ gotln = b20_lose_one_pack_item()
{ gotln == 0:
    { cntln == 0:
        {""}**No Backpack items to lose.**
    }
    ->->
}
{""}**Lost {b20_lost_item} (Backpack).**
~ cntln = cntln + 1
-> loop

// ---------- P2: Special Items held count (display-only, cap 12 unenforced) ----------

=== function b20_special_count() ===
// P2: Special Items held count (toolkit special LIST + per-book Special toggles).
// The toolkit Map token is excluded (a Map is not a Special Item). Cap
// exceptions (Platinum Amulet / Tome / Korlinium forced records) set their
// toggles regardless of this count -- no discard-in-favour is modelled.
~ temp sc20 = LIST_COUNT(special)
{ special ? Map:
    ~ sc20 = sc20 - 1
}
{ b20_has_quiver == 1:
    ~ sc20 = sc20 + 1
}
{ b20_has_onyx_key == 1:
    ~ sc20 = sc20 + 1
}
{ b20_has_green_gem == 1:
    ~ sc20 = sc20 + 1
}
{ b20_has_platinum_amulet == 1:
    ~ sc20 = sc20 + 1
}
{ b20_has_power_spike == 1:
    ~ sc20 = sc20 + 1
}
{ b20_has_korlinium == 1:
    ~ sc20 = sc20 + 1
}
{ b20_has_vashna == 1:
    ~ sc20 = sc20 + 1
}
{ b20_has_helshezag == 1:
    ~ sc20 = sc20 + 1
}
{ b20_has_silver_bracers == 1:
    ~ sc20 = sc20 + 1
}
{ b20_has_jewelled_mace == 1:
    ~ sc20 = sc20 + 1
}
{ b20_has_kagonite == 1:
    ~ sc20 = sc20 + 1
}
{ b20_has_sun_crystal == 1:
    ~ sc20 = sc20 + 1
}
{ b20_has_silver_seal == 1:
    ~ sc20 = sc20 + 1
}
{ b20_has_helmet == 1:
    ~ sc20 = sc20 + 1
}
{ b20_has_breastplate == 1:
    ~ sc20 = sc20 + 1
}
{ b20_has_tome_of_darkness == 1:
    ~ sc20 = sc20 + 1
}
{ b20_has_kunae_ring == 1:
    ~ sc20 = sc20 + 1
}
{ b20_has_nzapok_amulet == 1:
    ~ sc20 = sc20 + 1
}
{ b20_has_scarab_wingless_dragon == 1:
    ~ sc20 = sc20 + 1
}
{ b20_has_blue_diamond == 1:
    ~ sc20 = sc20 + 1
}
{ b20_has_skarn_ska == 1:
    ~ sc20 = sc20 + 1
}
~ return sc20

=== function b20_clear_combat_flags() ===
~ clear_potion()
~ suppress_unarmed = 0
~ double_eloss = 0
~ b20_psi_immune = 0
~ b20_kai_immune = 0
~ b20_ray_only = 0
~ b20_kai_ray_used = 0
~ b20_force_unarmed = 0
~ b20_unarmed_rounds = 0
~ b20_kai_surge = 0
~ b20_kai_bonus = 8
~ b20_psychic_double = 0
~ b20_guardian_double = 0
~ b20_kai_half = 0
~ b20_flat_lloss = 0
~ b20_ignore_rounds = 0
~ b20_somm_barred = 0
~ b20_twohand_gate = 0
~ b20_undead_double = 0
~ b20_spike_dagger = 0
~ b20_undead_foe = 0 // P2: Dessi foe flag cleared at exit
~ b20_kai_cost = 1
~ return 1


// ---------- combat ----------

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b20_win_rounds = 0
    ~ b20_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b20_win_rounds = 0
~ b20_kai_ray_used = 0
{ b20_has_gm(KaiSurge) == 1:
    ~ b20_kai_surge = 1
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
{ b20_unarmed_rounds > 0:
    { round <= b20_unarmed_rounds:
        ~ b20_force_unarmed = 1
    - else:
        ~ b20_force_unarmed = 0
    }
}
~ cs_now = b20_effective_cs(immune_mb)
~ ratio = b20_effective_cs(immune_mb) - ecs
~ kai_now = b20_kai_active(immune_mb)
~ psi_now = b20_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b20_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b20_flat_lloss
}
{ b20_ignore_rounds > 0 and round <= b20_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b20_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b20_has_dessi == 1 and b20_undead_foe == 1 and b20_undead_double == 0 and double_eloss == 0 and b20_force_unarmed == 0 and b20_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B20 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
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
    ~ kai_loss = b20_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b20_has_gm(Deliverance) == 1 and b20_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b20_deliverance_used = 1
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
    ~ b20_win_rounds = round
    ~ b20_clear_combat_flags()
    ~ combat_result = "win"
    -> b20_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b20_win_rounds = round
    ~ b20_clear_combat_flags()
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
    ~ b20_win_rounds = round
    ~ b20_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
// P5 Kai-ray (Sun Prince + KaiSurge, once/combat, END>10; blocked only
// by kai_immune): -15 foe / -4 self in place of a round (no conjunction
// with other psychic forms that round); ray-kill win exit untunnelled
// (laumspur tunnel census held x2, see combat_threshold header).
+ { b20_is_sun_prince() == 1 and b20_has_gm(KaiSurge) == 1 and b20_kai_ray_used == 0 and lw_end > 10 and b20_kai_immune == 0 } [Use Kai-ray.] **Use Kai-ray.** ->
    ~ b20_kai_ray_used = 1
    ~ foe_end = foe_end - 15
    { foe_end < 0:
        ~ foe_end = 0
    }
    ~ lw_end = lw_end - 4
    ~ check_death()
    {""}**Kai-ray hits {name} (-15 END). You lose 4 ENDURANCE. (END: {lw_end})**
    { foe_end <= 0 and lw_dead == 0:
        {""}**Victory over {name}! (END left: {lw_end}).**
        ~ b20_win_rounds = round
        ~ b20_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    { lw_dead == 1:
        ~ b20_win_rounds = round
        ~ b20_clear_combat_flags()
        ~ combat_result = "dead"
        ->->
    }
    -> loop
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P5: Kai-ray choice sits in the loop gather above ----------


=== function drink_b20_laumspur() ===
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

=== b20_offer_laumspur ===
// P3: post-combat offer (combat clones tunnel here on win, x2 calls: the
// plain + temp win exits only -- threshold/ray exits deliberately
// untunnelled; instant at 0 doses or full END; loops).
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
    ~ temp lb_before18 = lw_end
    ~ drink_b20_laumspur()
    {""}**Drank Laumspur (+{lw_end - lb_before18} END). (END: {lw_end})**
    -> loop
+ [Keep Laumspur.] **Keep Laumspur.** ->
    ->->

// P1: combat_temp clone (B18/B19 form, copied from the plain combat()
// clone above with cs_delta/temp_rounds eff_delta arming; sole P1 callers
// are the possession-conditional Skarn-Ska deltas at sects64/185/211
// (b20_has_skarn_ska setter lands at P2 sect307 take; audit at P5).

=== combat_temp(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds) ===
// cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b20_win_rounds = 0
    ~ b20_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b20_win_rounds = 0
~ b20_kai_ray_used = 0
{ b20_has_gm(KaiSurge) == 1:
    ~ b20_kai_surge = 1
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
{ b20_unarmed_rounds > 0:
    { round <= b20_unarmed_rounds:
        ~ b20_force_unarmed = 1
    - else:
        ~ b20_force_unarmed = 0
    }
}
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
{ round > temp_rounds:
    ~ eff_delta = 0
}
~ cs_now = b20_effective_cs(immune_mb) + eff_delta
~ ratio = b20_effective_cs(immune_mb) + eff_delta - ecs
~ kai_now = b20_kai_active(immune_mb)
~ psi_now = b20_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b20_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b20_flat_lloss
}
{ b20_ignore_rounds > 0 and round <= b20_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b20_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b20_has_dessi == 1 and b20_undead_foe == 1 and b20_undead_double == 0 and double_eloss == 0 and b20_force_unarmed == 0 and b20_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B20 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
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
    ~ kai_loss = b20_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b20_has_gm(Deliverance) == 1 and b20_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b20_deliverance_used = 1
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
    ~ b20_win_rounds = round
    ~ b20_clear_combat_flags()
    ~ combat_result = "win"
    -> b20_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b20_win_rounds = round
    ~ b20_clear_combat_flags()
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
    ~ b20_win_rounds = round
    ~ b20_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
// P5 Kai-ray (Sun Prince + KaiSurge, once/combat, END>10; blocked only
// by kai_immune): -15 foe / -4 self in place of a round (no conjunction
// with other psychic forms that round); ray-kill win exit untunnelled
// (laumspur tunnel census held x2, see combat_threshold header).
+ { b20_is_sun_prince() == 1 and b20_has_gm(KaiSurge) == 1 and b20_kai_ray_used == 0 and lw_end > 10 and b20_kai_immune == 0 } [Use Kai-ray.] **Use Kai-ray.** ->
    ~ b20_kai_ray_used = 1
    ~ foe_end = foe_end - 15
    { foe_end < 0:
        ~ foe_end = 0
    }
    ~ lw_end = lw_end - 4
    ~ check_death()
    {""}**Kai-ray hits {name} (-15 END). You lose 4 ENDURANCE. (END: {lw_end})**
    { foe_end <= 0 and lw_dead == 0:
        {""}**Victory over {name}! (END left: {lw_end}).**
        ~ b20_win_rounds = round
        ~ b20_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    { lw_dead == 1:
        ~ b20_win_rounds = round
        ~ b20_clear_combat_flags()
        ~ combat_result = "dead"
        ->->
    }
    -> loop
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P5: Kai-ray choice sits in the loop gather above ----------


// P5: combat_threshold clone (combat_temp copy + forced stop when foe
// END falls to threshold or below; B19 combat_threshold form). Sole
// callers sects64/185 (Huan'zhor break-off at foe END <= 20 -> sects
// 344/70; win and threshold exits both fall through to the caller win
// leg with combat_result "win" -- B19 form). Laumspur offer NOT
// tunnelled at win/threshold/ray exits here (tunnel census stays x2 at
// the plain+temp win exits per enrich_p3; B19 duel-omission precedent,
// LOUD deviation candidate for a later R/P6 phase).
=== combat_threshold(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds, threshold) ===
// cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b20_win_rounds = 0
    ~ b20_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b20_win_rounds = 0
~ b20_kai_ray_used = 0
{ b20_has_gm(KaiSurge) == 1:
    ~ b20_kai_surge = 1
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
{ b20_unarmed_rounds > 0:
    { round <= b20_unarmed_rounds:
        ~ b20_force_unarmed = 1
    - else:
        ~ b20_force_unarmed = 0
    }
}
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
{ round > temp_rounds:
    ~ eff_delta = 0
}
~ cs_now = b20_effective_cs(immune_mb) + eff_delta
~ ratio = b20_effective_cs(immune_mb) + eff_delta - ecs
~ kai_now = b20_kai_active(immune_mb)
~ psi_now = b20_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b20_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b20_flat_lloss
}
{ b20_ignore_rounds > 0 and round <= b20_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b20_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b20_has_dessi == 1 and b20_undead_foe == 1 and b20_undead_double == 0 and double_eloss == 0 and b20_force_unarmed == 0 and b20_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B20 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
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
    ~ kai_loss = b20_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b20_has_gm(Deliverance) == 1 and b20_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b20_deliverance_used = 1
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
    ~ b20_win_rounds = round
    ~ b20_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ lw_dead == 1:
    ~ b20_win_rounds = round
    ~ b20_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
{ foe_end <= threshold and lw_dead == 0:
    {""}**{name} falters at {foe_end} END. You break off the fight.**
    ~ b20_win_rounds = round
    ~ b20_clear_combat_flags()
    ~ combat_result = "win"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds:
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds } [Evade!] **Evade!** ->
    ~ b20_win_rounds = round
    ~ b20_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
// P5 Kai-ray (Sun Prince + KaiSurge, once/combat, END>10; blocked only
// by kai_immune): -15 foe / -4 self in place of a round (no conjunction
// with other psychic forms that round); ray-kill win exit untunnelled
// (laumspur tunnel census held x2, see combat_threshold header).
+ { b20_is_sun_prince() == 1 and b20_has_gm(KaiSurge) == 1 and b20_kai_ray_used == 0 and lw_end > 10 and b20_kai_immune == 0 } [Use Kai-ray.] **Use Kai-ray.** ->
    ~ b20_kai_ray_used = 1
    ~ foe_end = foe_end - 15
    { foe_end < 0:
        ~ foe_end = 0
    }
    ~ lw_end = lw_end - 4
    ~ check_death()
    {""}**Kai-ray hits {name} (-15 END). You lose 4 ENDURANCE. (END: {lw_end})**
    { foe_end <= 0 and lw_dead == 0:
        {""}**Victory over {name}! (END left: {lw_end}).**
        ~ b20_win_rounds = round
        ~ b20_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    { lw_dead == 1:
        ~ b20_win_rounds = round
        ~ b20_clear_combat_flags()
        ~ combat_result = "dead"
        ->->
    }
    { foe_end <= threshold and lw_dead == 0:
        {""}**{name} falters at {foe_end} END. You break off the fight.**
        ~ b20_win_rounds = round
        ~ b20_clear_combat_flags()
        ~ combat_result = "win"
        ->->
    }
    -> loop
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop


// ---------- P3: character-creation wizards (New + Veteran, source-derived) ----------
// Source (frontmatter XHTML Dec 10, numbers/names only): gamerulz.htm
// (CS RNT+25, END RNT+30; fn2 +1 discipline/+1 CS/+2 END per completed GM
// book; carry-over Special list of 10 incl. Sommerswerd + Silver Bow),
// equipmnt.htm (Gold pouch RNT+20, cap 50; take FOUR of the 10 kit items
// in order Quarterstaff/Broadsword/Bow/Quiver-6-Arrows/Dagger/Sword/
// 2 Meals/Rope/Laumspur-1-dose/Axe + Map free; caps Weapons 2/Backpack 10/
// Special 12/Quiver 6), discplnz.htm (fresh Grand Defender masters exactly
// 4 of 12 GM disciplines; Grand Weaponmastery 2 weapons at Defender, +1
// per completed GM book Books 13-20, Bow RNT +5; Kai-surge Mindblast is a
// lesser USE of the KaiSurge discipline, never simultaneous with
// Kai-surge/Psi-surge -- exclusivity is enforced in b20_bonus_psychic,
// not a picker exclusion, Mindblast has no LIST token), levels.htm +
// imprvdsc.htm rank ladder (Defender 4/Guardian 5/Sun Knight 6/Sun Lord 7/
// Sun Thane 8/Grand Thane 9/Grand Crown 10 (sequence)/Sun Prince 11/
// Supreme Master 12).
// Tier derivation (n = completed GM books 13..): disciplines 4+n,
// CS 25+n..34+n, END 30+2n..39+2n, GWM masteries 2+n. Validated at B19
// n=6 (Grand Crown 10/CS31-40/END42-51/GWM8). B20 Veteran = fixed n=7
// instantiation (NO completed-books stepper UI; B14-B19 fixed-n precedent
// scaled, player-picked any-N per parent ruling -- frontmatter gives the
// quota/formula only, no named excluded discipline/weapon pair): Sun
// Prince any-11-of-12, CS 32-41/END 44-53, GWM any-9-of-10.
// Retained Kai+Magnakai x10 are all auto-proficient on both paths
// (wiz_reset repopulates the Retained list; "x10" is that discipline
// count, not an item grant). Platinum Amulet: NO wizard step (in-book
// only, parent ruling superseding B19; reset to 0 in b20_reset_gear).
// Sommerswerd: Vet carry-over Yes/No step per gamerulz list (special LIST).
// Both paths: pack_cap=10 in b20_wiz_reset before any pack offer.

VAR b20_undo1 = ()
VAR b20_undo2 = ()
VAR b20_undo3 = ()
VAR b20_undo4 = ()
VAR b20_undo5 = ()
VAR b20_undo6 = ()
VAR b20_undo7 = ()
VAR b20_undo8 = () // P3(B20): GM undo stack slot 8 (Veteran pick 11)
VAR b20_undo9 = () // P3(B20): GM undo stack slot 9 (Veteran pick 11)
VAR b20_undo10 = () // P3(B20): GM undo stack slot 10 (Veteran pick 11)
VAR b20_undo11 = () // P3(B20): GM undo stack slot 11 (Veteran pick 11)
VAR b20_gwm_undo1 = ()
VAR b20_gwm_undo2 = ()
VAR b20_gwm_undo3 = ()
VAR b20_gwm_undo4 = ()
VAR b20_gwm_undo5 = ()
VAR b20_gwm_undo6 = () // P3(B20): GWM undo stack slot 6 (Veteran pick 9)
VAR b20_gwm_undo7 = () // P3(B20): GWM undo stack slot 7 (Veteran pick 9)
VAR b20_gwm_undo8 = () // P3(B20): GWM undo stack slot 8 (Veteran pick 9)
VAR b20_gwm_undo9 = () // P3(B20): GWM undo stack slot 9 (Veteran pick 9)
VAR b20_pouch_rolled = 0 // P3: Veteran pouch RNT+20 roll-once flag (Back loops must not re-roll)

// P3: gear reset (keeps stats/disciplines; New finish_kit + common reset share this).
=== function b20_reset_gear() ===
~ weapons = ()
~ pack = ()
~ meals = 0
~ special = (Map)
~ has_backpack = 1
~ laumspur = 0
~ healing_potion = 0
~ laumspur_potion = 0
~ red_laumspur = 0
~ potion_active = 0
~ alether_active = 0
~ b20_has_bow = 0
~ b20_arrows = 0
~ b20_has_quiver = 0
~ b20_has_onyx_key = 0
~ b20_has_green_gem = 0
~ b20_has_platinum_amulet = 0
~ b20_has_power_spike = 0
~ b20_has_korlinium = 0
~ b20_has_dessi = 0
~ b20_has_vashna = 0
~ b20_has_helshezag = 0
~ b20_has_silver_bow = 0
~ b20_has_silver_bracers = 0
~ b20_has_jewelled_mace = 0
~ b20_has_kagonite = 0
~ b20_has_rope = 0
~ b20_has_sabito = 0
~ b20_has_stone_bowl = 0
~ b20_has_crystal_tiara = 0
~ b20_has_coil_rope = 0
~ b20_has_small_sack = 0
~ b20_has_spyglass = 0
~ b20_has_iron_key = 0
~ b20_has_talisman_of_ishir = 0
~ b20_has_matho_potion = 0
~ b20_has_oede = 0
~ b20_has_tinderbox = 0
~ b20_has_blanket = 0
~ b20_has_boar_whip = 0
~ b20_has_hammer = 0
~ b20_has_lantern = 0
~ b20_has_mirror = 0
~ b20_has_tobacco = 0
~ b20_has_military_pass = 0
~ b20_has_map_palmyrion = 0
~ b20_has_flask_of_aquas = 0
~ b20_has_sun_crystal = 0
~ b20_has_silver_seal = 0
~ b20_has_helmet = 0
~ b20_has_breastplate = 0
~ b20_has_naphtha_bomb = 0
~ b20_has_platinum_ingot = 0
~ b20_has_iron_disc = 0
~ b20_has_bronze_disc = 0
~ b20_has_ruby_ring = 0
~ b20_has_gold_cup = 0
~ b20_has_black_clasp = 0
~ b20_has_wolfs_bane_amulet = 0
~ b20_has_tome_of_darkness = 0 // P3(B20): P2 toggle reset (forced sects53/89/180/296, erased sect150)
~ b20_has_kunae_ring = 0 // P3(B20): P2 toggle reset (sect100; erased sect57)
~ b20_has_nzapok_amulet = 0 // P3(B20): P2 toggle reset (sect139; erased sect57)
~ b20_has_scarab_wingless_dragon = 0 // P3(B20): P2 toggle reset (sect155; erased sect57)
~ b20_has_blue_diamond = 0 // P3(B20): P2 toggle reset (take sect269)
~ b20_has_shamath_potion = 0 // P3(B20): P2 toggle reset (Backpack; takes sects253/286)
~ b20_has_muntaag_honey = 0 // P3(B20): P2 toggle reset (Backpack; takes sects112/191/236/285)
~ b20_has_skarn_ska = 0 // P3(B20): P2 toggle reset (take sect307)
~ b20_undead_foe = 0
~ b20_lost_item = ""
~ b20_last_starve = 3
~ return 1

// P3: common creation reset (both paths; caller then sets CS/END/Gold/mode).
=== function b20_wiz_reset() ===
~ pack_cap = 10
~ disciplines = ()
~ grand_master = ()
~ b20_gwm = ()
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
~ b20_undo1 = ()
~ b20_undo2 = ()
~ b20_undo3 = ()
~ b20_undo4 = ()
~ b20_undo5 = ()
~ b20_undo6 = ()
~ b20_undo7 = ()
~ b20_undo8 = ()
~ b20_undo9 = ()
~ b20_undo10 = ()
~ b20_undo11 = () // P3(B20): GM undo slot 11 (Veteran pick 11)
~ b20_gwm_undo1 = ()
~ b20_gwm_undo2 = ()
~ b20_gwm_undo3 = ()
~ b20_gwm_undo4 = ()
~ b20_gwm_undo5 = ()
~ b20_gwm_undo6 = ()
~ b20_gwm_undo7 = ()
~ b20_gwm_undo8 = ()
~ b20_gwm_undo9 = () // P3(B20): GWM undo slot 9 (Veteran pick 9)
~ b20_pouch_rolled = 0
~ b20_psi_immune = 0
~ b20_kai_immune = 0
~ b20_ray_only = 0
~ b20_kai_ray_used = 0
~ b20_force_unarmed = 0
~ b20_unarmed_rounds = 0
~ b20_win_rounds = 0
~ b20_kai_surge = 0
~ b20_kai_bonus = 8
~ b20_deliverance_used = 0
~ b20_psychic_double = 0
~ b20_guardian_double = 0
~ b20_kai_half = 0
~ b20_flat_lloss = 0
~ b20_somm_barred = 0
~ b20_twohand_gate = 0
~ b20_undead_double = 0
~ b20_undead_foe = 0
~ b20_spike_dagger = 0
~ b20_ignore_rounds = 0
~ b20_kai_cost = 1
~ b20_tagazin_margin = 0 // P3: clone VAR reset (0 B20 setters; clone parity)
~ b20_capped_lw_loss = 0 // R1: capped-loss accumulators reset (were entry-only)
~ b20_capped_foe_loss = 0 // R1: capped-loss accumulators reset (were entry-only)
~ v10_red = 0 // P3(B20): toolkit vestigial VAR reset (0 B20 setters)
~ v10_orange = 0
~ v10_green = 0
~ v10_black = 0
~ b20_reset_gear()
~ return 1

// ---------- WIZ: picker helpers (B12 pattern: page param unused, undo is count-based) ----------

=== function b20_gm_can_undo(quota) ===
{ LIST_COUNT(grand_master) == 0:
    ~ return 0
}
{ LIST_COUNT(grand_master) >= quota:
    ~ return 0
}
~ return 1

=== b20_learn_gm(d) ===
~ temp n = LIST_COUNT(grand_master)
{ n == 0:
    ~ b20_undo1 = d
}
{ n == 1:
    ~ b20_undo2 = d
}
{ n == 2:
    ~ b20_undo3 = d
}
{ n == 3:
    ~ b20_undo4 = d
}
{ n == 4:
    ~ b20_undo5 = d
}
{ n == 5:
    ~ b20_undo6 = d
}
{ n == 6:
    ~ b20_undo7 = d
}
{ n == 7:
    ~ b20_undo8 = d
}
{ n == 8:
    ~ b20_undo9 = d
}
{ n == 9:
    ~ b20_undo10 = d
}
{ n == 10:
    ~ b20_undo11 = d
}
~ grand_master += d
->->

=== b20_undo_gm ===
// R1: lower branches also clear higher slots (GWM-undo parity; defensive).
~ temp n = LIST_COUNT(grand_master)
{ n == 11:
    ~ grand_master -= b20_undo11
    ~ b20_undo11 = ()
}
{ n == 10:
    ~ grand_master -= b20_undo10
    ~ b20_undo10 = ()
    ~ b20_undo11 = ()
}
{ n == 9:
    ~ grand_master -= b20_undo9
    ~ b20_undo9 = ()
    ~ b20_undo10 = ()
    ~ b20_undo11 = ()
}
{ n == 8:
    ~ grand_master -= b20_undo8
    ~ b20_undo8 = ()
    ~ b20_undo9 = ()
    ~ b20_undo10 = ()
    ~ b20_undo11 = ()
}
{ n == 7:
    ~ grand_master -= b20_undo7
    ~ b20_undo7 = ()
    ~ b20_undo8 = ()
    ~ b20_undo9 = ()
    ~ b20_undo10 = ()
    ~ b20_undo11 = ()
}
{ n == 6:
    ~ grand_master -= b20_undo6
    ~ b20_undo6 = ()
    ~ b20_undo7 = ()
    ~ b20_undo8 = ()
    ~ b20_undo9 = ()
    ~ b20_undo10 = ()
    ~ b20_undo11 = ()
}
{ n == 5:
    ~ grand_master -= b20_undo5
    ~ b20_undo5 = ()
    ~ b20_undo6 = ()
    ~ b20_undo7 = ()
    ~ b20_undo8 = ()
    ~ b20_undo9 = ()
    ~ b20_undo10 = ()
    ~ b20_undo11 = ()
}
{ n == 4:
    ~ grand_master -= b20_undo4
    ~ b20_undo4 = ()
    ~ b20_undo5 = ()
    ~ b20_undo6 = ()
    ~ b20_undo7 = ()
    ~ b20_undo8 = ()
    ~ b20_undo9 = ()
    ~ b20_undo10 = ()
    ~ b20_undo11 = ()
}
{ n == 3:
    ~ grand_master -= b20_undo3
    ~ b20_undo3 = ()
    ~ b20_undo4 = ()
    ~ b20_undo5 = ()
    ~ b20_undo6 = ()
    ~ b20_undo7 = ()
    ~ b20_undo8 = ()
    ~ b20_undo9 = ()
    ~ b20_undo10 = ()
    ~ b20_undo11 = ()
}
{ n == 2:
    ~ grand_master -= b20_undo2
    ~ b20_undo2 = ()
    ~ b20_undo3 = ()
    ~ b20_undo4 = ()
    ~ b20_undo5 = ()
    ~ b20_undo6 = ()
    ~ b20_undo7 = ()
    ~ b20_undo8 = ()
    ~ b20_undo9 = ()
    ~ b20_undo10 = ()
    ~ b20_undo11 = ()
}
{ n == 1:
    ~ grand_master -= b20_undo1
    ~ b20_undo1 = ()
    ~ b20_undo2 = ()
    ~ b20_undo3 = ()
    ~ b20_undo4 = ()
    ~ b20_undo5 = ()
    ~ b20_undo6 = ()
    ~ b20_undo7 = ()
    ~ b20_undo8 = ()
    ~ b20_undo9 = ()
    ~ b20_undo10 = ()
    ~ b20_undo11 = ()
}
->->

=== function b20_gwm_can_undo(quota) ===
{ LIST_COUNT(b20_gwm) == 0:
    ~ return 0
}
{ LIST_COUNT(b20_gwm) >= quota:
    ~ return 0
}
~ return 1

=== b20_gwm_learn(w) ===
~ temp n = LIST_COUNT(b20_gwm)
{ n == 0:
    ~ b20_gwm_undo1 = w
}
{ n == 1:
    ~ b20_gwm_undo2 = w
}
{ n == 2:
    ~ b20_gwm_undo3 = w
}
{ n == 3:
    ~ b20_gwm_undo4 = w
}
{ n == 4:
    ~ b20_gwm_undo5 = w
}
{ n == 5:
    ~ b20_gwm_undo6 = w
}
{ n == 6:
    ~ b20_gwm_undo7 = w
}
{ n == 7:
    ~ b20_gwm_undo8 = w
}
{ n == 8:
    ~ b20_gwm_undo9 = w
}
~ b20_gwm += w
->->

=== b20_gwm_undo ===
~ temp n = LIST_COUNT(b20_gwm)
{ n == 9:
    ~ b20_gwm -= b20_gwm_undo9
    ~ b20_gwm_undo9 = ()
}
{ n == 8:
    ~ b20_gwm -= b20_gwm_undo8
    ~ b20_gwm_undo8 = ()
    ~ b20_gwm_undo9 = ()
}
{ n == 7:
    ~ b20_gwm -= b20_gwm_undo7
    ~ b20_gwm_undo7 = ()
    ~ b20_gwm_undo8 = ()
    ~ b20_gwm_undo9 = ()
}
{ n == 6:
    ~ b20_gwm -= b20_gwm_undo6
    ~ b20_gwm_undo6 = ()
    ~ b20_gwm_undo7 = ()
    ~ b20_gwm_undo8 = ()
    ~ b20_gwm_undo9 = ()
}
{ n == 5:
    ~ b20_gwm -= b20_gwm_undo5
    ~ b20_gwm_undo5 = ()
    ~ b20_gwm_undo6 = ()
    ~ b20_gwm_undo7 = ()
    ~ b20_gwm_undo8 = ()
    ~ b20_gwm_undo9 = ()
}
{ n == 4:
    ~ b20_gwm -= b20_gwm_undo4
    ~ b20_gwm_undo4 = ()
    ~ b20_gwm_undo5 = ()
    ~ b20_gwm_undo6 = ()
    ~ b20_gwm_undo7 = ()
    ~ b20_gwm_undo8 = ()
    ~ b20_gwm_undo9 = ()
}
{ n == 3:
    ~ b20_gwm -= b20_gwm_undo3
    ~ b20_gwm_undo3 = ()
    ~ b20_gwm_undo4 = ()
    ~ b20_gwm_undo5 = ()
    ~ b20_gwm_undo6 = ()
    ~ b20_gwm_undo7 = ()
    ~ b20_gwm_undo8 = ()
    ~ b20_gwm_undo9 = ()
}
{ n == 2:
    ~ b20_gwm -= b20_gwm_undo2
    ~ b20_gwm_undo2 = ()
    ~ b20_gwm_undo3 = ()
    ~ b20_gwm_undo4 = ()
    ~ b20_gwm_undo5 = ()
    ~ b20_gwm_undo6 = ()
    ~ b20_gwm_undo7 = ()
    ~ b20_gwm_undo8 = ()
    ~ b20_gwm_undo9 = ()
}
{ n == 1:
    ~ b20_gwm -= b20_gwm_undo1
    ~ b20_gwm_undo1 = ()
    ~ b20_gwm_undo2 = ()
    ~ b20_gwm_undo3 = ()
    ~ b20_gwm_undo4 = ()
    ~ b20_gwm_undo5 = ()
    ~ b20_gwm_undo6 = ()
    ~ b20_gwm_undo7 = ()
    ~ b20_gwm_undo8 = ()
    ~ b20_gwm_undo9 = ()
}
->->

=== function b20_wiz_weapons_total() ===
// P3: wizard-local 2-slot count incl. Vet Silver Bow (formula identical to
// b20_weapons_total, synced at WIZ; kept for wizard call sites).
~ return LIST_COUNT(weapons) + b20_has_bow + b20_has_silver_bow

// Note: sole caller is the New kit Bow pick (Silver Bow always 0 there);
// bow_held/weapons_total count Silver Bow adventure-side too (WIZ sync).
=== function b20_can_take_bow() ===
{ b20_bow_held() == 1:
    ~ return 0
}
{ b20_wiz_weapons_total() >= 2:
    ~ return 0
}
~ return 1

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

// Veteran: CS/END steppers (32-41/44-53) + carried Gold 0-50 + pouch RNT+20 (once, cap 50)
// + fresh any 11 GM + GWM 9 (P3 Sun Prince) + Weapons <=2 + Bow/Quiver6 + Specials Yes/No
// (gamerulz-10 only; Platinum Amulet is IN-BOOK-ONLY per parent ruling, NO wizard step)
// + Rope/Laumspur/Meals (Sabito/Oede/Matho offers removed, 0 B20 hits).
=== veteran_character ===
~ b20_wiz_reset()
~ veteran_mode = 1
~ lw_cs = 32
~ lw_end_max = 44
~ lw_end = 44
~ gold = 0
~ temp page = 0
~ temp wm_page = 0
~ temp w_page = 0
-> vet_cs
- (vet_cs)
{""}**Veteran: set COMBAT SKILL {lw_cs} (32-41).**
+ [CS -5] **CS -5** ->
    ~ lw_cs = lw_cs - 5
    { lw_cs < 32:
        ~ lw_cs = 32
    }
    { lw_cs > 41:
        ~ lw_cs = 41
    }
    -> vet_cs
+ [CS -1] **CS -1** ->
    ~ lw_cs = lw_cs - 1
    { lw_cs < 32:
        ~ lw_cs = 32
    }
    { lw_cs > 41:
        ~ lw_cs = 41
    }
    -> vet_cs
+ [CS +1] **CS +1** ->
    ~ lw_cs = lw_cs + 1
    { lw_cs < 32:
        ~ lw_cs = 32
    }
    { lw_cs > 41:
        ~ lw_cs = 41
    }
    -> vet_cs
+ [CS +5] **CS +5** ->
    ~ lw_cs = lw_cs + 5
    { lw_cs < 32:
        ~ lw_cs = 32
    }
    { lw_cs > 41:
        ~ lw_cs = 41
    }
    -> vet_cs
+ [Keep CS] **Keep CS** -> vet_end
+ [Back to path] **Back to path** -> choose_path
- (vet_end)
{""}**Veteran: set ENDURANCE {lw_end_max} (44-53).**
+ [END -5] **END -5** ->
    ~ lw_end_max = lw_end_max - 5
    { lw_end_max < 44:
        ~ lw_end_max = 44
    }
    { lw_end_max > 53:
        ~ lw_end_max = 53
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END -1] **END -1** ->
    ~ lw_end_max = lw_end_max - 1
    { lw_end_max < 44:
        ~ lw_end_max = 44
    }
    { lw_end_max > 53:
        ~ lw_end_max = 53
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +1] **END +1** ->
    ~ lw_end_max = lw_end_max + 1
    { lw_end_max < 44:
        ~ lw_end_max = 44
    }
    { lw_end_max > 53:
        ~ lw_end_max = 53
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +5] **END +5** ->
    ~ lw_end_max = lw_end_max + 5
    { lw_end_max < 44:
        ~ lw_end_max = 44
    }
    { lw_end_max > 53:
        ~ lw_end_max = 53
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
~ temp pouch_before18 = gold
{ b20_pouch_rolled == 0:
    ~ pouch = roll_rnt() + 20
    ~ add_gold(pouch)
    ~ b20_pouch_rolled = 1
    { gold - pouch_before18 > 0:
        {""}**Pouch +{gold - pouch_before18} Gold Crowns. Gold {gold}/50.**
    }
    { gold - pouch_before18 == 0:
        {""}**Pouch full. Gold {gold}/50.**
    }
}
-> vet_disc
- (vet_disc)
{ LIST_COUNT(grand_master) >= 11:
    -> vet_disc_review
}
// P3: clear stale GWM when Grand Weaponmastery absent (Back/Undo paths, B12 R1 pattern).
{ b20_has_gm(GrandWeaponmastery) == 0:
    ~ b20_gwm = ()
    ~ b20_gwm_undo1 = ()
    ~ b20_gwm_undo2 = ()
    ~ b20_gwm_undo3 = ()
    ~ b20_gwm_undo4 = ()
    ~ b20_gwm_undo5 = ()
    ~ b20_gwm_undo6 = ()
    ~ b20_gwm_undo7 = ()
    ~ b20_gwm_undo8 = ()
    ~ b20_gwm_undo9 = ()
}
{""}**Veteran: choose 11 Grand Master Disciplines. ({11 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}. Rank Sun Prince.**
+ { page == 0 and not b20_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b20_learn_gm(GrandWeaponmastery) -> vet_disc
+ { page == 0 and not b20_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b20_learn_gm(AnimalMastery) -> vet_disc
+ { page == 0 and not b20_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b20_learn_gm(Deliverance) -> vet_disc
+ { page == 0 and not b20_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b20_learn_gm(Assimilance) -> vet_disc
+ { page == 1 and not b20_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b20_learn_gm(GrandHuntmastery) -> vet_disc
+ { page == 1 and not b20_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b20_learn_gm(GrandPathsmanship) -> vet_disc
+ { page == 1 and not b20_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b20_learn_gm(KaiSurge) -> vet_disc
+ { page == 1 and not b20_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b20_learn_gm(KaiScreen) -> vet_disc
+ { page == 2 and not b20_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b20_learn_gm(GrandNexus) -> vet_disc
+ { page == 2 and not b20_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b20_learn_gm(Telegnosis) -> vet_disc
+ { page == 2 and not b20_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b20_learn_gm(MagiMagic) -> vet_disc
+ { page == 2 and not b20_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b20_learn_gm(KaiAlchemy) -> vet_disc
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
+ { b20_gm_can_undo(11) == 1 } [Undo last] **Undo last** -> b20_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc_review)
{""}**Picked 11: {grand_master}. Rank Sun Prince.**
+ [Keep disciplines] **Keep disciplines** -> vet_gwm_check
+ [Undo last] **Undo last** -> b20_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_gwm_check)
{ b20_has_gm(GrandWeaponmastery):
    -> vet_gwm_pick
- else:
    ~ b20_gwm = ()
    ~ b20_gwm_undo1 = ()
    ~ b20_gwm_undo2 = ()
    ~ b20_gwm_undo3 = ()
    ~ b20_gwm_undo4 = ()
    ~ b20_gwm_undo5 = ()
    ~ b20_gwm_undo6 = ()
    ~ b20_gwm_undo7 = ()
    ~ b20_gwm_undo8 = ()
    ~ b20_gwm_undo9 = ()
    -> vet_weapons
}
- (vet_gwm_pick)
{ LIST_COUNT(b20_gwm) >= 9:
    -> vet_gwm_review
}
{""}**Grand Weaponmastery: choose 9 weapons. ({9 - LIST_COUNT(b20_gwm)} left.) Picked: {b20_gwm}.**
+ { wm_page == 0 and not (b20_gwm ? GWM_Axe) } [Axe] **Axe** -> b20_gwm_learn(GWM_Axe) -> vet_gwm_pick
+ { wm_page == 0 and not (b20_gwm ? GWM_Sword) } [Sword] **Sword** -> b20_gwm_learn(GWM_Sword) -> vet_gwm_pick
+ { wm_page == 0 and not (b20_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b20_gwm_learn(GWM_ShortSword) -> vet_gwm_pick
+ { wm_page == 0 and not (b20_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b20_gwm_learn(GWM_Dagger) -> vet_gwm_pick
+ { wm_page == 0 and not (b20_gwm ? GWM_Mace) } [Mace] **Mace** -> b20_gwm_learn(GWM_Mace) -> vet_gwm_pick
+ { wm_page == 1 and not (b20_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b20_gwm_learn(GWM_Quarterstaff) -> vet_gwm_pick
+ { wm_page == 1 and not (b20_gwm ? GWM_Spear) } [Spear] **Spear** -> b20_gwm_learn(GWM_Spear) -> vet_gwm_pick
+ { wm_page == 1 and not (b20_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b20_gwm_learn(GWM_Warhammer) -> vet_gwm_pick
+ { wm_page == 1 and not (b20_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b20_gwm_learn(GWM_Broadsword) -> vet_gwm_pick
+ { wm_page == 1 and not (b20_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b20_gwm_learn(GWM_Bow) -> vet_gwm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_gwm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_gwm_pick
+ { b20_gwm_can_undo(9) == 1 } [Undo last] **Undo last** -> b20_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_gwm_review)
{""}**Grand Weaponmastery 9: {b20_gwm}.**
+ [Keep weapons] **Keep weapons** -> vet_weapons
+ [Undo last] **Undo last** -> b20_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_weapons)
{""}**Veteran: carry up to 2 Weapons (Bow and Silver Bow count). ({weapons} Bow {b20_has_bow} Silver Bow {b20_has_silver_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b20_wiz_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b20_wiz_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b20_wiz_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b20_wiz_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b20_wiz_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b20_wiz_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b20_wiz_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b20_wiz_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b20_wiz_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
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
~ temp wiz_weap_bow = b20_wiz_weapons_total()
{""}**Veteran: carry Bow? (counts to 2 Weapon slots, used {wiz_weap_bow}/2.)**
+ { b20_has_bow == 1 or b20_wiz_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b20_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b20_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
{""}**Veteran: carry Quiver (6 Arrows, Special slung)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b20_has_quiver = 1
    ~ b20_arrows = 6
    -> vet_sp_somm
+ [No Quiver] **No Quiver** ->
    ~ b20_has_quiver = 0
    ~ b20_arrows = 0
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
    ~ b20_has_vashna = 1
    -> vet_sp_bracers
+ [No Dagger of Vashna] **No Dagger of Vashna** ->
    ~ b20_has_vashna = 0
    -> vet_sp_bracers
+ [Back] **Back** -> vet_sp_crystal
- (vet_sp_bracers)
{""}**Veteran: carry Silver Bracers? (Special)**
+ [Yes Silver Bracers] **Yes Silver Bracers** ->
    ~ b20_has_silver_bracers = 1
    -> vet_sp_jewelmace
+ [No Silver Bracers] **No Silver Bracers** ->
    ~ b20_has_silver_bracers = 0
    -> vet_sp_jewelmace
+ [Back] **Back** -> vet_sp_vashna
- (vet_sp_jewelmace)
{""}**Veteran: carry Jewelled Mace? (Special)**
+ [Yes Jewelled Mace] **Yes Jewelled Mace** ->
    ~ b20_has_jewelled_mace = 1
    -> vet_sp_silverbow
+ [No Jewelled Mace] **No Jewelled Mace** ->
    ~ b20_has_jewelled_mace = 0
    -> vet_sp_silverbow
+ [Back] **Back** -> vet_sp_bracers
- (vet_sp_silverbow)
~ temp wiz_weap_silver = b20_wiz_weapons_total()
{""}**Veteran: carry Silver Bow of Duadon? (counts to 2 Weapon slots, used {wiz_weap_silver}/2.)**
+ { b20_wiz_weapons_total() < 2 or b20_has_silver_bow == 1 } [Yes Silver Bow] **Yes Silver Bow** ->
    ~ b20_has_silver_bow = 1
    -> vet_sp_helshezag
+ [No Silver Bow] **No Silver Bow** ->
    ~ b20_has_silver_bow = 0
    -> vet_sp_helshezag
+ [Back] **Back** -> vet_sp_jewelmace
- (vet_sp_helshezag)
{""}**Veteran: carry Helshezag? (Special)**
+ [Yes Helshezag] **Yes Helshezag** ->
    ~ b20_has_helshezag = 1
    -> vet_sp_kagonite
+ [No Helshezag] **No Helshezag** ->
    ~ b20_has_helshezag = 0
    -> vet_sp_kagonite
+ [Back] **Back** -> vet_sp_silverbow
- (vet_sp_kagonite)
{""}**Veteran: carry Kagonite Chainmail? (Special)**
+ [Yes Kagonite Chainmail] **Yes Kagonite Chainmail** ->
    ~ b20_has_kagonite = 1
    -> vet_sp_korlinium
+ [No Kagonite Chainmail] **No Kagonite Chainmail** ->
    ~ b20_has_kagonite = 0
    -> vet_sp_korlinium
+ [Back] **Back** -> vet_sp_helshezag
- (vet_sp_korlinium)
{""}**Veteran: carry Korlinium Scabbard? (Special)**
+ [Yes Korlinium Scabbard] **Yes Korlinium Scabbard** ->
    ~ b20_has_korlinium = 1
    -> vet_pack_rope
+ [No Korlinium Scabbard] **No Korlinium Scabbard** ->
    ~ b20_has_korlinium = 0
    -> vet_pack_rope
+ [Back] **Back** -> vet_sp_kagonite
- (vet_pack_rope)
~ temp pack_now_rope = pack_used()
{""}**Veteran: carry Rope? (Backpack, Pack {pack_now_rope}/10)**
+ { has_backpack == 1 and (b20_has_rope == 1 or pack_used() + 1 <= pack_cap) } [Yes Rope] **Yes Rope** ->
    ~ b20_has_rope = 1
    -> vet_pack_laumspur
+ [No Rope] **No Rope** ->
    ~ b20_has_rope = 0
    -> vet_pack_laumspur
+ [Back] **Back** -> vet_sp_korlinium
- (vet_pack_laumspur)
~ temp pack_now_laum = pack_used()
{""}**Veteran: carry Laumspur Potion? (Backpack, 1 dose, +4 END after combat, Pack {pack_now_laum}/10)**
+ { has_backpack == 1 and (laumspur > 0 or pack_used() + 1 <= pack_cap) } [Yes Laumspur] **Yes Laumspur** ->
    { laumspur == 0:
        ~ add_laumspur(1)
    }
    -> vet_meals
+ [No Laumspur] **No Laumspur** ->
    ~ laumspur = 0
    ~ pack -= Herbs
    -> vet_meals
+ [Back] **Back** -> vet_pack_rope
- (vet_meals)
{ pack_used() > pack_cap:
    ~ meals = meals - (pack_used() - pack_cap)
}
{ meals < 0:
    ~ meals = 0
}
~ temp pack_now_vet = pack_used()
~ temp max_meals_vet = pack_cap - (pack_now_vet - meals)
{""}**Veteran: set Meals {meals} (0-{max_meals_vet}, Pack {pack_now_vet}/10).**
+ [Meals -5] **Meals -5** ->
    ~ meals = meals - 5
    { meals < 0:
        ~ meals = 0
    }
    { pack_used() > pack_cap:
        ~ meals = meals - (pack_used() - pack_cap)
    }
    -> vet_meals
+ [Meals -1] **Meals -1** ->
    ~ meals = meals - 1
    { meals < 0:
        ~ meals = 0
    }
    { pack_used() > pack_cap:
        ~ meals = meals - (pack_used() - pack_cap)
    }
    -> vet_meals
+ [Meals +1] **Meals +1** ->
    ~ meals = meals + 1
    { meals < 0:
        ~ meals = 0
    }
    { pack_used() > pack_cap:
        ~ meals = meals - (pack_used() - pack_cap)
    }
    -> vet_meals
+ [Meals +5] **Meals +5** ->
    ~ meals = meals + 5
    { meals < 0:
        ~ meals = 0
    }
    { pack_used() > pack_cap:
        ~ meals = meals - (pack_used() - pack_cap)
    }
    -> vet_meals
+ [Keep Meals] **Keep Meals** -> vet_review
+ [Back] **Back** -> vet_pack_laumspur
- (vet_review)
{ LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0:
    {""}**Warning: no melee Weapons - bare-handed Weaponmastery protects your CS (no unarmed loss).**
}
{ b20_bow_held() == 1 and b20_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - take a Quiver in the Armoury or find one later in the adventure.**
}
~ temp pack_now_review = pack_used()
{""}**Veteran hero ready. Grand Master: {grand_master}. GWM {b20_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}, Weapons {weapons}. Bow {b20_has_bow}. Silver Bow {b20_has_silver_bow}. Arrows {b20_arrows}. Meals {meals}, Pack {pack_now_review}/10, Special {special} (count {b20_special_count()} incl. toggles). Rank Sun Prince.**
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ lw_end = lw_end_max
~ special += Map
~ temp pack_now_finish = pack_used()
{""}**Meals {meals}, Pack {pack_now_finish}/10, Special {special} (count {b20_special_count()} incl. toggles), Weapons {weapons}, Bow {b20_has_bow}, Silver Bow {b20_has_silver_bow}, Arrows {b20_arrows}. Laumspur doses {laumspur}.**
{""}**Grand Master: {grand_master}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}. Rank Sun Prince.**
->->

// New: RNT CS 25+/END 30+/Gold 20+ (reroll at stats) + pick 4 GM + GWM 2 + kit exactly 4-of-10 + Map.
=== new_character_new ===
~ b20_wiz_reset()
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
// P3: clear stale GWM when Grand Weaponmastery absent (Back/Undo paths, B12 R1 pattern).
{ b20_has_gm(GrandWeaponmastery) == 0:
    ~ b20_gwm = ()
    ~ b20_gwm_undo1 = ()
    ~ b20_gwm_undo2 = ()
    ~ b20_gwm_undo3 = ()
    ~ b20_gwm_undo4 = ()
    ~ b20_gwm_undo5 = ()
    ~ b20_gwm_undo6 = ()
    ~ b20_gwm_undo7 = ()
    ~ b20_gwm_undo8 = ()
    ~ b20_gwm_undo9 = ()
}
{""}**Choose 4 Grand Master Disciplines. ({4 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}.**
+ { page == 0 and not b20_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b20_learn_gm(GrandWeaponmastery) -> pick
+ { page == 0 and not b20_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b20_learn_gm(AnimalMastery) -> pick
+ { page == 0 and not b20_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b20_learn_gm(Deliverance) -> pick
+ { page == 0 and not b20_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b20_learn_gm(Assimilance) -> pick
+ { page == 1 and not b20_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b20_learn_gm(GrandHuntmastery) -> pick
+ { page == 1 and not b20_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b20_learn_gm(GrandPathsmanship) -> pick
+ { page == 1 and not b20_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b20_learn_gm(KaiSurge) -> pick
+ { page == 1 and not b20_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b20_learn_gm(KaiScreen) -> pick
+ { page == 2 and not b20_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b20_learn_gm(GrandNexus) -> pick
+ { page == 2 and not b20_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b20_learn_gm(Telegnosis) -> pick
+ { page == 2 and not b20_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b20_learn_gm(MagiMagic) -> pick
+ { page == 2 and not b20_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b20_learn_gm(KaiAlchemy) -> pick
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
+ { b20_gm_can_undo(4) == 1 } [Undo last] **Undo last** -> b20_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (review)
{""}**Picked 4: {grand_master}. Rank Kai Grand Defender.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b20_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b20_has_gm(GrandWeaponmastery):
    -> wm_pick
- else:
    ~ b20_gwm = ()
    ~ b20_gwm_undo1 = ()
    ~ b20_gwm_undo2 = ()
    ~ b20_gwm_undo3 = ()
    ~ b20_gwm_undo4 = ()
    ~ b20_gwm_undo5 = ()
    ~ b20_gwm_undo6 = ()
    ~ b20_gwm_undo7 = ()
    ~ b20_gwm_undo8 = ()
    ~ b20_gwm_undo9 = ()
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b20_gwm) >= 2:
    -> wm_review
}
{""}**Grand Weaponmastery: choose 2 weapons. ({2 - LIST_COUNT(b20_gwm)} left.) Picked: {b20_gwm}.**
+ { wm_page == 0 and not (b20_gwm ? GWM_Axe) } [Axe] **Axe** -> b20_gwm_learn(GWM_Axe) -> wm_pick
+ { wm_page == 0 and not (b20_gwm ? GWM_Sword) } [Sword] **Sword** -> b20_gwm_learn(GWM_Sword) -> wm_pick
+ { wm_page == 0 and not (b20_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b20_gwm_learn(GWM_ShortSword) -> wm_pick
+ { wm_page == 0 and not (b20_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b20_gwm_learn(GWM_Dagger) -> wm_pick
+ { wm_page == 0 and not (b20_gwm ? GWM_Mace) } [Mace] **Mace** -> b20_gwm_learn(GWM_Mace) -> wm_pick
+ { wm_page == 1 and not (b20_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b20_gwm_learn(GWM_Quarterstaff) -> wm_pick
+ { wm_page == 1 and not (b20_gwm ? GWM_Spear) } [Spear] **Spear** -> b20_gwm_learn(GWM_Spear) -> wm_pick
+ { wm_page == 1 and not (b20_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b20_gwm_learn(GWM_Warhammer) -> wm_pick
+ { wm_page == 1 and not (b20_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b20_gwm_learn(GWM_Broadsword) -> wm_pick
+ { wm_page == 1 and not (b20_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b20_gwm_learn(GWM_Bow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ { b20_gwm_can_undo(2) == 1 } [Undo last] **Undo last** -> b20_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Grand Weaponmastery 2: {b20_gwm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b20_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b20_reset_gear()
~ kit_picks = 0
~ kit_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 4:
    -> armoury_done
}
~ temp pack_now_arm = pack_used()
~ temp spec_now_arm = b20_special_count()
{""}**Outfitting: choose exactly 4 of 10 ({4 - kit_picks} left). Weapons {weapons}. Bow {b20_has_bow}. Arrows {b20_arrows}. Meals {meals}. Pack {pack_now_arm}/10. Special {special} (count {spec_now_arm} incl. toggles). Map/Backpack are not kit picks.**
+ { kit_page == 0 and not (weapons ? Quarterstaff) and b20_wiz_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Broadsword) and b20_wiz_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b20_can_take_bow() == 1 } [Bow] **Bow** ->
    ~ b20_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b20_has_quiver == 0 } [Quiver (6 Arrows)] **Quiver (6 Arrows)** ->
    ~ b20_has_quiver = 1
    ~ b20_arrows = 6
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Dagger) and b20_wiz_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Sword) and b20_wiz_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and meals == 0 and pack_used() + 2 <= pack_cap } [2 Meals] **2 Meals** ->
    ~ add_meals(2)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b20_has_rope == 0 and pack_used() + 1 <= pack_cap } [Rope] **Rope** ->
    ~ b20_has_rope = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and laumspur == 0 and pack ? Herbs == 0 and pack_used() + 1 <= pack_cap } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->
    ~ add_laumspur(1)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Axe) and b20_wiz_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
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
{ b20_bow_held() == 1 and b20_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - take a Quiver in the Armoury or find one later in the adventure.**
}
{""}**Outfitting done. You keep a Backpack and a Map. Rank Kai Grand Defender.**
~ temp pack_now_new = pack_used()
{""}**Meals {meals}, Pack {pack_now_new}/10, Special {special} (count {b20_special_count()} incl. toggles), Weapons {weapons}, Bow {b20_has_bow}, Silver Bow {b20_has_silver_bow}, Arrows {b20_arrows}.**
{""}**Grand Master: {grand_master}. GWM {b20_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}, Rank Kai Grand Defender.**
+ [Keep hero] **Keep hero** ->->
+ [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new
