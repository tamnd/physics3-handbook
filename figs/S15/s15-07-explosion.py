"""S15, Chapter 7, fig:mom-explosion, the positive direction to the right. Two carts of masses 2m and m at rest, with
a squeezed spring between them. (a) Before: at rest, the total momentum zero. (b) After the spring pushes them
apart: the heavy cart moves left at v, the light cart right at 2v (open arrows, the second twice as long); their
momenta, -2mv and +2mv, are arrows with hollow heads of the same length.
"""

from _s15_03a import open_arrow
from _s15_06a import mom_arrow, positive
from _s15_07a import track, trolley
from _s15_07d import EX_M1, EX_M2, EX_V1, EX_V2

from phb.figlib import figure
from phb.figlib import physics as ph

W1, W2, H1, H2 = 0.62, 0.42, 0.2, 0.16    # the two carts
KV, KP = 0.6, 0.45                       # units for each v, and for each m v
YP = -0.38
assert EX_M1 == 2 * EX_M2 and EX_V1 == -EX_V2 / 2 and EX_M1 * EX_V1 == -EX_M2 * EX_V2

ALT = ("Two panels, each with two carts on a track. (a) A large cart, marked 2 m, and a small cart, marked m, stand "
       "close together with a short squeezed spring between them; the words at rest stand above them, and p total "
       "= 0 below. A thin arrow, marked positive, points to the right. (b) The carts move apart, and the spring, now "
       "long, sits on the side of the large cart. The large cart has a short open arrow to the left, marked minus "
       "v, and the small cart an open arrow twice as long to the right, marked 2 v. Below the track two arrows with "
       "hollow heads have the same length: minus 2 m v points to the left and 2 m v points to the right.")


def before(a):
    track(a, -0.1, 2.1)
    x1, x2 = 0.62, 1.38
    trolley(a, x1, 0.0, w=W1, h=H1, label="2m")
    trolley(a, x2, 0.0, w=W2, h=H2, label="m")
    ys = 0.06 + 0.1
    ph.spring(a, (x1 + W1 / 2, ys), (x2 - W2 / 2, ys), coils=5, width=0.08, lead=0.02)
    a.text((1.0, 0.5), "at rest", pos="above")
    a.label((1.0, YP), r"p_\text{total} = 0", pos="center")
    positive(a, (1.55, YP - 0.25), 0.45)


def after(b):
    track(b, -0.1, 2.1)
    x1, x2 = 0.4, 1.75
    trolley(b, x1, 0.0, w=W1, h=H1, label="2m")
    trolley(b, x2, 0.0, w=W2, h=H2, label="m")
    ys = 0.06 + 0.1
    ph.spring(b, (x1 + W1 / 2, ys), (x1 + W1 / 2 + 0.4, ys), coils=4, width=0.06, lead=0.02)
    yv = 0.55
    s1, s2 = x1 + 0.15, x2 - 0.25
    open_arrow(b, (s1, yv), (s1 + KV * EX_V1, yv))
    b.label((s1 + KV * EX_V1 / 2, yv + 0.06), "-v", pos="above", gap=3)
    open_arrow(b, (s2, yv), (s2 + KV * EX_V2, yv))
    b.label((s2 + KV * EX_V2 / 2, yv + 0.06), "2v", pos="above", gap=3)
    for x0, p, lab in ((1.0, EX_M1 * EX_V1, "-2mv"), (1.15, EX_M2 * EX_V2, "2mv")):
        mom_arrow(b, (x0, YP), (x0 + KP * p, YP))
        b.label((x0 + KP * p / 2, YP - 0.05), lab, pos="below", gap=3, color="accent")


@figure("s15-07-explosion", size=(4.16, 1.5), panels=2, alt=ALT)
def fig(a, b):
    a.caption = "before"
    b.caption = "after"
    before(a)
    after(b)
