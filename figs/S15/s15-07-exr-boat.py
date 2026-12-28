"""S15, Chapter 7, fig:mom-exr-boat (exr:mom-boat-jump), the positive direction toward the jetty, to the right. A
student of 60 kg stands in a rowing boat of 120 kg at rest and jumps level toward the jetty at 3.0 m/s. (a) Before
the jump: both at rest. (b) After the jump: the student in the air with an open arrow of velocity, and the boat
with a shorter open arrow to the left, half as long, marked with a question mark (the problem asks for it).
"""

from _s15_03a import open_arrow
from _s15_06a import positive
from _s15_07c import BJ_MB, BJ_MP, BJ_UB, BJ_V, boat, jetty, water

from phb.figlib import figure
from phb.figlib import physics as ph

H = 1.0                        # the height of the student
KV = 0.17                      # units for each m/s
X0, X1 = -0.45, 2.55           # the water
J0 = 2.05                      # the edge of the jetty
assert (BJ_MB, BJ_MP, BJ_V) == (120.0, 60.0, 3.0) and BJ_UB == -1.5

ALT = ("Two panels, each with water, a rowing boat on it and a jetty on the right. (a) A student drawn as a stick "
       "person stands in the boat, marked 120 kg; the student is marked 60 kg, and the words at rest stand above. "
       "A thin arrow, marked positive, points to the right, toward the jetty. (b) The student is in the air "
       "between the boat and the jetty, with an open arrow to the right marked 3.0 m/s. The boat has moved to the "
       "left, with an open arrow half as long to the left, marked with a question mark.")


def scene(c):
    water(c, X0, X1)
    jetty(c, J0, X1)


def before(a):
    scene(a)
    ph.person(a, (0.95, 0.0), h=H, arm=-70)
    boat(a, 0.3, 1.65)
    a.label((0.97, -0.12), r"120\,\mathrm{kg}", pos="below", gap=3)
    a.label((1.08, 0.88), r"60\,\mathrm{kg}", pos="right", gap=4)
    a.text((0.95, H + 0.05), "at rest", pos="above")
    positive(a, (-0.35, 1.0), 0.55)


def after(b):
    scene(b)
    boat(b, -0.05, 1.3)
    xs, ys = 1.62, 0.42
    ph.person(b, (xs, ys), h=H, arm=15, lean=0.08)
    yv = ys + 0.48 * H
    open_arrow(b, (xs + 0.25, yv), (xs + 0.25 + KV * BJ_V, yv))
    b.label((xs + 0.25 + KV * BJ_V / 2, yv + 0.06), r"3.0\,\mathrm{m/s}", pos="above", gap=3)
    open_arrow(b, (0.4, 0.5), (0.4 + KV * BJ_UB, 0.5))
    b.label((0.4 + KV * BJ_UB / 2, 0.56), "?", pos="above", gap=3)


@figure("s15-07-exr-boat", size=(4.2, 1.9), panels=2, alt=ALT)
def fig(a, b):
    a.caption = "before"
    b.caption = "after"
    before(a)
    after(b)
