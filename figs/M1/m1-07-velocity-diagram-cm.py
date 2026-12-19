"""M1, Chapter 7, fig:velocity-diagram-cm. The velocity diagram of eq:velocity-diagram for an elastic collision with
body 2 at rest and body 1 at the speed v along x: v_cm = m1 v/M from the start O to the centre C, a circle of radius
m2 v/M about C, and body 1 after the collision from O to the point of the circle at the angle theta' (seen from C).
Three mass ratios m1/m2 = 0.5, 1 and 2, with theta' = 130 and 110 degrees in (a) and (b), chosen for the
drawing. In (c) body 1 leaves along the tangent from O, which touches the circle at theta' = 120 degrees: the radius is
at a right angle to v_1f, and sin(theta_max) = m2/m1 = 0.5 (eq:max-scattering-angle), so theta_1 = theta_max = 30
degrees. The lab angle theta_1 follows eq:lab-scattering-angle. The text marks the figure
interactive; this is the static picture."""

import math

from phb.figlib import FULL, figure, style

V = 1.0
CASES = ((0.5, 130.0, "0.5"), (1.0, 110.0, "1"), (2.0, 120.0, "2"))   # m1/m2, theta' in degrees, the printed ratio


def diagram(q, thp):
    """The centre C, the radius and the tip P of v_1f for the ratio q = m1/m2 and theta' (degrees), and theta_1."""
    vcm, r = q / (1 + q) * V, V / (1 + q)
    t = math.radians(thp)
    p = (vcm + r * math.cos(t), r * math.sin(t))
    th1 = math.degrees(math.atan2(p[1], p[0]))
    assert abs(math.tan(math.radians(th1)) - math.sin(t) / (math.cos(t) + q)) < 1e-12    # eq:lab-scattering-angle
    return (vcm, 0.0), r, p, th1


TH1 = [diagram(q, t)[3] for q, t, _ in CASES]
assert abs(TH1[0] - 100.6) < 0.05 and abs(TH1[1] - 55.0) < 1e-9
assert abs(TH1[1] - CASES[1][1] / 2) < 1e-9                      # equal masses: theta_1 = theta'/2
TMAX = math.degrees(math.asin(1 / CASES[2][0]))                   # sin(theta_max) = m2/m1
assert abs(TMAX - 30.0) < 1e-9 and abs(TH1[2] - TMAX) < 1e-9          # (c): v_1f is the tangent
assert all(diagram(2, t)[3] <= TMAX + 1e-12 for t in range(0, 181))     # no other point of (c) turns more
assert diagram(0.5, 0)[1] > diagram(0.5, 0)[0][0] and diagram(2, 0)[1] < diagram(2, 0)[0][0]   # O inside, outside

ALT = ("Three velocity diagrams side by side, for the mass ratios m1 over m2 of 0.5, 1 and 2. In each, an arrow v cm "
       "goes along the first direction from the start O to the centre C of a circle of radius m2 v over M. An arrow "
       "v 1f goes from O to a point of the circle at the angle theta prime from the first direction, seen from C. Its "
       "angle at O is theta 1. In (a) the circle encloses O and theta 1 is more than 90 degrees. In (b) the circle "
       "passes through O. In (c) O lies outside the circle, and v 1f touches the circle at a right angle to the "
       "radius. Its angle at O is theta max, 30 degrees, the largest that body 1 can reach.")

LCM, L1, LP = r"\mathbf{v}_\mathrm{cm}", r"\mathbf{v}_{1\mathrm{f}}", r"\mathbf{v}_{1\mathrm{f}}'"


@figure("m1-07-velocity-diagram-cm", size=(FULL, 2.3), panels=3, ratios=(1.4, 1.1, 1.4), share=False,
        alt=ALT)
def velocity_diagram(*cs):
    for c, (q, thp, name) in zip(cs, CASES, strict=True):
        ctr, r, p, th1 = diagram(q, thp)
        o = (0.0, 0.0)
        c.segment((min(-0.1, ctr[0] - r - 0.05), 0.0), (1.08, 0.0), color="muted", width=style.CONSTR,
                  dash="dashed")
        c.circle(ctr, r, color="ink", width=style.VECTOR)
        c.arrow(o, ctr, color="ink", width=style.VECTOR)
        c.label((0.5 * ctr[0] if q <= 1 else 0.25, 0.0), LCM, pos="below", gap=2)
        c.arrow(ctr, p, color="ink", width=style.VECTOR)
        if q > 1:      # body 1 leaves along the tangent from O: the largest angle
            assert abs((p[0] - ctr[0]) * p[0] + (p[1] - ctr[1]) * p[1]) < 1e-12        # radius at a right angle
            c.segment(p, (1.2 * p[0], 1.2 * p[1]), color="muted", width=style.CTRL, dash="dashed")
            c.right_angle(p, o, ctr, s=5)
        c.arrow(o, p, color="accent", width=style.CURVE)
        if q == 1:     # the chord OP is close to the circle: put its label outside, off the middle of the arc
            m = (p[0] / 2 - ctr[0], p[1] / 2)
            k = r / math.hypot(*m)
            c.label((ctr[0] + k * m[0], k * m[1]), L1, pos=math.degrees(math.atan2(m[1], m[0])), color="accent",
                    gap=2)
        else:
            c.label((0.6 * p[0], 0.6 * p[1]), L1, pos=th1 + 90, color="accent", gap=2)
        f = (0.55, 0.7, 0.5)[CASES.index((q, thp, name))]
        c.label((ctr[0] + f * (p[0] - ctr[0]), f * p[1]), LP, pos=thp - 90 if q <= 1 else thp + 90, gap=2)
        c.angle(ctr, (ctr[0] + 1, 0.0), p, r"\theta'", r=9 if q <= 1 else 7)
        if q <= 1:
            c.angle(o, (1, 0), p, r"\theta_1", r=8 if q < 1 else 14)
        else:          # the label inside the triangle O C P, clear of the two arrows
            c.angle(o, (1, 0), p, r=12)
            c.label((0.225, 0.048), r"\theta_\text{max}", pos="center")
        c.point(o, "O", pos="below left" if q <= 1 else "below")
        c.point(ctr, "C", pos="below")
        c.caption = rf"$m_1/m_2 = {name}$"
