"""E1, Chapter 10, fig:far-ring-force. Why the jumping ring floats on an AC coil: the lag of the current in the ring
(computed).

The coil carries I_1 = I_0 cos(wt) at 50 Hz (period 20 ms). The mutual inductance of the coil and the ring is M, so
the emf of the ring is E_2 = -M dI_1/dt = M w I_0 sin(wt). The ring has the resistance R and the self-inductance L,
so its current lags its emf by the angle phi, tan(phi) = wL/R, and I_2 = (M w I_0 / Z) sin(wt - phi) with
Z = R / cos(phi) (Chapter 11). The force on the ring along the axis is F = I_1 I_2 dM/dz, and dM/dz < 0 above the
coil, so F is up (away from the coil) when I_1 I_2 < 0. In units of F_0 = |dM/dz| M w I_0^2 / R,
F/F_0 = -cos(phi) cos(wt) sin(wt - phi), with the mean (1/2) sin(phi) cos(phi). For a ring with no inductance
(phi = 0) the push and the pull are equal and the mean is 0. For wL = R (phi = 45 degrees, a lag of 2.5 ms) the mean
is 0.25, the largest for a given R, and the force is up for most of each period.
(a) I_1, E_2 and I_2 in units of their peaks, for phi = 45 degrees. (b) F/F_0 for phi = 0 and for phi = 45 degrees,
with the means.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PERIOD = 20.0                                   # ms, 50 Hz
T = np.linspace(0, PERIOD, 2001)                # ms
TH = 2 * np.pi * T / PERIOD                     # wt
PHI = np.pi / 4                                 # the lag of the ring current behind its emf


def force(phi):
    """The force on the ring away from the coil, in units of F_0, at the times T."""
    return -np.cos(phi) * np.cos(TH) * np.sin(TH - phi)


F0, F45 = force(0.0), force(PHI)
M0, M45 = F0[:-1].mean(), F45[:-1].mean()       # the means over one period
assert abs(M0) < 1e-12 and abs(M45 - 0.25) < 1e-12
assert abs(M45 - 0.5 * np.sin(PHI) * np.cos(PHI)) < 1e-12
assert all(0.5 * np.sin(p) * np.cos(p) < 0.25 for p in (0.5, 0.7, 0.9, 1.2))   # 45 degrees gives the largest mean
assert abs(F0.max() - 0.5) < 1e-6 and abs(F0.min() + 0.5) < 1e-6                 # push and pull equal at phi = 0
assert abs(F45.max() - (0.25 + np.sqrt(2) / 4)) < 1e-6                           # 0.60 up
assert abs(F45.min() - (0.25 - np.sqrt(2) / 4)) < 1e-6                           # 0.10 down
assert abs(np.mean(F45 < 0) - 0.25) < 0.01      # the force pulls for a quarter of each period
assert abs(PHI / (2 * np.pi) * PERIOD - 2.5) < 1e-12

ALT = ("Two graphs against the time t over one period of 20 ms. (a) The current in the coil is a cosine. The emf of "
       "the ring is a sine, a quarter period later. The current in the ring follows the emf 2.5 ms later. (b) The "
       "force on the ring away from the coil. For a ring with no lag it swings equally up and down about 0, between "
       "minus 0.5 and 0.5. For a lag of 45 degrees it swings between minus 0.10 and 0.60 about a mean of 0.25, and "
       "it pushes for three quarters of the time.")


@figure("e1-10-ring-force", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def ring_force(a, b):
    f = ph.Frame(a, (0, PERIOD), (-1.2, 1.4), box=(0, 0, 4.0, 3.0))
    f.axes("t", "", "ms", "", xticks=range(0, 21, 5), yticks=[-1, 0, 1], xat=-1.2, yat=0)
    a.helper(f(0, 0), f(PERIOD, 0))
    f.curve((T, np.cos(TH)), color="ink", width=style.CURVE)
    f.curve((T, np.sin(TH)), color="muted", width=style.CURVE, dash="dashed")
    f.curve((T, np.sin(TH - PHI)), color="accent")
    a.label(f(PERIOD, 1.0), r"I_1", pos="above left", gap=2)
    a.label(f(5.0, 1.0), r"\mathcal{E}_2", pos="above left", gap=2, color="muted")
    a.label(f(7.5, 1.0), r"I_2", pos="above right", gap=2, color="accent")
    a.caption = "currents"

    g = ph.Frame(b, (0, PERIOD), (-0.8, 0.8), box=(0, 0, 4.0, 3.0))
    g.axes("t", r"F/F_0", "ms", "", xticks=range(0, 21, 5), yticks=[-0.5, 0, 0.25, 0.5], xat=-0.8, yat=0)
    b.helper(g(0, 0), g(PERIOD, 0))
    g.curve((T, F0), color="ink", width=style.CURVE, dash="dashed")
    g.curve((T, F45), color="accent")
    b.segment(g(0, M45), g(PERIOD, M45), color="accent", width=style.CTRL, dash="dotted")
    b.text(g(PERIOD, M45), "mean", pos="right", gap=2, size="small")
    b.label(g(12.5, -0.5), r"\varphi = 0", pos="below", gap=2)
    b.label(g(13.75, 0.6), r"\varphi = 45^\circ", pos="above", gap=2, color="accent")
    b.caption = "force"
