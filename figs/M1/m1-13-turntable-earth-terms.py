"""M1, Chapter 13, fig:turntable-earth-terms. The numbers of ex:turntable-earth-terms. (a) A record turntable at
33 1/3 turns a minute (3.491 rad/s), seen from above. It turns clockwise, as a record player does, so Omega points
into the page. A puck at rho = 0.15 m slides outward at v' = 0.40 m/s. The centrifugal acceleration Omega^2 rho =
1.83 m/s^2 points out; the Coriolis acceleration -2 Omega x v' = 2.79 m/s^2 points to the left of the motion. Arrows
to scale, 0.04 m of the drawing for 1 m/s^2. (b) The two accelerations on the turntable and on the Earth (at the
equator, and for 0.40 m/s on the ground), on a log scale, with g = 9.81 m/s^2."""

import math

from phb.figlib import FULL, figure, style, tint

from _m1_13 import CF_EQ, G, OMEGA_E, TT_R, TT_V, TT_W, Frame

ALT = ("Left: a record turntable seen from above, turning clockwise. A puck on it at 0.15 metres from the axis "
       "slides outward. Two arrows on the puck, to scale: the centrifugal acceleration, 1.83 metres per second "
       "squared, points out, and the Coriolis acceleration, 2.79, points to the left of the motion. Right: five bars "
       "on a log scale. The top bar is g, 9.81. On the turntable the two accelerations are 1.83 and 2.79. On the "
       "Earth the centrifugal one is 0.0339 and the Coriolis one 0.000058.")

A_CF, A_COR = TT_W ** 2 * TT_R, 2 * TT_W * TT_V
A_CF_E, A_COR_E = CF_EQ, 2 * OMEGA_E * TT_V
assert abs(A_CF - 1.83) < 0.005 and abs(A_COR - 2.79) < 0.005
assert abs(A_CF_E - 0.0339) < 0.00005 and abs(A_COR_E - 5.8e-5) < 0.05e-5
assert abs(A_CF_E / G - 0.0035) < 0.00005                         # 0.35 percent of g
assert abs(TT_W / OMEGA_E - 4.8e4) < 0.05e4 and A_COR_E / G < 1e-5    # less than 10^-5 of g

K = 0.04       # metres of the drawing for 1 m/s^2
RT = 0.165     # the radius of the platter, m

ROWS = [(5.0, G, "ink", "g", "9.81"),
        (3.8, A_CF, "accent", "a_\\text{cf}", "1.83"), (3.0, A_COR, "accent", "a_\\text{Cor}", "2.79"),
        (1.6, A_CF_E, "muted", "a_{\\text{cf},E}", "0.0339"), (0.8, A_COR_E, "muted", "2\\Omega_E v'",
                                                                  "5.8\\times 10^{-5}")]


@figure("m1-13-turntable-earth-terms", size=(FULL, 2.3), panels=2, ratios=(1, 2.0), share=False, alt=ALT)
def terms(a, b):
    # (a) the turntable, seen from above; Omega into the page (clockwise)
    a.circle((0, 0), RT, color="ink", width=style.VECTOR, fill=tint("muted", 0.88))
    a.circle((0, 0), 0.006, color="ink", fill="ink")
    ra = RT + 0.025
    a.path([(ra * math.cos(math.radians(t)), ra * math.sin(math.radians(t))) for t in range(150, 99, -2)],
           color="ink", width=style.CTRL, arrow="->")
    a.label((ra * math.cos(math.radians(150)), ra * math.sin(math.radians(150))), "\\boldsymbol{\\Omega}",
            pos="left", gap=3)
    p = (TT_R, 0.0)
    a.segment((0, 0), p, color="muted", width=style.CTRL, dash="dashed")
    a.arrow((0, -0.065), (TT_R, -0.065), color="ink", width=style.CTRL, both=True)
    a.label((TT_R / 2, -0.065), "\\rho", pos="below")
    v0, v1 = (TT_R - 0.035, -0.03), (TT_R + 0.03, -0.03)
    a.arrow(v0, v1, color="ink", width=style.CTRL)
    a.label(v0, "\\mathbf{v}'", pos="left", gap=2)
    a.arrow(p, (TT_R + K * A_CF, 0.0), color="accent", width=1.2)
    a.label((TT_R + K * A_CF, 0.0), "a_\\text{cf}", pos="right", gap=2)
    a.arrow(p, (TT_R, K * A_COR), color="accent", width=1.2)
    a.label((TT_R, K * A_COR), "a_\\text{Cor}", pos="above", gap=2)
    a.circle(p, 0.012, color="ink", width=style.VECTOR, fill=tint("ink", 0.4))
    a.caption = "a puck on a turntable"
    # (b) the sizes on a log scale, with g
    f = Frame(b, (-5, 1.7), (0, 5.6), (0.0, 0.0, 3.8, 3.0))
    f.axes(xlabel="a\\,(\\mathrm{m/s^2})", ylabel="", xticks=[-5, -4, -3, -2, -1, 0, 1], yticks=(),
           xticklabels=["10^{-5}", "", "10^{-3}", "", "10^{-1}", "", "10"], xat=0, yat=-5)
    h = 0.26
    for y, v, col, lab, val in ROWS:
        x1 = math.log10(v)
        assert abs(v - float(val.replace("\\times 10^{-5}", "e-5"))) < 0.006 * v
        b.path([f(-5, y - h), f(x1, y - h), f(x1, y + h), f(-5, y + h)], color=col, width=style.CTRL,
               closed=True, fill=tint(col, 0.6 if col == "accent" else 0.8))
        b.label(f(x1, y), val, pos="right", gap=3)
        b.label(f(-5, y), lab, pos="left", gap=3)
    b.text(f(-5, 3.4), "turntable", pos="left", gap=28)
    b.text(f(-5, 1.2), "Earth", pos="left", gap=28)
    b.caption = "the sizes on a log scale"
