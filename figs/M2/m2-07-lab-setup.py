"""M2, Chapter 7, fig:trw-lab-setup. The set-up of lab:trw-rope-join (_m2_07_lab), and three video frames.

(a) A side view, in metres, to scale except for the phone and the broom handle. The light cord (0.0200 kg/m) runs
from a door handle, 0.9 m above the floor, for 2.9 m to the join, and the clothesline (0.0800 kg/m) runs on for 2.5 m
to a broom handle on two chair backs and hangs down to a bag of 2 L of water (F_T = 20 N). The level part sags under
its weight: y'' = mu g / F_T, solved with both ends at the height of the handles; the largest sag is about 9 cm.
The marks M_1 and M_2 on the floor are MARK = 0.80 m from the join, and a metre stick stands behind the join.
(b) The ropes from 1.2 m before to 1.2 m after the join in the frames 0, 12 and 18 of a video at 240 frames per
second, for a pulse from the light cord (v1 = 31.6 m/s, v2 = 15.8 m/s, R = -1/3, T = 2/3): the incident crest at
M_1 in frame 0, the reflected crest at M_1 in frame 12, the transmitted crest at M_2 in frame 18. The pulse lasts
about 20 ms (a Gaussian of half-width 8 ms), and the heights are drawn larger than the scale of the rope.
"""

import numpy as np

from _m2_07 import join
from _m2_07_lab import FT, MARK, MU, V, Z

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

H = 0.9                                     # m, the height of the door handle and the broom handle
XJ, XE = 2.9, 5.4                           # m, the join and the broom handle
FPS = 240
W = 0.008                                   # s, the half-width of the pulse


def rope():
    """The sag of the level rope under its weight: y'' = mu(x) g / F_T, y(0) = y(XE) = H."""
    xs = np.linspace(0, XE, 541)
    mu = np.where(xs < XJ, MU["A"], MU["B"])
    dx = xs[1] - xs[0]
    curv = mu * 9.81 / FT
    slope = np.concatenate([[0], np.cumsum(curv[:-1] * dx)])
    y = np.concatenate([[0], np.cumsum(slope[:-1] * dx)])
    y -= xs / XE * y[-1]
    return xs, H + y


XS, YS = rope()
SAG = H - YS.min()
assert 0.08 < SAG < 0.10, SAG
T0 = -MARK / V["A"]                         # s, the incident crest at M_1 in frame 0
FRAMES = (0, 12, 18)
assert abs(V["A"] * (T0 + 12 / FPS) - MARK) < 0.03 and abs(V["B"] * (T0 + 18 / FPS) - MARK) < 0.03

ALT = ("(a) A side view of a room. On the left a thin cord is tied to a door handle. It runs to the right, almost "
       "level and sagging a little, for about 3 metres to a join with a thicker clothesline, which runs on to a "
       "broom handle on the back of a chair, goes over it and hangs down to a bag of water. Two strips of tape on "
       "the floor, M1 and M2, lie 0.8 metres on each side of the join, and a metre stick stands behind the join. "
       "A phone on a stack of books films the join from the side. (b) Three frames of the video, one under the "
       "other, of the ropes near the join, thin on the left and thick on the right. Frame 0: an upward pulse on "
       "the thin cord is at M1. Frame 12: a small pulse, upside down, is back at M1. Frame 18: an upward pulse, "
       "lower and narrower than the first, is at M2 on the thick rope.")


