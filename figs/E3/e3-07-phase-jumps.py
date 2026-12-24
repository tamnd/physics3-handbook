"""E3, Chapter 7, fig:ifr-phase-jumps. A simulation of two ordinary lamps: the phase of each jumps to a new random value
at random times, a mean time tau = 1 apart (the times between jumps drawn from an exponential law, the new phases
uniform in (-pi, pi]), for t from 0 to 20 tau, with a fixed seed.

(a) The phases phi_1 (accent) and phi_2 (ink) as step lines.
(b) cos(delta) for delta = phi_1 - phi_2 (thin, ink), and its running mean (1/t) times the integral of cos(delta)
from 0 to t (accent), which wanders off at first and then settles toward 0: over many jumps the interference term
averages away.
"""

import math

import numpy as np

from _e3_07 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

SEED = 15
T_END = 20.0


def lamp(rng):
    """The jump times (starting with 0) and the phases between them."""
    ts = [0.0]
    while ts[-1] < T_END:
        ts.append(ts[-1] + rng.exponential(1.0))
    ts[-1] = T_END
    phases = math.pi - 2 * math.pi * rng.random(len(ts) - 1)     # in (-pi, pi]
    return np.array(ts), phases


RNG = np.random.default_rng(SEED)
T1, P1 = lamp(RNG)
T2, P2 = lamp(RNG)
TT = np.linspace(0.0, T_END, 8001)
PH1 = P1[np.clip(np.searchsorted(T1, TT, side="right") - 1, 0, len(P1) - 1)]
PH2 = P2[np.clip(np.searchsorted(T2, TT, side="right") - 1, 0, len(P2) - 1)]
COS = np.cos(PH1 - PH2)
RUN = np.concatenate([[COS[0]], np.cumsum(0.5 * (COS[1:] + COS[:-1])) * (TT[1] - TT[0]) / TT[1:]])
assert abs(RUN[-1]) < 0.1 and 12 <= len(P1) <= 30 and 12 <= len(P2) <= 30


def steps(ts, ps):
    xs, ys = [], []
    for k, p in enumerate(ps):
        xs += [ts[k], ts[k + 1]]
        ys += [p, p]
    return np.array(xs), np.array(ys)


ALT = ("Two graphs against time t, from 0 to 20 times the mean time between jumps. (a) The phases phi 1 and phi 2 of "
       "two lamps, each a step line that jumps at random times to a new random value between minus pi and pi. (b) "
       "The cosine of their difference, delta, which jumps between minus 1 and 1, and its running mean, which "
       "swings about at first and then settles toward 0.")


@figure("e3-07-phase-jumps", size=(W(1.0), 2.0), panels=2, share=True, alt=ALT)
def phase_jumps(a, b):
    f = ph.Frame(a, (0, T_END), (-math.pi, math.pi), box=(0, 0, 3.4, 2.0))
    f.axes(r"t/\tau", r"\phi", xticks=[0, 5, 10, 15, 20], yticks=[-math.pi, 0, math.pi],
           yticklabels=[r"-\pi", "0", r"\pi"], xat=-math.pi)
    for ts, ps, col, w in ((T2, P2, "ink", style.VECTOR), (T1, P1, "accent", style.CURVE)):
        f.curve(steps(ts, ps), color=col, width=w)
    a.label(f(T_END, P1[-1]), r"\phi_1", pos="right", color="accent", gap=5)
    a.label(f(T_END, P2[-1]), r"\phi_2", pos="right", gap=5)
    a.caption = "the phases"
    g = ph.Frame(b, (0, T_END), (-1, 1), box=(0, 0, 3.4, 2.0))
    g.axes(r"t/\tau", "", xticks=[0, 5, 10, 15, 20], yticks=[-1, 0, 1], xat=-1)
    g.curve((TT, COS), color="ink", width=style.CTRL)
    g.curve((TT, RUN), color="accent", width=style.CURVE)
    b.label(g(0, 1) + (0, 0.25), r"\cos\delta", pos="right", gap=4)
    b.text(g(T_END, RUN[-1]), "running mean", pos="right", color="accent", gap=5)
    b.caption = "the interference term"
