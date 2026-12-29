"""E4, Chapter 1, fig:bnd-exr-length. The field at the front of a bare tin against the length of the tray.

The change of the field at the front of the bare tin of 73 mm (a = 36.5 mm) from 2 E0, in per cent, in a tray
W = 0.30 m wide and L = 0.36, 0.45, 0.54, 0.72 and 0.90 m long (dots, from tray_series of _e4_01, as in
exr:bnd-tray-length: +3.20, +1.50, +0.44, -0.85, -1.60, asserted to 0.01); the walls only, -4.5 % (dashed), which an
endless tray reaches (rowcol.py: -4.51).
"""

import numpy as np

from _e4_01 import tray_series
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W, A = 0.30, 0.0365
LS = [0.36, 0.45, 0.54, 0.72, 0.90]
TEXT = [3.20, 1.50, 0.44, -0.85, -1.60]
WALLS = -4.51
H = 1e-7


def front(length):
    v, _, res = tray_series(length, W, A, -1)
    assert res < 1e-4
    x = -A - 2e-7
    e = -(v(np.array(x + H), np.array(0.0)) - v(np.array(x - H), np.array(0.0))) / (2 * H) * length
    return (abs(float(e)) / 2 - 1) * 100


CHANGE = [front(L) for L in LS]
for got, want in zip(CHANGE, TEXT):
    assert abs(got - want) < 0.01, (got, want)

ALT = ("The change of the field at the front of a bare tin in per cent against the length of the tray from 0.3 "
       "to 1 metre. Five dots fall from plus 3.2 at 0.36 metres through zero near 0.6 metres to minus 1.6 at 0.9 "
       "metres. A dashed line at minus 4.5 per cent, the walls only, lies below them all.")


@figure("e4-01-exr-length", size=(FULL * 0.8, 2.0), alt=ALT)
def length(c):
    f = ph.Frame(c, (0.3, 1.0), (-5.0, 4.0), box=(0, 0, 3.6, 2.0))
    f.axes("L", "\\Delta E/2E_0", "m", "\\%", xticks=[0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0],
           yticks=[-4, -2, 0, 2, 4], grid=False)
    c.segment(f(0.3, 0), f(1.0, 0), color="muted", width=style.GRID)
    f.curve(lambda x: WALLS, color="ink", dash="dashed")
    for L, d in zip(LS, CHANGE):
        f.point(L, d, color="ink")
    c.text(f(0.98, WALLS), "walls only", pos="above left", size="footnotesize")
