#!/usr/bin/env python3
"""P10 review2 (rank/circle/possession gates + consumes) for Book 12.

Closes P5-deferred formal gates (source-proven, fuzz-safe via open
fallbacks / 0-safe consumes, no invented diverts), B11-P10 pattern
re-derived for B12. Composes after P9 (safe-leg-only gating: danger
legs stay ungated-coded, danger16 intact).

Hidden-rank gates (disc + rank threshold in raw, fallbacks open):
- 14 Invis+Tutelary->215, 77 Div+Tutelary->163, 249 Path+Tutelary->83,
  125/191 Hunt+Principalin->296/251, 210 Div+Principalin->31,
  144/338 Animal+Mentora->273, 165/260 Div+Mentora->323/298,
  168 PsiScreen+Scion->329, 222 Invis+Scion->32,
  327 Animal+Primate->207 (all relabelled rank-honest, <=85).
- 80/117/325 Hunt+Archmaster->33/34/47, 121 Nexus+Archmaster->220,
  197/316 Div+Archmaster->124, 120/233 Curing+Mentora->13/136
  (rank already named in labels, gate only; 120/121/210/233 are
  danger-pair safe legs - danger legs kept ungated-coded).
Circle gates (combo requirement in raw, fallbacks open):
- 156 Solaris->190, 303 Spirit+Solaris->315 (circle helpers).
Possession gates (fallbacks open):
- Somm legs 60->192, 309->128, 286->57, 306->214 (has_sommerswerd).
- Vashna/Helshezag legs 286->171 (Vashna flag, 0-safe ungranted),
  176->230 + 306->88 (either-blade OR gate).
- 176 Bow+Zejar leg->238 (held + zejar; consume coded at 238 P2).
- 266 Fireseed leg->302 (new additive VAR b12_has_fireseed, 0-safe
  closed: no B12 take/Vet toggle; consume+clear at 302 entry).
Label honesty: 181 disc list widened (Hunt leg included, still open).
Consumes audited (no free reuse): 76 choice-body clear, 350 clear,
238 zejar clear, 43 half-Kika at target, 202 erase-all at target,
61 stepper deduct + 225/265 settle, Adgana bonus cleared at combat
exit (rules). No-deduct rulings kept: 108 (no amount stated),
126 (bribe rejected, capture), 269 (Medal leg ungranted 0-safe).
Sect61 verdict (R1 updated): fighter legs gated stake>=10 (no source
decline leg at 61; entry only via 184 gated Kika>=10, so the Stake
leg is visible at entry and the stake only grows at 61, so gating
cannot fully-gate; the stake settles loud at 225/265).

Kept OPEN (audited, player-honest declinable): plain disc/combo
50/101/143/157/169/174/181/216/217/241/243/252/294/308 + 270
(Animal+Div combo leg) + danger Somm legs 25/56/176/190/193 +
danger BlackCube legs 54/141 (danger-marked, honest fallbacks).

Section numbers, stat numbers and Ink code templates only.
Emitted Ink uses bare **bold**; tools/fix_bold_cond.py guards it later.

Idempotent: knots containing `// P10:` skip explicit ops.
Fails loudly (exit 1) if missing.
"""
import re
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
from lw_common import split_knots, read_text, book_paths
from lw_ops import explicit_split_pass, report_missing, todo_counts

HERE = Path(__file__).resolve().parent
BOOK12 = HERE.parent
FULL = BOOK12 / "build" / "full"
CHUNKS = book_paths(BOOK12).chunks
RULES = BOOK12 / "rules.ink"

MARKER = "// P10:"

INV_TUT = "The Magnakai Discipline of Invisibility and have reached the rank of Tutelary."
DIV_TUT = "The Magnakai Discipline of Divination and have reached the rank of Tutelary."
HUNT_PRIN = "The Magnakai Discipline of Huntmastery and have reached the rank of Principalin."
ANIM_MENT = "The Magnakai Discipline of Animal Control and have reached the rank of Mentora."
DIV_MENT = "The Magnakai Discipline of Divination and have reached the rank of Mentora."
PSI_SCION = "The Magnakai Discipline of Psi-screen and have reached the rank of Scion-kai."
INV_SCION = "The Magnakai Discipline of Invisibility and have reached the rank of Scion-kai."
DIV_PRIN = "The Magnakai Discipline of Divination and have reached the rank of Principalin."
PATH_TUT = "The Magnakai Discipline of Pathsmanship and have reached the rank of Tutelary."
ANIM_PRIM = "The Magnakai Discipline of Animal Control and have reached the rank of Primate."


