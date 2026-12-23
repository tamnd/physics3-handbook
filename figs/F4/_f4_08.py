"""F4, Chapter 8: the shared numbers and tools of the figures of Sturm-Liouville problems (sections 1 to 4).

- the hanging chain: x up from the lower end, the tension mu g x, the modes S(lam x) with
  S(z) = sum (-z)^k/(k!)^2 (Chapter 10 writes it J0(2 sqrt z)); the top x = L held, so S(lam L) = 0 at
  lam L = 1.44580, 7.61782, 18.72175, 34.76007 (asserted); the chain of the opening has L = 0.80 m and g = 9.81 m/s^2,
  so f = 0.6701, 1.5382, 2.4115 Hz (asserted), and the node of mode 2 is 15.18 cm above the lower end;
- the chain let go from a straight tilt, f(u) = 1 - u with u = x/L: the weights c_n = 1.10802, -0.13978, 0.04548,
  -0.02099 (asserted) and the mean-square errors 0.7342, 0.0556, 0.0098 % of the mean square of f;
- the Rayleigh quotient of the chain, R = int u Y'^2 du / int Y^2 du in units of 1/L, for the trial (1 - u)(1 + a u):
  R(0) = 1.5 (the stiff rod), the least value 1.44603 near a = -0.39 (asserted);
- the string of two densities: T = 4.0 N, a light half of 1.0 g/m on 0 < x < 0.5 m and a heavy half of 4.0 g/m on
  0.5 < x < 1.0 m, so c = 63.246 and 31.623 m/s; the modes sin(k1 x) on the light half and C sin(k2 (L - x)) on the
  heavy half with k2 = 2 k1, theta = k1 a = arctan(sqrt 2), pi - arctan(sqrt 2), pi, ...; f = 19.232, 44.013,
  63.246 Hz (asserted); knot(n, x), the shape of mode n.
"""

from __future__ import annotations

import math

import numpy as np

G = 9.81
L_CH = 0.80


def S(z, terms=80):
    """The series sum (-z)^k/(k!)^2 for an array or a number z."""
    z = np.asarray(z, float)
    t = np.ones_like(z)
    s = np.ones_like(z)
    for k in range(1, terms):
        t = t * (-z) / (k * k)
        s = s + t
    return s


def _root(fun, a, b):
    fa = fun(a)
    for _ in range(100):
        m = (a + b) / 2
        fm = fun(m)
        if (fa < 0) == (fm < 0):
            a, fa = m, fm
        else:
            b = m
    return (a + b) / 2


def _zeros(count):
    out, z, prev = [], 0.05, float(S(0.05))
    while len(out) < count:
        v = float(S(z + 0.01))
        if (v < 0) != (prev < 0):
            out.append(_root(lambda q: float(S(q)), z, z + 0.01))
        z, prev = z + 0.01, v
    return out


Z = _zeros(6)
assert [round(q, 5) for q in Z[:4]] == [1.4458, 7.61782, 18.72175, 34.76007]
F_CH = [math.sqrt(G * q / L_CH) / (2 * math.pi) for q in Z]
assert [round(f, 4) for f in F_CH[:3]] == [0.6701, 1.5382, 2.4115]
assert round(100 * L_CH * Z[0] / Z[1], 2) == 15.18


def chain(n, u):
    """Mode n of the chain, S(lam_n L u), with u = x/L from the lower end; 1 at the lower end."""
    return S(Z[n - 1] * np.asarray(u, float))


_U = np.linspace(0.0, 1.0, 20001)
_TILT = 1 - _U
_NORM = [float(np.trapezoid(chain(n, _U) ** 2, _U)) for n in range(1, 6)]
C_TILT = [float(np.trapezoid(_TILT * chain(n, _U), _U)) / _NORM[n - 1] for n in range(1, 6)]
assert [round(c, 5) for c in C_TILT[:4]] == [1.10802, -0.13978, 0.04548, -0.02099]


def tilt_sum(u, count):
    return sum(C_TILT[n - 1] * chain(n, u) for n in range(1, count + 1))


_MS = float(np.trapezoid(_TILT ** 2, _U))
ERR_TILT = [float(np.trapezoid((_TILT - tilt_sum(_U, k)) ** 2, _U)) / _MS for k in range(1, 6)]
assert [round(100 * e, 4) for e in ERR_TILT[:3]] == [0.7342, 0.0556, 0.0098]


def rayleigh(a):
    """The Rayleigh quotient of the chain, in units of 1/L, for the trial (1 - u)(1 + a u)."""
    y = (1 - _U) * (1 + a * _U)
    yp = -(1 + a * _U) + a * (1 - _U)
    return float(np.trapezoid(_U * yp * yp, _U) / np.trapezoid(y * y, _U))


assert round(rayleigh(0.0), 5) == 1.5
_A = np.linspace(-1.0, 1.0, 2001)
_R = [rayleigh(a) for a in _A]
A_BEST, R_BEST = float(_A[int(np.argmin(_R))]), min(_R)
assert round(R_BEST, 5) == 1.44603 and round(A_BEST, 2) == -0.39

