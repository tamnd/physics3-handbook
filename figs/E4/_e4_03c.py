"""Shared numbers and tools of E4, Chapter 3: fields in matter (the figures of sections 5 and 6, magnetization and the
demagnetizing field).

MU0                  the constant of constants.yaml (CODATA 2022).
BR, MUREC            the magnet of neodymium, iron and boron of the chapter: B_r = 1.3 T and the recoil permeability
                     mu_rec = 1.05 (eq:fim-recoil).
HCB                  the coercivity of the line of B, -B_r/(mu0 mu_rec) = -9.85e5 A/m (asserted).
HCJ, KNEE            the intrinsic coercivity drawn, -1.5e6 A/m, the middle of the 1 to 2e6 A/m of the common grades
                     (sec. The second quadrant), and the width 6e4 A/m of the knee of the loop of mu0 M there.
H_BHMAX, B_BHMAX     the middle of the line of B, H = -4.93e5 A/m and B = B_r/2 = 0.65 T, where |BH| is largest,
BHMAX                (BH)_max = B_r^2/(4 mu0 mu_rec) = 320 kJ/m^3 (asserted, with the maximum found on a fine grid).
b_line(H)            the line of B in the second quadrant, B_r + mu0 mu_rec H (eq:fim-recoil).
mu0m(H)              the loop of mu0 M: the straight line B - mu0 H = B_r + mu0 (mu_rec - 1) H, almost flat, times
                     tanh((H - H_cJ)/KNEE), which turns it over at the knee and takes it through zero at H_cJ. Far
                     from the knee the factor is 1 to better than 1e-6, so that B = mu0 (H + M) is the straight line
                     at H_cB (asserted).
n_spheroid(r)        the demagnetizing factor of a spheroid along its axis of symmetry, r = c/a (eq:fim-prolate for
                     r > 1, eq:fim-oblate for r < 1, 1/3 at r = 1), after Osborn (1945).
n_centre(d, h)       the factor at the centre of a cylinder d across and h long, magnetized along its axis,
                     1 - (h/2)/sqrt((h/2)^2 + (d/2)^2) (eq:fim-cylinder-centre).
working(N)           (H, B) where the load line B = -mu0 (1 - N)/N H (eq:fim-load-line) meets the line of B.
MATTER               the tint of a material, the same grey as the slabs of the other figures of the chapter.
head(c, p, d)        a small arrow head at p, turned along the vector d.
Quad                 the frame of a plot of the second quadrant, H in MA/m from H0 to 0 across, B and mu0 M in T from 0
                     to B1 up, with the axis of B at H = 0 on the right and its numbers on the right of it.
"""

import math

import numpy as np

from phb.figlib import style, tint

MU0 = 1.25663706127e-6
BR, MUREC = 1.3, 1.05
HCB = -BR / (MU0 * MUREC)
assert abs(HCB / 1e5 + 9.85) < 0.005
HCJ, KNEE = -1.5e6, 0.06e6
assert 1e6 <= -HCJ <= 2e6
H_BHMAX = -BR / (2 * MU0 * MUREC)
B_BHMAX = BR + MU0 * MUREC * H_BHMAX
BHMAX = -B_BHMAX * H_BHMAX
assert abs(B_BHMAX - 0.65) < 1e-12 and abs(H_BHMAX / 1e5 + 4.93) < 0.005 and round(BHMAX / 1e3) == 320
MATTER = tint("muted", 0.88)


def b_line(h):
    return BR + MU0 * MUREC * h


def mu0m(h):
    return (BR + MU0 * (MUREC - 1) * h) * math.tanh((h - HCJ) / KNEE)


# the maximum of |BH| on the line, and the loop of mu0 M against the line of B
_hs = np.linspace(HCB, 0, 200001)
assert abs(_hs[np.argmax(-_hs * (BR + MU0 * MUREC * _hs))] - H_BHMAX) < 10
for _h in np.linspace(HCB, 0, 41):
    assert abs(MU0 * _h + mu0m(_h) - b_line(_h)) < 1e-6
assert abs(MU0 * HCB + mu0m(HCB)) < 1e-6 and mu0m(HCJ) == 0
assert abs(mu0m(0) - BR) < 1e-12 and BR - mu0m(-1e6) < 0.07            # almost flat to 1e6 A/m


def n_prolate(r):
    s = math.sqrt(r * r - 1)
    return (r / s * math.log(r + s) - 1) / (r * r - 1)


def n_oblate(r):
    s = math.sqrt(1 - r * r)
    return (1 - r / s * math.acos(r)) / (1 - r * r)


def n_spheroid(r):
    if abs(r - 1) < 1e-6:
        return 1 / 3
    return n_prolate(r) if r > 1 else n_oblate(r)


assert round(n_spheroid(2), 3) == 0.174 and round(n_spheroid(10), 4) == 0.0203 and round(n_spheroid(0.3), 3) == 0.661
assert abs(n_spheroid(1 + 1e-4) - 1 / 3) < 1e-4 and abs(n_spheroid(1 - 1e-4) - 1 / 3) < 1e-4


def n_centre(d, h):
    return 1 - (h / 2) / math.hypot(h / 2, d / 2)


def working(n):
    p = (1 - n) / n
    h = -BR / (MU0 * (p + MUREC))
    return h, -MU0 * p * h


def head(c, p, d, size=0.04, color="ink", width=style.VECTOR):
    d = np.asarray(d, float)
    d = d / math.hypot(*d) * size
    p = np.asarray(p, float)
    c.path([p - d, p + d], color=color, width=width, arrow="->")


class Quad:
    """The second quadrant: H in MA/m across, from h0 to 0, onto x from -w to 0; B in T up, from 0 to b1, onto y
    from 0 to ht. Call it with (H in A/m, B in T)."""

    def __init__(self, c, h0, b1, w, ht):
        self.c, self.h0, self.b1 = c, h0, b1
        self.kx, self.ky = w / (-h0), ht / b1

    def __call__(self, h, b):
        return np.array([h / 1e6 * self.kx, b * self.ky])

    def axes(self, xticks, yticks, ylabel):
        c = self.c
        x0 = self(self.h0 * 1e6, 0)[0]
        top = self(0, self.b1)[1]
        for t in xticks:
            c.path([self(t * 1e6, 0), self(t * 1e6, self.b1)], color="light", width=style.GRID, layer=0)
        for t in yticks:
            c.path([self(self.h0 * 1e6, t), self(0, t)], color="light", width=style.GRID, layer=0)
        c.path([(x0, 0), (0.3, 0)], color="ink", width=style.AXIS, arrow="->", layer=0)
        c.path([(0, 0), (0, top + 0.25)], color="ink", width=style.AXIS, arrow="->", layer=0)
        for t in xticks:
            c.tick(self(t * 1e6, 0), (0, 1))
            c.label(self(t * 1e6, 0), f"{t:g}", pos="below", size="footnotesize", gap=2.6, tick=True)
        c.label((0, 0), "0", pos="below right", size="footnotesize", gap=2.0, tick=True)
        for t in yticks:
            c.tick(self(0, t), (1, 0))
            c.label(self(0, t), f"{t:g}", pos="right", size="footnotesize", gap=2.6, tick=True)
        c.label((0.3, 0), "H\\;(\\mathrm{MA/m})", pos="right", gap=3)
        c.label((0, top + 0.25), ylabel, pos="left", gap=3)
