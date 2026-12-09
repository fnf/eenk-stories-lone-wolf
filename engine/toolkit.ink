// toolkit.ink - Lone Wolf shared engine core (Ink 1.1, inkcpp), Wave 3.
// Union of Book 1/2/3 toolkits: each unit byte-identical in all books, or the
// evolved superset (older behaviour preserved: union LISTs hold unheld entries
// inert; union VARs default 0). Per-book divergences (creation wizards, combat
// variants, dose/slot rules) live in bookXX/rules.ink (core XOR per-book).
// Committable: original engine code, no Project Aon prose.
// Usage: mains INCLUDE engine/crt.ink + engine/toolkit.ink + book rules.ink.

// toolkit.ink — Lone Wolf Kai engine for eenk (Ink 1.1, inkcpp).
// Full-auto Inkle-like: auto combat/CRT/inventory/choice-filter. Text-only v1.
// Committable: original engine code, no Project Aon prose.
// Usage: mains INCLUDE crt.ink + toolkit.ink (both, in that order).
// Compile: inklecate book03.ink -> inkcpp_cl -> eenk header -> .eenk (see book03/README).

// NOTE: mains must INCLUDE both crt.ink and toolkit.ink (inklecate resolves
// INCLUDE relative to the main file, so toolkit cannot pull crt itself).

// ---------- State ----------
VAR lw_cs = 10
VAR lw_end = 20
VAR lw_end_max = 20
VAR lw_dead = 0

LIST Disciplines = Camouflage, Hunting, SixthSense, Tracking, Healing, Weaponskill, Mindshield, Mindblast, AnimalKinship, MindOverMatter
VAR disciplines = ()

// Book03 P3: +BoneSword (Weapon, sect26 source, gate sect15)
LIST Armory = Axe, Sword, Dagger, Mace, Quarterstaff, Spear, Warhammer, Broadsword, BoneSword
VAR weapons = (Axe)
VAR ws_weapon = Sword // Weaponskill type; meaningful only if Weaponskill held

// Book03 P3: +GraveweedPotion/GallowbrushPotion (Backpack vials, gates sect44; consumption P4)
// Book03 P4: Firesphere->Special +Furs/Tent/AletherPotion (Red=LaumspurPotion kept)
// Book03 P10: +RedLaumspur (concentrated +5, gate 139 only; regular +4 no longer qualifies)
LIST PackGear = Rope, Potion, Key, Flask, Scroll, Gem, Amulet, Herbs, Tinderbox, CrystalStar, Torch, GoldenKey, SilverKey, VordakGem, VordakGem2, HealingPotion, OrangePotion, LaumspurPotion, GraveweedPotion, GallowbrushPotion, Furs, Tent, AletherPotion, RedLaumspur
VAR pack = ()
VAR meals = 1
VAR has_backpack = 1
VAR pack_cap = 8 // Book13 P0: per-book backpack cap (default 8 = Books 1-12; Book 13 rules sets 10 at start)
VAR laumspur = 0
VAR potion_active = 0
// Book03 P4: Alether one-combat flag + meal-skip flag (just_ate set at 295/309, consumed at 132; P13 comment fix was hunger)
VAR alether_active = 0
VAR just_ate = 0
VAR healing_potion = 0
VAR laumspur_potion = 0
// Book03 P10: Red concentrated doses (1 slot, N doses, +5 each)
VAR red_laumspur = 0
VAR got_327_papers = 0

// Book03 P3: +OrnateKey/GlowingCrystal/Diamond/BlueDisc/BlueTriangle/Effigy/Bracelet (gates 45/50/349/97/104/169/344/173/192; Bracelet P4 stability)
// Book03 P4: +Firesphere/SilverHelm/Waistcoat (jacket Special, +2CS helm, +2END waistcoat)
LIST SpecialGear = Map, Crystal, Medallion, WhitePass, RedPass, Ring, Statuette, Orb, Cloak, Pendant, Helmet, Chainmail, MagicSpear, Sommerswerd, Ticket, Seal, Shield, OrnateKey, GlowingCrystal, Diamond, BlueDisc, BlueTriangle, Effigy, Bracelet, Firesphere, SilverHelm, Waistcoat
VAR special = (Map)

VAR gold = 0
VAR combat_result = "" // "win" | "dead" | "evaded" | "timeout"
VAR last_rnt = 0
VAR last_ratio = 0
VAR last_save = 0 // Book03 P13: Javek venom save (preserves last_rnt combat RNT)
VAR creation_bonus = -1 // Book03 P13: dead (set -1 in 3 places, never read; kept for B1/B2 parity)
VAR suppress_unarmed = 0 // Book03 P13: B3 vestigial (0 draft setters, guards defense-only; Shield/Helm intentionally unsuppressed armour)
// Book02 P2: undead double-eloss flag (set per-combat by knots, cleared on exit)
VAR double_eloss = 0
// Book02 P2: Cartwheel once-token + global profit cap
// Book02 P3: Ticket moved PackGear->SpecialGear (sect10 Special Item, never theft/swap)
// Book02 P4: +Seal(Special, start-kit)/OrangePotion/LaumspurPotion(+5)/got_327_papers
// Book02 P5: +offer_buy_weapon/offer_buy_backpack, P9 prints backport (weapon/pack/herbs)
// Book02 P6: +combat_surprise/offer_laumspur_potion/pickup offers + Laumspur/Orange remove/swap
// Book02 P7: +Pass split/take_helpers/vordak-prints/Sword-WS guard/dead-guards/surprise-clamp
// Book02 P10: +P10 New/Veteran dispatcher/choose_path/veteran-6-pick/steppers
// Book02 P11: +Shield/bonus_shield/New pick-2/gold+10/vet-Shield
// Book02 P12: +Shield-unsuppress/MagicSpear-armed/vet-restart/armoury-Done0/meals-swap-print/vet-prompts (Orange inert, Sword+Broadsword verified)
VAR got_238_token = 0
VAR cart_won = 0
VAR undo1 = ()
VAR undo2 = ()
VAR undo3 = ()
VAR undo4 = ()
VAR undo5 = ()
VAR undo6 = ()
VAR undo7 = ()
VAR veteran_mode = 0
// Book03 P2: Baknar-oil smear flag (no slot, adventure-only)
// Book03 P12: oil adventure-long (smear persists all book, no per-combat clear by design)
VAR baknar_oil = 0
// Book03 P6: Kalkoth rib-blade flag (sect4 BoneSword only, +1 CS)
// Book03 P7: +take_pack_slots/take_silverhelm/capped-reset/buy-BoneSword/dedupe-clear
// Book03 P8: +undo7/6-or-7-discs/Sword-Waistcoat-Laumspur-vet/No-Seal/Outfitter-pick2/Laumspur+4/bold-cond
// Book03 P9: +verification-only (B2 P9-P12 toolkit present, no new logic)
// Book03 P10: +RedLaumspur(+5)/combat_kalkoth/slot-aware-swaps (closes P4-P9 deferrals)
// Book03 P11: +v10_* once-only/take_* dead-guards/vet-dedup (review round 3)
// Book03 P12: +Red-dedup/parity/combat-guards/slot-guards/zero-guards/wizard-Back (review round 4)
// Book03 P13: +Waistcoat-revert/vet-autoEND/potion-loops/slot-validate/capped-clear/dead-guards/Javek-save/oil-kalkoth-helpers (review round 5)
VAR bone_rib_plus = 0
// Book03 P10: Kalkoth carryover (138/263 evade -> 277/142 -> 32, was2 skips K3)
// Book03 P11: -1=dead(skip at 32) / 0=fresh(full) / >0=residual (P10 used 0 for both, refought dead)
VAR kalkoth1_end = 0
VAR kalkoth2_end = 0
VAR kalkoth3_end = 0
VAR kalkoth_was2 = 0
VAR kalkoth_foe_end = 0
VAR capped_foe_end = 0 // Wave3: hoisted from B3 carry knot (B2/B3 rules stale-clear it)
// Book03 P11: sect10 once-only flags (each liquid once: 90/171/289/225)
VAR v10_red = 0
VAR v10_orange = 0
VAR v10_green = 0
VAR v10_black = 0

// ---------- RNG ----------
=== function roll_rnt() ===
~ return RANDOM(0, 9)

// ---------- Disciplines ----------
=== function has_disc(d) ===
~ return disciplines ? d

=== function can_undo(page) ===
// P8: stack-based (page param kept for call-compat, ignored). Undo valid iff 1..4 picked.
{ LIST_COUNT(disciplines) == 0:
    ~ return 0
}
{ LIST_COUNT(disciplines) >= 5:
    ~ return 0
}
~ return 1

