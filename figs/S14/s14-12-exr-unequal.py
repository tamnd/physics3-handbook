"""S14, Chapter 12, fig:spr-exr-unequal (exr:spr-unequal). Two springs, k_1 = 50 N/m and k_2 = 150 N/m (UN_KA, UN_KB of
_s14_12c.py), with a load of 0.600 kg, NOT TO SCALE. (a) In series: spring 1 above spring 2, the load below; spring 1
drawn longer, as it stretches three times as far. (b) In parallel: the two springs hang from the ceiling to a light,
level bar; the load hangs from the bar three quarters of the way from spring 1 to spring 2, where the bar stays level.
"""

from _s14_12c import UN_KA, UN_KB

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (UN_KA, UN_KB) == (50.0, 150.0)

ALT = ("Two panels. (a) In series: a spring marked k 1 hangs from a ceiling, a second spring marked k 2 hangs from its "
       "lower end, and a block marked 0.600 kg hangs from the second spring. The upper spring is drawn longer. (b) In "
       "parallel: the two springs, k 1 on the left and k 2 on the right, hang side by side from a ceiling to the ends "
       "of a level bar. The block of 0.600 kg hangs from the bar, closer to spring 2 than to spring 1.")

TOP = 2.2
W, H = 0.42, 0.24        # the block


def load(c, p):
    """The load: a short cord from p down to a block marked 0.600 kg."""
    x, y = p
    c.path([(x, y), (x, y - 0.1)], color="ink", width=style.CTRL)
    ph.block(c, (x, y - 0.1 - H / 2), W, H)
    c.label((x, y - 0.1 - H / 2), r"0.600\,\mathrm{kg}", pos="center", size="footnotesize")


@figure("s14-12-exr-unequal", size=(4.3, 2.5), panels=2, ratios=(1.0, 1.25), share=True, alt=ALT)
def unequal(a, b):
    a.caption = "in series"
    ph.ceiling(a, -0.3, 0.3, TOP)
    mid, bot = TOP - 0.95, TOP - 1.5
    ph.spring(a, (0.0, TOP), (0.0, mid), coils=8, width=0.15, lead=0.06)
    a.point((0.0, mid), r=1.4)
    ph.spring(a, (0.0, mid), (0.0, bot), coils=5, width=0.15, lead=0.05)
    a.label((0.1, 0.5 * (TOP + mid)), r"k_1", pos="right", gap=4)
    a.label((0.1, 0.5 * (mid + bot)), r"k_2", pos="right", gap=4)
    load(a, (0.0, bot))
    a.view(-0.6, 0.6, 0.15, 2.4)

    b.caption = "in parallel"
    x1, x2 = -0.45, 0.45
    bar = TOP - 0.8
    ph.ceiling(b, x1 - 0.2, x2 + 0.2, TOP)
    ph.spring(b, (x1, TOP), (x1, bar), coils=7, width=0.15, lead=0.05)
    ph.spring(b, (x2, TOP), (x2, bar), coils=7, width=0.15, lead=0.05)
    b.path([(x1 - 0.06, bar), (x2 + 0.06, bar)], color="ink", width=style.CURVE)
    b.label((x1 - 0.1, 0.5 * (TOP + bar)), r"k_1", pos="left", gap=4)
    b.label((x2 + 0.1, 0.5 * (TOP + bar)), r"k_2", pos="right", gap=4)
    xl = x1 + 0.75 * (x2 - x1)
    load(b, (xl, bar))
    b.view(-0.95, 0.95, 0.15, 2.4)
