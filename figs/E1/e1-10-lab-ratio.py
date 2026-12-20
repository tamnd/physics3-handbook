"""E1, Chapter 10, fig:far-lab-ratio. The prediction for the lab: the terminal speed of the magnet against 1/(sigma w).

The magnet of the lab: M = 5.9 g, moment mu = 0.80 A m^2. The pipes: 1.00 m long, inner diameter 15.0 mm, wall
w = 1.0 mm, so the middle of the wall is at a = 8.0 mm. The terminal speed of a point dipole (Example far-pipe-speed,
h.pipe_drag [levin2006]): v_t = M g / (45 mu0^2 mu^2 sigma w / (1024 a^4)) = K / (sigma w), K = 5.34e3 S m/s, a line
through the origin. Conductivities: copper pipe 4.9e7 S/m, aluminium 6063 3.2e7 S/m, 6061 2.5e7 S/m, which give 0.11,
0.17 and 0.21 m/s.
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph
from _e1_10 import G, pipe_drag

MASS = 5.9e-3                  # kg
MU = 0.80                      # A m^2
A = 8.0e-3                     # m, the middle of the wall
W = 1.0e-3                     # m, the wall
PIPES = [("copper", 4.9e7, "below right"), ("Al 6063", 3.2e7, "below right"), ("Al 6061", 2.5e7, "below right")]


def speed(sigma):
    """The terminal speed (m/s) in a pipe of conductivity sigma: the drag k v equals the weight M g."""
    return MASS * G / pipe_drag(MU, A, W, sigma)


K = speed(1.0) * W             # v_t = K / (sigma w)
XS = [1e5 / (s * W) for _, s, _ in PIPES]          # 1/(sigma w) in units of 1e-5 S^-1
VS = [speed(s) for _, s, _ in PIPES]
assert abs(K - 5336) < 5                            # the slope of the line, S m/s (5338 with g = 9.81)
assert [f"{v:.2f}" for v in VS] == ["0.11", "0.17", "0.21"]
assert [f"{x:.2f}" for x in XS] == ["2.04", "3.12", "4.00"]
assert all(abs(v - K * x * 1e-5) < 1e-12 for x, v in zip(XS, VS))   # the three points lie on the line

ALT = ("A graph of the terminal speed of the magnet, 0 to 0.25 metres per second, against 1 over sigma w, 0 to 5 in "
       "units of 10 to the minus 5 per siemens. A straight line rises from the origin. Three points lie on it: copper "
       "at 0.11 metres per second, aluminium 6063 at 0.17 and aluminium 6061 at 0.21.")


@figure("e1-10-lab-ratio", size=(WIDE, 2.5), alt=ALT)
def lab_ratio(c):
    f = ph.Frame(c, (0, 5), (0, 0.25), box=(0, 0, 4.0, 2.1))
    f.axes(r"1/(\sigma w)\;(10^{-5}\ \mathrm{S^{-1}})", r"v_\text{t}", "", "m/s", xticks=[0, 1, 2, 3, 4, 5],
           yticks=[0, 0.05, 0.1, 0.15, 0.2, 0.25])
    xmax = 0.25 / (K * 1e-5)
    f.curve(lambda x: K * x * 1e-5, 0, xmax, color="accent", n=2)
    for (name, _, pos), x, v in zip(PIPES, XS, VS):
        f.point(x, v, color="ink", r=2.2)
        c.text(f(x, v), name, pos=pos, gap=4, size="small")
        c.label(f(x, v), rf"{v:.2f}", pos="above left", gap=4)
