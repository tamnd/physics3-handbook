"""S14, Chapter 13, fig:nla-exr-tractor (exr:nla-tractor). A tractor tows two trailers in a line along a level road
(TR_* of _s14_13c.py): the front trailer of 1200 kg and the rear trailer of 800 kg, joined by light level bars. The
force of the front bar is F_T1, and the force of the rear bar is F_T2. A thin arrow shows the acceleration. A drawing,
not to scale, with no forces.
"""

from _s14_03a import acc_arrow
from _s14_13c import TR_M1, TR_M2

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (TR_M1, TR_M2) == (1200.0, 800.0)

ALT = ("A tractor drives to the right along a level road. Behind it, two trailers on two wheels each stand in a line. "
       "A short level bar, marked F T1, joins the back of the tractor to the front trailer, marked 1200 kg. A second "
       "bar, marked F T2, joins the front trailer to the rear trailer, marked 800 kg. A thin arrow above the trailers "
       "points right, marked a.")

W, H = 1.0, 0.35         # the trailers
Y = 0.1 * W * 1.5 + H / 2


def tractor(c, x):
    """A tractor whose back is at x, facing right: a cab, a hood, a big rear wheel and a small front wheel. Gives
    back the point of its hitch."""
    rr, rf = 0.24, 0.13
    xr, xf = x + 0.3, x + 0.95
    c.path([(x + 0.08, 0.28), (x + 1.1, 0.28), (x + 1.1, 0.5), (x + 0.55, 0.5), (x + 0.55, 0.85), (x + 0.08, 0.85)],
           color="ink", width=style.VECTOR, closed=True, fill="muted!25")
    c.path([(x + 0.14, 0.58), (x + 0.49, 0.58), (x + 0.49, 0.79), (x + 0.14, 0.79)], color="ink", width=style.CTRL,
           closed=True, fill="white")
    for xc, r in ((xr, rr), (xf, rf)):
        c.circle((xc, r), r, color="ink", width=ph.PART, fill="white")
        c.point((xc, r), r=1.2)
    c.path([(x + 0.08, Y), (x - 0.02, Y)], color="ink", width=ph.PART)
    return (x - 0.02, Y)


@figure("s14-13-exr-tractor", size=(5.2, 1.45), alt=ALT)
def tractor_fig(c):
    ph.ground(c, -0.1, 4.75, 0.0)
    rear = ph.cart(c, (0.55, 0.0), w=W, h=H, label=r"800\,\mathrm{kg}", color="muted")
    front = ph.cart(c, (2.0, 0.0), w=W, h=H, label=r"1200\,\mathrm{kg}", color="muted")
    hitch = tractor(c, 3.45)
    for p, q, name in ((rear.side("right"), front.side("left"), "F_{T2}"), (front.side("right"), hitch, "F_{T1}")):
        c.path([tuple(p), tuple(q)], color="ink", width=style.VECTOR)
        c.label(((p[0] + q[0]) / 2, p[1]), name, pos="above", gap=4)
    acc_arrow(c, (1.0, 0.92), (1.6, 0.92))
    c.label((1.6, 0.92), "a", pos="right", gap=3)
    c.view(-0.15, 4.8, -0.15, 1.05)
