"""M3, Chapter 7, fig:rgd-euler. (a) A free body drawn in space: its angular momentum L stays put in the room
(upright), while the body, a box with its three axes, turns with omega, which leans away from L. At the tip of L the
short arrow -omega x L, the rate at which L moves as seen from the body, at right angles to both. (b) The three parts
of L along the body axes, as shares of L, for the toss of fig:rgd-opening (_m3_07.toss): L_2/L starts near 1 and
flips to -1 at each flip, while L_1/L and L_3/L take over for a short time. The sum of their squares is 1 (asserted)."""

import numpy as np

import _m3_07 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LL = np.array([k.I1, k.I2, k.I3]) * k.WW
LN = np.linalg.norm(LL, axis=1)
SH = LL / LN[:, None]
assert np.ptp(LN) / LN[0] < 1e-8 and np.allclose(np.sum(SH**2, axis=1), 1)
assert round(float(np.max(np.abs(SH[:, 0]))), 3) == 0.235 and round(float(np.max(SH[:, 2])), 3) == 0.972
# (a): L upright; omega leans from it in the plane x z; -omega x L at the tip of L points along -y (into the page side)
LV = np.array([0.0, 0.0, 1.6])
WV = np.array([0.75, 0.0, 1.25])
RATE = -np.cross(WV, LV)
RATE = 0.55 * RATE / np.linalg.norm(RATE)
assert abs(RATE @ LV) < 1e-12 and abs(RATE @ WV) < 1e-12
ALT = ("(a) A box drawn in space, with an upright arrow L from its centre and a second arrow omega that leans away "
       "from L. A curved arrow round omega shows the turn of the box. At the tip of L a short arrow, marked minus "
       "omega cross L, points sideways, at right angles to both. (b) A graph of L 1, L 2 and L 3 over L against time "
       "from 0 to 6 seconds. L 2 over L stays near plus or minus 1, changing sign about every 1.6 seconds. At each "
       "change L 3 over L rises to near 1 for a short time and L 1 over L swings to about plus or minus 0.24.")


@figure("m3-07-euler", size=(FULL, 2.4), panels=2, share=False, ratios=(0.85, 1.25), view=(-60, 18), alt=ALT)
def euler(a, b):
    # the body: a box tilted about the axis y, so that its axes are not along L
    size = np.array([1.1, 0.6, 0.25])
    t = np.radians(25)
    rot = np.array([[np.cos(t), 0, np.sin(t)], [0, 1, 0], [-np.sin(t), 0, np.cos(t)]])
    h = size / 2
    for pts, n in k.faces(-h, h):
        kk = (0.9, 0.8, 0.7)[int(np.argmax(np.abs(n)))]
        a.polygon3([tuple(rot @ np.array(p)) for p in pts], fill="ink", k=kk, opacity=1.0, edge="ink",
                   width=style.CTRL)
    for i, ln in ((0, 0.95), (1, 0.6), (2, 0.5)):
        e = np.zeros(3)
        e[i] = 1.0
        a.segment3(h[i] * rot @ e, ln * rot @ e, color="muted", width=style.CTRL)
        a.label(a.P(ln * rot @ e), str(i + 1), pos="right", color="mutedtext", size="small", gap=2)
    a.segment3((0, 0, 0), LV, color="series2", width=style.VECTOR, arrow=True)
    a.label(LV, r"\mathbf{L}", pos="left", color="series2", gap=2)
    a.segment3((0, 0, 0), WV, color="series1", width=style.VECTOR, arrow=True)
    a.label(WV, r"\boldsymbol\omega", pos="right", color="series1", gap=2)
    k.ring(a, 0.8 * WV, WV, 0.14, color="series1")
    a.segment3(LV, LV + RATE, color="ink", width=style.VECTOR, arrow=True)
    a.label(LV + RATE, r"-\boldsymbol\omega\times\mathbf{L}", pos="above right", gap=2)
    a.caption = r"$\mathbf{L}$ stays put, the body turns"

    f = ph.Frame(b, (0, 6.2), (-1.1, 1.1), box=(0, 0, 3.3, 2.0))
    f.axes("t", r"L_i/L", "s", "", xticks=[0, 2, 4, 6], yticks=[-1, 0, 1], xat=-1.1)
    b.path([f(0, 0), f(6.2, 0)], color="light", width=style.GRID)
    for i, col in ((1, "series2"), (0, "series1"), (2, "series3")):
        f.curve((k.TT, SH[:, i]), color=col, width=style.CURVE if i == 1 else style.VECTOR)
    b.label(f(0.35, 1.0), r"L_2", pos="below", color="series2", gap=2)
    first = k.TT < 0.5 * (k.CROSS[0] + k.CROSS[1])
    j = int(np.argmax(np.where(first, SH[:, 2], -np.inf)))
    b.label(f(k.TT[j], SH[j, 2]), r"L_3", pos="right", color="series3", gap=3)
    j = int(np.argmin(np.where(first, SH[:, 0], np.inf)))
    b.label(f(k.TT[j], SH[j, 0]), r"L_1", pos="below left", color="series1", gap=2)
    b.caption = r"the parts of $\mathbf{L}$ in the body"
