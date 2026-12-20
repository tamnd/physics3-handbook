"""M2, Chapter 7, fig:trw-exr-sketch, for exr:trw-sketch-join.

A triangular pulse of height 4.0 cm and width 0.60 m with its centre at x = -0.90 m at t = 0, on a light string
(x < 0) that meets a string of 9 times the mass per length at the same tension at x = 0 (Z2/Z1 = 3, R = -1/2,
T = 1/2). The grid is 0.10 m by 1 cm, drawn square. The answer (not drawn): when the incident centre would be at
0.60 m, the reflected pulse is 2.0 cm deep, 0.60 m wide, centred at -0.60 m; the transmitted pulse is 2.0 cm high,
0.20 m wide, centred at 0.20 m. The grid runs from -1.3 to 0.7 m and from -3 to 5 cm, so the reader can draw both.
"""

import numpy as np

from phb.figlib import FULL, figure, style

X0, X1, Y0, Y1 = -1.3, 0.7, -3, 5           # m and cm
K = 0.1                                     # m of drawing for 1 cm of height, so the grid is square
XC, HW, HP = -0.9, 0.3, 4.0                 # the centre, the half-width (m) and the height (cm) of the pulse

ALT = ("A grid of squares, 0.1 metres wide and 1 centimetre high, from minus 1.3 to 0.7 metres and from minus 3 to "
       "5 centimetres. A thin string lies along the zero line on the left and a thick string on the right of a dot "
       "at x equals 0. On the thin string a triangular pulse, 4 centimetres high, has its base from minus 1.2 to "
       "minus 0.6 metres and its peak at minus 0.9 metres. An arrow shows that it moves to the right.")


@figure("m2-07-exr-sketch", size=(FULL, 2.3), alt=ALT)
def sketch(c):
    c.view(X0 - 0.12, X1 + 0.12, K * Y0 - 0.2, K * Y1 + 0.12)
    for i in range(round((X1 - X0) / 0.1) + 1):
        x = X0 + 0.1 * i
        c.segment((x, K * Y0), (x, K * Y1), color="light", width=style.GRID)
    for j in range(Y0, Y1 + 1):
        c.segment((X0, K * j), (X1, K * j), color="light", width=style.GRID)
    for x in np.arange(-1.2, 0.61, 0.2):
        c.label((x, K * Y0), f"{x:.1f}".replace("-0.0", "0").replace("0.0", "0"), pos="below", gap=2,
                size="footnotesize")
    c.label((X1, K * Y0 - 0.1), "x\\ (\\mathrm{m})", pos="below left", gap=2)
    for j in (-2, 0, 2, 4):
        c.label((X0, K * j), f"{j}", pos="left", gap=2, size="footnotesize")
    c.label((X0, K * Y1), "y\\ (\\mathrm{cm})", pos="above", gap=2)
    c.path([(X0, 0), (XC - HW, 0), (XC, K * HP), (XC + HW, 0), (0, 0)], color="ink", width=1.0)
    c.segment((0, 0), (X1, 0), color="ink", width=2.4)
    c.point((0, 0), r=2.0, color="ink")
    c.arrow((XC + 0.15, K * HP + 0.06), (XC + 0.45, K * HP + 0.06))
    c.label((-0.45, 0), "\\mu", pos="above", gap=3)
    c.label((0.35, 0), "9\\mu", pos="above", gap=4)
