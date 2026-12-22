"""B1, Chapter 5, fig:bik-eigenvalues, Section 4 (self-stability). The real parts of the eigenvalues of the benchmark
bicycle against the speed, from eq:bik-eigen, with the matrices M, C1, K0 and K2 of Meijaard and others (2007),
table 2, and g = 9.81 m/s^2. Below the speed v_d where two positive real eigenvalues join, both are drawn; above it
the weave curve is the common real part of the complex pair. The capsize and the castering are the two real
eigenvalues. The asserts check the eigenvalues at rest and the weave and capsize speeds, 4.29 and 6.02 m/s."""

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

M = np.array([[80.81722, 2.31941332208709], [2.31941332208709, 0.29784188199686]])
C1 = np.array([[0.0, 33.86641391492494], [-0.85035641456978, 1.68540397397560]])
K0 = np.array([[-80.95, -2.59951685249872], [-2.59951685249872, -0.80329488458618]])
K2 = np.array([[0.0, 76.59734589573222], [0.0, 2.65431523794604]])
G = 9.81
MI = np.linalg.inv(M)
Y0, Y1 = -10.0, 6.0


def eig(v: float) -> np.ndarray:
    a = np.block([[np.zeros((2, 2)), np.eye(2)], [-MI @ (G * K0 + v * v * K2), -MI @ (v * C1)]])
    return np.linalg.eigvals(a)


def modes(v: float):
    """The weave (one or two real parts), the capsize and the castering at the speed v."""
    e = eig(v)
    cx = e[np.abs(e.imag) > 1e-9]
    re = np.sort(e[np.abs(e.imag) <= 1e-9].real)[::-1]
    if len(cx):
        return [cx[0].real], re[0], re[1]
    return [re[0], re[1]], re[2], re[3]


def crossing(f, a: float, b: float) -> float:
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if f(a) * f(m) > 0 else (a, m)
    return (a + b) / 2


V_W = crossing(lambda v: modes(v)[0][0], 3.0, 5.0)
V_C = crossing(lambda v: modes(v)[1], 5.0, 7.0)
V_D = crossing(lambda v: 1.0 if len(modes(v)[0]) == 2 else -1.0, 0.1, 1.5)
assert abs(V_W - 4.2924) < 1e-3 and abs(V_C - 6.0243) < 1e-3 and abs(V_D - 0.684) < 2e-3
assert np.allclose(sorted(eig(0.0).real), [-5.5309, -3.1316, 3.1316, 5.5309], atol=1e-3)

ALT = ("A graph of the real parts of the eigenvalues in inverse seconds, from minus 10 to 6, against the speed v in "
       "metres per second, from 0 to 10. A band between v w at 4.29 and v c at 6.02 is shaded, with dashed edges. "
       "The weave starts as two curves at 3.1 and 5.5 that meet near 0.7 metres per second, then falls as one "
       "curve, crosses zero at v w and reaches about minus 3.7 at 10. The capsize curve starts at minus 3.1, rises, "
       "crosses zero at v c and stays a little above zero. The castering curve starts at minus 5.5 and falls out of "
       "the bottom of the graph near 2.8 metres per second.")


@figure("b1-05-eigenvalues", size=(4.0, 2.6), aspect="auto", alt=ALT)
def eigenvalues(c):
    ph.plot_frame(c, 0, 10, Y0, Y1, x="v", xunit="m/s", y=r"\mathrm{Re}\,\lambda", yunit=r"s^{-1}",
                  xticks=list(range(0, 11, 2)), yticks=[-10, -8, -6, -4, -2, 0, 2, 4, 6])
    c.region([(V_W, Y0), (V_C, Y0), (V_C, Y1), (V_W, Y1)], color="muted")
    for v in (V_W, V_C):
        c.path([(v, Y0), (v, Y1)], color="muted", width=0.6, dash="dashed")
    c.path([(0, 0), (10, 0)], color="ink", width=0.6)
    vs = np.linspace(0, 10, 1001)
    m = [modes(v) for v in vs]
    lo = [(v, w[0][1]) for v, w in zip(vs, m) if len(w[0]) == 2]
    hi = [(v, w[0][0]) for v, w in zip(vs, m) if len(w[0]) == 2]
    one = [(v, w[0][0]) for v, w in zip(vs, m) if len(w[0]) == 1]
    re_d = modes(V_D + 1e-6)[0][0]
    c.curve(hi + [(V_D, re_d)] + one, color="series1")
    c.curve(lo + [(V_D, re_d)], color="series1")
    c.curve([(v, w[1]) for v, w in zip(vs, m)], color="series2")
    c.curve([(v, w[2]) for v, w in zip(vs, m) if w[2] >= Y0], color="series3")
    c.label((2.2, modes(2.2)[0][0]), "weave", math=False, pos="above right", color="series1")
    c.label((1.4, modes(1.4)[1]), "capsize", math=False, pos="below right", color="series2")
    c.label((1.6, -6.3), "castering", math=False, pos="right", color="series3")
    c.label((V_W, Y1), r"v_\mathrm{w}", pos="above")
    c.label((V_C, Y1), r"v_\mathrm{c}", pos="above")
