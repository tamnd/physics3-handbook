"""M2, Chapter 8, fig:stw-natural. A light touch at x = L/3. Mode 1 (grey dashed: stopped), modes 3 and 6 (ink),
which have a node at L/3 and keep swinging. The finger is a small triangle above the string."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_08 import ends, node, rest

ALT = ("Three rows with the same string and a finger mark at one third of its length. Top: the first mode, drawn "
       "dashed and grey, would have to move under the finger, so it is stopped. Middle: the third mode has a node "
       "under the finger and keeps swinging. Bottom: the sixth mode also has a node there.")

CAP = ["mode 1: stopped by the finger", "mode 3: keeps swinging", "mode 6: keeps swinging"]


@figure("m2-08-natural", size=(FULL, 2.6), alt=ALT)
def natural(c):
    xs = np.linspace(0, 1, 401)
    for i, n in enumerate((1, 3, 6)):
        y0 = -i * 1.35
        fr = ph.Frame(c, (0, 1), (-1.1, 1.1), box=(0, y0 - 0.45, 7, y0 + 0.45))
        rest(c, fr)
        ends(c, fr, -1.1, 1.1)
        y = np.sin(n * np.pi * xs)
        stopped = abs(np.sin(n * np.pi / 3)) > 1e-9
        assert stopped == (n % 3 != 0)
        for s in (1, -1):
            fr.curve((xs, s * y), color="muted" if stopped else ("ink" if s == 1 else "muted"),
                     width=style.VECTOR if stopped or s == -1 else style.CURVE, dash="dashed" if stopped else "solid")
        if not stopped:
            for j in range(n + 1):
                node(c, fr(j / n, 0))
        tip = fr(1 / 3, 1.15)
        c.polygon([tip, tip + (-0.12, 0.22), tip + (0.12, 0.22)], color="accent", fill="accent", width=style.CONSTR)
        c.text(fr(1, 0), CAP[i], pos="right", size="small", gap=8)
