"""S14, Chapter 5, fig:tdm-exr-stairs (exr:tdm-stairs). A ball rolls off the top of a stair at 1.8 m/s,
horizontally, seen from the side (made up). Each step is 18 cm high and 25 cm deep. The steps are numbered 1, 2, 3, 4
down from the top. The path is not drawn: the problem asks for it. (The ball lands on step 2, 1.2 cm from its edge,
STAIR_N and STAIR_X of _s14_05b.)
"""

from _s14_04a import ball
from _s14_02a import open_arrow
from _s14_05b import STAIR_RISE, STAIR_RUN

from phb.figlib import figure, style
from phb.figlib import physics as ph

N = 4
R = 0.035

ALT = ("A side view of a stair of four steps that go down to the right from a top landing. The steps are numbered "
       "1 to 4 from the top. Dimensions mark the height of a step, 18 cm, and the depth of a step, 25 cm. A ball "
       "sits at the right edge of the top landing, with an open arrow above it pointing to the right, marked 1.8 "
       "m/s.")


@figure("s14-05-exr-stairs", size=(3.8, 2.6), alt=ALT)
def exr_stairs(c):
    pts = [(-0.35, 0.0), (0.0, 0.0)]
    for n in range(1, N + 1):
        pts += [((n - 1) * STAIR_RUN, -n * STAIR_RISE), (n * STAIR_RUN, -n * STAIR_RISE)]
    pts += [(N * STAIR_RUN + 0.15, -N * STAIR_RISE), (N * STAIR_RUN + 0.15, -N * STAIR_RISE - 0.06),
            (-0.35, -N * STAIR_RISE - 0.06)]
    c.polygon(pts, fill="muted!25", color="ink", width=1.4)
    for n in range(1, N + 1):
        c.label(((n - 0.5) * STAIR_RUN, -n * STAIR_RISE), f"{n}", pos="above", gap=3)
    ball(c, (-R, R), r=R, fill="accent!60")
    open_arrow(c, (0.02, R + 0.1), (0.3, R + 0.1), color="ink", w=0.018, head=0.07)
    c.label((0.3, R + 0.1), r"1.8\,\mathrm{m/s}", pos="right", gap=3)
    x3, y3 = 2 * STAIR_RUN, -3 * STAIR_RISE
    ph.dimension(c, (x3, y3 + 0.07), (x3 + STAIR_RUN, y3 + 0.07), label=r"25\,\mathrm{cm}", offset=0.0, color="ink")
    x4 = 3 * STAIR_RUN + 0.08
    ph.dimension(c, (x4, y3 - STAIR_RISE), (x4, y3), label=r"18\,\mathrm{cm}", offset=-0.12, color="ink")
