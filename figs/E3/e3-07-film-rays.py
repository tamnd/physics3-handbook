"""E3, Chapter 7, fig:ifr-film-rays. The two reflections of a thin film and the phase each one picks up, for three
films; the rays are drawn slanted so that they stay apart (in the text the light falls almost straight down).

Light comes from the upper left at 35 degrees to the normal. Ray 1 reflects at the top face; the rest enters the film
(refracted by Snell's law), reflects at the bottom face and comes out as ray 2, parallel to ray 1. A reflection off a
medium of higher index turns the wave over (180 degrees); one off a lower index leaves it as it is.

(a) A soap film, n = 1.333, in air: ray 1 180 degrees, ray 2 no change.
(b) Oil, n = 1.47, on water, n = 1.333: the same pattern.
(c) MgF2, n = 1.38, on glass, n = 1.52: both 180 degrees.
"""

import math

import numpy as np

from _e3_07 import W, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

T_IN = 35.0                 # degrees, in air
DF = 0.45                   # the drawn thickness of the film
AX = 0.55                   # where the light meets the film
X0, X1 = -0.45, 2.6         # the drawn ends of the film
TOP = 1.19                  # the height the rays reach

PANELS = [(1.333, 1.0, "air", None, False, "muted!40"),
          (1.47, 1.333, "water", "n = 1.333", False, "muted!40"),
          (1.38, 1.52, "glass", "n = 1.52", True, "muted!40")]
# film index, index behind, its name, its index label, whether the second reflection turns the wave over, film fill
for nf, nb, _, _, flip, _ in PANELS:
    assert flip == (nb > nf) and nf > 1.0

ALT = ("Three panels, each a thin film seen edge on, with light coming in from the upper left. Ray 1 reflects at the "
       "top face; the rest crosses the film, reflects at the bottom face and comes back out as ray 2, parallel to ray "
       "1. The film's thickness d is marked. (a) A soap film, n = 1.333, in air: ray 1 is marked 180 degrees, ray 2 "
       "no change. (b) Oil, n = 1.47, on water, n = 1.333: the same, 180 degrees for ray 1 and no change for ray 2. "
       "(c) Magnesium fluoride, n = 1.38, on glass, n = 1.52: both reflections are marked 180 degrees.")


def panel(c, nf, nb, below, below_n, flip, fill):
    sub = {"air": None, "water": "muted!15", "glass": "muted!25"}[below]
    if sub:
        c.path([(X0, -DF), (X1, -DF), (X1, -1.2), (X0, -1.2)], color=None, fill=sub, closed=True)
    c.path([(X0, 0), (X1, 0), (X1, -DF), (X0, -DF)], color=None, fill=fill, closed=True)
    c.segment((X0, 0), (X1, 0), color="ink", width=style.CTRL)
    c.segment((X0, -DF), (X1, -DF), color="ink", width=style.CTRL)
    ti = math.radians(T_IN)
    tt = math.asin(math.sin(ti) / nf)
    a = np.array([AX, 0.0])
    up = np.array([math.sin(ti), math.cos(ti)])
    b = a + (DF * math.tan(tt), -DF)
    cc = a + (2 * DF * math.tan(tt), 0.0)
    ln = TOP / math.cos(ti)
    ray(c, a + ln * np.array([-math.sin(ti), math.cos(ti)]), a, width=style.CURVE, at=0.5)
    ray(c, a, a + ln * up, width=style.VECTOR, at=0.6)
    c.segment(a, b, color="accent", width=style.VECTOR)
    c.segment(b, cc, color="accent", width=style.VECTOR)
    ray(c, cc, cc + ln * up, width=style.VECTOR, at=0.6)
    c.label(a + ln * up, "1", pos="above", gap=2)
    c.label(cc + ln * up, "2", pos="above", gap=2)
    c.label((AX - 0.38, 0.22), r"180^\circ", pos="left", gap=0)
    if flip:
        c.label(b, r"180^\circ", pos="below", gap=4)
    else:
        c.text(b, "no change", pos="below", gap=4)
    ph.dimension(c, (0.0, -DF), (0.0, 0.0), "d")
    c.text((X1 - 0.05, 0.35), "air", pos="left", gap=0)
    c.label((X1 - 0.05, -DF / 2), f"n = {nf}", pos="left", gap=0)
    c.text((X1 - 0.05, -1.0), f"{below}, ${below_n}$" if below_n else below, pos="left", gap=0)


@figure("e3-07-film-rays", size=(W(1.0), 1.9), panels=3, ratios=(1.0, 1.0, 1.0), share=True, alt=ALT)
def film_rays(a, b, c):
    for p, args in zip((a, b, c), PANELS):
        panel(p, *args[:5], args[5])
    a.caption = "a soap film in air"
    b.caption = "oil on water"
    c.caption = r"$\mathrm{MgF_2}$ on glass"