// Book02 P10: veteran 6-pick undo (page param compat, ignored).
=== function can_undo6(page) ===
{ LIST_COUNT(disciplines) == 0:
    ~ return 0
}
{ LIST_COUNT(disciplines) >= 6:
    ~ return 0
}
~ return 1

// Book03 P8: veteran 7th-pick undo (page param compat, ignored).
=== function bonus_mindblast(immune_mb) ===
{ has_disc(Mindblast) and immune_mb == 0:
    ~ return 2
}
~ return 0

=== function bonus_weaponskill() ===
{ suppress_unarmed == 1:
    ~ return 0
}
// Book02 P2: Sommerswerd counts as Sword/Broadsword for WS even when weapons list empty
{ has_sommerswerd() == 1 and has_disc(Weaponskill) and (ws_weapon == Sword or ws_weapon == Broadsword):
    ~ return 2
}
// Book02 P7: Sword wielded â€” non-sword WS gets no bonus (spec +8, not +10)
{ has_sommerswerd() == 1:
    ~ return 0
}
// Book02 P12: MagicSpear wielded (weapon-like Special) — WS Spear applies even when weapons list empty
{ has_disc(Weaponskill) and ws_weapon == Spear and special ? MagicSpear:
    ~ return 2
}
{ LIST_COUNT(weapons) == 0:
    ~ return 0
}
{ has_disc(Weaponskill) and weapons ? ws_weapon:
    ~ return 2
}
// Book03 P3: Bone Sword is a sword for WS
{ has_disc(Weaponskill) and ws_weapon == Sword and weapons ? BoneSword:
    ~ return 2
}
~ return 0

=== function unarmed_penalty() ===
{ suppress_unarmed == 1:
    ~ return 0
}
// Book02 P2: Sommerswerd wielded (weapon-like Special), never unarmed
{ has_sommerswerd() == 1:
    ~ return 0
}
// Book02 P12: MagicSpear wielded (weapon-like Special), never unarmed
{ special ? MagicSpear:
    ~ return 0
}
{ LIST_COUNT(weapons) == 0:
    ~ return -4
}
~ return 0

=== function bonus_potion() ===
{ potion_active == 1:
    ~ return 2
}
~ return 0

=== function drink_potion() ===
// P8: dead/active guards (defense in depth; offer_potion also guards).
{ lw_dead == 1:
    ~ return 0
}
{ potion_active == 1:
    ~ return 0
}
{ pack ? Potion == 0:
    ~ return 0
}
~ pack -= Potion
~ potion_active = 1
~ return 1

=== function clear_potion() ===
~ potion_active = 0
~ return 1

