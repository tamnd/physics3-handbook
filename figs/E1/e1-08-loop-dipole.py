"""E1, Chapter 8, fig:bsv-loop-dipole. (a) The field lines of a circular loop of radius R = 1, cut through its axis
(drawn upright), from loop_field (the exact Biot-Savart field). The lines start at radii in the plane of the loop
that cut the flux through the loop into 7 equal parts. Each line crosses the plane of the loop a second time outside
the loop, at the radius r_eq. (b) The lines of a point dipole with the same moment: r = r_eq sin^2(theta), with the
same r_eq, so that the two pictures show the same lines far away. Beyond about 2R the two sets of lines nearly
coincide: the outermost line crosses the plane at more than 2R (assert)."""

import math

import numpy as np
from _e1_08 import coil, ellipke, flux_starts, line_rz, wire_in, wire_out

from phb.figlib import FULL, figure, style

FIELD = coil([0.0])
BOX = (0.0, 3.2, -3.2, 3.2)
STARTS = flux_starts(lambda r, z: np.array([FIELD(float(x), 0.0)[1] for x in r]), 0.95, 7, steps=400)
LINES = [line_rz(FIELD, (s, 0.0), BOX, h=0.02, nmax=6000, wires=[(1.0, 0.0)], stop_wire=0.05) for s in STARTS]


def r_eq(pts):
    """The radius where a line crosses the plane of the loop outside it (the largest rho near z = 0), or nan when
    the line leaves the box first."""
    near = pts[(np.abs(pts[:, 1]) < 0.05) & (pts[:, 0] > 1.0)]
    return float(near[:, 0].max()) if len(near) else float("nan")


def flux_fn(s):
    """rho A_phi / (mu0 I) of the loop (a = 1) at (s, 0): constant along a field line, so it labels the line."""
    m = 4 * s / (1 + s) ** 2
    k, e = ellipke(m)
    return float(s / (math.pi * math.sqrt(m)) / math.sqrt(s) * ((1 - m / 2) * k - e))


# The dipole line with the same label: far away rho A_phi -> (mu0 m/4 pi) sin^2(theta)/r with m = pi I, so the line
# r = C sin^2(theta) has C = (1/4)/label. Where the loop line closes inside the box, C agrees with its r_eq.
REQ = [0.25 / flux_fn(s) for s in STARTS]
for c0, pts in zip(REQ, LINES):
    got = r_eq(pts)
    assert not math.isfinite(got) or got < 2.0 or abs(got / c0 - 1) < 0.10, (got, c0)
assert REQ[-1] > 2.0 or max(REQ) > 2.0
TH = np.linspace(0.0, math.pi, 400)

ALT = ("(a) A loop seen edge on, as a dot in a circle on the right and a cross in a circle on the left, with field "
       "lines that pass up through the loop and loop round outside back to the bottom; near each wire the lines are "
       "nearly circles. (b) The field lines of a point dipole at the centre: loops of the same shape far away, which "
       "all meet at the centre point.")


def upright(pts, flip):
    """(rho, z) drawn with the axis up: (rho, z), or (-rho, z) on the left."""
    pts = np.asarray(pts, float)
    return np.stack([-pts[:, 0] if flip else pts[:, 0], pts[:, 1]], axis=1)


def arrow_at(c, q, y=0.0):
    """An arrowhead at the point of the line nearest the height y with |x| < 0.6 (the part inside the loop)."""
    inside = np.where(np.abs(q[:, 0]) < 0.9)[0]
    if len(inside) < 3:
        return
    k = inside[int(np.argmin(np.abs(q[inside, 1] - y)))]
    if 0 < k < len(q) - 1:
        d = q[k + 1] - q[k - 1]
        d = d / np.linalg.norm(d)
        c.arrow(q[k] - 0.07 * d, q[k] + 0.07 * d, color="accent", width=0.7)


@figure("e1-08-loop-dipole", size=(FULL, 2.6), panels=2, alt=ALT)
def dipole(a, b):
    for cv in (a, b):
        cv.view(-3.0, 3.0, -2.8, 2.8)
        cv.segment((0, -2.8), (0, 2.8), color="muted", width=style.CONSTR, dash="dashed")
    for pts in LINES:
        for flip in (False, True):
            q = upright(pts, flip)
            a.path(q, color="accent", width=0.7)
            arrow_at(a, q)
    a.segment((0, -2.8), (0, 2.8), color="accent", width=0.7)
    a.arrow((0, 1.6), (0, 1.75), color="accent", width=0.7)
    wire_out(a, (1.0, 0.0), r=0.1)
    wire_in(a, (-1.0, 0.0), r=0.1)
    a.label((1.0, 0.0), "I", pos="below right", gap=5)
    a.caption = "a loop"

    for r0 in REQ:
        rr = r0 * np.sin(TH) ** 2
        for s in (1, -1):
            q = np.stack([s * rr * np.sin(TH), rr * np.cos(TH)], axis=1)
            b.path(q[::-1], color="accent", width=0.7)
    b.segment((0, -2.8), (0, 2.8), color="accent", width=0.7)
    b.arrow((0, 1.6), (0, 1.75), color="accent", width=0.7)
    b.point((0, 0), color="ink", r=2.2)
    b.arrow((0, -0.25), (0, 0.3), color="ink", width=style.CURVE, label=r"\mathbf{m}", pos="right")
    b.caption = "a point dipole"
