"""S15, Chapter 7, fig:mom-squeeze (sec:mom-elastic, ex:mom-elastic-carts). The carts of 2.0 kg and 1.0 kg, the
heavy one with a springy bumper, the positive direction to the right. (a) Before: the heavy cart at 3.0 m/s, the
light one at rest; K = 9.0 J, U_s = 0. (b) At the most squeeze both carts move at the common velocity 2.0 m/s and
the bumper is short; K = 6.0 J, U_s = 3.0 J. (c) After: 1.0 m/s and 4.0 m/s; K = 9.0 J, U_s = 0. The dashed line is
the total energy, 9.0 J, in each panel. Velocities are open arrows at 0.15 units for each m/s; the bars are 0.05
units for each J, in the series colours of K and U_s of Chapters 3 and 4.
"""

from _s15_03a import BAR_COLORS, open_arrow
from _s15_06a import positive
from _s15_07a import trolley
from _s15_07b import EL_K, EL_KC, EL_U1, EL_U2, EL_US, EL_V1, EL_VC, bars, velocity

from phb.figlib import figure
from phb.figlib import physics as ph

KV, KE = 0.15, 0.05
YT, YV, YB = 0.9, 1.3, 0.0
W1, W2, H = 0.62, 0.46, 0.18
SPRING, SHORT = 0.3, 0.12            # the bumper, free and at the most squeeze
assert (EL_V1, EL_VC, EL_U1, EL_U2) == (3.0, 2.0, 1.0, 4.0) and (EL_K, EL_KC, EL_US) == (9.0, 6.0, 3.0)

ALT = ("Three panels, each with two carts on a level track and two bars below them. The longer cart, on the left, "
       "has a spring at its front as a bumper. A thin arrow, marked positive, points to the right. (a) Before: the "
       "long cart moves to the right with an open arrow 3.0 m/s toward the short cart at rest. The bar K reaches a "
       "dashed line, and there is no bar U s. (b) Most squeeze: the bumper touches the short cart and is squeezed "
       "to less than half its length; one arrow 2.0 m/s over both carts points to the right. The bar K is lower "
       "and a bar U s fills the gap up to the dashed line. (c) After: the carts are apart, the long cart with a "
       "short arrow 1.0 m/s and the short cart with a longer arrow 4.0 m/s, both to the right. The bar K again "
       "reaches the dashed line, and there is no bar U s.")


def panel(c, x1, s, x2, k, us):
    c.path([(-0.05, YT), (2.45, YT)], color="ink", width=0.6)
    trolley(c, x1, YT, w=W1, h=H)
    front = x1 + W1 / 2
    ph.spring(c, (front, YT + 0.17), (front + s, YT + 0.17), coils=4, width=0.1, lead=0.03)
    trolley(c, x2, YT, w=W2, h=H)
    bars(c, 0.8, YB, [(0.0, k, "K", f"{BAR_COLORS['K']}!35"), (0.4, us, "U_s", f"{BAR_COLORS['Us']}!35")], KE,
         w=0.24, total=EL_K)


@figure("s15-07-squeeze", size=(5.2, 1.75), panels=3, ratios=(1.0, 1.0, 1.0), alt=ALT)
def fig(a, b, cc):
    a.caption = "before"
    b.caption = "most squeeze"
    cc.caption = "after"
    x2a = 1.95
    panel(a, 0.4, SPRING, x2a, EL_K, 0.0)
    velocity(a, 0.4 - KV * EL_V1 / 2, YV, EL_V1, KV, r"3.0\,\mathrm{m/s}")
    positive(a, (1.75, YV), 0.4)
    x1b = 0.65
    x2b = x1b + W1 / 2 + SHORT + W2 / 2
    panel(b, x1b, SHORT, x2b, EL_KC, EL_US)
    xm = (x1b + x2b) / 2
    open_arrow(b, (xm - KV * EL_VC / 2, YV), (xm + KV * EL_VC / 2, YV))
    b.label((xm, YV + 0.06), r"2.0\,\mathrm{m/s}", pos="above", gap=2)
    panel(cc, 0.45, SPRING, 1.95, EL_K, 0.0)
    velocity(cc, 0.45 - KV * EL_U1 / 2, YV, EL_U1, KV, r"1.0\,\mathrm{m/s}")
    velocity(cc, 1.95 - KV * EL_U2 / 2, YV, EL_U2, KV, r"4.0\,\mathrm{m/s}")
