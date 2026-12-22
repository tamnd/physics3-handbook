"""A1, Chapter 2, fig:ems-exr-lab-data. The simulated shadow record of exr:ems-lab-hcmc: the nine shadow lengths of a
stick 1.000 m tall in Ho Chi Minh City on 15 October 2027, from 11:00 to 12:20, the fitted parabola and its lowest
point, 0.349 m at 11:39.

The record is made as in the calculation script exr.py: the model Sun for Ho Chi Minh City (latitude 10.8231 degrees,
declination -8.4209 degrees, the local noon of Hanoi 11:42:28 moved by the difference of longitude, 106.6297 - 105.8542
degrees, to 11:39:22), the shadow L tan z of L = 1.000 m, plus a normal error of 3 mm from the fixed seed 20271016,
rounded to the millimetre. The program checks it against the table of the exercise and checks the lowest point of
the least squares parabola that the exercise gives.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

PHI, DEC = 10.8231, -8.4209
NOON = 11 + 42 / 60 + 28 / 3600 - (106.6297 - 105.8542) * 4 / 60
L = 1.000
TIMES = np.array([11 + i / 6 for i in range(9)])                  # 11:00 to 12:20


def shadow(t: float) -> float:
    """The length of the shadow at the local time t (hours) for the model Sun, m."""
    H = math.radians(15 * (t - NOON))
    cz = (math.sin(math.radians(PHI)) * math.sin(math.radians(DEC))
          + math.cos(math.radians(PHI)) * math.cos(math.radians(DEC)) * math.cos(H))
    return L * math.tan(math.acos(cz))


READ = np.round(np.array([shadow(t) for t in TIMES]) + np.random.default_rng(20271016).normal(0, 0.003, 9), 3)
TABLE = [0.399, 0.376, 0.358, 0.348, 0.350, 0.355, 0.361, 0.381, 0.397]
assert np.allclose(READ, TABLE, atol=1e-9)

A = np.vstack([TIMES ** 2, TIMES, np.ones_like(TIMES)]).T
CF = np.linalg.lstsq(A, READ, rcond=None)[0]
T0 = -CF[1] / (2 * CF[0])
S0 = CF[2] - CF[1] ** 2 / (4 * CF[0])
assert round(S0, 3) == 0.349 and round(T0 * 60) == 11 * 60 + 39

ALT = ("A graph of the simulated shadow record of the exercise: the length of the shadow of a stick 1.000 metre tall "
       "in Ho Chi Minh City on 15 October 2027, in metres, against the local time. Nine dots from 11:00 to 12:20, "
       "every 10 minutes, fall from 0.399 metres to 0.348 metres at 11:30 and rise again to 0.397 metres. A parabola "
       "fitted to them has its lowest point, 0.349 metres, at 11:39.")


def hm(t: float) -> str:
    """The clock time of t hours as a math label, \\text{11:30}."""
    m = round(t * 60)
    return f"\\text{{{m // 60}:{m % 60:02d}}}"


@figure("a1-02-exr-lab-data", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def exr_lab_data(c):
    x0, x1, y0, y1 = 10.85, 12.5, 0.335, 0.41
    ticks = [11.0, 11 + 20 / 60, 11 + 40 / 60, 12.0, 12 + 20 / 60]
    ph.plot_frame(c, x0, x1, y0, y1, x="", y="s", yunit="m", xticks=ticks, xticklabels=[hm(t) for t in ticks],
                  yticks=[0.34, 0.36, 0.38, 0.40], yticklabels=["0.34", "0.36", "0.38", "0.40"])
    c.text(((x0 + x1) / 2, y0), "local time", pos="below", gap=13)
    ts = np.linspace(10.9, 12.45, 160)
    curve = [(t, CF[0] * t * t + CF[1] * t + CF[2]) for t in ts]
    c.path([p for p in curve if p[1] <= y1 - 0.002], color="accent", width=1.2)            # kept inside the frame
    ph.errorbars(c, TIMES, READ, r=1.9)
    # the lowest point of the parabola, read on the two axes
    c.path([(T0, y0), (T0, S0)], color="muted", width=0.5, dash="dotted")
    c.path([(x0, S0), (T0, S0)], color="muted", width=0.5, dash="dotted")
    c.label((T0, y0), hm(T0), pos="above right", gap=2, halo=True)
    c.label((x0 + 0.02, S0), r"0.349\ \mathrm{m}", pos="above right", gap=2, halo=True)
