"""R1, Chapter 12, fig:eqv-rocket-clocks. The floor and the top of a rocket that keeps its length, and flashes sent up.

An inertial frame, with x and ct in units of c^2/g, where g is the proper acceleration of the floor; x is measured
from the start of the floor. The floor has the world line X^2 - c^2t^2 = 1 with X = x + 1, and the top, higher by
h = 0.5, has X^2 - c^2t^2 = 1.5^2: its proper acceleration is g/1.5 (exr:eqv-long-rocket). Dots mark equal times of
each clock, 0.25 c/g apart: rapidity steps of 0.25 on the floor and 0.25/1.5 at the top. The floor sends a flash at
each of its first four marks. A flash sent at the rapidity phi reaches the top at the rapidity phi + ln 1.5, so
the flashes arrive 0.25 apart in rapidity, 0.375 c/g of the top clock: 1.5 = 1 + gh/c^2 marks of the floor clock.
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

TOP = 1.5            # X of the top, in units of c^2/g; the floor has X = 1
STEP = 0.25          # the time between marks of each clock, in units of c/g
XM, TM = 1.8, 2.3


def floor(phi: float):
    return math.cosh(phi) - 1, math.sinh(phi)


def top(psi: float):
    return TOP * math.cosh(psi) - 1, TOP * math.sinh(psi)


FLASH = [STEP * k for k in range(4)]
ARRIVE = [phi + math.log(TOP) for phi in FLASH]
for phi, psi in zip(FLASH, ARRIVE):
    (x0, t0), (x1, t1) = floor(phi), top(psi)
    assert abs((x1 - x0) - (t1 - t0)) < 1e-12 and t1 < TM and x1 < XM
assert abs(TOP * (ARRIVE[1] - ARRIVE[0]) / STEP - 1.5) < 1e-12

ALT = ("A spacetime diagram with g x over c squared across, from 0 to 1.8, and g t over c up, from 0 to 2.3. Two "
       "curved world lines start upright at the time zero and bend to the right: the floor from 0 and the top "
       "from 0.5, the top bending less. Dots mark equal times of each clock along each line. Four dashed lines "
       "at 45 degrees, the flashes, run from the first four dots of the floor up and to the right to the line of "
       "the top, and they meet it farther apart than the dots of the top clock.")


@figure("r1-12-rocket-clocks", size=(WIDE, 3.0), aspect="auto", alt=ALT)
def rocket_clocks(c):
    f = ph.Frame(c, (0, XM), (0, TM), box=(0, 0, 2.2, 2.8))
    f.axes(r"gx/c^2", r"gt/c", xticks=[0, 0.5, 1.0, 1.5], yticks=[0, 0.5, 1.0, 1.5, 2.0], grid=False)
    n = 200
    ph_f = [math.asinh(TM) * k / n for k in range(n + 1)]
    f.curve(([floor(p)[0] for p in ph_f], [floor(p)[1] for p in ph_f]), color="ink", width=style.CURVE)
    ph_t = [math.asinh(TM / TOP) * k / n for k in range(n + 1)]
    f.curve(([top(p)[0] for p in ph_t], [top(p)[1] for p in ph_t]), color="accent", width=style.CURVE)
    for phi, psi in zip(FLASH, ARRIVE):
        c.arrow(f(*floor(phi)), f(*top(psi)), color="muted", width=style.CONSTR, dash="dashed")
    k = 0
    while floor(STEP * k)[1] <= TM:
        f.point(*floor(STEP * k), r=1.9)
        k += 1
    k = 0
    while top(STEP * k / TOP)[1] <= TM:
        f.point(*top(STEP * k / TOP), color="accent", r=1.9)
        k += 1
    c.text(f(*floor(1.35)), "floor", pos="left", gap=5)
    c.text(f(*top(1.05)), "top", pos="right", gap=5, color="accent")
