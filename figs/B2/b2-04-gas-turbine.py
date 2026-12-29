"""B2, Chapter 4, fig:pwp-gas-turbine, Section 3. A gas turbine for a power station as a sketch, not to scale: the
compressor (a trapezoid that narrows) takes in outside air at 1 and sends it at about 20 times the pressure to the
burner at 2; natural gas burns there at constant pressure, and the hot gas reaches the turbine at 3; the turbine (a
trapezoid that widens) lets it expand and sends the exhaust out at 4, at about 600 °C (599 °C for the OGT5-4000F,
refs/omterra2026ogt5). One shaft joins the compressor, the turbine and the generator."""

from phb.figlib import figure, style, tint

ALT = ("A sketch of a gas turbine. On the left a compressor, drawn as a trapezoid that narrows to the right, takes in "
       "air at point 1. Its outlet, point 2, leads up into a burner box at the top, where natural gas comes in. The "
       "hot gas leaves the burner at point 3 and goes down into the turbine, a trapezoid that widens to the right. "
       "The exhaust leaves the turbine at point 4, at about 600 °C. A shaft runs through the compressor and the "
       "turbine to a generator box at the right.")


def flow(c, pts):
    c.path(pts, color="ink", width=style.CURVE, arrow="->")


@figure("b2-04-gas-turbine", size=(5.0, 2.4), aspect="equal", alt=ALT)
def gas_turbine(c):
    # the shaft
    c.segment((-0.3, 0.6), (5.6, 0.6), color="ink", width=2.0)
    # the compressor and the turbine
    c.polygon([(0.0, 0.0), (1.2, 0.3), (1.2, 0.9), (0.0, 1.2)], fill=tint("series1", 0.85), color="ink",
              width=style.CTRL)
    c.text((0.6, -0.15), "compressor", pos="below")
    c.polygon([(2.4, 0.3), (3.6, 0.0), (3.6, 1.2), (2.4, 0.9)], fill=tint("series2", 0.85), color="ink",
              width=style.CTRL)
    c.text((3.0, -0.15), "turbine", pos="below")
    # the generator
    c.rounded_rect(4.4, 0.25, 5.4, 0.95, 0.06, color="ink", width=style.CTRL, fill="white")
    c.text((4.9, 0.6), "generator", pos="center")
    # the burner
    c.rounded_rect(1.3, 1.7, 2.3, 2.2, 0.06, color="ink", width=style.CTRL, fill=tint("series2", 0.7))
    c.text((1.8, 1.95), "burner", pos="center")
    # the flow of air and gas
    flow(c, [(-1.1, 1.0), (0.0, 1.0)])
    c.text((-1.1, 1.0), "air", pos="above right")
    flow(c, [(1.2, 0.85), (1.6, 0.85), (1.6, 1.7)])
    flow(c, [(2.0, 1.7), (2.0, 0.85), (2.4, 0.85)])
    flow(c, [(1.8, 2.75), (1.8, 2.2)])
    c.text((1.8, 2.75), "natural gas", pos="above")
    flow(c, [(3.6, 1.05), (3.85, 1.05), (3.85, 1.6), (4.4, 1.6)])
    c.text((4.4, 1.6), r"exhaust, about 600\,°C", pos="right")
    for p, n, pos in (((-0.4, 1.0), "1", "below"), ((1.6, 1.25), "2", "left"), ((2.0, 1.25), "3", "right"),
                      ((3.85, 1.35), "4", "right")):
        c.label(p, n, pos=pos, gap=2.5)
