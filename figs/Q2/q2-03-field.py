"""Q2, Chapter 3, fig:tnl-field. The potential energy of an electron at a metal surface with 4.5 eV of work function in
fields of 2 and 4 V/nm, and the Gamow factor of eq:tnl-field against the field.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03b import ONE  # noqa: E402

PHI = 4.5


def g_field(f):
    return 4 / 3 * ONE * math.sqrt(PHI) * PHI / f


assert f"{g_field(4):.1f} {math.exp(-g_field(4)):.0e} {math.exp(-g_field(2)):.0e}" == "16.3 8e-08 7e-15"
ALT = ("Panel a: a metal on the left with its levels filled up to zero, in grey. At its surface the potential energy "
       "jumps to 4.5 electronvolts. From there two straight lines go down. The steep one, marked 4, meets the dashed "
       "line of the electrons at 1.1 nanometres, the flat one, marked 2, at 2.25. Panel b: e to the minus G on a "
       "logarithmic scale against the field from 0 to 8 volts per nanometre. It rises from ten to the minus 18 at "
       "1.6 to seven times ten to the minus 15 at 2, to eight times ten to the minus 8 at 4 and to 0.0003 at 8. Dots "
       "mark 2 and 4.")


@figure("q2-03-field", size=(FULL, 2.6), panels=2, alt=ALT)
def field(a, b):
    g = ph.Frame(a, (-1, 3), (-2, 6), box=(0, 0, 4.5, 4.0))
    a.region([g(-1, -2), g(0, -2), g(0, 0), g(-1, 0)], color="muted", k=0.65)
    g.axes("x", "U", "nm", "eV", xticks=[-1, 0, 1, 2, 3], yticks=[-2, 0, 2, 4, 6], over=(0.12, 0.1))
    a.segment(g(-1, 0), g(3, 0), color="ink", width=style.CTRL, dash="dashed")
    a.segment(g(0, -2), g(0, PHI), color="accent", width=style.CURVE)
    for f, x, name in ((4, 1.625, "4"), (2, 3.0, "2")):
        a.segment(g(0, PHI), g(x, PHI - f * x), color="accent", width=style.CURVE)
        a.label(g(x, PHI - f * x), name, pos="right", gap=5)
    h = ph.Frame(b, (0, 8), (-18, 0), box=(0, 0, 4.4, 4.0))
    ticks = [-18, -12, -6, 0]
    h.axes(r"\mathcal{E}", "e^{-G}", "V/nm", "", xticks=[0, 2, 4, 6, 8], yticks=ticks,
           yticklabels=["10^{-18}", "10^{-12}", "10^{-6}", "1"], over=(0.12, 0.1))
    lo = g_field(1) / (18 * math.log(10))
    h.curve(lambda f: -g_field(f) / math.log(10), x0=lo, x1=8, n=200, color="accent")
    for f in (2, 4):
        b.point(h(f, -g_field(f) / math.log(10)), color="accent", r=2.6)
    a.caption, b.caption = "the barrier", "the Gamow factor"
