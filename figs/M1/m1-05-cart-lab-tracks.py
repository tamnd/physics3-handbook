"""M1, Chapter 5, fig:cart-lab-tracks. The tracked positions of the two cars in run 1 of the lab, with the fits."""

import math
import random

from phb.figlib import FULL, figure, style, tint

from _m1_05 import FPS, LAB_RUNS, LAB_SV, SX, WIN, Frame

ALT = ("A simulated record, not a measurement. "
       "The positions of the marks of car A and car B against time in run 1 of the lab, one dot for each frame at "
       "240 frames per second, from 0.25 s to 0.55 s. Car A moves at 0.65 m/s and car B is almost still until they "
       "meet at 0.40 s; after that both marks move together at 0.32 m/s. A grey band covers the frames of the "
       "collision, and straight lines show the fits over 12 frames on each side of it.")

T0, T1 = 0.25, 0.55
TC, TAU = 0.400, 0.012          # the start and the length of the collision (s)
XA0, XB0 = 0.120, 0.500         # the marks at t = 0 (m)


def track(t, x0, v0, v1, xc):
    """A mark that moves at v0 until TC, at v1 after TC + TAU, with a smooth change in between."""
    if t <= TC:
        return x0 + v0 * t
    if t >= TC + TAU:
        s = (v0 + v1) / 2 * TAU
        return xc + s + v1 * (t - TC - TAU)
    u = (t - TC) / TAU
    return xc + TAU * (v0 * u + (v1 - v0) * (u * u / 2))


def slope(pts):
    n = len(pts)
    mt = sum(t for t, _ in pts) / n
    mx = sum(x for _, x in pts) / n
    return sum((t - mt) * (x - mx) for t, x in pts) / sum((t - mt) ** 2 for t, _ in pts)


@figure("m1-05-cart-lab-tracks", size=(FULL, 2.4), aspect="auto", alt=ALT)
def tracks(c):
    _, _, _, va0, vb0, va1, vb1 = LAB_RUNS[0]
    rng = random.Random(11)
    xa_c, xb_c = XA0 + va0 * TC, XB0 + vb0 * TC
    frames = [i / FPS for i in range(math.ceil(T0 * FPS), math.floor(T1 * FPS) + 1)]
    ra = [(t, track(t, XA0, va0, va1, xa_c) + rng.gauss(0, SX)) for t in frames]
    rb = [(t, track(t, XB0, vb0, vb1, xb_c) + rng.gauss(0, SX)) for t in frames]
    before = [k for k, t in enumerate(frames) if t < TC][-WIN:]
    after = [k for k, t in enumerate(frames) if t > TC + TAU][:WIN]
    # the fits of the record agree with the velocities of the table within the fit uncertainty
    for rec, v0, v1 in ((ra, va0, va1), (rb, vb0, vb1)):
        assert abs(slope([rec[k] for k in before]) - v0) < 2.5 * LAB_SV
        assert abs(slope([rec[k] for k in after]) - v1) < 2.5 * LAB_SV
    f = Frame(c, (T0, T1), (0.25, 0.60), (0, 0, 9.0, 3.6))
    f.axes(ylabel="x\\,(\\mathrm{m})", xticks=[0.3, 0.35, 0.4, 0.45, 0.5, 0.55], yticks=[0.3, 0.4, 0.5, 0.6],
           xticklabels=["0.3", "", "0.4", "", "0.5", ""], xat=0.25)
    c.polygon([f(TC, 0.25), f(TC + TAU, 0.25), f(TC + TAU, 0.60), f(TC, 0.60)], color=None,
              fill=tint("muted", 0.6))
    c.text(f(TC + TAU / 2, 0.60), "collision", pos="above")
    for rec, col, name, v0, v1, xc, pos in ((ra, "series1", "car A", va0, va1, xa_c, "below right"),
                                            (rb, "series2", "car B", vb0, vb1, xb_c, "above right")):
        for t, x in rec:
            c.point(f(t, x), color=col, r=1.0)
        tb0, tb1 = frames[before[0]] - 0.02, TC
        c.path([f(tb0, xc - v0 * (TC - tb0)), f(tb1, xc)], color="ink", width=style.CTRL)
        ta0, ta1 = TC + TAU, frames[after[-1]] + 0.02
        x0 = xc + (v0 + v1) / 2 * TAU
        c.path([f(ta0, x0), f(ta1, x0 + v1 * (ta1 - ta0))], color="ink", width=style.CTRL)
        c.text(f(T0 + 0.01, rec[0][1]), name, pos=pos, color=col)
