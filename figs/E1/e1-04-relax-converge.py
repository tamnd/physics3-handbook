"""E1, Chapter 4, fig:pot-relax-converge. How over-relaxation speeds up the solution of Laplace's equation.

A square box of N x N = 39 x 39 free nodes; the top side is held at 1 (that is, 100 V) and the other sides at 0.
The free nodes start at 0. Each sweep updates the red nodes and then the black nodes (a chessboard order) with
V_new = V_old + omega (mean of the four neighbours - V_old); omega = 1 is the Gauss-Seidel method. The count is the
number of sweeps until the largest change in a sweep is below 1e-6. The best factor for the square is
2/(1 + sin(pi/(N + 1))) = 1.854. (a) The count against omega. (b) The largest change in each sweep against the
sweep, on a log scale, for omega = 1 and for the best factor.
"""

import math

import numpy as np
from _e1_04 import pow10

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

N = 39
W_OPT = 2 / (1 + math.sin(math.pi / (N + 1)))
_jj, _ii = np.mgrid[0:N + 2, 0:N + 2]
_INNER = np.zeros((N + 2, N + 2), bool)
_INNER[1:-1, 1:-1] = True
RED = _INNER & ((_ii + _jj) % 2 == 0)
BLACK = _INNER & ((_ii + _jj) % 2 == 1)


def sweeps(omega: float, tol: float = 1e-6):
    """The number of sweeps and the largest change in each sweep."""
    v = np.zeros((N + 2, N + 2))
    v[0, 1:-1] = 1.0
    hist = []
    for n in range(20000):
        ch = 0.0
        for m in (RED, BLACK):
            avg = np.zeros_like(v)
            avg[1:-1, 1:-1] = 0.25 * (v[:-2, 1:-1] + v[2:, 1:-1] + v[1:-1, :-2] + v[1:-1, 2:])
            new = v + omega * (avg - v)
            ch = max(ch, float(np.abs(new - v)[m].max()))
            v = np.where(m, new, v)
        hist.append(ch)
        if ch < tol:
            return n + 1, hist
    raise RuntimeError("no convergence")


OMEGAS = [1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7, 1.75, 1.8, 1.83, 1.85, W_OPT, 1.87, 1.9, 1.93, 1.95, 1.97, 1.98]
COUNTS = [sweeps(w)[0] for w in OMEGAS]
N_GS, H_GS = sweeps(1.0)
N_OPT, H_OPT = sweeps(W_OPT)
assert round(W_OPT, 3) == 1.854
assert N_GS == 1269 and N_OPT == 90                     # the numbers of the text
assert min(COUNTS) == N_OPT

ALT = ("Two graphs. The first shows the number of sweeps against the factor omega from 1 to 2: it falls from 1269 at "
       "omega equal to 1 to a sharp minimum of 90 at omega equal to 1.854, and rises steeply as omega nears 2. The "
       "second shows the largest change in a sweep against the number of sweeps, on a log scale from 1 to one "
       "millionth: for omega equal to 1 it falls slowly along a straight line and reaches one millionth after 1269 "
       "sweeps; for omega equal to 1.854 it falls far faster and reaches one millionth after 90 sweeps.")


@figure("e1-04-relax-converge", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def relax_converge(a, b):
    f = ph.Frame(a, (1.0, 2.0), (0, 1400), box=(0, 0, 3.0, 2.2))
    f.axes(r"\omega", "n", "", "", xticks=[1.0, 1.2, 1.4, 1.6, 1.8, 2.0], yticks=[0, 400, 800, 1200])
    f.curve((OMEGAS, COUNTS), color="accent")
    for w, n in zip(OMEGAS, COUNTS):
        f.point(w, n, color="accent", r=1.5)
    f.point(1.0, N_GS, color="accent")
    a.label(f(1.0, N_GS), "1269", pos="right", size="footnotesize")
    f.point(W_OPT, N_OPT, color="accent")
    a.label(f(1.42, 120), r"\omega = 1.854,\ n = 90", pos="center", size="footnotesize", halo=True)
    a.caption = r"sweeps $n$ to converge"
    g = ph.Frame(b, (0, 1300), (-6.5, 0), box=(0, 0, 3.0, 2.2))
    g.axes("n", "", "", "", xticks=[0, 400, 800, 1200], yticks=[-6, -4, -2, 0],
           yticklabels=[pow10(k) for k in (-6, -4, -2, 0)])
    k1 = np.arange(1, N_GS + 1)
    g.curve((k1, np.log10(H_GS)), color="muted")
    k2 = np.arange(1, N_OPT + 1)
    g.curve((k2, np.log10(H_OPT)), color="accent")
    b.label(g(700, math.log10(H_GS[699])), r"\omega = 1", pos="above right", size="footnotesize", halo=True)
    b.label(g(N_OPT, math.log10(H_OPT[-1])), r"\omega = 1.854", pos="right", color="accent",
            size="footnotesize", halo=True)
    b.text(g(0, 0) + (0.12, 0.3), "change", pos="right", size="footnotesize")
    b.caption = "the largest change in a sweep"
