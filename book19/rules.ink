// rules.ink - Book 19 per-book extensions + character-creation wizard(s).
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// P0-P6 (Dec 10): initial port complete through P6 final audit
// (see decisions.log p0-*..p6-*). Scaffold cloned from book18;
// every pass re-derived for B19: combat32 (plain22/temp5/capped3/winbranch2 + bespoke
// duel sect304 combat_duel), RNT46 incl. sect72/sect120 locks,
// puzzle-answer diverts x6, formal gates94 (Grand Crown tier
// gates-only x12), psychic immunity 2 families psi10/kai6,
// Sommerswerd +4 temps sects3/162/201 + possession gates x5,
// evade primary-15 audit (sect311 evade-after-4-rounds coded P6;
// sect193 cannot-evade P5), wizards New 4-of-12 kit
// Broadsword-in/Quarterstaff-out + Veteran fixed-n=6 Grand Crown
// any-10/GWM8 CS31-40/END42-51 pack_cap=10, Platinum Amulet
// Vet-only toggle, danger3 locks (R1: sects75/340 capped branches), media41/bow57, 0 Gold Crown
// transactions (Lune deleted; clone gold helpers inert),
// Curing tick wired x317 excl. sect304 (R1, healing 318/32).
// Directed/MC QA locks enabled at QA-GATE after P6
// (directed_test b19_gm, montecarlo on with probe locks; qa_config).
// P2 (Dec 10): B19 item toggles/gates re-derived (see decisions.log p2-*);
// B18-only pack/special toggles with 0 B19 item hits are parity-dead
// (never set by enrich_p2; wizard offers decided at P3: never offered).
// P3 (Dec 10): wizard re-derived for B19 (see decisions.log p3-*/wiz-*):
// kit Broadsword-in/Quarterstaff-out and Veteran fixed-n=6 Grand Crown
// now coded (any-10 GM/GWM 8, undo slots 10/8); Grand Crown tier gates
// and psychic families coded at P5 (landed). B19 P3 curing disposition
// superseded at R1: tick wired x317 (see decisions.log r1-curing).
// P5 (Dec 10): formal gate audit + deferred combat mechanics (see
// decisions.log p5-*): Grand Crown tier gates-only (choice gates via
// b19_is_grand_crown, NO bare-handed +3 auto term), psychic immunity
// 2 families (psi_immune x10 except Kai-surge/Kai-blast per B18 R3;
// kai_immune x6 all-psychic blocked), temps sects237/276, Somm +4
// sects3/162/201, combo bow legs x6 + discipline siblings, bespoke
// duel sect304 via new combat_duel clone below.
// See decisions.log p0-scaffold + wizards_todo.
// P0: Grand Master disciplines (12; the grand_master LIST is the 12 discipline
// booleans, all default absent; populated by the wizard phase (P3). All
// Kai+Magnakai retained in the Retained list below, populated by default;
// toolkit disciplines stays ()).
LIST GrandMaster = GrandWeaponmastery, AnimalMastery, Deliverance, Assimilance, GrandHuntmastery, GrandPathsmanship, KaiSurge, KaiScreen, GrandNexus, Telegnosis, MagiMagic, KaiAlchemy
VAR grand_master = ()

=== function b19_has_gm(d) ===
~ return grand_master ? d

// Guardian rank helper (5+ GM disciplines). B19 ranks: Defender=4 (New start),
// Guardian=5, Sun Knight=6, Sun Lord=7, Sun Thane=8, Grand Thane=9,
// Grand Crown=10 (Veteran start; fixed-n=6 instantiation at P3,
// see decisions.log wiz-vet).
=== function b19_gm_count() ===
~ return LIST_COUNT(grand_master)

=== function b19_is_guardian() ===
{ LIST_COUNT(grand_master) >= 5:
    ~ return 1
}
~ return 0

// Sun Knight rank helper (6+ GM disciplines; coded uses: SK tier gates
// at P5 sects206/232/289/345).
=== function b19_is_sun_knight() ===
{ LIST_COUNT(grand_master) >= 6:
    ~ return 1
}
~ return 0

// Sun Lord rank helper (7+ GM disciplines; coded uses: tier gates
// sects94/196/217/232 + RNT SunLord mods sects41/93/159; tier is coded
// ONLY as entry gates at P5, no improved-tier attack hooks).
=== function b19_is_sun_lord() ===
{ LIST_COUNT(grand_master) >= 7:
    ~ return 1
}
~ return 0

// Sun Thane rank helper (8+ GM disciplines). P3(B19): retained >=8 helper;
// the Veteran path picks 10 (always >=8 tier-true) and New picks 4 (never).
// Coded uses at P3: sect276 KaiAlchemy + Sun Thane-or-higher leg (P2).
// Formal Sun Thane/Grand Thane tier election audit coded at P5 (no attack hooks).
=== function b19_is_sun_thane() ===
{ LIST_COUNT(grand_master) >= 8:
    ~ return 1
}
~ return 0

// Grand Thane rank helper (9+ GM disciplines; P2 gate-unlock in B19
// TODO sects9/55 (MagiMagic+GrandThane legs, call sites asserted by
// enrich_p3); non-TODO tier legs coded at the P5 audit (landed).
// P3: LIVE -- the Veteran wizard picks 10 (also >=9 tier-true), so these
// gates fire for Veteran heroes only (New picks 4, never).
=== function b19_is_grand_thane() ===
{ LIST_COUNT(grand_master) >= 9:
    ~ return 1
}
~ return 0

// Grand Crown rank helper (10+ GM disciplines; P2 minimal helper for the
// sect90 Grand Pathsmanship gate. LIVE at P3 when Veteran picks 10; New
// picks 4, never. Tier/gate audit coded at P5.)
=== function b19_is_grand_crown() ===
{ LIST_COUNT(grand_master) >= 10:
    ~ return 1
}
~ return 0


// Retained Kai/Magnakai disciplines (all auto-proficient for a Grand Master;
// B16 pattern).
LIST Retained = RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination
VAR retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)

=== function b19_has_retained(d) ===
~ return retained ? d

// P2: multi-slot count (pack LIST + meals + P2 Backpack VAR toggles below,
// 1 slot each, Platinum Ingot 2 slots). Toolkit calls pack_used/add_pack;
// cap via pack_cap (=10).
=== function pack_used() ===
~ return LIST_COUNT(pack) + meals + b19_has_rope + b19_has_sabito + b19_has_stone_bowl + b19_has_crystal_tiara + b19_has_coil_rope + b19_has_small_sack + b19_has_spyglass + b19_has_iron_key + b19_has_talisman_of_ishir + b19_has_matho_potion + b19_has_oede + b19_has_tinderbox + b19_has_blanket + b19_has_boar_whip + b19_has_hammer + b19_has_lantern + b19_has_mirror + b19_has_tobacco + b19_has_military_pass + b19_has_map_palmyrion + b19_has_flask_of_aquas + b19_has_naphtha_bomb + b19_has_platinum_ingot + b19_has_platinum_ingot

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

// ---------- P1: combat machinery (B16 clone, renamed b19_; see decisions.log p1-*) ----------

// P1: Grand Weaponmastery mastered-weapon slots (populated by the wizard phase at P3; default none).
// 10 slots; Short Sword maps to Sword at match time (no ShortSword weapon in the toolkit Armory).
LIST B19GWM = GWM_Axe, GWM_Sword, GWM_ShortSword, GWM_Dagger, GWM_Mace, GWM_Quarterstaff, GWM_Spear, GWM_Warhammer, GWM_Broadsword, GWM_Bow
VAR b19_gwm = ()

// P1: state (combat flags + GM hooks + Bow/ammo wiring; spends coded at P4 entry erases).
VAR b19_psi_immune = 0 // P5 family-a: Psi-surge + retained Mindblast blocked, Kai-surge +8 / GM Kai-blast +4 UNBLOCKED (source excepts Kai-surge/Kai-blast; B18 R3 semantics; set by enrich_p5 x10; cleared at exit)
VAR b19_kai_immune = 0 // P5 family-b: ALL psychic blocked incl Kai-surge/Kai-blast/Psi-surge/Mindblast (source immune to all psychic attacks; set by enrich_p5 x6; cleared at exit)
VAR b19_force_unarmed = 0
VAR b19_unarmed_rounds = 0 // P1 parity: forced-unarmed rounds at combat start (0 B19 setters; clone parity, cleared at exit)
VAR b19_win_rounds = 0
VAR b19_kai_surge = 0 // P1: Kai-surge toggle (auto-enabled at combat entry if KaiSurge held; cleared at exit)
VAR b19_kai_bonus = 8 // P1: Kai-surge CS bonus (constant 8 in B19, 0 sect setters; reset to 8 at combat exit)
VAR b19_deliverance_used = 0 // P1: Deliverance once-per-book flag (source once/20-days simplified; no day counter exists)
VAR b19_has_bow = 0 // P1: Bow-held flag (set by P2 offers + WIZ wizards; via b19_bow_held)
VAR b19_arrows = 0 // P1: arrow count (cap 6 via Quiver takes/wizards; spends at P4 entry erases)
VAR b19_psychic_double = 0 // P1 parity: double all psychic CS bonuses this combat (0 B19 setters; reader only, cleared at exit)
VAR b19_guardian_double = 0 // P1 parity: double psychic bonuses only if Guardian+KaiSurge (0 B19 setters; reader only, cleared at exit)
VAR b19_kai_half = 0 // P1 parity: psychic CS bonus halved this combat (0 B19 setters; reader only, cleared at exit)
VAR b19_flat_lloss = 0 // P1 parity: flat END loss every round added to CRT loss (0 B19 setters; readers in combat/temp/win_branch/capped/threshold/duel, cleared at exit)
VAR b19_somm_barred = 0 // P1 parity: Sommerswerd bonus suppressed this combat (0 B19 setters -- B19 bars the Sommerswerd nowhere; reader only, cleared at exit)
VAR b19_twohand_gate = 0 // P1 parity: two-handed weapons barred unless GWM+SunKnight+ (0 B19 setters; reader only, cleared at exit)
VAR b19_undead_double = 0 // P1 parity: inflicted enemy END loss doubled unconditionally this combat (0 B19 setters; reader only, cleared at exit)
VAR b19_spike_dagger = 0 // P1 parity: Power Spike counts as Dagger this combat (0 B19 setters -- Power Spike has 0 B19 hits; reader only, cleared at exit)
VAR b19_ignore_rounds = 0 // P1 parity: ignore all player END loss (+surge costs) in first N rounds (R1: setter sect194 =2; cleared at exit)
VAR b19_kai_cost = 1 // P1 parity: Kai-surge END cost per round this combat (constant 1 in B19, 0 sect setters; reset to 1 at exit)
VAR b19_tagazin_margin = 0 // P1 clone VAR: B17 Tagazin margin lifecycle, 0 B19 setters/readers (reset to 0 in b19_wiz_reset both paths; parity-dead, clone parity)
VAR b19_capped_lw_loss = 0 // P1(B19): capped one-round LW END loss (CRT+surge costs, excl Deliverance heal); accumulated in-round by combat_capped; read by caller branch post-exit (sects75/116/340, R1); reset at capped entry, deliberately not cleared at exit (tagazin-margin precedent)
VAR b19_capped_foe_loss = 0 // P1(B19): capped one-round foe END loss (eend-foe_end at capped exit); same lifecycle as b19_capped_lw_loss

// MagicSpear terms in b19_wm_has_melee/b19_gwm_has_melee are parity-dead
// in B19 (0 grants book-wide; held Spear falls through to weapons ? Spear).
=== function b19_wm_has_melee() ===
{ LIST_COUNT(weapons) > 0:
    ~ return 1
}
{ b19_spike_dagger == 1:
    ~ return 1
}
{ has_sommerswerd() == 1 and b19_somm_barred == 0:
    ~ return 1
}
{ special ? MagicSpear:
    ~ return 1
}
~ return 0

=== function b19_gwm_has_melee() ===
{ weapons ? Axe and b19_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b19_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b19_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b19_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b19_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b19_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b19_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Quarterstaff and b19_gwm ? GWM_Quarterstaff:
    ~ return 1
}
{ weapons ? Spear and b19_gwm ? GWM_Spear:
    ~ return 1
}
{ weapons ? Warhammer and b19_gwm ? GWM_Warhammer:
    ~ return 1
}
{ weapons ? Broadsword and b19_gwm ? GWM_Broadsword:
    ~ return 1
}
{ b19_spike_dagger == 1 and b19_gwm ? GWM_Dagger:
    ~ return 1
}
{ has_sommerswerd() == 1 and b19_somm_barred == 0 and b19_gwm ? GWM_Sword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b19_somm_barred == 0 and b19_gwm ? GWM_ShortSword:
    ~ return 1
}
{ special ? MagicSpear and b19_gwm ? GWM_Spear:
    ~ return 1
}
~ return 0

