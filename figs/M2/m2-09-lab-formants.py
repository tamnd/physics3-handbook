"""M2, Chapter 9, fig:fou-lab-formants. The plane of F_2 (across) and F_1 (up). Grey: the means for men of Peterson
and Barney (1952) for ten vowels, as in fig:fou-vowels. Accent: the simulated readings of lab:fou-voice-spectrum for
five vowels (_m2_09), with error bars of half the pitch, the error of a formant read from the strongest line. Not a
measurement."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_09 import LAB_VOWELS, lab_reading

ALT = ("A plane with the second formant across from 0.7 to 2.5 kilohertz and the first formant up from 0.2 to 0.8 "
       "kilohertz. Ten grey dots are the means for men. Five coloured dots with error bars about 120 hertz long in "
       "each direction are the readings for hod, head, heed, hawed and who'd, and each sits on or next to the grey "
       "dot of the same word.")

PB = [("heed", 270, 2290), ("hid", 390, 1990), ("head", 530, 1840), ("had", 660, 1720), ("hod", 730, 1090),
      ("hawed", 570, 840), ("hood", 440, 1020), ("who'd", 300, 870), ("hud", 640, 1190), ("heard", 490, 1350)]


@figure("m2-09-lab-formants", size=(FULL, 3.2), alt=ALT)
def lab_formants(c):
    fr = ph.Frame(c, (700, 2500), (150, 850), box=(0, 0, 8.0, 4.4))
    fr.axes("F_2", "F_1", "kHz", "kHz", xticks=[1000, 1500, 2000, 2500], xticklabels=["1", "1.5", "2", "2.5"],
            yticks=[200, 400, 600, 800], yticklabels=["0.2", "0.4", "0.6", "0.8"], grid=True)
    for w, f1, f2 in PB:
        fr.point(f2, f1, color="muted", r=1.8)
    pos = {"hod": "right", "head": "right", "heed": "above", "hawed": "right", "who'd": "below"}
    step = {"right": (1, 0), "above": (0, 1), "below": (0, -1)}
    for w in LAB_VOWELS:
        l10, (n1, F1), (n2, F2) = lab_reading(w)
        e = l10 / 20
        fr.errorbars([F2], [F1], yerr=[e], xerr=[e], color="accent", r=1.9)
        sx, sy = step[pos[w]]
        c.label(fr(F2 + sx * e, F1 + sy * e), f"\\text{{{w}}}", pos=pos[w], color="accent", gap=3)
