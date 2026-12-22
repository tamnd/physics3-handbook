"""F3, Chapter 13, fig:sod-opening. A tuned circuit and the stations of the medium-wave band.

The power P/P_max = 1 / (1 + Q^2 (f0/f - f/f0)^2) that a circuit with Q = 50 tuned to f0 = 1000 kHz takes from a drive
of fixed strength, from eq:sod-power divided by its peak (accent), against f from 950 to 1050 kHz. Stations of equal
strength every 10 kHz from 960 to 1040 kHz are vertical lines (muted), each with a dot where it meets the curve. The
fractions are 0.5025 and 0.4975 at 1010 and 990 kHz and 0.1027 and 0.0973 at 1030 and 970 kHz (asserted).
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Q, F0 = 50, 1000.0
STATIONS = [960 + 10 * k for k in range(9)]


def power(f: float) -> float:
    return 1 / (1 + Q ** 2 * (F0 / f - f / F0) ** 2)


assert [round(power(f), 4) for f in (1010, 990, 1030, 970)] == [0.5025, 0.4975, 0.1027, 0.0973]

ALT = ("A graph of the power taken by a tuned circuit, in units of its peak, against the frequency from 950 to 1050 "
       "kilohertz. A narrow peak of height 1 stands at 1000 kilohertz. Nine vertical lines mark stations every 10 "
       "kilohertz from 960 to 1040. The curve meets the lines at 1 for the middle station, near one half for its two "
       "neighbours, near one fifth for the next two, near one tenth for the stations 30 kilohertz away and near "
       "0.06 for the outer two.")


@figure("f3-13-opening", size=(FULL, 2.1), alt=ALT)
def opening(c):
    f = ph.Frame(c, (950, 1050), (0, 1.1), box=(0, 0, 4.6, 1.7))
    f.axes("f", "P/P_\\mathrm{max}", "kHz", "", xticks=[950, 960, 970, 980, 990, 1000, 1010, 1020, 1030, 1040, 1050],
           xticklabels=["950", "", "970", "", "990", "", "1010", "", "1030", "", "1050"],
           yticks=[0, 0.5, 1.0], grid=False)
    for s in STATIONS:
        c.segment(f(s, 0), f(s, 1.06), color="muted", width=style.CTRL)
    f.curve(power, 950, 1050, color="accent", n=600)
    for s in STATIONS:
        f.point(s, power(s), r=1.9, color="accent")
