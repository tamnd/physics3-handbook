"""M3, Chapter 4, fig:noe-slope. The pucks of @ex:noe-slope: 0.20 kg and 0.30 kg, a spring of 20 N/m and natural
length 0.10 m along the level line x, a slope of 10 degrees; puck 1 is flicked away from puck 2 at 0.50 m/s. (a) The
slope in an oblique view, with x level and y down the slope. (b) The paths for 0.50 s seen square on to the slope,
with y down the slope to the right and x across, up the page: the pucks (grey) and their centre of mass (ink)."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

G, AL = 9.81, math.radians(10.0)
M1, M2, KS, L0, V1 = 0.20, 0.30, 20.0, 0.10, 0.50
M = M1 + M2
W = math.sqrt(KS * M / (M1 * M2))
T = np.linspace(0, 0.5, 401)
X = M1 * L0 / M + (M1 * V1 / M) * T
SEP = L0 + (V1 / W) * np.sin(W * T)
X1, X2 = X + (M2 / M) * SEP, X - (M1 / M) * SEP
Y = 0.5 * G * math.sin(AL) * T ** 2
assert abs(W - 12.9) < 0.05 and abs(Y[-1] - 0.213) < 0.002 and abs(X[-1] - X[0] - 0.10) < 1e-9
ALT = ("Two panels. (a) A tilted plane drawn as a parallelogram, with its high edge at the back. Two discs on it "
       "are joined by a spring along the level direction, marked x; an arrow y points down the slope, toward the "
       "front. (b) A graph with y down the slope to the right, from 0 to 0.25 metres, and x across, up the page. "
       "A smooth curve, the centre of mass, rises steadily and bends to the right ever faster. Two wavy grey "
       "curves, the pucks, swing about it, one above and one below.")


@figure("m3-04-slope", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def slope(a, b):
    a.polygon([(0, 0), (3.0, 0), (3.6, 1.4), (0.6, 1.4)], fill=None, color="ink", width=style.VECTOR)
    p2, p1 = np.array([1.2, 0.75]), np.array([2.1, 0.75])
    ph.spring(a, p2 + (0.15, 0), p1 - (0.15, 0), coils=5, width=0.12)
    ph.ball(a, p2, r=0.15, color="ink", fill="muted", label="2", pos="center")
    ph.ball(a, p1, r=0.15, color="ink", fill="muted", label="1", pos="center")
    a.arrow(p1 + (0.18, 0), p1 + (0.7, 0), color="series2", label=r"0.50\,\mathrm{m/s}", pos="above", at=0.6)
    a.arrow((0.35, 0.2), (0.95, 0.2), color="ink", label="x", pos="above")
    a.arrow((0.75, 1.1), (0.45, 0.4), color="ink", label="y", pos="left")
    a.text((2.4, 1.4), "top of the slope", pos="above", gap=2)
    a.caption = "the slope"
    f = ph.Frame(b, (0, 0.25), (-0.05, 0.25), box=(0, 0, 2.6, 2.6))
    f.axes("y", "x", xunit="m", yunit="m", xticks=[0, 0.1, 0.2], yticks=[0, 0.1, 0.2])
    f.curve((Y, X1), color="muted", width=style.CTRL)
    f.curve((Y, X2), color="muted", width=style.CTRL)
    f.curve((Y, X), color="ink", width=style.CURVE)
    b.label(f(Y[-1], X1[-1]), "1", pos="right", gap=3, color="mutedtext")
    b.label(f(Y[-1], X2[-1]), "2", pos="right", gap=3, color="mutedtext")
    b.text(f(Y[-1], X[-1]), "centre of mass", pos="right", gap=3)
    b.caption = "the paths"
