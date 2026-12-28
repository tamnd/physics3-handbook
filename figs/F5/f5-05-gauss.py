"""F5, Chapter 5, fig:qdr-gauss. The nodes and weights of the Gauss-Legendre rules.

(a) The Legendre polynomial P_4 on [-1, 1], against t, from legendre of _f5_05, in accent, with its four roots, the nodes of the
four-point rule, as ink dots. (b) The weights against the nodes from gauss_nodes of _f5_05, as GaussNodes of
examples/F5/quad gives them: ink dots joined by a thin line for 4 points, accent dots for 8 points and hollow dots
for 16 points. The weights of each rule add up to 2.
"""

from _f5_05 import gauss_nodes, legendre

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

RULES = {n: sorted(zip(*gauss_nodes(n))) for n in (4, 8, 16)}
assert f"{RULES[4][3][0]:.6f}" == "0.861136" and f"{RULES[4][2][1]:.6f}" == "0.652145"
assert all(abs(sum(w for _, w in r) - 2) < 1e-13 for r in RULES.values())

ALT = ("Two graphs against t from -1 to 1. Left: an accent curve of P4 starts at 1 at t = -1, dips to about -0.43, "
       "rises to 0.375 at t = 0, dips again and returns to 1 at t = 1. Four black dots on the t axis, at about -0.86, "
       "-0.34, 0.34 and 0.86, mark where the curve crosses zero. Right: the weight w, from 0 to about 0.7, against "
       "the node. Four black dots joined by a line rise from 0.35 near the ends to 0.65 in the middle and are "
       "labelled n = 4. Eight accent dots form a lower arch up to about 0.36, labelled n = 8. Sixteen hollow dots "
       "form the lowest arch, up to about 0.19, labelled n = 16. In each set the dots crowd towards the ends, where "
       "the weights are smallest.")


@figure("f5-05-gauss", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def gaussfig(a, b):
    g = ph.Frame(a, (-1.08, 1.08), (-0.55, 1.1), box=(0, 0, 2.3, 1.7))
    g.axes("t", "P_4", "", "", xticks=[-1, 0, 1], yticks=[0, 1], grid=False, xat=0, yat=-1.08)
    xs = [-1 + i / 150 for i in range(1, 300)]
    g.curve(([-1] + xs + [1], [1] + [legendre(4, x)[0] for x in xs] + [1]), color="accent")
    for x, _ in RULES[4]:
        g.point(x, 0, r=1.8)
    a.caption = "the polynomial"
    h = ph.Frame(b, (-1.08, 1.08), (0, 0.72), box=(0, 0, 2.3, 1.7))
    h.axes("t", "w", "", "", xticks=[-1, 0, 1], yticks=[0, 0.25, 0.5], yticklabels=["0", "1/4", "1/2"], grid=False)
    xs, ws = zip(*RULES[4])
    h.curve((xs, ws), color="ink", width=style.CTRL)
    for x, w in RULES[4]:
        h.point(x, w, r=1.8)
    for x, w in RULES[8]:
        h.point(x, w, r=1.6, color="accent")
    for x, w in RULES[16]:
        h.point(x, w, r=1.6, hollow=True)
    b.label(h(0.34, 0.652), "n = 4", pos="above right")
    b.label(h(0.18, 0.36), "n = 8", pos="above right", color="accent")
    b.label(h(0.0, 0.19), "n = 16", pos="above")
    b.caption = "the weights"
