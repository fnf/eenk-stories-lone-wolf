// rules.ink - Book 17 per-book extensions + character-creation wizard(s).
// Supplements engine/toolkit.ink (core XOR per-book: no duplicate definitions).
// Committable: original engine code, no Project Aon prose.
// P0: header scaffold (GrandMaster LIST 12 + Retained LIST + b17_has_gm/
// b17_has_retained + Guardian helper + pack_used/add_pack single-slot via
// pack_cap + auto-win combat stub + trivial new_character setting
// pack_cap=10). B16 P0 precedent, renamed b16_->b17_.
// P1: real combat (B16-pattern clones: combat/temp/win_branch(evade ext)/
// threshold(forced-stop ext) + b17_effective_cs with Grand Weaponmastery +5
// replacing retained +3, retained Psi-surge/Mindblast, GM Kai-surge toggle
// +8/-1 exclusive, GM Deliverance +20 at END<=8 once-per-book) + GM/retained
// state + GWM slots + minimal Bow helpers + Sun Knight (>=6) / Sun Lord (>=7)
// / Sun Thane (>=8) helpers + psychic double/halve/immune + flat/ignore-rounds
// flags + B17 sect-local flags (Sommerswerd-barred sects23/50/239/242/275,
// two-handed gate sects67/137, undead double sect214, Kai-surge cost-2 sect96,
// Tagazin margin sects123->45). No capped/surprise/rnt_trap clones (0 B17 sects).
// P2: gates/takes/meals/gold/nav (B16 P2 pattern): multi-slot pack_used +
// per-book Backpack/Special toggles + weapon/bow offers (0 weapon/bow take
// sects in the B17 census; helpers parity) + basic b17_require_meal
// (GH-exempt; only sects270/298/314 are forced meals in B17) +
// b17_pay_gold + pack-loss helpers + Dessi Stone toggle with undead-foe
// combat reader (sect220).
// P3: wizards + meal-heal upgrades (B16 P3/WIZ pattern): New 4-of-12 + kit
// 4-of-9 (Broadsword replaces Quarterstaff) + Veteran fixed-8 Sun Thane
// (CS 29-38 / END 38-47 steppers, GWM 6, carry-over chain incl. Sabito
// Vet-only) + Laumspur +4 drink/offer at combat win exits + hunt-first
// loud meal prints sects270/298/314 + actual-delta restores sects16/155
// (via enrich_p3) + b17_tagazin_margin reset in b17_wiz_reset. Sun Thane
// tier entry-gates are P5 (helpers only at P3; no attack hooks coded).
// P5: formal discipline-gate audit (B16 P10 pattern, via enrich_p5):
// visibility-only gates on the remaining open discipline/rank/Sun Thane/
// Sommerswerd/item choice legs (open fallbacks kept; danger leg sect90
// held ungated-coded, sect64 Somm-gated at R1 -> sole danger {90:215});
// history legs sects22/149/150/160/349 + retained mind legs
// sects174/222/258/262/306 ruled open (no completed-books state;
// retained set is all-10 auto-granted); sect155 Kai Exorcism stays
// unconditional in-sect (sole entry is the gated sect332 leg); two-handed
// + Sommerswerd-bar bonus forms rewritten at R1 (qualified normal incl
// two-handed / unqualified 1H-only; Somm terms suppressed while barred).

// P0: Grand Master disciplines (12; the grand_master LIST is the 12 discipline
// booleans, all default absent; populated by the wizard phase (P3). All
// Kai+Magnakai retained in the Retained list below, populated by default;
// toolkit disciplines stays ()).
LIST GrandMaster = GrandWeaponmastery, AnimalMastery, Deliverance, Assimilance, GrandHuntmastery, GrandPathsmanship, KaiSurge, KaiScreen, GrandNexus, Telegnosis, MagiMagic, KaiAlchemy
VAR grand_master = ()

=== function b17_has_gm(d) ===
~ return grand_master ? d

// Guardian rank helper (5+ GM disciplines). B17 ranks: Defender=4 (New start),
// Guardian=5, Sun Knight=6, Sun Lord=7, Sun Thane=8 (Veteran start; fixed-8
// instantiation ruled at P3, see decisions.log wiz-vet).
=== function b17_gm_count() ===
~ return LIST_COUNT(grand_master)

=== function b17_is_guardian() ===
{ LIST_COUNT(grand_master) >= 5:
    ~ return 1
}
~ return 0

// Sun Knight rank helper (6+ GM disciplines; P1 uses: two-handed gate
// sects67/137 + RNT sect19 rank-above-Sun-Knight formula).
=== function b17_is_sun_knight() ===
{ LIST_COUNT(grand_master) >= 6:
    ~ return 1
}
~ return 0

// Sun Lord rank helper (7+ GM disciplines; P1 uses: temp-CS Sun Lord exemption
// sects67/137). R1: improved-tier attack mechanics stay no-hook (P5 final:
// tier coded ONLY as entry gates; Sun Lord helper comment aligned to P5).
=== function b17_is_sun_lord() ===
{ LIST_COUNT(grand_master) >= 7:
    ~ return 1
}
~ return 0

// Sun Thane rank helper (8+ GM disciplines; Veteran n=4 start). P3: wizard
// Vet path always tier-true (8 picked), New never (4). P5 final: the tier
// is coded ONLY as entry gates on its invocation legs (sects136/161/196/
// 253/300/332, sole inbounds to sects273/133/29/312/223/155); no in-sect
// election hooks (Slow Fall 3 ft/sec, Breathe Water 10 min recorded in
// decisions.log, 0 sect mechanics; command-sleep/electr./water-temp/
// Mindfort/Kai-blast invocations 0 or entry-gated narrative only).
=== function b17_is_sun_thane() ===
{ LIST_COUNT(grand_master) >= 8:
    ~ return 1
}
~ return 0


// Retained Kai/Magnakai disciplines (all auto-proficient for a Grand Master;
// B16 pattern).
LIST Retained = RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination
VAR retained = (RetWeaponmastery, RetAnimalControl, RetCuring, RetInvisibility, RetHuntmastery, RetPathsmanship, RetPsiSurge, RetPsiScreen, RetNexus, RetDivination)

=== function b17_has_retained(d) ===
~ return retained ? d

// P2: multi-slot count (pack LIST + meals + P2 Backpack VAR toggles below,
// 1 slot each). Toolkit calls pack_used/add_pack; cap via pack_cap (=10).
=== function pack_used() ===
~ return LIST_COUNT(pack) + meals + b17_has_rope + b17_has_sabito + b17_has_stone_bowl + b17_has_crystal_tiara + b17_has_coil_rope + b17_has_small_sack + b17_has_spyglass + b17_has_iron_key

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

// ---------- P1: combat machinery (B16 clone, renamed b17_; see decisions.log p1-*) ----------

// P1: Grand Weaponmastery mastered-weapon slots (populated by the wizard phase at P3; default none).
// 10 slots; Short Sword maps to Sword at match time (no ShortSword weapon in the toolkit Armory).
LIST B17GWM = GWM_Axe, GWM_Sword, GWM_ShortSword, GWM_Dagger, GWM_Mace, GWM_Quarterstaff, GWM_Spear, GWM_Warhammer, GWM_Broadsword, GWM_Bow
VAR b17_gwm = ()

// P1: state (combat flags + GM hooks + Bow/ammo wiring; spends coded at P4 entry erases).
VAR b17_psi_immune = 0 // P1: Psi-surge ineffective this combat (set by enrich; cleared at exit)
VAR b17_kai_immune = 0 // P1: all psychic attack ineffective this combat (set by enrich; cleared at exit)
VAR b17_force_unarmed = 0
VAR b17_unarmed_rounds = 0 // P1: forced-unarmed rounds at combat start (99 at sects243/336; clone parity)
VAR b17_win_rounds = 0
VAR b17_kai_surge = 0 // P1: Kai-surge toggle (auto-enabled at combat entry if KaiSurge held; cleared at exit)
VAR b17_kai_bonus = 8 // P1: Kai-surge CS bonus (constant 8 in B17, 0 sect setters; reset to 8 at combat exit)
VAR b17_deliverance_used = 0 // P1: Deliverance once-per-book flag (source once/20-days simplified; no day counter exists)
VAR b17_has_bow = 0 // P1: Bow-held flag (set by P2 offers + WIZ wizards; via b17_bow_held)
VAR b17_arrows = 0 // P1: arrow count (cap 6 via Quiver takes/wizards; spends at P4 entry erases)
VAR b17_psychic_double = 0 // P1: double all psychic CS bonuses this combat (setters sects31/279; cleared at exit)
VAR b17_guardian_double = 0 // P1 parity: double psychic bonuses only if Guardian+KaiSurge (0 B17 setters; reader only, cleared at exit)
VAR b17_kai_half = 0 // P1 parity: psychic CS bonus halved this combat (0 B17 setters; reader only, cleared at exit)
VAR b17_flat_lloss = 0 // P1 parity: flat END loss every round added to CRT loss (0 B17 setters; readers in combat/temp/win_branch/threshold, cleared at exit)
VAR b17_somm_barred = 0 // P1: Sommerswerd bonus suppressed this combat (sects23/50/239/242 footnote Banedon clause + sect275 maintext hard bar; set by enrich; cleared at exit) // P5 review held: fn-clause census 23/50/239/242 + sect275 exact, no other barred sects; possession-proxy win branches held
VAR b17_twohand_gate = 0 // P1: two-handed weapons barred unless GWM+SunKnight+ (sects67/137; set by enrich; cleared at exit)
VAR b17_undead_double = 0 // P1: inflicted enemy END loss doubled unconditionally this combat (sect214 fn13 Deathlord-undead; set by enrich; cleared at exit)
VAR b17_spike_dagger = 0 // R1: Power Spike counts as Dagger this combat (sect77 source sentence; set by enrich iff Spike held; cleared at exit)
VAR b17_ignore_rounds = 0 // P1: ignore all player END loss (+surge costs) in first N rounds (sects110/167 first two rounds; set by enrich; cleared at exit)
VAR b17_kai_cost = 1 // P1: Kai-surge END cost per round this combat (sect96 weakened-state cost 2; set by enrich; reset to 1 at exit)
VAR b17_tagazin_margin = 0 // P1: margin number noted at sect123 (doubled pick, 2-18) applied to Tagazin END at sect45; P3: reset to 0 in b17_wiz_reset both paths

