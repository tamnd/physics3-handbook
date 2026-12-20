"""M1, Chapter 12, fig:seasons. The misconception mis:seasons-distance, wrong and right.

(a) The idea: a long ellipse (drawn with e = 0.6) with summer at the near end and winter at the far end. (b) The orbit
of the Earth to scale, e = 0.0167 and a = 1 au, with the perihelion in early January at a(1 - e) = 0.983 au and the
aphelion in early July at a(1 + e) = 1.017 au. The Sun is 0.0167 au from the centre, too little to see at this size.
(c) The cause of the seasons, not to scale: the axis of the Earth keeps its direction in space, tilted by 23.4
degrees from the normal to the plane of the orbit. In January the north end leans away from the Sun (northern
winter) although the Earth is nearest; in July it leans toward the Sun (northern summer). The program checks the
numbers of the text: the distance changes by 3.4 percent and the sunlight, as 1/r^2, by about 7 percent.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style, tint

E = 0.0167
RP, RA = 1 - E, 1 + E
assert round(RP, 3) == 0.983 and round(RA, 3) == 1.017
assert abs(RA / RP - 1 - 0.034) < 0.0005                 # 3.4 percent of the least distance
assert abs((RA / RP) ** 2 - 1 - 0.07) < 0.002           # the sunlight changes by about 7 percent
TILT = 23.4


def ellipse(a, e, cx=0.0, n=241):
    t = np.linspace(0, 2 * math.pi, n)
    return np.column_stack([cx + a * np.cos(t), a * math.sqrt(1 - e * e) * np.sin(t)])


ALT = ("Three panels. Left: a long ellipse in grey with the Sun near its right end; the near point is marked summer "
       "and the far point winter. Middle: the orbit of the Earth to scale, a coloured curve that looks like a "
       "circle, with the Sun almost at its centre; the January point is 0.983 au from the Sun and the July point "
       "1.017 au. Right: the Earth in January and in July on either side of the Sun, not to scale. Its axis leans "
       "by 23.4 degrees the same way in both places: away from the Sun in January and toward it in July.")


@figure("m1-12-seasons", size=(FULL, 2.2), panels=3, share=False, alt=ALT)
def seasons(pa, pb, pc):
    # (a) the idea
    e = 0.6
    pa.view(-1.15, 1.25, -1.0, 1.0)
    pa.path(ellipse(1.0, e), color="muted", width=style.CURVE, closed=True)
    pa.point((e, 0), "S", pos="above", r=2.6)
    pa.point((1.0, 0), r=2.0)
    pa.point((-1.0, 0), r=2.0)
    pa.text((0.95, -0.1), "summer", pos="below left")
    pa.text((-0.95, -0.1), "winter", pos="below right")
    pa.caption = "the idea"

    # (b) to scale, perihelion on the left
    pb.view(-1.15, 1.15, -1.15, 1.15)
    pb.path(ellipse(1.0, E), color="accent", width=style.CURVE, closed=True)
    s = (-E, 0.0)
    pb.point(s, "S", pos="above", r=2.6)
    pb.point((-1.0, 0), r=2.0)
    pb.point((1.0, 0), r=2.0)
    pb.arrow(s, (-1.0, 0), both=True, color="muted", width=style.CONSTR)
    pb.arrow(s, (1.0, 0), both=True, color="muted", width=style.CONSTR)
    pb.label((-0.5, 0), r"0.983\ \mathrm{au}", pos="below", size="small")
    pb.label((0.5, 0), r"1.017\ \mathrm{au}", pos="below", size="small")
    pb.text((-0.88, 0.42), "January", pos="right")
    pb.text((0.9, -0.42), "July", pos="left")
    pb.caption = "to scale"

    # (c) the tilt of the axis, not to scale
    pc.view(-1.35, 1.35, -1.0, 1.0)
    pc.path(ellipse(1.0, math.sqrt(1 - 0.28 ** 2)), color="muted", width=style.CONSTR, dash="dashed", closed=True)
    pc.circle((0, 0), 0.14, color="ink", width=style.CTRL, fill=tint("muted", 0.7))
    pc.label((0, 0.14), "S", pos="above")
    u = np.array([-math.sin(math.radians(TILT)), math.cos(math.radians(TILT))])
    r = 0.22
    for x, name in ((-1.0, "January"), (1.0, "July")):
        c = np.array([x, 0.0])
        side = -1 if x < 0 else 1                       # the night side faces away from the Sun
        t = np.linspace(-math.pi / 2, math.pi / 2, 40)
        night = np.column_stack([c[0] + side * r * np.cos(t), r * np.sin(t)])
        pc.region(night, color="muted", k=0.5)
        pc.circle(c, r, color="ink", width=style.CTRL, fill=None)
        pc.segment(c - 1.6 * r * u, c + 1.6 * r * u, color="ink", width=style.VECTOR)
        pc.label(c + 1.6 * r * u, "N", pos="left")
        pc.text(c - (0, r + 0.08), name, pos="below")
    c = np.array([1.0, 0.0])
    pc.segment(c, c + (0, 2.4 * r), color="muted", width=style.CONSTR, dash="dotted")
    pc.angle(c, c + (0, 1), c + u, r"23.4^\circ", r=24)
    pc.caption = "the tilt"