=== function drink_healing_potion() ===
// Book02 P7: dead guard (parity with drink_potion/eat_laumspur)
{ lw_dead == 1:
    ~ return 0
}
{ healing_potion <= 0:
    ~ return 0
}
{ pack ? HealingPotion == 0:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
~ healing_potion = healing_potion - 1
~ lw_end = lw_end + 4
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
{ healing_potion == 0:
    ~ pack -= HealingPotion
}
~ return 1

=== function effective_cs(immune_mb) ===
// Book03 P4: +alether/silverhelm
// Book03 P6: +rib-blade
~ return lw_cs + bonus_mindblast(immune_mb) + bonus_weaponskill() + bonus_potion() + bonus_alether() + bonus_sommerswerd() + bonus_shield() + bonus_silverhelm() + bonus_bonesword() + unarmed_penalty()

// Book02 P2: Sommerswerd (weapon-like Special, +8 CS; WS handled in bonus_weaponskill)
=== function has_sommerswerd() ===
{ special ? Sommerswerd:
    ~ return 1
}
~ return 0

=== function bonus_sommerswerd() ===
// Book02 P9: suppress guard (bare/Spear-only wrappers leak +8 without)
{ suppress_unarmed == 1:
    ~ return 0
}
{ has_sommerswerd() == 1:
    ~ return 8
}
~ return 0

=== function bonus_shield() ===
// Book02 P12: Shield Special +2 CS when held; armour, not weapon — stacks even in bare/Spear-only (P11 suppress reverted)
{ special ? Shield:
    ~ return 2
}
~ return 0

// Book03 P13: oil helpers (adventure-long, no per-combat clear; drafts keep direct for 0-divert)
=== function bonus_alether() ===
{ alether_active == 1:
    ~ return 4
}
~ return 0

=== function clear_alether() ===
~ alether_active = 0
~ return 1

=== function bonus_silverhelm() ===
{ special ? SilverHelm:
    ~ return 2
}
~ return 0

// Book03 P6: Kalkoth rib blade +1 (sect4 flag only, other BoneSwords +0)
=== function bonus_bonesword() ===
// Book03 P12: suppress guard (parity with bonus_weaponskill/sommerswerd, vestigial today)
{ suppress_unarmed == 1:
    ~ return 0
}
{ weapons ? BoneSword and bone_rib_plus == 1:
    ~ return 1
}
~ return 0

// ---------- Inventory (1 = ok, 0 = refused) ----------
=== function add_gold(n) ===
~ gold = gold + n
{ gold > 50:
    ~ gold = 50
}
{ gold < 0:
    ~ gold = 0
}
~ return 1

=== function add_weapon(w) ===
// P8: duplicate add returns 0 (LIST += is no-op, must not report success).
{ weapons ? w:
    ~ return 0
}
{ LIST_COUNT(weapons) >= 2:
    ~ return 0
}
~ weapons += w
~ return 1

=== function drop_weapon(w) ===
// Book03 P6: rib-blade flag clears when BoneSword leaves
~ weapons -= w
{ w == BoneSword:
    ~ bone_rib_plus = 0
}
~ return 1

// Book03 P4: multi-slot (Rope2/Furs2/Tent3)
=== function add_meals(n) ===
// P8: non-positive request is no-op.
{ n <= 0:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ pack_used() + n > pack_cap:
    ~ return 0
}
~ meals = meals + n
~ return 1

// P4: capped add, returns count actually added (0..n).
=== function add_meals_partial(n) ===
// P8: non-positive request is no-op.
{ n <= 0:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
~ temp space = pack_cap - pack_used()
{ space <= 0:
    ~ return 0
}
{ space > n:
    ~ space = n
}
~ meals = meals + space
~ return space

// P5: dose-merge pickup (1 slot, N doses).
=== function add_laumspur(n) ===
// P8: non-positive request must not create 0-dose Herbs slot.
{ n <= 0:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ pack ? Herbs:
    ~ laumspur = laumspur + n
    ~ return n
}
{ pack_used() >= pack_cap:
    ~ return 0
}
~ pack += Herbs
~ laumspur = laumspur + n
~ return n

// P8: Healing Potion pickup helper (1 slot, N doses; mirrors add_laumspur).
=== function add_healing_potion(n) ===
{ n <= 0:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ pack ? HealingPotion:
    ~ healing_potion = healing_potion + n
    ~ return n
}
{ pack_used() >= pack_cap:
    ~ return 0
}
~ pack += HealingPotion
~ healing_potion = healing_potion + n
~ return n

=== function add_laumspur_potion(n) ===
{ n <= 0:
    ~ return 0
}
{ has_backpack == 0:
    ~ return 0
}
{ pack ? LaumspurPotion:
    ~ laumspur_potion = laumspur_potion + n
    ~ return n
}
{ pack_used() >= pack_cap:
    ~ return 0
}
~ pack += LaumspurPotion
~ laumspur_potion = laumspur_potion + n
~ return n

=== function add_special(s) ===
// Book03 P12: dup guard (parity with add_weapon, LIST no-op must report 0)
{ special ? s:
    ~ return 0
}
~ special += s
~ return 1

// Book03 P4: SilverHelm/Waistcoat/backpack helpers
=== function has_vordak_gem() ===
{ pack ? VordakGem or pack ? VordakGem2:
    ~ return 1
}
~ return 0

=== function add_vordak_gem() ===
// P8: 3rd add returns 0 (both slots held).
{ pack ? VordakGem and pack ? VordakGem2:
    ~ return 0
}
{ not (pack ? VordakGem):
    ~ return add_pack(VordakGem)
}
~ return add_pack(VordakGem2)

=== function remove_one_vordak_gem() ===
{ pack ? VordakGem2:
    ~ pack -= VordakGem2
    ~ return 1
}
{ pack ? VordakGem:
    ~ pack -= VordakGem
    ~ return 1
}
~ return 0

// P4: deterministic single-item loss, least-critical-first (theft/break v1; choice UI deferred P5).
=== function remove_one_pack_item() ===
{ pack ? Rope:
    ~ pack -= Rope
    ~ return 1
}
{ pack ? Flask:
    ~ pack -= Flask
    ~ return 1
}
{ pack ? Ticket:
    ~ pack -= Ticket
    ~ return 1
}
{ pack ? Scroll:
    ~ pack -= Scroll
    ~ return 1
}
{ pack ? Potion:
    ~ pack -= Potion
    ~ return 1
}
{ pack ? Amulet:
    ~ pack -= Amulet
    ~ return 1
}
{ pack ? Herbs:
    ~ pack -= Herbs
    ~ laumspur = 0
    ~ return 1
}
{ pack ? HealingPotion:
    ~ pack -= HealingPotion
    ~ healing_potion = 0
    ~ return 1
}
{ pack ? LaumspurPotion:
    ~ pack -= LaumspurPotion
    ~ laumspur_potion = 0
    ~ return 1
}
// Book03 P10: Red theft pool (concentrated, after regular)
{ pack ? RedLaumspur:
    ~ pack -= RedLaumspur
    ~ red_laumspur = 0
    ~ return 1
}
{ pack ? OrangePotion:
    ~ pack -= OrangePotion
    ~ return 1
}
{ pack ? CrystalStar:
    ~ pack -= CrystalStar
    ~ return 1
}
{ pack ? Firesphere:
    ~ pack -= Firesphere
    ~ return 1
}
{ pack ? Key:
    ~ pack -= Key
    ~ return 1
}
{ pack ? Gem:
    ~ pack -= Gem
    ~ return 1
}
{ pack ? Tinderbox:
    ~ pack -= Tinderbox
    ~ return 1
}
{ pack ? Torch:
    ~ pack -= Torch
    ~ return 1
}
{ pack ? GoldenKey:
    ~ pack -= GoldenKey
    ~ return 1
}
{ pack ? SilverKey:
    ~ pack -= SilverKey
    ~ return 1
}
{ pack ? VordakGem:
    ~ pack -= VordakGem
    ~ return 1
}
{ pack ? VordakGem2:
    ~ pack -= VordakGem2
    ~ return 1
}
// Book03 P4: new Pack items (Firesphere branch above now dead, kept)
{ pack ? Furs:
    ~ pack -= Furs
    ~ return 1
}
{ pack ? Tent:
    ~ pack -= Tent
    ~ return 1
}
{ pack ? AletherPotion:
    ~ pack -= AletherPotion
    ~ return 1
}
{ pack ? GraveweedPotion:
    ~ pack -= GraveweedPotion
    ~ return 1
}
{ pack ? GallowbrushPotion:
    ~ pack -= GallowbrushPotion
    ~ return 1
}
~ return 0

=== function remove_one_weapon() ===
// P8: prefer dropping non-WS weapon (protect +2 bonus); tail returns 0.
{ LIST_COUNT(weapons) == 0:
    ~ return 0
}
// Pass 1: non-WS weapons first.
{ weapons ? Axe and not (has_disc(Weaponskill) and ws_weapon == Axe):
    ~ weapons -= Axe
    ~ return 1
}
{ weapons ? Dagger and not (has_disc(Weaponskill) and ws_weapon == Dagger):
    ~ weapons -= Dagger
    ~ return 1
}
{ weapons ? Mace and not (has_disc(Weaponskill) and ws_weapon == Mace):
    ~ weapons -= Mace
    ~ return 1
}
{ weapons ? Quarterstaff and not (has_disc(Weaponskill) and ws_weapon == Quarterstaff):
    ~ weapons -= Quarterstaff
    ~ return 1
}
{ weapons ? Spear and not (has_disc(Weaponskill) and ws_weapon == Spear):
    ~ weapons -= Spear
    ~ return 1
}
{ weapons ? Warhammer and not (has_disc(Weaponskill) and ws_weapon == Warhammer):
    ~ weapons -= Warhammer
    ~ return 1
}
{ weapons ? Sword and not (has_disc(Weaponskill) and ws_weapon == Sword):
    ~ weapons -= Sword
    ~ return 1
}
{ weapons ? Broadsword and not (has_disc(Weaponskill) and ws_weapon == Broadsword):
    ~ weapons -= Broadsword
    ~ return 1
}
// Book03 P3: BoneSword drop Pass1 (Sword-WS protects BoneSword)
// Book03 P6: rib-blade Pass1 clears flag
{ weapons ? BoneSword and not (has_disc(Weaponskill) and ws_weapon == Sword):
    ~ weapons -= BoneSword
    ~ bone_rib_plus = 0
    ~ return 1
}
// Pass 2: only WS weapon left (or no WS) â€” drop in fixed order.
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
// Book03 P3: BoneSword drop Pass2 (fixed order)
// Book03 P6: rib-blade Pass2 clears flag
{ weapons ? BoneSword:
    ~ weapons -= BoneSword
    ~ bone_rib_plus = 0
    ~ return 1
}
~ return 0

=== function remove_one_backpack_item_or_meal() ===
~ temp r = remove_one_pack_item()
{ r == 1:
    ~ return 1
}
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
~ return remove_one_weapon()

// ---------- Attrition ----------
// Call at end of each section: fought = 1 if combat happened, else 0.
=== function end_section_healing(fought) ===
{ fought == 0 and has_disc(Healing) and lw_end < lw_end_max and lw_dead == 0:
    ~ lw_end = lw_end + 1
}
~ return lw_end

// require_meal(is_wilderness): 1 = ate pack meal, 2 = hunted (no loss), 0 = starved (-3 END).
=== function require_meal(is_wilderness) ===
{ meals > 0:
    ~ meals = meals - 1
    ~ return 1
}
// P8: free Hunting before consuming Laumspur dose (no waste in wilderness).
{ is_wilderness == 1 and has_disc(Hunting):
    ~ return 2
}
{ laumspur > 0:
    ~ laumspur = laumspur - 1
    ~ lw_end = lw_end + 3
    { lw_end > lw_end_max:
        ~ lw_end = lw_end_max
    }
    { laumspur == 0:
        ~ pack -= Herbs
    }
    ~ return 1
}
~ lw_end = lw_end - 3
~ check_death()
~ return 0

// P4: manual Laumspur eat (+3, no meal significance) - choice UI deferred to P5.
// Book03 P4: crush/double-meal/wielded helpers
=== function eat_laumspur() ===
// P8: dead + full-END guards (mirror drink_healing_potion, no waste at cap).
{ lw_dead == 1:
    ~ return 0
}
{ lw_end >= lw_end_max:
    ~ return 0
}
{ laumspur <= 0:
    ~ return 0
}
~ laumspur = laumspur - 1
~ lw_end = lw_end + 3
{ lw_end > lw_end_max:
    ~ lw_end = lw_end_max
}
{ laumspur == 0:
    ~ pack -= Herbs
}
~ return 1

=== function check_death() ===
{ lw_end <= 0:
    ~ lw_end = 0
    ~ lw_dead = 1
}
~ return lw_dead

// ---------- Combat (tunnel; sets combat_result, returns via ->->) ----------
// name: display string; ecs/eend: enemy stats;
// allow_evade: 1 if section offers evade; evade_rounds: min rounds before evade;
// immune_mb: 1 if enemy immune to Mindblast.
// Choices: Evade / Press on / Fight to the end (auto). Condensed 2-line rounds.
=== offer_potion ===
// P8: callers offer before EACH combat until drunk (offer is free when active/empty).
// Potion lasts one combat (cleared on win/dead/evaded/timeout); Keep in fight1
// re-offers in fight2. Supersedes P6 first-only-per-knot.
{ lw_dead == 1:
    ->->
}
{ pack ? Potion == 0:
    ->->
}
{ potion_active == 1:
    ->->
}
+ [Drink Potion] **Drink Potion** ->
    ~ drink_potion()
    ->->
+ [Keep Potion] **Keep Potion** ->
    ->->

// Book03 P5: Alether pre-combat offer (+4 one combat, drink-before-fight)
=== offer_laumspur ===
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
{""}**END {lw_end}/{lw_end_max}, Herbs {laumspur} doses.**
+ [Eat Laumspur] **Eat Laumspur** ->
    ~ eat_laumspur()
    -> loop
+ [Keep Herbs] **Keep Herbs** ->
    ->->

=== offer_healing_potion ===
// Post-combat only. Do not offer pre-combat.
// Book03 P13: loop (was single-shot, 2nd dose unreachable)
{ lw_dead == 1:
    ->->
}
{ healing_potion <= 0:
    ->->
}
{ pack ? HealingPotion == 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
- (loop)
{ healing_potion <= 0:
    ->->
}
{ pack ? HealingPotion == 0:
    ->->
}
{ lw_end >= lw_end_max:
    ->->
}
{""}**END {lw_end}/{lw_end_max}, Healing {healing_potion} doses.**
+ [Drink Healing Potion] **Drink Healing Potion** ->
    ~ drink_healing_potion()
    -> loop
+ [Keep Healing Potion] **Keep Healing Potion** ->
    ->->

=== offer_weapon(w) ===
// Book02 P9: dead guard (parity with offer_potion)
{ lw_dead == 1:
    ->->
}
{ weapons ? w:
    ->->
}
+ { LIST_COUNT(weapons) < 2 } [Take {w}] **Take {w}** ->
    ~ add_weapon(w)
    {""}**Took {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Axe } [Swap Axe] **Swap Axe** ->
    ~ drop_weapon(Axe)
    ~ add_weapon(w)
    {""}**Swapped Axe for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Sword } [Swap Sword] **Swap Sword** ->
    ~ drop_weapon(Sword)
    ~ add_weapon(w)
    {""}**Swapped Sword for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Dagger } [Swap Dagger] **Swap Dagger** ->
    ~ drop_weapon(Dagger)
    ~ add_weapon(w)
    {""}**Swapped Dagger for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Mace } [Swap Mace] **Swap Mace** ->
    ~ drop_weapon(Mace)
    ~ add_weapon(w)
    {""}**Swapped Mace for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Quarterstaff } [Swap Quarterstaff] **Swap Quarterstaff** ->
    ~ drop_weapon(Quarterstaff)
    ~ add_weapon(w)
    {""}**Swapped Quarterstaff for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Spear } [Swap Spear] **Swap Spear** ->
    ~ drop_weapon(Spear)
    ~ add_weapon(w)
    {""}**Swapped Spear for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Warhammer } [Swap Warhammer] **Swap Warhammer** ->
    ~ drop_weapon(Warhammer)
    ~ add_weapon(w)
    {""}**Swapped Warhammer for {w}. Weapons: {weapons}.**
    ->->
