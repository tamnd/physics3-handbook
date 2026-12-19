"""E1, Chapter 8, fig:bsv-helmholtz. A Helmholtz pair: two coaxial loops of radius R at z = -R/2 and z = +R/2, each
standing for a coil of N turns (coil: loop_field with the elliptic integrals). At the centre the field is
2 x 8/5^(3/2) = 1.431 in units of mu0 N I/(2R) for each coil (assert). (a) The pair cut along its axis, with field
lines traced by RK4 steps from the middle plane, at radii that cut the flux inside 0.95R into equal parts. (b) The
same half plane as a map of the deviation |B - B0|/B0 from the centre value: the curves where it is 0.1, 1 and 10
percent. Each curve is found along 180 rays from the centre by bisection; the region inside the 1 percent curve
reaches 0.31R along the axis (assert, as in fig:bsv-helmholtz-spacing) and about 0.4R across it (assert)."""

import math

import numpy as np
from _e1_08 import coil, flux_starts, line_rz, side_view, wire_in, wire_out

from phb.figlib import FULL, figure, style

ZS = [-0.5, 0.5]
FIELD = coil(ZS)
B0 = FIELD(0.0, 0.0)[1]
assert abs(B0 - 2 * 8 / 5**1.5) < 1e-9
assert abs(FIELD(0.0, 0.0)[0]) < 1e-12


def dev(rho, z):
    """The deviation |B - B0|/B0 at (rho, z), with B0 = (0, B0) the field at the centre."""
    br, bz = FIELD(rho, z)
    return math.hypot(br, bz - B0) / B0


def reach(level, ang, rmax=0.98):
    """The distance from the centre along the ray at the angle ang (from the axis) where dev first reaches level."""
    c, s = math.cos(ang), math.sin(ang)
    lo, hi = 0.0, rmax
    if dev(hi * s, hi * c) < level:
        return hi
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if dev(mid * s, mid * c) < level else (lo, mid)
    return lo


ANGS = np.linspace(0.0, math.pi, 181)
LEVELS = (0.001, 0.01, 0.1)
CURVES = {lv: [(reach(lv, a) * math.cos(a), reach(lv, a) * math.sin(a)) for a in ANGS] for lv in LEVELS}
assert abs(reach(0.01, 0.0) - 0.314) < 0.003, reach(0.01, 0.0)
assert 0.3 < reach(0.01, math.pi / 2) < 0.5, reach(0.01, math.pi / 2)
BOX = (0.0, 2.6, -2.6, 2.6)
STARTS = flux_starts(lambda r, z: np.array([FIELD(float(x), 0.0)[1] for x in r]), 0.95, 6, steps=200)
WIRES = [(1.0, z) for z in ZS]
LINES = [line_rz(FIELD, (s, 0.0), BOX, h=0.03, nmax=3000, wires=WIRES, stop_wire=0.05) for s in STARTS]

ALT = ("(a) Two loops on one axis, one radius apart, cut along the axis: dots above the axis and crosses below for the "
       "currents. Between the loops the field lines are nearly straight, parallel and evenly spaced; outside they "
       "spread and close round the loops. (b) The same half plane with three closed curves round the centre, where the "
       "field differs from its centre value by 0.1, 1 and 10 percent. The 1 percent curve is a rounded box about 0.6 "
       "of the radius long and 0.8 wide.")


@figure("e1-08-helmholtz", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.0), share=False, alt=ALT)
def helmholtz(a, b):
    a.view(-2.4, 2.4, -2.0, 2.0)
    a.segment((-2.4, 0), (2.4, 0), color="muted", width=style.CONSTR, dash="dashed")
    for pts in LINES:
        for flip in (False, True):
            q = side_view(pts, flip)
            a.path(q, color="accent", width=0.6)
            k = int(np.argmin(np.abs(q[:, 0]) + 10 * (np.abs(q[:, 1]) > 1.0)))
            if 0 < k < len(q) - 1 and abs(q[k, 0]) < 0.1:
                d = q[k + 1] - q[k - 1]
                d = d / np.linalg.norm(d)
                a.arrow(q[k] - 0.1 * d, q[k] + 0.1 * d, color="accent", width=0.6)
    for z in ZS:
        wire_out(a, (z, 1.0), r=0.1)
        wire_in(a, (z, -1.0), r=0.1)
    a.brace((-0.5, 1.25), (0.5, 1.25), r"d = R")
    a.label((2.2, 0.0), r"\mathbf{B}", pos="above", color="accent", gap=3)
    a.caption = "field lines"

    b.view(-1.25, 1.25, -1.1, 1.1)
    b.segment((-1.2, 0), (1.2, 0), color="muted", width=style.CONSTR, dash="dashed")
    cols = {0.001: "ink", 0.01: "accent", 0.1: "ink"}
    dashes = {0.001: "dotted", 0.01: "solid", 0.1: "dashed"}
    for lv in LEVELS:
        pts = np.array(CURVES[lv])
        full = np.concatenate([pts, pts[::-1] * np.array([1, -1])])
        b.path(full, color=cols[lv], width=style.CURVE if lv == 0.01 else style.CTRL, dash=dashes[lv], closed=True)
    for z in ZS:
        wire_out(b, (z, 1.0), r=0.07)
        wire_in(b, (z, -1.0), r=0.07)
    p1 = CURVES[0.01][90]
    b.label(p1, r"1\%", pos="above right", color="accent", gap=2, halo=True)
    p2 = CURVES[0.1][60]
    b.label(p2, r"10\%", pos="above right", gap=2, halo=True)
    p3 = CURVES[0.001][0]
    b.label(p3, r"0.1\%", pos="above right", gap=2, halo=True)
    b.caption = r"the deviation from $B_0$"
