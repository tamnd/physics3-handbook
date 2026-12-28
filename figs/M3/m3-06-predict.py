"""M3, Chapter 6, fig:sml-predict. Two molecules of CO2 with the same bonds: one with an ordinary carbon atom (12.000 u)
and one with carbon-13 (13.003 u), drawn darker. Below them, the three measured bands of the ordinary molecule on an
axis of wave number (data/F3/co2-vibrations), each with a question mark: which of them move?"""

import numpy as np

import _m3_06 as k
from phb.figlib import figure, style
from phb.figlib import physics as ph

ALT = ("Two straight molecules O, C, O side by side, drawn the same, except that the carbon of the right one is darker "
       "and marked carbon 13, while the left one is marked carbon 12. Below them an axis of wave number from 0 to "
       "2600 per centimetre carries three upright lines at 667, 1333 and 2349, each with a question mark above it.")


@figure("m3-06-predict", size=(3.7, 2.3), alt=ALT)
def predict(c):
    for x0, iso, kk in ((-1.75, "12", 0.85), (1.75, "13", 0.55)):
        pts = k.molecule(c, at=(x0, 0.0))
        ph.ball(c, tuple(pts[1]), r=k.RAD[1], label=r"\mathrm{C}", fill="ink", k=kk)
        c.label((x0, -k.RAD[0]), rf"{{}}^{{{iso}}}\mathrm{{CO_2}}", pos="below", gap=4)
    f = ph.Frame(c, (0, 2600), (0, 1), box=(-3.2, -2.6, 3.2, -1.5))
    f.axes("", "", xticks=[0, 1000, 2000], yticks=[], grid=False, over=0.2)
    for nu in (k.BEND, k.S_STRETCH, k.A_STRETCH):
        c.segment(f(nu, 0), f(nu, 0.75), color="accent", width=style.CURVE)
        c.label(f(nu, 0.75), rf"{nu:.0f}", pos="right", color="accent", gap=2)
        c.text(f(nu, 0.75), "?", pos="above", gap=2)
    c.text(f(1300, 0) + (0, -0.45), "wave number (cm$^{-1}$)", pos="below")
    c.view(-3.4, 3.6, -3.4, 0.6)
