"""M2, Chapter 5, fig:chn-lab-shapes (sec:chn-beaded-string). The simulated shapes of the five modes, not a
measurement: the displacements of the five beads in the frame of the largest swing
(data/M2/chn-beaded-string/extract/shapes.csv), at x = 0.2 to 1.0 m, with the reading error 0.7 mm, and the
least-squares sine A sin(n pi x/D) between the clamps at x = 0 and D = 1.200 m (_m2_05_lab.amplitude:
A = 8.44, 9.04, 7.93, 9.18 and 7.48 mm)."""

import math

import numpy as np

from _m2_05_lab import D, DY, N, amplitude, shape
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Five small graphs of simulated readings, not a measurement, one for each mode: the displacement in "
       "millimetres, from minus 12 to 12, against the position along the cord, from 0 to 1.2 metres. Each has five "
       "dots with small error bars and a thin sine curve through them that is zero at both clamps. Mode 1: one arch "
       "up, about 9 millimetres high. Mode 2: one arch up and one down, and the middle bead near zero. Mode 3: three "
       "half waves, up, down, up, with beads 2 and 4 near zero. Mode 4: four half waves, with the middle bead near "
       "zero. Mode 5: five half waves, and the beads alternate up and down.")

XS = np.arange(1, N + 1) * D / (N + 1)


@figure("m2-05-lab-shapes", size=(FULL, 1.75), alt=ALT)
def lab_shapes(c):
    W, G = 1.6, 0.4
    c.view(-0.55, 5 * W + 4 * G + 0.75, -0.45, 2.1)
    for i in range(5):
        n = i + 1
        xb = i * (W + G)
        f = ph.Frame(c, (0, D), (-12, 12), box=(xb, 0, xb + W, 1.6))
        f.axes("x" if i == 4 else "", "y" if i == 0 else "", "m", "mm", xticks=[0, 0.6, 1.2], yticks=[-10, 0, 10],
               yticklabels=None if i == 0 else ["", "", ""], grid=False, xat=-12, over=0.12)
        c.path([f(0, 0), f(D, 0)], color="muted", width=style.CONSTR, dash="dotted")
        xs = np.linspace(0, D, 161)
        f.curve((xs, amplitude(n) * np.sin(n * math.pi * xs / D)), color="accent", width=style.CTRL)
        f.errorbars(XS, shape(n), yerr=DY, r=1.6, cap=2.5)
        c.text((xb + W / 2, 1.75), f"mode {n}", pos="above")
