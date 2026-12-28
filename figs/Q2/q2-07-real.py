"""Q2, Chapter 7, fig:agm-real. The three real functions with l = 1 as dumbbells along x, y and z.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07b import Ball  # noqa: E402

ALT = ("Three pictures with the same axes: x to the front on the left, y to the front on the right, z up. In each one two balls touch at the "
       "origin. The red ball has a plus sign and lies on the positive half of the axis, the white one has a minus sign and lies "
       "on the other half. The pair lies along x in the first picture, along y in the second and along z in the third.")
D, FAR = 1.5, 2.25


@figure("q2-07-real", size=(FULL, 2.0), panels=3, share=False, alt=ALT)
def real(*panels):
    axes = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    for k, p in enumerate(panels):
        p.view(-2.35, 2.35, -1.95, 2.6)
        eye = Ball(p, (0, 0), 1.0, side=45, up=22)
        for j, e in enumerate(axes):
            back, tip = eye.page(tuple(-FAR * 0.85 * x for x in e)), eye.page(tuple(FAR * x for x in e))
            if j != k:
                p.segment(back, tip, color="ink", width=style.AXIS, layer=0)
            p.arrow(eye.page(tuple((D if j == k else FAR * 0.8) * x for x in e)), tip, color="ink", width=style.AXIS, layer=2 if j == k else 0)
            p.label(tip, "xyz"[j], pos=("below left", "below right", "above")[j], size="footnotesize", gap=2)
        back = eye.page(tuple(-D * x for x in axes[k]))
        p.segment(back, eye.page(tuple(-FAR * 0.85 * x for x in axes[k])), color="ink", width=style.AXIS, layer=0)
        for s in (-1, 1):
            m = tuple(s * D / 2 * x for x in axes[k])
            p.circle(eye.page(m), D / 2, color="ink", width=style.VECTOR, fill="accent!45" if s > 0 else "white", layer=1)
            q = eye.page(tuple(s * D * (0.5 if k == 2 else 0.62) * x for x in axes[k]))
            p.label(q, "+" if s > 0 else "-", pos="center", size="footnotesize")
        p.caption = f"$p_{'xyz'[k]}$"
