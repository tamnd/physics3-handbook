"""M2, Chapter 10, fig:dsp-swell-sorting. Swell from a storm at x = 0 that blows at t = 0, in deep water.
(a) The groups of each period T travel at v_g = g T/(4 pi): straight lines x = v_g t in the plane of distance and
time. A buoy at D = 3000 km sees 20 s at 53.4 h and 14 s at 76.2 h. (b) The frequency at the buoy against the time:
f = g t/(4 pi D), a straight line from the time of the storm whose slope falls as 1/D. Computed, not measured."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_10c import G, arrival_h, vg_deep

ALT = ("Left: distance from a storm against time. Straight lines start from the storm, one for each period of the "
       "waves: 20, 14, 10 and 7 seconds. The longer the period, the steeper the line, so the long waves run ahead. "
       "A buoy 3000 kilometres away sees the 20 second waves after 53.4 hours and the 14 second waves after 76.2 "
       "hours. Right: the frequency at a buoy against time, for storms 3000, 6000 and 10000 kilometres away. Each "
       "is a straight line that starts at the time of the storm. The farther the storm, the smaller the slope.")


@figure("m2-10-swell-sorting", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def sorting(a, b):
    f = ph.Frame(a, (0, 120), (0, 6), box=(0, 0, 5.0, 3.4))
    f.axes("t", "x", "h", "1000\\ km", xticks=(0, 24, 48, 72, 96, 120), yticks=(0, 1, 2, 3, 4, 5, 6), over=0.3)
    for T, col in ((20, "accent"), (14, "accent"), (10, "ink"), (7, "ink")):
        v = float(vg_deep(T)) * 3600 / 1e6          # 1000 km per hour
        t1 = min(120, 6 / v)
        f.curve(lambda t, v=v: v * t, 0, t1, color=col, width=style.VECTOR,
                label=f"{T}\\ \\mathrm{{s}}", at=1.0, pos="above left" if t1 < 120 else "right")
    a.path([f(0, 3), f(120, 3)], color="mutedtext", width=style.CTRL, dash="dashed")
    a.label(f(14, 3), "\\text{buoy}", pos="above")
    for T in (20, 14):
        h = float(arrival_h(T, 3e6))
        f.point(h, 3)
        a.path([f(h, 0), f(h, 3)], color="mutedtext", width=style.CONSTR, dash="dotted")
        a.label(f(h, 0), f"{h:.1f}", pos="above right", size="footnotesize", gap=2)
    a.caption = "the groups run apart"
    g = ph.Frame(b, (0, 200), (0, 0.1), box=(0, 0, 5.0, 3.4))
    g.axes("t", "f", "h", "Hz", xticks=(0, 50, 100, 150, 200), yticks=(0, 0.02, 0.04, 0.06, 0.08, 0.1), over=0.3)
    for D, col in ((3e6, "accent"), (6e6, "ink"), (10e6, "mutedtext")):
        m = G * 3600 / (4 * math.pi * D)            # Hz per hour
        t1 = min(200, 0.1 / m)
        g.curve(lambda t, m=m: m * t, 0, t1, color=col, width=style.VECTOR if col != "accent" else style.CURVE,
                label=f"{D / 1e6:.0f}000\\ \\mathrm{{km}}", at=1.0, pos="right")
    b.caption = "the frequency at the buoy"
