"""M1, Chapter 4, fig:exr-parallel-springs. Two springs side by side, k1 = 150 N/m and k2 = 250 N/m, hold a level bar
with a box of 3.0 kg.

The box hangs from the point of the bar where the two spring forces balance the turning, nearer the stiffer spring, so
that the bar stays level; the figure gives no numbers for this point.
"""

from _m1_04 import BODY, TENSION, block, ceiling, spring

from phb.figlib import HALF, figure, style, tint

K1, K2 = 150.0, 250.0
XL, XR = -0.9, 0.9
XB = (K1 * XL + K2 * XR) / (K1 + K2)   # the point of the bar where the load hangs, so that the bar stays level
assert abs(XB - 0.225) < 1e-9

ALT = ("Two coil springs hang side by side from a ceiling. The left spring is marked k 1 and the right spring k 2. Their "
       "lower ends hold a level bar. A box of 3.0 kilograms hangs from the bar on a short string, a little to the right "
       "of the middle.")


@figure("m1-04-exr-parallel-springs", size=(HALF, 2.4), alt=ALT)
def parallel(c):
    top, low = 3.0, 1.6
    ceiling(c, -1.4, 1.4, top)
    for x, k in ((XL, "k_1"), (XR, "k_2")):
        spring(c, (x, top), (x, low), coils=6, width=0.26, color=TENSION)
        c.label((x + (-0.2 if x < 0 else 0.2), (top + low) / 2), k, pos="left" if x < 0 else "right")
    c.polygon([(XL - 0.25, low), (XR + 0.25, low), (XR + 0.25, low - 0.1), (XL - 0.25, low - 0.1)],
              fill=tint("ink", 0.6), color="ink", width=style.CTRL)
    c.segment((XB, low - 0.1), (XB, 0.9), color="ink", width=style.VECTOR)
    block(c, (XB, 0.6), 0.8, 0.6, fill=BODY)
    c.label((XB, 0.6), "3.0\\,\\mathrm{kg}", pos="center", size="footnotesize")
