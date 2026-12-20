"""M1, Chapter 12, fig:mars-fit. The ellipse of the data lab lab:mars-orbit, fitted to the positions of Mars.

The data set horizons-mars (data/M1/horizons-mars): 439 positions of Mars from the centre of the Sun, every 5 days from
2019-01-01 to 2025-01-01, from JPL Horizons (DE441). r is the distance in space and theta the angle in the plane of
the ecliptic. The program fits 1/r = C0 + C1 cos theta + C2 sin theta by least squares, as the lab does, and checks
the results that the text gives: a = 1.52369 au, e = 0.09340, the spread of a and e over the three orbits of 687 days,
and the residuals (rms 9200 km, largest 18 700 km). (a) 1/r against theta with the fitted curve. (b) The residuals
r - r_fit in thousands of km against the date.
"""

import math

import numpy as np
from _m1_12 import AU
from _m1_12_mars import fit_orbit, mars

from phb.figlib import FULL, figure, style
from phb.figlib.tikz import MARK

T, X = mars()
R = np.linalg.norm(X, axis=1)
TH = np.arctan2(X[:, 1], X[:, 0])
C, P, E, W, A = fit_orbit(R, TH)
assert len(T) == 439 and abs(A - 1.523693) < 2e-6 and abs(E - 0.093399) < 2e-6 and abs(W - 336.16) < 0.01
RES = (R - 1 / (C[0] + C[1] * np.cos(TH) + C[2] * np.sin(TH))) * AU / 1e6        # thousands of km
assert abs(math.sqrt((RES ** 2).mean()) - 9.21) < 0.05 and abs(np.abs(RES).max() - 18.70) < 0.05
ORB = []
for k in range(3):
    s = (T >= T[0] + 687 * k) & (T < T[0] + 687 * (k + 1))
    ORB.append(fit_orbit(R[s], TH[s])[2:5:2])
ORB = np.array(ORB)
assert ORB[:, 1].std(ddof=1) < 2e-6 and abs(ORB[:, 0].std(ddof=1) - 4.1e-5) < 2e-6
YEAR = 2019 + (T - T[0]) / 365.25           # 2019-01-01 is T[0]; good to a day for the axis

ALT = ("Two graphs. Left: one over r against the angle theta from 0 to 360 degrees. The dots of three orbits of Mars "
       "lie on one smooth wave, highest near 336 degrees, and a thin line through them is the fit. Right: what is "
       "left after the fit, in thousands of kilometres, against the year from 2019 to 2025. The dots follow smooth "
       "waves between about minus 18 and plus 19 thousand kilometres.")


@figure("m1-12-mars-fit", size=(FULL, 2.5), panels=2, share=False, aspect="auto", alt=ALT)
def mars_fit(pa, pb):
    k = 0.14 / 360                          # degrees to plot units, so that both axes of (a) span about 0.14
    pa.view(-50 * k, 400 * k, 0.583, 0.742)
    pa.axes(0, 360 * k, 0.59, 0.73, xlabel=r"\theta\ (^\circ)", ylabel=r"1/r\ (\mathrm{au}^{-1})",
            xticks=[t * k for t in (0, 90, 180, 270, 360)], xticklabels=["0", "90", "180", "270", "360"],
            yticks=(0.60, 0.65, 0.70), yticklabels=["0.60", "0.65", "0.70"], origin=(0, 0.59), over=0.006)
    deg = np.degrees(TH) % 360
    for x, y in zip(deg, 1 / R):
        pa.point((x * k, y), r=0.8, color="accent")
    th = np.radians(np.linspace(0, 360, 361))
    pa.path(np.column_stack([np.linspace(0, 360, 361) * k, C[0] + C[1] * np.cos(th) + C[2] * np.sin(th)]),
            color="ink", width=style.CTRL, layer=MARK)          # over the dots, which hide a line below them
    pa.caption = "the fit"

    pb.view(2018.3, 2025.6, -25, 22)
    pb.axes(2019, 2025, -20, 20, xlabel=r"\text{year}", ylabel=r"r-r_\text{fit}\ (10^3\ \mathrm{km})",
            xticks=(2019, 2021, 2023, 2025), xticklabels=["2019", "2021", "2023", "2025"], yticks=(-20, -10, 0, 10, 20),
            origin=(2019, -20), over=0.25)
    pb.segment((2019, 0), (2025, 0), color="muted", width=style.CONSTR, dash="dashed")
    for x, y in zip(YEAR, RES):
        pb.point((x, y), r=0.8, color="accent")
    pb.caption = "what is left"
