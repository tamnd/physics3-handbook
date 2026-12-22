"""B1, Chapter 5, fig:bik-lab-roll, lab:bik-riderless. A simulated record of the roll rate against the time after the
release, for the releases at 4, 5 and 6 m/s of the sample record. The model: the linear equations of the benchmark
bicycle, eq:bik-benchmark, with the matrices of Meijaard and others (2007), a roll rate of 0.10 rad/s at the release
(a sideways nudge), and a speed that falls at 0.10 m/s^2. These are model values; the record is simulated, not
measured. The dots mark the two peaks of the same sign that the table of the lab gives, and the asserts check them
against the table."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

M = np.array([[80.81722, 2.31941332208709], [2.31941332208709, 0.29784188199686]])
C1 = np.array([[0.0, 33.86641391492494], [-0.85035641456978, 1.68540397397560]])
K0 = np.array([[-80.95, -2.59951685249872], [-2.59951685249872, -0.80329488458618]])
K2 = np.array([[0.0, 76.59734589573222], [0.0, 2.65431523794604]])
G, MI = 9.81, np.linalg.inv(M)
DEC, NUDGE, T_END, DT = 0.10, 0.10, 3.6, 0.0005
TABLE = {4.0: ((1.01, 7.64), (3.24, 34.24)), 5.0: ((0.68, 3.51), (2.16, 1.36)), 6.0: ((0.52, 2.53), (1.62, 0.52))}
COLS = {4.0: "series1", 5.0: "series2", 6.0: "series3"}


def run(v0: float):
    """The time and the roll rate in degrees a second, by the method of Runge and Kutta."""

    def f(s, v):
        q, qd = s[:2], s[2:]
        return np.concatenate([qd, -MI @ (v * C1 @ qd + (G * K0 + v * v * K2) @ q)])

    s, ts, rs = np.array([0.0, 0.0, NUDGE, 0.0]), [], []
    for i in range(int(round(T_END / DT)) + 1):
        t = i * DT
        v = v0 - DEC * t
        ts.append(t)
        rs.append(math.degrees(s[2]))
        k1 = f(s, v)
        k2 = f(s + DT / 2 * k1, v - DEC * DT / 2)
        k3 = f(s + DT / 2 * k2, v - DEC * DT / 2)
        k4 = f(s + DT * k3, v - DEC * DT)
        s = s + DT / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return np.array(ts), np.array(rs)


def peaks(t, r):
    i = [k for k in range(1, len(r) - 1) if abs(r[k]) >= abs(r[k - 1]) and abs(r[k]) > abs(r[k + 1])]
    return [(t[k], r[k]) for k in i]


RUNS = {v0: run(v0) for v0 in TABLE}
DOTS = {}
for v0, (t, r) in RUNS.items():
    pk = peaks(t, r)
    DOTS[v0] = (pk[0], pk[2])
    for (tt, rr), (ta, aa) in zip(DOTS[v0], TABLE[v0]):
        assert abs(tt - ta) < 0.006 and abs(abs(rr) - aa) < 0.006, (v0, tt, rr)
    assert pk[0][1] * pk[2][1] > 0

ALT = ("A graph of the roll rate in degrees per second, from minus 40 to 20, against the time in seconds, from 0 to "
       "3.6, with three simulated curves that start at about 6 degrees per second. The curve for 4 metres per second "
       "swings with a period of about 2.2 seconds and grows: its dotted peaks are at about minus 8 at 1.0 second "
       "and minus 34 at 3.2 seconds. The curve for 5 metres per second swings faster and dies out, with dotted peaks "
       "at minus 3.5 and minus 1.4. The curve for 6 metres per second swings faster still and dies out sooner, with "
       "dotted peaks at minus 2.5 and minus 0.5. Thin lines join the labels 5 and 6 metres per second to their "
       "curves.")


@figure("b1-05-lab-roll", size=(4.0, 2.5), aspect="auto", alt=ALT)
def lab_roll(c):
    ph.plot_frame(c, 0, T_END, -40, 20, x="t", xunit="s", y=r"\dot\phi", yunit=r"^\circ/\mathrm{s}",
                  xticks=[0, 1, 2, 3], yticks=[-40, -20, 0, 20])
    c.path([(0, 0), (T_END, 0)], color="ink", width=0.6)
    for v0, (t, r) in RUNS.items():
        step = 20
        c.curve(list(zip(t[::step], r[::step])), color=COLS[v0])
        for p in DOTS[v0]:
            c.point(p, color=COLS[v0], r=2.0)
    c.label((2.3, 14.0), r"4\ \mathrm{m/s}", pos="right", color=COLS[4.0])
    c.segment((1.42, 2.6), (1.2, 10.0), color="muted", width=0.5)
    c.label((1.2, 10.0), r"5\ \mathrm{m/s}", pos="above", color=COLS[5.0])
    c.segment((0.5, -3.2), (0.35, -14.0), color="muted", width=0.5)
    c.label((0.35, -14.0), r"6\ \mathrm{m/s}", pos="below", color=COLS[6.0])
