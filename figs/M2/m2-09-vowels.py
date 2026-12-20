"""M2, Chapter 9, fig:fou-vowels. (a) The spectra of the model vowels /i/ and /u/ at the pitch 120 Hz, in dB, with
the gain of the tract dashed. (b) The first two formants F_1 and F_2 of ten English vowels, the means for men of
Peterson and Barney (1952), each named by the word they used (heed, hid, ...)."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_09 import FORMANTS, tract, vowel_lines

ALT = ("(a) Two line spectra from 0 to 4 kilohertz, one for the vowel i and one for the vowel u, at the same pitch. "
       "For i the lines are strong near 0.3 kilohertz and again near 2.3 to 3 kilohertz. For u the strong lines are "
       "all below 1 kilohertz. (b) Ten dots, one for each vowel, with the second formant across from 0.8 to 2.4 "
       "kilohertz and the first formant up from 0.2 to 0.8 kilohertz. Heed sits at the far right and low, who'd at "
       "the left and low, and hod near the top.")

F1 = 120.0
# Peterson and Barney 1952, Table II, men: (word, F1, F2) in Hz.
PB = [("heed", 270, 2290), ("hid", 390, 1990), ("head", 530, 1840), ("had", 660, 1720), ("hod", 730, 1090),
      ("hawed", 570, 840), ("hood", 440, 1020), ("who'd", 300, 870), ("hud", 640, 1190), ("heard", 490, 1350)]


def db(v):
    return 20 * np.log10(np.maximum(v, 1e-4))


@figure("m2-09-vowels", size=(FULL, 3.0), panels=2, ratios=(1, 1), share=False, alt=ALT)
def vowels(a, b):
    fq = np.linspace(0, 4000, 801)
    for k, (v, y0) in enumerate((("i", 2.0), ("u", 0.0))):
        fr = ph.Frame(a, (0, 4000), (-40, 3), box=(0, y0, 4.2, y0 + 1.55))
        fr.axes("f" if v == "u" else "", "", "kHz" if v == "u" else "", "", xticks=[0, 1000, 2000, 3000, 4000],
                xticklabels=["0", "1", "2", "3", "4"] if v == "u" else ["", "", "", "", ""], yticks=[-40, 0],
                grid=False)
        g = tract(fq, FORMANTS[v])
        fr.curve((fq, np.maximum(db(g / g.max()), -40)), color="accent", width=style.CONSTR, dash="dashed")
        lines, amps = vowel_lines(F1, FORMANTS[v], 4000)
        for f, h in zip(lines, db(amps)):
            if h > -40:
                a.segment(fr(f, -40), fr(f, h), color="ink", width=style.CTRL)
        a.label(fr(4000, 0), f"\\text{{/{v}/}}", pos="left", gap=2)
    a.caption = "two vowels, level in dB"
    fb = ph.Frame(b, (700, 2450), (200, 800), box=(0, 0, 4.2, 3.6))
    fb.axes("F_2", "F_1", "kHz", "kHz", xticks=[1000, 1500, 2000], xticklabels=["1", "1.5", "2"],
            yticks=[200, 400, 600, 800], yticklabels=["0.2", "0.4", "0.6", "0.8"], grid=True)
    pos = {"heed": "left", "hid": "left", "head": "above", "had": "above", "hod": "above", "hawed": "right",
           "hood": "below", "who'd": "right", "hud": "right", "heard": "right"}
    for w, f1, f2 in PB:
        col = "accent" if w in ("heed", "hod", "who'd") else "ink"
        fb.point(f2, f1, color=col, r=1.8)
        b.label(fb(f2, f1), f"\\text{{{w}}}", pos=pos[w], color=col, gap=2.5)
    for v, w in (("i", "heed"), ("a", "hod"), ("u", "who'd")):
        f1, f2 = FORMANTS[v][:2]
        assert next((p for p in PB if p[0] == w))[1:] == (f1, f2)
    b.caption = "ten vowels"
