"""S14, Chapter 13, fig:nla-lab-track (sec:nla-atwood-lab). The position y (down, from the top of the metre stick)
of the cap of bottle 2 against the time t from the first frame after the release, for the first run of the lightest
pair (0.950 and 1.050 kg, 38 points) and of the heaviest pair (0.750 and 1.250 kg, 16 points) of
lab:nla-atwood-bottles (SIMULATED, RUNS and FITS of _s14_13d): one point each 0.05 s until the cap has fallen 0.75 m.
Each curve is the least-squares fit y = A t^2 + B t + C to its points: A = 0.2004 and 1.1679 m/s^2, so a = 2A = 0.40
and 2.34 m/s^2 (the first runs of the table).
"""

from _s14_13d import FITS, RUNS

from phb.figlib import figure, style
from phb.figlib import physics as ph

LIGHT, HEAVY = RUNS[0][0], RUNS[4][0]
FL, FH = FITS[0][0], FITS[4][0]
assert len(LIGHT[0]) == 38 and len(HEAVY[0]) == 16
assert f"{2 * FL[0]:.2f} {2 * FH[0]:.2f}" == "0.40 2.34"

ALT = ("A graph of the position y of the cap in metres, from 0 to 0.8, against the time t in seconds, from 0 to 2. "
       "Two rows of dots start near zero and curve upward, each along a smooth fitted curve that bends more and "
       "more steeply. The row marked heaviest pair has 16 dots and reaches about 0.7 m at 0.75 s. The row marked "
       "lightest pair has 38 dots and reaches about 0.7 m at 1.85 s. The dots lie on their curves.")


def quad(f):
    return lambda t, f=f: f[0] * t * t + f[1] * t + f[2]


@figure("s14-13-lab-track", size=(4.6, 2.5), aspect="auto", alt=ALT)
def lab_track(c):
    f = ph.Frame(c, (0, 2.1), (0, 0.85))
    tt = [0, 0.5, 1.0, 1.5, 2.0]
    yt = [0, 0.2, 0.4, 0.6, 0.8]
    f.axes("t", "y", "s", "m", xticks=tt, yticks=yt, xticklabels=[f"{t:.1f}" if t else "0" for t in tt],
           yticklabels=[f"{y:.1f}" if y else "0" for y in yt], over=(0.1, 0.06))
    for (ts, ys), fit, col in ((LIGHT, FL, "accent"), (HEAVY, FH, "ink")):
        f.curve(quad(fit), 0, ts[-1], color=col, width=style.CTRL)
        for t, y in zip(ts, ys):
            c.point(f(t, y), color=col, r=1.5)
    c.text(f(0.52, quad(FH)(0.52)), "heaviest pair", pos="left", gap=7)
    c.text(f(1.35, quad(FL)(1.35)), "lightest pair", pos="below right", gap=5, color="accent")
