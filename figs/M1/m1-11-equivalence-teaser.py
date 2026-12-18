"""M1, Chapter 11, fig:equivalence-teaser. A hammer of 1.32 kg and a feather of 0.03 kg dropped together where there is
no air, as on the Moon (g = 1.62 m/s^2), drawn every 0.4 s from 1.6 m. The positions are y = h - g t^2 / 2 for both:
the pull grows with the mass in the same proportion as the inertia, so the two bodies stay level."""

from _m1_11 import GM_MOON, R_MOON

from phb.figlib import HALF, figure, style, tint

GM = GM_MOON / R_MOON ** 2
assert abs(GM - 1.62) < 0.01
H = 1.6
TIMES = [0.4 * i for i in range(4)]
YS = [H - 0.5 * GM * t * t for t in TIMES]
assert all(y > 0 for y in YS) and YS[-1] < 0.5

ALT = ("Two columns of strobe images, every 0.4 second, of a hammer and a feather that fall from rest from "
       "1.6 metres where there is no air. At each time the hammer and the feather are at the same height. The gaps "
       "between images grow as the bodies speed up.")


@figure("m1-11-equivalence-teaser", size=(HALF, 2.4), alt=ALT)
def teaser(c):
    c.segment((-0.9, 0), (1.3, 0), color="ink", width=style.VECTOR)
    for i in range(11):
        x = -0.9 + 0.2 * i + 0.1
        c.segment((x, 0), (x - 0.1, -0.1), color="muted", width=style.CONSTR)
    for t, y in zip(TIMES, YS):
        c.polygon([(-0.45, y - 0.04), (-0.15, y - 0.04), (-0.15, y + 0.04), (-0.45, y + 0.04)], fill=tint("muted", 0.5),
                  color="ink", width=style.CTRL)
        c.path([(0.35, y), (0.55, y + 0.04), (0.75, y)], color="accent", width=style.VECTOR)
        c.helper((-0.1, y), (0.3, y))
        c.label((0.8, y), f"{t:.1f}" + r"\ \mathrm{s}", pos="right", size="footnotesize", tick=True)
    c.text((-0.3, H + 0.08), "hammer", pos="above", size="small")
    c.text((0.55, H + 0.08), "feather", pos="above", size="small")
