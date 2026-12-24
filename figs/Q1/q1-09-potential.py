"""Q1, Chapter 9, fig:frh-potential. The kinetic energy of an electron along a Franck-Hertz tube in the simplest
model: the field between the cathode (x = 0) and the grid (x = L) is uniform, the electron starts at rest, and it
gives E_x = 4.9 eV to an atom as soon as it has that much (a mean free path of zero). Behind the grid the retarding
voltage V_r = 1.5 V takes energy back over a gap drawn as a quarter of L. Three accelerating voltages: 4.5 V (no
collision, the electron reaches the collector with 3.0 eV), 5.5 V (one collision at x = 0.89 L, 0.6 eV at the grid,
turned back in the gap) and 8.0 V (one collision at x = 0.61 L, 3.1 eV at the grid, 1.6 eV at the collector).
The program checks these numbers.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the kinetic energy of an electron from 0 to 8 eV against its place in the tube, from the cathode at "
       "0 through the grid at L to the collector a quarter of L further. A dashed horizontal line marks 4.9 eV. Three "
       "lines start at 0 at the cathode. The line for 4.5 V rises straight to 4.5 eV at the grid and falls to 3.0 eV "
       "at the collector. The line for 5.5 V rises to 4.9 eV, drops to 0, rises to 0.6 eV at the grid and falls to 0 "
       "inside the gap, where it is labelled turned back. The line for 8.0 V rises to 4.9 eV, drops to 0, rises to "
       "3.1 eV at the grid and ends at 1.6 eV at the collector. A key at the top left names the three lines.")

EX, VR, GAP = 4.9, 1.5, 0.25
CASES = [(4.5, "series1"), (5.5, "series2"), (8.0, "series3")]


def track(va: float) -> list[tuple[float, float]]:
    """The points (x/L, K in eV) of the kinetic energy along the tube."""
    pts, x, k = [(0.0, 0.0)], 0.0, 0.0
    while x < 1:
        x_hit = x + (EX - k) / va
        if x_hit >= 1:
            k += va * (1 - x)
            x = 1.0
            pts.append((x, k))
            break
        pts += [(x_hit, EX), (x_hit, 0.0)]
        x, k = x_hit, 0.0
    end = k - VR
    if end >= 0:
        pts.append((1 + GAP, end))
    else:
        pts.append((1 + GAP * k / VR, 0.0))
    return pts


T = {va: track(va) for va, _ in CASES}
assert [f"{p[1]:.1f}" for p in T[4.5][-2:]] == ["4.5", "3.0"]
assert f"{T[5.5][1][0]:.2f}" == "0.89" and f"{T[5.5][-2][1]:.1f}" == "0.6" and T[5.5][-1][0] < 1 + GAP
assert f"{T[8.0][1][0]:.2f}" == "0.61" and [f"{p[1]:.1f}" for p in T[8.0][-2:]] == ["3.1", "1.6"]


@figure("q1-09-potential", size=(FULL, 2.9), alt=ALT)
def potential(c):
    g = ph.Frame(c, (0, 1 + GAP), (0, 8.5), box=(0, 0, 7.0, 4.0))
    g.axes("", "K", "", "eV", xticks=[0, 1, 1 + GAP], xticklabels=["0", "L", ""], yticks=range(0, 9, 2), grid=False)
    c.text(g(0, 0), "cathode", pos="below", size="footnotesize", gap=14)
    c.text(g(1, 0), "grid", pos="below", size="footnotesize", gap=14)
    c.text(g(1 + GAP, 0), "collector", pos="below", size="footnotesize", gap=14)
    c.segment(g(1, 0), g(1, 8.5), color="muted", width=style.CTRL, dash="dashed")
    c.segment(g(1 + GAP, 0), g(1 + GAP, 8.5), color="muted", width=style.CTRL)
    c.segment(g(0, EX), g(1, EX), color="muted", width=style.CTRL, dash="dashed")
    c.label(g(0, EX), r"4.9\ \mathrm{eV}", pos="above right", size="footnotesize", gap=2)
    for va, col in CASES:
        pts = T[va]
        g.curve(([p[0] for p in pts], [p[1] for p in pts]), color=col, width=style.CURVE)
    for i, (va, col) in enumerate(CASES):
        y = 8.0 - 0.75 * i
        c.segment(g(0.06, y), g(0.14, y), color=col, width=style.CURVE)
        c.label(g(0.14, y), rf"V_\mathrm{{a}} = {va:.1f}\ \mathrm{{V}}", pos="right", size="footnotesize",
                color=col, gap=3)
    x_mid = 1 + GAP / 2 + 0.01
    c.text(g(x_mid, 1.3), "turned", pos="center", size="footnotesize", color="series2", gap=0)
    c.text(g(x_mid, 0.75), "back", pos="center", size="footnotesize", color="series2", gap=0)
