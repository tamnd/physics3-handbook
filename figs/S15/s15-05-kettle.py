"""S15, Chapter 5, fig:pwr-kettle (ex:pwr-kettle). Panel (a): an electric kettle on its base with a rating plate
that gives its power, 2000 W. Panel (b): an electricity meter whose window of digits counts the energy in kW h.
The reading on the meter is a made-up display, not a value of the text.
"""

from phb.figlib import figure, style

ALT = ("Two panels. (a) An electric kettle on its round base, with a handle on the left and a spout on the right. "
       "A small plate on its side reads 2000 W. (b) An electricity meter: a box with a window of five digits, "
       "0 0 4 8 2, and the unit kW h beside the window.")


@figure("s15-05-kettle", size=(4.0, 1.5), panels=2, ratios=(1, 1.15), alt=ALT)
def kettle(a, b):
    a.caption = "a kettle"
    b.caption = "a meter"
    # (a) the kettle
    a.path([(0.15, 0.0), (1.35, 0.0), (1.35, 0.1), (0.15, 0.1)], color="ink", width=style.VECTOR, closed=True,
           fill="muted!35")
    body = [(0.3, 0.12), (1.2, 0.12), (1.1, 1.0), (0.4, 1.0)]
    a.path(body, color="ink", width=style.VECTOR, closed=True, fill="white")
    a.path([(0.6, 1.0), (0.65, 1.08), (0.85, 1.08), (0.9, 1.0)], color="ink", width=style.CTRL, closed=True,
           fill="muted!35")
    a.path([(0.36, 0.85), (0.08, 0.85), (0.08, 0.3), (0.3, 0.3)], color="ink", width=style.VECTOR)
    a.path([(1.14, 0.75), (1.42, 0.98), (1.45, 0.92), (1.18, 0.62)], color="ink", width=style.VECTOR, closed=True,
           fill="white")
    a.path([(0.5, 0.35), (1.0, 0.35), (1.0, 0.6), (0.5, 0.6)], color="ink", width=style.CTRL, closed=True,
           fill="series2!15")
    a.label((0.75, 0.475), r"2000\,\mathrm{W}", pos="center", gap=0, size="footnotesize")
    # (b) the meter
    b.path([(0.0, 0.0), (1.7, 0.0), (1.7, 1.08), (0.0, 1.08)], color="ink", width=style.VECTOR, closed=True,
           fill="muted!20")
    b.path([(0.15, 0.55), (1.15, 0.55), (1.15, 0.85), (0.15, 0.85)], color="ink", width=style.CTRL, closed=True,
           fill="white")
    for i, d in enumerate("00482"):
        x = 0.15 + 0.2 * i
        if i:
            b.path([(x, 0.55), (x, 0.85)], color="ink", width=style.CONSTR)
        b.label((x + 0.1, 0.7), d, pos="center", gap=0)
    b.label((1.15, 0.7), r"\mathrm{kW\,h}", pos="right", gap=3)
    b.circle((0.85, 0.27), 0.08, color="ink", width=style.CTRL, fill="white")
