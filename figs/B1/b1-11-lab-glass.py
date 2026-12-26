"""B1, Chapter 11, fig:wth-lab-glass, Section 6 (lab). The dew-point cup of lab:wth-home-station, drawn: a thin metal
cup with water and small pieces of ice, the probe of a thermometer in the water, a spoon to stir, and a torch that
shines on the outside of the wall, where a film of water forms at the dew point. Not to scale."""

from phb.figlib import figure

ALT = ("A drawing, not to scale, of a metal cup seen from the side, two thirds full of water with three small cubes "
       "of ice. A thermometer probe dips into the water from above, joined by a wire to a small display. A spoon "
       "stands in the water. On the left a torch shines a beam onto the outside of the cup. Dotted bands run down "
       "the outside of both walls below the water line, labelled film of water at the dew point.")

CUP = [(-1.0, 0.0), (1.0, 0.0), (1.2, 2.6), (-1.2, 2.6)]


@figure("b1-11-lab-glass", size=(4.4, 2.8), alt=ALT)
def lab_glass(c):
    c.region([(-1.0, 0.0), (1.0, 0.0), (1.14, 1.8), (-1.14, 1.8)], color="accent", k=0.7)
    c.polygon(CUP, color="ink", width=1.2)
    for x, y in ((-0.5, 1.55), (0.15, 1.6), (0.55, 1.45)):
        c.region([(x - 0.17, y - 0.17), (x + 0.17, y - 0.17), (x + 0.17, y + 0.17), (x - 0.17, y + 0.17)],
                 color="muted", k=0.9, edge="ink", width=0.5)
    c.segment((-0.1, 0.25), (-0.1, 3.3), color="ink", width=1.6)
    c.path([(-0.1, 3.3), (-0.1, 3.6), (-1.2, 3.6)], color="ink", width=0.6)
    c.region([(-2.3, 3.35), (-1.2, 3.35), (-1.2, 3.85), (-2.3, 3.85)], color="muted", k=0.85, edge="ink",
             width=0.6)
    c.text((-1.75, 3.6), "°C", pos="center")
    c.segment((0.55, 0.4), (0.82, 2.95), color="ink", width=1.0)
    c.region([(-4.0, 1.0), (-3.0, 1.0), (-2.8, 0.85), (-2.8, 1.55), (-3.0, 1.4), (-4.0, 1.4)], color="ink", k=0.4)
    for y0, y1 in ((1.3, 1.6), (1.2, 1.2), (1.1, 0.8)):
        c.segment((-2.75, y0), (-1.3, y1), color="accent", width=0.6, dash="dashed")
    for side in (1, -1):
        c.segment((side * 1.07, 0.15), (side * 1.195, 1.75), color="ink", width=2.2, dash="dotted")
    c.text((-0.1, 3.3), "thermometer", pos="right", halo=True)
    c.text((-3.4, 0.9), "torch", pos="below")
    c.text((0.0, -0.08), "thin metal cup with water and ice", pos="below")
    c.text((1.3, 1.0), "film of water at the dew point", pos="right")
    c.view(-4.2, 4.6, -0.6, 4.0)