=== function b19_has_1h() ===
// P1: possession proxy for a usable one-handed melee weapon (no wielded-weapon
// state exists in B19 rules/toolkit; B16 sect236 proxy precedent): any 1H weapon
// in the weapons LIST, the Sommerswerd, or a MagicSpear counts. Broadsword /
// Quarterstaff / Spear are the two-handed tokens (parity classification; 0 B19 setters, R1).
// P5 final (token audit): 1H tokens = Armory minus Broadsword/Quarterstaff/
// Spear plus Somm/MagicSpear (MagicSpear 0 grants in B19, parity term);
// Broadsword is the B19 P3 kit 2H weapon (kit swap coded at P3); Quarterstaff
// remains a GWM-mastery/carried token only (never a B19 kit pick).
// R1 parity: Somm term barred-guarded + spike_dagger term (latent parity with
// b19_wm_has_melee/b19_gwm_has_melee; setter sets disjoint today).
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
{ b19_spike_dagger == 1:
    ~ return 1
}
{ has_sommerswerd() == 1 and b19_somm_barred == 0:
    ~ return 1
}
{ special ? MagicSpear:
    ~ return 1
}
~ return 0

=== function b19_gwm_has_1h() ===
// R1 parity: GWM mastered one-handed melee held (B17 two-handed-leg
// helper, 0 B19 setters): b19_gwm_has_melee tokens restricted to
// 1H weapons + Somm-as-Sword (suppressed while Somm-barred) + MagicSpear.
// R1 parity: spike_dagger-as-Dagger term added (parity; disjoint today).
{ weapons ? Axe and b19_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b19_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b19_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b19_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b19_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b19_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b19_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Warhammer and b19_gwm ? GWM_Warhammer:
    ~ return 1
}
{ b19_spike_dagger == 1 and b19_gwm ? GWM_Dagger:
    ~ return 1
}
{ has_sommerswerd() == 1 and b19_somm_barred == 0 and b19_gwm ? GWM_Sword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b19_somm_barred == 0 and b19_gwm ? GWM_ShortSword:
    ~ return 1
}
{ special ? MagicSpear and b19_gwm ? GWM_Spear:
    ~ return 1
}
~ return 0

=== function b19_bonus_weaponmastery() ===
// P1: Grand Weaponmastery +5 with a mastered weapon REPLACES retained Weaponmastery +3
// (frontmatter footnote: replaced, not cumulative); retained +3 when GWM absent or
// the held weapon is not a mastered one. No bonus while forced unarmed.
// R1 parity (B17 two-handed fix; 0 B19 setters): the source bars USING a two-handed weapon,
// it does not cancel the bonus. Qualified (GWM + Sun Knight+) may use any held
// weapon incl. two-handed -> normal bonus below. Unqualified fights
// one-handed -> bonus only via a held one-handed weapon (GWM mastered 1H +5,
// else retained +3 via b19_has_1h). Possession proxy kept (no wielded state).
{ b19_force_unarmed == 1:
    ~ return 0
}
{ b19_twohand_gate == 1:
    { b19_has_gm(GrandWeaponmastery) == 1 and b19_is_sun_knight() == 1:
        { b19_gwm_has_melee() == 1:
            ~ return 5
        }
        { b19_has_retained(RetWeaponmastery) == 1 and b19_wm_has_melee() == 1:
            ~ return 3
        }
        ~ return 0
    }
    { b19_has_gm(GrandWeaponmastery) == 1 and b19_gwm_has_1h() == 1:
        ~ return 5
    }
    { b19_has_retained(RetWeaponmastery) == 1 and b19_has_1h() == 1:
        ~ return 3
    }
    ~ return 0
}
{ b19_has_gm(GrandWeaponmastery) == 1 and b19_gwm_has_melee() == 1:
    ~ return 5
}
{ b19_has_retained(RetWeaponmastery) == 1 and b19_wm_has_melee() == 1:
    ~ return 3
}
~ return 0

=== function b19_gwm_bow() ===
// P1: Grand Weaponmastery with Bow mastered (bow-shot RNT sects add their sect number).
{ b19_has_gm(GrandWeaponmastery) == 1 and b19_gwm ? GWM_Bow:
    ~ return 1
}
~ return 0

// ---------- P1: psychic bonuses (Kai-surge / Psi-surge / Mindblast, mutually exclusive) ----------