def rank_patch(sid, disc, rankfn, tgt, old_label, new_label, fb):
    cond = "{b12_has_disc(%s) and b12_%s() == 1}" % (disc, rankfn)
    old = "+ [%s] **%s** -> sect%d" % (old_label, old_label, tgt)
    if new_label == old_label:
        new = ("// P10: %s+%s rank gate (safe leg only; %s open)\n" % (disc, rankfn, fb)
               + "+ " + cond + " [" + old_label + "] **" + old_label + "** -> sect%d" % tgt)
    else:
        new = ("// P10: %s+%s rank gate + short rank label (%s open)\n" % (disc, rankfn, fb)
               + "+ " + cond + " [" + new_label + "] **" + new_label + "** -> sect%d" % tgt)
    return ("str", old, new)


PATCHES = {
    14: [rank_patch(14, "Invisibility", "is_tutelary", 215,
                   "The Magnakai Discipline of Invisibility.", INV_TUT, "111")],
    60: [("str",
          "+ [Use it (2).] **Use it (2).** -> sect192",
          "// P10: Sommerswerd possession gate + item label (270 Bow/344 open)\n"
          "+ {has_sommerswerd() == 1} [Use the Sommerswerd.] **Use the Sommerswerd.** -> sect192")],
    77: [rank_patch(77, "Divination", "is_tutelary", 163,
                   "The Magnakai Discipline of Divination.", DIV_TUT, "5")],
    80: [rank_patch(80, "Huntmastery", "is_archmaster", 33,
                   "The Magnakai Discipline of Huntmastery and have reached the Kai rank of Archmaster.",
                   "The Magnakai Discipline of Huntmastery and have reached the Kai rank of Archmaster.", "249")],
    117: [rank_patch(117, "Huntmastery", "is_archmaster", 34,
                    "The Magnakai Discipline of Huntmastery and have reached the Kai rank of Archmaster.",
                    "The Magnakai Discipline of Huntmastery and have reached the Kai rank of Archmaster.", "143/86")],
    120: [rank_patch(120, "Curing", "is_mentora", 13,
                    "The Magnakai Discipline of Curing and have reached the Kai rank of Mentora or higher.",
                    "The Magnakai Discipline of Curing and have reached the Kai rank of Mentora or higher.", "danger 38 kept ungated")],
    121: [rank_patch(121, "Nexus", "is_archmaster", 220,
                    "The Magnakai Discipline of Nexus and have attained the Kai rank of Archmaster.",
                    "The Magnakai Discipline of Nexus and have attained the Kai rank of Archmaster.", "danger 331 kept ungated")],
    125: [rank_patch(125, "Huntmastery", "is_principalin", 296,
                    "The Magnakai Discipline of Huntmastery.", HUNT_PRIN, "327")],
    144: [rank_patch(144, "AnimalControl", "is_mentora", 273,
                    "The Magnakai Discipline of Animal Control.", ANIM_MENT, "98")],
    156: [("str",
           "+ [Completed the Lore-circle of Solaris.] **Completed the Lore-circle of Solaris.** -> sect190",
           "// P10: Solaris circle gate (56 open, declinable)\n"
           "+ {b12_has_solaris() == 1} [Completed the Lore-circle of Solaris.] **Completed the Lore-circle of Solaris.** -> sect190")],
    165: [rank_patch(165, "Divination", "is_mentora", 323,
                    "The Magnakai Discipline of Divination.", DIV_MENT, "191")],
    168: [rank_patch(168, "PsiScreen", "is_scion", 329,
                    "The Magnakai Discipline of Psi-screen.", PSI_SCION, "258")],
    176: [("str",
           "+ [Use either of them.] **Use either of them.** -> sect230",
           "// P10: Vashna/Helshezag possession gate (208/340 danger legs kept ungated)\n"
           "+ {(b12_has_vashna == 1 or b12_has_helshezag == 1)} [Use either of them.] **Use either of them.** -> sect230"),
          ("str",
           "+ [Use them.] **Use them.** -> sect238",
           "// P10: Bow+Zejar possession gate (208/340 danger legs kept ungated; consume at 238)\n"
           "+ {b12_bow_held() == 1 and b12_has_zejar == 1} [Use them.] **Use them.** -> sect238")],
    181: [("str",
           "+ [Pathsmanship, or Divination.] **Pathsmanship, or Divination.** -> sect4",
           "// P10: label honesty (Hunt leg included; choice kept OPEN plain-disc)\n"
           "+ [Huntmastery, Pathsmanship, or Divination.] **Huntmastery, Pathsmanship, or Divination.** -> sect4")],
    191: [rank_patch(191, "Huntmastery", "is_principalin", 251,
                    "The Magnakai Discipline of Huntmastery.", HUNT_PRIN, "37")],
    197: [rank_patch(197, "Divination", "is_archmaster", 124,
                    "The Magnakai Discipline of Divination and have reached the rank of Archmaster.",
                    "The Magnakai Discipline of Divination and have reached the rank of Archmaster.", "283")],
    210: [rank_patch(210, "Divination", "is_principalin", 31,
                    "The Magnakai Discipline of Divination.", DIV_PRIN, "danger 345 kept ungated + 223")],
    222: [rank_patch(222, "Invisibility", "is_scion", 32,
                    "The Magnakai Discipline of Invisibility.", INV_SCION, "198")],
    233: [rank_patch(233, "Curing", "is_mentora", 136,
                    "The Magnakai Discipline of Curing and have reached the Kai rank of Mentora or higher.",
                    "The Magnakai Discipline of Curing and have reached the Kai rank of Mentora or higher.", "danger 73 kept ungated")],
    249: [rank_patch(249, "Pathsmanship", "is_tutelary", 83,
                    "The Magnakai Discipline of Pathsmanship.", PATH_TUT, "67")],
    260: [rank_patch(260, "Divination", "is_mentora", 298,
                    "The Magnakai Discipline of Divination.", DIV_MENT, "85/144")],
    266: [("str",
           "+ [Use it.] **Use it.** -> sect302",
           "// P10: Fireseed possession gate (169/68 open; flag 0-safe closed, consume at 302)\n"
           "+ {b12_has_fireseed == 1} [Use a Fireseed.] **Use a Fireseed.** -> sect302")],
    286: [("str",
           "+ [Use it.] **Use it.** -> sect57",
           "// P10: Sommerswerd possession gate + item label (109 open)\n"
           "+ {has_sommerswerd() == 1} [Use the Sommerswerd.] **Use the Sommerswerd.** -> sect57"),
          ("str",
           "+ [Use it (2).] **Use it (2).** -> sect171",
           "// P10: Vashna possession gate + item label (109 open; flag 0-safe ungranted)\n"
           "+ {b12_has_vashna == 1} [Use the Dagger of Vashna.] **Use the Dagger of Vashna.** -> sect171")],
    302: [("str", "~ end_section_healing(0)\n",
           "~ end_section_healing(0)\n"
           "// P10: Fireseed consumed on use (0-safe; single ->169 kept)\n"
           "{ b12_has_fireseed == 1:\n"
           "    ~ b12_has_fireseed = 0\n"
           "    **Used Fireseed.**\n"
           "}\n")],
    303: [("str",
           "+ [Completed the Lore-circle of the Spirit and the Lore-circle of Solaris.] **Completed the Lore-circle of the Spirit and the Lore-circle of Solaris.** -> sect315",
           "// P10: Spirit+Solaris circle gate (44/206 open)\n"
           "+ {(b12_has_spirit() == 1 and b12_has_solaris() == 1)} [Completed the Lore-circle of the Spirit and the Lore-circle of Solaris.] **Completed the Lore-circle of the Spirit and the Lore-circle of Solaris.** -> sect315")],
    306: [("str",
           "+ [The Sommerswerd.] **The Sommerswerd.** -> sect214",
           "// P10: Sommerswerd possession gate (danger 3 kept ungated)\n"
           "+ {has_sommerswerd() == 1} [The Sommerswerd.] **The Sommerswerd.** -> sect214"),
          ("str",
           "+ [Use either of them.] **Use either of them.** -> sect88",
           "// P10: Vashna/Helshezag possession gate (danger 3 kept ungated)\n"
           "+ {(b12_has_vashna == 1 or b12_has_helshezag == 1)} [Use either of them.] **Use either of them.** -> sect88")],
    309: [("str",
           "+ [Use it (2).] **Use it (2).** -> sect128",
           "// P10: Sommerswerd possession gate + item label (77 Bow/213 open)\n"
           "+ {has_sommerswerd() == 1} [Use the Sommerswerd.] **Use the Sommerswerd.** -> sect128")],
    316: [rank_patch(316, "Divination", "is_archmaster", 124,
                    "The Magnakai Discipline of Divination and have reached the rank of Archmaster.",
                    "The Magnakai Discipline of Divination and have reached the rank of Archmaster.", "283")],
    325: [rank_patch(325, "Huntmastery", "is_archmaster", 47,
                    "The Magnakai Discipline of Huntmastery and have reached the rank of Archmaster.",
                    "The Magnakai Discipline of Huntmastery and have reached the rank of Archmaster.", "256")],
    327: [rank_patch(327, "AnimalControl", "is_primate", 207,
                    "The Magnakai Discipline of Animal Control.", ANIM_PRIM, "49/337")],
    338: [rank_patch(338, "AnimalControl", "is_mentora", 273,
                    "The Magnakai Discipline of Animal Control.", ANIM_MENT, "98")],
}

