"""M1, Chapter 7, fig:exr-puck-wall-angle (exr:puck-wall-angle). A puck of 0.17 kg at 8.0 m/s hits smooth boards at
40 degrees to them, with e = 0.70 for the component at a right angle. The component along the boards, 6.13 m/s, does
not change; the component across them, 5.14 m/s, becomes 3.60 m/s the other way. The puck leaves at 7.11 m/s and at
30.4 degrees (tan theta' = e tan 40 degrees). The vectors are drawn to scale; the answer is not printed."""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

M, V, ANG, E = 0.17, 8.0, 40.0, 0.70
VPAR = V * math.cos(math.radians(ANG))
VPERP = V * math.sin(math.radians(ANG))
VPERP_F = E * VPERP
VF = math.hypot(VPAR, VPERP_F)
ANG_F = math.degrees(math.atan2(VPERP_F, VPAR))
J = M * (VPERP + VPERP_F)
LOSS = 1 - VF ** 2 / V ** 2
assert round(VPAR, 2) == 6.13 and round(VPERP, 2) == 5.14 and round(VPERP_F, 2) == 3.60
assert round(VF, 2) == 7.11 and round(ANG_F, 1) == 30.4 and round(J, 2) == 1.49 and round(LOSS, 2) == 0.21
assert abs(math.tan(math.radians(ANG_F)) - E * math.tan(math.radians(ANG))) < 1e-12
assert abs(LOSS - (1 - E ** 2) * math.sin(math.radians(ANG)) ** 2) < 1e-12

ALT = ("A puck slides into straight boards at 8.0 metres per second, at 40 degrees to the boards, and bounces off at a "
       "smaller angle theta prime. Dashed arrows split each velocity into a component along the boards and a "
       "component at a right angle to them. The component along the boards is the same before and after. The "
       "component at a right angle is reversed and shorter by the factor e equal to 0.70.")

K = 0.3      # drawing units per m/s
RP = 0.14


@figure("m1-07-exr-puck-wall-angle", size=(WIDE, 2.0), alt=ALT)
def puck_wall(c):
    ph.ground(c, -2.4, 2.4)
    c.text((-1.6, -0.25), "boards", pos="below")
    c.label((1.6, -0.25), rf"e = {E:.2f}", pos="below")
    o = (0.0, RP)
    vin = (K * VPAR, -K * VPERP)
    vout = (K * VPAR, K * VPERP_F)
    tail = (o[0] - vin[0], o[1] - vin[1])
    tip = (o[0] + vout[0], o[1] + vout[1])
    corner_in, corner_out = (tail[0], o[1]), (tip[0], o[1])
    # the components, dashed
    c.arrow(tail, corner_in, color="ink", width=style.CTRL, dash="dashed", label=r"v_\perp", pos="left", at=0.5)
    c.arrow(corner_in, o, color="ink", width=style.CTRL, dash="dashed", label=r"v_\parallel", pos="above", at=0.45)
    c.arrow(o, corner_out, color="ink", width=style.CTRL, dash="dashed", label=r"v_\parallel", pos="above", at=0.55)
    c.arrow(corner_out, tip, color="ink", width=style.CTRL, dash="dashed", label=r"e\, v_\perp", pos="right",
            at=0.5)
    # the velocities
    ph.force(c, tail, vin, rf"{V:.1f}\ \mathrm{{m/s}}", at=0.45, pos="above right")
    ph.force(c, o, vout, r"\mathbf{v}'", at=0.6, pos="above left")
    ph.ball(c, o, RP)
    c.angle(o, tail, (o[0] - 1, o[1]), r"40^\circ", r=26)
    c.angle(o, (o[0] + 1, o[1]), tip, r"\theta'", r=26)
