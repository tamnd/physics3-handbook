"""B1, Chapter 1, fig:kck-drag-crisis. The drag coefficient of a smooth sphere against the Reynolds number, from the
fit of Morrison (2016) to the sphere data of Schlichting, drawn on a logarithmic axis of Re from 10^4 to 10^6 (the fit
is not for Re above 10^6). The band is the critical Reynolds number of footballs, 2.2e5 to 3.0e5 (Asai et al. 2007).
The marks on the axis are the four balls of the table at the speeds of their games, Re = rho v d/eta."""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _b1_01 import BALLS, morrison_cd, reynolds  # noqa: E402

from phb.figlib import figure, tint  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

U = [4 + 2 * k / 400 for k in range(401)]
CD = [float(morrison_cd(10 ** u)) for u in U]
RE = {k: reynolds(v, d) for k, (_, d, _, v) in BALLS.items()}
assert abs(RE["football"] - 3.67e5) < 1e3 and abs(RE["ping-pong"] - 2.67e4) < 1e2
assert abs(float(morrison_cd(1e5)) - 0.427) < 0.002 and abs(float(morrison_cd(3e5)) - 0.173) < 0.002
assert abs(float(morrison_cd(3.67e5)) - 0.102) < 0.002
_i = min(range(len(U)), key=CD.__getitem__)
assert abs(10 ** U[_i] - 4.4e5) < 0.1e5 and abs(CD[_i] - 0.090) < 0.002
BAND = (math.log10(2.2e5), math.log10(3.0e5))
NAMES = {"shot": "shot", "football": "football", "ping-pong": "ping-pong", "beach": "beach"}
POS = {"shot": "above left", "football": "above right", "ping-pong": "above", "beach": "above"}

ALT = ("A graph of the drag coefficient, from 0 to 0.5, against the Reynolds number on a logarithmic axis from ten "
       "thousand to one million. The curve stays near 0.4 to 0.45 up to about two hundred thousand, then falls "
       "steeply to a minimum near 0.09 at about four hundred and forty thousand, and rises a little after. A shaded "
       "band from 220 thousand to 300 thousand marks the crisis of footballs. Four marks on the horizontal axis show "
       "the ping-pong ball, the shot, the beach ball and the football, from left to right.")


@figure("b1-01-drag-crisis", size=(5.2, 2.5), aspect="auto", alt=ALT)
def drag_crisis(c):
    c.region([(BAND[0], 0), (BAND[1], 0), (BAND[1], 0.5), (BAND[0], 0.5)], color="muted", k=0.8)
    c.text((sum(BAND) / 2, 0.5), "footballs", pos="above")
    ph.plot_frame(c, 4, 6, 0, 0.5, x=r"\mathrm{Re}", y=r"C_\mathrm{D}", xticks=[4, 4.5, 5, 5.5, 6],
                  xticklabels=["10^4", "", "10^5", "", "10^6"], yticks=[0, 0.1, 0.2, 0.3, 0.4, 0.5])
    c.curve(list(zip(U, CD)), color="accent")
    for k, re in RE.items():
        u = math.log10(re)
        c.path([(u, 0), (u, 0.035)], color="ink", width=0.9)
        c.text((u, 0.035), NAMES[k], pos=POS[k])
