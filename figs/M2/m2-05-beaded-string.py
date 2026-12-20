"""M2, Chapter 5, fig:chn-beaded-string. (a) A string with the tension F_T between two posts, with N beads of mass m a
distance a apart. (b) Bead j and the pulls of the two pieces of string, each of size F_T along its piece; the
sideways part of each is F_T times the slope (eq:chn-string-kappa). The displacements are exaggerated."""

import math

from _m2_05 import post
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two drawings. a: a string stretched between two posts, with six beads on it, a distance a apart, numbered 1, "
       "2, 3 and so on up to N. The beads are pulled a little to one side, so the string bends at each bead. One "
       "bead is marked m, and the string is marked F T. b: a close view of bead j, with the beads j minus 1 and j "
       "plus 1 on either side, lower and higher. Two arrows of the same length start at bead j and point along the "
       "two pieces of string, each marked F T. Dashed arrows show their sideways parts: the right one up, F T times "
       "y j plus 1 minus y j over a, and the left one down, F T times y j minus y j minus 1 over a.")

N = 6


@figure("m2-05-beaded-string", size=(FULL, 3.1), panels=2, cols=1, share=False, alt=ALT)
def beaded_string(a, b):
    # (a) the whole string
    L = N + 1
    a.view(-0.5, L + 0.5, -0.75, 1.45)
    xs = [0] + list(range(1, N + 1)) + [L]
    ys = [0] + [0.55 * math.sin(math.pi * j / L) for j in range(1, N + 1)] + [0]
    a.path([(0, 0), (L, 0)], color="muted", width=style.CONSTR, dash="dotted")
    a.path(list(zip(xs, ys)), color="ink", width=0.7)
    names = ["1", "2", "3", None, None, "N"]
    for j in range(1, N + 1):
        ph.ball(a, (j, ys[j]), 0.12)
        if names[j - 1]:
            a.label((j, -0.05), names[j - 1], pos="below")
    a.label((4.5, -0.05), r"\cdots", pos="below")
    a.label((1, ys[1] + 0.12), "m", pos="above")
    a.label((3.5, ys[3] + 0.08), r"F_\mathrm{T}", pos="above")
    ph.dimension(a, (5, 1.05), (6, 1.05), "a")
    for x in (5, 6):
        a.path([(x, ys[x] + 0.15), (x, 1.12)], color="muted", width=style.CONSTR)
    post(a, 0, -0.7, 1.1, w=0.2)
    post(a, L, -0.7, 1.1, w=0.2)
    # (b) bead j and its two pulls
    P = {"j - 1": (-2.0, 0.2), "j": (0.0, 0.6), "j + 1": (2.0, 1.6)}
    b.view(-3.9, 3.6, -0.4, 1.95)
    b.path([(-2.6, -0.3), (2.4, -0.3)], color="muted", width=style.CONSTR, dash="dotted")
    b.path([(-2.5, 0.1)] + list(P.values()) + [(2.3, 1.75)], color="ink", width=0.7)
    for p in P.values():
        ph.ball(b, p, 0.1)
    b.label((-2.0, 0.1), "j - 1", pos="below")
    b.label((2.05, 1.5), "j + 1", pos="below right")
    b.label((0.0, 0.5), "j", pos="below")
    pj = P["j"]
    F = 1.3
    tips = []
    for q in (P["j + 1"], P["j - 1"]):
        d = (q[0] - pj[0], q[1] - pj[1])
        n = math.hypot(*d)
        v = (F * d[0] / n, F * d[1] / n)
        ph.force(b, pj, v)
        tip = (pj[0] + v[0], pj[1] + v[1])
        b.arrow((tip[0], pj[1]), tip, color="accent", width=style.CTRL, dash="dashed")
        b.path([(tip[0] - 0.12, pj[1]), (tip[0] + 0.12, pj[1])], color="muted", width=style.CONSTR)
        tips.append(tip)
    (rx, ry), (lx, ly) = tips
    b.label((rx - 0.35, ry + 0.02), r"F_\mathrm{T}", pos="above", color="accent")
    b.label((lx + 0.55, (ly + pj[1]) / 2 - 0.05), r"F_\mathrm{T}", pos="below", color="accent")
    b.label((rx + 0.05, (ry + pj[1]) / 2 - 0.08), r"F_\mathrm{T}(y_{j+1} - y_j)/a", pos="right", color="accent")
    b.label((lx - 0.1, 0.62), r"-F_\mathrm{T}(y_j - y_{j-1})/a", pos="left", color="accent")