+ { LIST_COUNT(weapons) >= 2 and weapons ? Broadsword } [Swap Broadsword] **Swap Broadsword** ->
    ~ drop_weapon(Broadsword)
    ~ add_weapon(w)
    {""}**Swapped Broadsword for {w}. Weapons: {weapons}.**
    ->->
// Book03 P3: BoneSword swap (Weapon, sect26 source)
+ { LIST_COUNT(weapons) >= 2 and weapons ? BoneSword } [Swap BoneSword] **Swap BoneSword** ->
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Swapped BoneSword for {w}. Weapons: {weapons}.**
    ->->
+ [Leave Weapon] **Leave Weapon** ->
    ->->

=== offer_pack(item) ===
// Book02 P9: dead guard (parity with offer_potion)
{ lw_dead == 1:
    ->->
}
{ has_backpack == 0:
    ->->
}
{ pack ? item:
    ->->
}
+ { pack_used() < pack_cap } [Take {item}] **Take {item}** ->
    ~ add_pack(item)
    {""}**Took {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Rope } [Swap Rope] **Swap Rope** ->
    ~ pack -= Rope
    ~ add_pack(item)
    {""}**Swapped Rope for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Potion } [Swap Potion] **Swap Potion** ->
    ~ pack -= Potion
    ~ add_pack(item)
    {""}**Swapped Potion for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Key } [Swap Key] **Swap Key** ->
    ~ pack -= Key
    ~ add_pack(item)
    {""}**Swapped Key for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Flask } [Swap Flask] **Swap Flask** ->
    ~ pack -= Flask
    ~ add_pack(item)
    {""}**Swapped Flask for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Scroll } [Swap Scroll] **Swap Scroll** ->
    ~ pack -= Scroll
    ~ add_pack(item)
    {""}**Swapped Scroll for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Gem } [Swap Gem] **Swap Gem** ->
    ~ pack -= Gem
    ~ add_pack(item)
    {""}**Swapped Gem for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Amulet } [Swap Amulet] **Swap Amulet** ->
    ~ pack -= Amulet
    ~ add_pack(item)
    {""}**Swapped Amulet for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Herbs } [Swap Herbs ({laumspur})] **Swap Herbs ({laumspur})** ->
    ~ pack -= Herbs
    ~ laumspur = 0
    ~ add_pack(item)
    {""}**Swapped Herbs for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? HealingPotion } [Swap HealingPotion] **Swap HealingPotion** ->
    ~ pack -= HealingPotion
    ~ healing_potion = 0
    ~ add_pack(item)
    {""}**Swapped HealingPotion for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? LaumspurPotion } [Swap LaumspurPotion] **Swap LaumspurPotion** ->
    ~ pack -= LaumspurPotion
    ~ laumspur_potion = 0
    ~ add_pack(item)
    {""}**Swapped LaumspurPotion for {item}. Pack: {pack}.**
    ->->
// Book03 P10: Red swap (concentrated)
+ { pack_used() >= pack_cap and pack ? RedLaumspur } [Swap RedLaumspur] **Swap RedLaumspur** ->
    ~ pack -= RedLaumspur
    ~ red_laumspur = 0
    ~ add_pack(item)
    {""}**Swapped RedLaumspur for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? OrangePotion } [Swap OrangePotion] **Swap OrangePotion** ->
    ~ pack -= OrangePotion
    ~ add_pack(item)
    {""}**Swapped OrangePotion for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Tinderbox } [Swap Tinderbox] **Swap Tinderbox** ->
    ~ pack -= Tinderbox
    ~ add_pack(item)
    {""}**Swapped Tinderbox for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Ticket } [Swap Ticket] **Swap Ticket** ->
    ~ pack -= Ticket
    ~ add_pack(item)
    {""}**Swapped Ticket for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? CrystalStar } [Swap CrystalStar] **Swap CrystalStar** ->
    ~ pack -= CrystalStar
    ~ add_pack(item)
    {""}**Swapped CrystalStar for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Firesphere } [Swap Firesphere] **Swap Firesphere** ->
    ~ pack -= Firesphere
    ~ add_pack(item)
    {""}**Swapped Firesphere for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Torch } [Swap Torch] **Swap Torch** ->
    ~ pack -= Torch
    ~ add_pack(item)
    {""}**Swapped Torch for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? GoldenKey } [Swap GoldenKey] **Swap GoldenKey** ->
    ~ pack -= GoldenKey
    ~ add_pack(item)
    {""}**Swapped GoldenKey for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? SilverKey } [Swap SilverKey] **Swap SilverKey** ->
    ~ pack -= SilverKey
    ~ add_pack(item)
    {""}**Swapped SilverKey for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? VordakGem } [Swap Vordak Gem] **Swap Vordak Gem** ->
    ~ pack -= VordakGem
    ~ add_pack(item)
    {""}**Swapped Vordak Gem for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? VordakGem2 } [Swap Vordak Gem] **Swap Vordak Gem** ->
    ~ pack -= VordakGem2
    ~ add_pack(item)
    {""}**Swapped Vordak Gem for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and meals > 0 } [Swap Meal] **Swap Meal** ->
    ~ meals = meals - 1
    ~ add_pack(item)
    {""}**Swapped Meal for {item}. Pack: {pack}.**
    ->->
// Book03 P5: new-item swaps (Furs2/Tent3/Alether/Graveweed/Gallowbrush)
+ { pack_used() >= pack_cap and pack ? Furs } [Swap Furs] **Swap Furs** ->
    ~ pack -= Furs
    ~ add_pack(item)
    {""}**Swapped Furs for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Tent } [Swap Tent] **Swap Tent** ->
    ~ pack -= Tent
    ~ add_pack(item)
    {""}**Swapped Tent for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? AletherPotion } [Swap AletherPotion] **Swap AletherPotion** ->
    ~ pack -= AletherPotion
    ~ add_pack(item)
    {""}**Swapped AletherPotion for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? GraveweedPotion } [Swap GraveweedPotion] **Swap GraveweedPotion** ->
    ~ pack -= GraveweedPotion
    ~ add_pack(item)
    {""}**Swapped GraveweedPotion for {item}. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? GallowbrushPotion } [Swap GallowbrushPotion] **Swap GallowbrushPotion** ->
    ~ pack -= GallowbrushPotion
    ~ add_pack(item)
    {""}**Swapped GallowbrushPotion for {item}. Pack: {pack}.**
    ->->
+ [Leave Item] **Leave Item** ->
    ->->

