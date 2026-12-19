"""M1, Chapter 7, fig:collide-conservation. The discs of fig:collide-snapshot (30 equal smooth hard discs of radius
0.04 L in a square box of side L whose edges wrap around, speed v0 in random directions, seed 6), from the event-driven
simulation collide_discs of _m1_07.py, run twice: with e = 0.9 for 200 collisions, and with e = 1 for as many
collisions as fill the same time. The time is in units of L/v0. (a) The components of the total momentum, divided by
N m v0: the lines are the run with e = 1, the dots every tenth collision of the run with e = 0.9. (b) The total kinetic
energy over its start value, a step at each collision."""

import numpy as np
from _m1_07 import collide_discs

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N, RAD, SEED = 30, 0.04, 6
SOFT = collide_discs(N, RAD, 0.9, 200, SEED)
TEND = float(SOFT["t"][-1])
HARD = collide_discs(N, RAD, 1.0, 400, SEED)
assert HARD["t"][-1] > TEND
CUT = int(np.searchsorted(HARD["t"], TEND))                     # the collisions of the e = 1 run up to TEND
for run in (SOFT, HARD):
    assert np.max(np.abs(run["P"] - run["P"][0])) / N < 1e-9    # the momentum stays (per disc, in units of m v0)
assert np.max(np.abs(HARD["K"] / HARD["K"][0] - 1)) < 1e-9      # e = 1: the kinetic energy stays
P0 = SOFT["P"][0] / N
assert np.allclose(P0, HARD["P"][0] / N) and abs(P0[0] - 0.154) < 0.001 and abs(P0[1] + 0.074) < 0.001
KS = SOFT["K"] / SOFT["K"][0]
assert 0.25 < KS[-1] < 0.35 and np.all(np.diff(KS) <= 1e-12)    # e = 0.9: it falls at each collision, to about 0.31
HALF = float(np.interp(TEND / 2, SOFT["t"], KS))
assert 1 - HALF > 2 * (HALF - KS[-1])                           # it falls more slowly in the second half of the time
assert 2.4 < TEND < 2.6

ALT = ("Two graphs against time for the 30 discs, up to a time of 2.5 in units of the side of the box over the first "
       "speed. (a) The x and y components of the total momentum, divided by 30 times m v0. For e equal to 1 they "
       "are two flat lines at 0.15 and at minus 0.07; for e equal to 0.9 dots lie on the same lines. (b) The total "
       "kinetic energy over its value at the start. For e equal to 1 it is a flat line at 1. For e equal to 0.9 it "
       "is a curve of small steps that falls to about 0.31, fast at first and then more slowly.")

TICKS = [0, 0.5, 1.0, 1.5, 2.0, 2.5]


def steps(t, y):
    """The step graph of a quantity that jumps at the times t[1:] and is flat between them."""
    xs, ys = [t[0]], [y[0]]
    for k in range(1, len(t)):
        xs += [t[k], t[k]]
        ys += [y[k - 1], y[k]]
    return xs, ys


@figure("m1-07-collide-conservation", size=(FULL, 2.4), panels=2, alt=ALT)
def conservation(a, b):
    f = ph.Frame(a, (0, 2.6), (-0.2, 0.25), box=(0, 0, 4.4, 3.2))
    f.axes(r"t\,v_0/L", r"P/(N\,m\,v_0)", xticks=TICKS, yticks=[-0.2, -0.1, 0, 0.1, 0.2], over=0.25)
    th = np.append(HARD["t"][:CUT], TEND)
    for k, name in ((0, "P_x"), (1, "P_y")):
        pk = np.append(HARD["P"][:CUT, k], HARD["P"][CUT - 1, k]) / N
        f.curve((th, pk), color="ink")
        for t, p in zip(SOFT["t"][::10], SOFT["P"][::10, k] / N, strict=True):
            f.point(t, p, color="accent", r=1.3)
        a.label(f(2.6, P0[k]), name, pos="right", gap=2)
    a.label(f(0.1, 0.04), r"\text{line: } e = 1", pos="right", gap=0)
    a.label(f(1.3, 0.04), r"\text{dots: } e = 0.9", pos="right", gap=0, color="accent")
    a.caption = "momentum"

    g = ph.Frame(b, (0, 2.6), (0, 1.1), box=(0, 0, 4.4, 3.2))
    g.axes(r"t\,v_0/L", r"K/K_0", xticks=TICKS, yticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], over=0.25)
    g.curve(steps(list(th), list(np.append(HARD["K"][:CUT], HARD["K"][CUT - 1]) / HARD["K"][0])), color="ink")
    g.curve(steps(list(SOFT["t"]), list(KS)), color="accent")
    b.label(g(1.6, 1.0), "e = 1", pos="below", gap=3)
    b.label(g(1.3, float(np.interp(1.3, SOFT["t"], KS))), "e = 0.9", pos="above right", gap=3, color="accent")
    b.caption = "kinetic energy"
