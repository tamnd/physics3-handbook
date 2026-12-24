"""F1, Chapter 11, fig:phe-exr-pair. The energy of a made-up pair of atoms against their distance r: the curve of Morse
with the depth 2 eV, the distance 0.25 nm at the bottom and the width 1 / a = 0.125 nm (_f1_11.morse), and the parabola
(1/2) k (r - d)^2 - E_b with k = 2 E_b a^2 = 256 eV/nm^2 (dashed) that fits the bottom, for exr:phe-pair-curve.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_11 import MORSE_D, MORSE_K, MORSE_R0, morse

R0, R1, YMIN, YMAX = 0.15, 0.6, -2.5, 2.0


def parabola(r):
    return 0.5 * MORSE_K * (r - MORSE_R0) ** 2 - MORSE_D


def samples(fn, n=300):
    out = []
    for i in range(n + 1):
        r = R0 + (R1 - R0) * i / n
        y = fn(r)
        if YMIN <= y <= YMAX:
            out.append((r, y))
    return out


ALT = ("A graph of the energy in electronvolts, from minus 2.5 to 2 up, against the distance r in nanometres, from 0.15 "
       "to 0.6 across. A curve in the accent comes down steeply from the top near 0.19 nm, reaches its lowest point, "
       "minus 2 eV at 0.25 nm, and rises slowly toward zero at large r. A dashed parabola touches the bottom of the "
       "curve and rises on both sides, close to the curve only near 0.25 nm.")


@figure("f1-11-exr-pair", size=(WIDE, 2.8), alt=ALT)
def exr_pair(c):
    f = Frame(c, (R0, R1), (YMIN, YMAX), (0.6, 0.35, 3.85, 2.45))
    f.axes(xlabel=r"$r$ (nm)", ylabel=r"$E$ (eV)", xticks=[0.2, 0.3, 0.4, 0.5, 0.6],
           yticks=[-2, -1, 0, 1, 2], xticklabels=["0.2", "0.3", "0.4", "0.5", "0.6"],
           yticklabels=["-2", "-1", "0", "1", "2"])
    f.hline(0.0, color="muted", width=0.6)
    c.path(f.pts(*zip(*samples(parabola))), color="ink", width=0.9, dash="dashed")
    c.curve(f.pts(*zip(*samples(morse))))