// Book03 P5: multi-slot offer (Rope2/Furs2/Tent3, Take-if-fits + Leave, no swaps v1)
// Book03 P10: slot-aware swaps (freed+used+incoming<=pack_cap, dose clears)
=== offer_laumspur_pickup(doses) ===
// Book02 P9: dead guard (parity with offer_potion)
{ lw_dead == 1:
    ->->
}
{ has_backpack == 0:
    ->->
}
// Book03 P12: zero guard (offer_laumspur_pickup, no Take-0 UI)
{ doses <= 0:
    ->->
}
+ { pack ? Herbs or pack_used() < pack_cap } [Take {doses} Herbs] **Take {doses} Herbs** ->
    ~ add_laumspur(doses)
    {""}**Took {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? Rope } [Swap Rope] **Swap Rope** ->
    ~ pack -= Rope
    ~ add_laumspur(doses)
    {""}**Swapped Rope for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? Potion } [Swap Potion] **Swap Potion** ->
    ~ pack -= Potion
    ~ add_laumspur(doses)
    {""}**Swapped Potion for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? Key } [Swap Key] **Swap Key** ->
    ~ pack -= Key
    ~ add_laumspur(doses)
    {""}**Swapped Key for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? Flask } [Swap Flask] **Swap Flask** ->
    ~ pack -= Flask
    ~ add_laumspur(doses)
    {""}**Swapped Flask for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? Scroll } [Swap Scroll] **Swap Scroll** ->
    ~ pack -= Scroll
    ~ add_laumspur(doses)
    {""}**Swapped Scroll for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? Gem } [Swap Gem] **Swap Gem** ->
    ~ pack -= Gem
    ~ add_laumspur(doses)
    {""}**Swapped Gem for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? Amulet } [Swap Amulet] **Swap Amulet** ->
    ~ pack -= Amulet
    ~ add_laumspur(doses)
    {""}**Swapped Amulet for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? Tinderbox } [Swap Tinderbox] **Swap Tinderbox** ->
    ~ pack -= Tinderbox
    ~ add_laumspur(doses)
    {""}**Swapped Tinderbox for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? Ticket } [Swap Ticket] **Swap Ticket** ->
    ~ pack -= Ticket
    ~ add_laumspur(doses)
    {""}**Swapped Ticket for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? CrystalStar } [Swap CrystalStar] **Swap CrystalStar** ->
    ~ pack -= CrystalStar
    ~ add_laumspur(doses)
    {""}**Swapped CrystalStar for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? Firesphere } [Swap Firesphere] **Swap Firesphere** ->
    ~ pack -= Firesphere
    ~ add_laumspur(doses)
    {""}**Swapped Firesphere for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? Torch } [Swap Torch] **Swap Torch** ->
    ~ pack -= Torch
    ~ add_laumspur(doses)
    {""}**Swapped Torch for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? GoldenKey } [Swap GoldenKey] **Swap GoldenKey** ->
    ~ pack -= GoldenKey
    ~ add_laumspur(doses)
    {""}**Swapped GoldenKey for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? SilverKey } [Swap SilverKey] **Swap SilverKey** ->
    ~ pack -= SilverKey
    ~ add_laumspur(doses)
    {""}**Swapped SilverKey for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? VordakGem } [Swap Vordak Gem] **Swap Vordak Gem** ->
    ~ pack -= VordakGem
    ~ add_laumspur(doses)
    {""}**Swapped Vordak Gem for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? VordakGem2 } [Swap Vordak Gem] **Swap Vordak Gem** ->
    ~ pack -= VordakGem2
    ~ add_laumspur(doses)
    {""}**Swapped Vordak Gem for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? HealingPotion } [Swap HealingPotion] **Swap HealingPotion** ->
    ~ pack -= HealingPotion
    ~ healing_potion = 0
    ~ add_laumspur(doses)
    {""}**Swapped HealingPotion for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? LaumspurPotion } [Swap LaumspurPotion] **Swap LaumspurPotion** ->
    ~ pack -= LaumspurPotion
    ~ laumspur_potion = 0
    ~ add_laumspur(doses)
    {""}**Swapped LaumspurPotion for {doses} Herbs ({laumspur} doses).**
    ->->
// Book03 P10: Red swap (concentrated)
// Book03 P12: dedup (P10 inserted twice, 2nd branch showed duplicate UI)
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? RedLaumspur } [Swap RedLaumspur] **Swap RedLaumspur** ->
    ~ pack -= RedLaumspur
    ~ red_laumspur = 0
    ~ add_laumspur(doses)
    {""}**Swapped RedLaumspur for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? OrangePotion } [Swap OrangePotion] **Swap OrangePotion** ->
    ~ pack -= OrangePotion
    ~ add_laumspur(doses)
    {""}**Swapped OrangePotion for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and meals > 0 } [Swap Meal] **Swap Meal** ->
    ~ meals = meals - 1
    ~ add_laumspur(doses)
    {""}**Swapped Meal for {doses} Herbs ({laumspur} doses).**
    ->->
// Book03 P5: new-item swaps (Furs2/Tent3/Alether/Graveweed/Gallowbrush)
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? Furs } [Swap Furs] **Swap Furs** ->
    ~ pack -= Furs
    ~ add_laumspur(doses)
    {""}**Swapped Furs for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? Tent } [Swap Tent] **Swap Tent** ->
    ~ pack -= Tent
    ~ add_laumspur(doses)
    {""}**Swapped Tent for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? AletherPotion } [Swap AletherPotion] **Swap AletherPotion** ->
    ~ pack -= AletherPotion
    ~ add_laumspur(doses)
    {""}**Swapped AletherPotion for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? GraveweedPotion } [Swap GraveweedPotion] **Swap GraveweedPotion** ->
    ~ pack -= GraveweedPotion
    ~ add_laumspur(doses)
    {""}**Swapped GraveweedPotion for {doses} Herbs ({laumspur} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? Herbs) and pack ? GallowbrushPotion } [Swap GallowbrushPotion] **Swap GallowbrushPotion** ->
    ~ pack -= GallowbrushPotion
    ~ add_laumspur(doses)
    {""}**Swapped GallowbrushPotion for {doses} Herbs ({laumspur} doses).**
    ->->
+ [Leave Herbs] **Leave Herbs** ->
    ->->

=== offer_healing_potion_pickup(doses) ===
// Book02 P9: dead guard (parity with offer_potion)
{ lw_dead == 1:
    ->->
}
// Book02 P6: dose-merge pickup (HealingPotion, healing_potion doses).
{ has_backpack == 0:
    ->->
}
// Book03 P12: zero guard (offer_healing_potion_pickup, no Take-0 UI)
{ doses <= 0:
    ->->
}
+ { pack ? HealingPotion or pack_used() < pack_cap } [Take {doses} HealingPotion] **Take {doses} HealingPotion** ->
    ~ add_healing_potion(doses)
    {""}**Took {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? Rope } [Swap Rope] **Swap Rope** ->
    ~ pack -= Rope
    ~ add_healing_potion(doses)
    {""}**Swapped Rope for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? Potion } [Swap Potion] **Swap Potion** ->
    ~ pack -= Potion
    ~ add_healing_potion(doses)
    {""}**Swapped Potion for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? Key } [Swap Key] **Swap Key** ->
    ~ pack -= Key
    ~ add_healing_potion(doses)
    {""}**Swapped Key for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? Flask } [Swap Flask] **Swap Flask** ->
    ~ pack -= Flask
    ~ add_healing_potion(doses)
    {""}**Swapped Flask for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? Scroll } [Swap Scroll] **Swap Scroll** ->
    ~ pack -= Scroll
    ~ add_healing_potion(doses)
    {""}**Swapped Scroll for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? Gem } [Swap Gem] **Swap Gem** ->
    ~ pack -= Gem
    ~ add_healing_potion(doses)
    {""}**Swapped Gem for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? Amulet } [Swap Amulet] **Swap Amulet** ->
    ~ pack -= Amulet
    ~ add_healing_potion(doses)
    {""}**Swapped Amulet for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? Herbs } [Swap Herbs ({laumspur})] **Swap Herbs ({laumspur})** ->
    ~ pack -= Herbs
    ~ laumspur = 0
    ~ add_healing_potion(doses)
    {""}**Swapped Herbs for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? Tinderbox } [Swap Tinderbox] **Swap Tinderbox** ->
    ~ pack -= Tinderbox
    ~ add_healing_potion(doses)
    {""}**Swapped Tinderbox for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? CrystalStar } [Swap CrystalStar] **Swap CrystalStar** ->
    ~ pack -= CrystalStar
    ~ add_healing_potion(doses)
    {""}**Swapped CrystalStar for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? Firesphere } [Swap Firesphere] **Swap Firesphere** ->
    ~ pack -= Firesphere
    ~ add_healing_potion(doses)
    {""}**Swapped Firesphere for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? Torch } [Swap Torch] **Swap Torch** ->
    ~ pack -= Torch
    ~ add_healing_potion(doses)
    {""}**Swapped Torch for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? GoldenKey } [Swap GoldenKey] **Swap GoldenKey** ->
    ~ pack -= GoldenKey
    ~ add_healing_potion(doses)
    {""}**Swapped GoldenKey for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? SilverKey } [Swap SilverKey] **Swap SilverKey** ->
    ~ pack -= SilverKey
    ~ add_healing_potion(doses)
    {""}**Swapped SilverKey for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? VordakGem } [Swap Vordak Gem] **Swap Vordak Gem** ->
    ~ pack -= VordakGem
    ~ add_healing_potion(doses)
    {""}**Swapped Vordak Gem for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? VordakGem2 } [Swap Vordak Gem] **Swap Vordak Gem** ->
    ~ pack -= VordakGem2
    ~ add_healing_potion(doses)
    {""}**Swapped Vordak Gem for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? LaumspurPotion } [Swap LaumspurPotion] **Swap LaumspurPotion** ->
    ~ pack -= LaumspurPotion
    ~ laumspur_potion = 0
    ~ add_healing_potion(doses)
    {""}**Swapped LaumspurPotion for {doses} HealingPotion ({healing_potion} doses).**
    ->->