DANGER = [(25, 208), (54, 40), (56, 208), (120, 38), (121, 331), (141, 40),
          (176, 208), (176, 340), (190, 208), (193, 208), (210, 345),
          (233, 73), (252, 132), (306, 3), (320, 19), (344, 277)]
OPEN_KEPT = [(50, 203), (101, 4), (143, 93), (157, 234), (169, 219),
             (174, 234), (181, 4), (216, 21), (217, 159), (241, 305),
             (243, 26), (252, 30), (294, 89), (308, 179), (270, 186),
             (25, 208), (56, 208), (190, 208), (193, 208), (54, 40), (141, 40)]


def choice_line(knot, tgt):
    for ln in knot.splitlines():
        s = ln.strip()
        if s.startswith("+") and f"-> sect{tgt}" in s:
            return s
    return ""


def main():
    errors = []
    gen = 0
    res = explicit_split_pass(FULL, CHUNKS, PATCHES, MARKER, errors,
                              no_marker_msg="sect{sid}: patched but no P10 marker (bug)",
                              draft_hint="run draft.py --book 12 first")
    if res is None:
        return 1
    patched, skipped = res
    tables = {}
    for fname in CHUNKS:
        text = read_text(FULL / fname)
        _head, spans = split_knots(text)
        for sid, s, e in spans:
            tables[sid] = text[s:e]
    rules = read_text(RULES) if RULES.exists() else ""
    # Explicit verify: gates + diverts + open fallback per touched sid.
    checks = [
        (14, "b12_is_tutelary() == 1", (215, 111)), (77, "b12_is_tutelary() == 1", (163, 5)),
        (80, "b12_is_archmaster() == 1", (33, 249)), (117, "b12_is_archmaster() == 1", (34, 143, 86)),
        (120, "b12_is_mentora() == 1", (13, 38)), (121, "b12_is_archmaster() == 1", (220, 331)),
        (125, "b12_is_principalin() == 1", (296, 327)), (144, "b12_is_mentora() == 1", (273, 98)),
        (165, "b12_is_mentora() == 1", (323, 191)), (168, "b12_is_scion() == 1", (329, 258)),
        (191, "b12_is_principalin() == 1", (251, 37)), (197, "b12_is_archmaster() == 1", (124, 283)),
        (210, "b12_is_principalin() == 1", (31, 345, 223)), (222, "b12_is_scion() == 1", (32, 198)),
        (233, "b12_is_mentora() == 1", (136, 73)), (249, "b12_is_tutelary() == 1", (83, 67)),
        (260, "b12_is_mentora() == 1", (298, 85, 144)), (316, "b12_is_archmaster() == 1", (124, 283)),
        (325, "b12_is_archmaster() == 1", (47, 256)), (327, "b12_is_primate() == 1", (207, 49, 337)),
        (338, "b12_is_mentora() == 1", (273, 98)),
        (156, "b12_has_solaris() == 1", (190, 56)),
        (303, "b12_has_spirit() == 1", (315, 44, 206)),
        (60, "has_sommerswerd() == 1", (192, 270, 344)),
        (309, "has_sommerswerd() == 1", (128, 77, 213)),
        (286, "has_sommerswerd() == 1", (57, 171, 109)),
        (286, "b12_has_vashna == 1", (57, 171, 109)),
        (306, "has_sommerswerd() == 1", (214, 88, 3)),
        (306, "b12_has_helshezag == 1", (214, 88, 3)),
        (176, "b12_has_helshezag == 1", (230, 208, 238, 340)),
        (176, "b12_has_zejar == 1", (230, 208, 238, 340)),
        (266, "b12_has_fireseed == 1", (302, 169, 68)),
    ]
    for sid, frag, divs in checks:
        gen += 1
        k = tables.get(sid, "")
        if frag not in k:
            errors.append(f"sect{sid} gate missing ({frag})")
        for d in divs:
            gen += 1
            if f"-> sect{d}" not in k:
                errors.append(f"sect{sid} divert {d} missing (no-divert rule)")
        choices = [ln.strip() for ln in k.splitlines()
                   if ln.strip().startswith("+") and "->" in ln]
        if choices and all(re.match(r"\+\s*\{", c) for c in choices):
            errors.append(f"sect{sid} fallback gated (want open fallback)")
    # Rank label honesty for relabelled sids.
    for sid, frag in ((14, INV_TUT), (77, DIV_TUT), (125, HUNT_PRIN), (191, HUNT_PRIN),
                      (144, ANIM_MENT), (338, ANIM_MENT), (165, DIV_MENT), (260, DIV_MENT),
                      (168, PSI_SCION), (222, INV_SCION), (210, DIV_PRIN),
                      (249, PATH_TUT), (327, ANIM_PRIM)):
        gen += 1
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} rank label missing ({frag[:40]}...)")
    gen += 1
    if "[Huntmastery, Pathsmanship, or Divination.]" not in tables.get(181, ""):
        errors.append("sect181 widened disc label missing")
    # Fireseed VAR + consume.
    gen += 1
    if "VAR b12_has_fireseed = 0" not in rules:
        errors.append("rules.ink Fireseed VAR missing")
    k302 = tables.get(302, "")
    gen += 1
    if "~ b12_has_fireseed = 0" not in k302 or "Used Fireseed." not in k302:
        errors.append("sect302 Fireseed consume/clear missing")
    # P9 preserved (Bow strict + erases).
    for sid in (18, 48, 49, 103, 113, 118, 146, 163, 60, 309, 240, 12):
        gen += 1
        if "b12_bow_held() == 1 and b12_arrows >= 1" not in tables.get(sid, ""):
            errors.append(f"sect{sid} Bow strict missing (P10 must preserve P9)")
    for sid, tmp in ((82, "fired82"), (236, "fired236"), (119, "fired119"), (276, "fired276")):
        gen += 1
        if tmp not in tables.get(sid, ""):
            errors.append(f"sect{sid} arrow erase missing (P10 must preserve P9)")
    # P2 gates preserved (cube/explosive/kika/gold/medal/adgana/disc).
    for sid, frag in ((95, "b12_has_black_cube == 1"), (76, "b12_has_crystal_explosive == 1"),
                      (162, "b12_kika > 0"), (184, "b12_kika >= 10"),
                      (221, "b12_kika > 0"), (314, "b12_has_medal == 1"),
                      (145, "Take the Dose"), (166, "has_sommerswerd() == 1"),
                      (188, "b12_is_principalin() == 1")):
        gen += 1
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} P2 gate missing ({frag})")
    # Consume audit (deduct-or-honest, no free reuse).
    consume_checks = [
        (76, "~ b12_has_crystal_explosive = 0"), (350, "~ b12_has_crystal_explosive = 0"),
        (238, "~ b12_has_zejar = 0"), (43, "b12_kika = INT(b12_kika / 2)"),
        (202, "~ b12_kika = 0"), (61, "~ b12_kika = b12_kika - 10"),
        (61, "~ b12_stake = b12_stake + 10"), (225, "~ b12_stake = 0"),
        (265, "b12_kika = b12_kika + won265"),
    ]
    for sid, frag in consume_checks:
        gen += 1
        if frag not in tables.get(sid, ""):
            errors.append(f"sect{sid} consume missing ({frag})")
    gen += 1
    if rules.count("b12_adgana_bonus = 0") < 3:
        errors.append("rules.ink Adgana bonus clears <3 (want clear fn + combat exits)")
    # No-deduct rulings held (assert no invented deducts at 108/126/269).
    for sid, frag in ((108, "b12_kika = b12_kika -"), (126, "gold = gold -"),
                      (269, "b12_has_medal = 0")):
        gen += 1
        if frag in tables.get(sid, ""):
            errors.append(f"sect{sid} unexpected deduct ({frag}; P2 no-deduct ruling)")
    # Sect61 verdict (R1): fighter legs gated stake>=10; sole entry 184 gated >=10.
    gen += 1
    if not choice_line(tables.get(61, ""), 265).startswith("+ {b12_stake >= 10} ["):
        errors.append("sect61 fighter leg ->265 ungated (want stake>=10 gated, R1 verdict)")
    gen += 1
    if not choice_line(tables.get(61, ""), 225).startswith("+ {b12_stake >= 10} ["):
        errors.append("sect61 fighter leg ->225 ungated (want stake>=10 gated, R1 verdict)")
    inb61 = sorted({sid2 for sid2, txt in tables.items()
                    if sid2 != 61 and re.search(r"->\s*sect61\b", txt)})
    gen += 1
    if inb61 != [184]:
        errors.append(f"sect61 inbound {inb61} (want [184] gated entry)")
    # Danger legs stay ungated-coded (safe-leg-only gating doctrine).
    for sid, tgt in DANGER:
        gen += 1
        cl = choice_line(tables.get(sid, ""), tgt)
        if not cl or cl.startswith("+ {"):
            errors.append(f"sect{sid} danger leg {tgt} missing/gated (want ungated-coded)")
        if "(Danger!)" not in cl:
            errors.append(f"sect{sid} danger suffix missing on leg {tgt}")
    # Open-kept plain/danger legs stay ungated.
    for sid, tgt in OPEN_KEPT:
        gen += 1
        cl = choice_line(tables.get(sid, ""), tgt)
        if not cl or cl.startswith("+ {"):
            errors.append(f"sect{sid} open-kept leg {tgt} gated/missing (want OPEN)")
    # Fully-gated scan: only documented allowlist (12 bow-invariant, 61 R1 stake-invariant, 314 source).
    gated_only = []
    for sid, k in sorted(tables.items()):
        choices = [ln.strip() for ln in k.splitlines()
                   if ln.strip().startswith("+") and "->" in ln]
        if choices and all(re.match(r"\+\s*\{", c) for c in choices):
            if sid in (12, 61, 314):
                continue
            gated_only.append(sid)
    gen += 1
    if gated_only:
        errors.append(f"fully-gated knots beyond allowlist [12,61,314]: {gated_only}")
    # Label audit for touched sids.
    for sid in sorted(PATCHES):
        txt = tables.get(sid, "")
        labs = []
        for ln in txt.splitlines():
            s = ln.strip()
            if s.startswith("+") and "[" in s and "->" in s:
                m = re.search(r"\[([^\]]*)\]", s)
                if m:
                    if m.group(1) != "Continue.":
                        labs.append(m.group(1))
                    if len(m.group(1)) > 85:
                        errors.append(f"sect{sid} label exceeds 85: {m.group(1)[:60]}...")
                    if re.search(r"\b[Tt]urn to \d+|\b[Ss]ection \d+", m.group(1)):
                        errors.append(f"sect{sid} label has digits: {m.group(1)[:60]}")
        if len(labs) != len(set(labs)):
            errors.append(f"sect{sid} duplicate nav labels: {labs}")
    seen = set(patched) | set(skipped)
    report_missing(PATCHES, seen, errors)
    print(f"p10: explicit patched={sorted(patched)} skipped={sorted(skipped)} generic={gen}")
    counts = todo_counts(FULL, CHUNKS)
    print(f"p10: TODO remaining: {dict(sorted(counts.items()))} total={sum(counts.values())}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
