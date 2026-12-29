"""E4, Chapter 2, fig:mpl-tide. The tidal field of the Moon across the Earth, seen from above the pole.

Units of the radius of the Earth, R = 6371 km. The Moon, GM' = 4.903e12 m^3/s^2 at d = 3.844e8 m, pulls the centre
with GM'/d^2 = 3.32e-5 m/s^2; its tidal field at the surface is 2GM'R/d^3 = 1.10e-6 m/s^2 along the line to the Moon
and GM'R/d^3 = 0.55e-6 m/s^2 across it, a thirtieth of the uniform pull.
(a) The pull of the Moon, GM'/s^2 toward the Moon, at twelve points of the surface 30 degrees apart and at the
centre (grey arrows, 0.5 units long at the centre). At the true distance, 60.3 R, the pull changes by 3 % across the
Earth, too little to see, so the Moon (radius 0.27 R) is drawn at 4 R: there the pull on the near side is
(5/3)^2 = 2.8 times that on the far side.
(b) The tidal field, the pull less the pull at the centre, to its leading order: GM'R/d^3 (2 cos(phi), -sin(phi)) at
the angle phi from the line to the Moon, the field of the quadrupole term (for the true Moon the next term is 1/40
of it). The arrows are 0.55 units long on the line and 0.275 across it. The ocean (accent) is an ellipse of half axes
1.3 and 0.93 R, stretched far too much; the Earth turns counterclockwise under it, seen from above the north pole.
Asserted: the uniform pull, the tidal field and the ratio 1/30, the near/far ratio of (a), and that the tidal field
points out on the line (phi = 0, 180) and in across it (phi = 90, 270).
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

GM, DM, RE = 4.903e12, 3.844e8, 6.371e6
G0 = GM / DM ** 2
TID = 2 * GM * RE / DM ** 3
assert abs(G0 - 3.32e-5) < 0.005e-5 and abs(TID - 1.10e-6) < 0.005e-6 and round(G0 / TID) == 30
XM, RM = 4.0, 0.27
assert abs(((XM + 1) / (XM - 1)) ** 2 - 2.78) < 0.01
K = 0.5 * XM ** 2
PHIS = np.radians(np.arange(0, 360, 30))


def tidal(phi):
    return 0.275 * np.array([2 * math.cos(phi), -math.sin(phi)])


for phi, sign in ((0, 1), (math.pi, 1), (math.pi / 2, -1), (3 * math.pi / 2, -1)):
    t, n = tidal(phi), np.array([math.cos(phi), math.sin(phi)])
    assert sign * (t @ n) > 0

ALT = ("Two views of the Earth from above the north pole, as a grey disc. (a) A small Moon sits to the right. Grey "
       "arrows at points round the edge of the Earth and at its centre all point toward the Moon; the arrows on "
       "the side near the Moon are longer than those on the far side. (b) Arrows at the same points, with the "
       "pull at the centre taken away: on the line to the Moon they point out, away from the centre, on both the "
       "near and the far side; across that line they point in, and they are half as long. An accent ellipse, the "
       "ocean, is stretched along the line to the Moon into two bulges. A curved arrow shows the Earth turning "
       "under them, and an arrow at the right points to the Moon.")


def earth(c):
    c.circle((0, 0), 1.0, color="ink", width=style.VECTOR, fill=tint("muted", 0.82))


@figure("e4-02-tide", size=(FULL, 1.9), panels=2, ratios=(5.9, 4.6), alt=ALT)
def tide(a, b):
    a.view(-1.5, 4.4, -1.45, 1.45)
    b.view(-1.95, 2.65, -1.45, 1.45)
    # (a) the pull
    earth(a)
    a.circle((XM, 0), RM, color="ink", width=style.VECTOR, fill=tint("muted", 0.55))
    for p in [np.zeros(2)] + [np.array([math.cos(f), math.sin(f)]) for f in PHIS]:
        s = np.array([XM, 0.0]) - p
        d = np.linalg.norm(s)
        a.arrow(p, p + s / d * K / d ** 2, color="muted", width=style.VECTOR)
    a.text((XM, -RM), "Moon", pos="below", size="footnotesize")
    a.text((0, -1.0), "Earth", pos="below", size="footnotesize")
    a.caption = "the pull of the Moon"

    # (b) the tidal field
    t = np.linspace(0, 2 * math.pi, 181)
    ocean = np.stack([1.3 * np.cos(t), 0.93 * np.sin(t)], axis=1)
    b.polygon(ocean, fill=tint("accent", 0.82), color=None, layer=0)
    earth(b)
    b.path(ocean, color="accent", width=style.CURVE, closed=True)
    for f in PHIS:
        p = np.array([math.cos(f), math.sin(f)])
        b.arrow(p, p + tidal(f), color="ink", width=style.VECTOR)
    b.arc((0, 0), 0.45, 200, 340, color="ink", width=style.VECTOR, arrow="->")
    b.arrow((1.95, 0.0), (2.55, 0.0), color="muted", width=style.VECTOR)
    b.text((2.25, 0.0), "to the Moon", pos="above", size="footnotesize")
    b.caption = "the tidal field"
