"""M1, Chapter 10, fig:ladder-climber and ex:ladder-climber. A ladder of 12 kg and 4.0 m at 70 degrees on a floor with
mu_f = 0.30 against a smooth wall, and a painter of 80 kg at the fraction s of its length from the foot.
eq:ladder-climber: mu_need(s) = (m/2 + s M) cot(theta) / (m + M). At 70 degrees it is 0.024 at the foot and 0.340 at
the top, and it reaches 0.30 at s = 0.87 (3.5 m). At 76 degrees (the rule of four to one) the need at the top is 0.23.
(a) The painter at s = 0.2, 0.55 and 0.87. (b) mu_need against s. The moving version on the site lets the reader move
the painter up the ladder."""

import math

from _m1_10 import GROUND, Frame, add, ground, mul, person, polar, wall

from phb.figlib import FULL, figure, style

M_L, M_P, LEN, MU = 12.0, 80.0, 4.0, 0.30
TH, TH_RULE = 70.0, math.degrees(math.atan(4.0))


def need(s, th=TH):
    return (M_L / 2 + s * M_P) / (M_L + M_P) / math.tan(math.radians(th))


S_MAX = (MU * (M_L + M_P) * math.tan(math.radians(TH)) - M_L / 2) / M_P
assert abs(need(0) - 0.0237) < 1e-4 and abs(need(1) - 0.3402) < 1e-4
assert abs(S_MAX - 0.873) < 1e-3 and round(S_MAX * LEN, 1) == 3.5 and abs(need(S_MAX) - MU) < 1e-12
assert abs(need(1, TH_RULE) - 0.2337) < 1e-4
D = 0.6     # units of the drawing for each metre of the ladder

ALT = ("(a) A ladder leans at 70 degrees against a smooth wall on the right. A painter is drawn at three places on "
       "it: low, near the middle, and high up at 0.87 of its length, where the painter is drawn in colour. (b) A graph "
       "of the coefficient of friction that the ladder needs against the place s of the painter, from 0 at the foot "
       "to 1 at the top. At 70 degrees the need rises along a straight line from 0.02 to 0.34. At 76 degrees it rises "
       "less, to 0.23. A dashed level line at 0.30 is the coefficient of the floor. The 70 degree line crosses it at "
       "s = 0.87, marked slips beyond.")


@figure("m1-10-ladder-climber", size=(FULL, 2.6), alt=ALT)
def climber(c):
    T = math.radians(TH)
    dx, dy = LEN * D * math.cos(T), LEN * D * math.sin(T)
    xw = dx + 0.3
    foot, top = (xw - dx, 0.0), (xw, dy)
    ground(c, -0.1, xw, 0.0, step=0.2, depth=0.12, color=GROUND)
    wall(c, xw, 0.0, dy + 0.3, step=0.2, depth=0.12, side=1)
    u = polar(1, TH)
    n = polar(0.06, TH + 90)
    for o in (n, mul(-1, n)):  # each rail, cut at the floor and at the wall
        a = add(foot, o)
        t0, t1 = -a[1] / u[1], (top[0] - a[0]) / u[0]
        c.segment(add(a, mul(t0, u)), add(a, mul(t1, u)), color="ink", width=style.CURVE)
    k = 0.15
    while k < LEN * D:
        p = add(foot, mul(k, u))
        c.segment(add(p, n), add(p, mul(-1, n)), color="ink", width=style.CTRL)
        k += 0.24
    for s, col in ((0.2, "muted"), (0.55, "muted"), (S_MAX, "accent")):
        p = add(foot, mul(s * LEN * D, u))
        f = add(p, (n[0] - 0.03, n[1]))      # the feet on the upper rail
        assert f[0] + (0.05 * 0.85 + 0.25) * 0.55 < xw - 0.02    # the hand stays in front of the wall
        person(c, f, h=0.55, lean=0.05, color=col, arms="forward")
    c.label(add(foot, mul(S_MAX * LEN * D, u)), "s = 0.87", pos="left", color="accent", gap=14)
    c.angle(foot, (xw, 0.0), top, label="70^\\circ", r=16)
    c.text((xw + 0.12, dy), "smooth", pos="right", color="mutedtext")
    c.text((xw / 2, -0.45), "(a)", pos="center")
    # (b) the graph
    f = Frame(c, (0, 1.0), (0, 0.4), (xw + 1.4, 0.0, xw + 4.3, 2.1))
    f.axes(xlabel="s", ylabel="\\mu_\\text{need}", xticks=[0, 0.25, 0.5, 0.75, 1.0],
           xticklabels=["0", "", "0.5", "", "1"], yticks=[0, 0.1, 0.2, 0.3, 0.4])
    c.curve([f(0, MU), f(1.0, MU)], color="muted", width=style.CTRL, dash="dashed")
    c.label(f(0.02, MU), "\\mu_f", pos="above right", color="mutedtext")
    c.curve(f.fn(need, 0, 1.0, 2), color="accent")
    c.curve(f.fn(lambda s: need(s, TH_RULE), 0, 1.0, 2), color="ink")
    c.label(f(1.0, need(1.0)), "70^\\circ", pos="right", color="accent")
    c.label(f(1.0, need(1.0, TH_RULE)), "76^\\circ", pos="right", color="ink")
    f.point(S_MAX, MU, color="accent", r=2.4)
    c.curve([f(S_MAX, 0), f(S_MAX, MU)], color="muted", width=style.CONSTR, dash="dotted")
    c.text(f(S_MAX, 0.38), "slips beyond", pos="center", color="accent")
    c.text((xw + 2.85, -0.45), "(b)", pos="center")
