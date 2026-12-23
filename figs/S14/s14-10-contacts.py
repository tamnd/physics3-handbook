"""S14, Chapter 10, fig:frc-contacts (sec:frc-friction). Two rough surfaces seen under a microscope, the bumps drawn
far larger than they are; each surface is a sum of eleven sines with random sizes and phases from a fixed seed (made
up). (a) Pressed lightly: the upper surface sinks DIP_A into the lower one, and they touch at three small spots.
(b) Pressed harder, DIP_B: the tips flatten (where the two outlines would cross, both are cut at the middle), and the
spots of contact, drawn in the accent, grow larger and more numerous. A push arrow on the top of each upper body:
short in (a), longer in (b). No numbers.
"""

import numpy as np

from phb.figlib import figure, style
from phb.figlib import physics as ph

X = np.linspace(-1.0, 1.0, 1601)
DIP_A, DIP_B = 0.012, 0.04
TOP, BOT = 0.34, -0.26        # the top of the upper body and the bottom of the lower body
KS = np.arange(8.0, 40.0, 3.0)                # the wave numbers of the bumps
_rng = np.random.default_rng(5)               # a fixed seed: the same bumps in every render
AL, PL = _rng.uniform(0.4, 1.0, len(KS)) * 0.06 / np.sqrt(KS), _rng.uniform(0.0, 6.3, len(KS))
AU, PU = _rng.uniform(0.4, 1.0, len(KS)) * 0.06 / np.sqrt(KS), _rng.uniform(0.0, 6.3, len(KS))


def lower(x):
    return sum(a * np.sin(k * x + p) for a, k, p in zip(AL, KS, PL))


def upper(x):
    return -sum(a * np.sin(k * x + p) for a, k, p in zip(AU, KS, PU))


def surfaces(dip):
    """The two outlines when the upper surface sinks by dip, cut at the middle where they would overlap, and a mask of
    the points in contact."""
    lo, up = lower(X), upper(X)
    shift = np.max(lo - up) - dip
    up = up + shift
    touch = up < lo
    mid = (up + lo) / 2
    return np.where(touch, mid, lo), np.where(touch, mid, up), touch


ALT = ("Two panels. In each, a lower body has a rough top made of bumps, and an upper body has a rough bottom that "
       "rests on it. An arrow presses down on the top of the upper body. The two surfaces touch only where the "
       "highest bumps meet, and these spots are marked in colour. (a) The arrow is short, and there are a few small "
       "spots. (b) The arrow is longer, the bumps are flattened where they meet, and the spots are larger and more "
       "numerous.")


@figure("s14-10-contacts", size=(5.3, 1.6), panels=2, share=True, alt=ALT)
def contacts(a, b):
    for p, dip, push, cap in ((a, DIP_A, 0.16, "pressed lightly"), (b, DIP_B, 0.3, "pressed harder")):
        p.caption = cap
        lo, up, touch = surfaces(dip)
        lo_pts = [(x, y) for x, y in zip(X, lo)]
        up_pts = [(x, y) for x, y in zip(X, up)]
        p.path([(X[0], BOT)] + lo_pts + [(X[-1], BOT)], color="ink", width=style.CTRL, closed=True, fill="muted!35")
        p.path([(X[0], TOP)] + up_pts + [(X[-1], TOP)], color="ink", width=style.CTRL, closed=True, fill="muted!12")
        i = 0
        while i < len(X):
            if touch[i]:
                j = i
                while j + 1 < len(X) and touch[j + 1]:
                    j += 1
                seg = [(X[k], lo[k]) for k in range(max(i - 1, 0), min(j + 2, len(X)))]
                p.path(seg, color="accent", width=style.CURVE)
                i = j + 1
            else:
                i += 1
        ph.force(p, (0.0, TOP + push), (0.0, -push), kind="push")