// Book03 P10: Red swap (concentrated)
// Book03 P12: dedup (P10 inserted twice, 2nd branch showed duplicate UI)
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? RedLaumspur } [Swap RedLaumspur] **Swap RedLaumspur** ->
    ~ pack -= RedLaumspur
    ~ red_laumspur = 0
    ~ add_healing_potion(doses)
    {""}**Swapped RedLaumspur for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? OrangePotion } [Swap OrangePotion] **Swap OrangePotion** ->
    ~ pack -= OrangePotion
    ~ add_healing_potion(doses)
    {""}**Swapped OrangePotion for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and meals > 0 } [Swap Meal] **Swap Meal** ->
    ~ meals = meals - 1
    ~ add_healing_potion(doses)
    {""}**Swapped Meal for {doses} HealingPotion ({healing_potion} doses).**
    ->->
// Book03 P5: new-item swaps (Furs2/Tent3/Alether/Graveweed/Gallowbrush)
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? Furs } [Swap Furs] **Swap Furs** ->
    ~ pack -= Furs
    ~ add_healing_potion(doses)
    {""}**Swapped Furs for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? Tent } [Swap Tent] **Swap Tent** ->
    ~ pack -= Tent
    ~ add_healing_potion(doses)
    {""}**Swapped Tent for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? AletherPotion } [Swap AletherPotion] **Swap AletherPotion** ->
    ~ pack -= AletherPotion
    ~ add_healing_potion(doses)
    {""}**Swapped AletherPotion for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? GraveweedPotion } [Swap GraveweedPotion] **Swap GraveweedPotion** ->
    ~ pack -= GraveweedPotion
    ~ add_healing_potion(doses)
    {""}**Swapped GraveweedPotion for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? HealingPotion) and pack ? GallowbrushPotion } [Swap GallowbrushPotion] **Swap GallowbrushPotion** ->
    ~ pack -= GallowbrushPotion
    ~ add_healing_potion(doses)
    {""}**Swapped GallowbrushPotion for {doses} HealingPotion ({healing_potion} doses).**
    ->->
+ [Leave HealingPotion] **Leave HealingPotion** ->
    ->->

=== offer_laumspur_potion_pickup(doses) ===
// Book02 P9: dead guard (parity with offer_potion)
{ lw_dead == 1:
    ->->
}
// Book02 P6: dose-merge pickup (LaumspurPotion, laumspur_potion doses).
{ has_backpack == 0:
    ->->
}
// Book03 P12: zero guard (offer_laumspur_potion_pickup, no Take-0 UI)
{ doses <= 0:
    ->->
}
+ { pack ? LaumspurPotion or pack_used() < pack_cap } [Take {doses} LaumspurPotion] **Take {doses} LaumspurPotion** ->
    ~ add_laumspur_potion(doses)
    {""}**Took {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? Rope } [Swap Rope] **Swap Rope** ->
    ~ pack -= Rope
    ~ add_laumspur_potion(doses)
    {""}**Swapped Rope for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? Potion } [Swap Potion] **Swap Potion** ->
    ~ pack -= Potion
    ~ add_laumspur_potion(doses)
    {""}**Swapped Potion for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? Key } [Swap Key] **Swap Key** ->
    ~ pack -= Key
    ~ add_laumspur_potion(doses)
    {""}**Swapped Key for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? Flask } [Swap Flask] **Swap Flask** ->
    ~ pack -= Flask
    ~ add_laumspur_potion(doses)
    {""}**Swapped Flask for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? Scroll } [Swap Scroll] **Swap Scroll** ->
    ~ pack -= Scroll
    ~ add_laumspur_potion(doses)
    {""}**Swapped Scroll for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? Gem } [Swap Gem] **Swap Gem** ->
    ~ pack -= Gem
    ~ add_laumspur_potion(doses)
    {""}**Swapped Gem for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? Amulet } [Swap Amulet] **Swap Amulet** ->
    ~ pack -= Amulet
    ~ add_laumspur_potion(doses)
    {""}**Swapped Amulet for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? Herbs } [Swap Herbs ({laumspur})] **Swap Herbs ({laumspur})** ->
    ~ pack -= Herbs
    ~ laumspur = 0
    ~ add_laumspur_potion(doses)
    {""}**Swapped Herbs for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? Tinderbox } [Swap Tinderbox] **Swap Tinderbox** ->
    ~ pack -= Tinderbox
    ~ add_laumspur_potion(doses)
    {""}**Swapped Tinderbox for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? CrystalStar } [Swap CrystalStar] **Swap CrystalStar** ->
    ~ pack -= CrystalStar
    ~ add_laumspur_potion(doses)
    {""}**Swapped CrystalStar for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? Firesphere } [Swap Firesphere] **Swap Firesphere** ->
    ~ pack -= Firesphere
    ~ add_laumspur_potion(doses)
    {""}**Swapped Firesphere for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? Torch } [Swap Torch] **Swap Torch** ->
    ~ pack -= Torch
    ~ add_laumspur_potion(doses)
    {""}**Swapped Torch for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? GoldenKey } [Swap GoldenKey] **Swap GoldenKey** ->
    ~ pack -= GoldenKey
    ~ add_laumspur_potion(doses)
    {""}**Swapped GoldenKey for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? SilverKey } [Swap SilverKey] **Swap SilverKey** ->
    ~ pack -= SilverKey
    ~ add_laumspur_potion(doses)
    {""}**Swapped SilverKey for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? VordakGem } [Swap Vordak Gem] **Swap Vordak Gem** ->
    ~ pack -= VordakGem
    ~ add_laumspur_potion(doses)
    {""}**Swapped Vordak Gem for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? VordakGem2 } [Swap Vordak Gem] **Swap Vordak Gem** ->
    ~ pack -= VordakGem2
    ~ add_laumspur_potion(doses)
    {""}**Swapped Vordak Gem for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? HealingPotion } [Swap HealingPotion] **Swap HealingPotion** ->
    ~ pack -= HealingPotion
    ~ healing_potion = 0
    ~ add_laumspur_potion(doses)
    {""}**Swapped HealingPotion for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? OrangePotion } [Swap OrangePotion] **Swap OrangePotion** ->
    ~ pack -= OrangePotion
    ~ add_laumspur_potion(doses)
    {""}**Swapped OrangePotion for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
// Book03 P10: Red swap (concentrated)
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? RedLaumspur } [Swap RedLaumspur] **Swap RedLaumspur** ->
    ~ pack -= RedLaumspur
    ~ red_laumspur = 0
    ~ add_laumspur_potion(doses)
    {""}**Swapped RedLaumspur for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and meals > 0 } [Swap Meal] **Swap Meal** ->
    ~ meals = meals - 1
    ~ add_laumspur_potion(doses)
    {""}**Swapped Meal for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
// Book03 P5: new-item swaps (Furs2/Tent3/Alether/Graveweed/Gallowbrush)
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? Furs } [Swap Furs] **Swap Furs** ->
    ~ pack -= Furs
    ~ add_laumspur_potion(doses)
    {""}**Swapped Furs for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? Tent } [Swap Tent] **Swap Tent** ->
    ~ pack -= Tent
    ~ add_laumspur_potion(doses)
    {""}**Swapped Tent for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? AletherPotion } [Swap AletherPotion] **Swap AletherPotion** ->
    ~ pack -= AletherPotion
    ~ add_laumspur_potion(doses)
    {""}**Swapped AletherPotion for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? GraveweedPotion } [Swap GraveweedPotion] **Swap GraveweedPotion** ->
    ~ pack -= GraveweedPotion
    ~ add_laumspur_potion(doses)
    {""}**Swapped GraveweedPotion for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ { pack_used() >= pack_cap and not (pack ? LaumspurPotion) and pack ? GallowbrushPotion } [Swap GallowbrushPotion] **Swap GallowbrushPotion** ->
    ~ pack -= GallowbrushPotion
    ~ add_laumspur_potion(doses)
    {""}**Swapped GallowbrushPotion for {doses} LaumspurPotion ({laumspur_potion} doses).**
    ->->
