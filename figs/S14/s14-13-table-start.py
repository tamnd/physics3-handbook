"""S14, Chapter 13, fig:nla-table-start (04-nla-table-pulley). The block of ex:nla-table (m1 = 2.0 kg, mu_s = 0.30,
mu_k = 0.20; TP_* of _s14_13b.py) against the hanging mass m2, from 0 to 1.5 kg. (a) The acceleration: zero up to
mu_s m1 = 0.60 kg, then (m2 - mu_k m1) g / (m1 + m2), which starts at 0.7546 m/s^2; dashed, m2 g / (m1 + m2) for a
table with no friction. (b) The tension: m2 g at rest, then m2 (g - a), which starts at 5.433 N below the weight
5.886 N; dashed, the weight m2 g of the hanging mass. A dotted line at 0.60 kg marks the start in both panels.
"""

from _s14_13b import G, TP_A_START, TP_M1, TP_MUK, TP_MUS, TP_START, TP_T_START, table_a

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert (TP_M1, TP_MUS, TP_MUK) == (2.0, 0.30, 0.20)

ALT = ("Two graphs, one above the other, against the hanging mass m 2 in kilograms, from 0 to 1.5. (a) The "
       "acceleration a in metres per second squared. A solid line lies on zero up to 0.6 kilograms, marked at rest. "
       "There it jumps up to a dot near 0.75, and from the dot a curve rises to the right, marked slides. A dashed "
       "curve above it starts at zero and rises faster, marked no friction. (b) The tension F T in newtons. A solid "
       "line rises from zero along a dashed straight line, the weight m 2 g, up to 0.6 kilograms. There it drops a "
       "little to a dot below the dashed line, and from the dot it rises to the right, below the dashed line. A "
       "dotted vertical line at 0.6 kilograms crosses both graphs.")

X1 = 1.5                 # kg, the end of the axis


@figure("s14-13-table-start", size=(4.8, 3.4), panels=2, cols=1, aspect="auto", share=False, alt=ALT)
def table_start(a, b):
    for p in (a, b):
        p.view(-0.45, 4.6, -0.32, 1.42)        # one window for both panels, so that the mass axes line up
    a.caption = "the acceleration"
    f = ph.Frame(a, (0, X1), (0, 5), box=(0.0, 0.0, 3.9, 1.15))
    f.axes("m_2", "a", "kg", "m/s^2", xticks=(0, 0.3, 0.6, 0.9, 1.2, 1.5), yticks=(0, 1, 2, 3, 4, 5),
           over=(0.05, 0.08))
    f.curve(lambda m: m * G / (TP_M1 + m), 0.0, X1, color="muted", dash="dashed")
    a.path([f(0, 0), f(TP_START, 0)], color="ink", width=style.CURVE)
    a.path([f(TP_START, 0), f(TP_START, TP_A_START)], color="ink", width=style.CTRL, dash="dashed")
    f.curve(lambda m: table_a(TP_M1, m, TP_MUK), TP_START, X1, color="ink", width=style.CURVE)
    f.point(TP_START, TP_A_START, r=2.0, color="ink")
    a.path([f(TP_START, 0), f(TP_START, 5)], color="muted", width=style.CTRL, dash="dotted")
    a.text(f(0.4, 0.7), "at rest", pos="center")
    a.text(f(1.22, 1.45), "slides", pos="center")
    a.text(f(1.05, 4.3), "no friction", pos="left", color="muted")

    b.caption = "the tension"
    g = ph.Frame(b, (0, X1), (0, 15), box=(0.0, 0.0, 3.9, 1.15))
    g.axes("m_2", "F_T", "kg", "N", xticks=(0, 0.3, 0.6, 0.9, 1.2, 1.5), yticks=(0, 5, 10, 15), over=(0.05, 0.08))
    g.curve(lambda m: m * G, 0.0, X1, color="series1", dash="dashed")
    b.path([g(0, 0), g(TP_START, TP_START * G)], color="series4", width=style.CURVE)
    b.path([g(TP_START, TP_START * G), g(TP_START, TP_T_START)], color="series4", width=style.CTRL, dash="dashed")
    g.curve(lambda m: m * (G - table_a(TP_M1, m, TP_MUK)), TP_START, X1, color="series4")
    g.point(TP_START, TP_T_START, r=2.0, color="series4")
    b.path([g(TP_START, 0), g(TP_START, 15)], color="muted", width=style.CTRL, dash="dotted")
    b.label(g(1.2, 1.2 * G), "m_2 g", pos="above left", gap=6, color="series1")
    b.label(g(1.35, 1.35 * (G - table_a(TP_M1, 1.35, TP_MUK))), "F_T", pos="below right", gap=3, color="series4")
