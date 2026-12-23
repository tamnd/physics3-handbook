"""A1, Chapter 8, fig:hrd-to-scale. Three stars of the diagram drawn to scale against things we know, each panel with
its own scale bar: (a) the white dwarf Sirius B beside the Earth, (b) Sirius A beside the Sun, (c) Betelgeuse with
the Sun at its centre and the orbits of the Earth, Mars and Jupiter.

Radii: Sirius A 1.7144 and Sirius B 0.008098 solar radii (Bond et al. 2017), Betelgeuse 764 solar radii (Joyce et
al. 2020), the nominal solar radius 695 700 km, the mean radius of the Earth 6371 km. The orbits are circles of the
mean semi-major axes of _a1_03 (Earth 1.000, Mars 1.524, Jupiter 5.203 au).

The program checks the numbers of the text: Sirius B is 5630 km in radius, 0.88 of the Earth; Betelgeuse reaches
3.55 au, past the orbit of Mars and inside that of Jupiter.
"""

import math

import _a1_03 as p3
from phb.figlib import FULL, figure, tint

import _a1_08 as t

KM = 1000.0
R_B = t.SIRIUS_B["r"] * t.R_SUN / KM      # km
R_E = t.R_EARTH / KM                      # km
R_BET = t.BETELGEUSE["r_joyce"] * t.R_SUN / t.AU   # au
assert abs(R_B - 5634) < 5 and abs(R_B / R_E - 0.884) < 0.002
assert abs(R_BET - 3.553) < 0.005 and p3.A["Mars"] < R_BET < p3.A["Jupiter"]

ALT = ("Three panels of stars to scale. (a) The white dwarf Sirius B, a pale disk, beside the blue Earth: the two are "
       "nearly the same size, Sirius B a little smaller; scale bar 5000 kilometres. (b) The Sun, an orange disk, beside "
       "Sirius A, a pale disk 1.7 times wider; scale bar one solar radius, 695 700 kilometres. (c) Betelgeuse as a "
       "large pale orange disk with the Sun as a dot at its centre: the circular orbits of the Earth and Mars lie inside the "
       "disk, and the orbit of Jupiter lies outside it; scale bar 1 astronomical unit.")


def bar(c, x, y, length, words, h, math_label=False):
    c.segment((x, y), (x + length, y), color="ink", width=1.0)
    for xx in (x, x + length):
        c.segment((xx, y - h), (xx, y + h), color="ink", width=0.8)
    (c.label if math_label else c.text)((x + length / 2, y), words, pos="below", gap=2)


def dwarf(c):
    c.circle((-8.5, 0.5), R_E / KM, color="ink", width=0.6, fill=tint("series1", 0.45))
    c.circle((8.5, 0.5), R_B / KM, color="ink", width=0.6, fill=tint("muted", 0.88))
    c.text((-8.5, 0.5 - R_E / KM), "Earth", pos="below", gap=2)
    c.text((8.5, 0.5 - R_B / KM), "Sirius B", pos="below", gap=2)
    bar(c, -2.5, 9.3, 5.0, "5000 km", 0.25)
    c.view(-15, 15, -10, 10)
    c.caption = "a white dwarf and the Earth"


def sirius(c):
    sun = (-1.75, 0.25)
    a = (1.55, 0.25)
    c.circle(sun, 1.0, color="ink", width=0.6, fill="series2")
    c.circle(a, t.SIRIUS_A["r"], color="ink", width=0.6, fill=tint("muted", 0.88))
    c.text((sun[0], sun[1] - 1.0), "Sun", pos="below", gap=2)
    c.text((a[0], a[1] - t.SIRIUS_A["r"]), "Sirius A", pos="below", gap=2)
    bar(c, -3.3, 2.0, 1.0, r"1\,R_\odot", 0.06, math_label=True)
    c.view(-3.6, 3.6, -2.4, 2.4)
    c.caption = "the Sun and Sirius A"


def betelgeuse(c):
    c.circle((0, 0), R_BET, color="ink", width=0.6, fill=tint("series2", 0.6))
    for name in ("Earth", "Mars", "Jupiter"):
        c.circle((0, 0), p3.A[name], color="ink", width=0.6)
    c.circle((0, 0), 0.14, color=None, fill="ink")
    for name, r, where, at in (("Sun", 0.0, 0, (-6.6, 1.6)), ("Earth", 1.0, 200, (-6.6, -0.6)),
                               ("Mars", p3.A["Mars"], 225, (-6.6, -2.8))):
        w = math.radians(where)
        c.segment((r * math.cos(w), r * math.sin(w)), at, color="ink", width=0.4)
        c.text(at, name, pos="left", gap=1.5)
    w = math.radians(-35)
    c.text((p3.A["Jupiter"] * math.cos(w), p3.A["Jupiter"] * math.sin(w)), "Jupiter", pos="below right", gap=1)
    c.segment((0, R_BET), (0, 5.6), color="ink", width=0.4)
    c.text((0, 5.6), "Betelgeuse", pos="above", gap=1.5, halo=True)
    bar(c, -9.6, -5.6, 1.0, "1 au", 0.12)
    c.view(-10.5, 10.5, -7.0, 7.0)
    c.caption = "Betelgeuse and the orbits"


@figure("a1-08-to-scale", size=(FULL, 2.3), panels=3, cols=3, share=False, aspect="equal", alt=ALT)
def to_scale(a, b, c):
    dwarf(a)
    sirius(b)
    betelgeuse(c)
