"""B2, Chapter 4, fig:pwp-cooling, Section 5. Two ways to take away the 1.24 GW of the condenser of the coal plant of
1 GW (ex:pwp-cooling): river water once through, 1.24e9 W / (4180 J/(kg K) x 8 K) = 3.7e4 kg/s, and a wet cooling
tower that evaporates about 1.24e9 W / 2.42e6 J/kg = 512 kg/s (the heat of evaporation of water near 30 °C). A
schematic, not to scale."""

import math

from phb.figlib import figure  # noqa: E402

assert round(1.24e9 / (4180 * 8), -2) == 37100 and round(1.24e9 / 2.42e6) == 512

ALT = ("Two sketches. Left, once through: a river runs along the bottom from left to right. A pipe takes river water "
       "up into a box, the condenser, labelled 1.24 GW, and a second pipe returns it to the river further on. The "
       "intake is labelled 37 t/s and the outlet 8 K warmer. Right, a cooling tower: a condenser on the left sends "
       "warm water into a tall tower with curved sides; cool water runs from the pond at its foot back to the "
       "condenser. A grey arrow rises out of the top of the tower, labelled 0.5 t/s evaporates, and an arrow into "
       "the pond is labelled make-up water.")


def box(c, x0, y0, x1, y1, words):
    c.rounded_rect(x0, y0, x1, y1, 0.08, color="ink")
    if len(words) == 1:
        c.text(((x0 + x1) / 2, (y0 + y1) / 2), words[0], pos="center")
        return
    c.text(((x0 + x1) / 2, (y0 + y1) / 2 + 0.11), words[0], pos="center")
    c.text(((x0 + x1) / 2, (y0 + y1) / 2 - 0.11), words[1], pos="center")


@figure("b2-04-cooling", size=(5.3, 2.4), panels=2, aspect="equal", alt=ALT)
def cooling(a, b):
    # once through
    a.region([(0, 0), (2.5, 0), (2.5, 0.4), (0, 0.4)], color="series1", k=0.75)
    a.arrow((1.0, 0.2), (1.6, 0.2), color="series1")
    a.text((0.3, 0.2), "river", pos="center")
    box(a, 0.7, 1.1, 1.8, 1.7, ("condenser", "1.24 GW"))
    a.path([(0.45, 0.4), (0.45, 1.4), (0.7, 1.4)], color="series1", width=1.0, arrow="->")
    a.path([(1.8, 1.4), (2.1, 1.4), (2.1, 0.4)], color="series2", width=1.0, arrow="->")
    a.text((0.4, 0.9), "37 t/s", pos="left")
    a.text((2.15, 0.9), "8 K warmer", pos="right")
    a.text((1.25, 2.65), "once through", pos="center")
    # a cooling tower
    xc = 1.75

    def half(y):
        return 0.28 * math.sqrt(1 + ((y - 1.45) / 0.45) ** 2)

    ys = [0.3 + 1.7 * k / 40 for k in range(41)]
    b.curve([(xc - half(y), y) for y in ys], color="ink", width=1.0)
    b.curve([(xc + half(y), y) for y in ys], color="ink", width=1.0)
    b.region([(xc - half(0.3) - 0.1, 0.15), (xc + half(0.3) + 0.1, 0.15), (xc + half(0.3) + 0.1, 0.32),
              (xc - half(0.3) - 0.1, 0.32)], color="series1", k=0.75)
    b.arrow((xc, 2.05), (xc, 2.4), color="muted", width=1.2)
    b.text((xc - 0.1, 2.25), "0.5 t/s evaporates", pos="left")
    box(b, -0.2, 1.1, 0.75, 1.6, ("condenser",))
    b.path([(0.75, 1.45), (xc - 0.1, 1.45)], color="series2", width=1.0, arrow="->")
    b.text((1.0, 1.47), "warm", pos="above")
    b.path([(xc - half(0.3) - 0.1, 0.24), (0.3, 0.24), (0.3, 1.1)], color="series1", width=1.0, arrow="->")
    b.text((0.75, 0.22), "cool", pos="below")
    b.arrow((xc + half(0.3) + 0.55, 0.24), (xc + half(0.3) + 0.12, 0.24), color="series1")
    b.text((xc + half(0.3) + 0.35, 0.2), "make-up", pos="below")
    b.text((1.3, 2.05 + 0.6), "cooling tower", pos="center")
