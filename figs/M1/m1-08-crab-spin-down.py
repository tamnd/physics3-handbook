"""M1, Chapter 8, fig:crab-spin-down. The monthly ephemeris of the Crab pulsar of Jodrell Bank (refs/lyne1993.yaml), 560
entries from 1982-02-15 to 2026-10-15 (data/M1/crab-pulsar-ephemeris). (a) The period T = 1/f in ms against the year:
33.2677 ms to 33.8603 ms. (b) The size of the rate, -fdot, in 1e-10 Hz/s against the year: it falls from 3.810 to
3.658, with small steps at the glitches of 1989, 2004 and 2017. The uncertainties (f below 1e-8 Hz, fdot below 2e-13
Hz/s) are far smaller than the dots."""

from _m1_08 import CRAB_GLITCHES, Frame, crab

from phb.figlib import WIDE, figure, style

YEAR, F, FD = crab()
T = [1000 / f for f in F]
assert len(F) == 560 and abs(T[0] - 33.2677) < 1e-4 and abs(T[-1] - 33.8603) < 1e-4
assert abs(FD[0] + 3.8101e-10) < 1e-14 and abs(FD[-1] + 3.6576e-10) < 1e-14
SLOPE = (T[-1] - T[0]) * 1e-3 / ((YEAR[-1] - YEAR[0]) * 365.25 * 86400)
assert abs(SLOPE - 4.205e-13) < 2e-15

ALT = ("Two graphs against the year, from 1982 to 2026, each with 560 monthly dots of the Crab pulsar. (a) The period "
       "in milliseconds rises almost on a straight line from 33.27 in 1982 to 33.86 in 2026. (b) The rate of fall of "
       "the frequency, in units of ten to the minus 10 hertz per second, falls slowly from 3.81 to 3.66, with "
       "small sudden jumps at the glitches of 1989, 2004 and 2017, marked by short lines.")


@figure("m1-08-crab-spin-down", size=(WIDE, 2.0), alt=ALT)
def spin_down(c):
    fa = Frame(c, (1980, 2030), (33.2, 33.9), (0, 0, 2.7, 2.4))
    fa.axes(xlabel="", ylabel=r"T\ (\mathrm{ms})", xticks=(1990, 2000, 2010, 2020), yticks=(33.3, 33.5, 33.7, 33.9),
            xat=33.2)
    for y, t in zip(YEAR, T):
        c.point(fa(y, t), r=0.6, color="accent")
    c.label(fa(2030, 33.2), r"\mathrm{year}", pos="below right", size="footnotesize")
    c.text((-0.6, 2.95), "(a)", pos="right")
    x0 = 4.0
    fb = Frame(c, (1980, 2030), (3.6, 3.85), (x0, 0, x0 + 2.7, 2.4))
    fb.axes(xlabel="", ylabel=r"-\dot f\ (10^{-10}\ \mathrm{Hz/s})", xticks=(1990, 2000, 2010, 2020),
            yticks=(3.65, 3.7, 3.75, 3.8, 3.85), xat=3.6)
    for y, fd in zip(YEAR, FD):
        c.point(fb(y, -fd * 1e10), r=0.6, color="accent")
    for g in CRAB_GLITCHES:
        yr = int(g[:4]) + (int(g[5:]) - 0.5) / 12
        c.segment(fb(yr, 3.6), fb(yr, 3.625), color="ink", width=style.VECTOR)
    c.label(fb(2030, 3.6), r"\mathrm{year}", pos="below right", size="footnotesize")
    c.text((x0 - 0.6, 2.95), "(b)", pos="right")
