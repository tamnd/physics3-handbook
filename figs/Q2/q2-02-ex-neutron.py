"""Q2, Chapter 2, fig:sst-ex-neutron. The potential energy m g y of a neutron above a hard plate, 0.1025 peV for each
micrometre, and the lowest energy 1.41 peV, which a ball has at 13.8 micrometres (exr:sst-neutron, asserted).
"""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

assert f"{1.41 / 0.1025:.1f}" == "13.8"
ALT = ("The potential energy in units of a peV against the height from 0 to 40 micrometres. A wall stands at the "
       "height 0. From there a straight line rises from 0 to 4.1. A horizontal line at 1.41 meets it at 13.8 "
       "micrometres, and a dotted line leads from there down to the axis.")


@figure("q2-02-ex-neutron", size=(WIDE, 2.3), alt=ALT)
def ex_neutron(c):
    g = ph.Frame(c, (0, 40), (0, 4.2), box=(0, 0, 7.8, 3.6))
    g.axes(r"y\;(\mu\mathrm{m})", "U", "", "peV", xticks=[0, 10, 20, 30, 40], yticks=[0, 1, 2, 3, 4],
           over=(0.2, 0.1))
    c.polygon([g(-1.6, 0), g(0, 0), g(0, 4.2), g(-1.6, 4.2)], fill="muted!50", color="ink", width=style.AXIS)
    g.curve(lambda y: 0.1025 * y, n=2, color="ink")
    c.label(g(30, 3.075), "mgy", pos="above left", gap=3)
    c.segment(g(0, 1.41), g(40, 1.41), color="accent", width=style.CURVE)
    c.label(g(40, 1.41), "E_1", pos="right", color="accent", gap=4)
    c.segment(g(13.76, 1.41), g(13.76, 0), color="accent", width=style.CTRL, dash="dotted")
