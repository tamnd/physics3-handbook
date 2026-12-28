"""Q1, Chapter 13, fig:sch-barrier. An electron of E = 1.0 eV at a barrier U0 = 2.0 eV high, 0 < x < a.
(a) The real part of the full solution for a = 0.50 nm: exp(ikx) + r exp(-ikx) on the left, C exp(kappa x) +
D exp(-kappa x) inside, t exp(ikx) on the right, with r, C, D, t from the continuity of psi and its slope at 0 and a.
(b) The transmission against a from 0 to 1.2 nm on a logarithmic axis: the exact T = 1/(1 + U0^2 sinh^2(kappa a)/
(4E(U0 - E))) (solid) and eq:sch-tunnel, 16 (E/U0)(1 - E/U0) exp(-2 kappa a) (dashed, cut at T = 1). With x in nm
and E in eV, K2 = 2 m_e/hbar^2 = 26.25 per eV nm^2. The program checks kappa = 5.12 per nm, T(0.5 nm) = 0.0235 and
T(1 nm) = 1.42e-4, and that |r|^2 + |t|^2 = 1.
"""

import cmath
import math

from _q1_01 import H

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs. Graph a: a barrier drawn as a grey block between x equals 0 and x equals 0.5 nanometre. On the "
       "left a wave oscillates with large swings; inside the block a curve falls steeply; on the right a wave with "
       "small swings runs on. Graph b: the transmission on a logarithmic axis from 10 to the minus 6 to 1 against the "
       "width of the barrier from 0 to 1.2 nanometres. A solid curve falls nearly as a straight line, and a dashed "
       "curve lies on it except at the smallest widths, where it rises above.")

HBAR = H / (2 * math.pi)
ME, EV = 9.1093837015e-31, 1.602176634e-19
K2 = 2 * ME * EV / HBAR ** 2 * 1e-18
E, U0, AW = 1.0, 2.0, 0.5
K, KAP = math.sqrt(K2 * E), math.sqrt(K2 * (U0 - E))
assert f"{KAP:.2f}" == "5.12"


def t_exact(a):
    return 1 / (1 + U0 ** 2 * math.sinh(KAP * a) ** 2 / (4 * E * (U0 - E)))


def t_est(a):
    return 16 * E / U0 * (1 - E / U0) * math.exp(-2 * KAP * a)


assert f"{t_exact(0.5):.4f}" == "0.0235" and f"{t_exact(1.0):.2e}" == "1.42e-04"


def solve(a):
    """r, C, D, t for a unit wave from the left, by the transfer of (psi, psi') from the right end back to 0."""
    # On the right psi = t exp(ikx). Take t = 1, step back, then divide by the incident amplitude.
    p, dp = cmath.exp(1j * K * a), 1j * K * cmath.exp(1j * K * a)
    C = (p + dp / KAP) / 2 * math.exp(-KAP * a)
    D = (p - dp / KAP) / 2 * math.exp(KAP * a)
    p0, dp0 = C + D, KAP * (C - D)
    inc = (p0 + dp0 / (1j * K)) / 2
    ref = (p0 - dp0 / (1j * K)) / 2
    return ref / inc, C / inc, D / inc, 1 / inc


R_, C_, D_, T_ = solve(AW)
assert abs(abs(R_) ** 2 + abs(T_) ** 2 - 1) < 1e-12 and abs(abs(T_) ** 2 - t_exact(AW)) < 1e-12


def re_psi(x):
    if x < 0:
        return (cmath.exp(1j * K * x) + R_ * cmath.exp(-1j * K * x)).real
    if x <= AW:
        return (C_ * cmath.exp(KAP * x) + D_ * cmath.exp(-KAP * x)).real
    return (T_ * cmath.exp(1j * K * x)).real


@figure("q1-13-barrier", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def barrier(a, b):
    g = ph.Frame(a, (-2.0, 2.0), (-2.2, 2.2), box=(0, 0, 2.2, 1.7))
    a.path([g(0, -2.2), g(AW, -2.2), g(AW, 2.2), g(0, 2.2)], color=None, closed=True, fill="light")
    g.axes("x", r"\mathrm{Re}\,\psi", "nm", "", xticks=(-2, -1, 0, 1, 2), yticks=(), grid=False, xat=-2.2,
           yat=-2.0)
    a.path([g(-2.0, 0), g(2.0, 0)], color="muted", width=style.CTRL)
    g.curve(re_psi, -2.0, 0, color="accent", width=style.CURVE, n=400)
    g.curve(re_psi, 0, AW, color="accent", width=style.CURVE, n=100)
    g.curve(re_psi, AW, 2.0, color="accent", width=style.CURVE, n=300)
    a.label(g(AW / 2, 1.9), r"U_0", pos="below", size="footnotesize", gap=2)
    a.caption = "the wave"
    h = ph.Frame(b, (0, 1.2), (-6, 0), box=(0, 0, 2.2, 1.7))
    h.axes("a", "T", "nm", "", xticks=(0, 0.4, 0.8, 1.2), yticks=(-6, -4, -2, 0),
           yticklabels=("10^{-6}", "10^{-4}", "10^{-2}", "1"), grid=False)
    h.curve(lambda w: math.log10(t_exact(w)), 0, 1.2, color="accent", width=style.CURVE, n=300)
    w0 = math.log(16 * E / U0 * (1 - E / U0)) / (2 * KAP)        # where the estimate reaches T = 1
    h.curve(lambda w: math.log10(t_est(w)), w0, 1.2, color="ink", width=style.VECTOR, dash="dashed", n=300)
    b.caption = "the transmission"
