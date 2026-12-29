"""R1, Chapter 10, fig:dop-gnss, lab:dop-gnss and ex:dop-gps-shift. Simulated readings, not a measurement, drawn from
a fixed seed.

A phone at latitude 45 degrees, on an Earth that turns once in a sidereal day, logs the rate of change of its
distance to four satellites of GPS for one hour, one reading every 30 s, while each is more than 10 degrees above the
horizon. The orbits are circles of radius 26 562 km at 55 degrees to the equator, with a period of 43 082 s. Each rate
has an error of 0.2 m/s, about the uncertainty that phones give, and the drift of the phone's clock has been taken off.
Across, the time in minutes; up, the rate in m/s, with the Doppler shift at L1, 1575.42 MHz, on the right in kHz:
1 m/s is 5.255 Hz, and a rate away from the phone lowers the frequency. The dotted lines at +-929 m/s are the bound of
ex:dop-gps-shift for an Earth that does not turn.
"""

import math
import random

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

A = 26562e3   # m, radius of the orbit
R = 6371e3    # m, radius of the Earth
N = 2 * math.pi / 43082.0
W = 7.2921159e-5
INC = math.radians(55.0)
LAT = math.radians(45.0)
L1 = 1575.42e6
C = 299792458.0
HZ = L1 / C   # Hz of shift per m/s
assert abs(HZ - 5.255) < 0.001 and abs(A * N - 3874) < 1 and round(929 * HZ) == 4882
# the four orbits: (longitude of the node, position in the orbit at t = 0), in degrees
SATS = [(0, 330), (0, 15), (225, 105), (180, 180)]


def state(t: float, node: float, u0: float):
    """The satellite and the phone at the time t: their positions and velocities in metres and m/s."""
    u, om = math.radians(u0) + N * t, math.radians(node)
    x, y, vx, vy = A * math.cos(u), A * math.sin(u), -A * N * math.sin(u), A * N * math.cos(u)

    def turn(p, q):
        return (p * math.cos(om) - q * math.cos(INC) * math.sin(om), p * math.sin(om) + q * math.cos(INC) * math.cos(om),
                q * math.sin(INC))

    th = W * t
    o = (R * math.cos(LAT) * math.cos(th), R * math.cos(LAT) * math.sin(th), R * math.sin(LAT))
    vo = (-W * o[1], W * o[0], 0.0)
    return turn(x, y), turn(vx, vy), o, vo


def reading(t: float, node: float, u0: float):
    """The elevation in degrees and the rate of change of the distance in m/s."""
    s, vs, o, vo = state(t, node, u0)
    d = [s[i] - o[i] for i in range(3)]
    rho = math.sqrt(sum(v * v for v in d))
    el = math.degrees(math.asin(sum(d[i] * o[i] for i in range(3)) / (rho * R)))
    return el, sum(d[i] * (vs[i] - vo[i]) for i in range(3)) / rho


def simulate(seed: int):
    rng = random.Random(seed)
    tracks = []
    for node, u0 in SATS:
        tracks.append([(t / 60.0, rate + rng.gauss(0.0, 0.2)) for t in range(0, 3601, 30)
                       for el, rate in [reading(t, node, u0)] if el > 10.0])
    return tracks


TRACKS = simulate(10)
# a check of the rate against a difference of distances
s0, _, o0, _ = state(600.0, 0, 15)
s1, _, o1, _ = state(601.0, 0, 15)
rho0 = math.dist(s0, o0)
rho1 = math.dist(s1, o1)
assert abs((rho1 - rho0) - reading(600.5, 0, 15)[1]) < 0.01
ALL = [r for tr in TRACKS for _, r in tr]
assert all(len(tr) > 60 for tr in TRACKS) and max(abs(r) for r in ALL) < 800
assert min(ALL) < -700 and max(ALL) > 700 and min(abs(r) for r in ALL) < 20

X0, X1, Y0, Y1 = 0.0, 60.0, -1000.0, 1000.0
KHZ = [-4, -2, 0, 2, 4]
ALT = ("Simulated readings. A graph of the rate of change of the distance to four satellites, in metres per second "
       "from minus 1000 to 1000, against the time in minutes from 0 to 60, with a second scale on the right for the "
       "Doppler shift in kilohertz, from 4 at the bottom to minus 4 at the top. Four tracks of dots: one starts at 12 "
       "minutes near minus 740, when the satellite rises, and climbs slowly to minus 640; one climbs from minus 490 to minus 90; one "
       "climbs from minus 220 through zero to 140; one starts near 630, rises to 730 and stops at 52 minutes, when "
       "the satellite sets. Two dotted lines at plus and minus 929 lie outside all the dots.")


@figure("r1-10-gnss", size=(FULL, 2.7), aspect="auto", alt=ALT)
def gnss(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1), box=(0.0, 0.0, 3.8, 2.2))
    f.axes("t", r"\dot\rho", "min", "m/s", xticks=[0, 10, 20, 30, 40, 50, 60],
           yticks=[-1000, -500, 0, 500, 1000], yticklabels=["\u22121000", "\u2212500", "0", "500", "1000"],
           grid=False, xat=Y0)
    for y in (-929.0, 929.0):
        c.path([f(X0, y), f(X1, y)], color="ink", width=style.GRID, dash="dotted")
    for tr in TRACKS:
        for t, r in tr:
            f.point(t, r, color="ink", r=1.0, hollow=True)
    c.path([f(X1, Y0), f(X1, Y1)], color="ink", width=style.AXIS)
    for k in KHZ:
        y = -1000.0 * k / HZ
        p, q = f(X1, y), f(X1 + 0.9, y)
        c.path([p, q], color="ink", width=style.AXIS)
        c.text(q, f"{k}".replace("-", "\u2212"), pos="right", gap=2)
    c.text(f(X1, Y1), r"$\Delta f\;(\mathrm{kHz})$", pos="above", gap=4)
