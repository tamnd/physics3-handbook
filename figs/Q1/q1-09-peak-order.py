"""Q1, Chapter 9, fig:frh-peak-order. (a) The voltages of the dips 4 to 12 of the curve of Rapior, Sengstock and Baev
(2006) (data/Q1/rapior2006, found as in q1-09-modern-curve.py) against their order k, with the least-squares line,
and the three maxima of Kurve 3 of Franck and Hertz (1914) (data/Q1/franck-hertz1914, the highest reading of each
hump) against their order, with their line. (b) The residuals of the dips from their line, with the least-squares
parabola through them. The program checks the numbers of the text: the slopes 4.893 V and 4.915 V, the intercept
-0.20 V of the 1914 line, and the quadratic coefficient 0.0236 V.
"""

from _q1_01 import rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels against the order k of a dip or a peak. Panel a: the voltage from 0 to 60 V against k from 0 to 12. "
       "Nine dots for the dips 4 to 12 of the modern curve lie on a straight line from about 19 V to about 59 V. Three "
       "squares for the peaks 1 to 3 of 1914 lie near 4.8, 9.6 and 14.6 V on a second line that passes close to the "
       "origin. Panel b: the residuals of the nine dots from their line, from minus 0.2 to plus 0.3 V, against k from "
       "4 to 12. They form a U: positive at both ends and negative in the middle, and a parabola follows them.")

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




def polyfit(xs, ys, deg):
    """Least-squares polynomial coefficients c0, c1, ... of degree deg."""
    n = deg + 1
    m = [[sum(x ** (i + j) for x in xs) for j in range(n)] + [sum(y * x ** i for x, y in zip(xs, ys))]
         for i in range(n)]
    for i in range(n):
        m[i] = [v / m[i][i] for v in m[i]]
        for r in range(n):
            if r != i:
                m[r] = [a - m[r][i] * b for a, b in zip(m[r], m[i])]
    return [m[i][n] for i in range(n)]


DIPS = dip_voltages()
KS = list(range(4, 4 + len(DIPS)))
assert len(DIPS) == 9
A, B = polyfit(KS, DIPS, 1)
Q = polyfit(KS, DIPS, 2)
RES = [v - (A + B * k) for k, v in zip(KS, DIPS)]
K3 = [(float(r["voltage_V"]), float(r["current_div"])) for r in rows("franck-hertz1914", "kurven") if r["curve"] == "3"]
OLD = []
for i in range(1, len(K3) - 1):
    if K3[i][1] > K3[i - 1][1] and K3[i][1] >= K3[i + 1][1]:
        j = i
        while K3[j + 1][1] == K3[i][1]:
            j += 1
        OLD.append(sum(p[0] for p in K3[i:j + 1]) / (j + 1 - i))
A0, B0 = polyfit([1, 2, 3], OLD, 1)
assert f"{B:.3f}" == "4.893" and f"{B0:.3f}" == "4.915" and f"{A0:.2f}" == "-0.20" and f"{Q[2]:.4f}" == "0.0236"


@figure("q1-09-peak-order", size=(FULL, 2.6), panels=2, ratios=(1.1, 1), share=False, alt=ALT)
def peak_order(a, b):
    g = ph.Frame(a, (0, 12.5), (0, 60), box=(0, 0, 4.2, 3.2))
    g.axes("k", "V_k", "", "V", xticks=range(0, 13, 2), yticks=range(0, 61, 20), grid=False)
    g.curve(lambda k: A + B * k, 3, 12.5, color="series1", width=style.CTRL)
    g.curve(lambda k: A0 + B0 * k, 0, 4, color="series2", width=style.CTRL)
    for k, v in zip(KS, DIPS):
        a.point(g(k, v), color="series1", r=1.9)
    for k, v in zip((1, 2, 3), OLD):
        p = g(k, v)
        a.polygon([p + (-0.07, -0.07), p + (0.07, -0.07), p + (0.07, 0.07), p + (-0.07, 0.07)], fill="white",
                  color="series2", width=style.VECTOR)
    a.text(g(8, A + B * 8), "2006, dips", pos="above left", size="footnotesize", color="series1", gap=4)
    a.text(g(3, OLD[2]), "1914, peaks", pos="below right", size="footnotesize", color="series2", gap=4)
    a.caption = "positions"
    h = ph.Frame(b, (3.5, 12.5), (-0.25, 0.35), box=(0, 0, 3.8, 3.2))
    h.axes("k", "", "", "", xticks=range(4, 13, 2), yticks=[-0.2, 0, 0.2], xat=-0.25, grid=False)
    b.segment(h(3.5, 0), h(12.5, 0), color="muted", width=style.CONSTR)
    b.text(h(3.5, 0.35) + (0.15, 0.25), "residual (V)", pos="right", size="footnotesize")
    h.curve(lambda k: Q[0] + Q[1] * k + Q[2] * k * k - (A + B * k), 3.7, 12.3, color="series1", width=style.CTRL)
    for k, r in zip(KS, RES):
        b.point(h(k, r), color="series1", r=1.9)
    b.caption = "residuals from the line"
