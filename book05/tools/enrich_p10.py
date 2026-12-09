#!/usr/bin/env python3
"""P10 review-5 enrichment for Book 5 (idempotent, stdlib only).

Sections: 270 empty-Backpack Weapon+Special, 253 Mace bonus+suppress,
56 Jakan-after-shot + Arrow infallible, 162 heal0+loud, 353 Sword prose
conditional (bespoke, no prose embed), 63 loud, 20/135/161 Restored gates,
labels 31/395/221/288/382/256/397/54, 200 tick-to-entry, 160/69 splits,
loud 264/22/278/354/371/393, 127 base-CS, 4/91/168/355 win_branch,
325 Fired gate, 166 stale delete. 388 no section change (rules swap).

Section numbers, stat numbers and Ink code templates only. Emitted Ink
uses bare **bold** (guarded by tools/fix_bold_cond.py later).

Rules fixes (direct book05/rules.ink edit, not here): bleed print,
shops named receipts, Alether multi (b5_alether_n), choose_loss
Nothing-left + b5_lose_weapon_and_special, weapon Take/Drop gates,
bleed-cure gate, dead-guards, 388 >=2 swap, combat_win_branch(+parry)
+ b5_win_rounds, wizards Back, I4/W3/W4/D2/I1 comments.

Idempotent: knots already containing `// P10:` skip explicit ops;
bespoke passes skip knots containing their markers/targets.
Fails loudly (exit 1) if any expected pattern is missing.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import book_paths
from lw_ops import explicit_split_pass

HERE = Path(__file__).resolve().parent
BOOK05 = HERE.parent
FULL = BOOK05 / "build" / "full"
CHUNKS = book_paths(BOOK05).chunks

MARKER = "// P10:"
SPLIT_MARKER = "// P10: split long"

PATCHES = {
    270: [("str",
          "// P2: lose 2 Backpack (meals+weapon+Special fallback) ->241\n-> offer_b5_lose_n(2, 2) ->\n-> sect241",
          "// P10: empty Backpack loses Weapon+Special directly (source if-no-Backpack-Items)\n{ LIST_COUNT(pack) == 0 and b5_has_b5_item() == 0 and meals == 0:\n    ~ b5_lose_weapon_and_special()\n- else:\n    // P2: lose 2 Backpack (meals+weapon+Special fallback) ->241\n    -> offer_b5_lose_n(2, 2) ->\n}\n-> sect241")],
    253: [("str",
          "// P1: +5 if JewelledMace (stub P1, win->335)\n// P6: M3 Mace gate !Sword (no stack)\n{ has_jewelled_mace() == 1 and has_sommerswerd() == 0:\n    ~ lw_cs = lw_cs + 5\n}",
          "// P1: +5 if JewelledMace (stub P1, win->335)\n// P6: M3 Mace gate !Sword (no stack)\n// P10: Mace via b5_mace_bonus + suppress unarmed (wielded Mace cancels -4; combat clears)\n{ has_jewelled_mace() == 1 and has_sommerswerd() == 0:\n    ~ lw_cs = lw_cs + b5_mace_bonus()\n    ~ suppress_unarmed = 1\n}"),
          ("str",
          "-> combat(\"Dhorgaan\", 20, 40, 0, 0, 0) ->\n// P6: M3 Mace gate !Sword (no stack)\n{ has_jewelled_mace() == 1 and has_sommerswerd() == 0:\n    ~ lw_cs = lw_cs - 5\n}",
          "-> combat(\"Dhorgaan\", 20, 40, 0, 0, 0) ->\n// P6: M3 Mace gate !Sword (no stack)\n// P10: Mace bonus revert via b5_mace_bonus\n{ has_jewelled_mace() == 1 and has_sommerswerd() == 0:\n    ~ lw_cs = lw_cs - b5_mace_bonus()\n}")],
    56: [("str",
         "// P2: Jakan take (keep) + Arrow take then consumed by single shot (RNT P1 kept)\n-> offer_b5_jakan ->\n// P7: arrow auto (mandatory single shot, immediate consume)\n~ b5_add_arrow()\n~ temp had_arrow56 = b5_has_arrow\n~ b5_has_arrow = 0\n{ had_arrow56 == 1:\n    **Fired 1 Arrow (spent).**\n}\n{ had_arrow56 == 0:\n    **Fired the shot.**\n}",
         "// P10: Arrow infallible single shot (no Backpack gate; immediate consume)\n~ b5_has_arrow = 1\n~ temp had_arrow56 = 1\n~ b5_has_arrow = 0\n**Fired 1 Arrow (spent).**"),
          ("str",
         # Silent-boring RNT (Dec 4): anchor on branch code only, preserve
         # preceding silent/You-pick line (no prose re-add, idempotent).
         # Boring 56 stays silent (draft emits // silent RNT...).
         "{roll <= 3:",
         "// P10: Jakan take after shot (single-shot spent; needs Arrow to use, dead-weight)\n-> offer_b5_jakan ->\n{roll <= 3:")],
    162: [("str",
          "// P1: pre-1 + one-arm RNT-cost 0=10 else immune combat (win->114)\n~ lw_end = lw_end - 1\n~ check_death()\n{lw_dead:\n    -> game_over\n}",
          "// P1: pre-1 + one-arm RNT-cost 0=10 else immune combat (win->114)\n// P10: pre-1 loud (0 divert)\n~ lw_end = lw_end - 1\n**Lost 1 END (now {lw_end}/{lw_end_max}).**\n~ check_death()\n{lw_dead:\n    -> game_over\n}"),
          ("str",
          "    **You pick {roll162}.**\n    ~ lw_end = lw_end - roll162\n    ~ check_death()\n    {lw_dead:\n        -> game_over\n    }\n    -> sect114",
          "    **You pick {roll162}.**\n    ~ lw_end = lw_end - roll162\n// P10: RNT cost loud + heal0 for one-arm bypass (0 sect divert)\n    **Lost {roll162} END (now {lw_end}/{lw_end_max}).**\n    ~ check_death()\n    {lw_dead:\n        -> game_over\n    }\n    ~ end_section_healing(0)\n    -> sect114")],
    63: [("str",
         "~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n// P9: bleed cure (holder cures immediately, avoids forced extra -2 at 102/150)",
         "~ lw_end = lw_end - 2\n// P10: this-section loss loud (0 divert, before death-check)\n**Lost 2 END (now {lw_end}/{lw_end_max}).**\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n// P9: bleed cure (holder cures immediately, avoids forced extra -2 at 102/150)")],
    20: [("str",
         "    // P7: half-restore actual print (win leg)\n    ~ temp rh20w = b5_restore_half()\n    **Restored {rh20w} END (now {lw_end}/{lw_end_max}).**",
         "    // P7: half-restore actual print (win leg)\n    // P10: Restored gated on rh>0 (0 stays silent)\n    ~ temp rh20w = b5_restore_half()\n    { rh20w > 0:\n        **Restored {rh20w} END (now {lw_end}/{lw_end_max}).**\n    }"),
         ("str",
         "    // P7: half-restore actual print (evaded leg)\n    ~ temp rh20e = b5_restore_half()\n    **Restored {rh20e} END (now {lw_end}/{lw_end_max}).**",
         "    // P7: half-restore actual print (evaded leg)\n    // P10: Restored gated on rh>0 (0 stays silent)\n    ~ temp rh20e = b5_restore_half()\n    { rh20e > 0:\n        **Restored {rh20e} END (now {lw_end}/{lw_end_max}).**\n    }")],
    135: [("str",
          "    // P7: half-restore actual print (win leg)\n    ~ temp rh135 = b5_restore_half()\n    **Restored {rh135} END (now {lw_end}/{lw_end_max}).**",
          "    // P7: half-restore actual print (win leg)\n    // P10: Restored gated on rh>0 (0 stays silent)\n    ~ temp rh135 = b5_restore_half()\n    { rh135 > 0:\n        **Restored {rh135} END (now {lw_end}/{lw_end_max}).**\n    }")],
    161: [("str",
          "// P7: revive half-restore actual print (P9 moved)\n~ temp rh161 = b5_restore_half()\n**Revived. Restored {rh161} END (now {lw_end}/{lw_end_max}).**",
          "// P7: revive half-restore actual print (P9 moved)\n// P10: Revived always, Restored gated on rh>0\n~ temp rh161 = b5_restore_half()\n**Revived.**\n{ rh161 > 0:\n    **Restored {rh161} END (now {lw_end}/{lw_end_max}).**\n}")],
    31: [("str",
         "+ {pack ? Tinderbox == 0 and special ? Firesphere == 0} [Do not have either of these items.] **Do not have either of these items.** -> sect183",
         "// P10: label unify Have-neither (gate/divert kept)\n+ {pack ? Tinderbox == 0 and special ? Firesphere == 0} [Have neither item.] **Have neither item.** -> sect183")],
    395: [("str",
          "+ {has_prism() == 0 and special ? BlueTriangle == 0} [Neither of these items.] **Neither of these items.** -> sect298",
          "// P10: label unify Have-neither (gate/divert kept)\n+ {has_prism() == 0 and special ? BlueTriangle == 0} [Have neither item.] **Have neither item.** -> sect298")],
    221: [("str",
          "+ {has_ever_pendant() == 1} [If you have ever been given a Crystal Star Pendant.] **If you have ever been given a Crystal Star Pendant.** -> sect336",
          "// P10: label Show-Pendant (gate/divert kept)\n+ {has_ever_pendant() == 1} [Show the Crystal Star Pendant.] **Show the Crystal Star Pendant.** -> sect336"),
          ("str",
          "+ {has_ever_pendant() == 0} [Do not have this Special Item.] **Do not have this Special Item.** -> sect275",
          "// P10: label history-accurate (gate/divert kept, 382 P9 parity)\n+ {has_ever_pendant() == 0} [Never received the Pendant.] **Never received the Pendant.** -> sect275")],
    288: [("str",
          "+ {has_ever_pendant() == 1} [If you have ever been given a Crystal Star Pendant.] **If you have ever been given a Crystal Star Pendant.** -> sect399",
          "// P10: label Show-Pendant (gate/divert kept)\n+ {has_ever_pendant() == 1} [Show the Crystal Star Pendant.] **Show the Crystal Star Pendant.** -> sect399"),
          ("str",
          "+ {has_ever_pendant() == 0} [Do not have this Special Item.] **Do not have this Special Item.** -> sect294",
          "// P10: label history-accurate (gate/divert kept, 382 P9 parity)\n+ {has_ever_pendant() == 0} [Never received the Pendant.] **Never received the Pendant.** -> sect294")],
    382: [("str",
          "+ {has_ever_pendant() == 1} [If you have ever been given a Crystal Star Pendant.] **If you have ever been given a Crystal Star Pendant.** -> sect399",
          "// P10: label Show-Pendant (gate/divert kept)\n+ {has_ever_pendant() == 1} [Show the Crystal Star Pendant.] **Show the Crystal Star Pendant.** -> sect399")],
    256: [("str",
          "+ [Ask her if she is Soushilla (only if you have heard that name before).] **Ask her if she is Soushilla (only if you have heard that name before).** -> sect307",
          "// P10: label trim parenthetical (gate/divert kept)\n+ [Ask if she is Soushilla.] **Ask if she is Soushilla.** -> sect307")],
    397: [("str",
          "+ [Ask her if she is Soushilla (only if you have heard that name before).] **Ask her if she is Soushilla (only if you have heard that name before).** -> sect307",
          "// P10: label trim parenthetical (gate/divert kept)\n+ [Ask if she is Soushilla.] **Ask if she is Soushilla.** -> sect307")],
    54: [("str",
         "+ [Continue along in a new alleyway that heads off towards the Grand Palace.] **Continue along in a new alleyway that heads off towards the Grand Palace.** -> sect179",
         "// P10: label alley-destination (gate/divert kept)\n+ [Take the alley towards the Grand Palace.] **Take the alley towards the Grand Palace.** -> sect179")],
    200: [("str",
          "~ end_section_healing(0)\n",
          "~ end_section_healing(0)\n// P10: bleed tick at entry (moved from after cont200; single tick)\n~ b5_bleed_tick()\n{lw_dead:\n    -> game_over\n}\n// P8: bleed cure (Laumspur-only, no-op unless bleeding+dose)\n-> offer_b5_bleed_cure ->\n"),
          ("str",
          "// P2: FP lore (gold flavor, no txn) + bleed tick, 1-link ->201 kept\n~ b5_bleed_tick()\n{lw_dead:\n    -> game_over\n}\n// P8: bleed cure (Laumspur-only, no-op unless bleeding+dose)\n-> offer_b5_bleed_cure ->\n-> sect201",
          "// P2: FP lore (gold flavor, no txn) + bleed tick, 1-link ->201 kept (P10: tick moved to top)\n// P10: bleed tick moved to entry (single tick)\n-> sect201")],
    264: [("str",
          "// P5: Mindshield negates pre-2 (source unless-MS)\n{ not has_disc(Mindshield):\n    ~ lw_end = lw_end - 2\n    ~ check_death()",
          "// P5: Mindshield negates pre-2 (source unless-MS)\n// P10: Mindblast loss loud (0 divert)\n{ not has_disc(Mindshield):\n    ~ lw_end = lw_end - 2\n    **Mindblast -2 END (now {lw_end}/{lw_end_max}).**\n    ~ check_death()")],
    22: [("str",
         "// P8: -8 END + death check (source If-still-alive gate)\n~ lw_end = lw_end - 8\n~ check_death()",
         "// P8: -8 END + death check (source If-still-alive gate)\n// P10: loss loud (0 divert, before death-check)\n~ lw_end = lw_end - 8\n**Lost 8 END (now {lw_end}/{lw_end_max}).**\n~ check_death()")],
    278: [("str",
          "// P8: -3 END + death check (gate assumes alive)\n~ lw_end = lw_end - 3\n~ check_death()",
          "// P8: -3 END + death check (gate assumes alive)\n// P10: loss loud (0 divert, before death-check)\n~ lw_end = lw_end - 3\n**Lost 3 END (now {lw_end}/{lw_end_max}).**\n~ check_death()")],
    354: [("str",
          "// P8: -2 END + death check (gate assumes alive)\n~ lw_end = lw_end - 2\n~ check_death()",
          "// P8: -2 END + death check (gate assumes alive)\n// P10: loss loud (0 divert, before death-check)\n~ lw_end = lw_end - 2\n**Lost 2 END (now {lw_end}/{lw_end_max}).**\n~ check_death()")],
    371: [("str",
          "// P8: -4 END + death check (gate assumes alive)\n~ lw_end = lw_end - 4\n~ check_death()",
          "// P8: -4 END + death check (gate assumes alive)\n// P10: loss loud (0 divert, before death-check)\n~ lw_end = lw_end - 4\n**Lost 4 END (now {lw_end}/{lw_end_max}).**\n~ check_death()")],
    393: [("str",
          "// P1: pre-2 unless MS + temp-2/1R + ev-after-3 (ev->228 win->255)\n{ not has_disc(Mindshield):\n    ~ lw_end = lw_end - 2\n    ~ check_death()",
          "// P1: pre-2 unless MS + temp-2/1R + ev-after-3 (ev->228 win->255)\n// P10: pre-2 loud (0 divert)\n{ not has_disc(Mindshield):\n    ~ lw_end = lw_end - 2\n    **Lost 2 END (now {lw_end}/{lw_end_max}).**\n    ~ check_death()")],
    127: [("str",
          "// P1: RNT+10 vs effective CS <=CS->159 else -1->93\n~ temp roll = roll_rnt() + 10\n**You pick {roll}.**\n{ roll <= b5_effective_cs(0):",
          "// P1: RNT+10 vs effective CS <=CS->159 else -1->93\n// P10: base CS minus one-arm 3 (not effective; no WS/MB/Sword/etc)\n~ temp roll = roll_rnt() + 10\n**You pick {roll}.**\n~ temp cs127 = lw_cs\n{ has_one_arm() == 1:\n    ~ cs127 = cs127 - 3\n}\n{ roll <= cs127:")],
    4: [("str",
        "// P1: parry-R1 + capped4 win<=4->165 timeout->180\n// P3: offer Alether pre-combat\n-> offer_alether ->\n-> combat_capped_parry(\"Palace Gaoler\", 14, 21, 0, 0, 0, 4) ->\n~ end_section_healing(1)\n// P3: heal-post win-or-timeout (both alive-continue, enemy dead or interrupted)\n{((combat_result == \"win\" or combat_result == \"timeout\") and lw_dead == 0):",
        "// P10: parry-R1 + win_branch4 win<=4->165 slow-win->180 (fight-to-win, no timeout)\n// P3: offer Alether pre-combat\n-> offer_alether ->\n-> combat_win_branch_parry(\"Palace Gaoler\", 14, 21, 0, 4) ->\n~ end_section_healing(1)\n// P10: heal-post win-only (timeout no longer occurs)\n{combat_result == \"win\" and lw_dead == 0:"),
        ("str",
        "{\n- combat_result == \"dead\":\n    -> game_over\n- combat_result == \"win\":\n    -> sect165\n- combat_result == \"timeout\":\n    -> sect180\n}\n-> sect180",
        "// P10: branch by b5_win_rounds (win<=4 fast, slow-win else; dead->game_over)\n{\n- combat_result == \"dead\":\n    -> game_over\n- combat_result == \"win\":\n    { b5_win_rounds <= 4:\n        -> sect165\n    - else:\n        -> sect180\n    }\n}\n-> sect180")],
    91: [("str",
         "// P8: bare-hands -4 exact (suppress engine -4/WS/Sword, explicit -4 only)\n~ suppress_unarmed = 1\n~ lw_cs = lw_cs - 4\n// P3: offer Alether pre-combat\n-> offer_alether ->\n-> combat_capped(\"Palace Gaoler\", 14, 21, 0, 0, 0, 4) ->\n~ lw_cs = lw_cs + 4\n~ end_section_healing(1)\n// P3: heal-post win-or-timeout (both alive-continue, enemy dead or interrupted)\n{((combat_result == \"win\" or combat_result == \"timeout\") and lw_dead == 0):",
         "// P8: bare-hands -4 exact (suppress engine -4/WS/Sword, explicit -4 only)\n// P10: bare-hands + win_branch4 win<=4->65 slow-win->180 (fight-to-win, no timeout)\n~ suppress_unarmed = 1\n~ lw_cs = lw_cs - 4\n// P3: offer Alether pre-combat\n-> offer_alether ->\n-> combat_win_branch(\"Palace Gaoler\", 14, 21, 0, 4) ->\n~ lw_cs = lw_cs + 4\n~ end_section_healing(1)\n// P10: heal-post win-only (timeout no longer occurs)\n{combat_result == \"win\" and lw_dead == 0:"),
         ("str",
         "{\n- combat_result == \"dead\":\n    -> game_over\n- combat_result == \"win\":\n    -> sect65\n- combat_result == \"timeout\":\n    -> sect180\n}\n-> sect180",
         "// P10: branch by b5_win_rounds (win<=4 fast, slow-win else; dead->game_over)\n{\n- combat_result == \"dead\":\n    -> game_over\n- combat_result == \"win\":\n    { b5_win_rounds <= 4:\n        -> sect65\n    - else:\n        -> sect180\n    }\n}\n-> sect180")],
    168: [("str",
          "// P1: capped3 win<=3->101 timeout->46\n// P3: offer Alether pre-combat\n-> offer_alether ->\n-> combat_capped(\"Vestibule Guard\", 15, 23, 0, 0, 0, 3) ->\n~ end_section_healing(1)\n// P3: heal-post win-or-timeout (both alive-continue, enemy dead or interrupted)\n{((combat_result == \"win\" or combat_result == \"timeout\") and lw_dead == 0):",
          "// P10: win_branch3 win<=3->101 slow-win->46 (fight-to-win, no timeout)\n// P3: offer Alether pre-combat\n-> offer_alether ->\n-> combat_win_branch(\"Vestibule Guard\", 15, 23, 0, 3) ->\n~ end_section_healing(1)\n// P10: heal-post win-only (timeout no longer occurs)\n{combat_result == \"win\" and lw_dead == 0:"),
          ("str",
         "{\n- combat_result == \"dead\":\n    -> game_over\n- combat_result == \"win\":\n    -> sect101\n- combat_result == \"timeout\":\n    -> sect46\n}\n-> sect46",
         "// P10: branch by b5_win_rounds (win<=3 fast, slow-win else; dead->game_over)\n{\n- combat_result == \"dead\":\n    -> game_over\n- combat_result == \"win\":\n    { b5_win_rounds <= 3:\n        -> sect101\n    - else:\n        -> sect46\n    }\n}\n-> sect46")],
    355: [("str",
          "// P1: cond-2 unless MS + immune + capped4 win<=4->249 timeout->304",
          "// P10: cond-2 unless MS + immune + win_branch4 win<=4->249 slow-win->304 (fight-to-win, no timeout; slow-win->304 death)"),
          ("str",
          "-> combat_capped(\"Vordak\", 17, 26, 0, 0, 1, 4) ->",
          "-> combat_win_branch(\"Vordak\", 17, 26, 1, 4) ->"),
          ("str",
         "{\n- combat_result == \"dead\":\n    -> game_over\n- combat_result == \"win\":\n    -> sect249\n- combat_result == \"timeout\":\n    -> sect304\n}\n-> sect304",
         "// P10: branch by b5_win_rounds (win<=4 fast, slow-win->304 death; dead->game_over)\n{\n- combat_result == \"dead\":\n    -> game_over\n- combat_result == \"win\":\n    { b5_win_rounds <= 4:\n        -> sect249\n    - else:\n        -> sect304\n    }\n}\n-> sect304")],
    325: [("str",
          "// P2: fire 1 Sleep Dart (spent hit or miss) + P1 RNT kept\n~ b5_fire_dart()\n**Fired 1 Sleep Dart. Darts left: {b5_dart_n}.**",
          "// P2: fire 1 Sleep Dart (spent hit or miss) + P1 RNT kept\n// P10: Fired gated on actual fire (0 divert)\n~ temp _ok325 = b5_fire_dart()\n{ _ok325 == 1:\n    **Fired 1 Sleep Dart. Darts left: {b5_dart_n}.**\n}")],
    166: [("str",
          "// P6: M6 one-arm print (0 divert)\n**One arm unusable (-3 CS, no Shield).**\n~ temp _p2_166 = lw_cs\n-> sect55",
          "// P6: M6 one-arm print (0 divert)\n**One arm unusable (-3 CS, no Shield).**\n// P10: stale _p2_166 removed (D3)\n-> sect55")],
}


def wrap_353_prose(errors, patched, skipped):
    # P10: Sommerswerd prose conditional (350 erase makes Sword sentence
    # conditional). Bespoke move (no book-text embed): locate first prose
    # line after bleed-cure in sect353 via code anchors only, wrap with
    # {has_sommerswerd()==1: original -else- generic}. Generic line below
    # is newly authored (not book text).
    from lw_common import split_knots, read_text, write_text
    generic = ("After the last Crypt Spawn falls, Haakon reels back as if weakened "
               "by the death of his creatures. You raise your weapon, willing the blade to discharge "
               "a bolt of power that will burn the evil Darklord from the face of Magnamund forever. "
               "The blade shimmers faintly, but no searing blast issues from its tip. Suddenly, you realize "
               "what has happened; you are beneath the earth, and there is no sun from which the blade can draw its power.")
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        if "=== sect353 ===" not in text:
            continue
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        k = knots.get(353, "")
        if not k:
            continue
        if "// P10: Sommerswerd prose conditional" in k:
            skipped.append(353)
            return
        lines = k.splitlines(keepends=True)
        cure_idx = next((i for i, ln in enumerate(lines) if "offer_b5_bleed_cure" in ln), None)
        if cure_idx is None:
            errors.append("sect353 bleed-cure anchor missing")
            return
        idx = None
        for i in range(cure_idx + 1, len(lines)):
            s = lines[i].strip()
            if not s:
                continue
            if s.startswith(("//", "#", "~", "+", "-", "{", "}", "===")):
                continue
            # First prose line after cure; must be the Sword line (single
            # item-name check, also a code identifier elsewhere).
            if "Sommerswerd" not in s:
                errors.append("sect353 prose line missing Sword marker")
                return
            idx = i
            break
        if idx is None:
            errors.append("sect353 prose line missing")
            return
        orig = lines[idx].rstrip("\n")
        # Replace single prose line with conditional block (0 sect diverts).
        block = ("// P10: Sommerswerd prose conditional (350 erase makes Sword sentence conditional; warning+combat kept)\n"
                 "{ has_sommerswerd() == 1:\n"
                 f"    {orig}\n"
                 "- else:\n"
                 f"    {generic}\n"
                 "}\n")
        lines[idx] = block
        knots[353] = "".join(lines)
        out = [head]
        for sid, _s, _e in spans:
            out.append(knots[sid])
        write_text(p, "".join(out))
        patched.append(353)


def split_pass(errors):
    # P10: Continue-split 160 + 69 after 2nd prose para (P5 1/200 pattern).
    targets = {160: 2, 69: 2}
    patched, skipped = [], []

    def is_code(stripped):
        if not stripped:
            return True
        return stripped.startswith(("~", "{", "}", "-", "+", "#", "/", "->", "==="))

    from lw_common import split_knots, read_text, write_text
    for fname in CHUNKS:
        p = FULL / fname
        text = read_text(p)
        head, spans = split_knots(text)
        knots = {sid: text[s:e] for sid, s, e in spans}
        dirty = False
        for sid, nprose in targets.items():
            if sid not in knots:
                continue
            knot = knots[sid]
            if SPLIT_MARKER in knot:
                skipped.append(sid)
                continue
            # P10 marker in knot from explicit PATCHES would false-skip;
            # splits use their own marker, check only SPLIT_MARKER.
            lines = knot.splitlines(keepends=True)
            heal_idx = None
            for i, ln in enumerate(lines):
                if ln.strip() == "~ end_section_healing(0)":
                    heal_idx = i
                    break
            if heal_idx is None:
                errors.append(f"sect{sid} missing healing anchor for split")
                continue
            prose_idxs = []
            for i in range(heal_idx + 1, len(lines)):
                if not is_code(lines[i].strip()):
                    prose_idxs.append(i)
                    if len(prose_idxs) >= nprose:
                        break
            if len(prose_idxs) < nprose:
                errors.append(f"sect{sid} missing prose for split (want {nprose})")
                continue
            cont = f"cont{sid}"
            insert = (f"{SPLIT_MARKER} (Continue paging, 0 sect diverts)\n"
                      f"+ [Continue.] **Continue.**<br> -> {cont}\n"
                      f"- ({cont})\n")
            lines.insert(prose_idxs[nprose - 1] + 1, insert)
            new_knot = "".join(lines)
            if sid == 160 and not all(f"-> sect{t}" in new_knot for t in (126, 79, 49)):
                errors.append("sect160 split broke diverts 126/79/49")
                continue
            if sid == 69 and not all(f"-> sect{t}" in new_knot for t in (138, 85)):
                errors.append("sect69 split broke diverts 138/85")
                continue
            knots[sid] = new_knot
            patched.append(sid)
            dirty = True
        if dirty:
            out = [head]
            for sid, _s, _e in spans:
                out.append(knots[sid])
            write_text(p, "".join(out))
    return patched, skipped


def main():
    errors = []
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P10 marker (bug)",
                              draft_hint="run draft.py --book 05 first")
    if res is None:
        return 1
    patched, skipped = res
    s_patched, s_skipped = split_pass(errors)
    patched.extend(s_patched)
    skipped.extend(s_skipped)
    wrap_353_prose(errors, patched, skipped)
    # Verification gates (presence, not full semantics).
    from lw_common import split_knots, read_text
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    checks = [
        (270, "b5_lose_weapon_and_special()", "270 Weapon+Special"),
        (270, "LIST_COUNT(pack) == 0 and b5_has_b5_item() == 0 and meals == 0", "270 gate"),
        (253, "b5_mace_bonus()", "253 Mace bonus"),
        (253, "suppress_unarmed = 1", "253 suppress"),
        (56, "b5_has_arrow = 1", "56 Arrow infallible"),
        (56, "offer_b5_jakan", "56 Jakan"),
        (162, "Lost 1 END", "162 pre-1 loud"),
        (162, "Lost {roll162} END", "162 RNT loud"),
        (162, "end_section_healing(0)", "162 heal0"),
        (63, "Lost 2 END", "63 loud"),
        (20, "rh20w > 0", "20w gate"),
        (20, "rh20e > 0", "20e gate"),
        (135, "rh135 > 0", "135 gate"),
        (161, "rh161 > 0", "161 gate"),
        (31, "[Have neither item.]", "31 label"),
        (395, "[Have neither item.]", "395 label"),
        (221, "[Show the Crystal Star Pendant.]", "221 show"),
        (221, "[Never received the Pendant.]", "221 never"),
        (288, "[Show the Crystal Star Pendant.]", "288 show"),
        (288, "[Never received the Pendant.]", "288 never"),
        (382, "[Show the Crystal Star Pendant.]", "382 show"),
        (256, "[Ask if she is Soushilla.]", "256 label"),
        (397, "[Ask if she is Soushilla.]", "397 label"),
        (54, "[Take the alley towards the Grand Palace.]", "54 label"),
        (264, "Mindblast -2 END", "264 loud"),
        (22, "Lost 8 END", "22 loud"),
        (278, "Lost 3 END", "278 loud"),
        (354, "Lost 2 END", "354 loud"),
        (371, "Lost 4 END", "371 loud"),
        (393, "Lost 2 END", "393 loud"),
        (127, "cs127", "127 base-CS"),
        (4, "combat_win_branch_parry", "4 win_branch"),
        (91, "combat_win_branch", "91 win_branch"),
        (168, "combat_win_branch", "168 win_branch"),
        (355, "combat_win_branch", "355 win_branch"),
        (4, "b5_win_rounds <=", "4 rounds branch"),
        (325, "_ok325", "325 gate"),
        (353, "Sommerswerd prose conditional", "353 prose"),
    ]
    for sid, sub, msg in checks:
        if sub not in tables.get(sid, ""):
            errors.append(f"sect{sid} {msg} missing ({sub!r})")
    # 166 stale must be gone (code line, not P10 comment).
    if "~ temp _p2_166" in tables.get(166, ""):
        errors.append("sect166 stale _p2_166 still present")
    # 56 Jakan must be after roll (boring silent, no You pick).
    k56 = tables.get(56, "")
    if k56.find("offer_b5_jakan") < k56.find("roll_rnt()"):
        errors.append("sect56 Jakan still before roll")
    if "// silent RNT (boring turn-to, no stakes text)" not in k56:
        errors.append("sect56 boring silent missing")
    if "**You pick" in k56:
        errors.append("sect56 unexpected You pick (boring should be silent)")
    # 200 tick must be at top (before first prose) and single.
    k200 = tables.get(200, "")
    if k200.count("~ b5_bleed_tick()") != 1:
        errors.append(f"sect200 bleed tick count {k200.count('~ b5_bleed_tick()')} want 1")
    # 160/69 splits must exist.
    for sid in (160, 69):
        if SPLIT_MARKER not in tables.get(sid, ""):
            errors.append(f"sect{sid} readability split missing")
        if f"-> cont{sid}" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Continue divert missing")
    # Win_branch must not contain timeout.
    for sid in (4, 91, 168, 355):
        k = tables.get(sid, "")
        if '"timeout"' in k or "combat_capped" in k:
            errors.append(f"sect{sid} still has capped/timeout")
    if errors:
        for e in errors:
            print(f"ERROR: {e}")
        return 1
    print(f"enrich_p10: patched={sorted(set(patched))} skipped={sorted(set(skipped))}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
