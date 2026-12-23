"""Q1, Chapter 9, fig:frh-energy-gain. A sketch of the model of Rapior, Sengstock and Baev (2006): the kinetic energy
of an electron between the cathode (x = 0) and the grid (x = L) at the voltage of the first dip (a) and of the second
dip (b). The electron reaches the excitation energy E_x and goes on for one mean free path l before it collides; in
that stretch it gains the extra energy delta, and the collision takes all of E_x + delta. The field in (b) is about
twice that in (a), so delta is about twice as large. The ratio l/L = 0.12 is drawn far larger than in a real tube
(about 0.005), so that the extra energy can be seen.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels of the kinetic energy of an electron against its place from the cathode at 0 to the grid at L. A "
       "dashed horizontal line marks E x. Panel a, one collision: the energy rises in a straight line, passes E x, "
       "goes on rising over a stretch labelled l to E x plus delta 1 and falls to 0 at the grid. Panel b, two "
       "collisions: the line is steeper; it passes E x, rises over a stretch l to E x plus delta 2, falls to 0, rises "
       "again in the same way and falls to 0 at the grid. Delta 2 is larger than delta 1.")

ELL = 0.12                                   # l/L in the sketch


def saw(n: int) -> list[tuple[float, float]]:
    """The energy along the tube (x/L, K/E_x) for n collisions that end at the grid: the slope s obeys
    n (1 + s l) = s, so each collision takes 1 + s l."""
    s = n / (1 - n * ELL)
    top = 1 + s * ELL
    pts = [(0.0, 0.0)]
    for i in range(n):
        x1 = (i + 1) * top / s
        pts += [(x1, top), (x1, 0.0)]
    return pts


A1, A2 = saw(1), saw(2)
assert abs(A1[-1][0] - 1) < 1e-12 and abs(A2[-1][0] - 1) < 1e-12 and A2[1][1] - 1 > 2 * (A1[1][1] - 1)


def panel(p, pts, n, name):
    g = ph.Frame(p, (0, 1.05), (0, 1.6), box=(0, 0, 4.0, 2.8))
    g.axes("x", "K", xticks=[0, 1], xticklabels=["0", "L"], yticks=[], grid=False)
    p.segment(g(0, 1), g(1.05, 1), color="muted", width=style.CTRL, dash="dashed")
    p.label(g(0, 1), r"E_\mathrm{x}", pos="left", size="footnotesize", gap=3)
    g.curve(([q[0] for q in pts], [q[1] for q in pts]), color="series1", width=style.CURVE)
    x1, top = pts[1]
    s = top / x1
    xa = x1 - ELL
    p.segment(g(xa, 1), g(xa, 0.0), color="muted", width=style.CONSTR, dash="dotted")
    p.path([g(xa, 0.12), g(x1, 0.12)], color="ink", width=style.CTRL, arrow="<->")
    p.label(g((xa + x1) / 2, 0.12), r"\ell", pos="above", size="footnotesize", gap=1)
    p.path([g(x1 + 0.03, 1), g(x1 + 0.03, top)], color="ink", width=style.CTRL, arrow="<->")
    p.label(g(x1 + 0.03, (1 + top) / 2), name, pos="right", size="footnotesize", gap=2)
    assert abs(s * ELL - (top - 1)) < 1e-12


@figure("q1-09-energy-gain", size=(FULL, 2.4), panels=2, share=True, alt=ALT)
def energy_gain(a, b):
    panel(a, A1, 1, r"\delta_1")
    a.caption = "one collision"
    panel(b, A2, 2, r"\delta_2")
    b.caption = "two collisions"
