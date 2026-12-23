"""A1, Chapter 3, fig:kep-scales. The Solar System to scale, in four panels, each about 30 to 100 times larger than the
one before: (a) the rocky planets and the asteroid belt, (b) the giant planets, the Kuiper belt and Pluto, (c) the
orbit of 90377 Sedna, (d) the Oort cloud. Each panel marks the window of the one before as a small square.

The orbits of the planets are circles of radius a (the mean elements of J2000 in the helper _a1_03). Pluto and Sedna
have the ellipses of their osculating elements in the JPL Small-Body Database (Pluto: a = 39.6 au, e = 0.252;
Sedna: a = 544 au, e = 0.86, q = 76.2 au, read on 22 December 2026). All orbits are drawn flat in one plane, with
their sizes and shapes to scale; their turn in that plane is not that of the sky. The asteroid belt is drawn from
2.1 to 3.3 au (fig:kep-kirkwood), the Kuiper belt from 30 to 50 au, and the Oort cloud from 2000 to 100 000 au,
edges that are known only roughly. Proxima Centauri is 268 000 au away (1.30 pc).
"""

import math

import numpy as np

import _a1_03 as p3
from phb.figlib import FULL, figure, tint
from phb.figlib import physics as ph

PLUTO = (39.6, 0.252)
SEDNA = (544.0, 0.86)
# the numbers of the caption and the text
assert abs(PLUTO[0] * (1 - PLUTO[1]) - 29.6) < 0.05 and PLUTO[0] * (1 - PLUTO[1]) < p3.A["Neptune"]
assert abs(SEDNA[0] * (1 - SEDNA[1]) - 76.2) < 0.1 and abs(SEDNA[0] * (1 + SEDNA[1]) - 1012) < 1
assert abs(1.30 * 206265 - 268000) < 500

ALT = ("The Solar System to scale in four panels, each one marked with a small square in the next. (a) The Sun with the "
       "circular orbits of Mercury, Venus, the Earth and Mars, and the asteroid belt as a shaded ring from 2.0 to 3.3 "
       "astronomical units; scale bar 1 au. (b) The orbits of Jupiter, Saturn, Uranus and Neptune, the Kuiper belt "
       "as a shaded ring from 30 to 50 au, and the dashed oval orbit of Pluto, which comes inside the orbit of "
       "Neptune; scale bar 10 au. (c) The long, thin orbit of the dwarf planet Sedna, from 76 to about 1000 au, "
       "beside the small ring of the Kuiper belt; scale bar 100 au. (d) The Oort cloud as a shaded ball from 2000 "
       "to 100 000 au, with an arrow to Proxima Centauri at 268 000 au; scale bar 10 000 au.")


def ring(c, r0, r1, color="muted", k=0.75):
    """A shaded ring between the radii r0 and r1 about the Sun."""
    a = np.linspace(0, 2 * math.pi, 181)
    outer = [(r1 * math.cos(t), r1 * math.sin(t)) for t in a]
    inner = [(r0 * math.cos(t), r0 * math.sin(t)) for t in a[::-1]]
    c.path(outer + inner, color=None, fill=tint(color, k), closed=True, layer=0)


def scale_bar(c, x, y, length, words):
    c.segment((x, y), (x + length, y), color="ink", width=1.0)
    for xx in (x, x + length):
        c.segment((xx, y - 0.04 * length), (xx, y + 0.04 * length), color="ink", width=0.8)
    c.text((x + length / 2, y), words, pos="below", gap=2)


def window(c, w, h, name):
    """The window of the panel before, as a small square about the Sun."""
    c.path([(-w, -h), (w, -h), (w, h), (-w, h)], closed=True, color="muted", width=0.5)
    if name:
        c.text((w, h), name, pos="above right", gap=1, color="mutedtext")


def sun(c, r):
    c.circle((0, 0), r, color="accent", width=0.6, fill="accent")


