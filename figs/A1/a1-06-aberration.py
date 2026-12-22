"""A1, Chapter 6, fig:dst-aberration. The shift of a star across the ecliptic over a year by the aberration of light
(a) and by its parallax (b), for a star near the pole of the ecliptic, at the ecliptic longitude 270 degrees and the
latitude 75 degrees.

(a) The aberration moves the star towards the point to which the Earth moves, 90 degrees west of the Sun, by the
constant of aberration kappa = v/c = 20.49 arcseconds, with v = 2 pi au per sidereal year = 29.78 km/s
(_a1_06.KAPPA). Across the ecliptic the shift is -kappa sin(beta) sin(lambda_sun - lambda), at most 19.8 arcseconds.
(b) The parallax moves it towards the Sun: -varpi sin(beta) cos(lambda_sun - lambda), drawn for varpi = 0.768
arcseconds, the parallax of Proxima Centauri, the largest of any star. The two curves are a quarter of a year apart:
the aberration is greatest near the equinoxes, the parallax near the solstices. The Sun's longitude is that of each
day of 2027 (_a1_06.sun_longitude).
"""

import math

import _a1_06 as k
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

LAM, BETA, VARPI = 270.0, 75.0, 0.768
T0 = k.day_of(2027, 1, 1)
DAYS = list(range(0, 366, 2))
AB = [k.aberration_shift(k.sun_longitude(T0 + t), LAM, BETA)[1] for t in DAYS]
PX = [k.parallax_shift(k.sun_longitude(T0 + t), LAM, BETA, VARPI)[1] for t in DAYS]
A_MAX = KAPPA_B = k.KAPPA * math.sin(math.radians(BETA))
assert abs(max(AB) - A_MAX) < 0.01 and abs(A_MAX - 19.8) < 0.05
T_AB = [DAYS[AB.index(min(AB))], DAYS[AB.index(max(AB))]]
T_PX = [DAYS[PX.index(max(PX))], DAYS[PX.index(min(PX))]]
assert 75 <= T_AB[0] <= 82 and 260 <= T_AB[1] <= 268      # about 20 March and 22 September
assert 168 <= T_PX[0] <= 175 and 350 <= T_PX[1] <= 357    # about 21 June and 21 December
MONTH_STARTS = [k.day_of(2027, m, 1) - T0 for m in range(1, 13)]

ALT = ("Two graphs, one above the other, against the month of the year from January to December. (a) The shift of a "
       "star near the pole of the ecliptic by the aberration of light, a wave between -19.8 and +19.8 arcseconds, "
       "at its extremes in March and in September. (b) The shift of the same star by a parallax of 0.768 arcseconds, "
       "a wave between -0.74 and +0.74 arcseconds, at its extremes in June and in December. The dashed lines mark "
       "the extremes: those of the parallax fall a quarter of a year after those of the aberration.")


def plot(c, ys, ymax, box, ticks, top: bool, extremes):
    f = ph.Frame(c, (0, 365), (-ymax, ymax), box=box)
    f.axes("", "", xticks=MONTH_STARTS, yticks=ticks, xticklabels=[""] * 12, grid=False, xat=-ymax, over=(0.15, 0.12))
    c.path([f(0, 0), f(365, 0)], color="light", width=style.GRID)
    for t in extremes:
        c.path([f(t, -ymax), f(t, ymax)], color="muted", width=style.CTRL, dash="dashed")
    f.curve((DAYS, ys))
    if not top:
        for m in range(12):
            mid = (MONTH_STARTS[m] + (MONTH_STARTS[m + 1] if m < 11 else 365)) / 2
            c.label(f(mid, -ymax), str(m + 1), pos="below", size="footnotesize", gap=2.6, tick=True)
    return f


@figure("a1-06-aberration", size=(WIDE, 2.9), aspect="auto", alt=ALT)
def aberration(c):
    fa = plot(c, AB, 24, (0, 2.0, 4.0, 3.4), [-20, 0, 20], True, T_AB)
    fb = plot(c, PX, 0.9, (0, 0.0, 4.0, 1.4), [-0.5, 0, 0.5], False, T_PX)
    c.text(fa(0, 24), "aberration (″)", pos="above right", gap=4)
    c.text(fb(0, 0.9), "parallax (″)", pos="above right", gap=4)
    c.text(fb(182, -0.9), "month", pos="below", gap=14)
    c.text(fa(365, 24), "(a)", pos="above left", gap=4)
    c.text(fb(365, 0.9), "(b)", pos="above left", gap=4)
