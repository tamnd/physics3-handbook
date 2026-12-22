"""E3, Chapter 2, fig:rfr-pulse (eq:rfr-pulse-spread). Schematic, not to scale.

(a) A short length L of step-index fibre: the ray along the axis, and the steepest ray that the core keeps, drawn at
theta' = 25 degrees (the real angle for n1 = 1.480 and n2 = 1.460 is 9.4 degrees, asserted, with cos(theta') = n2/n1)
so that its zig-zag reads; its path is L/cos(theta') for the length L.
(b) Power against time, no numbers on the axes: a Gaussian input pulse (width 0.18 units) and the output pulse, the
same pulse spread evenly over the time Delta t = 1.4 units (the arrivals of the rays between the axial and the steepest
one), so its height falls to about a third with the same area (asserted); the width Delta t is marked.
(c) A graded fibre: the index falls from the axis outward, drawn as five bands of lighter shade; three rays on sine
paths of amplitudes 0.44, 0.26 and -0.36 units (the core radius is 0.5) with one period P = 2.8 units, so that all
cross the axis at the same points, x = 0, 1.4, 2.8 and 4.2.
For the 1 km fibre of ex:rfr-fibre-1km the spread is Delta t = 67.6 ns (asserted).
"""

import math

import numpy as np

from _e3_02 import W, mark, ray
from phb.figlib import figure, style
from phb.figlib import physics as ph

N1, N2, C0 = 1.480, 1.460, 2.998e8
assert round(90 - math.degrees(math.asin(N2 / N1)), 1) == 9.4
assert round(1000 * N1 * (N1 - N2) / (N2 * C0) * 1e9, 1) == 67.6

A_CORE, B_CLAD, XL = 0.5, 0.8, 4.2
TD = 25.0                                       # the steepest kept ray, as drawn

# (b) the pulses
T_IN, SIG, T1, DT = 0.9, 0.18, 2.9, 1.4
H_OUT = SIG * math.sqrt(2 * math.pi) / DT


def p_in(t):
    return math.exp(-0.5 * ((t - T_IN) / SIG) ** 2)


def p_out(t):
    phi = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))  # noqa: E731
    return H_OUT * (phi((t - T1) / SIG) - phi((t - T1 - DT) / SIG))


_TS = np.linspace(0, 6, 6001)
assert abs(sum(p_in(t) for t in _TS) - sum(p_out(t) for t in _TS)) * (_TS[1] - _TS[0]) < 1e-6
assert 0.3 < H_OUT < 0.35

# (c) the graded fibre
P_GR = 2.8
A_GR = (0.44, 0.26, -0.36)
assert all(abs(a) < A_CORE for a in A_GR)

ALT = ("Three drawings. (a) A short piece of fibre in section, a darker core between two lighter bands of cladding. "
       "One ray runs straight along the axis. A second ray leaves the same point at the angle theta prime and "
       "zig-zags between the walls of the core, so its path is longer; the length L of the fibre is marked below. "
       "(b) A graph of power against time. A narrow tall pulse goes in; later a wider and lower pulse comes out, its "
       "width marked delta t. (c) A graded fibre: the core is shaded darkest on the axis and lighter outward in "
       "bands. Three rays follow smooth wave-like paths of different heights, and all of them cross the axis at the "
       "same points.")


def fibre_bands(c, ks):
    c.region([(0, -B_CLAD), (XL, -B_CLAD), (XL, B_CLAD), (0, B_CLAD)], color="muted", k=0.95)
    n = len(ks)
    for i, k in enumerate(ks):                  # from the outside in, darker towards the axis
        h = A_CORE * (n - i) / n
        c.region([(0, -h), (XL, -h), (XL, h), (0, h)], color="muted", k=k)
    for y in (B_CLAD, -B_CLAD):
        c.segment((0, y), (XL, y), color="ink", width=style.VECTOR)
    c.segment((0, -B_CLAD), (0, B_CLAD), color="ink", width=style.VECTOR)


@figure("e3-02-pulse", size=(W(1.0), 2.0), panels=3, share=False, alt=ALT)
def pulse(a, b, c):
    # (a) two paths
    a.view(-0.3, XL + 0.3, -1.45, 1.05)
    fibre_bands(a, (0.74,))
    for y in (A_CORE, -A_CORE):
        a.segment((0, y), (XL, y), color="ink", width=style.CTRL)
    ray(a, (0, 0), (XL, 0), width=style.VECTOR, at=0.8)
    k = math.tan(math.radians(TD))
    x, s, pts = 0.0, 1, [np.array([0.0, 0.0])]
    while True:
        xn = x + (A_CORE if x == 0 else 2 * A_CORE) / k
        if xn >= XL:
            pts.append(np.array([XL, pts[-1][1] + s * k * (XL - x)]))
            break
        pts.append(np.array([xn, s * A_CORE]))
        x, s = xn, -s
    for p, q in zip(pts[:-1], pts[1:], strict=True):
        ray(a, p, q, width=style.VECTOR, at=0.3)
    mark(a, (0, 0), (1, 0), pts[1], r"\theta'", r=22)
    ph.dimension(a, (0, -B_CLAD), (XL, -B_CLAD), "L", offset=-0.3)
    a.caption = "two paths in a step-index fibre"

    # (b) the pulse spreads
    f = ph.Frame(b, (0, 6), (0, 1.15), box=(0.0, 0.0, 4.2, 2.4))
    f.axes("", "", xticks=(), yticks=(), grid=False)
    ts = np.linspace(0, 6, 601)
    f.curve((ts, [p_in(t) for t in ts]))
    f.curve((ts, [p_out(t) for t in ts]))
    yd = H_OUT + 0.17
    for t in (T1, T1 + DT):
        b.segment(f(t, 0.0), f(t, yd + 0.05), color="muted", width=style.CONSTR, dash="dashed")
    ph.dimension(b, f(T1, yd), f(T1 + DT, yd), r"\Delta t")
    b.text(f(T_IN + 0.15, 0.95), "in", pos="right")
    b.text(f(T1 + DT + 0.25, H_OUT), "out", pos="right")
    b.text(f(6, 0) + (0.25, 0), "time", pos="below left")
    b.text(f(0, 1.15) + (0, 0.25), "power", pos="right")
    b.caption = "a pulse spreads"

    # (c) the graded fibre
    c.view(-0.3, XL + 0.3, -1.45, 1.05)
    fibre_bands(c, (0.88, 0.82, 0.76, 0.70, 0.64))
    c.segment((0, 0), (XL, 0), color="muted", width=style.CONSTR, dash="dash dot")
    xs = np.linspace(0, XL, 241)
    for amp in A_GR:
        c.curve(np.stack([xs, amp * np.sin(2 * math.pi * xs / P_GR)], axis=1), width=style.VECTOR)
        x0 = 0.75 * P_GR                    # an arrow head at a crest, where the paths are apart
        c.arrow((x0 - 0.05, -amp), (x0 + 0.05, -amp), color="accent", width=style.VECTOR)
    c.caption = "a graded fibre"
