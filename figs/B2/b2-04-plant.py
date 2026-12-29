"""B2, Chapter 4, fig:pwp-plant, Section 1. A steam power station as blocks, not to scale: the furnace and boiler, the
turbine and generator on one shaft, the condenser with its cooling water, and the feed pump. The temperatures are
those of the subcritical unit B11A of refs/netl2019: the flame of carbon in 20 percent more air than it needs with
no loss of heat, about 2160 K or 1890 °C (sec 1, from the JANAF tables); the steam at 16.5 MPa and 566 °C (p. 25); the
condenser near 38 °C and the cooling water in at 15.6 °C (p. 376). The arrows mark the heat in Q_h, the work out W and
the heat out Q_c."""

from phb.figlib import figure, style, tint

HOT = tint("series2", 0.8)
WATER = tint("series1", 0.85)
PIPE = style.CURVE

ALT = ("A block diagram of a steam power station. On the left a tall box, the furnace and boiler, has a flame at its "
       "foot, labelled about 1890 °C, and coal and air enter it from the left. An arrow Q h rises from the flame to "
       "the tubes of the boiler. A pipe carries steam at 566 °C and 16.5 MPa from the top of the boiler to a turbine, "
       "drawn as a widening trapezoid. A shaft joins the turbine to a round generator, and an arrow W leaves the "
       "generator. The turbine sends its steam down into a box, the condenser, at about 38 °C. Cooling water enters "
       "the condenser at 15.6 °C and leaves warmer, carrying the heat Q c. A pipe takes the water from the condenser "
       "to a round pump, and the pump sends it back into the boiler.")


def arrow_on(c, p, q):
    """An arrowhead in the middle of the pipe from p to q."""
    m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    d = ((q[0] - p[0]) * 0.02, (q[1] - p[1]) * 0.02)
    c.path([(m[0] - d[0], m[1] - d[1]), (m[0] + d[0], m[1] + d[1])], color="ink", width=PIPE, arrow="->")


@figure("b2-04-plant", size=(5.0, 2.7), aspect="equal", alt=ALT)
def plant(c):
    # the furnace and boiler
    c.rounded_rect(0.3, 0.2, 1.45, 2.2, 0.05, color="ink", width=style.CTRL, fill=tint("muted", 0.92))
    c.polygon([(0.62, 0.55), (0.7, 0.9), (0.8, 0.7), (0.88, 1.1), (0.98, 0.72), (1.06, 0.95), (1.13, 0.55)],
              fill=HOT, color="series2", width=style.CTRL)
    c.text((0.875, 0.5), "about 1890 °C", pos="below")
    for k in range(5):                                   # the tubes of the boiler
        y = 1.55 + 0.11 * k
        c.path([(0.45, y), (1.3, y)], color="ink", width=style.CONSTR)
    c.arrow((0.875, 1.15), (0.875, 1.48), color="series2", width=style.CURVE)
    c.label((0.875, 1.31), r"Q_\mathrm{h}", pos="right")
    c.text((0.875, 2.2), "furnace and boiler", pos="above")
    c.arrow((-0.45, 0.55), (0.3, 0.55), color="ink", width=PIPE)
    c.text((-0.45, 0.69), "coal", pos="above right")
    c.text((-0.45, 0.55), "air", pos="above right")
    # the steam to the turbine
    a, b = (1.45, 1.95), (2.2, 1.95)
    c.path([a, b], color="series2", width=PIPE)
    arrow_on(c, a, b)
    c.text((1.82, 1.95), "566 °C", pos="above")
    c.text((1.82, 1.95), "16.5 MPa", pos="below")
    # the turbine, the shaft and the generator
    c.polygon([(2.2, 1.8), (2.95, 1.55), (2.95, 2.35), (2.2, 2.1)], fill="white", color="ink", width=style.CTRL)
    c.text((2.58, 2.3), "turbine", pos="above")
    c.path([(2.95, 1.95), (3.45, 1.95)], color="ink", width=style.VECTOR)
    c.circle((3.7, 1.95), 0.25, color="ink", width=style.CTRL, fill="white")
    c.text((3.7, 2.2), "generator", pos="above")
    c.arrow((3.95, 1.95), (4.5, 1.95), color="series1", width=style.CURVE)
    c.label((4.25, 1.95), "W", pos="above")
    # down to the condenser
    a, b = (2.8, 1.6), (2.8, 0.95)
    c.path([a, b], color="ink", width=PIPE)
    arrow_on(c, a, b)
    c.rounded_rect(2.2, 0.2, 3.4, 0.95, 0.05, color="ink", width=style.CTRL, fill=WATER)
    c.text((2.8, 0.75), "condenser", pos="center")
    c.text((2.8, 0.48), "about 38 °C", pos="center")
    # the cooling water
    c.arrow((4.62, 0.35), (3.4, 0.35), color="series1", width=PIPE)
    c.text((4.62, 0.35), "cooling water, 15.6 °C", pos="below left")
    c.arrow((3.4, 0.8), (4.62, 0.8), color="series1", width=PIPE)
    c.text((4.62, 0.8), "warmer", pos="above left")
    c.label((4.0, 0.8), r"Q_\mathrm{c}", pos="below")
    # the pump and back to the boiler
    a, b = (2.2, 0.45), (1.98, 0.45)
    c.path([a, b], color="ink", width=PIPE)
    c.circle((1.83, 0.45), 0.15, color="ink", width=style.CTRL, fill="white")
    c.text((1.83, 0.6), "pump", pos="above")
    a, b = (1.68, 0.45), (1.45, 0.45)
    c.path([a, b], color="ink", width=PIPE)
    c.path([(1.6, 0.45), (1.5, 0.45)], color="ink", width=PIPE, arrow="->")
