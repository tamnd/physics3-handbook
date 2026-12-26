"""E3, Chapter 8, fig:coh-wave-train. Wave trains, the field E over its amplitude E0 against t / tau0, from 0 to 8,
with nu0 tau0 = 5 (five periods in a mean train, so 40 periods over the range).

(a) One atom: E/E0 = sin(2 pi nu0 (t - T0)) for T0 < t < T1, with T0 = 1.5 tau0 and T1 = 6.5 tau0 (25 periods), and
0 before and after.

(b) A simulated model of the light of a lamp, not measured data: the random-jump model of _e3_08 (jumps), with a
fixed seed. E/E0 = cos(2 pi nu0 t + phi(t)), where the phase phi keeps its value between jumps and takes a new
value, uniform in [0, 2 pi), at each jump; the times between jumps are exponential with mean tau0. With the seed 208
there are 6 jumps in the 8 tau0 (at t/tau0 = 0.57, 2.39, 2.91, 3.57, 4.91, 6.85; the nearest two 0.52 tau0 apart and
each phase step more than 0.75 rad, asserted), marked by dots on the wave just after each jump.
"""

import math

import numpy as np

from _e3_07 import W
from _e3_08 import jumps, phase_at
from phb.figlib import figure, style
from phb.figlib import physics as ph

NU = 5.0                    # nu0 tau0
TE = 8.0
T0, T1 = 1.5, 6.5
SEED = 208

TJ, PJ = jumps(np.random.default_rng(SEED), TE, 1.0)
TJ1 = TJ[1:]                # the jumps (the first time is the start)
assert len(TJ1) == 6 and [round(float(t), 2) for t in TJ1] == [0.57, 2.39, 2.91, 3.57, 4.91, 6.85]
assert np.diff(TJ1).min() > 0.5
assert np.abs(np.angle(np.exp(1j * np.diff(PJ)))).min() > 0.75
assert round(NU * (T1 - T0)) == 25

TT = np.linspace(0.0, TE, 3201)
ATOM = np.where((TT > T0) & (TT < T1), np.sin(2 * math.pi * NU * (TT - T0)), 0.0)


def lamp_field(t):
    return np.cos(2 * math.pi * NU * t + phase_at(t, TJ, PJ))


ALT = ("Two graphs, one above the other, of a light field against time t over tau 0, from 0 to 8. (a) One atom: the "
       "field is zero, then a sine wave of constant amplitude starts at t = 1.5 tau 0, runs for 25 periods and stops "
       "at 6.5 tau 0, and the field is zero again. (b) A simulated model of the light of a lamp: a sine wave of the "
       "same amplitude and frequency all the way, whose phase jumps six times at random moments. Dots mark the "
       "jumps; between them the wave keeps its phase.")


@figure("e3-08-wave-train", size=(W(1.0), 2.8), panels=2, cols=1, share=True, alt=ALT)
def wave_train(a, b):
    for c, ys in ((a, ATOM), (b, None)):
        f = ph.Frame(c, (0, TE), (-1, 1), box=(0, 0, 6.4, 1.1))
        f.axes(r"t/\tau_0", r"E/E_0", xticks=list(range(9)), yticks=[-1, 0, 1], grid=False, xat=-1)
        if ys is None:
            # each piece between two jumps as its own path, so the jumps show as gaps in the line
            edges = list(TJ) + [TE]
            for t0, t1 in zip(edges[:-1], edges[1:]):
                ts = TT[(TT >= t0) & (TT <= t1)]
                ts = np.concatenate([[t0], ts, [t1]])
                ph_k = PJ[np.searchsorted(TJ, t0, side="right") - 1]
                f.curve((ts, np.cos(2 * math.pi * NU * ts + ph_k)), color="accent", width=style.VECTOR)
            for t in TJ1:
                f.point(float(t), float(lamp_field(np.array([t]))[0]), color="ink", r=2.0)
        else:
            f.curve((TT, ys), color="accent", width=style.VECTOR)
    a.caption = "one atom"
    b.caption = "simulated model of a lamp"
