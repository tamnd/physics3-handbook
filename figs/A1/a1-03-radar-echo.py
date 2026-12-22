"""A1, Chapter 3, fig:kep-radar-echo. The time a radar echo from Venus would take, from July 2024 to December 2027:
tau = 2 delta / c, with delta the distance of Venus from the Earth on each day at 12:00 UT and the light time of one
astronomical unit, 499.005 s. The delay is least at the inferior conjunctions (4.5 to 4.7 minutes) and greatest at
the superior conjunctions (near 28.8 minutes), when Venus is behind the Sun.

The data: planets-2024-2027.csv of data/A1/horizons-sky (JPL Horizons, DE441), one row a day for Venus.
"""

import numpy as np

import _a1_03 as p3
from phb.figlib import FULL, figure
from phb.figlib import physics as ph

AU_S = 499.005
V = p3.planets("Venus")
JD = np.array([r["jd"] for r in V])
D = np.array([r["delta_au"] for r in V])
TAU = 2 * D * AU_S / 60.0
assert np.all(np.diff(JD) == 1.0)
# the numbers of the text
i, j = D.argmin(), D.argmax()
assert abs(D[i] - 0.2728) < 0.0001 and str(V[i]["date"]) == "2026-10-25"
assert abs(D[j] - 1.7316) < 0.0001 and abs(TAU[j] - 28.8) < 0.05
IC = [e for e in p3.events("Venus", "inferior conjunction") if str(p3.date_of(e["jd_ut"])) == "2025-03-23"]
assert len(IC) == 1 and abs(IC[0]["delta_au"] - 0.2806) < 0.00005 and abs(2 * 0.2806 * 1.496e11 / 2.998e8 - 280.0) < 0.1


def year(t):
    return 2000.0 + (np.asarray(t) - 2451544.5) / 365.25


ALT = ("A graph of the time of a radar echo from Venus, in minutes, against the year, from the middle of 2024 to the "
       "end of 2027. The curve swings between deep narrow dips, near 4.6 minutes, and broad high tops, near 29 "
       "minutes. The dips come at the inferior conjunctions, in March 2025 and October 2026, and the tops at the "
       "superior conjunctions, in January 2026 and August 2027. The curve starts high, a month after the superior "
       "conjunction of June 2024.")


@figure("a1-03-radar-echo", size=(FULL, 2.1), aspect="auto", alt=ALT)
def radar_echo(c):
    f = ph.Frame(c, (2024.5, 2028.0), (0, 34))
    f.axes("", r"\tau", "", "min", xticks=[2025, 2026, 2027, 2028], yticks=[0, 10, 20, 30])
    c.path([f(float(y), t) for y, t in zip(year(JD), TAU)], color="ink", width=1.0)
    k = int(np.argmin(np.where(year(JD) < 2025.6, TAU, 99)))
    c.text(f(float(year(JD[k])), TAU[k]), "inferior conjunction", pos="right", gap=4)
    k2 = int(np.argmax(np.where((year(JD) > 2025.6) & (year(JD) < 2026.5), TAU, 0)))
    c.text(f(float(year(JD[k2])), TAU[k2]), "superior conjunction", pos="above", gap=3)
