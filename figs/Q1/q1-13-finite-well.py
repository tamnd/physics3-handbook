"""Q1, Chapter 13, fig:sch-finite-well. An electron in a well 1.0 nm wide (0 < x < 1 nm) with walls 5.0 eV high.
With x in nm and E in eV, k = sqrt(K2 E) inside and kappa = sqrt(K2 (U0 - E)) in the walls, K2 = 2 m_e/hbar^2 =
26.25 per eV nm^2. With u = x - 0.5 nm and a = 0.5 nm the even states obey kappa = k tan(ka) and the odd ones
kappa = -k cot(ka); bisection finds the four levels. Each wave is drawn on its level with the height 0.33 eV.
The short dashed lines are the box levels n^2 pi^2/(K2 L^2). The program checks the levels printed in the text.
"""

import math

from _q1_01 import H

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

ALT = ("A well drawn as a grey floor between x equals 0 and x equals 1 nanometre, with grey walls of height 5 "
       "electronvolts on both sides. Four horizontal lines inside the well mark the levels 0.27, 1.08, 2.38 and 4.06 "
       "electronvolts. On each line sits a wave with 0, 1, 2 and 3 nodes that does not end at the walls but runs into "
       "them and dies away there. Short dashed lines next to the right wall mark the box levels 0.38, 1.50, 3.38 and "
       "6.02 electronvolts, the last one above the top of the walls.")

HBAR = H / (2 * math.pi)
ME, EV = 9.1093837015e-31, 1.602176634e-19
K2 = 2 * ME * EV / HBAR ** 2 * 1e-18
U0, A = 5.0, 0.5
assert f"{K2:.2f}" == "26.25"


def match(E, even):
    k, kap = math.sqrt(K2 * E), math.sqrt(K2 * (U0 - E))
    return kap * math.cos(k * A) - k * math.sin(k * A) if even else kap * math.sin(k * A) + k * math.cos(k * A)


def bisect(f, lo, hi):
    flo = f(lo)
    for _ in range(60):
        m = (lo + hi) / 2
        if (f(m) > 0) == (flo > 0):
            lo, flo = m, f(m)
        else:
            hi = m
    return (lo + hi) / 2


def levels():
    out, n, Es = [], 4000, [U0 * (i + 0.5) / 4000 for i in range(4000)]
    for even in (True, False):
        for e0, e1 in zip(Es, Es[1:]):
            k0, k1 = math.sqrt(K2 * e0) * A, math.sqrt(K2 * e1) * A
            if math.floor(k0 / (math.pi / 2)) != math.floor(k1 / (math.pi / 2)):
                continue                                    # skip the poles of tan and cot
            if (match(e0, even) > 0) != (match(e1, even) > 0):
                out.append((bisect(lambda e: match(e, even), e0, e1), even))
    return sorted(out)


LEV = levels()
assert len(LEV) == 4 and [f"{e:.3f}" for e, _ in LEV] == ["0.272", "1.077", "2.379", "4.059"]
BOX = [n * n * math.pi ** 2 / K2 for n in (1, 2, 3, 4)]
assert [f"{e:.3f}" for e in BOX] == ["0.376", "1.504", "3.384", "6.016"]
assert all(e < b for (e, _), b in zip(LEV, BOX))


def psi(x, E, even):
    k, kap, u = math.sqrt(K2 * E), math.sqrt(K2 * (U0 - E)), x - A
    if abs(u) <= A:
        return math.cos(k * u) if even else math.sin(k * u)
    edge = math.cos(k * A) if even else math.sin(k * A)
    s = 1.0 if (even or u > 0) else -1.0
    return s * edge * math.exp(-kap * (abs(u) - A))


S = 0.33
X0, X1 = -0.6, 1.6


@figure("q1-13-finite-well", size=(WIDE, 2.9), alt=ALT)
def finite_well(c):
    g = ph.Frame(c, (X0, X1), (0, 6.6), box=(0, 0, 2.9, 2.4))
    for xa, xb in ((X0, 0), (1, X1)):
        c.path([g(xa, 0), g(xb, 0), g(xb, U0), g(xa, U0)], color=None, closed=True, fill="light")
    c.path([g(X0, U0), g(0, U0), g(0, 0), g(1, 0), g(1, U0), g(X1, U0)], color="ink", width=style.VECTOR)
    g.axes("x", "E", "nm", "eV", xticks=(0, 0.5, 1), yticks=(0, 1, 2, 3, 4, 5, 6), grid=False, yat=X0)
    for (E, even), n in zip(LEV, (1, 2, 3, 4)):
        top = max(abs(psi(0.5 + i / 400 - 0.5, E, even)) for i in range(401))
        c.path([g(X0, E), g(X1, E)], color="muted", width=style.CTRL, dash="dashed")
        g.curve(lambda x, E=E, even=even, top=top: E + S * psi(x, E, even) / top, X0, X1, color="accent",
                width=style.CURVE, n=600)
        c.label(g(X1, E), rf"\psi_{n}", pos="right", size="footnotesize", gap=3)
    for b in BOX:
        c.path([g(1.0, b), g(1.22, b)], color="ink", width=style.VECTOR, dash="dashed")
    c.label(g(-0.3, U0), r"U_0", pos="above", size="footnotesize", gap=2)