// MagicSpear terms in b17_wm_has_melee/b17_gwm_has_melee are parity-dead
// in B17 (0 grants book-wide; held Spear falls through to weapons ? Spear).
=== function b17_wm_has_melee() ===
{ LIST_COUNT(weapons) > 0:
    ~ return 1
}
{ b17_spike_dagger == 1:
    ~ return 1
}
{ has_sommerswerd() == 1 and b17_somm_barred == 0:
    ~ return 1
}
{ special ? MagicSpear:
    ~ return 1
}
~ return 0

=== function b17_gwm_has_melee() ===
{ weapons ? Axe and b17_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b17_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b17_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b17_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b17_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b17_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b17_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Quarterstaff and b17_gwm ? GWM_Quarterstaff:
    ~ return 1
}
{ weapons ? Spear and b17_gwm ? GWM_Spear:
    ~ return 1
}
{ weapons ? Warhammer and b17_gwm ? GWM_Warhammer:
    ~ return 1
}
{ weapons ? Broadsword and b17_gwm ? GWM_Broadsword:
    ~ return 1
}
{ b17_spike_dagger == 1 and b17_gwm ? GWM_Dagger:
    ~ return 1
}
{ has_sommerswerd() == 1 and b17_somm_barred == 0 and b17_gwm ? GWM_Sword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b17_somm_barred == 0 and b17_gwm ? GWM_ShortSword:
    ~ return 1
}
{ special ? MagicSpear and b17_gwm ? GWM_Spear:
    ~ return 1
}
~ return 0

=== function b17_has_1h() ===
// P1: possession proxy for a usable one-handed melee weapon (no wielded-weapon
// state exists in B17 rules/toolkit; B16 sect236 proxy precedent): any 1H weapon
// in the weapons LIST, the Sommerswerd, or a MagicSpear counts. Broadsword /
// Quarterstaff / Spear are the two-handed weapons named at sects67/137.
// P5 final (token audit): 1H tokens = Armory minus Broadsword/Quarterstaff/
// Spear plus Somm/MagicSpear (MagicSpear 0 grants in B17, parity term);
// Broadsword is the P3 kit 2H weapon, GWM_Broadsword slot held. Kept.
// R3: Somm term barred-guarded + spike_dagger term (latent parity with
// b17_wm_has_melee/b17_gwm_has_melee; setter sets disjoint today).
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
{ b17_spike_dagger == 1:
    ~ return 1
}
{ has_sommerswerd() == 1 and b17_somm_barred == 0:
    ~ return 1
}
{ special ? MagicSpear:
    ~ return 1
}
~ return 0

=== function b17_gwm_has_1h() ===
// R1: GWM mastered one-handed melee held (sects67/137 unqualified leg may
// only use a one-handed weapon): b17_gwm_has_melee tokens restricted to
// 1H weapons + Somm-as-Sword (suppressed while Somm-barred) + MagicSpear.
// R3: spike_dagger-as-Dagger term added (parity; disjoint today).
{ weapons ? Axe and b17_gwm ? GWM_Axe:
    ~ return 1
}
{ weapons ? Sword and b17_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? Sword and b17_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? BoneSword and b17_gwm ? GWM_Sword:
    ~ return 1
}
{ weapons ? BoneSword and b17_gwm ? GWM_ShortSword:
    ~ return 1
}
{ weapons ? Dagger and b17_gwm ? GWM_Dagger:
    ~ return 1
}
{ weapons ? Mace and b17_gwm ? GWM_Mace:
    ~ return 1
}
{ weapons ? Warhammer and b17_gwm ? GWM_Warhammer:
    ~ return 1
}
{ b17_spike_dagger == 1 and b17_gwm ? GWM_Dagger:
    ~ return 1
}
{ has_sommerswerd() == 1 and b17_somm_barred == 0 and b17_gwm ? GWM_Sword:
    ~ return 1
}
{ has_sommerswerd() == 1 and b17_somm_barred == 0 and b17_gwm ? GWM_ShortSword:
    ~ return 1
}
{ special ? MagicSpear and b17_gwm ? GWM_Spear:
    ~ return 1
}
~ return 0

=== function b17_bonus_weaponmastery() ===
// P1: Grand Weaponmastery +5 with a mastered weapon REPLACES retained Weaponmastery +3
// (frontmatter footnote: replaced, not cumulative); retained +3 when GWM absent or
// the held weapon is not a mastered one. No bonus while forced unarmed.
// R1 two-handed fix (sects67/137): the source bars USING a two-handed weapon,
// it does not cancel the bonus. Qualified (GWM + Sun Knight+) may use any held
// weapon incl. two-handed -> normal bonus below. Unqualified fights
// one-handed -> bonus only via a held one-handed weapon (GWM mastered 1H +5,
// else retained +3 via b17_has_1h). Possession proxy kept (no wielded state).
{ b17_force_unarmed == 1:
    ~ return 0
}
{ b17_twohand_gate == 1:
    { b17_has_gm(GrandWeaponmastery) == 1 and b17_is_sun_knight() == 1:
        { b17_gwm_has_melee() == 1:
            ~ return 5
        }
        { b17_has_retained(RetWeaponmastery) == 1 and b17_wm_has_melee() == 1:
            ~ return 3
        }
        ~ return 0
    }
    { b17_has_gm(GrandWeaponmastery) == 1 and b17_gwm_has_1h() == 1:
        ~ return 5
    }
    { b17_has_retained(RetWeaponmastery) == 1 and b17_has_1h() == 1:
        ~ return 3
    }
    ~ return 0
}
{ b17_has_gm(GrandWeaponmastery) == 1 and b17_gwm_has_melee() == 1:
    ~ return 5
}
{ b17_has_retained(RetWeaponmastery) == 1 and b17_wm_has_melee() == 1:
    ~ return 3
}
~ return 0

=== function b17_gwm_bow() ===
// P1: Grand Weaponmastery with Bow mastered (bow-shot RNT sects add their sect number).
{ b17_has_gm(GrandWeaponmastery) == 1 and b17_gwm ? GWM_Bow:
    ~ return 1
}
~ return 0

// ---------- P1: psychic bonuses (Kai-surge / Psi-surge / Mindblast, mutually exclusive) ----------

