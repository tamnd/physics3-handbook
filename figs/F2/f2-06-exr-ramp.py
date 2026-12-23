"""F2, Chapter 6, fig:prp-exr-ramp (exr:prp-ramp). A straight track inclined at 15 degrees (drawn, not given), a cart
at the top, a short mark across the track near the bottom, and the distance s along the track from the front of the
cart to the mark, drawn as a dimension above the track. No numbers are printed; the asserts keep the mark below the
cart on the track.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ANGLE, BASE, W = 15.0, 4.0, 0.7
S_MARK = 0.45
ALT = ("A straight inclined track rising to the right, drawn as a shaded wedge on hatched ground. A cart stands at the "
       "top of the track. A short mark crosses the track near its lower end, and a double arrow above the track, "
       "parallel to it and labelled s, runs from the front of the cart down to the mark.")


@figure("f2-06-exr-ramp", size=(WIDE, 1.7), alt=ALT)
def exr_ramp(c):
    sl = ph.incline(c, (0, 0), base=BASE, angle=ANGLE, label=None)
    s_cart = sl.length - 0.55
    s_front = s_cart - W / 2
    assert 0 < S_MARK < s_front < sl.length
    ph.cart(c, sl.at(s_cart), w=W, h=0.25, angle=sl.tilt)
    c.segment(sl.at(S_MARK, -0.1), sl.at(S_MARK, 0.12), color="accent", width=style.CURVE)
    ph.dimension(c, sl.at(S_MARK, 0.12), sl.at(s_front, 0.12), "s", offset=0.4)
