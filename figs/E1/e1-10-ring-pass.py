"""E1, Chapter 10, fig:far-ring-pass. The current in a ring and the force on a magnet that passes through it
(computed).

A small magnet (a point dipole of moment m) moves at a steady speed v along the axis of a ring of radius a and
resistance R. The time t is zero when the magnet is at the centre of the ring, and s = vt/a. The self-inductance of
the ring is left out. The flux through the ring is Phi_B = mu0 m a^2 / (2 (a^2 + z^2)^(3/2)) (dipole_loop_flux of
_e1_10), so the current I = -(dPhi_B/dt)/R goes as -s/(1 + s^2)^(5/2): one sign while the magnet comes near and the
other sign while it goes away. The heat I^2 R is the work of the force on the magnet, F v, so the force against the
motion is F = I^2 R / v, which goes as s^2/(1 + s^2)^5 and never changes sign. Both are drawn in units of their
peaks. Both peaks are at s = -+1/2, and the force is zero at s = 0, where the current changes sign.
"""

import numpy as np
from _e1_10 import dipole_loop_flux

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

S = np.linspace(-3, 3, 6001)                  # vt/a
FLUX = dipole_loop_flux(1.0, 1.0, S, mu0=1.0)  # a = 1, v = 1: the flux in units of mu0 m / a
CUR = -np.gradient(FLUX, S)                   # the current, in units of mu0 m v / (a^2 R)
FORCE = CUR ** 2                              # the force against the motion, in units of (mu0 m)^2 v / (a^4 R)
I_PK, F_PK = np.abs(CUR).max(), FORCE.max()
i_lo, i_hi = int(np.argmin(CUR)), int(np.argmax(CUR))
f_lo, f_hi = int(np.argmax(FORCE[:3000])), 3000 + int(np.argmax(FORCE[3000:]))
assert abs(S[i_lo] + 0.5) < 2e-3 and abs(S[i_hi] - 0.5) < 2e-3          # current: negative peak first
assert abs(S[f_lo] + 0.5) < 2e-3 and abs(S[f_hi] - 0.5) < 2e-3          # force: two peaks at the same times
assert np.all(FORCE >= 0) and FORCE[3000] < 1e-12                       # the force never helps the motion
assert np.allclose(CUR, 3 * S / (2 * (1 + S ** 2) ** 2.5), atol=1e-5)    # -dPhi/ds in closed form
assert abs(F_PK / I_PK ** 2 - 1) < 1e-12

ALT = ("A graph against v t over a, from minus 3 to 3, where t = 0 is the instant when the magnet is at the centre "
       "of the ring. The current in the ring, in units of its peak, is a negative pulse with its peak at minus one "
       "half, then a positive pulse with its peak at one half. The force on the magnet against its motion, in units "
       "of its peak, has two positive bumps at the same two times and is zero at t = 0.")


@figure("e1-10-ring-pass", size=(WIDE, 2.4), alt=ALT)
def ring_pass(c):
    f = ph.Frame(c, (-3, 3), (-1.2, 1.2), box=(0, 0, 4.8, 2.4))
    f.axes(r"vt/a", "", xticks=[-3, -2, -1, 0, 1, 2, 3], yticks=[-1, -0.5, 0, 0.5, 1], xat=-1.2, yat=-3)
    c.helper(f(-3, 0), f(3, 0))
    for x in (-0.5, 0.5):
        c.segment(f(x, -1.2), f(x, 1.2), color="muted", width=style.CTRL, dash="dotted")
    f.curve((S, CUR / I_PK), color="ink", width=style.CURVE, dash="dashed")
    f.curve((S, FORCE / F_PK), color="accent")
    c.label(f(-1.05, -0.62), r"I/I_\text{max}", pos="left", gap=2)
    c.label(f(1.0, 0.62), r"F/F_\text{max}", pos="right", gap=2, color="accent")
    c.text(f(-1.9, 0.55), "comes near", pos="center", size="small")
    c.text(f(1.9, -0.55), "goes away", pos="center", size="small")
