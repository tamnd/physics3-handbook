"""R1, Chapter 4, fig:lrt-add and the moving figure lrt-add. Relativistic velocity addition (eq:lrt-add).

(a) Two equal speeds beta_1 = beta_2 added: the relativistic sum 2 beta/(1 + beta^2) against the Galilean sum 2 beta
(dashed), which crosses 1 at beta = 0.5. A dot at 0.6, where the sum is 0.882 (ex:lrt-probe).
(b) A body at u' in a rocket at 0.6c: u = (u' + 0.6c)/(1 + 0.6 u'/c) from -c to c, against the Galilean u' + 0.6c
(dashed, drawn up to u = c). The dashed lines u = c and u = -c bound both panels.
"""

from _r1_04b import add

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

V = 0.6
assert add(-1.0, V) == -1.0 and add(1.0, V) == 1.0 and round(add(V, V), 3) == 0.882

ALT = ("Two graphs side by side. The first shows the sum of two equal speeds against one of them, from 0 to c. "
       "The Galilean sum, dashed, is a straight line that crosses the dashed line of the speed of light at 0.5 c "
       "and goes on to 2 c. The relativistic sum bends below it and nears c without reaching it; a dot marks "
       "0.882 c for two speeds of 0.6 c. The second graph shows the speed u for the Earth of a body that moves "
       "at u prime in a rocket at 0.6 c, for u prime from minus c to c. The curve runs from minus c to c and "
       "passes 0.6 c at u prime equal to 0 and 0.882 c at u prime equal to 0.6 c. The dashed Galilean line "
       "lies 0.6 c above the diagonal and passes c at u prime equal to 0.4 c.")


@figure("r1-04-add", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def add_fig(a, b):
    f = ph.Frame(a, (0, 1), (0, 2), box=(0, 0, 2.2, 1.8))
    f.axes(r"\beta_1 = \beta_2", r"u/c", xticks=[0, 0.25, 0.5, 0.75, 1.0], yticks=[0, 0.5, 1.0, 1.5, 2.0])
    a.path([f(0, 1), f(1, 1)], color="muted", width=style.CONSTR, dash="dashed")
    f.curve(lambda x: 2 * x, 0, 1, color="ink", width=style.CURVE, dash="dashed")
    f.curve(lambda x: add(x, x), 0, 1, color="accent", n=200)
    f.point(0.6, add(0.6, 0.6), color="accent", r=2.2)
    a.label(f(0.6, add(0.6, 0.6)), "0.882", pos="below right", gap=3)
    a.text(f(0.72, 1.44), "Galilean", pos="left", gap=4)
    a.caption = "two equal speeds"
    g = ph.Frame(b, (-1, 1), (-1, 1.2), box=(0, 0, 2.2, 1.8))
    g.axes(r"u'/c", r"u/c", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[-1, -0.5, 0, 0.5, 1])
    for y in (-1.0, 1.0):
        b.path([g(-1, y), g(1, y)], color="muted", width=style.CONSTR, dash="dashed")
    g.curve(lambda x: x + V, -1, 1 - V, color="ink", width=style.CURVE, dash="dashed")
    g.curve(lambda x: add(x, V), -1, 1, color="accent", n=200)
    g.point(0.0, V, color="accent", r=2.2)
    g.point(V, add(V, V), color="accent", r=2.2)
    b.label(g(V, add(V, V)), "0.882", pos="below right", gap=3)
    b.label(g(0.0, V), "0.6", pos="below right", gap=3)
    b.text(g(0.25, 0.85), "Galilean", pos="left", gap=4)
    b.caption = "a rocket at $0.6c$"