@figure("m2-07-lab-setup", size=(FULL, 2.9), panels=2, ratios=(1.55, 1.0), share=False, alt=ALT)
def setup(a, b):
    a.view(-0.4, 6.25, -0.25, 2.15)
    a.segment((-0.4, 0), (5.95, 0), color="ink", width=ph.PART)
    # the door with its handle
    a.path([(-0.35, 0), (-0.35, 2.05), (-0.1, 2.05), (-0.1, 0)], color="ink", width=style.CTRL,
           fill=tint("ink", 0.9))
    a.segment((-0.1, H), (0.0, H), color="ink", width=ph.PART)
    a.text((-0.22, 2.05), "door", pos="above", gap=2)
    # the two ropes
    left = XS <= XJ
    a.path(list(zip(XS[left], YS[left])), color="ink", width=0.8)
    a.path(list(zip(XS[XS >= XJ], YS[XS >= XJ])), color="ink", width=2.0)
    yj = float(np.interp(XJ, XS, YS))
    a.point((XJ, yj), r=1.8, color="ink")
    a.text((1.45, H + 0.02), "light cord", pos="above", gap=3)
    a.text((4.15, H + 0.02), "clothesline", pos="above", gap=3)
    # the metre stick behind the join
    a.path([(XJ + 0.12, 0.35), (XJ + 0.17, 0.35), (XJ + 0.17, 1.35), (XJ + 0.12, 1.35)], color="ink",
           width=style.CTRL, closed=True, fill=tint("ink", 0.85))
    a.text((XJ + 0.17, 1.35), "metre stick", pos="above", gap=2)
    # the chair, the broom handle and the bag
    a.segment((XE - 0.07, 0), (XE - 0.07, H - 0.03), color="ink", width=ph.PART)
    a.segment((XE - 0.11, H - 0.03), (XE + 0.0, H - 0.03), color="ink", width=ph.PART)
    a.segment((XE - 0.49, 0.45), (XE - 0.07, 0.45), color="ink", width=ph.PART)
    a.segment((XE - 0.49, 0), (XE - 0.49, 0.45), color="ink", width=ph.PART)
    a.circle((XE, H + 0.03), 0.04, color="ink", width=style.CTRL, fill=tint("ink", 0.7))
    a.text((XE - 0.05, H + 0.6), "broom handle", pos="above", gap=2)
    a.segment((XE - 0.05, H + 0.6), (XE, H + 0.08), color="muted", width=style.CONSTR)
    a.path([(XE + 0.04, H + 0.03), (XE + 0.04, 0.75), (XE + 0.08, 0.65)], color="ink", width=2.0)
    a.circle((XE + 0.08, 0.55), 0.1, color="muted", width=style.CTRL, fill=tint("muted", 0.7))
    a.text((XE + 0.18, 0.55), "water", pos="right", gap=2)
    # the marks on the floor and the phone
    for x, name in ((XJ - MARK, "M_1"), (XJ + MARK, "M_2")):
        a.segment((x, 0), (x, 0.06), color="ink", width=2.4)
        a.label((x, 0), name, pos="below", gap=2)
    a.segment((XJ - MARK, 0.25), (XJ, 0.25), color="ink", width=style.CTRL, arrow="<->")
    a.label((XJ - MARK / 2, 0.25), "0.80\\ \\mathrm{m}", pos="above", gap=2)
    xp = XJ - 1.6
    a.rounded_rect(xp - 0.3, 0.0, xp + 0.3, 0.1, r=0.01, color="ink", width=style.CTRL, fill=tint("ink", 0.85))
    a.rounded_rect(xp - 0.05, 0.1, xp + 0.05, 0.3, r=0.02, color="ink", width=style.CTRL, fill="ink")
    a.text((xp, 0.3), "phone", pos="above", gap=2)
    a.caption = "the set-up"

    xs = np.concatenate([np.linspace(-1.2, -1e-6, 400), np.linspace(1e-6, 1.2, 400)])
    lt = xs < 0
    b.view(-1.55, 1.3, -2.25, 0.55)
    for i, n in enumerate(FRAMES):
        y0 = -i * 0.95
        t = T0 + n / FPS
        ys = y0 + 0.4 * join(xs, t, Z["A"], Z["B"], V["A"], V["B"], p=lambda s: np.exp(-(s / W) ** 2))
        b.path(list(zip(xs[lt], ys[lt])), color="ink", width=0.8)
        b.path(list(zip(xs[~lt], ys[~lt])), color="ink", width=2.0)
        for x in (-MARK, MARK):
            b.segment((x, y0 - 0.2), (x, y0 - 0.1), color="muted", width=1.6)
        b.label((-1.25, y0), f"{n}", pos="left", gap=2)
    b.label((-MARK, -1.9 - 0.2), "M_1", pos="below", gap=2)
    b.label((MARK, -1.9 - 0.2), "M_2", pos="below", gap=2)
    b.text((-1.55, 0.5), "frame", pos="right", gap=0)
    b.caption = "three frames"
