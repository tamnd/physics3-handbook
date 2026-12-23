"""B1, Chapter 8, fig:srf-wedge, Section 3 (water between two plates). Two glass plates 12 cm wide and 7 cm high
touch along their left edge and are held apart by a coin of thickness d0 = 1.5 mm at x0 = 10 cm, standing in a dish
of coloured water. The water between them rises along the hyperbola h x = 2 gamma x0 / (rho g d0) = 9.90 cm^2 of
eq:srf-wedge, in cm; near the touching edge it reaches the top of the plates. The dots are the heights of the text,
0.99 cm at 10 cm, 1.98 cm at 5 cm and 4.95 cm at 2 cm. The inset shows the plates from above, not to scale, with
the gap d growing in proportion to x."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_08 import LC2

ALT = ("Two glass plates seen face on, standing in a dish of shaded water, with an x axis along the bottom in "
       "centimetres from 0 to 12. Between the plates the shaded water rises on the left, along a curve that falls "
       "from the top of the plates near the left edge to under 1 cm at the right. Dots on the curve are labelled "
       "4.95 cm at x = 2, 1.98 cm at x = 5 and 0.99 cm at x = 10. A coin between the plates, drawn dashed, sits "
       "above the water at x = 10. An inset at the top right shows the plates from above as two lines meeting at "
       "the left and opening to the gap d0 at the coin, at the distance x0; a gap d is marked at a distance x.")

D0, X0 = 0.15, 10.0                       # cm
K = LC2 * 1e4 * X0 / D0                   # cm^2, the product h x
assert round(K, 2) == 9.90
W, HT = 12.0, 7.0
assert [round(K / x, 2) for x in (10, 5, 2)] == [0.99, 1.98, 4.95]


@figure("b1-08-wedge", size=(4.4, 2.8), alt=ALT)
def wedge(c):
    xs = [K / HT + k * (W - K / HT) / 120 for k in range(121)]
    line = [(x, K / x) for x in xs]
    c.region([(0, 0), (0, HT), (K / HT, HT)] + line + [(W, 0)], color="accent", k=0.75)
    c.region([(-0.6, -1.2), (W + 0.6, -1.2), (W + 0.6, 0.0), (-0.6, 0.0)], color="accent", k=0.85)
    c.segment((-0.6, 0.0), (W + 0.6, 0.0), color="accent", width=0.8)
    c.curve(line, color="accent", width=1.2)
    c.polygon([(0, -1.0), (W, -1.0), (W, HT), (0, HT)], color="ink", width=1.0)
    c.circle((X0, 2.85), 1.1, color="muted", width=0.8, dash="dashed")
    c.text((X0, 2.85), "coin", pos="center")
    for x in (2.0, 5.0, 10.0):
        c.point((x, K / x), color="ink", r=1.8)
        c.text((x + 0.1, K / x), f"{K / x:.2f} cm", pos="above right")
    for x in (0, 2, 4, 6, 8, 10, 12):
        c.tick((x, -1.0), (0, 1))
        c.label((x, -1.0), str(x), pos="below", size="footnotesize", tick=True)
    c.label((W, -1.0), r"x\;(\mathrm{cm})", pos="right", gap=4)

    bx, by, bw, bh = 6.0, 4.05, 5.8, 2.8
    c.rounded_rect(bx, by, bx + bw, by + bh, 0.15, color="muted", width=0.6, fill="white")
    ox, oy, ln, g = bx + 0.4, by + 1.4, 4.4, 0.55
    for s in (-1, 1):
        c.segment((ox, oy), (ox + ln, oy + s * g), color="ink", width=1.0)
    c.segment((ox + ln, oy - g), (ox + ln, oy + g), color="muted", width=2.2)
    c.label((ox + ln, oy), "d_0", pos="right")
    xm = 0.45 * ln
    c.segment((ox + xm, oy - 0.45 * g), (ox + xm, oy + 0.45 * g), color="muted", width=0.5, arrow="<->")
    c.label((ox + xm, oy), "d", pos="right")
    ph.dimension(c, (ox, oy + 0.8), (ox + xm, oy + 0.8), None)
    c.label((ox + xm / 2, oy + 0.8), "x", pos="above")
    ph.dimension(c, (ox, oy - 0.8), (ox + ln, oy - 0.8), None)
    c.label((ox + ln / 2, oy - 0.8), "x_0", pos="below")
    c.view(-0.8, W + 1.5, -1.9, HT + 0.2)
