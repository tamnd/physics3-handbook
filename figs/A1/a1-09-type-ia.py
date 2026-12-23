"""A1, Chapter 9, fig:die-type-ia. How a white dwarf in a binary becomes a supernova of type Ia, in three panels,
not to scale: (a) the white dwarf pulls gas off a swollen companion through an accretion disk and grows; (b) near
the Chandrasekhar limit carbon ignites at its centre and a burning front runs out through the star; (c) the star is
blown apart with no remnant left.

The limit is 1.44 solar masses for carbon and oxygen (chandrasekhar1935, carroll2007, as in @sec:die-white-dwarfs).
The sketch follows the picture of a white dwarf fed by a companion; a white dwarf can also reach the explosion by
merging with another white dwarf (maoz2014), which the figure does not show. The companion is drawn much smaller
than a real red giant and the white dwarf much larger than the Earth-sized ball it is.
"""

import math

from phb.figlib import WIDE, figure, style

from _a1_09 import not_to_scale

ALT = ("Three sketches, not to scale, of a white dwarf in a binary. (a) A large grey companion star on the left "
       "loses gas in a stream to a flat accretion disk around a small white dwarf on the right; the white dwarf grows. "
       "(b) Near 1.44 solar masses carbon ignites at the centre of the white dwarf, a red spot inside a dashed red "
       "front. (c) Red arrows burst outward in all directions: the whole star blows apart and nothing is left.")


def ring(cx: float, cy: float, rx: float, ry: float, n: int = 144):
    return [(cx + rx * math.cos(2 * math.pi * k / n), cy + ry * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]


@figure("a1-09-type-ia", size=(WIDE, 2.0), panels=3, ratios=(1.8, 1.0, 1.0), share=False,
        alt=ALT)
def type_ia(a, b, c):
    a.view(-2.3, 2.0, -1.6, 1.5)
    b.view(-1.6, 1.6, -1.75, 1.25)
    c.view(-1.6, 1.6, -1.75, 1.25)
    # (a) the companion fills its Roche lobe: a pointed side toward the white dwarf
    comp = []
    for k in range(145):
        t = 2 * math.pi * k / 144
        r = 0.95 * (1 + 0.18 * max(0.0, math.cos(t)) ** 6)
        comp.append((-1.25 + r * math.cos(t), r * math.sin(t)))
    a.polygon(comp, fill="muted!35", color="ink", width=style.CTRL)
    a.text((-1.25, -1.0), "companion", pos="below", gap=1)
    wd = (1.05, 0.0)
    tip, edge = -1.25 + 0.95 * 1.18, wd[0] - 0.40
    a.path([(tip + t * (edge - tip), -0.3 * math.sin(math.pi * t)) for t in (k / 30 for k in range(31))],
           color="accent", width=1.4 * style.CURVE)
    a.polygon(ring(wd[0], wd[1], 0.42, 0.13), fill="accent!25", color="accent", width=style.CTRL)
    a.polygon(ring(wd[0], wd[1], 0.09, 0.09), fill="white", color="ink", width=style.CTRL)
    a.text((-0.12, -0.3), "gas", pos="below", gap=1, color="accent")
    a.text((wd[0], 0.12), "white dwarf", pos="above", gap=3)
    a.text((wd[0] + 0.2, -0.42), "accretion disk", pos="below", gap=1, color="accent")
    not_to_scale(a, (-1.25, 1.0), pos="above")
    a.caption = "taking gas"
    # (b) carbon ignites at the centre and a burning front runs out
    b.polygon(ring(0, 0, 0.7, 0.7), fill="white", color="ink", width=style.CTRL)
    b.path(ring(0, 0, 0.4, 0.4), color="accent", width=style.CURVE, dash="dashed")
    b.polygon(ring(0, 0, 0.13, 0.13), fill="accent!70", color="accent", width=style.CTRL)
    b.text((0, -1.05), r"near $1.44\,M_\odot$", pos="center")
    b.text((0, -1.5), "carbon ignites", pos="center")
    b.caption = "ignition"
    # (c) the star blows apart and leaves nothing
    for k in range(12):
        t = 2 * math.pi * k / 12 + math.pi / 12
        c.path([(0.25 * math.cos(t), 0.25 * math.sin(t)), (1.05 * math.cos(t), 1.05 * math.sin(t))], color="accent",
               width=style.CURVE, arrow="->")
    c.text((0, -1.5), "nothing is left", pos="center")
    c.caption = "explosion"
