"""M2, Chapter 10, fig:dsp-packet-widths. Gaussian packets of three widths and their spectra. (a) The envelopes
exp(-x^2/w^2) for w = 0.5, 1 and 2 (in any unit of length L). (b) The amplitudes exp(-(k - k_0)^2 w^2/4) for the same
three packets; each falls to 1/e at k - k_0 = 2/w = 4, 2 and 1 (in 1/L). The dotted line is 1/e. The product of the
half-widths is w (2/w) = 2 for every packet."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

E1 = math.exp(-1)
STY = ((0.5, "ink", "dotted"), (1.0, "accent", "solid"), (2.0, "ink", "dashed"))

ALT = ("Left: three bell-shaped envelopes of packets, narrow, medium and wide, with the half-widths w equal to 0.5, "
       "1 and 2. Right: the amplitudes of the waves in each packet against the wave number. The narrow packet has "
       "the widest spread of wave numbers and the wide packet the narrowest. A dotted line marks the level 1 over e.")


@figure("m2-10-packet-widths", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def packet_widths(a, b):
    xs = np.linspace(-4, 4, 400)
    f = ph.Frame(a, (-4, 4), (0, 1.15), box=(0, 0, 5.4, 3.2))
    f.axes("x", "", xticks=(-4, -2, 0, 2, 4), yticks=[], grid=False, yat=0, over=0.3)
    for w, col, dash in STY:
        f.curve((xs, np.exp(-(xs / w) ** 2)), color=col, width=style.VECTOR, dash=dash)
    a.path([f(-4, E1), f(4, E1)], color="mutedtext", width=style.CONSTR, dash="dotted")
    a.label(f(4, E1), "1/e", pos="above left", color="mutedtext", gap=2)
    for (w, col, dash), y in zip(STY, (1.08, 0.95, 0.82)):
        a.path([f(-3.95, y), f(-3.35, y)], color=col, width=style.VECTOR, dash=dash)
        a.label(f(-3.35, y), f"w = {w:g}", pos="right", color=col, gap=3)
    a.caption = "envelopes in $x$"
    ks = np.linspace(-6, 6, 400)
    g = ph.Frame(b, (-6, 6), (0, 1.15), box=(0, 0, 5.4, 3.2))
    g.axes("k - k_0", "", xticks=(-4, -2, 0, 2, 4), yticks=[], grid=False, yat=0, over=0.3)
    for w, col, dash in STY:
        g.curve((ks, np.exp(-(ks * w) ** 2 / 4)), color=col, width=style.VECTOR, dash=dash)
    b.path([g(-6, E1), g(6, E1)], color="mutedtext", width=style.CONSTR, dash="dotted")
    b.caption = "amplitudes in $k$, lines as in (a)"
