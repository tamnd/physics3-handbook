"""F4, Chapter 2, fig:ctr-opening. Dispersion, absorption and the poles of a response.

(a) A prism with an apex angle of 60 degrees and a ray of white light that meets its left face at 50 degrees from the
normal. The two rays that leave are traced with Snell's law for the indices 1.50 (red, accent) and 1.56 (blue, ink),
a spread wider than that of glass so that it shows; the blue ray turns through 42.55 degrees and the red one through
37.21 degrees (asserted). (b) The index n (ink) and the extinction index kappa (accent) of the model medium of
eq:ctr-opening-response, n - i kappa = sqrt(1 + chi), with omega_p = 0.6 omega_0 and gamma = 0.05 omega_0, for
0 <= omega/omega_0 <= 2: n rises from 1.166 at omega = 0 to its peak 1.799 at 0.964 omega_0 and falls to 0.420 at
1.136 omega_0; kappa has its peak 1.278 near omega_0 (asserted). (c) The plane of a complex omega/omega_0 with the
two poles of chi, the zeros of omega_0^2 - omega^2 + 2 i gamma omega, at +-omega_d + i gamma with
omega_d = sqrt(omega_0^2 - gamma^2) = 0.99875 omega_0 (dots, asserted); the imaginary axis is stretched 14 times.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

WP, G = 0.6, 0.05
WD = math.sqrt(1 - G * G)
STRETCH = 14.0          # the imaginary axis of panel (c) is stretched 14 times


def index(w):
    return np.sqrt(1 + WP ** 2 / (1 - w * w + 2j * G * w))


W = np.linspace(0.0, 2.0, 2001)
N = index(W)
assert abs(N[0].real - 1.16619) < 1e-5 and np.all(N.imag <= 0)
assert round(float(N.real.max()), 3) == 1.799 and round(float(W[N.real.argmax()]), 3) == 0.964
assert round(float(N.real.min()), 3) == 0.420 and round(float(W[N.real.argmin()]), 3) == 1.136
assert round(float(-N.imag.min()), 3) == 1.278
for p in (WD + 1j * G, -WD + 1j * G):
    assert abs(1 - p * p + 2j * G * p) < 1e-12
assert round(WD, 5) == 0.99875

APEX = math.radians(60)
T1 = math.radians(50)


def deviation(n):
    t2 = math.asin(math.sin(T1) / n)
    return T1 + math.asin(n * math.sin(APEX - t2)) - APEX, t2


assert round(math.degrees(deviation(1.56)[0]), 2) == 42.55 and round(math.degrees(deviation(1.50)[0]), 2) == 37.21

ALT = ("(a) A triangular glass prism with its apex up. A ray of white light comes in from the left, bends at the "
       "left face, crosses the glass and leaves the right face as two rays that spread apart: the red ray, in "
       "colour, turns less, and the dark blue ray turns more. (b) A graph against the frequency from 0 to 2 "
       "times the line frequency. The index starts near 1.17, rises to a peak of about 1.8 a little below the line, "
       "drops to about 0.4 a little above it and climbs back toward 1. The extinction index is near zero except for "
       "a narrow peak of about 1.3 at the line. (c) The plane of a complex frequency, with two dots a little "
       "above the real axis, at minus 1 and at plus 1 in units of the line frequency.")

# the prism: apex at (0, 1.6), base from (-0.92, 0) to (0.92, 0)
TOP = np.array([0.0, 1.6])
LEFT = np.array([-1.6 * math.tan(APEX / 2), 0.0])
RIGHT = np.array([1.6 * math.tan(APEX / 2), 0.0])


def trace(n):
    """The ray in the plane of the drawing: in at the middle of the left face, across, and out of the right face."""
    p = (TOP + LEFT) / 2
    nl = np.array([-math.cos(APEX / 2), math.sin(APEX / 2)])          # outward normal of the left face
    nr = np.array([math.cos(APEX / 2), math.sin(APEX / 2)])           # outward normal of the right face

    def rot(v, a):
        return np.array([v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a)])

    din = rot(-nl, T1)                                               # 50 degrees from the inward normal, upward
    t2 = math.asin(math.sin(T1) / n)
    dg = rot(-nl, t2)
    # cross to the right face: p + s dg on the line TOP + u (RIGHT - TOP)
    m = np.array([dg, TOP - RIGHT]).T
    s, _ = np.linalg.solve(m, TOP - p)
    q = p + s * dg
    t3 = math.asin(n * math.sin(math.acos(float(dg @ nr))))
    sign = 1.0 if nr[0] * dg[1] - nr[1] * dg[0] > 0 else -1.0
    dout = rot(nr, sign * t3)
    return p - 1.2 * din, p, q, q + 2.4 * dout


@figure("f4-02-opening", size=(FULL, 2.0), panels=3, ratios=(1.1, 1.05, 0.9), share=False, alt=ALT)
def opening(a, b, c):
    a.view(-2.3, 3.4, -0.3, 2.1)
    a.region([LEFT, RIGHT, TOP], color="muted", k=0.8, edge="ink")
    for n, col in ((1.50, "accent"), (1.56, "ink")):
        p0, p, q, r = trace(n)
        a.path([p0, p], color="ink", width=style.CURVE)
        a.path([p, q], color=col, width=style.VECTOR)
        a.arrow(q, r, color=col, width=style.CURVE)
    a.text(trace(1.50)[0], "white", pos="left")
    a.text(trace(1.50)[3], "red", pos="above right", color="accent")
    a.text(trace(1.56)[3], "blue", pos="below right")
    a.caption = "a prism"

    f = ph.Frame(b, (0, 2), (0, 2), box=(0, 0, 2.6, 1.9))
    f.axes("\\omega/\\omega_0", "", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 0.5, 1, 1.5, 2], grid=False)
    f.curve((W, N.real), color="ink", width=style.CURVE)
    f.curve((W, -N.imag), color="accent", width=style.CURVE)
    b.caption = "index and extinction"

    c.view(-1.45, 1.95, -0.75, 1.45)
    c.axes(-1.35, 1.6, -0.5, 1.0, xlabel="", ylabel="", xticks=[-1, 1], yticks=[STRETCH * G], yticklabels=[""],
           over=0.15)
    c.label((1.75, 0.05), "\\mathrm{Re}\\,\\omega/\\omega_0", pos="above left", gap=2)
    c.label((0.0, STRETCH * G), "0.05", pos="left", gap=3)
    c.label((0.0, 1.15), "\\mathrm{Im}\\,\\omega/\\omega_0", pos="above", gap=2)
    for p in (WD, -WD):
        c.point((p, STRETCH * G), r=2.0)
    c.caption = "the poles"
