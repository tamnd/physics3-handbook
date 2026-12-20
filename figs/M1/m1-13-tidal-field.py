"""M1, Chapter 13, fig:tidal-field. (a) The pull of the Moon per kilogram at the near side, the centre and the far side
of the Earth (the Moon drawn at 6 Earth radii, not to scale, so that the differences show). (b) The tidal field: the
pull at each point minus the pull at the centre, (GM/d^3)(3 (r.d) d - r), at 16 points on the surface and 8 inside.
The arrows of (b) are drawn about 2 x 10^6 times longer than those of (a) would be for the true distance."""

import math

from phb.figlib import WIDE, figure, style, tint

from _m1_13 import tidal_acc

ALT = ("Left: the Earth and, close by on the right, the Moon. Below the Earth, three arrows point toward the Moon, "
       "one for the side of the Earth nearest the Moon, one for the centre and one for the far side, each starting "
       "under its point; the arrow of the near side is the longest and that of the far side the shortest. Right: "
       "the Earth with small arrows at points round it. On the line toward the Moon the arrows "
       "point outward, away from the centre, on both sides; at the top and the bottom they point inward, half as "
       "long. The pattern stretches the Earth along the line to the Moon and squeezes it across.")

D = 6.0     # the distance of the Moon in Earth radii in panel (a)
K = 1.4     # the length of the arrow of the pull at the centre


@figure("m1-13-tidal-field", size=(WIDE, 2.5), panels=2, ratios=(1.45, 1), share=False, alt=ALT)
def field(a, b):
    a.circle((0, 0), 1.0, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    a.circle((D, 0), 0.27, color="ink", width=style.VECTOR, fill=tint("muted", 0.6))
    a.text((D, -0.55), "Moon")
    for x, name, y in ((-1.0, "F", -1.85), (0.0, "C", -1.55), (1.0, "N", -1.25)):
        L = K * D ** 2 / (D - x) ** 2
        a.point((x, 0.0), r=2.0)
        a.segment((x, 0.0), (x, y), color="muted", width=style.CONSTR, dash="dotted")
        a.arrow((x, y), (x + L, y), color="accent", width=1.2)
        a.label((x, y), name, pos="left", math=False)
    a.text((D - 0.2, 0.75), "not to scale", color="mutedtext")
    a.caption = "the pull of the Moon"
    assert abs(K * D ** 2 / (D - 1) ** 2 - 2.016) < 0.001 and abs(K * D ** 2 / (D + 1) ** 2 - 1.029) < 0.001
    b.circle((0, 0), 1.0, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    s = 0.32
    for r, n in ((1.0, 16), (0.55, 8)):
        for i in range(n):
            ang = 2 * math.pi * i / n
            p = (r * math.cos(ang), r * math.sin(ang))
            t = tidal_acc(p, k=s)
            b.arrow(p, (p[0] + t[0], p[1] + t[1]), color="accent", width=1.0)
    b.point((0, 0), r=2.0)
    b.arrow((1.35, -1.12), (1.95, -1.12), color="ink", width=style.CTRL)
    b.text((1.65, -1.47), "to the Moon")
    b.caption = "the tidal field"
