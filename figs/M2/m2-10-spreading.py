"""M2, Chapter 10, fig:dsp-spreading, for ex:dsp-swell-spread. The width w(t) = w_0 sqrt(1 + (t/tau)^2),
t_s = w_0^2/(2|omega"|), of groups of swell of period 10 s on deep water: k_0 = 0.0402 rad/m,
|omega''| = (1/4) g^(1/2) k_0^(-3/2) = 97.0 m^2/s. Three starting widths w_0 = 0.5, 1 and 2 km (tau = 0.358, 1.43
and 5.73 h). At 10 h the widths are 14.0, 7.05 and 4.02 km: the narrowest group ends the widest. The dotted line is
the late-time line w = 2|omega''| t/w_0 for w_0 = 1 km."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_10a import G, width_at

OM = 2 * math.pi / 10
K0 = OM ** 2 / G
WPP = 0.25 * math.sqrt(G) * K0 ** -1.5
assert f"{K0:.4f}" == "0.0402" and f"{WPP:.1f}" == "97.0"
TAU1 = 1000 ** 2 / (2 * WPP) / 3600
assert f"{TAU1:.2f}" == "1.43"
assert [f"{width_at(36000, w0, WPP) / 1000:.2f}" for w0 in (500, 1000, 2000)] == ["13.98", "7.05", "4.02"]

ALT = ("A graph of the width of a group of swell, in kilometres, against the time in hours, for three groups that "
       "start 0.5, 1 and 2 kilometres wide. Each width first grows slowly and then grows in proportion to the time. "
       "The narrowest group grows fastest: after 10 hours it is 14 kilometres wide, while the widest group is 4 "
       "kilometres wide.")


@figure("m2-10-spreading", size=(0.8 * FULL, 2.5), alt=ALT)
def spreading(c):
    f = ph.Frame(c, (0, 10), (0, 15), box=(0, 0, 6.6, 3.7))
    f.axes("t", "w", "h", "km", xticks=(0, TAU1, 2, 4, 6, 8, 10),
           xticklabels=["0", "t_\\mathrm{s}", "2", "4", "6", "8", "10"], yticks=(0, 5, 10, 15), grid=False, over=0.3)
    for t in (2, 4, 6, 8, 10):
        c.path([f(t, 0), f(t, 15)], color="light", width=style.GRID, layer=ph.BACK)
    for w in (5, 10, 15):
        c.path([f(0, w), f(10, w)], color="light", width=style.GRID, layer=ph.BACK)
    ts = np.linspace(0, 10, 300)
    for w0, col, dash in ((0.5, "ink", "dotted"), (1.0, "accent", "solid"), (2.0, "ink", "dashed")):
        ws = width_at(ts * 3600, w0 * 1000, WPP) / 1000
        f.curve((ts, ws), color=col, width=style.CURVE if w0 == 1 else style.VECTOR, dash=dash)
        c.label(f(10, ws[-1]), f"w_0 = {w0:g}\\ \\mathrm{{km}}", pos="right", color=col, gap=3)
    f.curve(lambda t: 2 * WPP * t * 3600 / 1e6, 0, 8.3, color="mutedtext", width=style.CONSTR, dash="dotted")
    f.point(TAU1, math.sqrt(2), color="accent")
    c.path([f(TAU1, 0), f(TAU1, math.sqrt(2))], color="mutedtext", width=style.CONSTR, dash="dotted")
