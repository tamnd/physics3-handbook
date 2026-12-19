"""E1, Chapter 9, fig:mmt-exr-orientation (exr:mmt-orientation). A sphere of directions with the field B along the
vertical axis. The band between the polar angles theta and theta + d theta is tinted; its radius is sin(theta) times
the radius of the sphere and its width is d theta, so its area is 2 pi sin(theta) d theta for a unit sphere, a
fraction (1/2) sin(theta) d theta of the whole (assert: these fractions add up to 1). The band is drawn wide so that
it can be seen."""

import math

import numpy as np

from phb.figlib import MAIN, figure, style, tint

TH, DTH = math.radians(50), math.radians(12)
_t = np.linspace(0, math.pi, 20001)
assert abs(float(np.sum(0.5 * np.sin(_t)) * (_t[1] - _t[0])) - 1) < 1e-6

ALT = ("A circle that stands for a sphere, with the field B along the vertical axis. A tinted band runs round the "
       "sphere between two horizontal ellipses at the polar angles theta and theta plus d theta. A radius from "
       "the centre to the band makes the angle theta with the axis.")

K = 0.3  # the ratio of the axes of the ellipse of a circle of latitude seen a little from above


def lat(th, a0=0.0, a1=2 * math.pi):
    t = np.linspace(a0, a1, 120)
    return [(math.sin(th) * math.cos(x), math.cos(th) + K * math.sin(th) * math.sin(x)) for x in t]


@figure("e1-09-exr-orientation", size=(MAIN, 2.3), alt=ALT)
def orientation(c):
    c.view(-1.5, 1.5, -1.25, 1.55)
    t = np.linspace(0, 2 * math.pi, 200)
    c.path([(math.cos(x), math.sin(x)) for x in t], color="ink", width=style.CTRL)
    # the band: front halves of the two circles of latitude, joined at their ends
    a, b = lat(TH, math.pi, 2 * math.pi), lat(TH + DTH, math.pi, 2 * math.pi)
    c.polygon(a + b[::-1], fill=tint("accent", 0.6), color="accent", width=style.GRID)
    for th in (TH, TH + DTH):
        c.path(lat(th, 0, math.pi), color="accent", width=style.GRID, dash="dashed")
    c.arrow((0, -1.15), (0, 1.45), color="ink", width=style.VECTOR)
    c.label((0, 1.45), r"\mathbf{B}", pos="right")
    p = (math.sin(TH), math.cos(TH))
    c.segment((0, 0), p, color="ink", width=style.CTRL)
    c.arc((0, 0), 0.35, 90 - math.degrees(TH), 90, color="ink", width=style.GRID)
    c.label((0.35 * math.sin(TH / 2), 0.35 * math.cos(TH / 2)), r"\theta", pos="above right")
    c.label((math.sin(TH + DTH / 2), math.cos(TH + DTH / 2)), r"\mathrm{d}\theta", pos="right", gap=4)
