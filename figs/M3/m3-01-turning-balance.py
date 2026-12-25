"""M3, Chapter 1, fig:cns-turning-balance. The places of rest of the bead on a hoop of radius R = 0.20 m turned at the
rate Omega, from @eq:cns-turning-hoop-motion: theta = 0 for every rate, stable below Omega_c = sqrt(g/R) = 7.00 rad/s
and unstable above it (dashed); and cos theta = g/(R Omega^2) on either side above Omega_c, stable. The top, theta =
180 degrees, is always unstable and is not drawn. The dots mark the rates 5.0 and 10.0 rad/s of ex:cns-turning-hoop."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

import _m3_01 as k

R = 0.20
OC = math.sqrt(k.G / R)
assert abs(OC - 7.00) < 0.005
TB10 = math.degrees(math.acos(k.G / (R * 100)))
assert abs(TB10 - 60.6) < 0.05

ALT = ("A graph of the angle of rest theta, from minus 90 to 90 degrees, against the rate capital omega, from 0 to "
       "14 radians per second. A solid line along theta equals 0 runs from 0 to 7, then goes on dashed. From 7 two "
       "solid curves rise and fall symmetrically, reaching about plus and minus 61 degrees at 10 and about plus and "
       "minus 76 degrees at 14. A dotted vertical line at 7 is marked capital omega c. Dots mark theta equals 0 at "
       "5, and plus and minus 60.6 degrees at 10.")


@figure("m3-01-turning-balance", size=(0.75 * FULL, 2.4), alt=ALT)
def balance(c):
    f = ph.Frame(c, (0, 14), (-90, 90), box=(0, 0, 3.2, 2.0))
    f.axes(r"\Omega", r"\theta", xunit=r"rad/s", yunit=r"^\circ", xticks=[0, 2, 4, 6, 8, 10, 12, 14],
           yticks=[-90, -60, -30, 0, 30, 60, 90], xat=-90)
    f.curve(lambda w: 0.0, 0, OC, color="accent")
    f.curve(lambda w: 0.0, OC, 14, color="accent", dash="dashed")
    for s in (1, -1):
        f.curve(lambda w, s=s: s * math.degrees(math.acos(min(1.0, k.G / (R * w * w)))), OC, 14, color="accent")
    c.segment(f(OC, -90), f(OC, 90), color="muted", width=style.CTRL, dash="dotted")
    c.label(f(OC, 90), r"\Omega_\mathrm{c}", pos="above", gap=2)
    f.point(5.0, 0, color="ink")
    for s in (1, -1):
        f.point(10.0, s * TB10, color="ink")
    c.text(f(10.0, TB10), r"$60.6^\circ$", pos="above left", gap=3)
    c.text(f(3.0, 0), "stable", pos="above", gap=3, color="mutedtext")
    c.text(f(11.5, 0), "unstable", pos="above", gap=3, color="mutedtext")