=== function b19_kai_active(immune_mb) ===
{ b19_kai_surge == 0:
    ~ return 0
}
{ b19_has_gm(KaiSurge) == 0:
    ~ return 0
}
{ b19_kai_immune == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b19_psi_active(immune_mb) ===
{ b19_kai_active(immune_mb) == 1:
    ~ return 0
}
{ b19_has_gm(KaiSurge) == 1 and immune_mb == 0 and b19_kai_immune == 0:
    ~ return 0
}
{ b19_psi_immune == 1:
    ~ return 0
}
{ b19_kai_immune == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b19_bonus_psychic(immune_mb) ===
// P1 priority (never simultaneous): Kai-surge toggle +8, else GM Kai-surge Mindblast +4 free,
// else retained Psi-surge +4 (cost 2/round in combat fns), else retained Mindblast +2 free.
// Gates: surge needs END>6; per-combat immunity flags above; immune_mb arg blocks Mindblast only.
// B18 R3 semantics (B19 P5): psi_immune (family-a x10) does NOT block
// Kai-surge +8 or this GM Kai-blast +4 -- source excepts Kai-surge/Kai-blast;
// retained Psi-surge/Mindblast stay blocked. kai_immune (family-b x6)
// blocks Kai-surge, Kai-blast, Psi-surge and Mindblast (all psychic).
// Sect variants: kai_half halves any psychic bonus (0 B19 setters; source halve census 0, R1 re-verified); psychic_double doubles any psychic bonus;
// guardian_double doubles any psychic bonus only at Guardian rank with KaiSurge held.
~ temp base = 0
~ temp is_kai = 0
{ b19_kai_active(immune_mb) == 1:
    ~ base = b19_kai_bonus
    ~ is_kai = 1
}
{ is_kai == 0 and b19_has_gm(KaiSurge) == 1 and immune_mb == 0 and b19_kai_immune == 0:
    ~ base = 4
}
{ is_kai == 0 and base == 0 and b19_psi_active(immune_mb) == 1:
    ~ base = 4
}
{ is_kai == 0 and base == 0 and immune_mb == 0 and b19_kai_immune == 0 and b19_psi_immune == 0:
    ~ base = 2
}
{ b19_kai_half == 1:
    ~ base = base / 2
}
{ b19_psychic_double == 1:
    ~ base = base * 2
}
{ b19_guardian_double == 1 and b19_is_guardian() == 1 and b19_has_gm(KaiSurge) == 1:
    ~ base = base * 2
}
~ return base

=== function b19_effective_cs(immune_mb) ===
~ temp cs = effective_cs(immune_mb)
// P1 parity: forced-unarmed rounds (0 B19 setters): weapon bonuses off (Sommerswerd +8
// cancelled here; WM/GWM suppressed in b19_bonus_weaponmastery).
{ b19_force_unarmed == 1:
    { has_sommerswerd() == 1:
        ~ cs = cs - 8
    }
}
// P1 parity: Sommerswerd barred this combat (0 B19 setters --
// B19 bars the Sommerswerd nowhere; reader only): Sommerswerd +8
// suppressed (player fights with another weapon; no wielded-weapon state).
{ b19_somm_barred == 1:
    { has_sommerswerd() == 1:
        ~ cs = cs - 8
    }
}
// P1: retained Weaponmastery unarmed mastery (frontmatter: no CS loss bare-handed) undoes
// the toolkit -4 whenever genuinely weaponless (LIST empty, no Somm/MagicSpear
// (parity-dead term in B19, 0 grants), not already suppressed).
{ b19_has_retained(RetWeaponmastery) == 1 and suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
    ~ cs = cs + 4
}
~ cs = cs + b19_bonus_weaponmastery()
~ cs = cs + b19_bonus_psychic(immune_mb)
~ return cs

// ---------- P1: Bow / ammo helpers (takes wired P2/WIZ; strict-fire gates/spends coded P4) ----------

=== function b19_bow_held() ===
// P3: plain Bow or Vet Silver Bow of Duadon (bow_held sync at P3 wizard;
// strict firing gates/spends coded at P4).
{ b19_has_bow == 1:
    ~ return 1
}
{ b19_has_silver_bow == 1:
    ~ return 1
}
~ return 0

=== function b19_use_arrow() ===
{ b19_bow_held() == 0:
    ~ return 0
}
{ b19_arrows > 0:
    ~ b19_arrows = b19_arrows - 1
    ~ return 1
}
~ return 0


// ---------- P2: item toggles (B19 census in decisions.log p2-items) ----------
// Backpack toggles (1 slot each, counted in pack_used):
VAR b19_has_rope = 0 // P2(B19): Rope (Backpack, 1 space; kit/Veteran only, 0 in-book gains/gates -- rope mentions are NPC ropes, FP at P2)
VAR b19_has_sabito = 0 // P2 parity: Sabito (Backpack, 1 space; 0 B19 item hits, never set in B19; P3: no wizard offer, parity-dead)
VAR b19_has_stone_bowl = 0 // P2 parity: Stone Bowl (Backpack, 1 space; 0 B19 hits, never set in B19; clone parity)
VAR b19_has_crystal_tiara = 0 // P2 parity: Crystal Tiara (Backpack, 1 space; 0 B19 hits, never set in B19; clone parity)
VAR b19_has_coil_rope = 0 // P2 parity: Coil of Oiled Rope (Backpack, 1 space; 0 B19 hits, never set in B19; clone parity)
VAR b19_has_small_sack = 0 // P2 parity: Small Sack (Backpack, 1 space; 0 B19 hits, never set in B19; clone parity)
VAR b19_has_spyglass = 0 // P2 parity: Spyglass (Backpack, 1 space; 0 B19 hits, never set in B19)
VAR b19_has_iron_key = 0 // P2 parity: Iron Key (Backpack, 1 space; 0 B19 hits, never set in B19; clone parity)
VAR b19_has_talisman_of_ishir = 0 // P2 parity: Talisman of Ishir (Backpack, 1 space; 0 B19 hits, never set in B19)
VAR b19_has_matho_potion = 0 // P2 parity: Matho's Potion (Backpack, 1 space; 0 B19 hits, never set in B19; P3: no wizard offer, parity-dead)
VAR b19_has_oede = 0 // P2 parity: Oede herb (Backpack, 1 space; 0 B19 hits, never set in B19; P3: no wizard offer, parity-dead)
VAR b19_has_tinderbox = 0 // P2 parity: Tinderbox (Backpack, 1 space; 0 B19 hits, never set in B19)
VAR b19_has_blanket = 0 // P2 parity: Blanket (Backpack, 1 space; 0 B19 item hits -- sect37 hit is blankets-the-floor scenery, never set)
VAR b19_has_boar_whip = 0 // P2 parity: Boar Whip (Backpack, 1 space; 0 B19 hits, never set in B19)
VAR b19_has_hammer = 0 // P2 parity: Hammer tool (Backpack, 1 space; 0 B19 item hits -- Warhammer/sledgehammer words only, never set; NOT the Warhammer weapon)
VAR b19_has_lantern = 0 // P2 parity: Lantern (Backpack, 1 space; 0 B19 item hits -- scenery lanterns only, never set)
VAR b19_has_mirror = 0 // P2 parity: Mirror (Backpack, 1 space; 0 B19 item hits -- mirror-smooth scenery only, never set)
VAR b19_has_tobacco = 0 // P2 parity: Tobacco (Backpack, 1 space; 0 B19 hits, never set in B19)
VAR b19_has_military_pass = 0 // P2 parity: Military Pass (Backpack, 1 space; 0 B19 hits, never set in B19)
VAR b19_has_map_palmyrion = 0 // P2 parity: Map of Palmyrion (Backpack, 1 space; 0 B19 hits, never set; distinct from toolkit Map special)
VAR b19_has_flask_of_aquas = 0 // P2 parity: Flask of Aquas (Backpack, 1 space; 0 B19 hits, never set in B19)
VAR b19_has_naphtha_bomb = 0 // P2(B19): Naphtha Bomb (Backpack, 1 space; armoury take sect149; gate sect82 ->288; erased on use sect288)
VAR b19_has_platinum_ingot = 0 // P2(B19): Platinum Ingot (Backpack, 2 spaces counted twice in pack_used; optional take sect159; no downstream use censused)
// Special toggles (Special pockets; cap 12 not enforced, B16 P2 precedent):
VAR b19_has_quiver = 0 // P2(B19): Quiver (Special pocket; Arrows cap 6; kit/Veteran + armoury take sect149)
VAR b19_has_onyx_key = 0 // P2 parity: Onyx Key (Special pocket; 0 B19 hits, never set in B19; clone parity)
VAR b19_has_green_gem = 0 // P2 parity: Green Gem (Special pocket; 0 B19 hits, never set in B19; clone parity)
VAR b19_has_platinum_amulet = 0 // P2(B19): Platinum Amulet (Special worn; gate sect1 ->195; forced record sect302 in normal play; Veteran toggle per approved ruling, wizard offer coded at P3 (Vet-only); narrative mentions sects45/122/280/337 set no gate)
VAR b19_has_power_spike = 0 // P2 parity: Power Spike (Special, belt; 0 B19 hits, never set in B19; clone parity)
VAR b19_has_korlinium = 0 // P2(B19): Korlinium Scabbard (Special; Vet carry-over only per gamerulz-10, 0 in-book gains; clone parity)
VAR b19_has_dessi = 0 // P2 parity: Dessi Stone weapon modification (0 B19 setters -- no Dessi Stone in B19; combat readers below parity-dead, clone parity)
VAR b19_undead_foe = 0 // P2 parity: this combat's foe is undead/non-living (0 B19 setters; cleared at combat exit)
VAR b19_last_starve = 3 // P2: actual END lost by last starve (clamped when END<3)
VAR b19_lost_item = "" // P2: named-loss report set by b19_lose_one_pack_item (caller prints it)
// P3: Vet carry-over toggles (gamerulz 10-name Special list; 0 B19 sect refs censused at P3, inert except Silver Bow sync above)
VAR b19_has_vashna = 0 // P3: Dagger of Vashna (Special; Vet carry-over only)
VAR b19_has_helshezag = 0 // P3: Helshezag (Special; Vet carry-over only)
VAR b19_has_silver_bow = 0 // P3: Silver Bow of Duadon (counts toward Weapons 2 and bow_held; firing spends coded at P4)
VAR b19_has_silver_bracers = 0 // P3: Silver Bracers (Special; Vet carry-over only, inert)
VAR b19_has_jewelled_mace = 0 // P3: Jewelled Mace (Special; Vet carry-over only, inert)
VAR b19_has_kagonite = 0 // P3: Kagonite Chainmail (Special; Vet carry-over only, inert)
VAR b19_has_sun_crystal = 0 // P2 parity: Sun-crystal (Special; 0 B19 hits, never set in B19)
VAR b19_has_silver_seal = 0 // P2 parity: Silver Seal (Special; 0 B19 hits/gains/gates, never set in B19; P3: wizard offer removed, parity-dead)
VAR b19_has_helmet = 0 // P2 parity: Helmet (Special pocket; 0 B19 takes -- armour scenery only; wizard offer ruled never-offered at P3, parity-dead)
VAR b19_has_breastplate = 0 // P2 parity: Breastplate (Special pocket; 0 B19 takes -- armour scenery only; wizard offer ruled never-offered at P3, parity-dead)
VAR b19_has_iron_disc = 0 // P2(B19): Iron Disc (Special, tunic pocket; takes sects5/129/274/333; gates sects95->159/199->261; erased sect261)
VAR b19_has_bronze_disc = 0 // P2(B19): Bronze Disc (Special; forced take sect207; sect304 duel effect coded at P5)
VAR b19_has_ruby_ring = 0 // P2(B19): Ruby Ring (Special; optional takes sects99/154/345 -- same antechamber scene on alternate routes)
VAR b19_has_gold_cup = 0 // P2(B19): Gold Cup (Special; optional take sect271 with explicit record instruction; sect107 cup has no record instruction, no-hook)
VAR b19_has_black_clasp = 0 // P2(B19): Black Clasp (Special, tunic pocket; optional take sect249; no downstream use censused)
VAR b19_has_wolfs_bane_amulet = 0 // P2(B19): Wolf's Bane's Amulet (Special worn; forced record sect98; discard-in-favour at Special cap 12 not modelled per B18 sect100 precedent)

// ---------- P2: weapons total / offers (2-slot incl Bow; B19 takes: armoury sect149 rack + sect90 Dagger) ----------

=== function b19_weapons_total() ===
// P2/P3: 2-weapon cap counts the Bow and the Vet Silver Bow of Duadon
// alongside LIST weapons (Silver Bow synced at P3 wizard).
~ return LIST_COUNT(weapons) + b19_has_bow + b19_has_silver_bow

=== b19_offer_weapon(w) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
+ { b19_weapons_total() < 2 } [Take {w}.] **Take {w}.** ->
    ~ add_weapon(w)
    {""}**Took {w}. Weapons: {weapons}.**
    ->->
+ [Leave {w}.] **Leave {w}.** ->
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ { b19_weapons_total() >= 2 and b19_has_bow == 1 } [Swap Bow.] **Swap Bow.** ->
    ~ b19_has_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Bow for {w}. Weapons: {weapons}.**
    ->->
+ { b19_weapons_total() >= 2 and b19_has_silver_bow == 1 } [Swap Silver Bow.] **Swap Silver Bow.** ->
    ~ b19_has_silver_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Silver Bow for {w}. Weapons: {weapons}.**
    ->->

=== b19_offer_bow ===
// P2 basic offer (bow-strict firing gates/spends coded at P4);
// early-exit when a Bow is already held so no duplicate offer is made.
{ lw_dead == 1:
    ->->
}
{ b19_bow_held() == 1:
    ->->
}
+ { b19_weapons_total() < 2 } [Take Bow.] **Take Bow.** ->
    ~ b19_has_bow = 1
    {""}**Took Bow.**
    ->->
+ [Leave Bow.] **Leave Bow.** ->
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ b19_has_bow = 1
    {""}**Swapped Axe for Bow.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ b19_has_bow = 1
    {""}**Swapped Sword for Bow.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ b19_has_bow = 1
    {""}**Swapped Dagger for Bow.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ b19_has_bow = 1
    {""}**Swapped Mace for Bow.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ b19_has_bow = 1
    {""}**Swapped Quarterstaff for Bow.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ b19_has_bow = 1
    {""}**Swapped Spear for Bow.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ b19_has_bow = 1
    {""}**Swapped Warhammer for Bow.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ b19_has_bow = 1
    {""}**Swapped Broadsword for Bow.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ b19_has_bow = 1
    {""}**Swapped BoneSword for Bow.**
    ->->


// R1: forced-record weapon/Bow (imperative source record wording with no
// decline leg: sect89 Dagger, sect202 Sword+Bow replacement kit). Mirrors
// the offers above minus the Leave leg, so hands-full swaps stay available
// and prints never claim a weapon that was refused. Bow/Silver-Bow swap
// legs cover the LIST-empty full-hands case the offer cannot strand on.
=== b19_forced_weapon(w) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
+ { b19_weapons_total() < 2 } [Take {w}.] **Take {w}.** ->
    ~ add_weapon(w)
    {""}**Took {w}. Weapons: {weapons}.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ { b19_weapons_total() >= 2 and b19_has_bow == 1 } [Swap Bow.] **Swap Bow.** ->
    ~ b19_has_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Bow for {w}. Weapons: {weapons}.**
    ->->
+ { b19_weapons_total() >= 2 and b19_has_silver_bow == 1 } [Swap Silver Bow.] **Swap Silver Bow.** ->
    ~ b19_has_silver_bow = 0
    ~ add_weapon(w)
    {""}**Swapped Silver Bow for {w}. Weapons: {weapons}.**
    ->->

=== b19_forced_bow ===
{ lw_dead == 1:
    ->->
}
{ b19_bow_held() == 1:
    ->->
}
+ { b19_weapons_total() < 2 } [Take Bow.] **Take Bow.** ->
    ~ b19_has_bow = 1
    {""}**Took Bow.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ b19_has_bow = 1
    {""}**Swapped Axe for Bow.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ b19_has_bow = 1
    {""}**Swapped Sword for Bow.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ b19_has_bow = 1
    {""}**Swapped Dagger for Bow.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ b19_has_bow = 1
    {""}**Swapped Mace for Bow.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ b19_has_bow = 1
    {""}**Swapped Quarterstaff for Bow.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ b19_has_bow = 1
    {""}**Swapped Spear for Bow.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ b19_has_bow = 1
    {""}**Swapped Warhammer for Bow.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ b19_has_bow = 1
    {""}**Swapped Broadsword for Bow.**
    ->->
+ { b19_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ b19_has_bow = 1
    {""}**Swapped BoneSword for Bow.**
    ->->

// ---------- P2: basic meal structure (exempt -> eat 1 Meal -> starve -3; P3 upgrades variants) ----------

=== function b19_require_meal() ===
// P2/P3: Grand Huntmastery hunt (return 2, no meal eaten) -> Meals (1) ->
// starve -3 END (0, actual delta in b19_last_starve). B19 census (p2-meals,
// held at P3): exactly 5 forced GH-exempt sects (12/21/239/268/339), all
// eat-a-Meal-or-lose-3 unless Grand Huntmastery in source;
// meal-gain sects 27/188 (fruits for 3 Meals, optional partial take before
// combat, P2) are NOT this fn. Meal-signal false positives sects
// 9/17/20/81/172 (NPC fruit-eating scenery) carry no meal mechanics.
// P3: hunted print upgraded loud at the 5 call sites by enrich_p3
// (fn unchanged, B18 P3 form; eaten/starved prints already loud).
{ b19_has_gm(GrandHuntmastery) == 1:
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ lw_end > 3:
    ~ b19_last_starve = 3
- else:
    ~ b19_last_starve = lw_end
}
~ lw_end = lw_end - b19_last_starve
~ check_death()
~ return 0

// ---------- P3: Curing tick fn (WIRED at R1; see r1-curing) ----------
// Retained Curing tick wired by enrich_p3 generic_curing_pass x317
// (every healing(0) knot excl. sect304 duel; B17/B18 r1-curing
// precedent, superseding the P3 non-coding). B19 census:
// end_section_healing(0) 318 knots / (1) 32 knots, disjoint; toolkit
// end_section_healing stays inert (has_disc reads the empty toolkit
// disciplines list).
=== function b19_curing_tick(fought) ===
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b19_has_retained(RetCuring) == 0:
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

// ---------- P2: gold payment (clamped; returns actual paid) ----------

=== function b19_pay_gold(n) ===
// P2: pay up to n Gold Crowns (add_gold clamps at 0); returns actual paid.
~ temp before = gold
~ temp neg = 0 - n
~ add_gold(neg)
~ return before - gold

// ---------- P2: pack item losses (deterministic order, named print) ----------

=== function b19_lose_one_pack_item() ===
// P2 deterministic order; sets b19_lost_item (caller prints it loud). Exact
// list-position losses are inexpressible with unordered toggles:
// deterministic first-held ruling (B16 P2 precedent). Meals are the
// last-resort loss pool. B19 callers via b19_lose_n_pack_items: sect9 (-1),
// sect205 (-1), sect305 (-3), sect321 (-1) deterministic first-held drains.
{ pack ? Herbs:
    ~ pack -= Herbs
    ~ laumspur = 0
    ~ b19_lost_item = "Laumspur"
    ~ return 1
}
{ b19_has_rope == 1:
    ~ b19_has_rope = 0
    ~ b19_lost_item = "Rope"
    ~ return 1
}
{ b19_has_coil_rope == 1:
    ~ b19_has_coil_rope = 0
    ~ b19_lost_item = "Coil of Oiled Rope"
    ~ return 1
}
{ b19_has_stone_bowl == 1:
    ~ b19_has_stone_bowl = 0
    ~ b19_lost_item = "Stone Bowl"
    ~ return 1
}
{ b19_has_crystal_tiara == 1:
    ~ b19_has_crystal_tiara = 0
    ~ b19_lost_item = "Crystal Tiara"
    ~ return 1
}
{ b19_has_small_sack == 1:
    ~ b19_has_small_sack = 0
    ~ b19_lost_item = "Small Sack"
    ~ return 1
}
{ b19_has_spyglass == 1:
    ~ b19_has_spyglass = 0
    ~ b19_lost_item = "Spyglass"
    ~ return 1
}
{ b19_has_iron_key == 1:
    ~ b19_has_iron_key = 0
    ~ b19_lost_item = "Iron Key"
    ~ return 1
}
{ b19_has_sabito == 1:
    ~ b19_has_sabito = 0
    ~ b19_lost_item = "Sabito"
    ~ return 1
}
{ b19_has_talisman_of_ishir == 1:
    ~ b19_has_talisman_of_ishir = 0
    ~ b19_lost_item = "Talisman of Ishir"
    ~ return 1
}
{ b19_has_matho_potion == 1:
    ~ b19_has_matho_potion = 0
    ~ b19_lost_item = "Matho's Potion"
    ~ return 1
}
{ b19_has_oede == 1:
    ~ b19_has_oede = 0
    ~ b19_lost_item = "Oede herb"
    ~ return 1
}
{ b19_has_tinderbox == 1:
    ~ b19_has_tinderbox = 0
    ~ b19_lost_item = "Tinderbox"
    ~ return 1
}
{ b19_has_blanket == 1:
    ~ b19_has_blanket = 0
    ~ b19_lost_item = "Blanket"
    ~ return 1
}
{ b19_has_boar_whip == 1:
    ~ b19_has_boar_whip = 0
    ~ b19_lost_item = "Boar Whip"
    ~ return 1
}
{ b19_has_hammer == 1:
    ~ b19_has_hammer = 0
    ~ b19_lost_item = "Hammer"
    ~ return 1
}
{ b19_has_lantern == 1:
    ~ b19_has_lantern = 0
    ~ b19_lost_item = "Lantern"
    ~ return 1
}
{ b19_has_mirror == 1:
    ~ b19_has_mirror = 0
    ~ b19_lost_item = "Mirror"
    ~ return 1
}
{ b19_has_tobacco == 1:
    ~ b19_has_tobacco = 0
    ~ b19_lost_item = "Tobacco"
    ~ return 1
}
{ b19_has_military_pass == 1:
    ~ b19_has_military_pass = 0
    ~ b19_lost_item = "Military Pass"
    ~ return 1
}
{ b19_has_map_palmyrion == 1:
    ~ b19_has_map_palmyrion = 0
    ~ b19_lost_item = "Map of Palmyrion"
    ~ return 1
}
{ b19_has_flask_of_aquas == 1:
    ~ b19_has_flask_of_aquas = 0
    ~ b19_lost_item = "Flask of Aquas"
    ~ return 1
}
{ b19_has_naphtha_bomb == 1:
    ~ b19_has_naphtha_bomb = 0
    ~ b19_lost_item = "Naphtha Bomb"
    ~ return 1
}
{ b19_has_platinum_ingot == 1:
    ~ b19_has_platinum_ingot = 0
    ~ b19_lost_item = "Platinum Ingot"
    ~ return 1
}
{ remove_one_pack_item() == 1:
    ~ b19_lost_item = "Backpack Item"
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ b19_lost_item = "Meal"
    ~ return 1
}
~ b19_lost_item = ""
~ return 0

=== b19_lose_n_pack_items(n) ===
// P2: lose up to n Backpack items, printing each loss loud. Caller tunnels
// in (`-> b19_lose_n_pack_items(n) ->`); returns when n lost or pool empty.
~ temp cntln = 0
~ temp gotln = 0
- (loop)
{ cntln >= n:
    ->->
}
~ gotln = b19_lose_one_pack_item()
{ gotln == 0:
    { cntln == 0:
        {""}**No Backpack items to lose.**
    }
    ->->
}
{""}**Lost {b19_lost_item} (Backpack).**
~ cntln = cntln + 1
-> loop

=== b19_lose_all_but_pack(keep) ===
// P2 parity helper (0 B19 callers; B16/B17 tunnel retained): lose
// Backpack items down to `keep` pack slots, printing each loss loud
// (exact kept list positions are inexpressible with unordered toggles,
// so the deterministic first-held pool is drained first and `keep`
// slots remain). Caller tunnels in.
~ temp cntlab = 0
~ temp gotlab = 0
- (loop)
{ pack_used() <= keep:
    { cntlab == 0:
        {""}**No Backpack items above the kept slots to lose.**
    }
    ->->
}
~ gotlab = b19_lose_one_pack_item()
{ gotlab == 0:
    ->->
}
{""}**Lost {b19_lost_item} (Backpack).**
~ cntlab = cntlab + 1
-> loop

=== b19_lose_one_weapon ===
// P2 parity helper (0 B19 callers; B16/B17 form retained): erase one
// hand weapon, deterministic precedence (no held-weapon state; Bow
// flag excluded as not a LIST weapon). B19 weapon losses are coded
// inline at sect154 (wielded-proxy destroyed weapon); 0 confiscations in B19.
{ weapons ? Broadsword:
    ~ weapons -= Broadsword
    {""}**Broadsword destroyed. Weapons: {weapons}.**
    ->->
}
{ weapons ? Warhammer:
    ~ weapons -= Warhammer
    {""}**Warhammer destroyed. Weapons: {weapons}.**
    ->->
}
{ weapons ? Axe:
    ~ weapons -= Axe
    {""}**Axe destroyed. Weapons: {weapons}.**
    ->->
}
{ weapons ? Sword:
    ~ weapons -= Sword
    {""}**Sword destroyed. Weapons: {weapons}.**
    ->->
}
{ weapons ? BoneSword:
    ~ weapons -= BoneSword
    {""}**BoneSword destroyed. Weapons: {weapons}.**
    ->->
}
{ weapons ? Spear:
    ~ weapons -= Spear
    {""}**Spear destroyed. Weapons: {weapons}.**
    ->->
}
{ weapons ? Mace:
    ~ weapons -= Mace
    {""}**Mace destroyed. Weapons: {weapons}.**
    ->->
}
{ weapons ? Quarterstaff:
    ~ weapons -= Quarterstaff
    {""}**Quarterstaff destroyed. Weapons: {weapons}.**
    ->->
}
{ weapons ? Dagger:
    ~ weapons -= Dagger
    {""}**Dagger destroyed. Weapons: {weapons}.**
    ->->
}
{""}**No weapon to lose.**
->->

=== function b19_clear_combat_flags() ===
~ clear_potion()
~ suppress_unarmed = 0
~ double_eloss = 0
~ b19_psi_immune = 0
~ b19_kai_immune = 0
~ b19_force_unarmed = 0
~ b19_unarmed_rounds = 0
~ b19_kai_surge = 0
~ b19_kai_bonus = 8
~ b19_psychic_double = 0
~ b19_guardian_double = 0
~ b19_kai_half = 0
~ b19_flat_lloss = 0
~ b19_ignore_rounds = 0
~ b19_somm_barred = 0
~ b19_twohand_gate = 0
~ b19_undead_double = 0
~ b19_spike_dagger = 0
~ b19_undead_foe = 0 // P2: Dessi foe flag cleared at exit
~ b19_kai_cost = 1
~ return 1


// ---------- P1: combat ----------

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// P1: cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b19_win_rounds = 0
    ~ b19_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b19_win_rounds = 0
{ b19_has_gm(KaiSurge) == 1:
    ~ b19_kai_surge = 1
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
{ b19_unarmed_rounds > 0:
    { round <= b19_unarmed_rounds:
        ~ b19_force_unarmed = 1
    - else:
        ~ b19_force_unarmed = 0
    }
}
~ cs_now = b19_effective_cs(immune_mb)
~ ratio = b19_effective_cs(immune_mb) - ecs
~ kai_now = b19_kai_active(immune_mb)
~ psi_now = b19_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b19_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b19_flat_lloss
}
{ b19_ignore_rounds > 0 and round <= b19_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b19_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b19_has_dessi == 1 and b19_undead_foe == 1 and b19_undead_double == 0 and double_eloss == 0 and b19_force_unarmed == 0 and b19_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B19 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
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
    ~ kai_loss = b19_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b19_has_gm(Deliverance) == 1 and b19_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b19_deliverance_used = 1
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
    ~ b19_win_rounds = round
    ~ b19_clear_combat_flags()
    ~ combat_result = "win"
    -> b19_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b19_win_rounds = round
    ~ b19_clear_combat_flags()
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
    ~ b19_win_rounds = round
    ~ b19_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: temp CS delta first N rounds ----------

=== combat_temp(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds) ===
{ lw_dead == 1:
    ~ b19_win_rounds = 0
    ~ b19_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b19_win_rounds = 0
{ b19_has_gm(KaiSurge) == 1:
    ~ b19_kai_surge = 1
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
{ b19_unarmed_rounds > 0:
    { round <= b19_unarmed_rounds:
        ~ b19_force_unarmed = 1
    - else:
        ~ b19_force_unarmed = 0
    }
}
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
{ round > temp_rounds:
    ~ eff_delta = 0
}
~ cs_now = b19_effective_cs(immune_mb) + eff_delta
~ ratio = b19_effective_cs(immune_mb) + eff_delta - ecs
~ kai_now = b19_kai_active(immune_mb)
~ psi_now = b19_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b19_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b19_flat_lloss
}
{ b19_ignore_rounds > 0 and round <= b19_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b19_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b19_has_dessi == 1 and b19_undead_foe == 1 and b19_undead_double == 0 and double_eloss == 0 and b19_force_unarmed == 0 and b19_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B19 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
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
    ~ kai_loss = b19_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b19_has_gm(Deliverance) == 1 and b19_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b19_deliverance_used = 1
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
    ~ b19_win_rounds = round
    ~ b19_clear_combat_flags()
    ~ combat_result = "win"
    -> b19_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b19_win_rounds = round
    ~ b19_clear_combat_flags()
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
    ~ b19_win_rounds = round
    ~ b19_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: win-branch (timed win by rounds; R1 callers sects217/241) ----------

=== combat_win_branch(name, ecs, eend, immune_mb, max_rounds, allow_evade, evade_rounds) ===
{ lw_dead == 1:
    ~ b19_win_rounds = 0
    ~ b19_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b19_win_rounds = 0
{ b19_has_gm(KaiSurge) == 1:
    ~ b19_kai_surge = 1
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
{ b19_unarmed_rounds > 0:
    { round <= b19_unarmed_rounds:
        ~ b19_force_unarmed = 1
    - else:
        ~ b19_force_unarmed = 0
    }
}
~ cs_now = b19_effective_cs(immune_mb)
~ ratio = b19_effective_cs(immune_mb) - ecs
~ kai_now = b19_kai_active(immune_mb)
~ psi_now = b19_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b19_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b19_flat_lloss
}
{ b19_ignore_rounds > 0 and round <= b19_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b19_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b19_has_dessi == 1 and b19_undead_foe == 1 and b19_undead_double == 0 and double_eloss == 0 and b19_force_unarmed == 0 and b19_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B19 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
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
    ~ kai_loss = b19_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b19_has_gm(Deliverance) == 1 and b19_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b19_deliverance_used = 1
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
    ~ b19_win_rounds = round
    ~ b19_clear_combat_flags()
    ~ combat_result = "win"
    -> b19_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b19_win_rounds = round
    ~ b19_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds and round < max_rounds:
    ~ auto = 0
}
{ auto == 1 and round >= max_rounds:
    {""}**Still fighting after {max_rounds} rounds.**
    ~ b19_win_rounds = round
    ~ b19_clear_combat_flags()
    ~ combat_result = "timeout"
    ->->
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds and round < max_rounds } [Evade!] **Evade!** ->
    ~ b19_win_rounds = round
    ~ b19_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ b19_win_rounds = round
        ~ b19_clear_combat_flags()
        ~ combat_result = "timeout"
        ->->
    }
    { round < max_rounds:
        -> loop
    }
+ { round < max_rounds } [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop


// ---------- P1: capped (timeout after max_rounds; loss totals recorded) ----------

=== combat_capped(name, ecs, eend, allow_evade, evade_rounds, immune_mb, max_rounds) ===
// P1 (Book 19): capped fight returning "timeout" after max_rounds (win_branch clone body,
// B1/B10 capped signature order). Loss totals for caller comparison: b19_capped_lw_loss
// accumulates raw round losses (CRT lloss when <999, plus Kai/Psi-surge costs; Deliverance
// heal excluded) and b19_capped_foe_loss = eend - foe_end is recorded at every exit.
// R1 callers sects75/116/340 (max_rounds=1): branch LW loss>foe loss else.
{ lw_dead == 1:
    ~ b19_win_rounds = 0
    ~ b19_capped_lw_loss = 0
    ~ b19_capped_foe_loss = 0
    ~ b19_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b19_win_rounds = 0
~ b19_capped_lw_loss = 0
~ b19_capped_foe_loss = 0
{ max_rounds < 1:
    ~ max_rounds = 1
}
{ b19_has_gm(KaiSurge) == 1:
    ~ b19_kai_surge = 1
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
{ b19_unarmed_rounds > 0:
    { round <= b19_unarmed_rounds:
        ~ b19_force_unarmed = 1
    - else:
        ~ b19_force_unarmed = 0
    }
}
~ cs_now = b19_effective_cs(immune_mb)
~ ratio = b19_effective_cs(immune_mb) - ecs
~ kai_now = b19_kai_active(immune_mb)
~ psi_now = b19_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b19_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b19_flat_lloss
}
{ b19_ignore_rounds > 0 and round <= b19_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b19_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b19_has_dessi == 1 and b19_undead_foe == 1 and b19_undead_double == 0 and double_eloss == 0 and b19_force_unarmed == 0 and b19_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B19 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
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
    ~ kai_loss = b19_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ lloss < 999:
    ~ b19_capped_lw_loss = b19_capped_lw_loss + lloss
}
{ kai_loss > 0:
    ~ b19_capped_lw_loss = b19_capped_lw_loss + kai_loss
}
{ psi_loss > 0:
    ~ b19_capped_lw_loss = b19_capped_lw_loss + psi_loss
}
{ b19_has_gm(Deliverance) == 1 and b19_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b19_deliverance_used = 1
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
    ~ b19_win_rounds = round
    ~ b19_capped_foe_loss = eend - foe_end
    ~ b19_clear_combat_flags()
    ~ combat_result = "win"
    -> b19_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b19_win_rounds = round
    ~ b19_capped_foe_loss = eend - foe_end
    ~ b19_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds and round < max_rounds:
    ~ auto = 0
}
{ auto == 1 and round >= max_rounds:
    {""}**Still fighting after {max_rounds} rounds.**
    ~ b19_win_rounds = round
    ~ b19_capped_foe_loss = eend - foe_end
    ~ b19_clear_combat_flags()
    ~ combat_result = "timeout"
    ->->
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds and round < max_rounds } [Evade!] **Evade!** ->
    ~ b19_win_rounds = round
    ~ b19_capped_foe_loss = eend - foe_end
    ~ b19_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ b19_win_rounds = round
        ~ b19_capped_foe_loss = eend - foe_end
        ~ b19_clear_combat_flags()
        ~ combat_result = "timeout"
        ->->
    }
    { round < max_rounds:
        -> loop
    }
+ { round < max_rounds } [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: threshold (forced stop at foe END <= threshold) ----------

=== combat_threshold(name, ecs, eend, allow_evade, evade_rounds, immune_mb, threshold) ===
// P1 parity: forced stop when foe END <= threshold (0 B19 callers;
// B14 elective threshold clone form retained).
{ lw_dead == 1:
    ~ b19_win_rounds = 0
    ~ b19_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b19_win_rounds = 0
{ b19_has_gm(KaiSurge) == 1:
    ~ b19_kai_surge = 1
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
{ b19_unarmed_rounds > 0:
    { round <= b19_unarmed_rounds:
        ~ b19_force_unarmed = 1
    - else:
        ~ b19_force_unarmed = 0
    }
}
~ cs_now = b19_effective_cs(immune_mb)
~ ratio = b19_effective_cs(immune_mb) - ecs
~ kai_now = b19_kai_active(immune_mb)
~ psi_now = b19_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b19_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b19_flat_lloss
}
{ b19_ignore_rounds > 0 and round <= b19_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b19_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b19_has_dessi == 1 and b19_undead_foe == 1 and b19_undead_double == 0 and double_eloss == 0 and b19_force_unarmed == 0 and b19_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B19 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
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
    ~ kai_loss = b19_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b19_has_gm(Deliverance) == 1 and b19_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b19_deliverance_used = 1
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
    ~ b19_win_rounds = round
    ~ b19_clear_combat_flags()
    ~ combat_result = "win"
    -> b19_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b19_win_rounds = round
    ~ b19_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
{ foe_end <= threshold and lw_dead == 0:
    {""}**{name} falters at {foe_end} END. You break off the fight.**
    ~ b19_win_rounds = round
    ~ b19_clear_combat_flags()
    ~ combat_result = "win"
    -> b19_offer_laumspur ->
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds:
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds } [Evade!] **Evade!** ->
    ~ b19_win_rounds = round
    ~ b19_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop


// ---------- P5: bespoke duel (sect304; threshold+temp clone, see combat_duel header) ----------
=== combat_duel(name, foe_end0, immune_mb, threshold) ===
// P5 bespoke duel (sect304 sole caller): foe END starts at foe_end0
// (caller passes current lw_end, minus 4 if Bronze Disc held, sect-side);
// duel ratio = effective CS - 4 - base lw_cs (the -4 ratio takes account
// of bonuses: they still apply via b19_effective_cs); forced stop when
// foe END <= threshold (10) -> combat_result "win" (caller -> sect151);
// foe_end <= 0 also "win" (unreachable ahead of the threshold exit in
// normal play); no evade (source states none). Clone of combat_threshold
// + combat_temp delta shape; LOUD judgment in decisions.log p5-duel.
// NOT a p.combat-census combat: sect304 has no COMBAT SKILL/ENDURANCE
// block in source, so the P1 32/32 census locks hold (name deliberately
// outside qa_config combat_call_re variants). R1: Laumspur offer
// tunnelled at all three win exits (clone parity; supersedes the
// P5 deliberate omission, see decisions r1-duel-laumspur).
{ lw_dead == 1:
    ~ b19_win_rounds = 0
    ~ b19_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b19_win_rounds = 0
{ b19_has_gm(KaiSurge) == 1:
    ~ b19_kai_surge = 1
}
~ temp foe_end = foe_end0
~ temp foe_cs = lw_cs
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
{ foe_end <= threshold and lw_dead == 0:
    {""}**{name} falters at {foe_end} END. You break off the fight.**
    ~ b19_win_rounds = 0
    ~ b19_clear_combat_flags()
    ~ combat_result = "win"
    -> b19_offer_laumspur ->
    ->->
}
- (loop)
~ round = round + 1
{ b19_unarmed_rounds > 0:
    { round <= b19_unarmed_rounds:
        ~ b19_force_unarmed = 1
    - else:
        ~ b19_force_unarmed = 0
    }
}
~ cs_now = b19_effective_cs(immune_mb) - 4
~ ratio = cs_now - foe_cs
~ kai_now = b19_kai_active(immune_mb)
~ psi_now = b19_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b19_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b19_flat_lloss
}
{ b19_ignore_rounds > 0 and round <= b19_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b19_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b19_has_dessi == 1 and b19_undead_foe == 1 and b19_undead_double == 0 and double_eloss == 0 and b19_force_unarmed == 0 and b19_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // R1: Dessi reader parity-dead in B19 (0 dessi/foe setters; clone guard kept: single-double + melee-held gate)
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
    ~ kai_loss = b19_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b19_has_gm(Deliverance) == 1 and b19_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b19_deliverance_used = 1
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
    {""}**R{round} {name} C{foe_cs} E{foe_end} vs you C{cs_now} E{lw_end} - {ratio}/{rnt}.**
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
    ~ b19_win_rounds = round
    ~ b19_clear_combat_flags()
    ~ combat_result = "win"
    -> b19_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b19_win_rounds = round
    ~ b19_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
{ foe_end <= threshold and lw_dead == 0:
    {""}**{name} falters at {foe_end} END. You break off the fight.**
    ~ b19_win_rounds = round
    ~ b19_clear_combat_flags()
    ~ combat_result = "win"
    -> b19_offer_laumspur ->
    ->->
}
{ auto == 1:
    -> loop
}
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop



// ---------- P3: character creation (New 4-of-12 GM + GWM 2-of-10 + kit 4-of-9, Veteran Grand Crown any-10 + GWM 8 + carry-over) ----------
// Source numbers (B19 frontmatter gamerulz/equipmnt/discplnz/levels/imprvdsc,
// re-verified Dec 10 at P3):
// New CS RNT+25 (25-34), END RNT+30 (30-39), Gold RNT+20 (20-29; pouch/cap
// only in B19 -- 0 Gold Crown transactions in-book); pick exactly 4 of 12
// Grand Master Disciplines (rank Kai Grand Defender); Grand Weaponmastery
// exactly 2 mastered weapons at Defender (+1 per completed GM-series book);
// kit exactly 4 of 9 + Map/Backpack free (Broadsword/Bow/Quiver-6-Arrows/
// Dagger/Sword/2-Meals/Rope/Laumspur-1-dose/Axe; Weapons cap 2, Backpack
// cap 10; B19 kit puts Broadsword in and Quarterstaff out, reverse of B18).
// Veteran (fixed-n=6 instantiation, NO completed-books stepper UI; B14-B18
// fixed-n precedent scaled): 6 completed GM-series books = Grand Crown,
// 10 disciplines; CS/END steppers 31-40/42-51 (= New base ranges plus
// 6 books x (+1 CS/+2 END) folded into bounds/inits/clamps); carried
// Gold stepper 0-50 + pouch roll RNT+20 once via b19_pouch_rolled capped
// 50; fresh pick ANY 10 of 12 GM (fixed count, player chooses which --
// B18 any-of-12 precedent scaled, frontmatter names no excluded pair) +
// GWM 8 of the same 10-weapon picker list (Quarterstaff remains a GWM
// mastery slot there; only the New kit pick swaps); all Kai/Magnakai
// retained x10; Weapons <=2 + Bow/Quiver6; Special carry-over Yes/No
// chain = gamerulz 10-name list (set re-verified in B19 gamerulz) +
// Platinum Amulet toggle (approved B19 deviation, P2 ruling: live item
// sects1/302, New heroes cannot start with it); Backpack chain =
// Rope/Laumspur-1-dose/Meals stepper only (equipmnt kit items; B19 has
// 0 Sabito/Oede/Matho hits or uses, so the clone offers for those and
// for Silver Seal (0 B19 hits/gains/gates) are removed at P3 -- their
// toggles stay parity-dead in rules, never set; see decisions.log
// wiz-carryover).
// Both paths: pack_cap=10 in b19_wiz_reset before any pack offer, retained
// populated, Deliverance/Kai-surge flags reset, b19_tagazin_margin reset to 0.
// B19 wizard clone-adapt (B16 final pattern, b19_ prefix): dispatcher choose_path,
// paged pickers (visible <=8), undo stacks (GM slot 10, GWM slot 8), steppers.
// Rank labels from levels frontmatter: New Kai Grand Defender (4),
// Veteran Grand Crown (10). Grand Crown tier: gate-unlock only
// (b19_is_grand_crown >=10; coded at P5 as choice gates x12 + sect276
// temp exception -- NO auto combat/stat term, e.g. no bare-handed +3,
// and no election UI; see decisions.log p5-grandcrown).

VAR b19_undo1 = ()
VAR b19_undo2 = ()
VAR b19_undo3 = ()
VAR b19_undo4 = ()
VAR b19_undo5 = ()
VAR b19_undo6 = ()
VAR b19_undo7 = ()
VAR b19_undo8 = () // P3(B19): GM undo stack slot 8 (Veteran pick 10 of 10)
VAR b19_undo9 = () // P3(B19): GM undo stack slot 9 (Veteran pick 10 of 10)
VAR b19_undo10 = () // P3(B19): GM undo stack slot 10 (Veteran pick 10 of 10)
VAR b19_gwm_undo1 = ()
VAR b19_gwm_undo2 = ()
VAR b19_gwm_undo3 = ()
VAR b19_gwm_undo4 = ()
VAR b19_gwm_undo5 = ()
VAR b19_gwm_undo6 = () // P3(B19): GWM undo stack slot 6 (Veteran pick 8 of 8)
VAR b19_gwm_undo7 = () // P3(B19): GWM undo stack slot 7 (Veteran pick 8 of 8)
VAR b19_gwm_undo8 = () // P3(B19): GWM undo stack slot 8 (Veteran pick 8 of 8)
VAR b19_pouch_rolled = 0 // P3: Veteran pouch RNT+20 roll-once flag (Back loops must not re-roll)

// P3: rank is discipline-count derived (levels/imprvdsc list; Defender 4,
// Guardian 5, Sun Knight 6, Sun Lord 7, Sun Thane 8, Grand Thane 9,
// Grand Crown 10). P1/P2
// helpers b19_gm_count/
// b19_is_guardian (count>=5)/b19_is_sun_knight (count>=6)/b19_is_sun_lord
// (count>=7)/b19_is_sun_thane (count>=8)/b19_is_grand_thane (count>=9)/
// b19_is_grand_crown (count>=10)
// cover rank use; no rank stepper.

// P3: Special Items held count (toolkit special LIST + per-book Special toggles incl inert Vet toggles).
=== function b19_special_count() ===
// P3: Special Items held count (toolkit special LIST + per-book Special toggles).
// Dessi Stone is a weapon modification (no slot) and the Silver Bow counts
// toward Weapons 2, so neither is counted here.
~ temp sc18 = LIST_COUNT(special)
{ special ? Map:
    ~ sc18 = sc18 - 1
}
// R1: the toolkit Map token sits in the special LIST but a Map is not a
// Special Item (equipmnt kit list; "Map/Backpack are not kit picks"), so
// it is excluded -- the count is display-only (cap 12 unenforced, series
// precedent), but it must not inflate every hero by one.
{ b19_has_quiver == 1:
    ~ sc18 = sc18 + 1
}
{ b19_has_onyx_key == 1:
    ~ sc18 = sc18 + 1
}
{ b19_has_green_gem == 1:
    ~ sc18 = sc18 + 1
}
{ b19_has_platinum_amulet == 1:
    ~ sc18 = sc18 + 1
}
{ b19_has_power_spike == 1:
    ~ sc18 = sc18 + 1
}
{ b19_has_korlinium == 1:
    ~ sc18 = sc18 + 1
}
{ b19_has_vashna == 1:
    ~ sc18 = sc18 + 1
}
{ b19_has_helshezag == 1:
    ~ sc18 = sc18 + 1
}
{ b19_has_silver_bracers == 1:
    ~ sc18 = sc18 + 1
}
{ b19_has_jewelled_mace == 1:
    ~ sc18 = sc18 + 1
}
{ b19_has_kagonite == 1:
    ~ sc18 = sc18 + 1
}
{ b19_has_sun_crystal == 1:
    ~ sc18 = sc18 + 1
}
{ b19_has_silver_seal == 1:
    ~ sc18 = sc18 + 1
}
{ b19_has_helmet == 1:
    ~ sc18 = sc18 + 1
}
{ b19_has_breastplate == 1:
    ~ sc18 = sc18 + 1
}
{ b19_has_iron_disc == 1:
    ~ sc18 = sc18 + 1
}
{ b19_has_bronze_disc == 1:
    ~ sc18 = sc18 + 1
}
{ b19_has_ruby_ring == 1:
    ~ sc18 = sc18 + 1
}
{ b19_has_gold_cup == 1:
    ~ sc18 = sc18 + 1
}
{ b19_has_black_clasp == 1:
    ~ sc18 = sc18 + 1
}
{ b19_has_wolfs_bane_amulet == 1:
    ~ sc18 = sc18 + 1
}
~ return sc18

// P3: Laumspur dose drink (+4 END after combat only; equipmnt item entry and
// rules summary both state the +4-after-combat dose effect, 1 dose; kit/Vet
// grant in the wizards below). Never pre-combat; caller win-gates (combat
// clones tunnel here on their win exits). Toolkit eat_laumspur (+3) NOT used.
=== function drink_b19_laumspur() ===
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

=== b19_offer_laumspur ===
// P3: post-combat offer (combat clones tunnel here on win, x9 calls: the
// 6 clone win exits incl. combat_capped + threshold break-off + 3 duel
// exits added at R1; instant at 0 doses or full END; loops).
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
    ~ drink_b19_laumspur()
    {""}**Drank Laumspur (+{lw_end - lb_before18} END). (END: {lw_end})**
    -> loop
+ [Keep Laumspur.] **Keep Laumspur.** ->
    ->->

// P3: gear reset (keeps stats/disciplines; New finish_kit + common reset share this).
=== function b19_reset_gear() ===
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
~ b19_has_bow = 0
~ b19_arrows = 0
~ b19_has_quiver = 0
~ b19_has_onyx_key = 0
~ b19_has_green_gem = 0
~ b19_has_platinum_amulet = 0
~ b19_has_power_spike = 0
~ b19_has_korlinium = 0
~ b19_has_dessi = 0
~ b19_has_vashna = 0
~ b19_has_helshezag = 0
~ b19_has_silver_bow = 0
~ b19_has_silver_bracers = 0
~ b19_has_jewelled_mace = 0
~ b19_has_kagonite = 0
~ b19_has_rope = 0
~ b19_has_sabito = 0
~ b19_has_stone_bowl = 0
~ b19_has_crystal_tiara = 0
~ b19_has_coil_rope = 0
~ b19_has_small_sack = 0
~ b19_has_spyglass = 0
~ b19_has_iron_key = 0
~ b19_has_talisman_of_ishir = 0
~ b19_has_matho_potion = 0
~ b19_has_oede = 0
~ b19_has_tinderbox = 0
~ b19_has_blanket = 0
~ b19_has_boar_whip = 0
~ b19_has_hammer = 0
~ b19_has_lantern = 0
~ b19_has_mirror = 0
~ b19_has_tobacco = 0
~ b19_has_military_pass = 0
~ b19_has_map_palmyrion = 0
~ b19_has_flask_of_aquas = 0
~ b19_has_sun_crystal = 0
~ b19_has_silver_seal = 0
~ b19_has_helmet = 0
~ b19_has_breastplate = 0
~ b19_has_naphtha_bomb = 0
~ b19_has_platinum_ingot = 0
~ b19_has_iron_disc = 0
~ b19_has_bronze_disc = 0
~ b19_has_ruby_ring = 0
~ b19_has_gold_cup = 0
~ b19_has_black_clasp = 0
~ b19_has_wolfs_bane_amulet = 0
~ b19_undead_foe = 0
~ b19_lost_item = ""
~ b19_last_starve = 3
~ return 1

// P3: common creation reset (both paths; caller then sets CS/END/Gold/mode).
=== function b19_wiz_reset() ===
~ pack_cap = 10
~ disciplines = ()
~ grand_master = ()
~ b19_gwm = ()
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
~ b19_undo1 = ()
~ b19_undo2 = ()
~ b19_undo3 = ()
~ b19_undo4 = ()
~ b19_undo5 = ()
~ b19_undo6 = ()
~ b19_undo7 = ()
~ b19_undo8 = ()
~ b19_undo9 = ()
~ b19_undo10 = ()
~ b19_gwm_undo1 = ()
~ b19_gwm_undo2 = ()
~ b19_gwm_undo3 = ()
~ b19_gwm_undo4 = ()
~ b19_gwm_undo5 = ()
~ b19_gwm_undo6 = ()
~ b19_gwm_undo7 = ()
~ b19_gwm_undo8 = ()
~ b19_pouch_rolled = 0
~ b19_psi_immune = 0
~ b19_kai_immune = 0
~ b19_force_unarmed = 0
~ b19_unarmed_rounds = 0
~ b19_win_rounds = 0
~ b19_kai_surge = 0
~ b19_kai_bonus = 8
~ b19_deliverance_used = 0
~ b19_psychic_double = 0
~ b19_guardian_double = 0
~ b19_kai_half = 0
~ b19_flat_lloss = 0
~ b19_somm_barred = 0
~ b19_twohand_gate = 0
~ b19_undead_double = 0
~ b19_undead_foe = 0
~ b19_spike_dagger = 0
~ b19_ignore_rounds = 0
~ b19_kai_cost = 1
~ b19_tagazin_margin = 0 // P3: clone VAR reset (0 B19 setters; clone parity)
~ b19_capped_lw_loss = 0 // R1: capped-loss accumulators reset (were entry-only)
~ b19_capped_foe_loss = 0 // R1: capped-loss accumulators reset (were entry-only)
~ b19_reset_gear()
~ return 1

// ---------- WIZ: picker helpers (B12 pattern: page param unused, undo is count-based) ----------

=== function b19_gm_can_undo(quota) ===
{ LIST_COUNT(grand_master) == 0:
    ~ return 0
}
{ LIST_COUNT(grand_master) >= quota:
    ~ return 0
}
~ return 1

=== b19_learn_gm(d) ===
~ temp n = LIST_COUNT(grand_master)
{ n == 0:
    ~ b19_undo1 = d
}
{ n == 1:
    ~ b19_undo2 = d
}
{ n == 2:
    ~ b19_undo3 = d
}
{ n == 3:
    ~ b19_undo4 = d
}
{ n == 4:
    ~ b19_undo5 = d
}
{ n == 5:
    ~ b19_undo6 = d
}
{ n == 6:
    ~ b19_undo7 = d
}
{ n == 7:
    ~ b19_undo8 = d
}
{ n == 8:
    ~ b19_undo9 = d
}
{ n == 9:
    ~ b19_undo10 = d
}
~ grand_master += d
->->

=== b19_undo_gm ===
// R1: lower branches also clear higher slots (GWM-undo parity; defensive).
~ temp n = LIST_COUNT(grand_master)
{ n == 10:
    ~ grand_master -= b19_undo10
    ~ b19_undo10 = ()
}
{ n == 9:
    ~ grand_master -= b19_undo9
    ~ b19_undo9 = ()
    ~ b19_undo10 = ()
}
{ n == 8:
    ~ grand_master -= b19_undo8
    ~ b19_undo8 = ()
    ~ b19_undo9 = ()
    ~ b19_undo10 = ()
}
{ n == 7:
    ~ grand_master -= b19_undo7
    ~ b19_undo7 = ()
    ~ b19_undo8 = ()
    ~ b19_undo9 = ()
    ~ b19_undo10 = ()
}
{ n == 6:
    ~ grand_master -= b19_undo6
    ~ b19_undo6 = ()
    ~ b19_undo7 = ()
    ~ b19_undo8 = ()
    ~ b19_undo9 = ()
    ~ b19_undo10 = ()
}
{ n == 5:
    ~ grand_master -= b19_undo5
    ~ b19_undo5 = ()
    ~ b19_undo6 = ()
    ~ b19_undo7 = ()
    ~ b19_undo8 = ()
    ~ b19_undo9 = ()
    ~ b19_undo10 = ()
}
{ n == 4:
    ~ grand_master -= b19_undo4
    ~ b19_undo4 = ()
    ~ b19_undo5 = ()
    ~ b19_undo6 = ()
    ~ b19_undo7 = ()
    ~ b19_undo8 = ()
    ~ b19_undo9 = ()
    ~ b19_undo10 = ()
}
{ n == 3:
    ~ grand_master -= b19_undo3
    ~ b19_undo3 = ()
    ~ b19_undo4 = ()
    ~ b19_undo5 = ()
    ~ b19_undo6 = ()
    ~ b19_undo7 = ()
    ~ b19_undo8 = ()
    ~ b19_undo9 = ()
    ~ b19_undo10 = ()
}
{ n == 2:
    ~ grand_master -= b19_undo2
    ~ b19_undo2 = ()
    ~ b19_undo3 = ()
    ~ b19_undo4 = ()
    ~ b19_undo5 = ()
    ~ b19_undo6 = ()
    ~ b19_undo7 = ()
    ~ b19_undo8 = ()
    ~ b19_undo9 = ()
    ~ b19_undo10 = ()
}
{ n == 1:
    ~ grand_master -= b19_undo1
    ~ b19_undo1 = ()
    ~ b19_undo2 = ()
    ~ b19_undo3 = ()
    ~ b19_undo4 = ()
    ~ b19_undo5 = ()
    ~ b19_undo6 = ()
    ~ b19_undo7 = ()
    ~ b19_undo8 = ()
    ~ b19_undo9 = ()
    ~ b19_undo10 = ()
}
->->

=== function b19_gwm_can_undo(quota) ===
{ LIST_COUNT(b19_gwm) == 0:
    ~ return 0
}
{ LIST_COUNT(b19_gwm) >= quota:
    ~ return 0
}
~ return 1

=== b19_gwm_learn(w) ===
~ temp n = LIST_COUNT(b19_gwm)
{ n == 0:
    ~ b19_gwm_undo1 = w
}
{ n == 1:
    ~ b19_gwm_undo2 = w
}
{ n == 2:
    ~ b19_gwm_undo3 = w
}
{ n == 3:
    ~ b19_gwm_undo4 = w
}
{ n == 4:
    ~ b19_gwm_undo5 = w
}
{ n == 5:
    ~ b19_gwm_undo6 = w
}
{ n == 6:
    ~ b19_gwm_undo7 = w
}
{ n == 7:
    ~ b19_gwm_undo8 = w
}
~ b19_gwm += w
->->

=== b19_gwm_undo ===
~ temp n = LIST_COUNT(b19_gwm)
{ n == 8:
    ~ b19_gwm -= b19_gwm_undo8
    ~ b19_gwm_undo8 = ()
}
{ n == 7:
    ~ b19_gwm -= b19_gwm_undo7
    ~ b19_gwm_undo7 = ()
    ~ b19_gwm_undo8 = ()
}
{ n == 6:
    ~ b19_gwm -= b19_gwm_undo6
    ~ b19_gwm_undo6 = ()
    ~ b19_gwm_undo7 = ()
    ~ b19_gwm_undo8 = ()
}
{ n == 5:
    ~ b19_gwm -= b19_gwm_undo5
    ~ b19_gwm_undo5 = ()
    ~ b19_gwm_undo6 = ()
    ~ b19_gwm_undo7 = ()
    ~ b19_gwm_undo8 = ()
}
{ n == 4:
    ~ b19_gwm -= b19_gwm_undo4
    ~ b19_gwm_undo4 = ()
    ~ b19_gwm_undo5 = ()
    ~ b19_gwm_undo6 = ()
    ~ b19_gwm_undo7 = ()
    ~ b19_gwm_undo8 = ()
}
{ n == 3:
    ~ b19_gwm -= b19_gwm_undo3
    ~ b19_gwm_undo3 = ()
    ~ b19_gwm_undo4 = ()
    ~ b19_gwm_undo5 = ()
    ~ b19_gwm_undo6 = ()
    ~ b19_gwm_undo7 = ()
    ~ b19_gwm_undo8 = ()
}
{ n == 2:
    ~ b19_gwm -= b19_gwm_undo2
    ~ b19_gwm_undo2 = ()
    ~ b19_gwm_undo3 = ()
    ~ b19_gwm_undo4 = ()
    ~ b19_gwm_undo5 = ()
    ~ b19_gwm_undo6 = ()
    ~ b19_gwm_undo7 = ()
    ~ b19_gwm_undo8 = ()
}
{ n == 1:
    ~ b19_gwm -= b19_gwm_undo1
    ~ b19_gwm_undo1 = ()
    ~ b19_gwm_undo2 = ()
    ~ b19_gwm_undo3 = ()
    ~ b19_gwm_undo4 = ()
    ~ b19_gwm_undo5 = ()
    ~ b19_gwm_undo6 = ()
    ~ b19_gwm_undo7 = ()
    ~ b19_gwm_undo8 = ()
}
->->

=== function b19_wiz_weapons_total() ===
// P3: wizard-local 2-slot count incl. Vet Silver Bow (formula identical to
// b19_weapons_total, synced at WIZ; kept for wizard call sites).
~ return LIST_COUNT(weapons) + b19_has_bow + b19_has_silver_bow

// Note: sole caller is the New kit Bow pick (Silver Bow always 0 there);
// bow_held/weapons_total count Silver Bow adventure-side too (WIZ sync).
=== function b19_can_take_bow() ===
{ b19_bow_held() == 1:
    ~ return 0
}
{ b19_wiz_weapons_total() >= 2:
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

// Veteran: CS/END steppers (31-40/42-51) + carried Gold 0-50 + pouch RNT+20 (once, cap 50)
// + fresh any 10 GM + GWM 8 (P3 Grand Crown) + Weapons <=2 + Bow/Quiver6 + Specials Yes/No
// (gamerulz-10 + Platinum approved toggle; Silver Seal offer removed, 0 B19 hits)
// + Rope/Laumspur/Meals (Sabito/Oede/Matho offers removed, 0 B19 hits).
=== veteran_character ===
~ b19_wiz_reset()
~ veteran_mode = 1
~ lw_cs = 31
~ lw_end_max = 42
~ lw_end = 42
~ gold = 0
~ temp page = 0
~ temp wm_page = 0
~ temp w_page = 0
-> vet_cs
- (vet_cs)
{""}**Veteran: set COMBAT SKILL {lw_cs} (31-40).**
+ [CS -5] **CS -5** ->
    ~ lw_cs = lw_cs - 5
    { lw_cs < 31:
        ~ lw_cs = 31
    }
    { lw_cs > 40:
        ~ lw_cs = 40
    }
    -> vet_cs
+ [CS -1] **CS -1** ->
    ~ lw_cs = lw_cs - 1
    { lw_cs < 31:
        ~ lw_cs = 31
    }
    { lw_cs > 40:
        ~ lw_cs = 40
    }
    -> vet_cs
+ [CS +1] **CS +1** ->
    ~ lw_cs = lw_cs + 1
    { lw_cs < 31:
        ~ lw_cs = 31
    }
    { lw_cs > 40:
        ~ lw_cs = 40
    }
    -> vet_cs
+ [CS +5] **CS +5** ->
    ~ lw_cs = lw_cs + 5
    { lw_cs < 31:
        ~ lw_cs = 31
    }
    { lw_cs > 40:
        ~ lw_cs = 40
    }
    -> vet_cs
+ [Keep CS] **Keep CS** -> vet_end
+ [Back to path] **Back to path** -> choose_path
- (vet_end)
{""}**Veteran: set ENDURANCE {lw_end_max} (42-51).**
+ [END -5] **END -5** ->
    ~ lw_end_max = lw_end_max - 5
    { lw_end_max < 42:
        ~ lw_end_max = 42
    }
    { lw_end_max > 51:
        ~ lw_end_max = 51
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END -1] **END -1** ->
    ~ lw_end_max = lw_end_max - 1
    { lw_end_max < 42:
        ~ lw_end_max = 42
    }
    { lw_end_max > 51:
        ~ lw_end_max = 51
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +1] **END +1** ->
    ~ lw_end_max = lw_end_max + 1
    { lw_end_max < 42:
        ~ lw_end_max = 42
    }
    { lw_end_max > 51:
        ~ lw_end_max = 51
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +5] **END +5** ->
    ~ lw_end_max = lw_end_max + 5
    { lw_end_max < 42:
        ~ lw_end_max = 42
    }
    { lw_end_max > 51:
        ~ lw_end_max = 51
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
{ b19_pouch_rolled == 0:
    ~ pouch = roll_rnt() + 20
    ~ add_gold(pouch)
    ~ b19_pouch_rolled = 1
    { gold - pouch_before18 > 0:
        {""}**Pouch +{gold - pouch_before18} Gold Crowns. Gold {gold}/50.**
    }
    { gold - pouch_before18 == 0:
        {""}**Pouch full. Gold {gold}/50.**
    }
}
-> vet_disc
- (vet_disc)
{ LIST_COUNT(grand_master) >= 10:
    -> vet_disc_review
}
// P3: clear stale GWM when Grand Weaponmastery absent (Back/Undo paths, B12 R1 pattern).
{ b19_has_gm(GrandWeaponmastery) == 0:
    ~ b19_gwm = ()
    ~ b19_gwm_undo1 = ()
    ~ b19_gwm_undo2 = ()
    ~ b19_gwm_undo3 = ()
    ~ b19_gwm_undo4 = ()
    ~ b19_gwm_undo5 = ()
    ~ b19_gwm_undo6 = ()
    ~ b19_gwm_undo7 = ()
    ~ b19_gwm_undo8 = ()
}
{""}**Veteran: choose 10 Grand Master Disciplines. ({10 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}. Rank Grand Crown.**
+ { page == 0 and not b19_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b19_learn_gm(GrandWeaponmastery) -> vet_disc
+ { page == 0 and not b19_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b19_learn_gm(AnimalMastery) -> vet_disc
+ { page == 0 and not b19_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b19_learn_gm(Deliverance) -> vet_disc
+ { page == 0 and not b19_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b19_learn_gm(Assimilance) -> vet_disc
+ { page == 1 and not b19_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b19_learn_gm(GrandHuntmastery) -> vet_disc
+ { page == 1 and not b19_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b19_learn_gm(GrandPathsmanship) -> vet_disc
+ { page == 1 and not b19_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b19_learn_gm(KaiSurge) -> vet_disc
+ { page == 1 and not b19_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b19_learn_gm(KaiScreen) -> vet_disc
+ { page == 2 and not b19_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b19_learn_gm(GrandNexus) -> vet_disc
+ { page == 2 and not b19_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b19_learn_gm(Telegnosis) -> vet_disc
+ { page == 2 and not b19_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b19_learn_gm(MagiMagic) -> vet_disc
+ { page == 2 and not b19_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b19_learn_gm(KaiAlchemy) -> vet_disc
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
+ { b19_gm_can_undo(10) == 1 } [Undo last] **Undo last** -> b19_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc_review)
{""}**Picked 10: {grand_master}. Rank Grand Crown.**
+ [Keep disciplines] **Keep disciplines** -> vet_gwm_check
+ [Undo last] **Undo last** -> b19_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_gwm_check)
{ b19_has_gm(GrandWeaponmastery):
    -> vet_gwm_pick
- else:
    ~ b19_gwm = ()
    ~ b19_gwm_undo1 = ()
    ~ b19_gwm_undo2 = ()
    ~ b19_gwm_undo3 = ()
    ~ b19_gwm_undo4 = ()
    ~ b19_gwm_undo5 = ()
    ~ b19_gwm_undo6 = ()
    ~ b19_gwm_undo7 = ()
    ~ b19_gwm_undo8 = ()
    -> vet_weapons
}
- (vet_gwm_pick)
{ LIST_COUNT(b19_gwm) >= 8:
    -> vet_gwm_review
}
{""}**Grand Weaponmastery: choose 8 weapons. ({8 - LIST_COUNT(b19_gwm)} left.) Picked: {b19_gwm}.**
+ { wm_page == 0 and not (b19_gwm ? GWM_Axe) } [Axe] **Axe** -> b19_gwm_learn(GWM_Axe) -> vet_gwm_pick
+ { wm_page == 0 and not (b19_gwm ? GWM_Sword) } [Sword] **Sword** -> b19_gwm_learn(GWM_Sword) -> vet_gwm_pick
+ { wm_page == 0 and not (b19_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b19_gwm_learn(GWM_ShortSword) -> vet_gwm_pick
+ { wm_page == 0 and not (b19_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b19_gwm_learn(GWM_Dagger) -> vet_gwm_pick
+ { wm_page == 0 and not (b19_gwm ? GWM_Mace) } [Mace] **Mace** -> b19_gwm_learn(GWM_Mace) -> vet_gwm_pick
+ { wm_page == 1 and not (b19_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b19_gwm_learn(GWM_Quarterstaff) -> vet_gwm_pick
+ { wm_page == 1 and not (b19_gwm ? GWM_Spear) } [Spear] **Spear** -> b19_gwm_learn(GWM_Spear) -> vet_gwm_pick
+ { wm_page == 1 and not (b19_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b19_gwm_learn(GWM_Warhammer) -> vet_gwm_pick
+ { wm_page == 1 and not (b19_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b19_gwm_learn(GWM_Broadsword) -> vet_gwm_pick
+ { wm_page == 1 and not (b19_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b19_gwm_learn(GWM_Bow) -> vet_gwm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_gwm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_gwm_pick
+ { b19_gwm_can_undo(8) == 1 } [Undo last] **Undo last** -> b19_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_gwm_review)
{""}**Grand Weaponmastery 8: {b19_gwm}.**
+ [Keep weapons] **Keep weapons** -> vet_weapons
+ [Undo last] **Undo last** -> b19_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_weapons)
{""}**Veteran: carry up to 2 Weapons (Bow and Silver Bow count). ({weapons} Bow {b19_has_bow} Silver Bow {b19_has_silver_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b19_wiz_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b19_wiz_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b19_wiz_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b19_wiz_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b19_wiz_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b19_wiz_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b19_wiz_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b19_wiz_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b19_wiz_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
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
~ temp wiz_weap_bow = b19_wiz_weapons_total()
{""}**Veteran: carry Bow? (counts to 2 Weapon slots, used {wiz_weap_bow}/2.)**
+ { b19_has_bow == 1 or b19_wiz_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b19_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b19_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
{""}**Veteran: carry Quiver (6 Arrows, Special slung)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b19_has_quiver = 1
    ~ b19_arrows = 6
    -> vet_sp_somm
+ [No Quiver] **No Quiver** ->
    ~ b19_has_quiver = 0
    ~ b19_arrows = 0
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
    ~ b19_has_vashna = 1
    -> vet_sp_bracers
+ [No Dagger of Vashna] **No Dagger of Vashna** ->
    ~ b19_has_vashna = 0
    -> vet_sp_bracers
+ [Back] **Back** -> vet_sp_crystal
- (vet_sp_bracers)
{""}**Veteran: carry Silver Bracers? (Special)**
+ [Yes Silver Bracers] **Yes Silver Bracers** ->
    ~ b19_has_silver_bracers = 1
    -> vet_sp_jewelmace
+ [No Silver Bracers] **No Silver Bracers** ->
    ~ b19_has_silver_bracers = 0
    -> vet_sp_jewelmace
+ [Back] **Back** -> vet_sp_vashna
- (vet_sp_jewelmace)
{""}**Veteran: carry Jewelled Mace? (Special)**
+ [Yes Jewelled Mace] **Yes Jewelled Mace** ->
    ~ b19_has_jewelled_mace = 1
    -> vet_sp_silverbow
+ [No Jewelled Mace] **No Jewelled Mace** ->
    ~ b19_has_jewelled_mace = 0
    -> vet_sp_silverbow
+ [Back] **Back** -> vet_sp_bracers
- (vet_sp_silverbow)
~ temp wiz_weap_silver = b19_wiz_weapons_total()
{""}**Veteran: carry Silver Bow of Duadon? (counts to 2 Weapon slots, used {wiz_weap_silver}/2.)**
+ { b19_wiz_weapons_total() < 2 or b19_has_silver_bow == 1 } [Yes Silver Bow] **Yes Silver Bow** ->
    ~ b19_has_silver_bow = 1
    -> vet_sp_helshezag
+ [No Silver Bow] **No Silver Bow** ->
    ~ b19_has_silver_bow = 0
    -> vet_sp_helshezag
+ [Back] **Back** -> vet_sp_jewelmace
- (vet_sp_helshezag)
{""}**Veteran: carry Helshezag? (Special)**
+ [Yes Helshezag] **Yes Helshezag** ->
    ~ b19_has_helshezag = 1
    -> vet_sp_kagonite
+ [No Helshezag] **No Helshezag** ->
    ~ b19_has_helshezag = 0
    -> vet_sp_kagonite
+ [Back] **Back** -> vet_sp_silverbow
- (vet_sp_kagonite)
{""}**Veteran: carry Kagonite Chainmail? (Special)**
+ [Yes Kagonite Chainmail] **Yes Kagonite Chainmail** ->
    ~ b19_has_kagonite = 1
    -> vet_sp_korlinium
+ [No Kagonite Chainmail] **No Kagonite Chainmail** ->
    ~ b19_has_kagonite = 0
    -> vet_sp_korlinium
+ [Back] **Back** -> vet_sp_helshezag
- (vet_sp_korlinium)
{""}**Veteran: carry Korlinium Scabbard? (Special)**
+ [Yes Korlinium Scabbard] **Yes Korlinium Scabbard** ->
    ~ b19_has_korlinium = 1
    -> vet_sp_platinum
+ [No Korlinium Scabbard] **No Korlinium Scabbard** ->
    ~ b19_has_korlinium = 0
    -> vet_sp_platinum
+ [Back] **Back** -> vet_sp_kagonite
- (vet_sp_platinum)
{""}**Veteran: carry Platinum Amulet? (Special)**
+ [Yes Platinum Amulet] **Yes Platinum Amulet** ->
    ~ b19_has_platinum_amulet = 1
    -> vet_pack_rope
+ [No Platinum Amulet] **No Platinum Amulet** ->
    ~ b19_has_platinum_amulet = 0
    -> vet_pack_rope
+ [Back] **Back** -> vet_sp_korlinium
- (vet_pack_rope)
~ temp pack_now_rope = pack_used()
{""}**Veteran: carry Rope? (Backpack, Pack {pack_now_rope}/10)**
+ { has_backpack == 1 and (b19_has_rope == 1 or pack_used() + 1 <= pack_cap) } [Yes Rope] **Yes Rope** ->
    ~ b19_has_rope = 1
    -> vet_pack_laumspur
+ [No Rope] **No Rope** ->
    ~ b19_has_rope = 0
    -> vet_pack_laumspur
+ [Back] **Back** -> vet_sp_platinum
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
{ b19_bow_held() == 1 and b19_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - take a Quiver in the Armoury or find one later in the adventure.**
}
~ temp pack_now_review = pack_used()
{""}**Veteran hero ready. Grand Master: {grand_master}. GWM {b19_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}, Weapons {weapons}. Bow {b19_has_bow}. Silver Bow {b19_has_silver_bow}. Arrows {b19_arrows}. Meals {meals}, Pack {pack_now_review}/10, Special {special} (count {b19_special_count()} incl. toggles). Rank Grand Crown.**
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ lw_end = lw_end_max
~ special += Map
~ temp pack_now_finish = pack_used()
{""}**Meals {meals}, Pack {pack_now_finish}/10, Special {special} (count {b19_special_count()} incl. toggles), Weapons {weapons}, Bow {b19_has_bow}, Silver Bow {b19_has_silver_bow}, Arrows {b19_arrows}. Laumspur doses {laumspur}.**
{""}**Grand Master: {grand_master}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}. Rank Grand Crown.**
->->

// New: RNT CS 25+/END 30+/Gold 20+ (reroll at stats) + pick 4 GM + GWM 2 + kit exactly 4-of-9 + Map.
=== new_character_new ===
~ b19_wiz_reset()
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
{ b19_has_gm(GrandWeaponmastery) == 0:
    ~ b19_gwm = ()
    ~ b19_gwm_undo1 = ()
    ~ b19_gwm_undo2 = ()
    ~ b19_gwm_undo3 = ()
    ~ b19_gwm_undo4 = ()
    ~ b19_gwm_undo5 = ()
    ~ b19_gwm_undo6 = ()
    ~ b19_gwm_undo7 = ()
    ~ b19_gwm_undo8 = ()
}
{""}**Choose 4 Grand Master Disciplines. ({4 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}.**
+ { page == 0 and not b19_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b19_learn_gm(GrandWeaponmastery) -> pick
+ { page == 0 and not b19_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b19_learn_gm(AnimalMastery) -> pick
+ { page == 0 and not b19_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b19_learn_gm(Deliverance) -> pick
+ { page == 0 and not b19_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b19_learn_gm(Assimilance) -> pick
+ { page == 1 and not b19_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b19_learn_gm(GrandHuntmastery) -> pick
+ { page == 1 and not b19_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b19_learn_gm(GrandPathsmanship) -> pick
+ { page == 1 and not b19_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b19_learn_gm(KaiSurge) -> pick
+ { page == 1 and not b19_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b19_learn_gm(KaiScreen) -> pick
+ { page == 2 and not b19_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b19_learn_gm(GrandNexus) -> pick
+ { page == 2 and not b19_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b19_learn_gm(Telegnosis) -> pick
+ { page == 2 and not b19_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b19_learn_gm(MagiMagic) -> pick
+ { page == 2 and not b19_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b19_learn_gm(KaiAlchemy) -> pick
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
+ { b19_gm_can_undo(4) == 1 } [Undo last] **Undo last** -> b19_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (review)
{""}**Picked 4: {grand_master}. Rank Kai Grand Defender.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b19_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b19_has_gm(GrandWeaponmastery):
    -> wm_pick
- else:
    ~ b19_gwm = ()
    ~ b19_gwm_undo1 = ()
    ~ b19_gwm_undo2 = ()
    ~ b19_gwm_undo3 = ()
    ~ b19_gwm_undo4 = ()
    ~ b19_gwm_undo5 = ()
    ~ b19_gwm_undo6 = ()
    ~ b19_gwm_undo7 = ()
    ~ b19_gwm_undo8 = ()
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b19_gwm) >= 2:
    -> wm_review
}
{""}**Grand Weaponmastery: choose 2 weapons. ({2 - LIST_COUNT(b19_gwm)} left.) Picked: {b19_gwm}.**
+ { wm_page == 0 and not (b19_gwm ? GWM_Axe) } [Axe] **Axe** -> b19_gwm_learn(GWM_Axe) -> wm_pick
+ { wm_page == 0 and not (b19_gwm ? GWM_Sword) } [Sword] **Sword** -> b19_gwm_learn(GWM_Sword) -> wm_pick
+ { wm_page == 0 and not (b19_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b19_gwm_learn(GWM_ShortSword) -> wm_pick
+ { wm_page == 0 and not (b19_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b19_gwm_learn(GWM_Dagger) -> wm_pick
+ { wm_page == 0 and not (b19_gwm ? GWM_Mace) } [Mace] **Mace** -> b19_gwm_learn(GWM_Mace) -> wm_pick
+ { wm_page == 1 and not (b19_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b19_gwm_learn(GWM_Quarterstaff) -> wm_pick
+ { wm_page == 1 and not (b19_gwm ? GWM_Spear) } [Spear] **Spear** -> b19_gwm_learn(GWM_Spear) -> wm_pick
+ { wm_page == 1 and not (b19_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b19_gwm_learn(GWM_Warhammer) -> wm_pick
+ { wm_page == 1 and not (b19_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b19_gwm_learn(GWM_Broadsword) -> wm_pick
+ { wm_page == 1 and not (b19_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b19_gwm_learn(GWM_Bow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ { b19_gwm_can_undo(2) == 1 } [Undo last] **Undo last** -> b19_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Grand Weaponmastery 2: {b19_gwm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b19_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b19_reset_gear()
~ kit_picks = 0
~ kit_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 4:
    -> armoury_done
}
~ temp pack_now_arm = pack_used()
~ temp spec_now_arm = b19_special_count()
{""}**Outfitting: choose exactly 4 of 9 ({4 - kit_picks} left). Weapons {weapons}. Bow {b19_has_bow}. Arrows {b19_arrows}. Meals {meals}. Pack {pack_now_arm}/10. Special {special} (count {spec_now_arm} incl. toggles). Map/Backpack are not kit picks.**
+ { kit_page == 0 and not (weapons ? Broadsword) and b19_wiz_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b19_can_take_bow() == 1 } [Bow] **Bow** ->
    ~ b19_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b19_has_quiver == 0 } [Quiver (6 Arrows)] **Quiver (6 Arrows)** ->
    ~ b19_has_quiver = 1
    ~ b19_arrows = 6
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Dagger) and b19_wiz_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Sword) and b19_wiz_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and meals == 0 and pack_used() + 2 <= pack_cap } [2 Meals] **2 Meals** ->
    ~ add_meals(2)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b19_has_rope == 0 and pack_used() + 1 <= pack_cap } [Rope] **Rope** ->
    ~ b19_has_rope = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and laumspur == 0 and pack ? Herbs == 0 and pack_used() + 1 <= pack_cap } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->
    ~ add_laumspur(1)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Axe) and b19_wiz_weapons_total() < 2 } [Axe] **Axe** ->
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
{ b19_bow_held() == 1 and b19_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - take a Quiver in the Armoury or find one later in the adventure.**
}
{""}**Outfitting done. You keep a Backpack and a Map. Rank Kai Grand Defender.**
~ temp pack_now_new = pack_used()
{""}**Meals {meals}, Pack {pack_now_new}/10, Special {special} (count {b19_special_count()} incl. toggles), Weapons {weapons}, Bow {b19_has_bow}, Silver Bow {b19_has_silver_bow}, Arrows {b19_arrows}.**
{""}**Grand Master: {grand_master}. GWM {b19_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}, Rank Kai Grand Defender.**
+ [Keep hero] **Keep hero** ->->
+ [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new
