"""E3, Chapter 8, fig:coh-fade. The fringes of the random-jump model (eq:coh-mean-cos), drawn with a short train so
that the fringes show.

(a) Two equal beams of irradiance I1 each, against the delay tau: I / (2 I1) = 1 + exp(-|tau|/tau0) cos(2 pi nu0 tau),
for nu0 tau from -40 to 40 and tau0 = 10 / nu0 (so 80 fringes over the range and a visibility of exp(-4) = 0.018 at
the ends), y from 0 to 2, with the envelope curves 1 +- exp(-|tau|/tau0) dashed in grey. The curve is sampled at 4001
points (50 to a fringe).
The moving figure coh-wave-trains (interactive, written apart) starts from exactly this picture: nu0 tau from -40 to
40, tau0 = 10 / nu0, I/(2 I1) from 0 to 2, the same curve and the same dashed envelope.

(b) A simulation of the model with a fixed seed (11): one long run of the phase, 10^5 tau0 long, with exponential
times between jumps (mean tau0) and a new uniform phase at each jump (jumps of _e3_08); 10^4 moments t drawn uniform
in it, and for each delay tau/tau0 = 0, 0.25, 0.5, ..., 4 the mean of cos[phi(t + tau) - phi(t)] over the 10^4
pairs (t, t + tau), as dots, against exp(-tau/tau0) as a line. The dots agree with the line to within 0.03
(asserted; the spread expected from 10^4 pairs is under 0.01).
"""

import math

import numpy as np

from _e3_07 import W
from _e3_08 import jumps, phase_at
from phb.figlib import figure, style
from phb.figlib import physics as ph

XM = 40.0                   # nu0 tau
TAU0 = 10.0                 # nu0 tau0
SEED = 11
NPAIR = 10_000
TRUN = 1.0e5                # tau0, the length of the run
TAUS = np.arange(0.0, 4.0 + 1e-9, 0.25)

XS = np.linspace(-XM, XM, 4001)
ENV = np.exp(-np.abs(XS) / TAU0)
IRR = 1 + ENV * np.cos(2 * math.pi * XS)
assert abs(IRR[2000] - 2) < 1e-12 and round(math.exp(-XM / TAU0), 3) == 0.018

_rng = np.random.default_rng(SEED)
_tj, _pj = jumps(_rng, TRUN, 1.0)
_t = _rng.uniform(0.0, TRUN - 5.0, NPAIR)
_p0 = phase_at(_t, _tj, _pj)
MEAN = np.array([np.cos(phase_at(_t + tau, _tj, _pj) - _p0).mean() for tau in TAUS])
assert MEAN[0] == 1.0 and np.all(np.abs(MEAN - np.exp(-TAUS)) < 0.03)

ALT = ("Two graphs. (a) The irradiance of two equal beams over twice the irradiance of one, from 0 to 2, against nu 0 "
       "times the delay tau, from minus 40 to 40, for a mean train length of 10 periods. Fringes swing between 0 and 2 "
       "at tau = 0 and shrink toward 1 on both sides inside two dashed envelope curves, 1 plus and minus e to the "
       "minus absolute tau over tau 0. (b) The mean of the cosine of phi at t plus tau minus phi at t, from 0 to 1, "
       "against tau over tau 0 from 0 to 4: dots from a simulation of the model with ten thousand pairs of moments, "
       "lying on the curve e to the minus tau over tau 0, which falls from 1 toward 0.")


@figure("e3-08-fade", size=(W(1.0), 3.3), panels=2, cols=1, share=False, alt=ALT)
def fade(a, b):
    f = ph.Frame(a, (-XM, XM), (0, 2), box=(0, 0, 6.4, 1.3))
    f.axes(r"\nu_0\tau", r"I/(2I_1)", xticks=[-40, -30, -20, -10, 0, 10, 20, 30, 40], yticks=[0, 1, 2], grid=False,
           yat=-XM)
    f.curve((XS, IRR), color="accent", width=style.CTRL)
    for sgn in (1, -1):
        f.curve((XS, 1 + sgn * ENV), color="muted", width=style.CTRL, dash="dashed")
    a.caption = r"$\tau_0 = 10/\nu_0$"
    g = ph.Frame(b, (0, 4), (0, 1), box=(0, 0, 6.4, 1.3))
    g.axes(r"\tau/\tau_0", r"\langle\cos[\phi(t+\tau)-\phi(t)]\rangle", xticks=[0, 1, 2, 3, 4],
           yticks=[0, 0.5, 1], grid=False)
    xs = np.linspace(0, 4, 201)
    g.curve((xs, np.exp(-xs)), color="accent", width=style.CURVE)
    for tau, m in zip(TAUS, MEAN):
        g.point(float(tau), float(m), color="ink", r=2.0)
    b.label(g(1.2, math.exp(-1.2)), r"e^{-\tau/\tau_0}", pos="above right", color="accent", gap=4)
    b.caption = r"simulation, $10^{4}$ pairs"
