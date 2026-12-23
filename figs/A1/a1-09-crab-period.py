"""A1, Chapter 9, fig:die-crab-period. The period of the Crab pulsar from 1982 to 2026, from the monthly ephemeris
of Jodrell Bank (lyne1993; data/M1/crab-pulsar-ephemeris, 560 entries from 1982-02-15 to 2026-10-15).

Each entry gives the rotation frequency nu at noon of its date (MJD). The period is P = 1/nu, and its uncertainty
nu_err/nu^2 is at most 11 ps, far too small to draw. The time is t = 2000 + (MJD - 51544.5)/365.25 in Julian years.

(a) P in ms against t, with the straight line of least squares through all 560 points, unweighted (Taylor 1997,
chapter 8): the slope is 13.268 microseconds per year, dP/dt = 4.204e-13. The program checks the slope.
(b) What is left: P minus the line, in microseconds. It is a gentle arch of about 0.3 microseconds with small steps,
because dP/dt itself falls slowly (0.35 % over the record) and the pulsar glitches. The program checks the size of
the residuals.
"""

import os

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _a1_09 import ROOT, YEAR, rows

EPH = rows(os.path.join(ROOT, "data", "M1", "crab-pulsar-ephemeris", "extract", "crab-monthly.csv"))
T = np.array([2000 + (e["mjd"] - 51544.5) / 365.25 for e in EPH])
P = np.array([1e3 / e["nu_hz"] for e in EPH])              # ms
FIT = ph.linear_fit(T, P)
RES = (P - (FIT.intercept + FIT.slope * T)) * 1e3           # microseconds
PDOT = FIT.slope * 1e-3 / YEAR
assert len(EPH) == 560 and EPH[0]["date"] == "1982-02-15" and EPH[-1]["date"] == "2026-10-15"
assert abs(FIT.slope * 1e3 - 13.268) < 0.001, FIT.slope
assert abs(PDOT - 4.204e-13) < 0.001e-13, PDOT
assert 0.08 < float(np.sqrt(np.mean(RES ** 2))) < 0.11 and -0.25 < RES.min() and RES.max() < 0.11

ALT = ("Two plots against the year, from 1982 to 2026. Left: the period of the Crab pulsar in milliseconds, 560 "
       "monthly points that rise steadily from 33.27 to 33.86 and cover a straight line drawn through them. Right: "
       "the points minus the line, in microseconds, on a scale a thousand times finer. They form a low arch from "
       "about minus 0.24 up to plus 0.10 and back down to minus 0.22, with a small step labelled glitch in late 2017.")


@figure("a1-09-crab-period", size=(FULL, 2.2), aspect="auto", alt=ALT)
def crab_period(c):
    years = [1985, 1995, 2005, 2015, 2025]
    fa = ph.Frame(c, (1980, 2030), (33.2, 33.9), box=(0, 0, 3.2, 2.4))
    fa.axes(r"t\ (\mathrm{yr})", r"P\ (\mathrm{ms})", xticks=years, yticks=[33.2, 33.4, 33.6, 33.8],
            grid=False, over=(0.2, 0.15))
    for t, p in zip(T[::3], P[::3]):
        fa.point(t, p, r=0.9)
    fa.curve(lambda t: FIT.intercept + FIT.slope * t, 1980, 2030, color="accent", width=style.CTRL)
    c.text(fa(2012, 33.665), "straight line", pos="above left", gap=3, color="accent")
    c.text(fa(1980, 33.9) + (-0.2, 0.55), "(a)", pos="right", gap=0)

    fb = ph.Frame(c, (1980, 2030), (-0.3, 0.2), box=(5.4, 0, 8.6, 2.4))
    fb.axes(r"t\ (\mathrm{yr})", r"\Delta P\ (\mu\mathrm{s})", xticks=years,
            yticks=[-0.3, -0.2, -0.1, 0, 0.1, 0.2], grid=False, over=(0.2, 0.15))
    c.path([fb(1980, 0), fb(2030, 0)], color="muted", width=style.CTRL, dash="dashed")
    for t, r in zip(T, RES):
        fb.point(t, r, r=0.7)
    c.path([fb(2018.4, -0.015), fb(2020.5, 0.04)], color="ink", width=style.CONSTR)
    c.text(fb(2020.5, 0.04), "glitch", pos="above right", gap=1)
    c.text(fb(1980, 0.2) + (-0.2, 0.55), "(b)", pos="right", gap=0)
