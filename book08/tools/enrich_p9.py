#!/usr/bin/env python3
"""P9 review (deferred strict/label/loud fixes) for Book 8 (idempotent, stdlib only).

Fixes Phase 4 + Phase 3 deferred (source-proven, fuzz-safe via open
fallbacks / 0-safe consumes / 0-divert loud). Section numbers, stat
numbers and Ink code templates only. Match patterns avoid prose (Ink
code context + divert targets + P1/P2/P3/P5 markers).

Bow/Arrow strict (held+arrow, open fallbacks):
- 4 second-shot 310, 5->324, 36->182, 93->161, 95->196, 125->90
  (held-only upgrade), 127->209 (held-only upgrade), 161->208 second
  shot, 195->323, 206->246, 212->17, 248->39, 272->28, 341->215.
Arrow erases (sole-inbound, 0-safe b8_use_arrow, B7-P10 parity):
- 17 (212 Bow, FireLight RNT no-consume), 39 (248 Bow, -8), 90 (125
  second Arrow, no RNT), 161 (93 Bow, first shot), 182 (36 Bow), 196
  (95 Bow), 208 (161 second shot), 215 (341 Bow), 323 (195 Bow
  pre-combat), 324 (5 Bow). RNT 28/209/246/310 already consume (P1).
Fireseed strict + consumes (sole/dual-inbound, 0-floor):
- Gates 9->207, 36->225, 132->15, 272->207, 341->33; consumes 15
  (crush), 33 (hurl), 207 (9+272 dual). 81/225 already consume (P2).
Forced gates (gated + open fallback, no invented diverts):
- Curing+Primate 190->146/288->156, Curing 96->19/340->320,
  Psi 315->74, Nexus 184/291->345, Div 216/344->142, Path+Tutelary
  276->227, Div+Tutelary 27/39->131, Invis+Tutelary 157->67,
  healing 261->349/268->178/317->331 (Laumspur gap fix: potion+herbs
  +jar + Rendalim/Oede; 317 P2 Rendalim/Oede-only superseded).
Healing consumes (sole-inbound, Rendalim>Oede>Laumspur priority
preserving P2 for 331):
- 349 (261), 178 (268), 331 Laumspur fallback (317).
Labels (<=85, no section numbers, core-action honest, distinct):
- Use-it 5/9/36/93/95/125/127/195/206/212/248/272/341 + Throw-it 272
  + Crush-it 132 + 258 hand-weapon + 206 have-no + 190/288 have-no +
  261/268/317 Laumspur-inclusive + 244 Do-so + Prefer-strip
  1/53/133/181/194/244/332.
Loud (flavor kept + actual END, 0 divert):
- 15/18/39/40/66/81/86/104/115/146/156/159/230/258/325/337.
END-revert survey: 13 b8_saved13 (win/dead/timeout + fallthrough) + 74
b8_saved74 (dead + fallthrough) verified, no leak; 71 -5 whole-adventure
permanent (future -3 out-of-scope noted); no new temp mods.
Danger: P5 9 legs verified preserved, no new free-choice deaths (RNT6
+ forced6 + timed 13/158 + victory 267 skips hold).
Readability: no new prose, labels <=85, P2 splits kept.
Loop: no new loops (shop 168 + riddle retry max4 preserved).

Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P9:` skip explicit ops.
Fails loudly (exit 1) if missing.

Wave 4: per-book op LIST over shared transforms (tools/lw_ops.py;
harness: tools/lw_common.py). CHUNKS book-driven from book.json.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, write_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK08 = HERE.parent
FULL = BOOK08 / "build" / "full"
CHUNKS = book_paths(BOOK08).chunks

MARKER = "// P9:"

BOW = "{b8_bow_held() == 1 and b8_arrows > 0}"
FIRE = "{b8_fireseeds > 0}"

PATCHES = {
    1: [("str",
          "+ [Prefer to ride to Tharro along the Great North Road.] **Prefer to ride to Tharro along the Great North Road.** -> sect109",
          "// P9: Prefer-strip (core-action honesty)\n+ [Ride to Tharro along the Great North Road.] **Ride to Tharro along the Great North Road.** -> sect109")],
    4: [("str",
          "+ [Draw another Arrow and fire again.] **Draw another Arrow and fire again.** -> sect310",
          "// P9: Bow strict second-shot (held+arrow; shoulder 291 open)\n+ " + BOW + " [Draw another Arrow and fire again.] **Draw another Arrow and fire again.** -> sect310")],
    5: [("str",
          "+ [Use it.] **Use it.** -> sect324",
          "// P9: Bow strict + label verb (held+arrow; 52 open)\n+ " + BOW + " [Fire your Bow.] **Fire your Bow.** -> sect324")],
    9: [("str",
          "+ [Use it.] **Use it.** -> sect207",
          "// P9: Fireseed strict + label noun (309 open)\n+ " + FIRE + " [Use a Fireseed.] **Use a Fireseed.** -> sect207")],
    15: [("str",
          "~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n+ [Bathe",
          "// P9: Fireseed crush consume (sole 132 Fireseed inbound)\n~ b8_fireseeds = b8_fireseeds - 1\n{ b8_fireseeds < 0:\n    ~ b8_fireseeds = 0\n}\n**Crushed Fireseed. Left: {b8_fireseeds}.**\n~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n**Lost 2 END. (END: {lw_end})**\n+ [Bathe")],
    17: [("str",
          "// P1: Fire+Light+3 <=7->6 else->77 (boring silent)\n~ temp roll = roll_rnt()",
          "// P9: arrow erase (sole 212 Bow inbound; FireLight RNT no-consume)\n~ temp fired17 = b8_use_arrow()\n{ fired17 == 1:\n    **Fired 1 Arrow. Arrows: {b8_arrows}.**\n}\n// P1: Fire+Light+3 <=7->6 else->77 (boring silent)\n~ temp roll = roll_rnt()")],
    18: [("str",
          "~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n~ temp roll = roll_rnt()",
          "~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n// P9: loud END value (flavor kept)\n**Lost 2 END. (END: {lw_end})**\n~ temp roll = roll_rnt()")],
    27: [("str",
          "+ [The Magnakai Discipline of Divination and have reached the rank of Tutelary.] **The Magnakai Discipline of Divination and have reached the rank of Tutelary.** -> sect131",
          "// P9: Div+Tutelary gate 131 (47/211 open)\n+ {b8_has_disc(Divination) and b8_is_tutelary() == 1} [The Magnakai Discipline of Divination and have reached the rank of Tutelary.] **The Magnakai Discipline of Divination and have reached the rank of Tutelary.** -> sect131")],
    33: [("str",
          "disappears through the main door. An instant later you hear a loud splash and the hiss of steam as the unfortunate dwarf leaps feet-first into the village stream.\n-> sect70",
          "disappears through the main door. An instant later you hear a loud splash and the hiss of steam as the unfortunate dwarf leaps feet-first into the village stream.\n// P9: Fireseed hurl consume (sole 341 Fireseed inbound)\n~ b8_fireseeds = b8_fireseeds - 1\n{ b8_fireseeds < 0:\n    ~ b8_fireseeds = 0\n}\n**Threw Fireseed. Left: {b8_fireseeds}.**\n-> sect70")],
    36: [("str",
          "+ [Use it.] **Use it.** -> sect182",
          "// P9: Bow strict + label verb (held+arrow; 225/265 open)\n+ " + BOW + " [Fire your Bow.] **Fire your Bow.** -> sect182"),
         ("str",
          "+ [Use it (2).] **Use it (2).** -> sect225",
          "// P9: Fireseed strict + label verb (182/265 open)\n+ " + FIRE + " [Throw a Fireseed.] **Throw a Fireseed.** -> sect225")],
    39: [("str",
          "~ lw_end = lw_end - 8\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n+ [The Magnakai Discipline of Divination",
          "// P9: arrow erase (sole 248 Bow inbound; shot before fireball)\n~ temp fired39 = b8_use_arrow()\n{ fired39 == 1:\n    **Fired 1 Arrow. Arrows: {b8_arrows}.**\n}\n~ lw_end = lw_end - 8\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n// P9: loud END value (flavor kept)\n**Lost 8 END. (END: {lw_end})**\n+ [The Magnakai Discipline of Divination"),
         ("str",
          "+ [The Magnakai Discipline of Divination and have reached the rank of Tutelary.] **The Magnakai Discipline of Divination and have reached the rank of Tutelary.** -> sect131",
          "// P9: Div+Tutelary gate 131 (289 open)\n+ {b8_has_disc(Divination) and b8_is_tutelary() == 1} [The Magnakai Discipline of Divination and have reached the rank of Tutelary.] **The Magnakai Discipline of Divination and have reached the rank of Tutelary.** -> sect131")],
    40: [("str",
          "~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> combat(\"Bourn the Bowyer\"",
          "~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n// P9: loud END value (pre-combat, flavor kept)\n**Lost 2 END. (END: {lw_end})**\n-> combat(\"Bourn the Bowyer\"")],
    53: [("str",
          "+ [Prefer to leave the flask untouched.] **Prefer to leave the flask untouched.** -> sect98",
          "// P9: Prefer-strip (core-action honesty)\n+ [Leave the flask untouched.] **Leave the flask untouched.** -> sect98")],
    66: [("str",
          "~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect138",
          "~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n// P9: loud END value (flavor kept)\n**Lost 2 END. (END: {lw_end})**\n-> sect138")],
    81: [("str",
          "~ lw_end = lw_end - 12\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect71",
          "~ lw_end = lw_end - 12\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n// P9: loud END value (blast, flavor kept)\n**Lost 12 END. (END: {lw_end})**\n-> sect71")],
    86: [("str",
          "**You pick {roll}.**\n~ lw_end = lw_end - roll\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect191",
          "**You pick {roll}.**\n~ lw_end = lw_end - roll\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n// P9: loud END value (cost roll)\n**Lost {roll} END. (END: {lw_end})**\n-> sect191")],
    90: [("str",
          "// P2: 2-way nav kept (engage 205 / evade 309, no gates)\n+ [Engage",
          "// P2: 2-way nav kept (engage 205 / evade 309, no gates)\n// P9: arrow erase (sole 125 second-Arrow inbound; no RNT)\n~ temp fired90 = b8_use_arrow()\n{ fired90 == 1:\n    **Fired 1 Arrow. Arrows: {b8_arrows}.**\n}\n+ [Engage")],
    93: [("str",
          "+ [Use it.] **Use it.** -> sect161",
          "// P9: Bow strict + label verb (held+arrow; 171 open)\n+ " + BOW + " [Fire your Bow.] **Fire your Bow.** -> sect161")],
    95: [("str",
          "+ [Use it.] **Use it.** -> sect196",
          "// P9: Bow strict + label verb (held+arrow; 137/240 open)\n+ " + BOW + " [Fire your Bow.] **Fire your Bow.** -> sect196")],
    96: [("str",
          "+ [The Magnakai Discipline of Curing.] **The Magnakai Discipline of Curing.** -> sect19",
          "// P9: Curing gate 19 (317 open)\n+ {b8_has_disc(Curing)} [The Magnakai Discipline of Curing.] **The Magnakai Discipline of Curing.** -> sect19")],
    104: [("str",
          "~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect126",
          "~ lw_end = lw_end - 2\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n// P9: loud END value (flavor kept)\n**Lost 2 END. (END: {lw_end})**\n-> sect126")],
    115: [("str",
          "~ lw_end = lw_end - 8\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect288",
          "~ lw_end = lw_end - 8\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n// P9: loud END value (flavor kept)\n**Lost 8 END. (END: {lw_end})**\n-> sect288")],
    125: [("str",
          "+ {b8_bow_held() == 1} [Use it.] **Use it.** -> sect90",
          "// P9: Bow strict held+arrow (P2 held-only superseded) + label noun\n+ " + BOW + " [Fire another Arrow.] **Fire another Arrow.** -> sect90")],
    127: [("str",
          "+ {b8_bow_held() == 1} [Use it.] **Use it.** -> sect209",
          "// P9: Bow strict held+arrow (P2 held-only superseded) + label verb\n+ " + BOW + " [Fire your Bow.] **Fire your Bow.** -> sect209")],
    132: [("str",
          "+ [Crush it with the palm of your hand.] **Crush it with the palm of your hand.** -> sect15",
          "// P9: Fireseed strict + label noun (263/83 open)\n+ " + FIRE + " [Crush a Fireseed with your palm.] **Crush a Fireseed with your palm.** -> sect15")],
    133: [("str",
          "+ [Prefer to stay in the tap-room.] **Prefer to stay in the tap-room.** -> sect236",
          "// P9: Prefer-strip (core-action honesty)\n+ [Stay in the tap-room.] **Stay in the tap-room.** -> sect236")],
    146: [("str",
          "~ lw_end = lw_end - 5\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect113",
          "~ lw_end = lw_end - 5\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n// P9: loud END value (flavor kept)\n**Lost 5 END. (END: {lw_end})**\n-> sect113")],
    156: [("str",
          "~ lw_end = lw_end - 6\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect318",
          "~ lw_end = lw_end - 6\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n// P9: loud END value (flavor kept; 2-day abstraction P2 kept)\n**Lost 6 END. (END: {lw_end})**\n-> sect318")],
    157: [("str",
          "+ [The Magnakai Discipline of Invisibility and have reached the rank of Tutelary.] **The Magnakai Discipline of Invisibility and have reached the rank of Tutelary.** -> sect67",
          "// P9: Invis+Tutelary gate 67 (96/198/305 open)\n+ {b8_has_disc(Invisibility) and b8_is_tutelary() == 1} [The Magnakai Discipline of Invisibility and have reached the rank of Tutelary.] **The Magnakai Discipline of Invisibility and have reached the rank of Tutelary.** -> sect67")],
    159: [("str",
          "~ lw_end = lw_end - 5\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n~ b8_psi_immune = 1",
          "~ lw_end = lw_end - 5\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n// P9: loud END value (pre-combat, flavor kept)\n**Lost 5 END. (END: {lw_end})**\n~ b8_psi_immune = 1")],
    161: [("str",
          "The other escapes, slamming shut the door as he hurries to obey his master\u2019s order.\n+ [Fire your Bow at the remaining black-robed monk.]",
          "The other escapes, slamming shut the door as he hurries to obey his master\u2019s order.\n// P9: arrow erase entry (sole 93 Bow inbound; first shot)\n~ temp fired161 = b8_use_arrow()\n{ fired161 == 1:\n    **Fired 1 Arrow. Arrows: {b8_arrows}.**\n}\n+ [Fire your Bow at the remaining black-robed monk.]"),
         ("str",
          "+ [Fire your Bow at the remaining black-robed monk.] **Fire your Bow at the remaining black-robed monk.** -> sect208",
          "// P9: Bow strict second-shot (held+arrow; 277/99 open)\n+ " + BOW + " [Fire your Bow at the remaining black-robed monk.] **Fire your Bow at the remaining black-robed monk.** -> sect208")],
    178: [("str",
          "// P2: potion+heal flavor, Paido saved (no txn; single 285)\n-> sect285",
          "// P2: potion+heal flavor, Paido saved (no txn; single 285)\n// P9: healing consume (sole 268 inbound; Rendalim>Oede>Laumspur)\n{ b8_has_rendalim == 1:\n    ~ b8_has_rendalim = 0\n    **Used Rendalim's Elixir.**\n}\n{ b8_has_rendalim == 0 and b8_has_oede == 1:\n    ~ b8_has_oede = 0\n    **Used Oede herb.**\n}\n{ b8_has_rendalim == 0 and b8_has_oede == 0 and laumspur_potion > 0:\n    ~ laumspur_potion = laumspur_potion - 1\n    **Used Laumspur potion. Doses: {laumspur_potion}.**\n}\n{ b8_has_rendalim == 0 and b8_has_oede == 0 and laumspur_potion == 0 and laumspur > 0:\n    ~ laumspur = laumspur - 1\n    **Used Laumspur herbs. Doses: {laumspur}.**\n}\n{ b8_has_rendalim == 0 and b8_has_oede == 0 and laumspur_potion == 0 and laumspur == 0 and b8_laumspur8 == 1:\n    ~ b8_laumspur8 = 0\n    **Used Laumspur (8-dose jar).**\n}\n-> sect285")],
    181: [("str",
          "+ [Prefer to stay in the tap-room.] **Prefer to stay in the tap-room.** -> sect236",
          "// P9: Prefer-strip (core-action honesty)\n+ [Stay in the tap-room.] **Stay in the tap-room.** -> sect236")],
    182: [("str",
          "until it is leaping through the air towards your chest.\n-> sect252",
          "until it is leaping through the air towards your chest.\n// P9: arrow erase (sole 36 Bow inbound)\n~ temp fired182 = b8_use_arrow()\n{ fired182 == 1:\n    **Fired 1 Arrow. Arrows: {b8_arrows}.**\n}\n-> sect252")],
    184: [("str",
          "+ [The Magnakai Discipline of Nexus.] **The Magnakai Discipline of Nexus.** -> sect345",
          "// P9: Nexus gate 345 (159 open)\n+ {b8_has_disc(Nexus)} [The Magnakai Discipline of Nexus.] **The Magnakai Discipline of Nexus.** -> sect345")],
    190: [("str",
          "+ [The Magnakai Discipline of Curing and have reached the rank of Primate.] **The Magnakai Discipline of Curing and have reached the rank of Primate.** -> sect146",
          "// P9: Curing+Primate gate 146 (222 open)\n+ {b8_has_disc(Curing) and b8_is_primate() == 1} [The Magnakai Discipline of Curing and have reached the rank of Primate.] **The Magnakai Discipline of Curing and have reached the rank of Primate.** -> sect146"),
         ("str",
          "+ [Yet to reach this level of Magnakai training.] **Yet to reach this level of Magnakai training.** -> sect222",
          "// P9: label have-no honesty (forced fallback)\n+ [Do not have Curing or have yet to reach Primate.] **Do not have Curing or have yet to reach Primate.** -> sect222")],
    194: [("str",
          "+ [Prefer to turn around and retrace your steps to leave the mine.] **Prefer to turn around and retrace your steps to leave the mine.** -> sect152",
          "// P9: Prefer-strip (core-action honesty)\n+ [Turn around and retrace your steps to leave the mine.] **Turn around and retrace your steps to leave the mine.** -> sect152")],
    195: [("str",
          "+ [Use it.] **Use it.** -> sect323",
          "// P9: Bow strict + label verb (held+arrow; 110/86 open)\n+ " + BOW + " [Fire your Bow.] **Fire your Bow.** -> sect323")],
    196: [("str",
          "spread-eagled atop a mound of manure and rotting vegetation.\n+ [Search the mill.]",
          "spread-eagled atop a mound of manure and rotting vegetation.\n// P9: arrow erase (sole 95 Bow inbound)\n~ temp fired196 = b8_use_arrow()\n{ fired196 == 1:\n    **Fired 1 Arrow. Arrows: {b8_arrows}.**\n}\n+ [Search the mill.]")],
    206: [("str",
          "+ [Use it.] **Use it.** -> sect246",
          "// P9: Bow strict + label verb (held+arrow; 291 open)\n+ " + BOW + " [Fire your Bow.] **Fire your Bow.** -> sect246"),
         ("str",
          "+ [Do not wish to use it.] **Do not wish to use it.** -> sect291",
          "// P9: label have-no honesty (forced fallback)\n+ [Do not have a Bow or do not wish to use it.] **Do not have a Bow or do not wish to use it.** -> sect291")],
    207: [("str",
          "Paido follows as you crawl towards the cover of the trees.\n-> sect111",
          "Paido follows as you crawl towards the cover of the trees.\n// P9: Fireseed throw consume (dual 9+272 Fireseed inbound)\n~ b8_fireseeds = b8_fireseeds - 1\n{ b8_fireseeds < 0:\n    ~ b8_fireseeds = 0\n}\n**Threw Fireseed. Left: {b8_fireseeds}.**\n-> sect111")],
    208: [("str",
          "you shoulder your Bow, draw a hand weapon, and leap forward to catch your enemy off his guard.\n-> sect277",
          "you shoulder your Bow, draw a hand weapon, and leap forward to catch your enemy off his guard.\n// P9: arrow erase (sole 161 second-shot inbound)\n~ temp fired208 = b8_use_arrow()\n{ fired208 == 1:\n    **Fired 1 Arrow. Arrows: {b8_arrows}.**\n}\n-> sect277")],
    212: [("str",
          "+ [Use it.] **Use it.** -> sect17",
          "// P9: Bow strict + label verb (held+arrow; 333 open)\n+ " + BOW + " [Fire your Bow.] **Fire your Bow.** -> sect17")],
    215: [("str",
          "fallen, unconscious with shock, through the shelves of bottles that line the rear of the bar.\n-> sect70",
          "fallen, unconscious with shock, through the shelves of bottles that line the rear of the bar.\n// P9: arrow erase (sole 341 Bow inbound)\n~ temp fired215 = b8_use_arrow()\n{ fired215 == 1:\n    **Fired 1 Arrow. Arrows: {b8_arrows}.**\n}\n-> sect70")],
    216: [("str",
          "+ [The Magnakai Discipline of Divination.] **The Magnakai Discipline of Divination.** -> sect142",
          "// P9: Div gate 142 (forced 3-way; 21/175 open)\n+ {b8_has_disc(Divination)} [The Magnakai Discipline of Divination.] **The Magnakai Discipline of Divination.** -> sect142")],
    230: [("str",
          "~ lw_end = lw_end - 8\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect60",
          "~ lw_end = lw_end - 8\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n// P9: loud END value (flavor kept)\n**Lost 8 END. (END: {lw_end})**\n-> sect60")],
    244: [("str",
          "+ {gold >= 20} [Do so.] **Do so.** -> pay244",
          "// P9: label verb honesty (fortune 80L=20C; 37/89 open)\n+ {gold >= 20} [Pay for your fortune.] **Pay for your fortune.** -> pay244"),
         ("str",
          "+ [Prefer to ask her about the barge to Tharro.] **Prefer to ask her about the barge to Tharro.** -> sect37",
          "// P9: Prefer-strip (core-action honesty)\n+ [Ask her about the barge to Tharro.] **Ask her about the barge to Tharro.** -> sect37")],
    248: [("str",
          "+ [Use it.] **Use it.** -> sect39",
          "// P9: Bow strict + label verb (held+arrow; 27/258 open)\n+ " + BOW + " [Fire your Bow.] **Fire your Bow.** -> sect39")],
    258: [("str",
          "~ lw_end = lw_end - 8\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n+ [Try to avoid",
          "~ lw_end = lw_end - 8\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n// P9: loud END value (blast, flavor kept)\n**Lost 8 END. (END: {lw_end})**\n+ [Try to avoid"),
         ("str",
          "+ [Use it to attack the Helghast (Danger!).] **Use it to attack the Helghast (Danger!).** -> sect75",
          "// P9: label noun honesty + hand-weapon gate (27 open; danger kept)\n+ {LIST_COUNT(weapons) > 0 or has_sommerswerd() == 1} [Attack the Helghast with another hand weapon (Danger!).] **Attack the Helghast with another hand weapon (Danger!).** -> sect75")],
    261: [("str",
          "+ [Rendalim's Elixir, or Oede herb.] **Rendalim's Elixir, or Oede herb.** -> sect349",
          "// P9: healing gate 349 (Laumspur gap fix; 121 open)\n+ {laumspur_potion > 0 or laumspur > 0 or b8_laumspur8 == 1 or b8_has_rendalim == 1 or b8_has_oede == 1} [Laumspur, Rendalim's Elixir, or Oede herb.] **Laumspur, Rendalim's Elixir, or Oede herb.** -> sect349")],
    268: [("str",
          "+ [Rendalim's Elixir, or Oede herb.] **Rendalim's Elixir, or Oede herb.** -> sect178",
          "// P9: healing gate 178 (Laumspur gap fix; 281 open)\n+ {laumspur_potion > 0 or laumspur > 0 or b8_laumspur8 == 1 or b8_has_rendalim == 1 or b8_has_oede == 1} [Laumspur, Rendalim's Elixir, or Oede herb.] **Laumspur, Rendalim's Elixir, or Oede herb.** -> sect178")],
    272: [("str",
          "+ [Use it.] **Use it.** -> sect28",
          "// P9: Bow strict + label verb (held+arrow; 207/346 open)\n+ " + BOW + " [Fire your Bow.] **Fire your Bow.** -> sect28"),
         ("str",
          "+ [Throw it.] **Throw it.** -> sect207",
          "// P9: Fireseed strict + label noun (28/346 open)\n+ " + FIRE + " [Throw a Fireseed.] **Throw a Fireseed.** -> sect207")],
    276: [("str",
          "+ [The Magnakai Discipline of Pathsmanship and have reached the rank of Tutelary.] **The Magnakai Discipline of Pathsmanship and have reached the rank of Tutelary.** -> sect227",
          "// P9: Path+Tutelary gate 227 (127 open)\n+ {b8_has_disc(Pathsmanship) and b8_is_tutelary() == 1} [The Magnakai Discipline of Pathsmanship and have reached the rank of Tutelary.] **The Magnakai Discipline of Pathsmanship and have reached the rank of Tutelary.** -> sect227")],
    288: [("str",
          "+ [The Magnakai Discipline of Curing and have reached the rank of Primate.] **The Magnakai Discipline of Curing and have reached the rank of Primate.** -> sect156",
          "// P9: Curing+Primate gate 156 (322 open)\n+ {b8_has_disc(Curing) and b8_is_primate() == 1} [The Magnakai Discipline of Curing and have reached the rank of Primate.] **The Magnakai Discipline of Curing and have reached the rank of Primate.** -> sect156"),
         ("str",
          "+ [Yet to reach the Kai rank of Primate.] **Yet to reach the Kai rank of Primate.** -> sect322",
          "// P9: label have-no honesty (forced fallback)\n+ [Do not have Curing or have yet to reach Primate.] **Do not have Curing or have yet to reach Primate.** -> sect322")],
    291: [("str",
          "+ [The Magnakai Discipline of Nexus.] **The Magnakai Discipline of Nexus.** -> sect345",
          "// P9: Nexus gate 345 (159 open)\n+ {b8_has_disc(Nexus)} [The Magnakai Discipline of Nexus.] **The Magnakai Discipline of Nexus.** -> sect345")],
    315: [("str",
          "+ [The Magnakai Discipline of Psi-surge.] **The Magnakai Discipline of Psi-surge.** -> sect74",
          "// P9: Psi gate 74 (223 open)\n+ {b8_has_disc(PsiSurge)} [The Magnakai Discipline of Psi-surge.] **The Magnakai Discipline of Psi-surge.** -> sect74")],
    317: [("str",
          "+ {b8_has_rendalim == 1 or b8_has_oede == 1} [Rendalim's Elixir, or Oede herb.] **Rendalim's Elixir, or Oede herb.** -> sect331",
          "// P9: healing gate Laumspur fix (P2 Rendalim/Oede-only superseded; 295 open)\n+ {laumspur_potion > 0 or laumspur > 0 or b8_laumspur8 == 1 or b8_has_rendalim == 1 or b8_has_oede == 1} [Laumspur, Rendalim's Elixir, or Oede herb.] **Laumspur, Rendalim's Elixir, or Oede herb.** -> sect331")],
    323: [("str",
          "// P1: unarmed R1-2 + MB-only + ev-after-3 (ev->191 win->293)\n~ b8_unarmed_rounds = 2",
          "// P9: arrow erase entry (sole 195 Bow inbound; shot fells leader)\n~ temp fired323 = b8_use_arrow()\n{ fired323 == 1:\n    **Fired 1 Arrow. Arrows: {b8_arrows}.**\n}\n// P1: unarmed R1-2 + MB-only + ev-after-3 (ev->191 win->293)\n~ b8_unarmed_rounds = 2")],
    324: [("str",
          "shoulder your Bow immediately and follow Paido as he picks up the signal from the temple\u2019s spire.\n-> sect129",
          "shoulder your Bow immediately and follow Paido as he picks up the signal from the temple\u2019s spire.\n// P9: arrow erase (sole 5 Bow inbound)\n~ temp fired324 = b8_use_arrow()\n{ fired324 == 1:\n    **Fired 1 Arrow. Arrows: {b8_arrows}.**\n}\n-> sect129")],
    325: [("str",
          "~ lw_end = lw_end - 3\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n-> sect166",
          "~ lw_end = lw_end - 3\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n// P9: loud END value (flavor kept)\n**Lost 3 END. (END: {lw_end})**\n-> sect166")],
    331: [("str",
          "{ b8_has_rendalim == 0 and b8_has_oede == 1:\n    ~ b8_has_oede = 0\n    **Used Oede herb.**\n}\n-> sect103",
          "{ b8_has_rendalim == 0 and b8_has_oede == 1:\n    ~ b8_has_oede = 0\n    **Used Oede herb.**\n}\n// P9: Laumspur fallback (317 gate Laumspur-inclusive; Rendalim>Oede kept)\n{ b8_has_rendalim == 0 and b8_has_oede == 0 and laumspur_potion > 0:\n    ~ laumspur_potion = laumspur_potion - 1\n    **Used Laumspur potion. Doses: {laumspur_potion}.**\n}\n{ b8_has_rendalim == 0 and b8_has_oede == 0 and laumspur_potion == 0 and laumspur > 0:\n    ~ laumspur = laumspur - 1\n    **Used Laumspur herbs. Doses: {laumspur}.**\n}\n{ b8_has_rendalim == 0 and b8_has_oede == 0 and laumspur_potion == 0 and laumspur == 0 and b8_laumspur8 == 1:\n    ~ b8_laumspur8 = 0\n    **Used Laumspur (8-dose jar).**\n}\n-> sect103")],
    332: [("str",
          "+ [Prefer to continue along the street.] **Prefer to continue along the street.** -> sect204",
          "// P9: Prefer-strip (core-action honesty)\n+ [Continue along the street.] **Continue along the street.** -> sect204")],
    337: [("str",
          "~ lw_end = lw_end - 3\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n+ [Gather up",
          "~ lw_end = lw_end - 3\n~ check_death()\n{lw_dead:\n    -> game_over\n}\n// P9: loud END value (flavor kept)\n**Lost 3 END. (END: {lw_end})**\n+ [Gather up")],
    340: [("str",
          "+ [The Magnakai Discipline of Curing.] **The Magnakai Discipline of Curing.** -> sect320",
          "// P9: Curing gate 320 (261 open)\n+ {b8_has_disc(Curing)} [The Magnakai Discipline of Curing.] **The Magnakai Discipline of Curing.** -> sect320")],
    341: [("str",
          "+ [Use it.] **Use it.** -> sect215",
          "// P9: Bow strict + label verb (held+arrow; 33/176 open)\n+ " + BOW + " [Fire your Bow.] **Fire your Bow.** -> sect215"),
         ("str",
          "+ [Hurl a Fireseed over the counter.] **Hurl a Fireseed over the counter.** -> sect33",
          "// P9: Fireseed strict (215/176 open)\n+ " + FIRE + " [Hurl a Fireseed over the counter.] **Hurl a Fireseed over the counter.** -> sect33")],
    344: [("str",
          "+ [The Magnakai Discipline of Divination.] **The Magnakai Discipline of Divination.** -> sect142",
          "// P9: Div gate 142 (forced 3-way; 21/175 open)\n+ {b8_has_disc(Divination)} [The Magnakai Discipline of Divination.] **The Magnakai Discipline of Divination.** -> sect142")],
    349: [("str",
          "// P2: bottle+potion flavor, Paido saved (no txn; single 10)\n-> sect10",
          "// P2: bottle+potion flavor, Paido saved (no txn; single 10)\n// P9: healing consume (sole 261 inbound; Rendalim>Oede>Laumspur)\n{ b8_has_rendalim == 1:\n    ~ b8_has_rendalim = 0\n    **Used Rendalim's Elixir.**\n}\n{ b8_has_rendalim == 0 and b8_has_oede == 1:\n    ~ b8_has_oede = 0\n    **Used Oede herb.**\n}\n{ b8_has_rendalim == 0 and b8_has_oede == 0 and laumspur_potion > 0:\n    ~ laumspur_potion = laumspur_potion - 1\n    **Used Laumspur potion. Doses: {laumspur_potion}.**\n}\n{ b8_has_rendalim == 0 and b8_has_oede == 0 and laumspur_potion == 0 and laumspur > 0:\n    ~ laumspur = laumspur - 1\n    **Used Laumspur herbs. Doses: {laumspur}.**\n}\n{ b8_has_rendalim == 0 and b8_has_oede == 0 and laumspur_potion == 0 and laumspur == 0 and b8_laumspur8 == 1:\n    ~ b8_laumspur8 = 0\n    **Used Laumspur (8-dose jar).**\n}\n-> sect10")],
}


def main():
    errors = []
    patches = dict(PATCHES)
    # P13: skip superseded knots (later pass rewrote + dropped P9 marker; C-M1)
    _sup = set()
    for _fname in CHUNKS:
        _text = read_text(FULL / _fname)
        _head, _spans = split_knots(_text)
        for _sid, _s, _e in _spans:
            if _sid in patches and MARKER not in _text[_s:_e] and any(
                    m in _text[_s:_e] for m in ("// P10:", "// P11:", "// P12:", "// P13:")):
                _sup.add(_sid)
    patches = {k: v for k, v in patches.items() if k not in _sup}
    res = explicit_split_pass(FULL, CHUNKS, patches, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P9 marker (bug)",
                              draft_hint="run draft.py --book 08 first")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    checks = {
        1: "Ride to Tharro along the Great North Road",
        4: "b8_arrows > 0",
        5: "Fire your Bow",
        9: "Use a Fireseed",
        15: "Crushed Fireseed",
        17: "fired17",
        18: "Lost 2 END. (END:",
        27: "b8_is_tutelary",
        33: "Threw Fireseed",
        36: "Throw a Fireseed",
        39: "fired39",
        40: "Lost 2 END. (END:",
        53: "Leave the flask untouched",
        66: "Lost 2 END. (END:",
        81: "Lost 12 END",
        86: "Lost {roll} END",
        90: "fired90",
        93: "Fire your Bow",
        95: "Fire your Bow",
        96: "{b8_has_disc(Curing)}",
        104: "Lost 2 END",
        115: "Lost 8 END",
        125: "Fire another Arrow",
        127: "Fire your Bow",
        132: "Crush a Fireseed",
        133: "Stay in the tap-room",
        146: "Lost 5 END",
        156: "Lost 6 END",
        157: "b8_is_tutelary",
        159: "Lost 5 END",
        161: "fired161",
        178: "Used Rendalim",
        181: "Stay in the tap-room",
        182: "fired182",
        184: "{b8_has_disc(Nexus)}",
        190: "b8_is_primate",
        194: "retrace your steps to leave the mine",
        195: "Fire your Bow",
        196: "fired196",
        206: "Fire your Bow",
        207: "Threw Fireseed",
        208: "fired208",
        212: "Fire your Bow",
        215: "fired215",
        216: "{b8_has_disc(Divination)}",
        230: "Lost 8 END",
        244: "Pay for your fortune",
        248: "Fire your Bow",
        258: "another hand weapon (Danger!)",
        261: "Laumspur, Rendalim",
        268: "Laumspur, Rendalim",
        272: "Throw a Fireseed",
        276: "b8_is_tutelary",
        288: "b8_is_primate",
        291: "{b8_has_disc(Nexus)}",
        315: "{b8_has_disc(PsiSurge)}",
        317: "laumspur_potion > 0",
        323: "fired323",
        324: "fired324",
        325: "Lost 3 END",
        331: "Used Rendalim",  # P13: both-states fragment (P12 dropped P9 comment; C-M1)
        332: "Continue along the street",
        337: "Lost 3 END",
        340: "{b8_has_disc(Curing)}",
        341: "Fire your Bow",
        344: "{b8_has_disc(Divination)}",
        349: "Used Rendalim",
    }
    for sid, frag in checks.items():
        if sid in tables and frag not in tables[sid]:
            errors.append(f"sect{sid} P9 verify missing '{frag}'")
    # No stale vague labels in patched knots
    for sid in (5, 9, 36, 93, 95, 125, 127, 195, 206, 212, 248, 272, 341):
        txt = tables.get(sid, "")
        if "+ [Use it.]" in txt or "+ {b8_bow_held() == 1} [Use it.]" in txt:
            errors.append(f"sect{sid} still has vague Use-it label")
    if "+ [Throw it.]" in tables.get(272, ""):
        errors.append("sect272 still has vague Throw-it label")
    if "+ [Use it (2).]" in tables.get(36, ""):
        errors.append("sect36 still has vague Use-it (2) label")
    if "+ [Use it to attack" in tables.get(258, ""):
        errors.append("sect258 still has vague Use-it label")
    for sid in (1, 53, 133, 181, 194, 244, 332):
        txt = tables.get(sid, "")
        if "[Prefer " in txt:
            errors.append(f"sect{sid} still has Prefer- prefix")
    # 317 must include Laumspur (P2 gap)
    if "laumspur_potion" not in tables.get(317, ""):
        errors.append("sect317 still missing Laumspur (P2 gap)")
    # Danger preserved (9 legs)
    for sid, tgt in ((31, 237), (132, 263), (142, 21), (211, 75), (216, 21), (258, 75), (283, 165), (337, 200), (344, 21)):
        if sid in tables and not re.search(r"\+.*\(Danger!\).*-> sect%d" % tgt, tables[sid]):
            errors.append(f"sect{sid} danger suffix ->sect{tgt} missing (P9 must preserve)")
    # No-divert-change audit for gated sids (fan-out preserved)
    expect_divs = {4: [310, 291], 5: [324, 52], 9: [207, 309], 36: [182, 225, 265],
                   93: [161, 171], 95: [196, 137, 240], 125: [90, 205, 309], 127: [209, 88, 185],
                   132: [263, 83, 15], 157: [67, 96, 198, 305], 161: [208, 277, 99],
                   184: [345, 159], 190: [146, 222], 195: [323, 110, 86], 206: [246, 291],
                   212: [17, 333], 216: [142, 21, 175], 248: [27, 39, 258], 258: [27, 75],
                   261: [349, 121], 268: [178, 281], 272: [28, 207, 346], 276: [227, 127],
                   288: [156, 322], 291: [345, 159], 315: [74, 223], 317: [331, 295],
                   340: [320, 261], 341: [215, 33, 176], 344: [21, 175, 142],
                   27: [131, 47, 211], 39: [131, 289], 96: [19, 317], 244: [37, 89]}
    for sid, divs in expect_divs.items():
        k = tables.get(sid, "")
        for d in divs:
            if f"-> sect{d}" not in k and f"-> pay{d}" not in k:
                # 244 pay stitch: sect20 via pay244, check pay244 + sect20
                if sid == 244 and d in (37, 89):
                    continue
                errors.append(f"sect{sid} divert {d} missing (no-divert rule)")
    if "-> sect20" not in tables.get(244, ""):
        errors.append("sect244 divert 20 missing (pay stitch)")
    for sid in sorted(set(patched) | set(PATCHES)):
        txt = tables.get(sid, "")
        if not txt:
            continue
        labs = []
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+ ") and "[" in s and "->" in s:
                mm = re.search(r"\[([^\]]*)\]", s)
                if mm:
                    # P2 Continue paging duplicates intentional (sect1 x3, sect350 x2); exclude from nav check
                    if mm.group(1) != "Continue.":
                        labs.append(mm.group(1))
                    if len(mm.group(1)) > 85:
                        errors.append(f"sect{sid} label exceeds 85: {mm.group(1)[:60]}...")
                    if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", mm.group(1)):
                        errors.append(f"sect{sid} label has digits: {mm.group(1)[:60]}")
        if len(labs) != len(set(labs)):
            errors.append(f"sect{sid} duplicate nav labels: {labs}")
    seen = set(patched) | set(skipped) | _sup
    skipped = sorted(set(skipped) | _sup)
    missing = report_missing(patches, seen, errors)
    print(f"p9: explicit patched={sorted(patched)} skipped={skipped} superseded={sorted(_sup)}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p9: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    import sys as _sys
    _sys.exit(main())