+ [Leave LaumspurPotion] **Leave LaumspurPotion** ->
    ->->

// Book03 P10: Red concentrated pickup (1 slot, N doses, +5 each; gate 139 antidote)
=== offer_vordak ===
// Book02 P9: dead guard (parity with offer_potion)
{ lw_dead == 1:
    ->->
}
{ has_backpack == 0:
    ->->
}
{ pack ? VordakGem and pack ? VordakGem2:
    ->->
}
+ { pack_used() < pack_cap } [Take Vordak Gem] **Take Vordak Gem** ->
    ~ add_vordak_gem()
    {""}**Took Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Rope } [Swap Rope] **Swap Rope** ->
    ~ pack -= Rope
    ~ add_vordak_gem()
    {""}**Swapped Rope for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Potion } [Swap Potion] **Swap Potion** ->
    ~ pack -= Potion
    ~ add_vordak_gem()
    {""}**Swapped Potion for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Key } [Swap Key] **Swap Key** ->
    ~ pack -= Key
    ~ add_vordak_gem()
    {""}**Swapped Key for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Flask } [Swap Flask] **Swap Flask** ->
    ~ pack -= Flask
    ~ add_vordak_gem()
    {""}**Swapped Flask for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Scroll } [Swap Scroll] **Swap Scroll** ->
    ~ pack -= Scroll
    ~ add_vordak_gem()
    {""}**Swapped Scroll for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Gem } [Swap Gem] **Swap Gem** ->
    ~ pack -= Gem
    ~ add_vordak_gem()
    {""}**Swapped Gem for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Amulet } [Swap Amulet] **Swap Amulet** ->
    ~ pack -= Amulet
    ~ add_vordak_gem()
    {""}**Swapped Amulet for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Herbs } [Swap Herbs ({laumspur})] **Swap Herbs ({laumspur})** ->
    ~ pack -= Herbs
    ~ laumspur = 0
    ~ add_vordak_gem()
    {""}**Swapped Herbs for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? HealingPotion } [Swap HealingPotion] **Swap HealingPotion** ->
    ~ pack -= HealingPotion
    ~ healing_potion = 0
    ~ add_vordak_gem()
    {""}**Swapped HealingPotion for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? LaumspurPotion } [Swap LaumspurPotion] **Swap LaumspurPotion** ->
    ~ pack -= LaumspurPotion
    ~ laumspur_potion = 0
    ~ add_vordak_gem()
    {""}**Swapped LaumspurPotion for Vordak Gem. Pack: {pack}.**
    ->->
// Book03 P12: Red swap (vordak parity, full pack with Red couldn't swap)
+ { pack_used() >= pack_cap and pack ? RedLaumspur } [Swap RedLaumspur] **Swap RedLaumspur** ->
    ~ pack -= RedLaumspur
    ~ red_laumspur = 0
    ~ add_vordak_gem()
    {""}**Swapped RedLaumspur for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? OrangePotion } [Swap OrangePotion] **Swap OrangePotion** ->
    ~ pack -= OrangePotion
    ~ add_vordak_gem()
    {""}**Swapped OrangePotion for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Tinderbox } [Swap Tinderbox] **Swap Tinderbox** ->
    ~ pack -= Tinderbox
    ~ add_vordak_gem()
    {""}**Swapped Tinderbox for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Ticket } [Swap Ticket] **Swap Ticket** ->
    ~ pack -= Ticket
    ~ add_vordak_gem()
    {""}**Swapped Ticket for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? CrystalStar } [Swap CrystalStar] **Swap CrystalStar** ->
    ~ pack -= CrystalStar
    ~ add_vordak_gem()
    {""}**Swapped CrystalStar for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Firesphere } [Swap Firesphere] **Swap Firesphere** ->
    ~ pack -= Firesphere
    ~ add_vordak_gem()
    {""}**Swapped Firesphere for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Torch } [Swap Torch] **Swap Torch** ->
    ~ pack -= Torch
    ~ add_vordak_gem()
    {""}**Swapped Torch for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? GoldenKey } [Swap GoldenKey] **Swap GoldenKey** ->
    ~ pack -= GoldenKey
    ~ add_vordak_gem()
    {""}**Swapped GoldenKey for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? SilverKey } [Swap SilverKey] **Swap SilverKey** ->
    ~ pack -= SilverKey
    ~ add_vordak_gem()
    {""}**Swapped SilverKey for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and meals > 0 } [Swap Meal] **Swap Meal** ->
    ~ meals = meals - 1
    ~ add_vordak_gem()
    {""}**Swapped Meal for Vordak Gem. Pack: {pack}.**
    ->->
// Book03 P5: new-item swaps (Furs2/Tent3/Alether/Graveweed/Gallowbrush)
+ { pack_used() >= pack_cap and pack ? Furs } [Swap Furs] **Swap Furs** ->
    ~ pack -= Furs
    ~ add_vordak_gem()
    {""}**Swapped Furs for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? Tent } [Swap Tent] **Swap Tent** ->
    ~ pack -= Tent
    ~ add_vordak_gem()
    {""}**Swapped Tent for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? AletherPotion } [Swap AletherPotion] **Swap AletherPotion** ->
    ~ pack -= AletherPotion
    ~ add_vordak_gem()
    {""}**Swapped AletherPotion for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? GraveweedPotion } [Swap GraveweedPotion] **Swap GraveweedPotion** ->
    ~ pack -= GraveweedPotion
    ~ add_vordak_gem()
    {""}**Swapped GraveweedPotion for Vordak Gem. Pack: {pack}.**
    ->->
+ { pack_used() >= pack_cap and pack ? GallowbrushPotion } [Swap GallowbrushPotion] **Swap GallowbrushPotion** ->
    ~ pack -= GallowbrushPotion
    ~ add_vordak_gem()
    {""}**Swapped GallowbrushPotion for Vordak Gem. Pack: {pack}.**
    ->->
+ [Leave Gem] **Leave Gem** ->
    ->->

=== offer_meals(n) ===
// Book02 P9: dead guard (parity with offer_potion)
{ lw_dead == 1:
    ->->
}
{ has_backpack == 0:
    ->->
}
// Book03 P12: zero guard (offer_meals, no Take-0 UI)
{ n <= 0:
    ->->
}
{ pack_used() >= pack_cap and LIST_COUNT(pack) == 0:
    ->->
}
~ temp got_swap = 0 // P12: swap-count temp (knot scope, assigned per branch)
// Meal grammar: singular Take 1 Meal / Took 1/1 Meal (Issue #3 follow-up).
+ { pack_used() < pack_cap and n == 1 } [Take 1 Meal] **Take 1 Meal** ->
    ~ temp got_meals1 = add_meals_partial(n)
    {""}**Took {got_meals1}/{n} Meal.**
    ->->
+ { pack_used() < pack_cap and n != 1 } [Take {n} Meals] **Take {n} Meals** ->
    ~ temp got_mealsN = add_meals_partial(n)
    {""}**Took {got_mealsN}/{n} Meals.**
    ->->