T_KN, MU1, MU2, A_KN, L_KN = 4.0, 1.0e-3, 4.0e-3, 0.5, 1.0
C1, C2 = math.sqrt(T_KN / MU1), math.sqrt(T_KN / MU2)
_AL = math.atan(math.sqrt(2))
THETA = [_AL, math.pi - _AL, math.pi, math.pi + _AL, 2 * math.pi - _AL, 2 * math.pi]
F_KN = [th * C1 / (2 * math.pi * A_KN) for th in THETA]
assert [round(f, 3) for f in F_KN[:3]] == [19.232, 44.013, 63.246]


def knot(n, x):
    """Mode n of the string of two densities: sin(k1 x) on the light half, C sin(k2 (L - x)) on the heavy half."""
    x = np.asarray(x, float)
    k1 = THETA[n - 1] / A_KN
    k2 = 2 * k1
    s = math.sin(k2 * (L_KN - A_KN))
    c = math.sin(k1 * A_KN) / s if abs(s) > 1e-9 else -k1 * math.cos(k1 * A_KN) / (k2 * math.cos(k2 * (L_KN - A_KN)))
    return np.where(x < A_KN, np.sin(k1 * x), c * np.sin(k2 * (L_KN - x)))


H_KN = 5.0e-3


def knot_pluck(n):
    """The weight c_n (in metres) of mode n of the string of two densities pulled aside H_KN at the knot:
    F_T Delta X_n(a)/(omega_n^2 N_n), with Delta = H/a + H/(L - a)."""
    th = THETA[n - 1]
    amp = math.sin(th) / math.sin(2 * th) if n % 3 else -math.cos(th) / (2 * math.cos(2 * th))
    norm = MU1 * A_KN * (0.5 - math.sin(2 * th) / (4 * th))
    norm += MU2 * amp * amp * A_KN * (0.5 - math.sin(4 * th) / (8 * th))
    om = 2 * math.pi * F_KN[n - 1]
    delta = H_KN / A_KN + H_KN / (L_KN - A_KN)
    return T_KN * delta * float(knot(n, A_KN - 1e-12)) / (om * om * norm), norm


C_KN = [knot_pluck(n)[0] for n in range(1, 6)]
assert [round(1e3 * c, 4) for c in C_KN] == [4.4733, 0.8541, 0.0, -0.2432, -0.1438]
_E_KN = 0.5 * T_KN * (H_KN / A_KN) ** 2 * L_KN
SHARE_KN = [0.5 * (2 * math.pi * F_KN[n - 1]) ** 2 * C_KN[n - 1] ** 2 * knot_pluck(n)[1] / _E_KN for n in range(1, 6)]
assert [round(100 * s, 2) for s in SHARE_KN] == [73.05, 13.95, 0.0, 3.97, 2.35]
SHARE_TILT = [Z[n - 1] * C_TILT[n - 1] ** 2 * _NORM[n - 1] / 0.5 for n in range(1, 6)]
assert [round(100 * s, 2) for s in SHARE_TILT] == [95.68, 3.45, 0.57, 0.17, 0.06]


def bead_solve(lam, m, steps=400):
    """X along the chain with a bead of the mass ratio m at the lower end, ((u + m) X')' + lam X = 0 in units of L,
    with X(0) = 1 and X'(0) = -lam (RK4); gives back u and X."""
    h = 1.0 / steps
    x, p = 1.0, -lam * m
    us, xs = [0.0], [1.0]
    u = 0.0
    if m == 0:
        u = 1e-6
        x = float(S(lam * u))
        p = -lam * u * (1 - lam * u / 2)
        h = (1.0 - u) / steps

    def fn(uu, xx, pp):
        return pp / (uu + m), -lam * xx

    for _ in range(steps):
        k1 = fn(u, x, p)
        k2 = fn(u + h / 2, x + h / 2 * k1[0], p + h / 2 * k1[1])
        k3 = fn(u + h / 2, x + h / 2 * k2[0], p + h / 2 * k2[1])
        k4 = fn(u + h, x + h * k3[0], p + h * k3[1])
        x += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        p += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        u += h
        us.append(u)
        xs.append(x)
    return np.array(us), np.array(xs)


def bead_lam(m):
    """The lowest lam L of the chain with a bead of the mass ratio m, by bisection on X(1) = 0."""
    return _root(lambda q: float(bead_solve(q, m)[1][-1]), 0.5, 1.6)


assert [round(bead_lam(m), 5) for m in (0.5, 1.0, 2.0, 10.0)] == [1.18083, 1.11603, 1.06807, 1.01593]


def up_axis(c, f, xat, ticks, name="x", unit="cm", over=0.2):
    """A vertical axis alone, at x = xat of the frame f, with its ticks, their numbers and its name: for a chain
    drawn with the height up the page."""
    from phb.figlib import style

    y0, y1 = f.yr
    top = f(xat, y1) + (0, over)
    c.path([f(xat, y0), top], color="ink", width=style.AXIS, arrow="->")
    for t in ticks:
        c.tick(f(xat, t), (1, 0))
        c.label(f(xat, t), f"{t:g}", pos="left", size="footnotesize", gap=2.6, tick=True)
    c.label(top, f"{name}\\;(\\mathrm{{{unit}}})" if unit else name, pos="right", gap=4)
