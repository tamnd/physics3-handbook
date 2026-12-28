"""Q2, Chapter 4, fig:qho-bonds. The lowest levels of H2 and D2 in one well, measured from the bottom (huber1979): a
Morse curve with the stiffness 575 N/m and the depth 4.748 eV, the energies 4.478 eV and 4.556 eV that break the
molecules, and the bottom enlarged.
"""

import math
import os
import sys

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_04 import HB, QE, WAVE, reduced, U  # noqa: E402

NU, LIFT = {"H": 4401.21, "D": 3115.50}, {"H": 4.478, "D": 4.556}    # 1/cm and eV
DEPTH, RE = 4.748, 74.1                                              # eV, pm
K = reduced("H", "H") * U * (NU["H"] * WAVE * QE / HB) ** 2
A = math.sqrt(K / (2 * DEPTH * QE)) * 1e-12
LOW = {k: DEPTH - LIFT[k] for k in LIFT}
assert (f"{K:.0f}", f"{LOW['H']:.3f}", f"{LOW['D']:.3f}") == ("575", "0.270", "0.192")
assert (f"{LIFT['D'] - LIFT['H']:.3f}", f"{(NU['H'] - NU['D']) * WAVE / 2:.3f}") == ("0.078", "0.080")


def morse(x):
    return DEPTH * (1 - math.exp(-A * x)) ** 2


def points(g, a, b, top):
    return [g(x + RE, morse(x)) for x in (a + (b - a) * i / 800 for i in range(801)) if morse(x) <= top]


ALT = ("Panel a: the potential energy of two hydrogen atoms against their distance from 30 to 250 picometres. The "
       "curve falls to zero at 74 and rises towards a dashed line at 4.75 electronvolts. Two short lines lie close "
       "together near the bottom. From each an arrow rises to the dashed line, 4.48 from the upper one and 4.56 "
       "from the lower one. Panel b: the bottom enlarged, to 0.5 electronvolts. The line of H 2 lies at 0.27, the "
       "line of D 2 at 0.19.")


@figure("q2-04-bonds", size=(FULL, 2.7), panels=2, alt=ALT)
def bonds(a, b):
    g = ph.Frame(a, (30, 250), (0, 5.6), box=(0, 0, 4.4, 4.0))
    g.axes("r", "U", "pm", "eV", xticks=[50, 100, 150, 200, 250], yticks=[0, 1, 2, 3, 4, 5], over=(0.12, 0.1))
    a.segment(g(30, DEPTH), g(250, DEPTH), color="muted", width=style.CTRL, dash="dashed")
    a.curve(points(g, -44, 176, 5.6), color="muted")
    h = ph.Frame(b, (55, 100), (0, 0.5), box=(0, 0, 4.4, 4.0))
    h.axes("r", "U", "pm", "eV", xticks=[60, 70, 80, 90, 100], yticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5],
           over=(0.12, 0.1))
    b.curve(points(h, -19, 26, 0.5), color="muted")
    for key, at, col in (("H", 145, "accent"), ("D", 190, "ink")):
        e = LOW[key]
        ends = [math.log(1 + s * math.sqrt(e / DEPTH)) / -A + RE for s in (1, -1)]
        a.segment(g(ends[0], e), g(200, e), color=col, width=style.VECTOR)
        a.arrow(g(at, e), g(at, DEPTH), color=col, width=style.VECTOR)
        a.label(g(at, 1.6), f"{LIFT[key]:.2f}", pos="right", size="footnotesize")
        b.segment(h(ends[0], e), h(ends[1], e), color=col, width=style.VECTOR)
        b.label(h(ends[1], e), rf"\mathrm{{{key}}}_2", pos="right", gap=5, size="footnotesize")
    a.caption, b.caption = "the whole well", "the bottom"
