"""B1, Chapter 2, fig:jmp-exr-power-limit, for exr:jmp-power-limit. A squat jump from rest with a constant force over
the push distance d. The peak power per kilogram of body, at take-off, is g (1 + h/d) sqrt(2 g h); it is drawn
against the height h for d = 0.30 m and 0.45 m. The level line is the limit of 60 W/kg of body: 300 W per kilogram
of muscle with phi = 0.20. The asserts check the two heights at the limit that the solution prints."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

G, LIMIT = 9.81, 0.20 * 300.0


def peak(h, d):
    return G * (1 + h / d) * math.sqrt(2 * G * h)


def height(d):
    lo, hi = 0.0, 2.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if peak(mid, d) < LIMIT else (lo, mid)
    return lo


H30, H45 = height(0.30), height(0.45)
assert abs(H30 - 0.376) < 5e-4 and abs(H45 - 0.463) < 5e-4
assert abs(1 + H45 / 0.45 - 2.03) < 5e-3 and abs(1 + H30 / 0.30 - 2.25) < 5e-3

ALT = ("A graph of the peak power per kilogram of body, in watts per kilogram, from 0 to 100, against the height h "
       "in metres, from 0 to 0.7. Two curves rise from 0: the upper one for d equal to 0.30 metres and the lower one "
       "for d equal to 0.45 metres. A dashed level line at 60 watts per kilogram meets the upper curve at a dot near "
       "h equal to 0.38 metres and the lower curve at a dot near h equal to 0.46 metres.")


@figure("b1-02-exr-power-limit", size=(3.8, 2.2), aspect="auto", alt=ALT)
def power_limit(c):
    ph.plot_frame(c, 0, 0.7, 0, 100, x="h", xunit="m", y="P_\\mathrm{peak}/m", yunit="W/kg",
                  xticks=[0, 0.2, 0.4, 0.6], yticks=[0, 20, 40, 60, 80, 100])
    c.segment((0, LIMIT), (0.7, LIMIT), color="muted", dash="dashed")
    for d, col, h0, at, pos in ((0.30, "series1", H30, (0.42, 85), "left"),
                                (0.45, "series2", H45, (0.50, 40), "right")):
        hs = [0.7 * k / 200 for k in range(201)]
        c.curve([(h, peak(h, d)) for h in hs if peak(h, d) <= 100], color=col)
        c.point((h0, LIMIT), color=col, r=2.2)
        c.label(at, rf"d = {d:.2f}\ \mathrm{{m}}", pos=pos, color=col)