=== function b17_kai_active(immune_mb) ===
{ b17_kai_surge == 0:
    ~ return 0
}
{ b17_has_gm(KaiSurge) == 0:
    ~ return 0
}
{ b17_kai_immune == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b17_psi_active(immune_mb) ===
{ b17_kai_active(immune_mb) == 1:
    ~ return 0
}
{ b17_has_gm(KaiSurge) == 1 and immune_mb == 0 and b17_kai_immune == 0:
    ~ return 0
}
{ b17_psi_immune == 1:
    ~ return 0
}
{ b17_kai_immune == 1:
    ~ return 0
}
{ lw_end > 6:
    ~ return 1
}
~ return 0

=== function b17_bonus_psychic(immune_mb) ===
// P1 priority (never simultaneous): Kai-surge toggle +8, else GM Kai-surge Mindblast +4 free,
// else retained Psi-surge +4 (cost 2/round in combat fns), else retained Mindblast +2 free.
// Gates: surge needs END>6; per-combat immunity flags above; immune_mb arg blocks Mindblast only.
// Sect variants: kai_half halves any psychic bonus (0 B17 setters; source halve census 0, R1 re-verified); psychic_double doubles any psychic bonus;
// guardian_double doubles any psychic bonus only at Guardian rank with KaiSurge held.
~ temp base = 0
~ temp is_kai = 0
{ b17_kai_active(immune_mb) == 1:
    ~ base = b17_kai_bonus
    ~ is_kai = 1
}
{ is_kai == 0 and b17_has_gm(KaiSurge) == 1 and immune_mb == 0 and b17_kai_immune == 0 and b17_psi_immune == 0:
    ~ base = 4
}
{ is_kai == 0 and base == 0 and b17_psi_active(immune_mb) == 1:
    ~ base = 4
}
{ is_kai == 0 and base == 0 and immune_mb == 0 and b17_kai_immune == 0 and b17_psi_immune == 0:
    ~ base = 2
}
{ b17_kai_half == 1:
    ~ base = base / 2
}
{ b17_psychic_double == 1:
    ~ base = base * 2
}
{ b17_guardian_double == 1 and b17_is_guardian() == 1 and b17_has_gm(KaiSurge) == 1:
    ~ base = base * 2
}
~ return base

=== function b17_effective_cs(immune_mb) ===
~ temp cs = effective_cs(immune_mb)
// P1: forced-unarmed rounds (sects243/336): weapon bonuses off (Sommerswerd +8
// cancelled here; WM/GWM suppressed in b17_bonus_weaponmastery).
{ b17_force_unarmed == 1:
    { has_sommerswerd() == 1:
        ~ cs = cs - 8
    }
}
// P1: Sommerswerd barred this combat (sects23/50/239/242/275): Sommerswerd +8
// suppressed (player fights with another weapon; no wielded-weapon state).
{ b17_somm_barred == 1:
    { has_sommerswerd() == 1:
        ~ cs = cs - 8
    }
}
// P1: retained Weaponmastery unarmed mastery (frontmatter: no CS loss bare-handed) undoes
// the toolkit -4 whenever genuinely weaponless (LIST empty, no Somm/MagicSpear
// (parity-dead term in B17, 0 grants), not already suppressed).
{ b17_has_retained(RetWeaponmastery) == 1 and suppress_unarmed == 0 and LIST_COUNT(weapons) == 0 and has_sommerswerd() == 0 and special ? MagicSpear == 0:
    ~ cs = cs + 4
}
~ cs = cs + b17_bonus_weaponmastery()
~ cs = cs + b17_bonus_psychic(immune_mb)
~ return cs

// ---------- P1: Bow / ammo helpers (takes wired P2/WIZ; strict-fire gates/spends coded P4) ----------

=== function b17_bow_held() ===
// P3: plain Bow or Vet Silver Bow of Duadon (bow_held sync at P3 wizard;
// strict firing gates/spends coded at P4).
{ b17_has_bow == 1:
    ~ return 1
}
{ b17_has_silver_bow == 1:
    ~ return 1
}
~ return 0

=== function b17_use_arrow() ===
{ b17_bow_held() == 0:
    ~ return 0
}
{ b17_arrows > 0:
    ~ b17_arrows = b17_arrows - 1
    ~ return 1
}
~ return 0


// ---------- P2: item toggles (B17 census in decisions.log p2-items) ----------
// Backpack toggles (1 slot each, counted in pack_used):
VAR b17_has_rope = 0 // P2: Rope (Backpack, 1 space; kit item at wizard phase + possession gates sects15/225; erased sect285)
VAR b17_has_sabito = 0 // P2: Sabito (Backpack, 1 space; Vet carry-over only, 0 in-book gains (B15 Oede/Sabito precedent); gate sect309, consumed sect13)
VAR b17_has_stone_bowl = 0 // P2: Stone Bowl (Backpack, 1 space; list takes sects73/152)
VAR b17_has_crystal_tiara = 0 // P2: Crystal Tiara (Backpack, 1 space; list take sect73)
VAR b17_has_coil_rope = 0 // P2: Coil of Oiled Rope (Backpack, 1 space; list takes sects73/152)
VAR b17_has_small_sack = 0 // P2: Small Sack (Backpack, 1 space; list take sect152)
VAR b17_has_spyglass = 0 // P2: Spyglass (Backpack, 1 space; list take sect152)
VAR b17_has_iron_key = 0 // P2: Iron Key (Backpack, 1 space; list take sect152)
// Special toggles (Special pockets; cap 12 not enforced, B16 P2 precedent):
VAR b17_has_quiver = 0 // P2: Quiver (Special pocket; Arrows cap 6; kit item, 0 in-book take sects censused at P2/P4; set only by wizards)
VAR b17_has_onyx_key = 0 // P2: Onyx Key (Special pocket; takes sects86/204/268; gates sects180/199; erased sects103/192)
VAR b17_has_green_gem = 0 // P2: Green Gem (Special pocket; optional take sect88; gate sect98)
VAR b17_has_platinum_amulet = 0 // P2: Platinum Amulet (Special worn; forced take sect282; gate sect1; kept through the sect171 erase-all)
VAR b17_has_power_spike = 0 // P2: Power Spike (Special, belt; forced take sect128)
VAR b17_has_korlinium = 0 // P2: Korlinium Scabbard (Special; forced take sect194)
VAR b17_has_dessi = 0 // P2: Dessi Stone fitted into the weapon hilt (permanent weapon modification, sect220; no pack/special slot; combat reader below doubles damage vs undead foes)
VAR b17_undead_foe = 0 // P2: this combat's foe is undead/non-living (set by enrich_p2 at undead combat sects; cleared at combat exit)
VAR b17_last_starve = 3 // P2: actual END lost by last starve (clamped when END<3)
VAR b17_lost_item = "" // P2: named-loss report set by b17_lose_one_pack_item (caller prints it)
// P3: Vet carry-over toggles (gamerulz 10-name Special list; 0 B17 sect refs censused at P3, inert except Silver Bow sync above)
VAR b17_has_vashna = 0 // P3: Dagger of Vashna (Special; Vet carry-over only)
VAR b17_has_helshezag = 0 // P3: Helshezag (Special; Vet carry-over only)
VAR b17_has_silver_bow = 0 // P3: Silver Bow of Duadon (counts toward Weapons 2 and bow_held; firing spends coded at P4)
VAR b17_has_silver_bracers = 0 // P3: Silver Bracers (Special; Vet carry-over only, inert)
VAR b17_has_jewelled_mace = 0 // P3: Jewelled Mace (Special; Vet carry-over only, inert)
VAR b17_has_kagonite = 0 // P3: Kagonite Chainmail (Special; Vet carry-over only, inert)

// ---------- P2: weapons total / offers (2-slot incl Bow; 0 take sects in B17 census, helpers parity) ----------

=== function b17_weapons_total() ===
// P2/P3: 2-weapon cap counts the Bow and the Vet Silver Bow of Duadon
// alongside LIST weapons (Silver Bow synced at P3 wizard).
~ return LIST_COUNT(weapons) + b17_has_bow + b17_has_silver_bow

=== b17_offer_weapon(w) ===
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
+ { b17_weapons_total() < 2 } [Take {w}.] **Take {w}.** ->
    ~ add_weapon(w)
    {""}**Took {w}. Weapons: {weapons}.**
    ->->
+ [Leave {w}.] **Leave {w}.** ->
    ->->
+ { b17_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { b17_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { b17_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { b17_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { b17_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { b17_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { b17_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { b17_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
+ { b17_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->

=== b17_offer_bow ===
// P2 basic offer (bow-strict firing gates/spends coded at P4);
// early-exit when a Bow is already held so no duplicate offer is made.
{ lw_dead == 1:
    ->->
}
{ b17_bow_held() == 1:
    ->->
}
+ { b17_weapons_total() < 2 } [Take Bow.] **Take Bow.** ->
    ~ b17_has_bow = 1
    {""}**Took Bow.**
    ->->
+ [Leave Bow.] **Leave Bow.** ->
    ->->
+ { b17_weapons_total() >= 2 and weapons ? Axe } [Swap Axe.] **Swap Axe.** ->
    ~ drop_weapon(Axe)
    ~ b17_has_bow = 1
    {""}**Swapped Axe for Bow.**
    ->->
+ { b17_weapons_total() >= 2 and weapons ? Sword } [Swap Sword.] **Swap Sword.** ->
    ~ drop_weapon(Sword)
    ~ b17_has_bow = 1
    {""}**Swapped Sword for Bow.**
    ->->
+ { b17_weapons_total() >= 2 and weapons ? Dagger } [Swap Dagger.] **Swap Dagger.** ->
    ~ drop_weapon(Dagger)
    ~ b17_has_bow = 1
    {""}**Swapped Dagger for Bow.**
    ->->
+ { b17_weapons_total() >= 2 and weapons ? Mace } [Swap Mace.] **Swap Mace.** ->
    ~ drop_weapon(Mace)
    ~ b17_has_bow = 1
    {""}**Swapped Mace for Bow.**
    ->->
+ { b17_weapons_total() >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff.] **Swap Quarterstaff.** ->
    ~ drop_weapon(Quarterstaff)
    ~ b17_has_bow = 1
    {""}**Swapped Quarterstaff for Bow.**
    ->->
+ { b17_weapons_total() >= 2 and weapons ? Spear } [Swap Spear.] **Swap Spear.** ->
    ~ drop_weapon(Spear)
    ~ b17_has_bow = 1
    {""}**Swapped Spear for Bow.**
    ->->
+ { b17_weapons_total() >= 2 and weapons ? Warhammer } [Swap Warhammer.] **Swap Warhammer.** ->
    ~ drop_weapon(Warhammer)
    ~ b17_has_bow = 1
    {""}**Swapped Warhammer for Bow.**
    ->->
+ { b17_weapons_total() >= 2 and weapons ? Broadsword } [Swap Broadsword.] **Swap Broadsword.** ->
    ~ drop_weapon(Broadsword)
    ~ b17_has_bow = 1
    {""}**Swapped Broadsword for Bow.**
    ->->
+ { b17_weapons_total() >= 2 and weapons ? BoneSword } [Swap BoneSword.] **Swap BoneSword.** ->
    ~ drop_weapon(BoneSword)
    ~ b17_has_bow = 1
    {""}**Swapped BoneSword for Bow.**
    ->->

// ---------- P2: basic meal structure (exempt -> eat 1 Meal -> starve -3; P3 upgrades variants) ----------

=== function b17_require_meal() ===
// P2: Grand Huntmastery hunt (return 2, no meal eaten) -> Meals (1) ->
// starve -3 END (0). B17 census: exactly 3 forced-meal sects
// (270/298/314, all GH-exempt); no meal-gain, give-food or list-take
// meal sects, so no other variant is cloned at P2. P3: hunted print
// upgraded loud at the 3 call sites by enrich_p3 (fn unchanged, B16 P3 form).
{ b17_has_gm(GrandHuntmastery) == 1:
    ~ return 2
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
{ lw_end > 3:
    ~ b17_last_starve = 3
- else:
    ~ b17_last_starve = lw_end
}
~ lw_end = lw_end - b17_last_starve
~ check_death()
~ return 0

// ---------- P3 R1: Curing tick (non-combat sections) ----------
// R1: Curing +1 per non-combat section (fought==0 only; dead/full/retained
// guards, capped at max). B16 curing_tick cloned: B17 discplnz/gamerulz
// Curing entries are qualitative only (0 numeric amounts censused in B17
// frontmatter; retained list verified in gamerulz/discplnz), amount 1 per
// the Book01 Healing precedent recorded at B14/B15/B16 p3-curing. Toolkit
// end_section_healing stays inert here (disciplines owned by the wizards;
// has_disc healing reads the empty toolkit list), so the tick is wired
// explicitly by enrich_p3 after every end_section_healing(0) (298 knots;
// healing(1) 52 combat knots disjoint). P0-P6 left RetCuring unread (bug).
=== function b17_curing_tick(fought) ===
{ lw_dead == 1:
    ~ return 0
}
{ fought != 0:
    ~ return 0
}
{ b17_has_retained(RetCuring) == 0:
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

=== function b17_pay_gold(n) ===
// P2: pay up to n Gold Crowns (add_gold clamps at 0); returns actual paid.
~ temp before = gold
~ temp neg = 0 - n
~ add_gold(neg)
~ return before - gold

// ---------- P2: pack item losses (deterministic order, named print) ----------

=== function b17_lose_one_pack_item() ===
// P2 deterministic order; sets b17_lost_item (caller prints it loud). Exact
// list-position losses (sects68/138 keep-spaces, sect169 spaces 4/6, sect63
// first-two) are inexpressible with unordered toggles: deterministic
// first-held ruling (B16 P2 precedent). Meals are the last-resort loss pool.
{ pack ? Herbs:
    ~ pack -= Herbs
    ~ laumspur = 0
    ~ b17_lost_item = "Laumspur"
    ~ return 1
}
{ b17_has_rope == 1:
    ~ b17_has_rope = 0
    ~ b17_lost_item = "Rope"
    ~ return 1
}
{ b17_has_coil_rope == 1:
    ~ b17_has_coil_rope = 0
    ~ b17_lost_item = "Coil of Oiled Rope"
    ~ return 1
}
{ b17_has_stone_bowl == 1:
    ~ b17_has_stone_bowl = 0
    ~ b17_lost_item = "Stone Bowl"
    ~ return 1
}
{ b17_has_crystal_tiara == 1:
    ~ b17_has_crystal_tiara = 0
    ~ b17_lost_item = "Crystal Tiara"
    ~ return 1
}
{ b17_has_small_sack == 1:
    ~ b17_has_small_sack = 0
    ~ b17_lost_item = "Small Sack"
    ~ return 1
}
{ b17_has_spyglass == 1:
    ~ b17_has_spyglass = 0
    ~ b17_lost_item = "Spyglass"
    ~ return 1
}
{ b17_has_iron_key == 1:
    ~ b17_has_iron_key = 0
    ~ b17_lost_item = "Iron Key"
    ~ return 1
}
{ b17_has_sabito == 1:
    ~ b17_has_sabito = 0
    ~ b17_lost_item = "Sabito"
    ~ return 1
}
{ remove_one_pack_item() == 1:
    ~ b17_lost_item = "Backpack Item"
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ b17_lost_item = "Meal"
    ~ return 1
}
~ b17_lost_item = ""
~ return 0

=== b17_lose_n_pack_items(n) ===
// P2: lose up to n Backpack items, printing each loss loud. Caller tunnels
// in (`-> b17_lose_n_pack_items(n) ->`); returns when n lost or pool empty.
~ temp cntln = 0
~ temp gotln = 0
- (loop)
{ cntln >= n:
    ->->
}
~ gotln = b17_lose_one_pack_item()
{ gotln == 0:
    { cntln == 0:
        {""}**No Backpack items to lose.**
    }
    ->->
}
{""}**Lost {b17_lost_item} (Backpack).**
~ cntln = cntln + 1
-> loop

=== b17_lose_all_but_pack(keep) ===
// P2: lose Backpack items down to `keep` pack slots, printing each loss
// loud (sect68 keep 3, sect138 keep 2; exact kept list positions are
// inexpressible with unordered toggles, so the deterministic first-held
// pool is drained first and `keep` slots remain). Caller tunnels in.
~ temp cntlab = 0
~ temp gotlab = 0
- (loop)
{ pack_used() <= keep:
    { cntlab == 0:
        {""}**No Backpack items above the kept slots to lose.**
    }
    ->->
}
~ gotlab = b17_lose_one_pack_item()
{ gotlab == 0:
    ->->
}
{""}**Lost {b17_lost_item} (Backpack).**
~ cntlab = cntlab + 1
-> loop

=== b17_lose_one_weapon ===
// P2: erase one hand weapon, deterministic precedence (no held-weapon
// state; Bow flag excluded as not a LIST weapon). B17 census: 0
// lose-one-weapon sects at P2; sect75 (R1 caller; source disintegration); sect171 erase-all is inline.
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

=== function b17_clear_combat_flags() ===
~ clear_potion()
~ suppress_unarmed = 0
~ double_eloss = 0
~ b17_psi_immune = 0
~ b17_kai_immune = 0
~ b17_force_unarmed = 0
~ b17_unarmed_rounds = 0
~ b17_kai_surge = 0
~ b17_kai_bonus = 8
~ b17_psychic_double = 0
~ b17_guardian_double = 0
~ b17_kai_half = 0
~ b17_flat_lloss = 0
~ b17_ignore_rounds = 0
~ b17_somm_barred = 0
~ b17_twohand_gate = 0
~ b17_undead_double = 0
~ b17_spike_dagger = 0
~ b17_undead_foe = 0 // P2: Dessi foe flag cleared at exit
~ b17_kai_cost = 1
~ return 1


// ---------- P1: combat ----------

=== combat(name, ecs, eend, allow_evade, evade_rounds, immune_mb) ===
// P1: cs_now snapshots effective CS at ratio time (manual header must not
// recompute after round costs / Deliverance, which can differ from the roll).
{ lw_dead == 1:
    ~ b17_win_rounds = 0
    ~ b17_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b17_win_rounds = 0
{ b17_has_gm(KaiSurge) == 1:
    ~ b17_kai_surge = 1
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
{ b17_unarmed_rounds > 0:
    { round <= b17_unarmed_rounds:
        ~ b17_force_unarmed = 1
    - else:
        ~ b17_force_unarmed = 0
    }
}
~ cs_now = b17_effective_cs(immune_mb)
~ ratio = b17_effective_cs(immune_mb) - ecs
~ kai_now = b17_kai_active(immune_mb)
~ psi_now = b17_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b17_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b17_flat_lloss
}
{ b17_ignore_rounds > 0 and round <= b17_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b17_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b17_has_dessi == 1 and b17_undead_foe == 1 and b17_undead_double == 0 and double_eloss == 0 and b17_force_unarmed == 0 and b17_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // P2+R2+R3: Dessi Stone doubles vs undead foes (sect220; single-double: sect214 fn13 via b17_undead_double, sects110/167 Somm double via double_eloss (R3 guard completes P2 no-stack ruling); R2 melee-held gate b17_wm_has_melee: weaponless/Somm-barred-only no longer doubles)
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
    ~ kai_loss = b17_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b17_has_gm(Deliverance) == 1 and b17_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b17_deliverance_used = 1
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
    ~ b17_win_rounds = round
    ~ b17_clear_combat_flags()
    ~ combat_result = "win"
    -> b17_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b17_win_rounds = round
    ~ b17_clear_combat_flags()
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
    ~ b17_win_rounds = round
    ~ b17_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: temp CS delta first N rounds ----------

=== combat_temp(name, ecs, eend, allow_evade, evade_rounds, immune_mb, cs_delta, temp_rounds) ===
{ lw_dead == 1:
    ~ b17_win_rounds = 0
    ~ b17_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b17_win_rounds = 0
{ b17_has_gm(KaiSurge) == 1:
    ~ b17_kai_surge = 1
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
{ b17_unarmed_rounds > 0:
    { round <= b17_unarmed_rounds:
        ~ b17_force_unarmed = 1
    - else:
        ~ b17_force_unarmed = 0
    }
}
{ round <= temp_rounds:
    ~ eff_delta = cs_delta
}
{ round > temp_rounds:
    ~ eff_delta = 0
}
~ cs_now = b17_effective_cs(immune_mb) + eff_delta
~ ratio = b17_effective_cs(immune_mb) + eff_delta - ecs
~ kai_now = b17_kai_active(immune_mb)
~ psi_now = b17_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b17_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b17_flat_lloss
}
{ b17_ignore_rounds > 0 and round <= b17_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b17_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b17_has_dessi == 1 and b17_undead_foe == 1 and b17_undead_double == 0 and double_eloss == 0 and b17_force_unarmed == 0 and b17_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // P2+R2+R3: Dessi Stone doubles vs undead foes (sect220; single-double: sect214 fn13 via b17_undead_double, sects110/167 Somm double via double_eloss (R3 guard completes P2 no-stack ruling); R2 melee-held gate b17_wm_has_melee: weaponless/Somm-barred-only no longer doubles)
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
    ~ kai_loss = b17_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b17_has_gm(Deliverance) == 1 and b17_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b17_deliverance_used = 1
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
    ~ b17_win_rounds = round
    ~ b17_clear_combat_flags()
    ~ combat_result = "win"
    -> b17_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b17_win_rounds = round
    ~ b17_clear_combat_flags()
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
    ~ b17_win_rounds = round
    ~ b17_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop

// ---------- P1: win-branch (timed win by rounds; B17 users sects53/230, allow_evade=0) ----------

=== combat_win_branch(name, ecs, eend, immune_mb, max_rounds, allow_evade, evade_rounds) ===
{ lw_dead == 1:
    ~ b17_win_rounds = 0
    ~ b17_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b17_win_rounds = 0
{ b17_has_gm(KaiSurge) == 1:
    ~ b17_kai_surge = 1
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
{ b17_unarmed_rounds > 0:
    { round <= b17_unarmed_rounds:
        ~ b17_force_unarmed = 1
    - else:
        ~ b17_force_unarmed = 0
    }
}
~ cs_now = b17_effective_cs(immune_mb)
~ ratio = b17_effective_cs(immune_mb) - ecs
~ kai_now = b17_kai_active(immune_mb)
~ psi_now = b17_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b17_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b17_flat_lloss
}
{ b17_ignore_rounds > 0 and round <= b17_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b17_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b17_has_dessi == 1 and b17_undead_foe == 1 and b17_undead_double == 0 and double_eloss == 0 and b17_force_unarmed == 0 and b17_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // P2+R2+R3: Dessi Stone doubles vs undead foes (sect220; single-double: sect214 fn13 via b17_undead_double, sects110/167 Somm double via double_eloss (R3 guard completes P2 no-stack ruling); R2 melee-held gate b17_wm_has_melee: weaponless/Somm-barred-only no longer doubles)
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
    ~ kai_loss = b17_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b17_has_gm(Deliverance) == 1 and b17_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b17_deliverance_used = 1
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
    ~ b17_win_rounds = round
    ~ b17_clear_combat_flags()
    ~ combat_result = "win"
    -> b17_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b17_win_rounds = round
    ~ b17_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds and round < max_rounds:
    ~ auto = 0
}
{ auto == 1 and round >= max_rounds:
    {""}**Still fighting after {max_rounds} rounds.**
    ~ b17_win_rounds = round
    ~ b17_clear_combat_flags()
    ~ combat_result = "timeout"
    ->->
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds and round < max_rounds } [Evade!] **Evade!** ->
    ~ b17_win_rounds = round
    ~ b17_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** ->
    { round >= max_rounds:
        {""}**Still fighting after {max_rounds} rounds.**
        ~ b17_win_rounds = round
        ~ b17_clear_combat_flags()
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
// P1: forced stop when foe END <= threshold (sects45/216/341 Tagazin <=25: source
// 'do not continue' - forced variant of the B14 elective threshold clone).
{ lw_dead == 1:
    ~ b17_win_rounds = 0
    ~ b17_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
~ kalkoth_foe_end = 0
~ capped_foe_end = 0
~ b17_win_rounds = 0
{ b17_has_gm(KaiSurge) == 1:
    ~ b17_kai_surge = 1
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
{ b17_unarmed_rounds > 0:
    { round <= b17_unarmed_rounds:
        ~ b17_force_unarmed = 1
    - else:
        ~ b17_force_unarmed = 0
    }
}
~ cs_now = b17_effective_cs(immune_mb)
~ ratio = b17_effective_cs(immune_mb) - ecs
~ kai_now = b17_kai_active(immune_mb)
~ psi_now = b17_psi_active(immune_mb)
~ last_ratio = ratio
~ col = ratio_to_col(ratio)
~ rnt = roll_rnt()
~ last_rnt = rnt
~ eloss = crt_enemy_loss(col, rnt)
~ lloss = crt_lw_loss(col, rnt)
{ b17_flat_lloss > 0 and lloss < 999:
    ~ lloss = lloss + b17_flat_lloss
}
{ b17_ignore_rounds > 0 and round <= b17_ignore_rounds:
    ~ lloss = 0
    ~ kai_now = 0
    ~ psi_now = 0
}
{ double_eloss == 1 and has_sommerswerd() == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b17_undead_double == 1 and eloss < 999 and eloss > 0:
    ~ eloss = eloss * 2
}
{ b17_has_dessi == 1 and b17_undead_foe == 1 and b17_undead_double == 0 and double_eloss == 0 and b17_force_unarmed == 0 and b17_wm_has_melee() == 1 and eloss < 999 and eloss > 0: // P2+R2+R3: Dessi Stone doubles vs undead foes (sect220; single-double: sect214 fn13 via b17_undead_double, sects110/167 Somm double via double_eloss (R3 guard completes P2 no-stack ruling); R2 melee-held gate b17_wm_has_melee: weaponless/Somm-barred-only no longer doubles)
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
    ~ kai_loss = b17_kai_cost
    ~ lw_end = lw_end - kai_loss
    ~ check_death()
}
{ psi_now == 1 and lw_dead == 0:
    ~ psi_loss = 2
    ~ lw_end = lw_end - 2
    ~ check_death()
}
{ b17_has_gm(Deliverance) == 1 and b17_deliverance_used == 0 and lw_dead == 0 and lw_end > 0 and lw_end <= 8:
    ~ b17_deliverance_used = 1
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
    ~ b17_win_rounds = round
    ~ b17_clear_combat_flags()
    ~ combat_result = "win"
    -> b17_offer_laumspur ->
    ->->
}
{ lw_dead == 1:
    ~ b17_win_rounds = round
    ~ b17_clear_combat_flags()
    ~ combat_result = "dead"
    ->->
}
{ foe_end <= threshold and lw_dead == 0:
    {""}**{name} falters at {foe_end} END. You break off the fight.**
    ~ b17_win_rounds = round
    ~ b17_clear_combat_flags()
    ~ combat_result = "win"
    -> b17_offer_laumspur ->
    ->->
}
{ auto == 1 and allow_evade == 1 and round >= evade_rounds:
    ~ auto = 0
}
{ auto == 1:
    -> loop
}
+ { allow_evade == 1 and round >= evade_rounds } [Evade!] **Evade!** ->
    ~ b17_win_rounds = round
    ~ b17_clear_combat_flags()
    ~ combat_result = "evaded"
    ->->
+ [Press on] **Press on** -> loop
+ [Fight to the end] **Fight to the end** ->
    ~ auto = 1
    -> loop


// ---------- P3: character creation (New 4-of-12 GM + GWM 2-of-10 + kit 4-of-9, Veteran fixed-8 + GWM 6 + carry-over) ----------
// Source numbers (B17 frontmatter gamerulz/equipmnt/discplnz/levels):
// New CS 25+RNT, END 30+RNT, Gold 20+RNT (RNT 0 counts 0); pick exactly 4 of 12
// Grand Master Disciplines (rank Kai Grand Defender); Grand Weaponmastery exactly
// 2 mastered weapons at Defender (+1 per completed GM-series book); kit exactly
// 4 of 9 + Map/Backpack free (Broadsword/Bow/Quiver-6-Arrows/Dagger/Sword/2-Meals/
// Rope/Laumspur-1-dose/Axe; Weapons cap 2, Backpack cap 10).
// Veteran (canonical sequential entry: 4 completed GM-series books, 8 disciplines =
// Sun Thane): CS/END steppers 29-38/38-47 (= New ranges 25-34/30-39 + 4 completed
// books x (+1 CS/+2 END) folded into bounds); carried Gold 0-50 + pouch roll
// RNT+20 capped 50; fresh pick 8 GM + GWM 6 (all Kai/Magnakai retained); Weapons <=2 +
// Bow/Quiver6; 10 Special carry-overs (gamerulz list) Yes/No chain; Backpack Rope/
// Sabito/Laumspur-1/Meals stepper (pack cap 10; other P2 Backpack toggles are
// in-book finds; Dessi Stone is found at sect220, never starting gear).
// Both paths: pack_cap=10 in b17_wiz_reset before any pack offer, retained
// populated, Deliverance/Kai-surge flags reset, b17_tagazin_margin reset to 0.
// B17 wizard clone-adapt (B16 final pattern, b17_ prefix): dispatcher choose_path,
// paged pickers (visible <=8), undo stacks, steppers. Fixed-n Veteran instantiation
// hard-coded (B14 fixed-5 / B15 fixed-6 / B16 fixed-7 precedent; no completed-books
// stepper UI). Rank labels from levels frontmatter: New Kai Grand Defender (4),
// Veteran Sun Thane (8).
// Sun Thane improved tier: no auto combat term and no election UI coded at P3
// (B16 Sun Lord pattern: tier terms only where sects invoke them; formal
// election/gate audit is P5, see decisions.log p3-sunthane).

VAR b17_undo1 = ()
VAR b17_undo2 = ()
VAR b17_undo3 = ()
VAR b17_undo4 = ()
VAR b17_undo5 = ()
VAR b17_undo6 = ()
VAR b17_undo7 = ()
VAR b17_undo8 = () // P3: GM undo stack slot 8 (Veteran pick 8 of 8)
VAR b17_gwm_undo1 = ()
VAR b17_gwm_undo2 = ()
VAR b17_gwm_undo3 = ()
VAR b17_gwm_undo4 = ()
VAR b17_gwm_undo5 = ()
VAR b17_gwm_undo6 = () // P3: GWM undo stack slot 6 (Veteran pick 6 of 6)
VAR b17_pouch_rolled = 0 // P3: Veteran pouch RNT+20 roll-once flag (Back loops must not re-roll)

// P3: rank is discipline-count derived (levels list; Defender 4, Guardian 5,
// Sun Knight 6, Sun Lord 7, Sun Thane 8). P1 helpers b17_gm_count/
// b17_is_guardian (count>=5)/b17_is_sun_knight (count>=6)/b17_is_sun_lord
// (count>=7)/b17_is_sun_thane (count>=8) cover rank use; no rank stepper.

// P3: Special Items held count (toolkit special LIST + per-book Special toggles incl inert Vet toggles).
=== function b17_special_count() ===
// P3: Special Items held count (toolkit special LIST + per-book Special toggles).
// Dessi Stone is a weapon modification (no slot) and the Silver Bow counts
// toward Weapons 2, so neither is counted here.
~ temp sc17 = LIST_COUNT(special)
{ b17_has_quiver == 1:
    ~ sc17 = sc17 + 1
}
{ b17_has_onyx_key == 1:
    ~ sc17 = sc17 + 1
}
{ b17_has_green_gem == 1:
    ~ sc17 = sc17 + 1
}
{ b17_has_platinum_amulet == 1:
    ~ sc17 = sc17 + 1
}
{ b17_has_power_spike == 1:
    ~ sc17 = sc17 + 1
}
{ b17_has_korlinium == 1:
    ~ sc17 = sc17 + 1
}
{ b17_has_vashna == 1:
    ~ sc17 = sc17 + 1
}
{ b17_has_helshezag == 1:
    ~ sc17 = sc17 + 1
}
{ b17_has_silver_bracers == 1:
    ~ sc17 = sc17 + 1
}
{ b17_has_jewelled_mace == 1:
    ~ sc17 = sc17 + 1
}
{ b17_has_kagonite == 1:
    ~ sc17 = sc17 + 1
}
~ return sc17

// P3: Laumspur dose drink (+4 END after combat only; equipmnt item entry and
// rules summary both state the +4-after-combat dose effect, 1 dose; kit/Vet
// grant in the wizards below). Never pre-combat; caller win-gates (combat
// clones tunnel here on their win exits). Toolkit eat_laumspur (+3) NOT used.
=== function drink_b17_laumspur() ===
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

=== b17_offer_laumspur ===
// P3: post-combat offer (the 4 combat clones tunnel here on win, x5 calls
// incl threshold break-off at R1; instant at 0 doses or full END; loops).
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
    ~ temp lb_before17 = lw_end
    ~ drink_b17_laumspur()
    {""}**Drank Laumspur (+{lw_end - lb_before17} END). (END: {lw_end})**
    -> loop
+ [Keep Laumspur.] **Keep Laumspur.** ->
    ->->

// P3: gear reset (keeps stats/disciplines; New finish_kit + common reset share this).
=== function b17_reset_gear() ===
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
~ b17_has_bow = 0
~ b17_arrows = 0
~ b17_has_quiver = 0
~ b17_has_onyx_key = 0
~ b17_has_green_gem = 0
~ b17_has_platinum_amulet = 0
~ b17_has_power_spike = 0
~ b17_has_korlinium = 0
~ b17_has_dessi = 0
~ b17_has_vashna = 0
~ b17_has_helshezag = 0
~ b17_has_silver_bow = 0
~ b17_has_silver_bracers = 0
~ b17_has_jewelled_mace = 0
~ b17_has_kagonite = 0
~ b17_has_rope = 0
~ b17_has_sabito = 0
~ b17_has_stone_bowl = 0
~ b17_has_crystal_tiara = 0
~ b17_has_coil_rope = 0
~ b17_has_small_sack = 0
~ b17_has_spyglass = 0
~ b17_has_iron_key = 0
~ b17_undead_foe = 0
~ b17_lost_item = ""
~ b17_last_starve = 3
~ return 1

// P3: common creation reset (both paths; caller then sets CS/END/Gold/mode).
=== function b17_wiz_reset() ===
~ pack_cap = 10
~ disciplines = ()
~ grand_master = ()
~ b17_gwm = ()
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
~ b17_undo1 = ()
~ b17_undo2 = ()
~ b17_undo3 = ()
~ b17_undo4 = ()
~ b17_undo5 = ()
~ b17_undo6 = ()
~ b17_undo7 = ()
~ b17_undo8 = ()
~ b17_gwm_undo1 = ()
~ b17_gwm_undo2 = ()
~ b17_gwm_undo3 = ()
~ b17_gwm_undo4 = ()
~ b17_gwm_undo5 = ()
~ b17_gwm_undo6 = ()
~ b17_pouch_rolled = 0
~ b17_psi_immune = 0
~ b17_kai_immune = 0
~ b17_force_unarmed = 0
~ b17_unarmed_rounds = 0
~ b17_win_rounds = 0
~ b17_kai_surge = 0
~ b17_kai_bonus = 8
~ b17_deliverance_used = 0
~ b17_psychic_double = 0
~ b17_guardian_double = 0
~ b17_kai_half = 0
~ b17_flat_lloss = 0
~ b17_somm_barred = 0
~ b17_twohand_gate = 0
~ b17_undead_double = 0
~ b17_undead_foe = 0
~ b17_spike_dagger = 0
~ b17_ignore_rounds = 0
~ b17_kai_cost = 1
~ b17_tagazin_margin = 0 // P3: Tagazin margin from sect123 must not leak across characters
~ b17_reset_gear()
~ return 1

// ---------- WIZ: picker helpers (B12 pattern: page param unused, undo is count-based) ----------

=== function b17_gm_can_undo(quota) ===
{ LIST_COUNT(grand_master) == 0:
    ~ return 0
}
{ LIST_COUNT(grand_master) >= quota:
    ~ return 0
}
~ return 1

=== b17_learn_gm(d) ===
~ temp n = LIST_COUNT(grand_master)
{ n == 0:
    ~ b17_undo1 = d
}
{ n == 1:
    ~ b17_undo2 = d
}
{ n == 2:
    ~ b17_undo3 = d
}
{ n == 3:
    ~ b17_undo4 = d
}
{ n == 4:
    ~ b17_undo5 = d
}
{ n == 5:
    ~ b17_undo6 = d
}
{ n == 6:
    ~ b17_undo7 = d
}
{ n == 7:
    ~ b17_undo8 = d
}
~ grand_master += d
->->

=== b17_undo_gm ===
~ temp n = LIST_COUNT(grand_master)
{ n == 8:
    ~ grand_master -= b17_undo8
    ~ b17_undo8 = ()
}
{ n == 7:
    ~ grand_master -= b17_undo7
    ~ b17_undo7 = ()
}
{ n == 6:
    ~ grand_master -= b17_undo6
    ~ b17_undo6 = ()
}
{ n == 5:
    ~ grand_master -= b17_undo5
    ~ b17_undo5 = ()
}
{ n == 4:
    ~ grand_master -= b17_undo4
    ~ b17_undo4 = ()
}
{ n == 3:
    ~ grand_master -= b17_undo3
    ~ b17_undo3 = ()
}
{ n == 2:
    ~ grand_master -= b17_undo2
    ~ b17_undo2 = ()
}
{ n == 1:
    ~ grand_master -= b17_undo1
    ~ b17_undo1 = ()
}
->->

=== function b17_gwm_can_undo(quota) ===
{ LIST_COUNT(b17_gwm) == 0:
    ~ return 0
}
{ LIST_COUNT(b17_gwm) >= quota:
    ~ return 0
}
~ return 1

=== b17_gwm_learn(w) ===
~ temp n = LIST_COUNT(b17_gwm)
{ n == 0:
    ~ b17_gwm_undo1 = w
}
{ n == 1:
    ~ b17_gwm_undo2 = w
}
{ n == 2:
    ~ b17_gwm_undo3 = w
}
{ n == 3:
    ~ b17_gwm_undo4 = w
}
{ n == 4:
    ~ b17_gwm_undo5 = w
}
{ n == 5:
    ~ b17_gwm_undo6 = w
}
~ b17_gwm += w
->->

=== b17_gwm_undo ===
~ temp n = LIST_COUNT(b17_gwm)
{ n == 6:
    ~ b17_gwm -= b17_gwm_undo6
    ~ b17_gwm_undo6 = ()
}
{ n == 5:
    ~ b17_gwm -= b17_gwm_undo5
    ~ b17_gwm_undo5 = ()
    ~ b17_gwm_undo6 = ()
}
{ n == 4:
    ~ b17_gwm -= b17_gwm_undo4
    ~ b17_gwm_undo4 = ()
    ~ b17_gwm_undo5 = ()
    ~ b17_gwm_undo6 = ()
}
{ n == 3:
    ~ b17_gwm -= b17_gwm_undo3
    ~ b17_gwm_undo3 = ()
    ~ b17_gwm_undo4 = ()
    ~ b17_gwm_undo5 = ()
    ~ b17_gwm_undo6 = ()
}
{ n == 2:
    ~ b17_gwm -= b17_gwm_undo2
    ~ b17_gwm_undo2 = ()
    ~ b17_gwm_undo3 = ()
    ~ b17_gwm_undo4 = ()
    ~ b17_gwm_undo5 = ()
    ~ b17_gwm_undo6 = ()
}
{ n == 1:
    ~ b17_gwm -= b17_gwm_undo1
    ~ b17_gwm_undo1 = ()
    ~ b17_gwm_undo2 = ()
    ~ b17_gwm_undo3 = ()
    ~ b17_gwm_undo4 = ()
    ~ b17_gwm_undo5 = ()
    ~ b17_gwm_undo6 = ()
}
->->

=== function b17_wiz_weapons_total() ===
// P3: wizard-local 2-slot count incl. Vet Silver Bow (formula identical to
// b17_weapons_total, synced at WIZ; kept for wizard call sites).
~ return LIST_COUNT(weapons) + b17_has_bow + b17_has_silver_bow

// Note: sole caller is the New kit Bow pick (Silver Bow always 0 there);
// bow_held/weapons_total count Silver Bow adventure-side too (WIZ sync).
=== function b17_can_take_bow() ===
{ b17_bow_held() == 1:
    ~ return 0
}
{ b17_wiz_weapons_total() >= 2:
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

// Veteran: CS/END steppers (29-38/38-47) + carried Gold 0-50 + pouch RNT+20 (once, cap 50)
// + fresh 8 GM + GWM 6 + Weapons <=2 + Bow/Quiver6 + 10 Specials Yes/No + Rope/Sabito/Laumspur/Meals.
=== veteran_character ===
~ b17_wiz_reset()
~ veteran_mode = 1
~ lw_cs = 29
~ lw_end_max = 38
~ lw_end = 38
~ gold = 0
~ temp page = 0
~ temp wm_page = 0
~ temp w_page = 0
-> vet_cs
- (vet_cs)
{""}**Veteran: set COMBAT SKILL {lw_cs} (29-38).**
+ [CS -5] **CS -5** ->
    ~ lw_cs = lw_cs - 5
    { lw_cs < 29:
        ~ lw_cs = 29
    }
    { lw_cs > 38:
        ~ lw_cs = 38
    }
    -> vet_cs
+ [CS -1] **CS -1** ->
    ~ lw_cs = lw_cs - 1
    { lw_cs < 29:
        ~ lw_cs = 29
    }
    { lw_cs > 38:
        ~ lw_cs = 38
    }
    -> vet_cs
+ [CS +1] **CS +1** ->
    ~ lw_cs = lw_cs + 1
    { lw_cs < 29:
        ~ lw_cs = 29
    }
    { lw_cs > 38:
        ~ lw_cs = 38
    }
    -> vet_cs
+ [CS +5] **CS +5** ->
    ~ lw_cs = lw_cs + 5
    { lw_cs < 29:
        ~ lw_cs = 29
    }
    { lw_cs > 38:
        ~ lw_cs = 38
    }
    -> vet_cs
+ [Keep CS] **Keep CS** -> vet_end
+ [Back to path] **Back to path** -> choose_path
- (vet_end)
{""}**Veteran: set ENDURANCE {lw_end_max} (38-47).**
+ [END -5] **END -5** ->
    ~ lw_end_max = lw_end_max - 5
    { lw_end_max < 38:
        ~ lw_end_max = 38
    }
    { lw_end_max > 47:
        ~ lw_end_max = 47
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END -1] **END -1** ->
    ~ lw_end_max = lw_end_max - 1
    { lw_end_max < 38:
        ~ lw_end_max = 38
    }
    { lw_end_max > 47:
        ~ lw_end_max = 47
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +1] **END +1** ->
    ~ lw_end_max = lw_end_max + 1
    { lw_end_max < 38:
        ~ lw_end_max = 38
    }
    { lw_end_max > 47:
        ~ lw_end_max = 47
    }
    ~ lw_end = lw_end_max
    -> vet_end
+ [END +5] **END +5** ->
    ~ lw_end_max = lw_end_max + 5
    { lw_end_max < 38:
        ~ lw_end_max = 38
    }
    { lw_end_max > 47:
        ~ lw_end_max = 47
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
~ temp pouch_before17 = gold
{ b17_pouch_rolled == 0:
    ~ pouch = roll_rnt() + 20
    ~ add_gold(pouch)
    ~ b17_pouch_rolled = 1
    { gold - pouch_before17 > 0:
        {""}**Pouch +{gold - pouch_before17} Gold Crowns. Gold {gold}/50.**
    }
    { gold - pouch_before17 == 0:
        {""}**Pouch full. Gold {gold}/50.**
    }
}
-> vet_disc
- (vet_disc)
{ LIST_COUNT(grand_master) >= 8:
    -> vet_disc_review
}
// P3: clear stale GWM when Grand Weaponmastery absent (Back/Undo paths, B12 R1 pattern).
{ b17_has_gm(GrandWeaponmastery) == 0:
    ~ b17_gwm = ()
    ~ b17_gwm_undo1 = ()
    ~ b17_gwm_undo2 = ()
    ~ b17_gwm_undo3 = ()
    ~ b17_gwm_undo4 = ()
    ~ b17_gwm_undo5 = ()
    ~ b17_gwm_undo6 = ()
}
{""}**Veteran: choose 8 Grand Master Disciplines. ({8 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}. Rank Sun Thane.**
+ { page == 0 and not b17_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b17_learn_gm(GrandWeaponmastery) -> vet_disc
+ { page == 0 and not b17_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b17_learn_gm(AnimalMastery) -> vet_disc
+ { page == 0 and not b17_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b17_learn_gm(Deliverance) -> vet_disc
+ { page == 0 and not b17_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b17_learn_gm(Assimilance) -> vet_disc
+ { page == 1 and not b17_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b17_learn_gm(GrandHuntmastery) -> vet_disc
+ { page == 1 and not b17_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b17_learn_gm(GrandPathsmanship) -> vet_disc
+ { page == 1 and not b17_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b17_learn_gm(KaiSurge) -> vet_disc
+ { page == 1 and not b17_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b17_learn_gm(KaiScreen) -> vet_disc
+ { page == 2 and not b17_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b17_learn_gm(GrandNexus) -> vet_disc
+ { page == 2 and not b17_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b17_learn_gm(Telegnosis) -> vet_disc
+ { page == 2 and not b17_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b17_learn_gm(MagiMagic) -> vet_disc
+ { page == 2 and not b17_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b17_learn_gm(KaiAlchemy) -> vet_disc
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
+ { b17_gm_can_undo(8) == 1 } [Undo last] **Undo last** -> b17_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_disc_review)
{""}**Picked 8: {grand_master}. Rank Sun Thane.**
+ [Keep disciplines] **Keep disciplines** -> vet_gwm_check
+ [Undo last] **Undo last** -> b17_undo_gm -> vet_disc
+ [Back to Gold] **Back to Gold** -> vet_gold
- (vet_gwm_check)
{ b17_has_gm(GrandWeaponmastery):
    -> vet_gwm_pick
- else:
    ~ b17_gwm = ()
    ~ b17_gwm_undo1 = ()
    ~ b17_gwm_undo2 = ()
    ~ b17_gwm_undo3 = ()
    ~ b17_gwm_undo4 = ()
    ~ b17_gwm_undo5 = ()
    ~ b17_gwm_undo6 = ()
    -> vet_weapons
}
- (vet_gwm_pick)
{ LIST_COUNT(b17_gwm) >= 6:
    -> vet_gwm_review
}
{""}**Grand Weaponmastery: choose 6 weapons. ({6 - LIST_COUNT(b17_gwm)} left.) Picked: {b17_gwm}.**
+ { wm_page == 0 and not (b17_gwm ? GWM_Axe) } [Axe] **Axe** -> b17_gwm_learn(GWM_Axe) -> vet_gwm_pick
+ { wm_page == 0 and not (b17_gwm ? GWM_Sword) } [Sword] **Sword** -> b17_gwm_learn(GWM_Sword) -> vet_gwm_pick
+ { wm_page == 0 and not (b17_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b17_gwm_learn(GWM_ShortSword) -> vet_gwm_pick
+ { wm_page == 0 and not (b17_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b17_gwm_learn(GWM_Dagger) -> vet_gwm_pick
+ { wm_page == 0 and not (b17_gwm ? GWM_Mace) } [Mace] **Mace** -> b17_gwm_learn(GWM_Mace) -> vet_gwm_pick
+ { wm_page == 1 and not (b17_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b17_gwm_learn(GWM_Quarterstaff) -> vet_gwm_pick
+ { wm_page == 1 and not (b17_gwm ? GWM_Spear) } [Spear] **Spear** -> b17_gwm_learn(GWM_Spear) -> vet_gwm_pick
+ { wm_page == 1 and not (b17_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b17_gwm_learn(GWM_Warhammer) -> vet_gwm_pick
+ { wm_page == 1 and not (b17_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b17_gwm_learn(GWM_Broadsword) -> vet_gwm_pick
+ { wm_page == 1 and not (b17_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b17_gwm_learn(GWM_Bow) -> vet_gwm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> vet_gwm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> vet_gwm_pick
+ { b17_gwm_can_undo(6) == 1 } [Undo last] **Undo last** -> b17_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_gwm_review)
{""}**Grand Weaponmastery 6: {b17_gwm}.**
+ [Keep weapons] **Keep weapons** -> vet_weapons
+ [Undo last] **Undo last** -> b17_gwm_undo -> vet_gwm_pick
+ [Back to disciplines] **Back to disciplines** -> vet_disc_review
- (vet_weapons)
{""}**Veteran: carry up to 2 Weapons (Bow and Silver Bow count). ({weapons} Bow {b17_has_bow} Silver Bow {b17_has_silver_bow}.)**
+ { w_page == 0 and weapons ? Axe } [Drop Axe] **Drop Axe** ->
    ~ drop_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Axe) and b17_wiz_weapons_total() < 2 } [Axe] **Axe** ->
    ~ add_weapon(Axe)
    -> vet_weapons
+ { w_page == 0 and weapons ? Sword } [Drop Sword] **Drop Sword** ->
    ~ drop_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Sword) and b17_wiz_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    -> vet_weapons
+ { w_page == 0 and weapons ? Dagger } [Drop Dagger] **Drop Dagger** ->
    ~ drop_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Dagger) and b17_wiz_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    -> vet_weapons
+ { w_page == 0 and weapons ? Mace } [Drop Mace] **Drop Mace** ->
    ~ drop_weapon(Mace)
    -> vet_weapons
+ { w_page == 0 and not (weapons ? Mace) and b17_wiz_weapons_total() < 2 } [Mace] **Mace** ->
    ~ add_weapon(Mace)
    -> vet_weapons
+ { w_page == 1 and weapons ? Quarterstaff } [Drop Quarterstaff] **Drop Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Quarterstaff) and b17_wiz_weapons_total() < 2 } [Quarterstaff] **Quarterstaff** ->
    ~ add_weapon(Quarterstaff)
    -> vet_weapons
+ { w_page == 1 and weapons ? Spear } [Drop Spear] **Drop Spear** ->
    ~ drop_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Spear) and b17_wiz_weapons_total() < 2 } [Spear] **Spear** ->
    ~ add_weapon(Spear)
    -> vet_weapons
+ { w_page == 1 and weapons ? Warhammer } [Drop Warhammer] **Drop Warhammer** ->
    ~ drop_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Warhammer) and b17_wiz_weapons_total() < 2 } [Warhammer] **Warhammer** ->
    ~ add_weapon(Warhammer)
    -> vet_weapons
+ { w_page == 1 and weapons ? Broadsword } [Drop Broadsword] **Drop Broadsword** ->
    ~ drop_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? Broadsword) and b17_wiz_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    -> vet_weapons
+ { w_page == 1 and weapons ? BoneSword } [Drop Bone Sword] **Drop Bone Sword** ->
    ~ drop_weapon(BoneSword)
    -> vet_weapons
+ { w_page == 1 and not (weapons ? BoneSword) and b17_wiz_weapons_total() < 2 } [Bone Sword] **Bone Sword** ->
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
~ temp wiz_weap_bow = b17_wiz_weapons_total()
{""}**Veteran: carry Bow? (counts to 2 Weapon slots, used {wiz_weap_bow}/2.)**
+ { b17_has_bow == 1 or b17_wiz_weapons_total() < 2 } [Yes Bow] **Yes Bow** ->
    ~ b17_has_bow = 1
    -> vet_quiver
+ [No Bow] **No Bow** ->
    ~ b17_has_bow = 0
    -> vet_quiver
+ [Back] **Back** -> vet_weapons
- (vet_quiver)
{""}**Veteran: carry Quiver (6 Arrows, Special slung)?**
+ [Yes Quiver] **Yes Quiver** ->
    ~ b17_has_quiver = 1
    ~ b17_arrows = 6
    -> vet_sp_somm
+ [No Quiver] **No Quiver** ->
    ~ b17_has_quiver = 0
    ~ b17_arrows = 0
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
    ~ b17_has_vashna = 1
    -> vet_sp_bracers
+ [No Dagger of Vashna] **No Dagger of Vashna** ->
    ~ b17_has_vashna = 0
    -> vet_sp_bracers
+ [Back] **Back** -> vet_sp_crystal
- (vet_sp_bracers)
{""}**Veteran: carry Silver Bracers? (Special)**
+ [Yes Silver Bracers] **Yes Silver Bracers** ->
    ~ b17_has_silver_bracers = 1
    -> vet_sp_jewelmace
+ [No Silver Bracers] **No Silver Bracers** ->
    ~ b17_has_silver_bracers = 0
    -> vet_sp_jewelmace
+ [Back] **Back** -> vet_sp_vashna
- (vet_sp_jewelmace)
{""}**Veteran: carry Jewelled Mace? (Special)**
+ [Yes Jewelled Mace] **Yes Jewelled Mace** ->
    ~ b17_has_jewelled_mace = 1
    -> vet_sp_silverbow
+ [No Jewelled Mace] **No Jewelled Mace** ->
    ~ b17_has_jewelled_mace = 0
    -> vet_sp_silverbow
+ [Back] **Back** -> vet_sp_bracers
- (vet_sp_silverbow)
~ temp wiz_weap_silver = b17_wiz_weapons_total()
{""}**Veteran: carry Silver Bow of Duadon? (counts to 2 Weapon slots, used {wiz_weap_silver}/2.)**
+ { b17_wiz_weapons_total() < 2 or b17_has_silver_bow == 1 } [Yes Silver Bow] **Yes Silver Bow** ->
    ~ b17_has_silver_bow = 1
    -> vet_sp_helshezag
+ [No Silver Bow] **No Silver Bow** ->
    ~ b17_has_silver_bow = 0
    -> vet_sp_helshezag
+ [Back] **Back** -> vet_sp_jewelmace
- (vet_sp_helshezag)
{""}**Veteran: carry Helshezag? (Special)**
+ [Yes Helshezag] **Yes Helshezag** ->
    ~ b17_has_helshezag = 1
    -> vet_sp_kagonite
+ [No Helshezag] **No Helshezag** ->
    ~ b17_has_helshezag = 0
    -> vet_sp_kagonite
+ [Back] **Back** -> vet_sp_silverbow
- (vet_sp_kagonite)
{""}**Veteran: carry Kagonite Chainmail? (Special)**
+ [Yes Kagonite Chainmail] **Yes Kagonite Chainmail** ->
    ~ b17_has_kagonite = 1
    -> vet_sp_korlinium
+ [No Kagonite Chainmail] **No Kagonite Chainmail** ->
    ~ b17_has_kagonite = 0
    -> vet_sp_korlinium
+ [Back] **Back** -> vet_sp_helshezag
- (vet_sp_korlinium)
{""}**Veteran: carry Korlinium Scabbard? (Special)**
+ [Yes Korlinium Scabbard] **Yes Korlinium Scabbard** ->
    ~ b17_has_korlinium = 1
    -> vet_pack_rope
+ [No Korlinium Scabbard] **No Korlinium Scabbard** ->
    ~ b17_has_korlinium = 0
    -> vet_pack_rope
+ [Back] **Back** -> vet_sp_kagonite
- (vet_pack_rope)
~ temp pack_now_rope = pack_used()
{""}**Veteran: carry Rope? (Backpack, Pack {pack_now_rope}/10)**
+ { has_backpack == 1 and (b17_has_rope == 1 or pack_used() + 1 <= pack_cap) } [Yes Rope] **Yes Rope** ->
    ~ b17_has_rope = 1
    -> vet_pack_sabito
+ [No Rope] **No Rope** ->
    ~ b17_has_rope = 0
    -> vet_pack_sabito
+ [Back] **Back** -> vet_sp_korlinium
- (vet_pack_sabito)
~ temp pack_now_sab = pack_used()
{""}**Veteran: carry Sabito? (Backpack, Pack {pack_now_sab}/10)**
+ { has_backpack == 1 and (b17_has_sabito == 1 or pack_used() + 1 <= pack_cap) } [Yes Sabito] **Yes Sabito** ->
    ~ b17_has_sabito = 1
    -> vet_pack_laumspur
+ [No Sabito] **No Sabito** ->
    ~ b17_has_sabito = 0
    -> vet_pack_laumspur
+ [Back] **Back** -> vet_pack_rope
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
+ [Back] **Back** -> vet_pack_sabito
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
{ b17_bow_held() == 1 and b17_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - Quiver and Arrows are Armoury-only in this adventure.**
}
~ temp pack_now_review = pack_used()
{""}**Veteran hero ready. Grand Master: {grand_master}. GWM {b17_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}, Weapons {weapons}. Bow {b17_has_bow}. Silver Bow {b17_has_silver_bow}. Arrows {b17_arrows}. Meals {meals}, Pack {pack_now_review}/10, Special {special} (count {b17_special_count()} incl. toggles). Rank Sun Thane.**
+ [Keep hero] **Keep hero** -> vet_finish
+ [Restart Veteran] **Restart Veteran** -> veteran_character
+ [Back to Meals] **Back to Meals** -> vet_meals
- (vet_finish)
~ lw_end = lw_end_max
~ special += Map
~ temp pack_now_finish = pack_used()
{""}**Meals {meals}, Pack {pack_now_finish}/10, Special {special} (count {b17_special_count()} incl. toggles), Weapons {weapons}, Bow {b17_has_bow}, Silver Bow {b17_has_silver_bow}, Arrows {b17_arrows}. Laumspur doses {laumspur}.**
{""}**Grand Master: {grand_master}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}. Rank Sun Thane.**
->->

// New: RNT CS 25+/END 30+/Gold 20+ (reroll at stats) + pick 4 GM + GWM 2 + kit exactly 4-of-9 + Map.
=== new_character_new ===
~ b17_wiz_reset()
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
{ b17_has_gm(GrandWeaponmastery) == 0:
    ~ b17_gwm = ()
    ~ b17_gwm_undo1 = ()
    ~ b17_gwm_undo2 = ()
    ~ b17_gwm_undo3 = ()
    ~ b17_gwm_undo4 = ()
    ~ b17_gwm_undo5 = ()
    ~ b17_gwm_undo6 = ()
}
{""}**Choose 4 Grand Master Disciplines. ({4 - LIST_COUNT(grand_master)} left.) Picked: {grand_master}.**
+ { page == 0 and not b17_has_gm(GrandWeaponmastery) } [Grand Weaponmastery] **Grand Weaponmastery** -> b17_learn_gm(GrandWeaponmastery) -> pick
+ { page == 0 and not b17_has_gm(AnimalMastery) } [Animal Mastery] **Animal Mastery** -> b17_learn_gm(AnimalMastery) -> pick
+ { page == 0 and not b17_has_gm(Deliverance) } [Deliverance] **Deliverance** -> b17_learn_gm(Deliverance) -> pick
+ { page == 0 and not b17_has_gm(Assimilance) } [Assimilance] **Assimilance** -> b17_learn_gm(Assimilance) -> pick
+ { page == 1 and not b17_has_gm(GrandHuntmastery) } [Grand Huntmastery] **Grand Huntmastery** -> b17_learn_gm(GrandHuntmastery) -> pick
+ { page == 1 and not b17_has_gm(GrandPathsmanship) } [Grand Pathsmanship] **Grand Pathsmanship** -> b17_learn_gm(GrandPathsmanship) -> pick
+ { page == 1 and not b17_has_gm(KaiSurge) } [Kai-surge] **Kai-surge** -> b17_learn_gm(KaiSurge) -> pick
+ { page == 1 and not b17_has_gm(KaiScreen) } [Kai-screen] **Kai-screen** -> b17_learn_gm(KaiScreen) -> pick
+ { page == 2 and not b17_has_gm(GrandNexus) } [Grand Nexus] **Grand Nexus** -> b17_learn_gm(GrandNexus) -> pick
+ { page == 2 and not b17_has_gm(Telegnosis) } [Telegnosis] **Telegnosis** -> b17_learn_gm(Telegnosis) -> pick
+ { page == 2 and not b17_has_gm(MagiMagic) } [Magi-magic] **Magi-magic** -> b17_learn_gm(MagiMagic) -> pick
+ { page == 2 and not b17_has_gm(KaiAlchemy) } [Kai-alchemy] **Kai-alchemy** -> b17_learn_gm(KaiAlchemy) -> pick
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
+ { b17_gm_can_undo(4) == 1 } [Undo last] **Undo last** -> b17_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (review)
{""}**Picked 4: {grand_master}. Rank Kai Grand Defender.**
+ [Keep disciplines] **Keep disciplines** -> wm_check
+ [Undo last] **Undo last** -> b17_undo_gm -> pick
+ [Back to stats] **Back to stats** -> stats_stage
- (wm_check)
{ b17_has_gm(GrandWeaponmastery):
    -> wm_pick
- else:
    ~ b17_gwm = ()
    ~ b17_gwm_undo1 = ()
    ~ b17_gwm_undo2 = ()
    ~ b17_gwm_undo3 = ()
    ~ b17_gwm_undo4 = ()
    ~ b17_gwm_undo5 = ()
    ~ b17_gwm_undo6 = ()
    -> finish_kit
}
- (wm_pick)
{ LIST_COUNT(b17_gwm) >= 2:
    -> wm_review
}
{""}**Grand Weaponmastery: choose 2 weapons. ({2 - LIST_COUNT(b17_gwm)} left.) Picked: {b17_gwm}.**
+ { wm_page == 0 and not (b17_gwm ? GWM_Axe) } [Axe] **Axe** -> b17_gwm_learn(GWM_Axe) -> wm_pick
+ { wm_page == 0 and not (b17_gwm ? GWM_Sword) } [Sword] **Sword** -> b17_gwm_learn(GWM_Sword) -> wm_pick
+ { wm_page == 0 and not (b17_gwm ? GWM_ShortSword) } [Short Sword] **Short Sword** -> b17_gwm_learn(GWM_ShortSword) -> wm_pick
+ { wm_page == 0 and not (b17_gwm ? GWM_Dagger) } [Dagger] **Dagger** -> b17_gwm_learn(GWM_Dagger) -> wm_pick
+ { wm_page == 0 and not (b17_gwm ? GWM_Mace) } [Mace] **Mace** -> b17_gwm_learn(GWM_Mace) -> wm_pick
+ { wm_page == 1 and not (b17_gwm ? GWM_Quarterstaff) } [Quarterstaff] **Quarterstaff** -> b17_gwm_learn(GWM_Quarterstaff) -> wm_pick
+ { wm_page == 1 and not (b17_gwm ? GWM_Spear) } [Spear] **Spear** -> b17_gwm_learn(GWM_Spear) -> wm_pick
+ { wm_page == 1 and not (b17_gwm ? GWM_Warhammer) } [Warhammer] **Warhammer** -> b17_gwm_learn(GWM_Warhammer) -> wm_pick
+ { wm_page == 1 and not (b17_gwm ? GWM_Broadsword) } [Broadsword] **Broadsword** -> b17_gwm_learn(GWM_Broadsword) -> wm_pick
+ { wm_page == 1 and not (b17_gwm ? GWM_Bow) } [Bow (RNT +5)] **Bow (RNT +5)** -> b17_gwm_learn(GWM_Bow) -> wm_pick
+ { wm_page == 0 } [More weapons...] **More weapons...** ->
    ~ wm_page = 1
    -> wm_pick
+ { wm_page == 1 } [First weapons...] **First weapons...** ->
    ~ wm_page = 0
    -> wm_pick
+ { b17_gwm_can_undo(2) == 1 } [Undo last] **Undo last** -> b17_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (wm_review)
{""}**Grand Weaponmastery 2: {b17_gwm}.**
+ [Keep weapons] **Keep weapons** -> finish_kit
+ [Undo last] **Undo last** -> b17_gwm_undo -> wm_pick
+ [Back to disciplines] **Back to disciplines** -> review
- (finish_kit)
~ b17_reset_gear()
~ kit_picks = 0
~ kit_page = 0
-> armoury_pick
- (armoury_pick)
{ kit_picks >= 4:
    -> armoury_done
}
~ temp pack_now_arm = pack_used()
~ temp spec_now_arm = b17_special_count()
{""}**Outfitting: choose exactly 4 of 9 ({4 - kit_picks} left). Weapons {weapons}. Bow {b17_has_bow}. Arrows {b17_arrows}. Meals {meals}. Pack {pack_now_arm}/10. Special {special} (count {spec_now_arm} incl. toggles). Map/Backpack are not kit picks.**
+ { kit_page == 0 and not (weapons ? Broadsword) and b17_wiz_weapons_total() < 2 } [Broadsword] **Broadsword** ->
    ~ add_weapon(Broadsword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b17_can_take_bow() == 1 } [Bow] **Bow** ->
    ~ b17_has_bow = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and b17_has_quiver == 0 } [Quiver (6 Arrows)] **Quiver (6 Arrows)** ->
    ~ b17_has_quiver = 1
    ~ b17_arrows = 6
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Dagger) and b17_wiz_weapons_total() < 2 } [Dagger] **Dagger** ->
    ~ add_weapon(Dagger)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 0 and not (weapons ? Sword) and b17_wiz_weapons_total() < 2 } [Sword] **Sword** ->
    ~ add_weapon(Sword)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and meals == 0 and pack_used() + 2 <= pack_cap } [2 Meals] **2 Meals** ->
    ~ add_meals(2)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and b17_has_rope == 0 and pack_used() + 1 <= pack_cap } [Rope] **Rope** ->
    ~ b17_has_rope = 1
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and laumspur == 0 and pack ? Herbs == 0 and pack_used() + 1 <= pack_cap } [Laumspur Potion (1 dose)] **Laumspur Potion (1 dose)** ->
    ~ add_laumspur(1)
    ~ kit_picks = kit_picks + 1
    -> armoury_pick
+ { kit_page == 1 and not (weapons ? Axe) and b17_wiz_weapons_total() < 2 } [Axe] **Axe** ->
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
{ b17_bow_held() == 1 and b17_arrows == 0:
    {""}**Warning: Bow without Quiver/Arrows - Quiver and Arrows are Armoury-only in this adventure.**
}
{""}**Outfitting done. You keep a Backpack and a Map. Rank Kai Grand Defender.**
~ temp pack_now_new = pack_used()
{""}**Meals {meals}, Pack {pack_now_new}/10, Special {special} (count {b17_special_count()} incl. toggles), Weapons {weapons}, Bow {b17_has_bow}, Silver Bow {b17_has_silver_bow}, Arrows {b17_arrows}.**
{""}**Grand Master: {grand_master}. GWM {b17_gwm}. CS {lw_cs}, END {lw_end}/{lw_end_max}, Gold {gold}, Rank Kai Grand Defender.**
+ [Keep hero] **Keep hero** ->->
+ [Restart outfitting] **Restart outfitting** -> finish_kit
+ [Restart New] **Restart New** -> new_character_new
