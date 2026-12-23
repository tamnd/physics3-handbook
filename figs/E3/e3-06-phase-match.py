"""E3, Chapter 6, fig:frs-phase-match. The crests of the incident, the reflected and the transmitted waves meet the
boundary at the same points (sec:frs-boundary). Air above, glass with n = 1.5 below, theta_1 = 60 degrees, so
theta_2 = 35.3 degrees (asserted). The trace is Lambda = 1 unit of the drawing; the wavelengths are
lambda_1 = Lambda sin theta_1 in air and lambda_2 = lambda_1 / 1.5 in glass, and lambda_1 / sin theta_1 =
lambda_2 / sin theta_2 (asserted).

Each wave is drawn as a beam of crests: the crest lines p . k = m lambda (k the unit wave vector, p measured from the
first dot), clipped to the band of the beam between its two edges (thin grey lines) and to its side of the boundary.
The beams light the N = 4 traces between the five dots P_0 ... P_4 = (k Lambda, 0); the crest m of each wave meets
the boundary at P_m (asserted). The incident beam also shows two crests further back, the reflected and the
transmitted beams two crests further on. The wave vectors are the dark arrows beyond the crests.
"""

import math

import numpy as np

from _e3_06 import W, k_inc, k_ref, k_tra, mark, snell
from phb.figlib import figure, style
from phb.figlib import physics as ph

N2, T1 = 1.5, 60.0
T2 = snell(T1, 1.0, N2)
assert round(T2, 1) == 35.3
LAM_T = 1.0                                       # the trace Lambda
L1 = LAM_T * math.sin(math.radians(T1))
L2 = L1 / N2
assert abs(L1 / math.sin(math.radians(T1)) - L2 / math.sin(math.radians(T2))) < 1e-12
NT, MORE = 4, 2                                   # the traces lit, the extra crests before or after them
DOTS = [np.array([k * LAM_T, 0.0]) for k in range(NT + 1)]


def _perp(k):
    """The direction of the crests, at a right angle to k, chosen with a positive x part."""
    u = np.array([-k[1], k[0]])
    return u if u[0] > 0 else -u


# (unit wave vector, wavelength, side of the boundary, range of m)
WAVES = {
    "I": (k_inc(T1), L1, 1, range(-MORE, NT + 1)),
    "R": (k_ref(T1), L1, 1, range(0, NT + MORE + 1)),
    "T": (k_tra(T2), L2, -1, range(0, NT + MORE + 1)),
}


def _clip(base, d, lo, hi, side):
    """The part s in [lo, hi] of the line base + s d with side * y >= 0, or None."""
    by, dy = base[1] * side, d[1] * side
    if abs(dy) < 1e-12:
        return (lo, hi) if by >= -1e-12 else None
    s0 = -by / dy
    lo, hi = (max(lo, s0), hi) if dy > 0 else (lo, min(hi, s0))
    return (lo, hi) if hi - lo > 1e-9 else None


def crests(name):
    k, lam, side, ms = WAVES[name]
    u = _perp(k)
    a_end = float(DOTS[-1] @ u)
    lo, hi = sorted((0.0, a_end))
    out = []
    for m in ms:
        base = m * lam * k
        s = _clip(base, u, lo, hi, side)
        if s is None:
            continue
        p, q = base + s[0] * u, base + s[1] * u
        out.append((m, p, q))
        if 0 <= m <= NT:                       # the crest m meets the boundary at the dot P_m
            on = p if abs(p[1]) < 1e-9 else q
            assert abs(on[1]) < 1e-9 and np.allclose(on, DOTS[m])
    return out, u, a_end


ALT = ("Air above a horizontal boundary and glass below. An incident beam comes down from the upper left at theta 1 "
       "from the normal, a reflected beam goes up to the right, and a transmitted beam goes down into the glass at the "
       "smaller angle theta 2. Each beam is drawn as a set of parallel crest lines, lambda 1 apart in the air and the "
       "shorter lambda 2 apart in the glass, with an arrow for its wave vector. The crests of all three waves meet the "
       "boundary at the same row of dots, a distance Lambda apart. The crests in the glass lie at a smaller angle to the "
       "boundary.")


@figure("e3-06-phase-match", size=(W(0.85), 2.55), alt=ALT)
def phase_match(c):
    c.region([(-3.6, 0.0), (7.2, 0.0), (7.2, -3.35), (-3.6, -3.35)], color="muted", k=0.86)
    c.segment((-3.6, 0.0), (7.2, 0.0), color="ink", width=style.VECTOR)
    o = DOTS[0]
    c.segment((0.0, 1.25), (0.0, -1.0), color="muted", width=style.CTRL, dash="dashed")
    ends = {}
    for name in ("I", "R", "T"):
        k, lam, side, ms = WAVES[name]
        segs, u, a_end = crests(name)
        for _, p, q in segs:
            c.segment(p, q, color="accent", width=style.VECTOR)
        # the edges of the beam, a little past the last crest
        t_far = (ms.start - 0.75) * lam if name == "I" else (ms.stop - 1 + 0.75) * lam
        for a in (0.0, a_end):
            base = a * u
            s = _clip(base, k, *((t_far, 1e3) if name == "I" else (-1e3, t_far)), side)
            c.segment(base + s[0] * k, base + s[1] * k, color="muted", width=style.CONSTR)
        ends[name] = (k, lam, u, a_end, t_far)
    # the wave vectors, beyond the crests, in the middle of each beam
    for name, label, pos in (("I", r"\mathbf{k}_\mathrm{I}", "below left"), ("R", r"\mathbf{k}_\mathrm{R}", "below right"),
                             ("T", r"\mathbf{k}_\mathrm{T}", "below left")):
        k, lam, u, a_end, t_far = ends[name]
        mid = 0.5 * a_end * u
        if name == "I":
            p, q = mid + (t_far - 0.55) * k, mid + (t_far + 0.55) * k
        else:
            p, q = mid + (t_far - 0.35) * k, mid + (t_far + 0.75) * k
        c.arrow(p, q, color="ink", width=style.CURVE)
        c.label(p + 0.5 * (q - p), label, pos=pos, gap=4)
    for p in DOTS:
        c.point(p, r=2.0)
    # the angles at the first dot, between the normal and the near edges of the beams
    mark(c, o, (0.0, 1.0), -k_inc(T1), r"\theta_1", r=15)
    mark(c, o, (0.0, -1.0), k_tra(T2), r"\theta_2", r=17)
    # lambda_1 across two crests behind the dots, lambda_2 across two crests past them, Lambda between two dots
    kI, kT = k_inc(T1), k_tra(T2)
    ph.dimension(c, -2 * L1 * kI, -1 * L1 * kI, None, offset=-0.32)
    nI = np.array([-kI[1], kI[0]])
    c.label(-1.5 * L1 * kI - 0.32 * nI, r"\lambda_1", pos=200, gap=4)  # to the side, off the boundary
    _, _, uT, aT, _ = ends["T"]
    ph.dimension(c, (NT + 1) * L2 * kT + aT * uT, (NT + 2) * L2 * kT + aT * uT, r"\lambda_2", offset=0.32)
    ph.dimension(c, DOTS[0], DOTS[1], r"\Lambda", offset=-1.75)
    c.text((7.2, 0.0), "air", pos="above left", gap=3)
    c.text((7.2, 0.0), "glass", pos="below left", gap=3)
