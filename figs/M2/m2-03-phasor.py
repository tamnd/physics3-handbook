"""M2, Chapter 3, fig:rsn-phasor. The equation of motion in the complex plane.

With x = Re(x~ e^{i omega t}) each term of x'' + gamma x' + omega0^2 x = (F0/m) cos(omega t) is the complex amplitude
x~ times a number: omega0^2 x~ (the spring), i gamma omega x~ (the drag), -omega^2 x~ (the inertia). The three arrows,
drawn tip to tail with x~ along the real axis, add up to F0/m. The force leads x~ by the lag delta. Per unit of the
amplitude A and with omega0 = 1: (a) omega = 0.8 omega0, Q = 2: the arrows 1, -0.64 and 0.4 i; delta = 48 degrees.
(b) omega = 1.25 omega0, Q = 2: the arrows 1, -1.5625 and 0.625 i; delta = 132 degrees.
"""

import math

from phb.figlib import FULL, figure, style

CASES = ((0.8, 2.0), (1.25, 2.0))
LAGS = [math.degrees(math.atan2(u / q, 1 - u * u)) for u, q in CASES]
assert [round(d) for d in LAGS] == [48, 132]

ALT = ("Two diagrams in the complex plane. In each, an arrow along the real axis is the spring term omega zero "
       "squared times the complex amplitude. An arrow back along the axis from its tip is the inertia term minus "
       "omega squared times it. An arrow straight up from there is the drag term i gamma omega times it. The arrow "
       "from the origin to the last tip is the force F zero over m. Below resonance the inertia arrow is shorter "
       "than the spring arrow and the force points up and to the right, 48 degrees from the axis. Above resonance "
       "the inertia arrow is longer and the force points up and to the left, 132 degrees from the axis.")


@figure("m2-03-phasor", size=(FULL, 2.3), panels=2, share=True, alt=ALT)
def phasor(*cs):
    for c, (u, q) in zip(cs, CASES, strict=True):
        k, inert, drag = 1.0, -u * u, u / q
        c.segment((-1.0, 0), (1.35, 0), color="muted", width=style.AXIS)
        c.segment((0, -0.15), (0, 0.95), color="muted", width=style.AXIS)
        c.text((1.35, 0), "Re", pos="right", color="mutedtext")
        c.text((0, 0.95), "Im", pos="above", color="mutedtext")
        y = 0.0
        c.arrow((0, y), (k, y), color="series1", width=1.2)
        c.label((k / 2, y), r"\omega_0^2\tilde{x}", pos="below", color="series1")
        e = 0.06                                     # lift the inertia arrow off the axis so both show
        c.arrow((k, e), (k + inert, e), color="series2", width=1.2)
        c.label((k + inert / 4, e), r"-\omega^2\tilde{x}", pos="above", color="series2")
        c.segment((k + inert, 0), (k + inert, e), color="muted", width=style.CONSTR, dash="dotted")
        c.arrow((k + inert, e), (k + inert, e + drag), color="series3", width=1.2)
        c.label((k + inert, e + drag / 2), r"i\gamma\omega\tilde{x}",
                pos="right" if k + inert > 0 else "left", color="series3")
        tip = (k + inert, e + drag)
        c.arrow((0, 0), tip, color="ink", width=1.4)
        c.label((tip[0] / 2, tip[1] / 2), r"F_0/m", pos="above left" if tip[0] > 0 else "above right")
        c.angle((0, 0), (1, 0), tip, label=r"\delta", r=14)
        c.view(-1.05, 1.5, -0.35, 1.05)
        c.caption = rf"$\omega = {u}\,\omega_0$"