def orbits(c, names, where, r=0.07, s=1.0):
    for n in names:
        a = p3.A[n]
        c.circle((0, 0), a, color="ink", width=0.6)
        t = math.radians(where[n][0])
        p = (a * math.cos(t), a * math.sin(t))
        c.circle(p, r * s, color="ink", width=0.5, fill="ink")
        if where[n][1]:
            c.text(p, n, pos=where[n][1], gap=2, halo=True)


W = [(3.9, 2.6), (60, 40), (1150, 740), (175000, 112000)]


def inner(c):
    ring(c, 2.0, 3.3)
    sun(c, 0.09)
    orbits(c, ["Mercury", "Venus", "Earth", "Mars"],
           {"Mercury": (90, "above"), "Venus": (215, "left"), "Earth": (330, "below right"),
            "Mars": (40, "above right")}, r=0.055)
    c.text((0, -2.62), "asteroid belt", pos="center", halo=True)
    scale_bar(c, -3.7, 2.25, 1.0, "1 au")
    c.view(-W[0][0], W[0][0], -W[0][1], W[0][1])
    c.caption = "the rocky planets"


def outer(c):
    ring(c, 30, 50)
    sun(c, 0.9)
    orbits(c, ["Jupiter", "Saturn", "Uranus", "Neptune"],
           {"Jupiter": (-45, None), "Saturn": (90, "above"), "Uranus": (145, "above left"),
            "Neptune": (-60, "below right")}, r=0.9)
    j = (p3.A["Jupiter"] * math.cos(math.radians(-45)), p3.A["Jupiter"] * math.sin(math.radians(-45)))
    c.segment(j, (11, -15), color="muted", width=0.4)
    c.text((11, -15), "Jupiter", pos="below", gap=1, halo=True)
    a, e = PLUTO
    ph.ellipse(c, (-a * e, 0), a, a * math.sqrt(1 - e * e), 0, color="accent", width=0.8, dash="dashed")
    c.text((-a * (1 + e), 0), "Pluto", pos="left", gap=2, color="accent", halo=True)
    c.text((0, 40), "Kuiper belt", pos="center", halo=True)
    window(c, *W[0], "")
    scale_bar(c, -58, -34, 10, "10 au")
    c.view(-W[1][0], W[1][0], -W[1][1], W[1][1])
    c.caption = "the giants and the Kuiper belt"


def sedna(c):
    ring(c, 30, 50)
    sun(c, 12)
    a, e = SEDNA
    ph.ellipse(c, (-a * e, 0), a, a * math.sqrt(1 - e * e), 0, color="accent", width=0.9)
    c.text((-a * e, a * math.sqrt(1 - e * e)), "Sedna", pos="above", gap=2, color="accent", halo=True)
    c.text((60, -60), "Kuiper belt", pos="below right", gap=2, halo=True)
    window(c, *W[1], "(b)")
    scale_bar(c, 250, -430, 100, "100 au")
    c.view(-1100, 650, -580, 580)
    c.caption = "the orbit of Sedna"


def oort(c):
    ring(c, 2000, 100000, color="accent", k=0.85)
    sun(c, 1500)
    c.text((-10000, -75000), "Oort cloud", pos="center", halo=True)
    window(c, *W[2], "(c)")
    c.arrow((108000, -20000), (170000, -20000), color="ink", width=0.8)
    c.text((108000, -20000), "to Proxima Centauri,", pos="below right", gap=3)
    c.text((108000, -20000), "268 000 au", pos="below right", gap=15)
    scale_bar(c, -160000, -100000, 10000, "10 000 au")
    c.view(-W[3][0], W[3][0], -W[3][1], W[3][1])
    c.caption = "the Oort cloud"


@figure("a1-03-scales", size=(FULL, 3.5), panels=4, cols=2, share=False, aspect="equal", alt=ALT)
def scales(a, b, c, d):
    inner(a)
    outer(b)
    sedna(c)
    oort(d)
