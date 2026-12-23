"""T1, Chapter 10, fig:fre-fuel-cell. A hydrogen fuel cell with a proton film. A sketch, not to scale."""

from _t1_10 import PALE, rect

from phb.figlib import figure, style, tint

ALT = ("A fuel cell from the side. From the left to the right stand a channel with hydrogen, a plate, a thin film, a "
       "second plate and a channel with oxygen. Hydrogen comes in at the lower left and oxygen at the lower right. "
       "Electrons go up from the left plate through a wire to a motor and down to the right plate. Protons go "
       "through the film from the left to the right. Water leaves at the top of the right channel.")


@figure("t1-10-fuel-cell", size=(4.5, 2.7), alt=ALT)
def fuel_cell(c):
    x = (0.95, 1.5, 1.72, 2.28, 2.5, 3.05)
    h = 1.35
    rect(c, x[0], 0, x[1], h, tint("accent", 0.9), width=style.VECTOR)
    rect(c, x[1], 0, x[2], h, tint("ink", 0.4), width=style.VECTOR)
    rect(c, x[2], 0, x[3], h, tint("muted", 0.85), width=style.VECTOR)
    rect(c, x[3], 0, x[4], h, tint("ink", 0.4), width=style.VECTOR)
    rect(c, x[4], 0, x[5], h, tint("muted", 0.7), width=style.VECTOR)
    m, top = (x[2] + x[3]) / 2, 2.0
    left, right = (x[1] + x[2]) / 2, (x[3] + x[4]) / 2
    c.path([(left, h), (left, top), (m - 0.18, top)], color="ink", width=style.VECTOR)
    c.path([(m + 0.18, top), (right, top), (right, h)], color="ink", width=style.VECTOR)
    c.circle((m, top), 0.18, color="ink", width=style.CURVE, fill=PALE)
    c.label((m, top), r"\mathrm{M}", pos="center")
    c.arrow((left - 0.1, h + 0.12), (left - 0.1, h + 0.55), color="accent", width=style.VECTOR)
    c.arrow((right + 0.1, h + 0.55), (right + 0.1, h + 0.12), color="accent", width=style.VECTOR)
    c.text((left - 0.1, h + 0.34), "electrons", pos="left", gap=4, size="footnotesize")
    c.text((right + 0.1, h + 0.34), "electrons", pos="right", gap=4, size="footnotesize")
    for y in (0.35, 1.05):
        c.arrow((x[2] + 0.07, y), (x[3] - 0.07, y), color="accent", width=style.VECTOR)
    c.label((m, 0.7), r"\mathrm{H^+}", pos="center", size="small")
    c.arrow((x[0] - 0.4, 0.25), (x[0] + 0.25, 0.25), color="ink", width=style.VECTOR)
    c.arrow((x[5] + 0.4, 0.25), (x[5] - 0.25, 0.25), color="ink", width=style.VECTOR)
    c.arrow((x[5] - 0.25, 1.1), (x[5] + 0.4, 1.1), color="ink", width=style.VECTOR)
    c.text((x[0] - 0.42, 0.25), "hydrogen", pos="left", gap=2, size="footnotesize")
    c.text((x[5] + 0.42, 0.25), "oxygen", pos="right", gap=2, size="footnotesize")
    c.text((x[5] + 0.42, 1.1), "water", pos="right", gap=2, size="footnotesize")
    c.text((m, 0), "film", pos="below", gap=4, size="footnotesize")
    c.text((left - 0.1, 0), "plate", pos="below", gap=4, size="footnotesize")
    c.text((right + 0.1, 0), "plate", pos="below", gap=4, size="footnotesize")
