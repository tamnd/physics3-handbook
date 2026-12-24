"""Q1, Chapter 9, fig:frh-modern-curve. The Franck-Hertz curve of a commercial mercury tube at 170 degrees Celsius,
Fig. 3 of Rapior, Sengstock and Baev (2006) as read from the image (data/Q1/rapior2006): the current to the anode in
nA against the accelerating voltage. Each dip from the 4th to the 12th is placed at the vertex of a parabola fitted by
least squares to the five readings within 0.5 V of its lowest reading (dip_voltages below, used again by
q1-09-peak-order.py). The dashed lines mark the 4th and the 12th dip.
The program checks the dips of the text: 19.41 V and 58.60 V, 39.19 V apart, a mean spacing of 4.90 V.
"""

from _q1_01 import rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the collector current from 0 to 35 nA against the accelerating voltage from 0 to 60 V. The current "
       "stays below 1 nA up to about 15 V and then oscillates with a growing amplitude: small dips near 19 and 24 V, "
       "then larger ones, while the peaks rise to about 33 nA near 56 V. The dips from the 4th to the 12th are "
       "numbered. Dashed vertical lines mark the 4th dip at 19.4 V and the 12th at 58.6 V, and a double arrow between "
       "them is labelled 39.19 V = 8 × 4.90 V.")

PTS = [(float(r["voltage_V"]), float(r["current_nA"])) for r in rows("rapior2006", "fig3-curve")]


def parabola_vertex(pts):
    """The x of the vertex of the least-squares parabola through the points (x, y)."""
    x0 = pts[len(pts) // 2][0]
    xs = [x - x0 for x, _ in pts]
    ys = [y for _, y in pts]
    s = [sum(x ** k for x in xs) for k in range(5)]
    t = [sum(y * x ** k for x, y in zip(xs, ys)) for k in range(3)]
    m = [[s[0], s[1], s[2], t[0]], [s[1], s[2], s[3], t[1]], [s[2], s[3], s[4], t[2]]]
    for i in range(3):
        m[i] = [v / m[i][i] for v in m[i]]
        for r in range(3):
            if r != i:
                m[r] = [a - m[r][i] * b for a, b in zip(m[r], m[i])]
    return x0 - m[1][3] / (2 * m[2][3])


def dip_voltages(pts=PTS):
    """The dips above 16 V: a reading lower than the one before it and the lowest within 1 V on each side."""
    cur = [y for _, y in pts]
    out = []
    for k in range(4, len(pts) - 2):
        if pts[k][0] > 16 and cur[k] < cur[k - 1] and cur[k] == min(cur[max(0, k - 4):k + 5]):
            out.append(parabola_vertex(pts[k - 2:k + 3]))
    return out


DIPS = dip_voltages()
assert len(DIPS) == 9 and f"{DIPS[0]:.2f}" == "19.41" and f"{DIPS[-1]:.2f}" == "58.60"
assert f"{DIPS[-1] - DIPS[0]:.2f}" == "39.19" and f"{(DIPS[-1] - DIPS[0]) / 8:.2f}" == "4.90"


@figure("q1-09-modern-curve", size=(FULL, 2.9), alt=ALT)
def modern_curve(c):
    g = ph.Frame(c, (0, 60), (0, 35), box=(0, 0, 8.0, 4.0))
    g.axes("V_\\mathrm{a}", "I", "V", "nA", xticks=range(0, 61, 10), yticks=range(0, 36, 5), grid=False)
    for v in (DIPS[0], DIPS[-1]):
        c.segment(g(v, 0), g(v, 34), color="muted", width=style.CTRL, dash="dashed")
    g.curve(([x for x, _ in PTS], [y for _, y in PTS]), color="series1", width=style.CURVE)
    for k, v in enumerate(DIPS, start=4):
        y = min(i for x, i in PTS if abs(x - v) < 0.3)
        pos = {4: "above left", 5: "above", 6: "above", 12: "below right"}.get(k, "below")
        c.label(g(v, y), str(k), pos=pos, size="footnotesize", gap=3)
    c.path([g(DIPS[0], 34), g(DIPS[-1], 34)], color="ink", width=style.CTRL, arrow="<->")
    c.label(g((DIPS[0] + DIPS[-1]) / 2, 34),
            rf"{DIPS[-1] - DIPS[0]:.2f}\ \mathrm{{V}} = 8 \times {(DIPS[-1] - DIPS[0]) / 8:.2f}\ \mathrm{{V}}",
            pos="above", size="footnotesize", gap=2)
