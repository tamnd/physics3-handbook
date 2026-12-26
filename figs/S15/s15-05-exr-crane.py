"""S15, Chapter 5, fig:pwr-exr-crane (exr:pwr-crane). A building crane seen from the side, not to scale: a lattice
tower on the ground, a level jib on top with a trolley, and a cable that hangs from the trolley to a hook and a load
of 1200 kg (CR_M of _s15_05c.py). An arrow along the cable above the load marks the tension T (its size is the answer
of the problem, so it has no number), and an open arrow beside the load marks its steady velocity, 0.50 m/s (CR_V).
"""

from _s15_03a import open_arrow
from _s15_05c import CR_M, CR_V

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (CR_M, CR_V) == (1200.0, 0.50)
TX, TW, TOP = 0.0, 0.22, 2.1         # the tower: left edge, width, top
JL, JR, JH = -0.5, 2.3, 0.18         # the jib: left and right ends, depth
XL = 1.7                             # the x of the trolley, the cable and the load
LW, LH, LY = 0.62, 0.36, 0.55        # the load: width, height, bottom

ALT = ("A building crane seen from the side. A lattice tower stands on the ground at the left, with a level jib "
       "on top. A cable hangs from a trolley on the jib to a hook and a load marked 1200 kg. An arrow up along the "
       "cable, above the load, is marked T. An open arrow beside the load points up, marked v = 0.50 m/s.")


def lattice(c, p, q, w, n):
    """A lattice bar from p to q (level or upright), w wide, with n zigzag bays."""
    (x0, y0), (x1, y1) = p, q
    up = abs(x1 - x0) < 1e-9
    def at(t, side):
        if up:
            return (x0 + side * w, y0 + t * (y1 - y0))
        return (x0 + t * (x1 - x0), y0 + side * w)
    c.path([at(0, 0), at(1, 0)], color="ink", width=style.VECTOR)
    c.path([at(0, 1), at(1, 1)], color="ink", width=style.VECTOR)
    c.path([at(k / n, k % 2) for k in range(n + 1)], color="ink", width=style.CTRL)


@figure("s15-05-exr-crane", size=(3.0, 2.3), alt=ALT)
def crane(c):
    ph.ground(c, -0.6, 2.5, 0.0)
    lattice(c, (TX, 0.0), (TX, TOP), TW, 10)
    lattice(c, (JL, TOP), (JR, TOP), JH, 14)
    c.path([(JL, TOP), (JL + 0.4, TOP), (JL + 0.4, TOP - 0.22), (JL, TOP - 0.22)], color="ink",
           width=style.VECTOR, closed=True, fill="muted!50")
    c.path([(XL - 0.12, TOP - 0.1), (XL + 0.12, TOP - 0.1), (XL + 0.12, TOP), (XL - 0.12, TOP)], color="ink",
           width=style.CTRL, closed=True, fill="muted!35")
    hook = LY + LH + 0.12
    ph.rope(c, [(XL, TOP - 0.1), (XL, hook)])
    c.path([(XL - 0.2, LY + LH), (XL, hook), (XL + 0.2, LY + LH)], color="ink", width=style.CTRL)
    ph.block(c, (XL, LY + LH / 2), LW, LH, label=r"1200\,\mathrm{kg}")
    tip = ph.force(c, (XL, hook), (0.0, 0.55), kind="tension")
    c.label(tip, "T", pos="left", gap=4, color="series4")
    xv = XL + LW / 2 + 0.2
    open_arrow(c, (xv, LY), (xv, LY + 0.5))
    c.label((xv + 0.08, LY + 0.25), r"v = 0.50\,\mathrm{m/s}", pos="right")
