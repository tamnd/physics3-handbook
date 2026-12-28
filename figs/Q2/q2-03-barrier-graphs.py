"""Q2, Chapter 3, fig:tnl-barrier-graphs. (a) T of an electron at a barrier of 2.0 eV and 0.50 nm against its energy,
exact (solid) and in the thick form (dashed). (b) T at 1.0 eV against the width, for an electron and for a proton.
"""

import math
import os
import sys

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_03 import ONE, Walls, thick  # noqa: E402

HEAVY = 1836.15267
assert f"{2 * ONE * math.sqrt(HEAVY) * 0.5:.0f} {2 * ONE * 0.5:.2f}" == "220 5.12"
ALT = ("Two panels with T on logarithmic scales. Panel a: T against the energy from 0 to 2 electronvolts. The solid "
       "curve rises steeply at first and then slowly, to 0.006 at 0.5, 0.024 at 1.0 and 0.23 at 2.0. The dashed "
       "curve lies on it up to about 1.5, and then it bends down, away from the solid one. Panel b: T against the "
       "width from 0 to 2 nanometres, from 1 down to ten to the minus 12. The line of the electron falls to five "
       "times ten to the minus 9 at 2 nanometres. The line of the proton drops almost upright, close to zero width.")


@figure("q2-03-barrier-graphs", size=(FULL, 2.6), panels=2, alt=ALT)
def graphs(a, b):
    g = ph.Frame(a, (0, 2), (-4, 0), box=(0, 0, 4.6, 4.0))
    g.axes("E", "T", "eV", "", xticks=[0, 0.5, 1, 1.5, 2], yticks=[-4, -3, -2, -1, 0],
           yticklabels=["10^{-4}", "0.001", "0.01", "0.1", "1"], over=(0.12, 0.1))
    xs = [e for e in (0.001 + 1.998 * (i / 500) for i in range(501))]
    for f, col, dash in ((lambda e: thick(e, 2, 0.5), "ink", "dashed"),
                         (lambda e: Walls(e, [(2.0, 0.5)]).t, "accent", None)):
        pts = [(e, math.log10(f(e))) for e in xs if f(e) > 1e-4]
        g.curve(([p[0] for p in pts], [p[1] for p in pts]), color=col, **({"dash": dash} if dash else {}))
    a.point(g(1, math.log10(Walls(1.0, [(2.0, 0.5)]).t)), color="accent", r=2.6)
    h = ph.Frame(b, (0, 2), (-12, 0), box=(0, 0, 4.6, 4.0))
    h.axes("a", "T", "nm", "", xticks=[0, 0.5, 1, 1.5, 2], yticks=[-12, -9, -6, -3, 0],
           yticklabels=["10^{-12}", "10^{-9}", "10^{-6}", "0.001", "1"], over=(0.12, 0.1))
    ws = [2 * i / 200 for i in range(201)]
    h.curve((ws, [math.log10(Walls(1.0, [(2.0, w)] if w else []).t) for w in ws]), color="accent")
    hs = [0.064 * i / 100 for i in range(101)]
    ps = [math.log10(Walls(1.0, [(2.0, w)] if w else [], mass=HEAVY).t) for w in hs]
    h.curve(([w for w, p in zip(hs, ps) if p > -12], [p for p in ps if p > -12]), color="ink")
    b.label(h(1, math.log10(Walls(1.0, [(2.0, 1.0)]).t)), r"\mathrm{e}", pos="above right", gap=3)
    b.label(h(0.04, -8.5), r"\mathrm{p}", pos="right", gap=6)
    a.caption, b.caption = "a barrier of 0.50 nm", "an electron and a proton"
