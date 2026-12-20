"""M1, Chapter 7, fig:newtons-cradle (notes.md). A cradle of five equal balls of mass m. (a) One ball in at v, one
out at v. (b) Two in, two out. (c) Two in at v, one out at 2v: the momentum is 2 m v in both, but the kinetic energy
would grow from m v^2 to 2 m v^2, so energy forbids it."""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

# (number in, speed in, number out, speed out), speeds in units of v
CASES = [(1, 1, 1, 1), (2, 1, 2, 1), (2, 1, 1, 2)]
P = [(n * u, k * w) for n, u, k, w in CASES]              # momentum in and out, units of m v
KE = [(n * u * u / 2, k * w * w / 2) for n, u, k, w in CASES]  # kinetic energy in and out, units of m v^2
assert all(a == b for a, b in P) and P[2] == (2, 2)
assert KE[0] == (0.5, 0.5) and KE[1] == (1, 1) and KE[2] == (1, 2)

ALT = ("Three drawings of a Newton's cradle, five equal balls that hang on strings from a bar. (a) One ball comes in "
       "from the left at the speed v and one ball leaves at the right end at v. (b) Two balls come in at v and two "
       "balls leave at v. (c) Two balls come in at v, and a dashed ball leaves at 2v. It is crossed out and marked "
       "as not allowed. The momentum is 2 m v before and after, but the kinetic energy would grow from m v squared "
       "to 2 m v squared.")

R = 0.2
L = 1.7
GAP = 0.22
KV = 0.5    # drawing units per v


def mv(x, what):
    """x m v or x m v^2 as math: 1/2 as a fraction (drawn at the full size of the label), 1 left out."""
    return (r"\frac{1}{2} " if x == 0.5 else "" if x == 1 else rf"{x:g}\, ") + what


def hang(c, i, shift, fill, dashed=False):
    """Ball i (0 to 4) on its string, moved sideways by `shift`. Gives back its centre."""
    px = 2 * R * i
    phi = math.asin(shift / L)
    ctr = (px + L * math.sin(phi), L - L * math.cos(phi))
    c.segment((px, L), (ctr[0] - R * math.sin(phi), ctr[1] + R * math.cos(phi)), color="ink", width=style.CTRL)
    if dashed:
        c.circle(ctr, R, color="muted", width=style.VECTOR, dash="dashed")
    else:
        ph.ball(c, ctr, R, fill=fill)
    return ctr


@figure("m1-07-newtons-cradle", size=(FULL, 1.7), panels=3, alt=ALT)
def cradle(a, b, c):
    for cv, (nin, uin, nout, uout), (pin, pout), (kin, kout) in zip((a, b, c), CASES, P, KE):
        forbidden = uout != uin
        cv.polygon([(-0.35, L), (8 * R + 0.35, L), (8 * R + 0.35, L + 0.12), (-0.35, L + 0.12)],
                   fill=tint("muted", 0.7), color="ink", width=style.CTRL)
        left, right = [], []
        for i in range(5):
            if i < nin:
                left.append(hang(cv, i, -GAP, "accent"))
            elif i >= 5 - nout:
                right.append(hang(cv, i, GAP, "accent", dashed=forbidden))
            else:
                hang(cv, i, 0.0, "muted")
        y = left[0][1]
        x0 = left[0][0] - R - 0.05
        ph.force(cv, (x0 - KV * uin, y), (KV * uin, 0), "v", pos="above")
        x1 = right[-1][0] + R + 0.05
        if forbidden:
            ph.force(cv, (x1, y), (KV * uout, 0), "2 v", pos="right", color="muted", dash="dashed")
            xm, d = x1 + KV * uout / 2, 0.12
            cv.segment((xm - d, y - d), (xm + d, y + d), color="ink", width=style.VECTOR)
            cv.segment((xm - d, y + d), (xm + d, y - d), color="ink", width=style.VECTOR)
            cv.text((x1 - 0.1, y + 0.3), "not allowed", pos="above right")
        else:
            ph.force(cv, (x1, y), (KV * uout, 0), "v", pos="above")
        cv.label((4 * R, -R - 0.12), rf"p{{:}}\ {mv(pin, 'm v')} \to {mv(pout, 'm v')}", pos="below", gap=2)
        k = rf"K{{:}}\ {mv(kin, 'm v^2')} \to {mv(kout, 'm v^2')}"
        if r"\frac" not in k:   # the same height as the K line of (a), so that the three panels line up
            k = r"\vphantom{\frac{1}{2}}" + k
        cv.label((4 * R, -R - 0.55), k, pos="below", gap=2)
