"""E1, Chapter 13, fig:emw-sine. The sine wave E_x = E0 cos(kz - wt) in two views.

(a) A snapshot along z at t = 0 (solid) and at t = T/4 (dashed): the crest at z = 0 moves to z = lambda/4. The
wavelength is marked between two crests. (b) The record at z = 0 against t: cos(wt), with the period marked between
two crests. Units: z in wavelengths and t in periods, so the figure holds for every frequency.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs. The first shows the field E x against z at one moment: a cosine curve, solid, with a crest at z "
       "equals 0 and the next at one wavelength, lambda, marked by an arrow between them. A dashed copy, a quarter "
       "of a period later, is shifted to the right by a quarter of a wavelength. The second graph shows E x at the "
       "point z equals 0 against the time t: a cosine with crests one period T apart.")


@figure("e1-13-sine", size=(FULL, 1.8), panels=2, aspect="auto", alt=ALT)
def sine(a, b):
    zs = np.linspace(-0.25, 2.0, 300)
    fa = ph.Frame(a, (-0.25, 2.0), (-1.2, 1.6), box=(0, 0, 4.0, 2.6))
    fa.axes("z", "E_x", "", "", xticks=(0, 1, 2), xticklabels=("0", "\\lambda", "2\\lambda"),
            yticks=(-1, 1), yticklabels=("-E_0", "E_0"), grid=False)
    fa.curve((zs, np.cos(2 * math.pi * zs)), color="accent")
    fa.curve((zs, np.cos(2 * math.pi * (zs - 0.25))), color="ink", width=style.VECTOR, dash="dashed")
    a.arrow(fa(0, 1.3), fa(1, 1.3), color="ink", width=style.CTRL, both=True)
    a.label(fa(0.5, 1.3), "\\lambda", pos="above")
    a.arrow(fa(0.02, 1.05), fa(0.23, 1.05), color="ink", width=style.VECTOR)
    ts = np.linspace(-0.25, 2.0, 300)
    fb = ph.Frame(b, (-0.25, 2.0), (-1.2, 1.6), box=(0, 0, 4.0, 2.6))
    fb.axes("t", "E_x", "", "", xticks=(0, 1, 2), xticklabels=("0", "T", "2T"),
            yticks=(-1, 1), yticklabels=("-E_0", "E_0"), grid=False)
    fb.curve((ts, np.cos(2 * math.pi * ts)), color="accent")
    b.arrow(fb(0, 1.3), fb(1, 1.3), color="ink", width=style.CTRL, both=True)
    b.label(fb(0.5, 1.3), "T", pos="above")
