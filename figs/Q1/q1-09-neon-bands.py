"""Q1, Chapter 9, fig:frh-neon-bands. (a) The glowing layers between the grids of a neon tube in a simple model: the
field between the grids is uniform, and an electron excites an atom each time it has gained the energy e Delta V
since its last collision, after a first offset V_0. The layer k then lies at the fraction k Delta V/(V_a - V_0) of the
gap, for V_a = 40, 60 and 80 V. Delta V = 19.0 V and V_0 = 10.67 V come from the line through the three points of (b).
(b) The voltage at which the k-th layer appears, from Table 1 of the leaflet P6.2.4.3 of LD Didactic (k = 1 at 30 V,
2 at 48 V, 3 at 68 V), with the least-squares line V_a = V_0 + k Delta V. The program checks the slope and the
intercept, and that 80 V gives three layers.
"""

from _q1_01 import wl_rgb

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. Panel a: three horizontal strips, one above the other, labelled 40 V, 60 V and 80 V. Each strip "
       "has a vertical line at its left labelled first grid and one at its right labelled second grid. Orange bands "
       "cross the strips: one band at 40 V, two at 60 V and three at 80 V, and the bands sit closer to the left grid "
       "as the voltage rises. A note says model. Panel b: the voltage from 0 to 90 V against the number of layers k "
       "from 0 to 4. Three dots at 30, 48 and 68 V for k equal to 1, 2 and 3 lie on a straight line. A dashed "
       "horizontal line at 80 V meets the line at k equal to 3.65.")

TABLE1 = [(1, 30.0), (2, 48.0), (3, 68.0)]          # LD Physics Leaflets P6.2.4.3, Table 1
MN = sum(n for n, _ in TABLE1) / 3
MU = sum(u for _, u in TABLE1) / 3
DU = sum((n - MN) * (u - MU) for n, u in TABLE1) / sum((n - MN) ** 2 for n, _ in TABLE1)
U0 = MU - DU * MN
assert f"{DU:.2f}" == "19.00" and f"{U0:.2f}" == "10.67"
N80 = (80 - U0) / DU
assert f"{N80:.2f}" == "3.65" and int(N80) == 3
GLOW = wl_rgb(610)


@figure("q1-09-neon-bands", size=(FULL, 2.7), panels=2, ratios=(1.25, 1), share=False, alt=ALT)
def neon_bands(a, b):
    x0, x1 = 0.9, 4.3
    for i, u in enumerate((40, 60, 80)):
        y = 2.6 - 1.05 * i
        a.rounded_rect(x0 - 0.05, y - 0.32, x1 + 0.05, y + 0.32, 0.08, color="muted", width=style.CTRL)
        n = int((u - U0) / DU)
        for k in range(1, n + 1):
            xm = x0 + (x1 - x0) * k * DU / (u - U0)
            for w, op in ((0.16, 0.35), (0.08, 0.75)):
                a.polygon([(xm - w, y - 0.3), (xm + w, y - 0.3), (xm + w, y + 0.3), (xm - w, y + 0.3)],
                          fill=GLOW, color=None, opacity=op)
        a.segment((x0, y - 0.38), (x0, y + 0.38), color="ink", width=style.VECTOR, dash="dashed")
        a.segment((x1, y - 0.38), (x1, y + 0.38), color="ink", width=style.VECTOR, dash="dashed")
        a.label((x0, y), rf"{u}\ \mathrm{{V}}", pos="left", size="footnotesize", gap=5)
    a.text((x0, 3.0), "first grid", pos="above", size="footnotesize", gap=3)
    a.text((x1, 3.0), "second grid", pos="above", size="footnotesize", gap=3)
    a.text(((x0 + x1) / 2, 3.0), "model", pos="above", size="footnotesize", color="muted", gap=3)
    a.caption = "glowing layers"
    g = ph.Frame(b, (0, 4), (0, 90), box=(0, 0, 3.2, 3.0))
    g.axes("k", r"V_\mathrm{a}", "", "V", xticks=range(0, 5), yticks=range(0, 91, 30), grid=False)
    g.curve(lambda n: U0 + DU * n, 0, 4, color="series1", width=style.CTRL)
    b.segment(g(0, 80), g(N80, 80), color="muted", width=style.CTRL, dash="dashed")
    b.segment(g(N80, 80), g(N80, 0), color="muted", width=style.CTRL, dash="dashed")
    b.label(g(N80, 0), f"{N80:.2f}", pos="above right", size="footnotesize", gap=2)
    for n, u in TABLE1:
        b.point(g(n, u), color="ink", r=2.2)
    b.caption = "voltage and layers"
