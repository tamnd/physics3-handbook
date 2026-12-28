"""M3, Chapter 4, fig:noe-polar. A free puck at 2.0 m/s on the line y = 0.50 m. (a) Its places every 0.25 s from
t = -0.75 s to 0.75 s, and the triangles swept by the line from the origin, each of area 0.125 m^2. (b) Against time:
r in m, phi dot in rad/s and r^2 phi dot = 1.0 m^2/s."""

import numpy as np

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

V, D = 2.0, 0.50
XS = V * np.arange(-0.75, 0.76, 0.25)
T = np.linspace(-0.75, 0.75, 301)
RR = np.sqrt(D ** 2 + (V * T) ** 2)
PHD = V * D / RR ** 2
ALT = ("Two panels. (a) A level row of seven dots, equally spaced, 0.5 metres above a point O. Thin lines join O "
       "to each dot, making six thin triangles with the same base and height, shaded in turn. (b) Three curves "
       "against the time from minus 0.75 to 0.75 seconds: the distance r dips to 0.5 in the middle; the rate phi dot "
       "peaks at 4 in the middle; r squared phi dot is a level line at 1.")


@figure("m3-04-polar", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def polar(a, b):
    for i in range(len(XS) - 1):
        if i % 2 == 0:
            a.polygon([(0, 0), (XS[i], D), (XS[i + 1], D)], fill=tint("series1", 0.8), color=None)
    for x in XS:
        a.segment((0, 0), (x, D), color="muted", width=style.CONSTR)
    a.segment((XS[0] - 0.2, D), (XS[-1] + 0.3, D), color="ink", width=style.CTRL, dash="dashed")
    for x in XS:
        a.point((x, D), color="series1", r=2.0)
    a.arrow((XS[-1], D), (XS[-1] + 0.3, D), color="series1")
    a.point((0, 0), color="ink", r=1.5)
    a.label((0, 0), "O", pos="below", gap=3)
    ph.dimension(a, (XS[0] - 0.15, 0), (XS[0] - 0.15, D), r"0.50\,\mathrm{m}")
    a.caption = "equal times, equal areas"
    f = ph.Frame(b, (-0.75, 0.75), (0, 4.5), box=(0, 0, 3.0, 2.0))
    f.axes("t", "", xunit="s", xticks=[-0.5, 0, 0.5], yticks=[0, 1, 2, 3, 4])
    f.curve((T, RR), color="series1", width=style.VECTOR)
    f.curve((T, PHD), color="series2", width=style.VECTOR, dash="dashed")
    f.curve((T, RR ** 2 * PHD), color="series3", width=style.VECTOR, dash="dotted")
    b.label(f(0.62, RR[280]), r"r\ (\mathrm{m})", pos="above left", gap=2, color="series1")
    b.label(f(0.08, 3.9), r"\dot\phi\ (\mathrm{rad/s})", pos="right", gap=4, color="series2")
    b.label(f(-0.55, 1.0), r"r^2\dot\phi\ (\mathrm{m^2/s})", pos="above", gap=2, color="series3")
    b.caption = "against time"
