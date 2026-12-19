"""E1, Chapter 10, fig:far-coil-pulse. The pulse of emf when the lab magnet falls through a small coil (computed).

The magnet is a point dipole of moment m = 0.80 A m^2 (the lab magnet of the chapter) that moves along the axis of
a coil of N = 100 turns and radius a = 1.0 cm at the steady speed v = 1.0 m/s, so z = v t, with t = 0 when it is in
the middle of the coil (the turns are taken to lie in one plane). The flux of a dipole through one turn is
Phi_B = mu0 m a^2 / (2 (a^2 + z^2)^(3/2)) (dipole_loop_flux of _e1_10). (a) The flux linkage N Phi_B peaks at
mu0 m N / (2a) = 5.03 mWb. (b) The emf -N dPhi_B/dt, computed by finite differences, is negative while the flux grows
(t < 0) and positive after; its peaks are +-0.432 V at t = -+ a/(2v) = -+5 ms.
"""

import numpy as np
from _e1_10 import dipole_loop_flux

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

M, A, NT, V = 0.80, 0.010, 100, 1.0          # A m^2, m, turns, m/s
T = np.linspace(-0.040, 0.040, 8001)         # s, steps of 0.01 ms
FLUX = NT * dipole_loop_flux(M, A, V * T)    # Wb
EMF = -np.gradient(FLUX, T)                  # V
i_lo, i_hi = int(np.argmin(EMF)), int(np.argmax(EMF))
PEAK = FLUX.max()
assert f"{PEAK * 1e3:.1f}" == "5.0" and abs(PEAK * 1e3 - 5.027) < 1e-3
assert f"{-EMF[i_lo]:.2f}" == "0.43" and f"{EMF[i_hi]:.2f}" == "0.43"
assert i_lo < i_hi and round(T[i_lo] * 1e3) == -5 and round(T[i_hi] * 1e3) == 5      # negative first, at -5 ms
assert abs(EMF[i_hi] - 0.4316) < 2e-4

ALT = ("Two graphs against the time t from minus 40 to 40 ms, with t = 0 when the magnet is in the middle of the "
       "coil. (a) The flux linkage N Phi B is a single bump that peaks at 5.0 mWb at t = 0. (b) The emf is a "
       "negative pulse with a peak of minus 0.43 V at minus 5 ms, then a positive pulse with a peak of 0.43 V at "
       "5 ms.")


@figure("e1-10-coil-pulse", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def coil_pulse(a, b):
    ms = T * 1e3
    f = ph.Frame(a, (-40, 40), (0, 6), box=(0, 0, 4.0, 3.0))
    f.axes("t", r"N\Phi_B", "ms", "mWb", xticks=range(-40, 41, 10), yticks=range(0, 7), xat=0, yat=-40)
    f.curve((ms, FLUX * 1e3), color="accent")
    f.point(0, PEAK * 1e3, color="accent")
    a.label(f(0, PEAK * 1e3), r"5.0\ \mathrm{mWb}", pos="right", gap=5)
    a.caption = "flux linkage"

    g = ph.Frame(b, (-40, 40), (-0.5, 0.5), box=(0, 0, 4.0, 3.0))
    g.axes("t", r"\mathcal{E}", "ms", "V", xticks=range(-40, 41, 10), yticks=[-0.4, -0.2, 0, 0.2, 0.4],
           xat=-0.5, yat=-40)
    b.helper(g(-40, 0), g(40, 0))
    g.curve((ms, EMF), color="accent")
    for i, pos in ((i_lo, "left"), (i_hi, "right")):
        g.point(ms[i], EMF[i], color="accent")
        b.helper(g(ms[i], EMF[i]), g(ms[i], -0.5))
        b.label(g(ms[i], EMF[i]), rf"{EMF[i]:.2f}\ \mathrm{{V}}", pos=pos, gap=5)
    b.caption = "emf"