+ { pack_used() >= pack_cap and pack ? Rope } [Swap Rope] **Swap Rope** ->
    ~ pack -= Rope
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
+ { pack_used() >= pack_cap and pack ? Potion } [Swap Potion] **Swap Potion** ->
    ~ pack -= Potion
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
+ { pack_used() >= pack_cap and pack ? Key } [Swap Key] **Swap Key** ->
    ~ pack -= Key
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
+ { pack_used() >= pack_cap and pack ? Flask } [Swap Flask] **Swap Flask** ->
    ~ pack -= Flask
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
+ { pack_used() >= pack_cap and pack ? Scroll } [Swap Scroll] **Swap Scroll** ->
    ~ pack -= Scroll
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
+ { pack_used() >= pack_cap and pack ? Gem } [Swap Gem] **Swap Gem** ->
    ~ pack -= Gem
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
+ { pack_used() >= pack_cap and pack ? Amulet } [Swap Amulet] **Swap Amulet** ->
    ~ pack -= Amulet
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
+ { pack_used() >= pack_cap and pack ? Herbs } [Swap Herbs ({laumspur})] **Swap Herbs ({laumspur})** ->
    ~ pack -= Herbs
    ~ laumspur = 0
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
+ { pack_used() >= pack_cap and pack ? Tinderbox } [Swap Tinderbox] **Swap Tinderbox** ->
    ~ pack -= Tinderbox
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
+ { pack_used() >= pack_cap and pack ? Ticket } [Swap Ticket] **Swap Ticket** ->
    ~ pack -= Ticket
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
+ { pack_used() >= pack_cap and pack ? CrystalStar } [Swap CrystalStar] **Swap CrystalStar** ->
    ~ pack -= CrystalStar
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
+ { pack_used() >= pack_cap and pack ? Firesphere } [Swap Firesphere] **Swap Firesphere** ->
    ~ pack -= Firesphere
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
+ { pack_used() >= pack_cap and pack ? Torch } [Swap Torch] **Swap Torch** ->
    ~ pack -= Torch
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
+ { pack_used() >= pack_cap and pack ? HealingPotion } [Swap HealingPotion] **Swap HealingPotion** ->
    ~ pack -= HealingPotion
    ~ healing_potion = 0
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
+ { pack_used() >= pack_cap and pack ? LaumspurPotion } [Swap LaumspurPotion] **Swap LaumspurPotion** ->
    ~ pack -= LaumspurPotion
    ~ laumspur_potion = 0
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
// Book03 P12: Red swap (meals parity, full pack with Red couldn't swap)
+ { pack_used() >= pack_cap and pack ? RedLaumspur } [Swap RedLaumspur] **Swap RedLaumspur** ->
    ~ pack -= RedLaumspur
    ~ red_laumspur = 0
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
+ { pack_used() >= pack_cap and pack ? OrangePotion } [Swap OrangePotion] **Swap OrangePotion** ->
    ~ pack -= OrangePotion
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
// Book03 P5: new-item swaps (Furs2/Tent3/Alether/Graveweed/Gallowbrush)
+ { pack_used() >= pack_cap and pack ? Furs } [Swap Furs] **Swap Furs** ->
    ~ pack -= Furs
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
+ { pack_used() >= pack_cap and pack ? Tent } [Swap Tent] **Swap Tent** ->
    ~ pack -= Tent
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
+ { pack_used() >= pack_cap and pack ? AletherPotion } [Swap AletherPotion] **Swap AletherPotion** ->
    ~ pack -= AletherPotion
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
+ { pack_used() >= pack_cap and pack ? GraveweedPotion } [Swap GraveweedPotion] **Swap GraveweedPotion** ->
    ~ pack -= GraveweedPotion
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
+ { pack_used() >= pack_cap and pack ? GallowbrushPotion } [Swap GallowbrushPotion] **Swap GallowbrushPotion** ->
    ~ pack -= GallowbrushPotion
    ~ got_swap = add_meals_partial(n)
    { n == 1:
        {""}**Took {got_swap}/{n} Meal (swapped).**
    - else:
        {""}**Took {got_swap}/{n} Meals (swapped).**
    }
    ->->
// P8: quest items (GoldenKey/SilverKey/VordakGem*) excluded from meal swaps (no soft-lock).
+ { n == 1 } [Leave Meal] **Leave Meal** ->
    ->->
+ { n != 1 } [Leave Meals] **Leave Meals** ->
    ->->

=== offer_buy_weapon(w, price) ===
// Book02 P9: dead guard (parity with offer_potion)
{ lw_dead == 1:
    ->->
}
// P5: gold-gated weapon buy (Skip returns without charge).
{ weapons ? w:
    ->->
}
{ gold < price:
    ->->
}
+ { LIST_COUNT(weapons) < 2 } [Buy {w} {price}GC] **Buy {w} {price}GC** ->
    ~ add_gold(0 - price)
    ~ add_weapon(w)
    {""}**Bought {w} for {price}GC. Weapons: {weapons}.**
    ->->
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
// Book03 P7: BoneSword swap (parity with offer_weapon 9-branch)
+ { LIST_COUNT(weapons) >= 2 and weapons ? BoneSword } [Buy {w}, swap BoneSword] **Buy {w}, swap BoneSword** ->
    ~ add_gold(0 - price)
    ~ drop_weapon(BoneSword)
    ~ add_weapon(w)
    {""}**Bought {w}, swapped BoneSword. Weapons: {weapons}.**
    ->->
+ [Skip] **Skip** ->
    ->->

=== offer_buy_backpack(price) ===
// Book02 P9: dead guard (parity with offer_potion)
{ lw_dead == 1:
    ->->
}
// P5: gold-gated backpack buy.
{ has_backpack == 1:
    ->->
}
{ gold < price:
    ->->
}
+ [Buy Backpack {price}GC] **Buy Backpack {price}GC** ->
    ~ add_gold(0 - price)
    ~ has_backpack = 1
    {""}**Bought Backpack for {price}GC.**
    ->->
+ [Skip] **Skip** ->
    ->->

// Book02 P9: take_meals (auto gift feedback, partial-aware)
// Book03 P4: Special offer (Take/Leave, no cap)
=== take_meals(n) ===
// Book03 P11: dead guard (parity with take_pack_slots/offer_*)
{ lw_dead == 1:
    ->->
}
~ temp _tm_got = add_meals_partial(n)
{ _tm_got > 0:
    { _tm_got == 1:
        {""}**Took {_tm_got} Meal. Meals: {meals}.**
    - else:
        {""}**Took {_tm_got} Meals. Meals: {meals}.**
    }
}
{ _tm_got == 0:
    {""}**No room for Meals. Pack full or no Backpack.**
}
->->

// Book02 P7: take_gold/take_special (P9 parity, silent-pickup feedback)
=== take_gold(n) ===
// Book03 P11: dead guard (parity with take_pack_slots/offer_*)
{ lw_dead == 1:
    ->->
}
~ temp _tg_before = gold
~ add_gold(n)
~ temp _tg_got = gold - _tg_before
{ _tg_got > 0:
    {""}**Took {_tg_got} Gold Crowns. Pouch: {gold}.**
}
{ _tg_got < 0:
    ~ temp _tg_paid = _tg_before - gold
    {""}**Paid {_tg_paid} Gold Crowns. Pouch: {gold}.**
}
{ _tg_got == 0:
    {""}**Gold unchanged. Pouch: {gold}.**
}
->->

=== take_special(s) ===
// Book03 P11: dead guard (parity with take_pack_slots/offer_*)
{ lw_dead == 1:
    ->->
}
// Book02 P9: dup guard (LIST += no-op, must not report Took)
~ temp _ts_had = 0
{ special ? s:
    ~ _ts_had = 1
}
~ add_special(s)
{ _ts_had == 1:
    {""}**Already have {s}. Special: {special}.**
- else:
    {""}**Took {s}. Special: {special}.**
}
->->

// Book03 P7: take_pack_slots/take_silverhelm (silent-pickup feedback, Book02 P9 parity)
=== game_over ===
{""}**You have fallen. Your ENDURANCE is gone.**
{""}**On the X4, press BACK for the story menu: Rewind to last checkpoint, or Restart.**
-> DONE

// ---------- Character creation (tunnel; call once at book start) ----------
// Rolls CS/END/gold, picks 5 disciplines, sets starting kit.
// NOTE: free-choice discipline pick vs RNT-random is intentional UX deviation (see decisions.log).
// Book02 P10: New/Veteran dispatcher (start still -> new_character -> sect1, no draft churn).
=== learn(d) ===
~ temp n = LIST_COUNT(disciplines)
{ n == 0:
    ~ undo1 = d
}
{ n == 1:
    ~ undo2 = d
}
{ n == 2:
    ~ undo3 = d
}
{ n == 3:
    ~ undo4 = d
}
{ n == 4:
    ~ undo5 = d
}
// Book02 P10: learn 6th (veteran)
{ n == 5:
    ~ undo6 = d
}
// Book03 P8: learn 7th (veteran)
{ n == 6:
    ~ undo7 = d
}
~ disciplines += d
->->

=== undo_last_pick ===
~ temp n = LIST_COUNT(disciplines)
// Book03 P8: undo 7th (veteran)
{ n == 7:
    ~ disciplines -= undo7
    ~ undo7 = ()
}
// Book02 P10: undo 6th (veteran)
{ n == 6:
    ~ disciplines -= undo6
    ~ undo6 = ()
}
{ n == 5:
    ~ disciplines -= undo5
    ~ undo5 = ()
}
{ n == 4:
    ~ disciplines -= undo4
    ~ undo4 = ()
}
{ n == 3:
    ~ disciplines -= undo3
    ~ undo3 = ()
}
{ n == 2:
    ~ disciplines -= undo2
    ~ undo2 = ()
}
{ n == 1:
    ~ disciplines -= undo1
    ~ undo1 = ()
}
->->

=== set_ws(w) ===
~ ws_weapon = w
->->
