"""B2, Chapter 4, fig:pwp-rankine-loop, Section 2. The simple Rankine cycle as a loop of four machines, not to scale:
the pump raises the water from the pressure of the condenser to that of the boiler (1 to 2), the boiler warms, boils
and superheats it (2 to 3), the turbine lets it expand and drives the generator (3 to 4), and the condenser turns it
back into water (4 to 1). The arrows mark the heat in q_in, the work of the turbine w_t, the work of the pump w_p and
the heat out q_out, each per kilogram as in eq:pwp-steady."""

from phb.figlib import figure, style, tint

ALT = ("A loop of pipe with four machines. On the left a tall box, the boiler, takes in the heat q in from below. A "
       "pipe leaves its top at point 3 and runs right to a turbine, drawn as a widening trapezoid, which gives out "
       "the work w t. The turbine sends its steam down at point 4 into a box at the lower right, the condenser, which "
       "gives out the heat q out. A pipe runs left from the condenser at point 1 to a round pump, which takes in "
       "the work w p, and the pump sends the water up into the boiler at point 2. Small arrows on the pipe show the "
       "flow going round.")


def mid(c, p, q):
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    d = ((q[0] - p[0]) * 0.03, (q[1] - p[1]) * 0.03)
    c.path([(m[0] - d[0], m[1] - d[1]), (m[0] + d[0], m[1] + d[1])], color="ink", width=style.CURVE, arrow="->")


@figure("b2-04-rankine-loop", size=(4.4, 2.6), aspect="equal", alt=ALT)
def loop(c):
    # the boiler
    c.rounded_rect(0.0, 0.5, 0.8, 1.9, 0.05, color="ink", width=style.CTRL, fill=tint("series2", 0.88))
    c.text((0.4, 1.2), "boiler", pos="center")
    c.arrow((0.4, -0.05), (0.4, 0.5), color="series2", width=style.CURVE)
    c.label((0.4, 0.1), r"q_\mathrm{in}", pos="right")
    # 3: boiler to turbine
    p3 = (0.8, 1.75)
    c.path([p3, (2.2, 1.75)], color="ink", width=style.CURVE)
    mid(c, p3, (2.2, 1.75))
    c.polygon([(2.2, 1.6), (2.9, 1.4), (2.9, 2.2), (2.2, 1.95)], fill="white", color="ink", width=style.CTRL)
    c.text((2.55, 2.1), "turbine", pos="above")
    c.path([(2.9, 1.8), (3.25, 1.8)], color="ink", width=style.VECTOR)
    c.arrow((3.25, 1.8), (3.8, 1.8), color="series1", width=style.CURVE)
    c.label((3.5, 1.8), r"w_\mathrm{t}", pos="above")
    # 4: turbine to condenser
    p4 = (2.75, 1.3)
    c.path([(2.75, 1.443), p4, (2.75, 0.85)], color="ink", width=style.CURVE)
    mid(c, p4, (2.75, 0.85))
    c.rounded_rect(2.2, 0.25, 3.3, 0.85, 0.05, color="ink", width=style.CTRL, fill=tint("series1", 0.85))
    c.text((2.75, 0.55), "condenser", pos="center")
    c.arrow((3.3, 0.55), (3.85, 0.55), color="series1", width=style.CURVE)
    c.label((3.6, 0.55), r"q_\mathrm{out}", pos="above")
    # 1: condenser to pump, 2: pump to boiler
    p1 = (2.2, 0.4)
    c.path([p1, (1.45, 0.4)], color="ink", width=style.CURVE)
    mid(c, p1, (1.45, 0.4))
    c.circle((1.3, 0.4), 0.15, color="ink", width=style.CTRL, fill="white")
    c.text((1.3, 0.25), "pump", pos="below")
    c.arrow((1.3, 1.0), (1.3, 0.55), color="muted", width=style.CURVE)
    c.label((1.3, 0.85), r"w_\mathrm{p}", pos="right")
    p2 = (1.15, 0.4)
    c.path([p2, (1.0, 0.4), (1.0, 0.65), (0.8, 0.65)], color="ink", width=style.CURVE)
    for p, n, pos in ((p3, "3", "above right"), (p4, "4", "right"), (p1, "1", "below right"),
                      ((1.0, 0.52), "2", "right")):
        c.point(p, r=1.6)
        c.label(p, n, pos=pos, gap=3)
