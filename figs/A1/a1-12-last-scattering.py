"""A1, Chapter 12, fig:bbg-last-scattering. A sketch of the surface of last scattering: a sphere around us, drawn as
a circle, from which the light of the cosmic microwave background comes to us from every direction. Outside it the
gas was hot and ionized, and the light went from electron to electron as in a fog (a zigzag path); from the surface
on it went straight to us. The light left the surface at z = 1090, about 370 000 years after the Big Bang
(planck2020; the model of _a1_12.py gives 372 000 yr at z = 1090), and the surface is now 45 billion light-years
away (the distance today, computed below from the same model: 45.2 Gly, 13.9 Gpc). The width of the fog is not to
scale.

Numbers checked below: the distance today to z = 1090 is 45.2 Gly (13.9 Gpc), and the time of z = 1090 is 372 000
years.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint

import _a1_12 as s

Z_LS = 1090
CHI = s.comoving(1 / (1 + Z_LS))
assert abs(CHI / s.LY / 1e9 - 45.2) < 0.15 and abs(CHI / s.MPC / 1e3 - 13.9) < 0.1, CHI / s.LY / 1e9
T_LS = float(s.age(1 / (1 + Z_LS))) / s.YEAR
assert abs(T_LS - 372000) < 5000, T_LS

O = np.array([2.8, 0.0])
R, R2 = 2.1, 2.75
DIRS = [5, 50, 95, 140, 185, 225, 320]

ALT = ("A sketch. A dot in the middle is us. Around it a large circle is the surface of last scattering, the place "
       "where the light of the cosmic microwave background last met matter, at a redshift of 1090, 370 000 years "
       "after the Big Bang. Arrows run straight from points all around the circle to us. Outside the circle a "
       "shaded ring dotted with electrons is the hot, ionized gas, opaque like a fog; in it a zigzag path shows "
       "light bouncing from electron to electron until it reaches the circle and then goes straight to us. The "
       "circle is now 45 billion light-years from us. The width of the ring is not to "
       "scale.")


def on(r: float, deg: float) -> np.ndarray:
    a = math.radians(deg)
    return O + r * np.array([math.cos(a), math.sin(a)])


@figure("a1-12-last-scattering", size=(WIDE + 0.45, 2.71), alt=ALT)
def last_scattering(c):
    t = np.linspace(0, 2 * math.pi, 181)
    outer = [O + R2 * np.array([math.cos(a), math.sin(a)]) for a in t]
    inner = [O + R * np.array([math.cos(a), math.sin(a)]) for a in t[::-1]]
    c.path(outer + inner, color=None, closed=True, fill=tint("muted", 0.8), layer=0)
    rng = np.random.default_rng(3)
    for _ in range(150):
        r, a = math.sqrt(rng.uniform(R ** 2 * 1.02, R2 ** 2 * 0.98)), rng.uniform(0, 360)
        c.point(on(r, a), color="muted", r=0.55)
    c.circle(O, R, color="accent", width=style.CURVE)
    c.circle(O, R2, color="muted", width=style.CONSTR)
    for d in DIRS:
        c.arrow(on(R - 0.05, d), on(0.28, d), color="ink", width=style.VECTOR)
    zz = [on(R2 - 0.05, 8), on(2.55, 352), on(2.42, 12), on(2.3, 357), on(R, 5)]
    c.path(zz, color="ink", width=style.CTRL)
    c.point(O, color="ink", r=2.4)
    c.text(O + (0.0, -0.55), "us", pos="below", size="footnotesize")
    q = on(R, 35)
    c.segment(q, (6.0, 2.2), color="muted", width=style.CONSTR)
    c.text((6.1, 2.2), "surface of last scattering", pos="right", size="footnotesize")
    c.label((6.1, 1.75), r"z=1090", pos="right", size="footnotesize")
    c.text((6.1, 1.35), "370 000 years", pos="right", size="footnotesize")
    c.text((6.1, 0.95), "after the Big Bang", pos="right", size="footnotesize")
    c.text((6.1, 0.4), "now 45 billion", pos="right", size="footnotesize")
    c.text((6.1, 0.0), "light-years from us", pos="right", size="footnotesize")
    g = on(2.45, -35)
    c.segment(g, (6.0, -1.5), color="muted", width=style.CONSTR)
    c.text((6.1, -1.5), "hot ionized gas:", pos="right", size="footnotesize")
    c.text((6.1, -1.9), "a fog", pos="right", size="footnotesize")
    c.text((6.1, -2.55), "not to scale", pos="right", color="muted", size="footnotesize")
