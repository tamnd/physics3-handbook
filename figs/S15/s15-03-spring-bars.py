"""S15, Chapter 3, fig:kpe-spring-bars (sec:kpe-bar-charts). The ball of 50 g pressed 5.0 cm down on the upright
spring of 400 N/m and let go, the level of zero at the lowest point of the ball (SPRINGBALL of _s15_03b.py). Left,
not to scale: the floor, the squashed spring, the ball on it held down, a dotted line at the natural length of the
spring and the compression x. Right: the bars of K, U_g and U_s held down (U_s = 0.50 J), as the ball leaves the
spring (K = 0.475 J, U_g = 0.0245 J) and at the top (U_g = 0.50 J), 4 units of the drawing for each joule.
"""

from _s15_03b import SB_K1, SB_UG1, SB_US, stage_bars

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert f"{SB_US:.2f}" == "0.50" and f"{SB_K1:.3f}" == "0.475" and f"{SB_UG1:.4f}" == "0.0245"
R = 0.17
NAT = 1.2      # the natural length of the spring in the drawing
CMP = 0.5      # the compression in the drawing (not to scale)
S = 4.0        # units of the drawing per joule

ALT = ("Left: an upright spring stands on a hatched floor, squashed by x below a dotted line at its natural "
       "length. A ball sits on top of it, and a dashed line through the centre of the ball is marked level of zero. "
       "Right: three groups of three bars, K, U_g and U_s, headed held down, leaves the spring and at the top. Held "
       "down, U_s is 0.50 J and the other two have no bar. As the ball leaves the spring, K is 0.475 J, U_g is a "
       "short bar of 0.0245 J, and U_s has no bar. At the top, U_g is 0.50 J and the other two have no bar.")


@figure("s15-03-spring-bars", size=(5.2, 2.6), alt=ALT)
def spring_bars(c):
    fy = -0.2
    ph.ground(c, -0.6, 0.6, fy)
    top = fy + NAT - CMP
    ph.spring(c, (0.0, fy), (0.0, top), coils=6, width=0.32, lead=0.06)
    c.path([(-0.22, top), (0.22, top)], color="ink", width=style.VECTOR)
    cy = top + R
    ph.ball(c, (0.0, cy), r=R, fill="muted", k=0.7)
    c.path([(-0.6, fy + NAT), (0.35, fy + NAT)], color="muted", width=style.CTRL, dash="dotted")
    ph.dimension(c, (0.5, fy + NAT), (0.5, top), "x")
    c.path([(-0.9, cy), (-0.3, cy)], color="muted", width=style.CTRL, dash="dashed")
    c.text((-0.9, cy), "level of zero", pos="left")
    st = [{"Us": SB_US}, {"K": SB_K1, "Ug": SB_UG1}, {"Ug": SB_US}]
    vals = [{"Us": r"0.50\,\mathrm{J}"}, {"K": r"0.475\,\mathrm{J}", "Ug": r"0.0245\,\mathrm{J}"},
            {"Ug": r"0.50\,\mathrm{J}"}]
    stage_bars(c, [1.9, 3.9, 5.9], fy, st, keys=("K", "Ug", "Us"), scale=S, w=0.4, gap=0.15, values=vals,
               heads=("held down", "leaves the spring", "at the top"), head_y=fy - 0.42)
