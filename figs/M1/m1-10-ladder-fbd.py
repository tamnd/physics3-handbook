"""M1, Chapter 10, fig:ladder-fbd and der:ladder-slip. A uniform ladder of length L at the angle theta to a floor,
against a wall. (a) The set-up. (b) The free-body diagram at the limit of slip, drawn to scale for the ruler of the
opening question: mu_f = 0.35, mu_w = 0.30, at its slip angle of 52 degrees. Then F_N = mg/(1 + mu_w mu_f) = 0.905 mg,
F_f = F_w = mu_f F_N = 0.317 mg and F_f,w = mu_w F_w = 0.095 mg. The point for the torques is the foot, O."""

import math

from _m1_10 import (FRICTION, GROUND, NORMAL, WEIGHT, add, cg_mark, force, ground, ladder_slip_deg, mul, polar,
                    wall)

from phb.figlib import FULL, figure, style

MU_F, MU_W = 0.35, 0.30
TH = ladder_slip_deg(MU_F, MU_W)
NF = 1 / (1 + MU_W * MU_F)          # in units of mg
NW = MU_F * NF
FW = MU_W * NW
assert abs(TH - 51.97) < 0.01 and abs(NF - 0.905) < 0.001 and abs(NW - 0.317) < 0.001 and abs(FW - 0.095) < 0.001
# the torques about the foot add to zero (per unit length): F_w sin + F_f,w cos - (1/2) cos = 0
T = math.radians(TH)
assert abs(NW * math.sin(T) + FW * math.cos(T) - 0.5 * math.cos(T)) < 1e-12
assert abs(NF + FW - 1) < 1e-12          # the vertical forces

LEN = 2.3
K = 1.2     # units of the drawing for mg

ALT = ("(a) A ladder of length l leans to the right against a wall, at the angle theta to the floor. (b) The ladder by "
       "itself with its five forces. The weight m g points down from the middle. At the foot, marked O, the normal "
       "force F_N of the floor points up and the friction F_f points toward the wall. At the top the normal force F_w "
       "of the wall points away from the wall, and a short arrow F_f,w, the friction of the wall, points up.")


def rails(c, foot, top, color="ink"):
    """The two rails and the rungs of the ladder from foot to top, each rail cut at the floor and at the wall."""
    u = polar(1, TH)
    n = polar(0.06, TH + 90)
    for o in (n, mul(-1, n)):
        a = add(foot, o)
        t0, t1 = -a[1] / u[1], (top[0] - a[0]) / u[0]
        c.segment(add(a, mul(t0, u)), add(a, mul(t1, u)), color=color, width=style.CURVE)
    k = 0.2
    while k < LEN - 0.05:
        p = add(foot, mul(k, u))
        c.segment(add(p, n), add(p, mul(-1, n)), color=color, width=style.CTRL)
        k += 0.28


@figure("m1-10-ladder-fbd", size=(FULL, 2.4), alt=ALT)
def fbd(c):
    dx, dy = LEN * math.cos(T), LEN * math.sin(T)
    # (a) the set-up
    xw = dx + 0.3
    foot, top = (xw - dx, 0.0), (xw, dy)
    ground(c, -0.2, xw, 0.0, step=0.2, depth=0.12, color=GROUND)
    wall(c, xw, 0.0, dy + 0.3, step=0.2, depth=0.12, side=1)
    rails(c, foot, top)
    c.angle(foot, (xw, 0.0), top, label="\\theta", r=18)
    mid = add(foot, (dx / 2, dy / 2))
    c.label(add(mid, polar(0.18, TH + 90)), "\\ell", pos="above left")
    c.text((xw / 2, -0.45), "(a)", pos="center")
    # (b) the free-body diagram
    x0 = xw + 1.4
    foot, top = (x0, 0.0), (x0 + dx, dy)
    c.segment(foot, top, color="ink", width=3.0)
    mid = add(foot, (dx / 2, dy / 2))
    cg_mark(c, mid, r=0.07)
    force(c, mid, (0, -K), "mg", color=WEIGHT, pos="right")
    force(c, foot, (0, K * NF), "F_N", color=NORMAL, pos="left")
    force(c, foot, (K * NW, 0), "F_f", color=FRICTION, pos="below")
    force(c, top, (-K * NW, 0), "F_w", color=NORMAL, pos="left")
    force(c, top, (0, K * FW), "F_{f,w}", color=FRICTION, pos="above right")
    c.point(foot, color="ink", r=2.0)
    c.label(foot, "O", pos="below left", gap=4)
    c.segment((x0 + dx + 0.05, dy - 0.4), (x0 + dx + 0.05, dy + 0.05), color="muted", width=style.CONSTR,
              dash="dashed")
    c.text((x0 + 1.0, -0.45), "(b)", pos="center")
