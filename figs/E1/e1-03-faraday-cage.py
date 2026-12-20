"""E1, Chapter 3, fig:gau-faraday-cage. A cage of long parallel wires in a uniform field E0 across them, seen end on.
The wires are joined, so they form one conductor with no net charge; the charge on each wire is solved for so that
all wires have the same potential (cage, 2k = 1). (a) Field lines of the cage of 12 wires of radius 0.02 on a circle
of radius 1 (drawn three times larger, at radius 0.06, so that they show), traced from the left; a line that
ends on a wire is continued on the right by the mirror line, since the charges are odd in x. Few lines reach
the inside. (b) The field at the centre over E0 against the number of wires from 4 to 24, for wire radii 0.005
and 0.02 (in units of the cage radius): it falls as the wires get more numerous, and the thicker wires shield
better (assert). The model puts one line charge in each wire, which holds
while the wires are thin compared with the gaps between them."""

import math

import numpy as np
from _e1_03 import Frame, draw_lines
from _e1_03b import cage, cage_field, trace_fn

from phb.figlib import FULL, figure, style, tint

NW, RW = 12, 0.02
CS, LAM = cage(NW, rw=RW)
assert abs(LAM.sum()) < 1e-12
BOX = (-2.6, 2.6, -1.8, 1.8)


def centre(n, rw):
    cs, lam = cage(n, rw=rw)
    return math.hypot(*cage_field(0.0, 0.0, cs, lam))


NS = np.arange(4, 25, 2)
CURVES = {rw: np.array([centre(int(n), rw) for n in NS]) for rw in (0.005, 0.02)}
for rw, e in CURVES.items():
    assert np.all(np.diff(e) < 0) and np.all(e > 0)
assert np.all(CURVES[0.02] < CURVES[0.005])
assert CURVES[0.02][-1] < 0.1  # "to below one tenth" in the ALT
E12 = centre(NW, RW)
assert 0.1 < E12 < 0.3


def keep(x, y):
    if not (BOX[0] - 0.01 <= x <= BOX[1] + 0.01 and abs(y) <= BOX[3]):
        return False
    return bool(np.min(np.hypot(CS[:, 0] - x, CS[:, 1] - y)) > 1.6 * RW)


def lines():
    out = []
    fn = lambda x, y: cage_field(x, y, CS, LAM)
    for y0 in np.linspace(-1.6, 1.6, 17):
        pts = trace_fn(fn, (BOX[0], y0), h=0.01, nmax=1200, keep=keep)
        out.append(pts)
        if pts[-1][0] < BOX[1] - 0.05:
            back = pts[::-1].copy()
            back[:, 0] *= -1
            out.append(back)
    return out


ALT = ("(a) A ring of twelve thin wires, drawn larger than their modelled size, seen end on, in a field that "
       "points to the right. Field lines come from the left; most end on the wires of the left half, and new "
       "lines start on the wires of the right half. Only a few lines pass through the inside of the ring, far "
       "apart. (b) A graph of the field at the centre of the cage, as a fraction of the outside field, against "
       "the number of wires from 4 to 24, for two wire thicknesses. It falls as the wires get more numerous, to "
       "below one tenth, and the thicker wires shield better.")


@figure("e1-03-faraday-cage", size=(FULL, 2.4), panels=2, ratios=(1.3, 1), share=False, alt=ALT)
def fcage(a, b):
    t = np.linspace(0, 2 * math.pi, 121)
    a.path(np.stack([np.cos(t), np.sin(t)], axis=1), color="muted", width=style.GRID, dash="dashed")
    draw_lines(a, lines(), width=style.CTRL, heads=(0.2, 0.85), clip=BOX)
    for (x, y) in CS:
        a.circle((x, y), 3 * RW,  # drawn three times larger than the model, so that they show
                 color="ink", width=style.CTRL, fill=tint("muted", 0.5))
    a.label((BOX[1], BOX[3]), r"\mathbf{E}_0", pos="above left")
    a.caption = "12 wires"

    f = Frame(b, (0, 24), (0, 0.7), (0, 0, 2.6, 2.2))
    f.axes(r"n", r"E_\text{centre}/E_0", xticks=(0, 8, 16, 24), yticks=(0, 0.2, 0.4, 0.6))
    f.curve(NS, CURVES[0.005], color="ink", width=style.VECTOR, dash="dashed")
    f.curve(NS, CURVES[0.02], color="accent")
    f.mark(NW, E12, color="accent")
    b.label(f(14, CURVES[0.005][5]), r"r_w = 0.005", pos="above right", halo=True)
    b.label(f(8, CURVES[0.02][2]), r"r_w = 0.02", pos="below left", color="accent", halo=True)
    b.caption = "the field at the centre"
