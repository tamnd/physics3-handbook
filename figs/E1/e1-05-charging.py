"""E1, Chapter 5, fig:cap-charging. The voltage v = q/C of a capacitor against its charge q while it charges from 0
to Q, in the units Q and V. A narrow strip of width dq at q = 0.55 Q reaches up to the line: its area v dq is the
work to move the charge dq. The tinted triangle under the line is the work from 0 to Q, QV/2. The dashed rectangle
from (0, 0) to (Q, V) is QV, the energy that the battery gives."""

from phb.figlib import WIDE, figure, tint
from phb.figlib import physics as ph

ALT = ("A graph of the voltage v of a capacitor against its charge q: a straight line from the origin to the point "
       "Q, V. The triangle under the line is tinted and labelled one half Q V. A narrow dark strip under the line, "
       "of width d q, reaches up to the line. A dashed rectangle from the origin to Q, V holds the triangle and is "
       "labelled Q V.")


@figure("e1-05-charging", size=(WIDE, 2.2), alt=ALT)
def charging(c):
    f = ph.Frame(c, (0, 1.2), (0, 1.2), box=(0, 0, 4.4, 2.6))
    f.axes("q", "v", xticks=[0, 1], yticks=[0, 1], xticklabels=["0", "Q"], yticklabels=["0", "V"], grid=False)
    c.polygon([f(0, 0), f(1, 0), f(1, 1)], fill=tint("accent", 0.8), color=None)
    q0, dq = 0.55, 0.05
    c.polygon([f(q0, 0), f(q0 + dq, 0), f(q0 + dq, q0 + dq), f(q0, q0)], fill=tint("accent", 0.45), color="accent",
              width=0.5)
    c.path([f(0, 0), f(1.08, 1.08)], color="accent", width=1.2)
    c.label(f(1.08, 1.08), r"v = q/C", pos="right", color="accent")
    c.path([f(0, 1), f(1, 1), f(1, 0)], color="muted", width=0.7, dash="dashed")
    c.label(f(0.74, 0.3), r"\tfrac12 QV", pos="center")
    c.brace(f(q0 + dq, -0.02), f(q0, -0.02), r"\mathrm{d}q")
    c.label(f(q0, q0 + 0.02), r"v", pos="above left", gap=1.5)
