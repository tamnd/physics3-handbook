"""S15, Chapter 4, fig:cen-ex-coaster (ex:cen-coaster). Left: the coaster of _s15_04a.py from the first hill to the
second, drawn to scale at S units of the drawing for each metre, over hatched ground (the level of zero), with the
cart on the top of the first hill (40 m) and on the top of the second (25 m), drawn dashed, and the heights as double
arrows. Right: the bars of K, U_g and E_th on the two tops for the cart of 500 kg: U_1 = 196.2 kJ; U_2 = 122.625 kJ
and K_2 = 73.575 kJ (CO_U1, CO_U2, CO_K2), with the values beside the bars.
"""

from _s15_04a import CO_H1, CO_H2, CO_K2, CO_U1, CO_U2, stage_bars, track_points

from phb.figlib import figure, style
from phb.figlib import physics as ph

S = 0.04
X0 = 26.0         # m, the left end of the track drawn

ALT = ("Left: part of a roller coaster track over hatched ground marked level of zero, from the first hill down to "
       "the ground and up over a lower second hill. A small cart stands on the top of the first hill, and a cart "
       "drawn in grey dashes stands on the top of the second. Double arrows from the ground to the tops are marked "
       "40 m and 25 m. Right: two groups of three bars, K, U g and E th, headed first top and second top. On the "
       "first top only U g has a bar, marked 196.2 kJ. On the second top K has a bar marked 73.575 kJ, and U g has "
       "a taller bar marked 122.625 kJ. E th has no bar.")


@figure("s15-04-ex-coaster", size=(5.2, 2.2), alt=ALT)
def ex_coaster(c):
    pts = [(x - X0 * S, y) for x, y in track_points(X0, 92.0, s=S, n=133)]
    ph.ground(c, -0.05, (92 - X0) * S + 0.05, 0.0)
    c.path(pts, color="ink", width=style.CURVE)
    ph.cart(c, ((36 - X0) * S, CO_H1 * S), w=0.3, h=0.1, color="muted", k=0.6)
    p2 = ((78 - X0) * S, CO_H2 * S)
    c.path([(p2[0] - 0.15, p2[1] + 0.04), (p2[0] + 0.15, p2[1] + 0.04), (p2[0] + 0.15, p2[1] + 0.14),
            (p2[0] - 0.15, p2[1] + 0.14)], color="muted", width=style.CTRL, closed=True, dash="dashed")
    for x, h in ((36.0, CO_H1), (78.0, CO_H2)):
        ph.dimension(c, ((x - X0) * S, 0.0), ((x - X0) * S, h * S - 0.03), rf"{h:.0f}\,\mathrm{{m}}", offset=0.0)
    c.text(((92 - X0) * S + 0.05, -0.2), "level of zero", pos="left")
    k = 1.5 / CO_U1
    kj = lambda v: rf"{v / 1000:g}\,\mathrm{{kJ}}"
    stage_bars(c, [3.3, 5.0], 0.0, [{"Ug": CO_U1}, {"K": CO_K2, "Ug": CO_U2}], scale=k,
               values=[{"Ug": (kj(CO_U1), "right")}, {"K": (kj(CO_K2), "left"), "Ug": (kj(CO_U2), "right")}],
               heads=("first top", "second top"), head_y=-0.3)
