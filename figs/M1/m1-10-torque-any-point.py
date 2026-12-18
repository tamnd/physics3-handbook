"""M1, Chapter 10, fig:torque-any-point. A plank of weight 200 N, 2.0 m long, rests on two supports at x = 0 (its left
end O) and x = 1.6 m. Its centre is at x = 1.0 m. The supports push up with 75 N and 125 N. The net torque is zero about
O, about P at x = -0.5 m (outside the plank) and about Q at x = 1.3 m, 0.8 m above the plank. The arrows are to scale,
and the dashed lines give the lever arms about P."""

from _m1_10 import SUPPORT, WEIGHT, beam, cg_mark, force, pin

from phb.figlib import FULL, figure, style

W, XC, XB = 200.0, 1.0, 1.6
FA = W * (XB - XC) / XB
FB = W - FA
assert abs(FA - 75) < 1e-9 and abs(FB - 125) < 1e-9
POINTS = {"O": (0.0, 0.0), "P": (-0.5, 0.0), "Q": (1.3, 0.8)}
FORCES = [(0.0, FA), (XC, -W), (XB, FB)]
for name, (xp, _) in POINTS.items():   # the forces are vertical: tau = (x - x_p) F_y
    assert abs(sum((x - xp) * fy for x, fy in FORCES)) < 1e-9
assert [round((x - 1.3) * fy, 1) for x, fy in FORCES] == [-97.5, 60.0, 37.5]
K = 0.0045   # units of the drawing for each newton

ALT = ("A plank on two supports, at its left end O and 1.6 metres to the right. Two arrows push up at the supports, "
       "75 newtons and 125 newtons, and the weight of 200 newtons points down at the centre of the plank, 1.0 metre "
       "from O. A point P lies 0.5 metres to the left of the plank, and a point Q lies 0.8 metres above the plank, "
       "1.3 metres from O. Dashed lines from P to each force show the lever arms about P.")


@figure("m1-10-torque-any-point", size=(FULL, 2.1), alt=ALT)
def any_point(c):
    beam(c, 0.0, 2.0, 0.0, h=0.08)
    pin(c, (0.0, -0.08), size=0.16)
    pin(c, (XB, -0.08), size=0.16)
    cg_mark(c, (XC, -0.04), r=0.06)
    force(c, (0.0, 0.0), (0, K * FA), "75\\,\\mathrm{N}", color=SUPPORT, pos="right")
    force(c, (XB, 0.0), (0, K * FB), "125\\,\\mathrm{N}", color=SUPPORT, pos="right")
    force(c, (XC, -0.04), (0, -K * W), "200\\,\\mathrm{N}", color=WEIGHT, pos="right")
    for name, p in POINTS.items():
        c.point(p, r=2.0)
        c.label(p, name, pos={"O": "above left", "P": "above", "Q": "above"}[name])
    # lever arms about P, along the horizontal line through it
    y = -0.55
    for x in (0.0, XC, XB):
        c.segment((-0.5, y), (x, y), color="muted", width=style.CONSTR, dash="dashed")
        c.tick((x, y), (0, 1))
        y -= 0.12
    c.segment((-0.5, 0.0), (-0.5, -0.8), color="muted", width=style.CONSTR, dash="dotted")
    c.text((-0.55, -0.67), "lever arms about P", pos="left", color="mutedtext")
    c.segment((1.3, 0.8), (1.3, 0.0), color="muted", width=style.CONSTR, dash="dotted")
